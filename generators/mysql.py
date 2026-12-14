"""Value generators for MySQL (same idea as generators/bigquery.py).

Literal mode covers what a CAST can produce. Types that only exist as a declared column
(TIMESTAMP, BIT, YEAR, ENUM, SET, TINYINT(1), GEOMETRY) set `column` and `table_only`, so
they run in table mode only:  python -m harness.generate --server toolbox-mysql --mode table
"""

from __future__ import annotations

import copy
import json

from generators.bigquery import (
    NULL, Gen, bytes_random, bytes_shrink, date_random, date_shrink, date_text, datetime_random, datetime_shrink,
    decimal_random, decimal_shrink, float_random, float_shrink, frac_text, int_shrink, json_random, json_shrink,
    string_random, string_shrink, time_text,
)
from harness import compare as cmp
from harness import compare_mysql as my
from harness import compare_pg as pg

__all__ = ["GENERATORS", "NULL"]


def as_char(lit: str) -> str:
    return f"CAST({lit} AS CHAR)"


def column(gen: Gen, name: str, sql_column: str, table_only: bool = False) -> Gen:
    out = copy.copy(gen)
    out.name, out.column, out.table_only = name, sql_column, table_only
    return out


def text_literal(v: str) -> str:
    """Any string, with no escaping rules to get wrong: the UTF-8 bytes in hex."""
    return f"CONVERT(X'{v.encode('utf-8').hex()}' USING utf8mb4)" if v else "CAST('' AS CHAR)"


# ---------------------------------------------------------------- integers

def int_random(rng):
    bits = rng.choice([4, 8, 16, 31, 32, 52, 53, 54, 62, 63])
    return rng.randint(-(2**bits), 2**bits - 1)


BIGINT = Gen(
    "BIGINT", "SIGNED", lambda v: f"CAST('{v}' AS SIGNED)", as_char, my.integer, int_random,
    edges=[0, 1, -1, 2**31, 2**53 - 1, 2**53, 2**53 + 1, -(2**53) - 1, 2**63 - 1, -(2**63)], shrink=int_shrink,
)

UNSIGNED = Gen(
    "BIGINT UNSIGNED", "UNSIGNED", lambda v: f"CAST('{v}' AS UNSIGNED)", as_char, my.integer,
    lambda rng: rng.choice([rng.randint(0, 2**63 - 1), rng.randint(2**63, 2**64 - 1)]),
    edges=[0, 1, 2**53 + 1, 2**63 - 1, 2**63, 2**64 - 1], shrink=lambda v: [c for c in int_shrink(v) if c >= 0] + ([2**63] if v > 2**63 else []),
)

TINYINT = column(Gen("TINYINT", "SIGNED", lambda v: f"CAST('{v}' AS SIGNED)", as_char, my.integer,
                     lambda rng: rng.randint(-128, 127), edges=[0, 1, -1, 127, -128], shrink=int_shrink),
                 "TINYINT", "TINYINT", table_only=True)

BOOLEAN = column(Gen("BOOLEAN", "SIGNED", lambda v: "TRUE" if v else "FALSE", as_char, my.boolean,
                     lambda rng: rng.random() < 0.5, edges=[True, False]),
                 "BOOLEAN", "BOOLEAN", table_only=True)

YEAR = column(Gen("YEAR", "SIGNED", str, as_char, my.text_or_number, lambda rng: rng.randint(1901, 2155),
                  edges=[1901, 2000, 2024, 2155], shrink=lambda v: [2000] if v != 2000 else []),
              "YEAR", "YEAR", table_only=True)

# -------------------------------------------------------------- floats


def double_random(rng):
    return next(x for x in iter(lambda: float_random(rng), None) if x == x and abs(x) != float("inf"))


DOUBLE = Gen(
    "DOUBLE", "DOUBLE", lambda v: f"CAST({v!r} AS DOUBLE)", as_char, cmp.floating, double_random,
    edges=[0.0, 1.5, 0.1, 1e21, 1e22, 1e-7, 123456789012345680.0, 1.7976931348623157e308, 2.2250738585072014e-308],
    shrink=lambda v: [c for c in float_shrink(v) if c == c and abs(c) != float("inf")],
)

FLOAT = Gen(
    "FLOAT", "FLOAT", lambda v: f"CAST({v!r} AS FLOAT)", as_char, my.real,
    lambda rng: pg.f32(round(rng.uniform(-1e6, 1e6), rng.randint(0, 4))),
    edges=[0.0, 1.5, pg.f32(0.1), pg.f32(3.14159), pg.f32(16777216.0), pg.f32(1e30)],
    shrink=lambda v: [pg.f32(c) for c in (0.0, 1.5, round(v)) if pg.f32(c) != v],
)

# ------------------------------------------------------------- decimals

DECIMAL = Gen(
    "DECIMAL(65,30)", "DECIMAL(65,30)", lambda v: f"CAST('{v}' AS DECIMAL(65,30))", as_char, cmp.decimal,
    decimal_random(30, 30),
    edges=["0", "1", "-1", "0.1", "123456789.123456789", "9007199254740993", "12345678901234567890123456789.123456789"],
    shrink=decimal_shrink,
)

DECIMAL_10_2 = Gen(
    "DECIMAL(10,2)", "DECIMAL(10,2)", lambda v: f"CAST('{v}' AS DECIMAL(10,2))", as_char, cmp.decimal,
    decimal_random(8, 2), edges=["0", "0.10", "1.5", "99999999.99", "-99999999.99"], shrink=decimal_shrink,
)

# ----------------------------------------------------------------- text

TEXT = Gen(
    "VARCHAR", "CHAR", text_literal, as_char, cmp.string, string_random,
    edges=["", " ", "a", "null", "true", "123", "1e5", "\"quoted\"", "{\"a\": 1}", "[1, 2]", "'", "\\", "\\n",
           "line1\nline2", "tab\there", "é", "😀", "👩‍💻", "​", "\x01", "</script>", "a" * 3000],
    shrink=string_shrink,
)

ENUM = column(Gen("ENUM", "CHAR", text_literal, as_char, cmp.string,
                  lambda rng: rng.choice(["small", "medium", "large", "x-large", ""]),
                  edges=["small", "x-large", ""], shrink=lambda v: ["small"] if v != "small" else []),
              "ENUM", "ENUM('small','medium','large','x-large','')", table_only=True)

SET = column(Gen("SET", "CHAR", text_literal, as_char, cmp.string,
                 lambda rng: ",".join(x for x in ("read", "write", "admin") if rng.random() < 0.5),
                 edges=["", "read", "read,write,admin"], shrink=lambda v: ["read"] if v != "read" else []),
             "SET", "SET('read','write','admin')", table_only=True)

# ---------------------------------------------------------------- bytes


def b64(lit: str) -> str:
    return f"REPLACE(TO_BASE64({lit}), '\\n', '')"


VARBINARY = Gen(
    "VARBINARY", "BINARY", lambda v: f"X'{v.hex()}'" if v else "CAST('' AS BINARY)", b64, my.binary, bytes_random,
    edges=[b"", b"\x00", b"\xff", b"\x00\xff", b"abc", b"\xc3\xa9", b"\xfb\xff", bytes(range(256))],
    shrink=bytes_shrink,
)

BLOB = column(VARBINARY, "BLOB", "BLOB")

BIT = column(Gen("BIT(16)", "BINARY", lambda v: f"b'{v}'", lambda lit: f"BIN({lit} + 0)", my.bit,
                 lambda rng: bin(rng.randint(1, 2**16 - 1))[2:],
                 edges=["1", "0", "10101010", "1111111111111111", "100000000"],
                 shrink=lambda v: [c for c in ("1", "10", v[:len(v) // 2]) if c and c != v]),
             "BIT(16)", "BIT(16)", table_only=True)

# ------------------------------------------------------- dates and times


def mysql_date_random(rng):
    d = date_random(rng)
    return d if d[0] >= 1000 else (1000 + d[0] % 9000, d[1], d[2])


DATE = Gen(
    "DATE", "DATE", lambda d: f"CAST('{date_text(d)}' AS DATE)", as_char, my.date, mysql_date_random,
    edges=[(1000, 1, 1), (9999, 12, 31), (1970, 1, 1), (2000, 2, 29), (2024, 2, 29)],
    shrink=lambda d: [c for c in date_shrink(d) if c[0] >= 1000],
)

TIME = Gen(
    "TIME", "TIME(6)", lambda t: f"CAST('{t}' AS TIME(6))", as_char, cmp.time_of_day,
    lambda rng: f"{'-' if rng.random() < 0.15 else ''}{rng.randint(0, 838)}:{rng.randint(0, 59):02d}:"
                f"{rng.randint(0, 59):02d}{frac_text(rng.choice(['', '5', '123456']))}",
    edges=["00:00:00", "12:34:56.5", "23:59:59.999999", "24:00:00", "838:59:59", "-838:59:59", "-00:00:01"],
    shrink=lambda t: [c for c in ("00:00:00", "12:00:00", t.split(".")[0]) if c != t],
)


def mysql_datetime_random(rng):
    v = datetime_random(rng)
    return v if v[0] >= 1000 else (1000 + v[0] % 9000,) + v[1:]


def dt_text(v) -> str:
    return f"{date_text(v[:3])} {time_text(v[3:])}"


DATETIME = Gen(
    "DATETIME", "DATETIME(6)", lambda v: f"CAST('{dt_text(v)}' AS DATETIME(6))", as_char, my.datetime_local,
    mysql_datetime_random,
    edges=[(1000, 1, 1, 0, 0, 0, ""), (9999, 12, 31, 23, 59, 59, "999999"), (2024, 2, 29, 12, 0, 0, "5"),
           (1970, 1, 1, 0, 0, 0, "")],
    shrink=lambda v: [c for c in datetime_shrink(v) if c[0] >= 1000],
)


def timestamp_random(rng):
    v = datetime_random(rng)
    return (1971 + v[0] % 66,) + v[1:]


TIMESTAMP = column(Gen(
    "TIMESTAMP", "DATETIME(6)", lambda v: f"CAST('{dt_text(v)}' AS DATETIME(6))",
    lambda lit: f"CAST(UNIX_TIMESTAMP({lit}) AS CHAR)", my.timestamp, timestamp_random,
    edges=[(1971, 1, 1, 0, 0, 0, ""), (2024, 1, 1, 12, 0, 0, ""), (2024, 7, 1, 12, 0, 0, "5"),
           (2037, 12, 31, 23, 59, 59, "999999")],
    shrink=lambda v: [c for c in datetime_shrink(v) if 1971 <= c[0] <= 2037]),
    "TIMESTAMP", "TIMESTAMP(6)", table_only=True)

# ----------------------------------------------------------------- JSON


class RawJson(str):
    """JSON text sent as written (for numbers Python's json would rewrite)."""


def json_literal(v) -> str:
    text = str(v) if isinstance(v, RawJson) else json.dumps(v)
    return f"CAST({text_literal(text)} AS JSON)"


JSON = Gen(
    "JSON", "JSON", json_literal, as_char, cmp.json_document, json_random,
    edges=[{}, [], {"a": 1}, {"a": {"b": [1, 2, {"c": None}]}}, [1, "a", True, None], "text", 1, 1.5, True, None,
           RawJson('{"n": 9007199254740993}'), RawJson('{"n": 12345678901234567890}'), RawJson('[1.0, 1.10]'),
           RawJson('{"a": "é😀"}')],
    shrink=lambda v: [] if isinstance(v, RawJson) else json_shrink(v),
)

# ------------------------------------------------------------- geometry

GEOMETRY = column(Gen(
    "POINT", "BINARY", lambda v: f"ST_GeomFromText('POINT({v[0]!r} {v[1]!r})')", lambda lit: f"ST_AsText({lit})",
    my.geometry, lambda rng: (round(rng.uniform(-180, 180), 4), round(rng.uniform(-90, 90), 4)),
    edges=[(0.0, 0.0), (1.5, 2.0), (-122.4194, 37.7749)],
    shrink=lambda v: [c for c in [(0.0, 0.0), (1.5, 2.0)] if c != v]),
    "POINT", "POINT", table_only=True)

GENERATORS = [BIGINT, UNSIGNED, TINYINT, BOOLEAN, YEAR, DOUBLE, FLOAT, DECIMAL, DECIMAL_10_2, TEXT, ENUM, SET,
              VARBINARY, BLOB, BIT, DATE, TIME, DATETIME, TIMESTAMP, JSON, GEOMETRY]
