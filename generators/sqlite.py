"""Value generators for SQLite (same idea as generators/bigquery.py).

SQLite has no real column types, only storage classes, so two things differ here:

  * every judge value starts with '~' (see harness/compare_sqlite.py)
  * some generators set `column`, a declared type name such as DATE or BOOLEAN. In table
    mode they get CREATE TABLE (v DATE) and INSERT instead of CREATE TABLE AS SELECT,
    because a driver may convert by declared type name and no literal can show that.
"""

from __future__ import annotations

import copy
import json

from generators.bigquery import (
    NULL, Gen, bytes_random, bytes_shrink, date_random, date_shrink, date_text, datetime_random,
    datetime_shrink, float_random, float_shrink, int_shrink, json_random, json_shrink, string_random,
    string_shrink, time_text,
)
from harness import compare as cmp
from harness import compare_sqlite as sq

__all__ = ["GENERATORS", "NULL"]


def sealed(expr: str) -> str:
    return f"'{sq.SEAL}' || {expr}"


def as_text(lit: str) -> str:
    return sealed(f"CAST({lit} AS TEXT)")


def with_column(gen: Gen, name: str, column: str) -> Gen:
    out = copy.copy(gen)
    out.name, out.column = name, column
    return out


# ---------------------------------------------------------------- integers

def int_random(rng):
    bits = rng.choice([4, 8, 16, 31, 32, 52, 53, 54, 62, 63])
    return rng.randint(-(2**bits), 2**bits - 1)


INTEGER = Gen(
    "INTEGER", "INTEGER", lambda v: f"CAST('{v}' AS INTEGER)", as_text, sq.unseal(cmp.integer), int_random,
    edges=[0, 1, -1, 2**31, 2**53 - 1, 2**53, 2**53 + 1, -(2**53) - 1, 2**63 - 1, -(2**63)],
    shrink=int_shrink,
)

# ------------------------------------------------------------------- reals


def real_literal(v: float) -> str:
    if v == float("inf"):
        return "9e999"
    if v == float("-inf"):
        return "-9e999"
    return repr(v)


REAL = Gen(
    "REAL", "REAL", real_literal, as_text, sq.unseal(cmp.floating),
    lambda rng: next(x for x in iter(lambda: float_random(rng), None) if x == x),
    edges=[0.0, -0.0, 1.5, 0.1, 1e21, 1e22, 1e-7, 123456789012345680.0, 1.7976931348623157e308, 5e-324,
           float("inf"), float("-inf")],
    shrink=lambda v: [c for c in float_shrink(v) if c == c],
)

# -------------------------------------------------------------------- text


def string_literal(v: str) -> str:
    """Printable text as a quoted literal, control characters through char()."""
    if v == "":
        return "''"
    parts, run = [], ""
    for ch in v:
        if ord(ch) < 32 or ord(ch) == 127:
            if run:
                parts.append("'" + run + "'")
                run = ""
            parts.append(f"char({ord(ch)})")
        else:
            run += "''" if ch == "'" else ch
    if run:
        parts.append("'" + run + "'")
    return parts[0] if len(parts) == 1 and parts[0].startswith("'") else "(" + " || ".join(parts) + ")"


TEXT = Gen(
    "TEXT", "TEXT", string_literal, lambda lit: sealed(lit), sq.unseal(sq.text), string_random,
    edges=["", " ", "a", "null", "NULL", "true", "false", "123", "94105", "007", "1e5", "-0", "1.50", "NaN",
           "\"quoted\"", "{\"a\": 1}", "{}", "[1, 2]", "[]", "'", "\\", "line1\nline2", "tab\there", "é", "😀",
           "​", "\x01", "</script>", " 12 ", "a" * 5000],
    shrink=string_shrink,
)

# -------------------------------------------------------------------- blob

BLOB = Gen(
    "BLOB", "BLOB", lambda v: f"x'{v.hex()}'", lambda lit: sealed(f"hex({lit})"), sq.unseal(sq.blob), bytes_random,
    edges=[b"", b"\x00", b"\xff", b"\x00\xff", b"abc", b"123", b"null", b"{}", b"\xfb\xff", bytes(range(256))],
    shrink=bytes_shrink,
)

# -------------------------------------------------------------------- JSON
# json() returns minified JSON text. Handing that to the client as JSON is the intended behaviour.


class RawJson(str):
    """JSON text sent as written (for numbers Python's json would rewrite)."""


def json_literal(v) -> str:
    text = str(v) if isinstance(v, RawJson) else json.dumps(v)
    return "json('" + text.replace("'", "''") + "')"


JSON = Gen(
    "JSON", "TEXT", json_literal, lambda lit: sealed(lit), sq.unseal(cmp.json_document), json_random,
    edges=[{}, [], {"a": 1}, {"a": {"b": [1, 2, {"c": None}]}}, [1, "a", True, None],
           RawJson('{"n": 9007199254740993}'), RawJson('{"n": 12345678901234567890}'),
           RawJson('{"n": 0.1234567890123456789}'), RawJson('{"a": "é😀"}')],
    shrink=lambda v: [] if isinstance(v, RawJson) else json_shrink(v),
)

# ------------------------------------------------- declared column types
# In literal mode these are ordinary INTEGER, REAL and TEXT values. In table mode the
# column is declared with the type name, the way people write their schemas.

BOOLEAN = with_column(
    Gen("BOOLEAN", "INTEGER", lambda v: "TRUE" if v else "FALSE", as_text, sq.unseal(sq.boolean),
        lambda rng: rng.random() < 0.5, edges=[True, False]),
    "BOOLEAN", "BOOLEAN")

DATE = with_column(
    Gen("DATE", "TEXT", string_literal, lambda lit: sealed(lit), sq.unseal(sq.date_text),
        lambda rng: date_text(date_random(rng)),
        edges=["2024-01-01", "0001-01-01", "9999-12-31", "1970-01-01", "2024-02-29", "2024-02-30", "24-1-1",
               "not a date", ""],
        shrink=lambda v: [c for c in ["2000-01-01", v[:4] + "-01-01"] if c != v and len(v) == 10]),
    "DATE", "DATE")


def datetime_value(rng):
    v = datetime_random(rng)
    return f"{date_text(v[:3])} {time_text(v[3:])}"


DATETIME_EDGES = ["2024-01-01 12:34:56", "2024-01-01 00:00:00", "2024-01-01 12:34:56.5", "2024-01-01 12:34:56.123456",
                  "2024-01-01T12:34:56", "2024-01-01T12:34:56Z", "2024-01-01 12:34:56+05:30", "2024-01-01",
                  "0001-01-01 00:00:00", "9999-12-31 23:59:59", "not a datetime", ""]


def datetime_shrinks(v):
    return [c for c in ["2000-01-01 00:00:00", v[:19], v[:10] + " 00:00:00"] if c != v and len(v) >= 19]


DATETIME = with_column(
    Gen("DATETIME", "TEXT", string_literal, lambda lit: sealed(lit), sq.unseal(sq.datetime_text), datetime_value,
        edges=DATETIME_EDGES, shrink=datetime_shrinks),
    "DATETIME", "DATETIME")

TIMESTAMP = with_column(DATETIME, "TIMESTAMP", "TIMESTAMP")


def decimal_value(rng):
    return f"{rng.randint(-99999999, 99999999)}.{rng.randint(0, 99):02d}"


DECIMAL = with_column(
    Gen("DECIMAL(10,2)", "REAL", lambda v: v, as_text, sq.unseal(sq.real_number), decimal_value,
        edges=["0.00", "1.10", "1.50", "0.10", "99999999.99", "-99999999.99", "12345678.90"],
        shrink=lambda v: [c for c in ["0.00", "1.10", "1.50"] if c != v]),
    "DECIMAL(10,2)", "DECIMAL(10,2)")

VARCHAR = with_column(TEXT, "VARCHAR(50)", "VARCHAR(50)")

GENERATORS = [INTEGER, REAL, TEXT, BLOB, JSON, BOOLEAN, DATE, DATETIME, TIMESTAMP, DECIMAL, VARCHAR]
