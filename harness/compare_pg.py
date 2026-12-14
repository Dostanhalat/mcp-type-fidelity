"""Compare functions that only Postgres needs. Same contract as harness/compare.py:

    (v, j, value) -> (outcome, reason)

v is what the MCP server returned, j is Postgres's own text for the value
(::text, to_json ...), value is what the generator made.
"""

from __future__ import annotations

import base64
import re
import struct
from decimal import Decimal

from harness import compare as cmp
from rules import WireNumber

PASS = cmp.PASS
INFINITE = ("infinity", "-infinity")


def canonical(v, j, value):
    """Types whose right answer is Postgres's own text (uuid, ranges, cidr, bit ...)."""
    if isinstance(v, list) and v and all(isinstance(x, WireNumber) for x in v):
        return "fail", "came back as an array of byte values instead of text"
    return cmp.exact_text(v, j, value)


# ------------------------------------------------------------------ numbers

def f32(x: float) -> float:
    return struct.unpack("f", struct.pack("f", x))[0]


def real(v, j, value):
    """float4: equal if both round to the same 32-bit float."""
    if value != value or value in (float("inf"), float("-inf")):
        return cmp.floating(v, j, value)
    if isinstance(v, WireNumber):
        try:
            got = float(v.literal)
        except ValueError:
            return "fail", "not a readable number"
        try:
            same = f32(got) == f32(value)
        except OverflowError:
            same = False
        if not same:
            return "fail", "float changed (does not read back to the same 32-bit float)"
        digits = len(Decimal(v.literal).normalize().as_tuple().digits) if got == got and abs(got) != float("inf") else 0
        if digits > 9:      # a 32-bit float never needs more than 9 significant digits
            return "note", "32-bit float widened to 64 bits (extra digits that were never stored)"
        return PASS
    if isinstance(v, str):
        return ("note", "float sent as a string") if v == j else ("fail", "float changed")
    return "fail", f"float came back as {cmp.kind(v)}"


def numeric(v, j, value):
    if j == "NaN":
        if v == "NaN":
            return PASS
        if isinstance(v, WireNumber):
            return "fail", "bare NaN token, which is not valid JSON"
        return "fail", "numeric NaN came back as " + cmp.kind(v)
    if isinstance(v, dict):
        return "fail", "internal struct leaked instead of the number"
    return cmp.decimal(v, j, value)


# -------------------------------------------------------------------- bytes

def bytea(v, j, value):
    if isinstance(v, str) and v.lower() == "\\x" + value.hex():
        return "note", "bytes as Postgres hex text (\\x...) instead of base64"
    return cmp.byte_string(v, j, value)


# ------------------------------------------------------------ dates, times

def date(v, j, value):
    if j in INFINITE:
        if v == j:
            return PASS
        return "fail", "infinity date came back as " + (cmp.kind(v) if not isinstance(v, str) else "another text")
    return cmp.date(v, j, value)


def time_of_day(v, j, value):
    if isinstance(v, dict):
        return "fail", "internal struct leaked instead of the time text"
    if isinstance(v, WireNumber):
        return "fail", "time came back as a number"
    return cmp.time_of_day(v, j, value)


def timestamp_local(v, j, value):
    """timestamp without time zone: the right answer has no zone on it."""
    if j in INFINITE:
        if v == j:
            return PASS
        return "fail", "infinity timestamp came back as " + (cmp.kind(v) if not isinstance(v, str) else "another text")
    if not isinstance(v, str):
        return "fail", f"timestamp came back as {cmp.kind(v)}"
    if v == j.replace(" ", "T", 1):
        return PASS
    bare = re.sub(r"(Z|[+-]00(:?00)?)$", "", v)
    if cmp.trim_fraction(bare.replace("T", " ", 1)) == cmp.trim_fraction(j):
        if bare != v:
            return "note", "zone-less timestamp came back marked as UTC (Z)"
        return "note", "space separator or padded fraction"
    return "fail", "timestamp changed"


def timestamp_utc(v, j, value):
    if j in INFINITE:
        if v == j:
            return PASS
        return "fail", "infinity timestamp came back as " + (cmp.kind(v) if not isinstance(v, str) else "another text")
    return cmp.timestamp(v, j, value)


# --------------------------------------------------------------- intervals
# compared as (months, days, microseconds), the three numbers Postgres stores

PG_UNIT = re.compile(r"([+-]?\d+) (year|mon|day)s?")
PG_TIME = re.compile(r"(?:^| )([+-]?)(\d+):(\d\d):(\d\d)(?:\.(\d+))?$")
ISO = re.compile(r"P(?:(-?\d+)Y)?(?:(-?\d+)M)?(?:(-?\d+)D)?(?:T(?:(-?\d+)H)?(?:(-?\d+)M)?(?:(-?\d+(?:\.\d+)?)S)?)?$")


def micros(sign: str, h: int, m: int, s: int, frac: str) -> int:
    total = (h * 3600 + m * 60 + s) * 1_000_000 + int((frac or "0").ljust(6, "0")[:6])
    return -total if sign == "-" else total


def parse_interval(text: str):
    text = text.strip()
    m = ISO.match(text)
    if m and text != "P":
        y, mo, d, h, mi, s = m.groups()
        sec = Decimal(s or "0")
        return (int(y or 0) * 12 + int(mo or 0), int(d or 0),
                int(h or 0) * 3_600_000_000 + int(mi or 0) * 60_000_000 + int(sec * 1_000_000))
    months = days = us = 0
    rest = text
    for num, unit in PG_UNIT.findall(text):
        if unit == "year":
            months += int(num) * 12
        elif unit == "mon":
            months += int(num)
        else:
            days += int(num)
    rest = PG_UNIT.sub("", text).strip()
    if rest:
        t = PG_TIME.search(rest)
        if not t:
            return None
        us = micros(t.group(1), int(t.group(2)), int(t.group(3)), int(t.group(4)), t.group(5) or "")
    elif not PG_UNIT.search(text):
        return None
    return months, days, us


def interval(v, j, value):
    want = parse_interval(j)
    if want is None:
        return "error", "could not read the database's interval text (harness problem)"
    if v == j:
        return PASS
    if isinstance(v, dict):
        return "fail", "internal struct leaked instead of the interval text"
    if isinstance(v, WireNumber):
        return "fail", "interval came back as a number (months and days cannot fit in one)"
    if not isinstance(v, str):
        return "fail", f"interval came back as {cmp.kind(v)}"
    got = parse_interval(v)
    if got is None:
        return "fail", "interval in an unreadable form"
    if got == want:
        return "note", "same interval in another text form"
    if got[0] * 30 * 86_400_000_000 + got[1] * 86_400_000_000 + got[2] == \
            want[0] * 30 * 86_400_000_000 + want[1] * 86_400_000_000 + want[2]:
        return "fail", "months, days and time folded together (same length only if a month is 30 days)"
    return "fail", "interval changed"


# ----------------------------------------------------------------- network

def inet(v, j, value):
    if v == j:
        return PASS
    if isinstance(v, str) and "/" not in j and v in (j + "/32", j + "/128"):
        return "note", "host address came back with its full-length mask attached"
    return canonical(v, j, value)


def macaddr(v, j, value):
    if v == j:
        return PASS
    if isinstance(v, str):
        try:
            if base64.b64decode(v) == bytes.fromhex(j.replace(":", "")):
                return "fail", "MAC address came back as base64 bytes"
        except Exception:
            pass
    return canonical(v, j, value)
