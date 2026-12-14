"""Compare what the MCP server returned (v) with the database's own text (j).

Every function gets:
  v      the value of column v after the server's conversion, parsed with
         rules.parse_wire (numbers kept as the exact text on the wire)
  j      the database's own text for the same value, a plain string
  value  the Python value the generator made (what we know we sent)

and returns (outcome, reason) with outcome pass, note or fail, the same three
marks as v0. Reasons are short fixed sentences so equal failures group together.
"""

from __future__ import annotations

import base64
import math
import re
from decimal import Decimal, InvalidOperation

from rules import WireNumber, parse_wire

SAFE_INT = 2**53
PASS = ("pass", "")


def kind(v) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "a boolean"
    if isinstance(v, WireNumber):
        return "a number"
    if isinstance(v, str):
        return "a string"
    if isinstance(v, list):
        return "an array"
    return "an object"


def as_decimal(text: str):
    try:
        return Decimal(text)
    except (InvalidOperation, ValueError):
        return None


def trim_fraction(text: str) -> str:
    """12:00:00.500000 -> 12:00:00.5, 12:00:00.000 -> 12:00:00"""
    return re.sub(r"\.(\d*?)0*(?=\D|$)", lambda m: "." + m.group(1) if m.group(1) else "", text)


# ------------------------------------------------------------------ numbers

def integer(v, j, value):
    if isinstance(v, str):
        return PASS if v == j else ("fail", "integer changed")
    if not isinstance(v, WireNumber):
        return "fail", f"integer came back as {kind(v)}"
    if v.literal == j:
        if abs(value) > SAFE_INT:
            return "note", "exact on the wire as a number, but JavaScript clients round it"
        return PASS
    if as_decimal(v.literal) == Decimal(j):
        return "note", "integer written in another form (exponent or decimal point)"
    return "fail", "integer changed (digits lost)"


def floating(v, j, value):
    if value != value or math.isinf(value):
        want = "NaN" if value != value else ("Infinity" if value > 0 else "-Infinity")
        if v == want:
            return PASS
        if isinstance(v, WireNumber):
            return "fail", "bare NaN or Infinity token, which is not valid JSON"
        if v is None:
            return "fail", "NaN or Infinity came back as null"
        return "fail", "NaN or Infinity in an unexpected form"
    if isinstance(v, WireNumber):
        try:
            got = float(v.literal)
        except ValueError:
            return "fail", "not a readable number"
        if got != value:
            return "fail", "float changed (does not read back to the same double)"
        if math.copysign(1, got) != math.copysign(1, value):
            return "note", "negative zero lost its sign"
        return PASS
    if isinstance(v, str):
        try:
            return ("note", "float sent as a string") if float(v) == value else ("fail", "float changed")
        except ValueError:
            return "fail", "float changed"
    return "fail", f"float came back as {kind(v)}"


def decimal(v, j, value):
    want = Decimal(j)
    if isinstance(v, str):
        got = as_decimal(v)
        if got is None or got != want:
            return "fail", "decimal changed (digits lost)"
        return PASS if v == j else ("note", "same decimal, different text (padding or exponent)")
    if isinstance(v, WireNumber):
        got = as_decimal(v.literal)
        if got is None or got != want:
            return "fail", "decimal changed (digits lost)"
        if len(want.normalize().as_tuple().digits) > 15:
            return "fail", "sent as a JSON number where a string is needed to keep every digit"
        return "note", "decimal sent as a JSON number (exact here, but not for long values)"
    return "fail", f"decimal came back as {kind(v)}"


def boolean(v, j, value):
    if v is value:
        return PASS
    return "fail", f"boolean came back as {kind(v)}"


# ------------------------------------------------------------- text, bytes

def string(v, j, value):
    if j != value:
        return "error", "database text differs from the generated string (harness problem)"
    if v == value:
        return PASS
    if not isinstance(v, str):
        return "fail", f"string came back as {kind(v)}"
    return "fail", "string changed"


def byte_string(v, j, value):
    if v == j:
        return PASS
    if isinstance(v, str):
        for decode in (base64.b64decode, base64.urlsafe_b64decode):
            try:
                if decode(v + "=" * (-len(v) % 4)) == value:
                    return "note", "bytes in another base64 form (url-safe or unpadded)"
            except Exception:
                pass
        return "fail", "bytes changed"
    return "fail", f"bytes came back as {kind(v)}"


def exact_text(v, j, value):
    """Types whose correct output is the database's canonical text (INTERVAL, RANGE)."""
    if v == j:
        return PASS
    if isinstance(v, (dict, list)):
        return "fail", "internal struct leaked instead of the canonical text"
    if isinstance(v, str):
        if trim_fraction(v) == trim_fraction(j):
            return "fail", "fraction digits differ from the database's canonical text"
        return "fail", "text differs from the database's canonical text"
    return "fail", f"came back as {kind(v)}"


# ----------------------------------------------------------- dates, times

def date(v, j, value):
    if v == j:
        return PASS
    if isinstance(v, str) and v.startswith(j):
        return "note", "date with a time part attached"
    return ("fail", "date changed") if isinstance(v, str) else ("fail", f"date came back as {kind(v)}")


def time_of_day(v, j, value):
    if v == j:
        return PASS
    if isinstance(v, str) and trim_fraction(v) == trim_fraction(j):
        return "note", "fraction padded or trimmed"
    return ("fail", "time changed") if isinstance(v, str) else ("fail", f"time came back as {kind(v)}")


def datetime_local(v, j, value):
    if v == j.replace(" ", "T", 1):
        return PASS
    if isinstance(v, str) and trim_fraction(v.replace("T", " ", 1)) == trim_fraction(j):
        return "note", "space separator or padded fraction"
    return ("fail", "datetime changed") if isinstance(v, str) else ("fail", f"datetime came back as {kind(v)}")


TS = re.compile(r"(\d{4})-(\d\d)-(\d\d)[T ](\d\d):(\d\d):(\d\d)(?:\.(\d+))?\s*(Z|UTC|[+-]\d\d(?::?\d\d)?)?$")


def parse_instant(text: str):
    """-> (date and time fields, fraction without trailing zeros, offset in minutes) or None"""
    m = TS.match(text.strip())
    if not m:
        return None
    zone = m.group(8)
    offset = None
    if zone in ("Z", "UTC"):
        offset = 0
    elif zone:
        digits = zone[1:].replace(":", "")
        offset = (int(digits[:2]) * 60 + int(digits[2:] or 0)) * (-1 if zone[0] == "-" else 1)
    return tuple(int(g) for g in m.groups()[:6]), (m.group(7) or "").rstrip("0"), offset


def timestamp(v, j, value):
    want = parse_instant(j)
    if want is None or want[2] != 0:
        return "error", "could not read the database's timestamp text (harness problem)"
    if not isinstance(v, str):
        return "fail", f"timestamp came back as {kind(v)}"
    got = parse_instant(v)
    if got is None:
        return "fail", "timestamp in an unreadable form"
    if got[2] is None:
        return "fail", "timestamp without a time zone"
    if got[2] != 0:
        return "note", "timestamp with a non-UTC offset (not compared)"
    if got[:2] != want[:2]:
        return "fail", "timestamp changed"
    if re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z", v):
        return PASS
    return "note", "same instant, but not RFC 3339 with Z"


# ------------------------------------------------------- structured values

def deep_same(got, want) -> bool:
    if isinstance(want, WireNumber):
        return isinstance(got, WireNumber) and as_decimal(got.literal) == as_decimal(want.literal)
    if isinstance(want, dict):
        return isinstance(got, dict) and set(got) == set(want) and all(deep_same(got[k], want[k]) for k in want)
    if isinstance(want, list):
        return isinstance(got, list) and len(got) == len(want) and all(deep_same(g, w) for g, w in zip(got, want))
    if isinstance(want, bool) or want is None:
        return got is want
    return isinstance(got, str) and got == want


def json_value(v, j, value):
    """ARRAY and STRUCT: the judge is TO_JSON_STRING, compared as JSON."""
    want = parse_wire(j)
    if deep_same(v, want):
        return PASS
    if v is None:
        return "fail", "array came back as null" if isinstance(want, list) else "value came back as null"
    if isinstance(want, dict) and isinstance(v, list):
        return "fail", "field names lost (object came back as a bare array)"
    if isinstance(v, str):
        return "fail", "structured value came back as a string"
    if isinstance(want, list) and isinstance(v, list) and len(v) == len(want) and any(isinstance(x, list) for x in v):
        return "fail", "field names lost inside the array"
    return "fail", "differs from the database's own JSON"


def json_document(v, j, value):
    """The JSON type itself."""
    want = parse_wire(j)
    if deep_same(v, want):
        return PASS
    if isinstance(v, str):
        try:
            if deep_same(parse_wire(v), want):
                return "note", "JSON sent as an escaped string (needs a second parse)"
        except ValueError:
            pass
    return "fail", "JSON document changed"


def geography(v, j, value):
    if v == j:
        return PASS
    if isinstance(v, dict) and "type" in v:
        return "note", "GeoJSON instead of the database's text form"
    return "fail", "geography differs from the database's text form"
