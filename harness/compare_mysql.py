"""Compare functions that only MySQL needs. Same contract as harness/compare.py.

j is MySQL's own text for the value (CAST(v AS CHAR), TO_BASE64, UNIX_TIMESTAMP ...).
Most failures on MySQL come from one place: values the driver hands over as raw bytes
(binary strings, BIT, GEOMETRY, BIGINT UNSIGNED above 2^63). A server that turns those
bytes into text breaks every byte that isn't valid UTF-8, and one that hands the bytes to
a JSON encoder gets base64 of the decimal digits.
"""

from __future__ import annotations

import base64
import datetime as dt
from decimal import Decimal

from harness import compare as cmp
from harness import compare_pg as pg
from harness import compare_sqlite as sq
from rules import WireNumber

PASS = cmp.PASS


def b64_of(text: str):
    try:
        return base64.b64decode(text, validate=True).decode("ascii")
    except Exception:
        return None


def b64_bytes(text: str):
    try:
        return base64.b64decode(text, validate=True)
    except Exception:
        return None


def looks_raw(v: str) -> bool:
    return b64_bytes(v) is not None or any(ord(c) < 32 or c == "\ufffd" for c in v)


def integer(v, j, value):
    if isinstance(v, str) and v != j and b64_of(v) == j:
        return "fail", "number came back as base64 of its digits"
    return cmp.integer(v, j, value)


def binary(v, j, value):
    if isinstance(v, str) and v != j and "\ufffd" in v:
        return "fail", "bytes sent as text (bytes that aren't UTF-8 replaced, data lost)"
    if isinstance(v, str) and v != j and v.encode("utf-8", "surrogatepass") == value:
        return "fail", "bytes sent as text instead of base64"
    return cmp.byte_string(v, j, value)


def bit(v, j, value):
    """BIT(n): MySQL's own form is the bit string. The number is a faithful second form."""
    if v == j:
        return PASS
    if isinstance(v, WireNumber) and Decimal(v.literal) == int(j, 2):
        return "note", "BIT sent as its number instead of the bit string"
    if isinstance(v, str) and looks_raw(v):
        return "fail", "BIT came back as raw bytes"
    return ("fail", "BIT changed") if isinstance(v, str) else ("fail", f"BIT came back as {cmp.kind(v)}")


def text_or_number(v, j, value):
    """YEAR: the number or the same digits as text."""
    if isinstance(v, WireNumber):
        return PASS if v.literal == j else ("fail", "year changed")
    if v == j:
        return "note", "year sent as a string"
    return "fail", f"year came back as {cmp.kind(v)}"


def boolean(v, j, value):
    """BOOLEAN is TINYINT(1): 1 and 0 are faithful, so is a JSON boolean."""
    if v is value or (isinstance(v, WireNumber) and v.literal == ("1" if value else "0")):
        return PASS
    if v == ("1" if value else "0"):
        return "note", "boolean sent as the string \"1\" or \"0\""
    return "fail", f"boolean came back as {cmp.kind(v)}"


def date(v, j, value):
    return sq.date_text(v, j, j)


def datetime_local(v, j, value):
    """DATETIME has no zone. Same clock time is right; a Z added on the way is a note."""
    return sq.datetime_text(v, j, j)


def timestamp(v, j, value):
    """TIMESTAMP is a moment. j is UNIX_TIMESTAMP(v), so the session time zone can't hide a shift."""
    if not isinstance(v, str):
        return "fail", f"timestamp came back as {cmp.kind(v)}"
    got = cmp.parse_instant(v)
    if got is None:
        return "fail", "timestamp in an unreadable form"
    (y, mo, d, h, mi, s), frac, offset = got
    if offset is None:
        return "note", "timestamp with no offset (the moment can't be checked)"
    when = dt.datetime(y, mo, d, h, mi, s, int((frac or "0").ljust(6, "0")[:6]), tzinfo=dt.timezone.utc)
    when -= dt.timedelta(minutes=offset)
    epoch = Decimal(int(when.timestamp())) + Decimal(when.microsecond) / Decimal(1_000_000)
    if epoch == Decimal(j):
        return PASS
    hours = (epoch - Decimal(j)) / 3600
    if hours == hours.to_integral_value() or (hours * 2) == (hours * 2).to_integral_value():
        return "fail", "timestamp moved by a whole number of hours (session time zone read as UTC)"
    return "fail", "timestamp changed"


def geometry(v, j, value):
    if v == j:
        return PASS
    if isinstance(v, dict) and "type" in v:
        return "note", "GeoJSON instead of the database's text form"
    if isinstance(v, str) and looks_raw(v):
        return "fail", "geometry came back as raw bytes"
    return "fail", "geometry differs from the database's text form"


real = pg.real
