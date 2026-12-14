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

SAFE_INT = 2**53 - 1          # RFC 8259: integers up to here read the same in every JSON parser
SAFE_DIGITS = 15               # significant digits a double is guaranteed to carry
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
            return "note", "exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)"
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
        if len(want.normalize().as_tuple().digits) > SAFE_DIGITS:
            return "note", "exact on the wire as a number, but longer than a double holds, so most JSON parsers round it"
        return "note", "decimal sent as a JSON number (exact here, but not for long values)"
    return "fail", f"decimal came back as {kind(v)}"


def boolean(v, j, value):
    if v is value:
        return PASS
    if isinstance(v, WireNumber) and v.literal == ("1" if value else "0"):
        return "note", "boolean sent as 1 or 0"
    if isinstance(v, str) and v.lower() == ("true" if value else "false"):
        return "note", "boolean sent as a string"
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
        return "fail", "text differs from the database's canonical text"
    return "fail", f"came back as {kind(v)}"


BQ_INTERVAL = re.compile(r"(-?)(\d+)-(\d+) (-?\d+) (-?)(\d+):(\d+):(\d+)(?:\.(\d+))?$")


def parse_interval_bq(text: str):
    """'1-2 3 -4:5:6.5' -> (months, days, nanoseconds), the three parts BigQuery keeps apart."""
    m = BQ_INTERVAL.match(text.strip())
    if not m:
        return None
    s1, y, mo, d, s2, h, mi, s, frac = m.groups()
    months = (int(y) * 12 + int(mo)) * (-1 if s1 else 1)
    nanos = ((int(h) * 3600 + int(mi) * 60 + int(s)) * 10**9 + int((frac or "0").ljust(9, "0")[:9])) * (-1 if s2 else 1)
    return months, int(d), nanos


def interval_bq(v, j, value):
    """BigQuery INTERVAL: the canonical text is right, the same interval spelled another way is a note."""
    want = parse_interval_bq(j)
    if want is None:
        return "error", "could not read the database's interval text (harness problem)"
    if v == j:
        return PASS
    if isinstance(v, (dict, list)):
        return "fail", "internal struct leaked instead of the canonical text"
    if not isinstance(v, str):
        return "fail", f"interval came back as {kind(v)}"
    got = parse_interval_bq(v)
    if got is None:
        return "fail", "interval in an unreadable form"
    if got == want:
        if trim_fraction(v) == trim_fraction(j):
            return "note", "same interval, fraction digits padded or trimmed"
        return "note", "same interval in another text form"
    if tuple(abs(x) for x in got) == tuple(abs(x) for x in want):
        return "fail", "interval changed (a minus sign was lost)"
    return "fail", "interval changed"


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


def days_from_civil(y: int, m: int, d: int) -> int:
    """Days since 1970-01-01 in the proleptic Gregorian calendar. Works for any year, 0000 included."""
    y -= m <= 2
    era = y // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    return era * 146097 + yoe * 365 + yoe // 4 - yoe // 100 + doy - 719468


def instant_ns(parsed) -> int:
    """A parse_instant result with an offset -> nanoseconds since 1970-01-01T00:00:00Z."""
    (y, mo, d, h, mi, s), frac, offset = parsed
    seconds = days_from_civil(y, mo, d) * 86400 + h * 3600 + mi * 60 + s - offset * 60
    return seconds * 10**9 + int((frac or "0").ljust(9, "0")[:9])


def timestamp(v, j, value):
    want = parse_instant(j)
    if want is None or want[2] is None:
        return "error", "could not read the database's timestamp text (harness problem)"
    if not isinstance(v, str):
        return "fail", f"timestamp came back as {kind(v)}"
    got = parse_instant(v)
    if got is None:
        return "fail", "timestamp in an unreadable form"
    if got[2] is None:
        return "fail", "timestamp without a time zone"
    moved = instant_ns(got) - instant_ns(want)
    if moved:
        if got[2] != 0 and abs(moved) < 60 * 10**9:
            return "fail", "moment moved by seconds (the local offset has seconds, which hh:mm cannot show)"
        return "fail", "timestamp changed"
    if got[2] != 0:
        return "note", "same moment, shown with a non-UTC offset"
    if re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z", v):
        return PASS
    return "note", "same moment, but not RFC 3339 with Z"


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
        try:
            if deep_same(parse_wire(v), want):
                return "note", "structured value sent as a JSON string (needs a second parse)"
        except ValueError:
            pass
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
