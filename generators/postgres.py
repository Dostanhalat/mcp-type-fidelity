"""Value generators for PostgreSQL (generated tests, same idea as generators/bigquery.py).

Every query returns the value twice:

    SELECT <literal> AS v, <judge(literal)> AS j

v goes through the MCP server's conversion. j is Postgres's own text for the
same value (::text, to_json, encode), which arrives as a plain string.

Session settings that change Postgres's text (TimeZone, IntervalStyle, DateStyle)
are kept out of the picture: timestamptz is judged in UTC with to_char, and the
interval compare reads the numbers out of the text instead of matching it.
"""

from __future__ import annotations

import json
import struct

from generators.bigquery import (
    NULL, WORDS, Gen, bytes_random, bytes_shrink, date_random, date_shrink, date_text, datetime_random,
    datetime_shrink, decimal_random, decimal_shrink, float_random, float_shrink, frac_text, int_shrink,
    json_random, json_shrink, string_random, string_shrink, time_random, time_shrink, time_text,
)
from harness import compare as cmp
from harness import compare_pg as pg

__all__ = ["GENERATORS", "NULL"]


def as_text(lit: str) -> str:
    return f"({lit})::text"


def to_json(lit: str) -> str:
    return f"to_json({lit})::text"


def quoted(text: str, sql_type: str) -> str:
    return "'" + text.replace("'", "''") + "'::" + sql_type


# ---------------------------------------------------------------- integers

def int_gen(name: str, bits: int) -> Gen:
    lo, hi = -(2 ** (bits - 1)), 2 ** (bits - 1) - 1
    edges = [0, 1, -1, lo, hi] + [e for e in (2**31, 2**53 - 1, 2**53, 2**53 + 1, -(2**53) - 1) if lo <= e <= hi]

    def rand(rng):
        b = rng.choice([4, 8, 15, 16, 31, 32, 52, 53, 54, 62, 63])
        b = min(b, bits - 1)
        return rng.randint(max(lo, -(2**b)), min(hi, 2**b))

    return Gen(name, name, lambda v: f"'{v}'::{name}", as_text, cmp.integer, rand, edges=edges, shrink=int_shrink)


SMALLINT = int_gen("SMALLINT", 16)
INTEGER = int_gen("INTEGER", 32)
BIGINT = int_gen("BIGINT", 64)

# ------------------------------------------------------------------ floats


def f32(x: float) -> float:
    return struct.unpack("f", struct.pack("f", x))[0]


def real_random(rng):
    kind = rng.random()
    if kind < 0.4:
        return f32(round(rng.uniform(-1000, 1000), rng.randint(0, 4)))
    if kind < 0.7:
        return f32(rng.uniform(-1, 1) * 10 ** rng.randint(-30, 30))
    return f32(rng.random() * rng.choice([1, 1e-10, 1e15, 1e22]))


REAL = Gen(
    "REAL", "REAL", lambda v: f"'{v!r}'::real", as_text, pg.real, real_random,
    edges=[0.0, -0.0, 1.5, f32(0.1), f32(3.14159), f32(16777216.0), f32(16777217.0), f32(3.4028235e38),
           f32(1e-45), float("nan"), float("inf"), float("-inf")],
    shrink=lambda v: [f32(c) for c in float_shrink(v) if f32(c) != v],
)

DOUBLE = Gen(
    "DOUBLE PRECISION", "DOUBLE PRECISION", lambda v: f"'{v!r}'::double precision", as_text, cmp.floating,
    float_random,
    edges=[0.0, -0.0, 1.5, 0.1, 1e21, 1e22, 1e-7, 123456789012345680.0, 1.7976931348623157e308, 5e-324,
           2.2250738585072014e-308, float("nan"), float("inf"), float("-inf")],
    shrink=float_shrink,
)

# ---------------------------------------------------------------- decimals

NUMERIC = Gen(
    "NUMERIC", "NUMERIC", lambda v: f"'{v}'::numeric", as_text, pg.numeric, decimal_random(40, 20),
    edges=["0", "1", "-1", "0.1", "1.10", "1.000", "123456789.123456789", "0.000000001", "9007199254740993",
           "12345678901234567890123456789.123456789", "9" * 60, "0." + "0" * 40 + "1", "NaN"],
    shrink=lambda v: [] if v == "NaN" else decimal_shrink(v),
)

NUMERIC_10_2 = Gen(
    "NUMERIC(10,2)", "NUMERIC(10,2)", lambda v: f"'{v}'::numeric(10,2)", as_text, pg.numeric,
    decimal_random(8, 2), edges=["0", "0.10", "1.5", "99999999.99", "-99999999.99", "12345678.90"],
    shrink=decimal_shrink,
)

# ------------------------------------------------------------------- bools

BOOLEAN = Gen("BOOLEAN", "BOOLEAN", lambda v: "TRUE" if v else "FALSE", as_text, cmp.boolean,
              lambda rng: rng.random() < 0.5, edges=[True, False])

# ----------------------------------------------------------------- strings


def string_literal(v: str) -> str:
    """Plain ASCII as a normal literal, everything else as U&'' with \\XXXX escapes."""
    if all(32 <= ord(ch) < 127 and ch not in "'\\" for ch in v):
        return f"'{v}'::text"
    parts = []
    for ch in v:
        code = ord(ch)
        if 32 <= code < 127 and ch not in "'\\":
            parts.append(ch)
        elif code <= 0xFFFF:
            parts.append(f"\\{code:04X}")
        else:
            parts.append(f"\\+{code:06X}")
    return "U&'" + "".join(parts) + "'::text"


TEXT = Gen(
    "TEXT", "TEXT", string_literal, lambda lit: lit, cmp.string, string_random,
    edges=["", " ", "a", "null", "NULL", "true", "123", "1e5", "NaN", "{\"a\": 1}", "[1, 2]", "{1,2}", "'", "\"",
           "\\", "\\n", "line1\nline2", "tab\there", "é", "😀", "👩‍💻", "é", "​", "﻿", "\x01",
           "\x7f", "</script>", "a" * 5000],
    shrink=string_shrink,
)

# ------------------------------------------------------------------- bytes

BYTEA = Gen(
    "BYTEA", "BYTEA", lambda v: f"'\\x{v.hex()}'::bytea",
    lambda lit: f"translate(encode({lit}, 'base64'), E'\\n', '')", pg.bytea, bytes_random,
    edges=[b"", b"\x00", b"\xff", b"\x00\xff", b"abc", b"\xfb\xff", b"\x00" * 3, bytes(range(256))],
    shrink=bytes_shrink,
)

# ------------------------------------------------------- dates and times
# date values are (y, m, d) tuples or the strings 'infinity' / '-infinity'


def pg_date_text(d) -> str:
    return d if isinstance(d, str) else date_text(d)


DATE = Gen(
    "DATE", "DATE", lambda d: f"'{pg_date_text(d)}'::date", as_text, pg.date, date_random,
    edges=[(1, 1, 1), (9999, 12, 31), (1970, 1, 1), (1969, 12, 31), (2000, 2, 29), (2024, 2, 29), (1582, 10, 10),
           "infinity", "-infinity"],
    shrink=lambda d: [] if isinstance(d, str) else date_shrink(d),
)

TIME = Gen(
    "TIME", "TIME", lambda t: f"'{time_text(t)}'::time", as_text, pg.time_of_day, time_random,
    edges=[(0, 0, 0, ""), (23, 59, 59, "999999"), (12, 0, 0, "5"), (12, 0, 0, "500"), (12, 0, 0, "000001"),
           (1, 2, 3, "100000"), (0, 0, 0, "001"), (24, 0, 0, "")],
    shrink=time_shrink,
)

# timetz value: time tuple + (offset hours, offset minutes)
ZONES = [(0, 0), (5, 30), (-8, 0), (14, 0), (-12, 0), (1, 0), (5, 45)]


def timetz_text(v) -> str:
    oh, om = v[4], v[5]
    return f"{time_text(v[:4])}{'-' if oh < 0 else '+'}{abs(oh):02d}:{om:02d}"


TIMETZ = Gen(
    "TIMETZ", "TIMETZ", lambda v: f"'{timetz_text(v)}'::timetz", as_text, pg.canonical,
    lambda rng: time_random(rng) + rng.choice(ZONES),
    edges=[(0, 0, 0, "", 0, 0), (12, 0, 0, "5", 5, 30), (23, 59, 59, "999999", -8, 0)],
    shrink=lambda v: [c for c in [(0, 0, 0, "", 0, 0), v[:4] + (0, 0), (0, 0, 0, "") + v[4:], v[:3] + ("",) + v[4:]]
                      if c != v],
)


def ts_text(v) -> str:
    return v if isinstance(v, str) else f"{date_text(v[:3])} {time_text(v[3:])}"


TS_EDGES = [(1, 1, 1, 0, 0, 0, ""), (9999, 12, 31, 23, 59, 59, "999999"), (1970, 1, 1, 0, 0, 0, ""),
            (2024, 2, 29, 12, 0, 0, "5"), (2000, 1, 1, 0, 0, 0, "000001"), (1969, 12, 31, 23, 59, 59, "999"),
            "infinity", "-infinity"]


def ts_shrink(v):
    return [] if isinstance(v, str) else datetime_shrink(v)


TIMESTAMP = Gen(
    "TIMESTAMP", "TIMESTAMP", lambda v: f"'{ts_text(v)}'::timestamp", as_text, pg.timestamp_local,
    datetime_random, edges=TS_EDGES, shrink=ts_shrink,
)


def tstz_literal(v) -> str:
    return f"'{v}'::timestamptz" if isinstance(v, str) else f"'{ts_text(v)}+00'::timestamptz"


def tstz_judge(lit: str) -> str:
    # UTC no matter what the session's TimeZone is; infinity has no fields, so it keeps ::text
    return (f"CASE WHEN isfinite({lit}) THEN to_char({lit} AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS.US') || '+00' "
            f"ELSE ({lit})::text END")


TIMESTAMPTZ = Gen(
    "TIMESTAMPTZ", "TIMESTAMPTZ", tstz_literal, tstz_judge, pg.timestamp_utc, datetime_random,
    edges=TS_EDGES, shrink=ts_shrink,
)

# --------------------------------------------------------------- intervals
# value: (sign_ym, years, months, sign_d, days, sign_t, hours, minutes, seconds, frac)


def interval_random(rng):
    simple = rng.random() < 0.4
    return (
        rng.choice([1, 1, -1]), 0 if simple else rng.randint(0, 9999), 0 if simple else rng.randint(0, 11),
        rng.choice([1, 1, -1]), rng.choice([0, 1, 30, 365, rng.randint(0, 3660000)]),
        rng.choice([1, 1, -1]), rng.choice([0, 1, 23, 24, rng.randint(0, 100000)]), rng.randint(0, 59),
        rng.randint(0, 59), "".join(rng.choice("0123456789") for _ in range(rng.choice([0, 0, 1, 2, 3, 6]))),
    )


def interval_literal(v) -> str:
    s1, y, mo, s2, d, s3, h, mi, s, frac = v
    a = "-" if s1 < 0 else ""
    b = "-" if s2 < 0 else ""
    c = "-" if s3 < 0 else ""
    return f"'{a}{y} years {a}{mo} mons {b}{d} days {c}{h}:{mi:02d}:{s:02d}{frac_text(frac)}'::interval"


def interval_shrink(v):
    zero = (1, 0, 0, 1, 0, 1, 0, 0, 0, "")
    out = [
        zero,
        (1, 0, 0, 1, 0, 1, 0, 0, 0, v[9]),
        (1, 0, 0, 1, 0, 1, 0, 0, 0, v[9][:1]),
        (1, 0, 0, 1, 0, v[5], 0, 0, 0, v[9]),
        (1, 0, 0, 1, 0, v[5], 0, 0, v[8], ""),
        (1, 0, 0, 1, 0, v[5], 0, v[7], 0, ""),
        (1, 0, 0, 1, 0, v[5], v[6], 0, 0, ""),
        (v[0], 0, v[2], 1, 0, 1, 0, 0, 0, ""),
        (v[0], 0, 1, 1, 0, 1, 0, 0, 0, ""),
        (1, 0, 0, v[3], 1, 1, 0, 0, 0, ""),
        (1, 0, 0, 1, 0, v[5], 1, 0, 0, ""),
        (1, 0, 0, 1, 0, v[5], v[6], v[7], v[8], v[9]),
        (1, 0, 0, v[3], v[4], 1, 0, 0, 0, ""),
        (v[0], v[1], v[2], 1, 0, 1, 0, 0, 0, ""),
        (1,) + v[1:3] + (1,) + v[4:5] + (1,) + v[6:],
        v[:9] + ("",),
    ]
    return [c for c in dict.fromkeys(out) if c != v]


INTERVAL = Gen(
    "INTERVAL", "INTERVAL", interval_literal, as_text, pg.interval, interval_random,
    edges=[(1, 0, 0, 1, 0, 1, 0, 0, 0, ""), (1, 1, 2, 1, 3, 1, 4, 5, 6, ""), (1, 0, 0, 1, 0, 1, 0, 0, 0, "5"),
           (1, 0, 0, 1, 0, 1, 0, 0, 0, "000001"), (-1, 1, 2, -1, 3, -1, 4, 5, 6, "5"),
           (1, 0, 0, 1, 0, -1, 0, 0, 0, "5"), (1, 0, 1, 1, 0, 1, 0, 0, 0, ""), (1, 0, 0, 1, 1, 1, 0, 0, 0, ""),
           (1, 0, 0, 1, 0, 1, 24, 0, 0, ""), (1, 1, 0, -1, 1, 1, 0, 0, 0, ""), (1, 0, 0, 1, 30, 1, 0, 0, 0, ""),
           (1, 9999, 11, 1, 0, 1, 0, 0, 0, ""), (1, 0, 0, 1, 0, -1, 0, 5, 0, ""), (-1, 0, 5, 1, 0, 1, 0, 0, 0, "")],
    shrink=interval_shrink,
)

# -------------------------------------------------------------------- uuid


def uuid_text(raw: bytes) -> str:
    h = raw.hex()
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"


UUID = Gen(
    "UUID", "UUID", lambda v: f"'{uuid_text(v)}'::uuid", as_text, pg.canonical,
    lambda rng: bytes(rng.randint(0, 255) for _ in range(16)),
    edges=[bytes(16), b"\xff" * 16, bytes(range(16)), bytes.fromhex("a0eebc999c0b4ef8bb6d6bb9bd380a11")],
    shrink=lambda v: [c for c in [bytes(16), bytes(range(16))] if c != v],
)

# -------------------------------------------------------------------- JSON


class RawJson(str):
    """JSON text sent as written (for numbers Python's json would rewrite)."""


def json_lit(sql_type: str):
    def make(v):
        return quoted(str(v) if isinstance(v, RawJson) else json.dumps(v), sql_type)
    return make


JSON_EDGES = [{}, [], {"a": 1}, {"a": {"b": [1, 2, {"c": None}]}}, [1, "a", True, None], "text", 1, 1.5, True, None,
              RawJson('{"n": 9007199254740993}'), RawJson('{"n": 12345678901234567890}'),
              RawJson('{"n": 0.1234567890123456789}'), RawJson('[1.0, 1.10, 1e2]'), RawJson('{"a": "é😀"}')]


def raw_shrink(v):
    return [] if isinstance(v, RawJson) else json_shrink(v)


JSON = Gen("JSON", "JSON", json_lit("json"), as_text, cmp.json_document, json_random, edges=JSON_EDGES,
           shrink=raw_shrink)
JSONB = Gen("JSONB", "JSONB", json_lit("jsonb"), as_text, cmp.json_document, json_random, edges=JSON_EDGES,
            shrink=raw_shrink)

# ------------------------------------------------------------------ arrays
# elements may be None (a NULL inside the array)


def int_array_literal(sql_type: str):
    def make(v):
        if not v:
            return f"'{{}}'::{sql_type}"
        return "ARRAY[" + ", ".join("NULL" if x is None else str(x) for x in v) + f"]::{sql_type}"
    return make


def int_array_random(limit: int):
    def make(rng):
        def one():
            if rng.random() < 0.1:
                return None
            return rng.choice([0, 1, -1, limit, -limit, rng.randint(-1000, 1000), rng.randint(-limit, limit)])
        return tuple(one() for _ in range(rng.choice([0, 1, 2, 3, 10, 50])))
    return make


def pg_array_shrink(v):
    v = tuple(v)
    out = [(), (0,), (None,)]
    if len(v) > 1:
        out += [v[: len(v) // 2], v[len(v) // 2:], v[1:], v[:-1]]
    out += [(x,) for x in v]
    return [c for c in dict.fromkeys(out) if c != v and len(c) <= len(v)]


INT_ARRAY = Gen(
    "INTEGER[]", "INTEGER[]", int_array_literal("integer[]"), to_json, cmp.json_value,
    int_array_random(2**31 - 1), edges=[(), (0,), (1, 2, 3), (None,), (1, None, 3), (2**31 - 1, -(2**31))],
    shrink=pg_array_shrink,
)

BIGINT_ARRAY = Gen(
    "BIGINT[]", "BIGINT[]", int_array_literal("bigint[]"), to_json, cmp.json_value,
    int_array_random(2**63 - 1), edges=[(), (0,), (2**53 + 1,), (2**63 - 1, -(2**63) + 1), (1, None)],
    shrink=pg_array_shrink,
)


def text_array_literal(v):
    if not v:
        return "'{}'::text[]"
    return "ARRAY[" + ", ".join("NULL" if x is None else string_literal(x) for x in v) + "]::text[]"


TEXT_ARRAY = Gen(
    "TEXT[]", "TEXT[]", text_array_literal, to_json, cmp.json_value,
    lambda rng: tuple(None if rng.random() < 0.1 else rng.choice(WORDS + [string_random(rng)])
                      for _ in range(rng.choice([0, 1, 2, 3, 8]))),
    edges=[(), ("",), ("a", "b"), ("null",), ("NULL",), (None,), ("a", None), ("{}",), ("a,b",), ("",) * 3],
    shrink=lambda v: [c for c in dict.fromkeys(
        [(), ("a",), (None,)] + ([tuple(v[: len(v) // 2]), tuple(v[1:]), tuple(v[:-1])] if len(v) > 1 else [])
        + [(x,) for x in v]) if c != tuple(v) and len(c) <= len(v)],
)

NUMERIC_ARRAY = Gen(
    "NUMERIC[]", "NUMERIC[]",
    lambda v: "ARRAY[" + ", ".join(f"'{x}'" for x in v) + "]::numeric[]" if v else "'{}'::numeric[]",
    to_json, cmp.json_value,
    lambda rng: tuple(decimal_random(20, 10)(rng) for _ in range(rng.choice([0, 1, 2, 5]))),
    edges=[(), ("0",), ("1.10", "2.5"), ("12345678901234567890.123456789",)],
    shrink=lambda v: [c for c in dict.fromkeys([(), ("0",), tuple(v[:1]), tuple(v[1:])]) if c != tuple(v)],
)

# two dimensions: value is a tuple of equal-length rows
INT_ARRAY_2D = Gen(
    "INTEGER[][]", "INTEGER[]",
    lambda v: "ARRAY[" + ", ".join("[" + ", ".join(str(x) for x in row) + "]" for row in v) + "]::integer[]",
    to_json, cmp.json_value,
    lambda rng: (lambda w: tuple(tuple(rng.randint(-100, 100) for _ in range(w))
                                 for _ in range(rng.randint(1, 3))))(rng.randint(1, 3)),
    edges=[((1, 2), (3, 4)), ((1,),), ((1, 2, 3),), ((1,), (2,), (3,))],
    shrink=lambda v: [c for c in dict.fromkeys([((0,),), ((1, 2), (3, 4)), tuple(v[:1])]) if c != tuple(v)],
)

# ------------------------------------------------------------------ ranges
# value: (lower or None, upper or None), lower < upper; None is unbounded; 'empty' is the empty range


def int_range_random(rng):
    a, b = sorted([rng.randint(-1000, 1000), rng.randint(-1000, 1000)])
    b = b + 1 if a == b else b
    roll = rng.random()
    return (None, b) if roll < 0.15 else (a, None) if roll < 0.3 else (None, None) if roll < 0.35 else (a, b)


def range_literal(sql_type: str, show):
    def make(v):
        if v == "empty":
            return f"'empty'::{sql_type}"
        lo = show(v[0]) if v[0] is not None else ""
        hi = show(v[1]) if v[1] is not None else ""
        return f"'[{lo},{hi})'::{sql_type}"
    return make


def range_shrink(simple):
    def make(v):
        if v == "empty":
            return []
        return [c for c in dict.fromkeys([simple, (v[0], None), (None, v[1]), (None, None)]) if c != v]
    return make


INT4RANGE = Gen(
    "INT4RANGE", "INT4RANGE", range_literal("int4range", str), as_text, pg.canonical, int_range_random,
    edges=[(1, 5), (0, 1), (None, 5), (1, None), (None, None), "empty", (-(2**31), 2**31 - 1)],
    shrink=range_shrink((1, 5)),
)


def date_range_random(rng):
    a, b = sorted([date_random(rng), date_random(rng)])
    if a == b:
        a, b = (2000, 1, 1), (2000, 1, 2)
    roll = rng.random()
    return (None, b) if roll < 0.15 else (a, None) if roll < 0.3 else (None, None) if roll < 0.35 else (a, b)


DATERANGE = Gen(
    "DATERANGE", "DATERANGE", range_literal("daterange", date_text), as_text, pg.canonical, date_range_random,
    edges=[((2024, 1, 1), (2024, 2, 1)), ((2024, 1, 1), None), (None, (2024, 1, 1)), (None, None), "empty"],
    shrink=range_shrink(((2000, 1, 1), (2000, 1, 2))),
)

# ----------------------------------------------------------------- network


def inet_random(rng):
    if rng.random() < 0.7:
        addr = ".".join(str(rng.randint(0, 255)) for _ in range(4))
        return addr if rng.random() < 0.5 else f"{addr}/{rng.choice([8, 16, 24, 31, 32])}"
    groups = [f"{rng.randint(0, 65535):x}" for _ in range(8)]
    addr = ":".join(groups)
    return addr if rng.random() < 0.5 else f"{addr}/{rng.choice([48, 64, 128])}"


def output_text(lit: str) -> str:
    """The type's own output text. inet::text always adds the mask; the output function does not."""
    return f"(to_json({lit}) #>> '{{}}')"


INET = Gen(
    "INET", "INET", lambda v: f"'{v}'::inet", output_text, pg.inet, inet_random,
    edges=["192.168.1.1", "192.168.1.1/24", "10.0.0.0/8", "0.0.0.0", "255.255.255.255", "::1", "2001:db8::1/64",
           "::ffff:192.168.1.1"],
    shrink=lambda v: [c for c in ["1.2.3.4", "1.2.3.4/24", "::1", v.split("/")[0]] if c != v],
)


def cidr_random(rng):
    bits = rng.choice([8, 16, 24, 32])
    octets = [rng.randint(0, 255) if i < bits // 8 else 0 for i in range(4)]
    return ".".join(map(str, octets)) + f"/{bits}"


CIDR = Gen(
    "CIDR", "CIDR", lambda v: f"'{v}'::cidr", as_text, pg.canonical, cidr_random,
    edges=["192.168.1.0/24", "10.0.0.0/8", "0.0.0.0/0", "192.168.1.1/32", "2001:db8::/32"],
    shrink=lambda v: [c for c in ["10.0.0.0/8", "1.2.3.4/32"] if c != v],
)

MACADDR = Gen(
    "MACADDR", "MACADDR", lambda v: f"'{v.hex(':')}'::macaddr", as_text, pg.macaddr,
    lambda rng: bytes(rng.randint(0, 255) for _ in range(6)),
    edges=[bytes(6), b"\xff" * 6, bytes.fromhex("08002b010203")],
    shrink=lambda v: [c for c in [bytes(6), bytes.fromhex("010203040506")] if c != v],
)

# ---------------------------------------------------------- bits and points

VARBIT = Gen(
    "BIT VARYING", "BIT VARYING", lambda v: f"B'{v}'::bit varying", as_text, pg.canonical,
    lambda rng: "".join(rng.choice("01") for _ in range(rng.choice([1, 2, 7, 8, 9, 16, 33, 64, 65]))),
    edges=["", "0", "1", "10101010", "000000001", "1" * 64],
    shrink=lambda v: [c for c in dict.fromkeys(["0", "1", v[: len(v) // 2], v[1:], v[:-1]]) if c and c != v],
)

POINT = Gen(
    "POINT", "POINT", lambda v: f"point({v[0]!r}, {v[1]!r})", as_text, pg.canonical,
    lambda rng: (round(rng.uniform(-1000, 1000), rng.randint(0, 6)), round(rng.uniform(-1000, 1000), rng.randint(0, 6))),
    edges=[(0.0, 0.0), (1.5, 2.0), (-122.4194, 37.7749), (1e20, 1e-20)],
    shrink=lambda v: [c for c in [(0.0, 0.0), (1.5, 2.0), (v[0], 0.0), (0.0, v[1])] if c != v],
)

GENERATORS = [SMALLINT, INTEGER, BIGINT, REAL, DOUBLE, NUMERIC, NUMERIC_10_2, BOOLEAN, TEXT, BYTEA, DATE, TIME,
              TIMETZ, TIMESTAMP, TIMESTAMPTZ, INTERVAL, UUID, JSON, JSONB, INT_ARRAY, BIGINT_ARRAY, TEXT_ARRAY,
              NUMERIC_ARRAY, INT_ARRAY_2D, INT4RANGE, DATERANGE, INET, CIDR, MACADDR, VARBIT, POINT]
