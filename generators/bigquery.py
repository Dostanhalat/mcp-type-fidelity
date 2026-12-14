"""Value generators for BigQuery (report v1: generated tests).

v0 checks one hand-picked value per type. v1 makes hundreds of values per type
and lets the database be the judge: every query returns the value twice,

    SELECT <literal> AS v, <judge(literal)> AS j

v goes through the MCP server's normal conversion. j is the database's own
text for the same value (CAST AS STRING, TO_JSON_STRING ...), which reaches us
as a plain string, the one type every server gets right. A compare function
per type then says whether v still holds what j holds.

Each type is one Gen:
  edges     values that tend to break things, always tested
  random    one random value
  literal   value -> SQL literal
  judge     SQL literal -> SQL expression giving the database's own text
  compare   (v, j, value) -> (outcome, reason)       see harness/compare.py
  shrink    value -> simpler values to try when a value fails
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Callable

from harness import compare as cmp

NULL = object()          # marks "SQL NULL of this type"


@dataclass
class Gen:
    name: str
    sql_type: str
    literal: Callable[[object], str]
    judge: Callable[[str], str]
    compare: Callable
    random: Callable[[random.Random], object]
    edges: list = field(default_factory=list)
    shrink: Callable[[object], list] = lambda value: []
    nullable: bool = True

    def to_sql(self, value) -> str:
        return f"CAST(NULL AS {self.sql_type})" if value is NULL else self.literal(value)


def cast_string(lit: str) -> str:
    return f"CAST({lit} AS STRING)"


def to_json(lit: str) -> str:
    return f"TO_JSON_STRING({lit})"


# ---------------------------------------------------------------- integers

INT_MAX = 2**63 - 1
INT_MIN = -(2**63)


def int_random(rng):
    bits = rng.choice([4, 8, 16, 31, 32, 52, 53, 54, 62, 63])
    return rng.randint(max(INT_MIN, -(2**bits)), min(INT_MAX, 2**bits))


def int_shrink(v):
    out = [0, 1, -1, 2**53, 2**53 + 1, -(2**53) - 1, v // 2, v // 10, v - 1 if v > 0 else v + 1]
    return [c for c in dict.fromkeys(out) if abs(c) < abs(v)]


def int_literal(v):
    # -2^63 has no direct literal in BigQuery (the parser reads 2^63 first)
    return "(-9223372036854775807 - 1)" if v == INT_MIN else str(v)


INT64 = Gen(
    "INT64", "INT64", int_literal, cast_string, cmp.integer, int_random,
    edges=[0, 1, -1, 2**31, 2**53 - 1, 2**53, 2**53 + 1, -(2**53) - 1, INT_MAX, INT_MIN],
    shrink=int_shrink,
)

# ------------------------------------------------------------------ floats


def float_random(rng):
    kind = rng.random()
    if kind < 0.3:
        return round(rng.uniform(-1000, 1000), rng.randint(0, 6))
    if kind < 0.6:
        return rng.uniform(-1, 1) * 10 ** rng.randint(-300, 300)
    return rng.random() * rng.choice([1, 1e-10, 1e15, 1e22])


def float_shrink(v):
    if v != v or v in (float("inf"), float("-inf")):
        return []
    out = [0.0, 1.0, -1.0, 0.5, float(int(v)) if abs(v) < 1e18 else 1e18, round(v, 3), v / 2]
    return [c for c in dict.fromkeys(out) if c != v]


FLOAT64 = Gen(
    "FLOAT64", "FLOAT64", lambda v: f"CAST('{v!r}' AS FLOAT64)", cast_string, cmp.floating, float_random,
    edges=[0.0, -0.0, 1.5, 0.1, 1e21, 1e22, 1e-7, 123456789012345680.0, 1.7976931348623157e308,
           5e-324, 2.2250738585072014e-308, float("nan"), float("inf"), float("-inf")],
    shrink=float_shrink,
)

# ---------------------------------------------------------------- decimals


def decimal_random(int_digits: int, frac_digits: int):
    def make(rng):
        i = rng.randint(0, int_digits)
        f = rng.randint(0, frac_digits)
        whole = "".join(rng.choice("0123456789") for _ in range(i)).lstrip("0") or "0"
        frac = "".join(rng.choice("0123456789") for _ in range(f))
        sign = "-" if rng.random() < 0.3 else ""
        return sign + whole + ("." + frac if frac else "")
    return make


def decimal_shrink(v):
    sign = "-" if v.startswith("-") else ""
    body = v.lstrip("-")
    whole, _, frac = body.partition(".")
    out = ["0", "1", "0.1"]
    if sign:
        out.append(body)
    if frac:
        out += [sign + whole, sign + whole + "." + frac[: len(frac) // 2], sign + whole + "." + frac[:-1]]
    if len(whole) > 1:
        out += [sign + whole[len(whole) // 2:].lstrip("0") + ("." + frac if frac else ""),
                sign + whole[1:].lstrip("0") + ("." + frac if frac else "")]
    out = [c.rstrip(".") if "." in c else c for c in out]
    return [c for c in dict.fromkeys(out) if c not in (v, "", "-") and not c.startswith(".") and not c.startswith("-.")]


NUMERIC = Gen(
    "NUMERIC", "NUMERIC", lambda v: f"NUMERIC '{v}'", cast_string, cmp.decimal, decimal_random(29, 9),
    edges=["0", "1", "-1", "0.1", "1.10", "123456789.123456789", "0.000000001",
           "99999999999999999999999999999.999999999", "-99999999999999999999999999999.999999999",
           "9007199254740993", "12345678901234567890123456789.123456789"],
    shrink=decimal_shrink,
)

BIGNUMERIC = Gen(
    "BIGNUMERIC", "BIGNUMERIC", lambda v: f"BIGNUMERIC '{v}'", cast_string, cmp.decimal, decimal_random(38, 38),
    edges=["0", "0.1", "0." + "0" * 37 + "1", "1" * 38 + "." + "1" * 38,
           "578960446186580977117854925043439539266.34992332820282019728792003956564819967",
           "-578960446186580977117854925043439539266.34992332820282019728792003956564819968"],
    shrink=decimal_shrink,
)

# ------------------------------------------------------------------- bools

BOOL = Gen("BOOL", "BOOL", lambda v: "TRUE" if v else "FALSE", cast_string, cmp.boolean,
           lambda rng: rng.random() < 0.5, edges=[True, False])

# ----------------------------------------------------------------- strings

ALPHABETS = [
    "abcXYZ 019",
    " \t\n\r",
    "'\"\\`%_;--/*",
    "éñüßøÅ",
    "Привіт",
    "日本語中文",
    "שלום مرحبا",
    "😀🎉👩‍💻🇺🇦",
    "\u0301\u200b\u200d\ufeff\u00a0",
    "\x01\x07\x1b\x7f",
    "<>&{}[]",
]


def string_random(rng):
    length = rng.choice([1, 2, 3, 5, 8, 20, 60])
    pool = rng.choice(ALPHABETS) if rng.random() < 0.6 else "".join(ALPHABETS)
    return "".join(rng.choice(pool) for _ in range(length))


def string_shrink(v):
    out = ["", "a"]
    if len(v) > 1:
        out += [v[: len(v) // 2], v[len(v) // 2:], v[1:], v[:-1]]
    out += [c for c in dict.fromkeys(v)]
    return [c for c in dict.fromkeys(out) if c != v and len(c) <= len(v)]


def string_literal(v):
    if v == "":
        return "''"
    return "CODE_POINTS_TO_STRING([" + ", ".join(str(ord(ch)) for ch in v) + "])"


STRING = Gen(
    "STRING", "STRING", string_literal, lambda lit: lit, cmp.string, string_random,
    edges=["", " ", "a", "null", "NULL", "true", "123", "1e5", "NaN", "{\"a\": 1}", "[1, 2]", "'", "\"", "\\",
           "\\n", "line1\nline2", "tab\there", "é", "😀", "👩‍💻", "e\u0301", "\u200b", "\ufeff", "\x01",
           "\x7f", "</script>", "a" * 5000],
    shrink=string_shrink,
)

# ------------------------------------------------------------------- bytes


def bytes_random(rng):
    return bytes(rng.randint(0, 255) for _ in range(rng.choice([1, 2, 3, 4, 5, 16, 33, 100])))


def bytes_shrink(v):
    out = [b"", b"\x00", b"\xff"]
    if len(v) > 1:
        out += [v[: len(v) // 2], v[len(v) // 2:], v[1:], v[:-1]]
    return [c for c in dict.fromkeys(out) if c != v and len(c) <= len(v)]


BYTES = Gen(
    "BYTES", "BYTES", lambda v: f"FROM_HEX('{v.hex()}')" if v else "b''", lambda lit: f"TO_BASE64({lit})",
    cmp.byte_string, bytes_random,
    edges=[b"", b"\x00", b"\xff", b"\x00\xff", b"abc", b"\xfb\xff", b"\x00" * 3, bytes(range(256))],
    shrink=bytes_shrink,
)

# ------------------------------------------------------- dates and times
# values are tuples; fractions are strings of 0 to 6 digits so trailing zeros
# are part of the test


def frac_random(rng):
    n = rng.choice([0, 0, 1, 2, 3, 4, 5, 6])
    return "".join(rng.choice("0123456789") for _ in range(n))


def frac_text(frac):
    return "." + frac if frac else ""


def date_random(rng):
    year = rng.choice([1, 9999, 1582, 1900, 1969, 1970, 2000, 2024, 2038]) if rng.random() < 0.3 else rng.randint(1, 9999)
    month = rng.randint(1, 12)
    return (year, month, rng.randint(1, 28))


def date_text(d):
    return f"{d[0]:04d}-{d[1]:02d}-{d[2]:02d}"


def date_shrink(d):
    out = [(2000, 1, 1), (d[0], 1, 1), (2000, d[1], d[2]), (1970, 1, 1), (1, 1, 1), (9999, 12, 31)]
    return [c for c in dict.fromkeys(out) if c != d]


DATE = Gen(
    "DATE", "DATE", lambda d: f"DATE '{date_text(d)}'", cast_string, cmp.date, date_random,
    edges=[(1, 1, 1), (9999, 12, 31), (1970, 1, 1), (1969, 12, 31), (2000, 2, 29), (2024, 2, 29), (1582, 10, 10)],
    shrink=date_shrink,
)


def time_random(rng):
    return (rng.randint(0, 23), rng.randint(0, 59), rng.randint(0, 59), frac_random(rng))


def time_text(t):
    return f"{t[0]:02d}:{t[1]:02d}:{t[2]:02d}{frac_text(t[3])}"


def time_shrink(t):
    out = [(0, 0, 0, ""), (t[0], t[1], t[2], ""), (0, 0, 0, t[3]), (0, 0, 0, t[3][:3]), (0, 0, 0, t[3][:1]),
           (0, 0, 0, t[3].rstrip("0"))]
    return [c for c in dict.fromkeys(out) if c != t]


TIME = Gen(
    "TIME", "TIME", lambda t: f"TIME '{time_text(t)}'", cast_string, cmp.time_of_day, time_random,
    edges=[(0, 0, 0, ""), (23, 59, 59, "999999"), (12, 0, 0, "5"), (12, 0, 0, "500"), (12, 0, 0, "000001"),
           (1, 2, 3, "100000"), (0, 0, 0, "001")],
    shrink=time_shrink,
)


def datetime_random(rng):
    return date_random(rng) + time_random(rng)


def datetime_shrink(v):
    d, t = v[:3], v[3:]
    out = [(2000, 1, 1, 0, 0, 0, ""), d + (0, 0, 0, ""), (2000, 1, 1) + t, (2000, 1, 1, 0, 0, 0, t[3]),
           (2000, 1, 1, 0, 0, 0, t[3][:3]), (2000, 1, 1, 0, 0, 0, t[3][:1]), d + (t[0], t[1], t[2], "")]
    return [c for c in dict.fromkeys(out) if c != v]


DATETIME_EDGES = [(1, 1, 1, 0, 0, 0, ""), (9999, 12, 31, 23, 59, 59, "999999"), (1970, 1, 1, 0, 0, 0, ""),
                  (2024, 2, 29, 12, 0, 0, "5"), (2000, 1, 1, 0, 0, 0, "000001"), (1969, 12, 31, 23, 59, 59, "999")]

DATETIME = Gen(
    "DATETIME", "DATETIME", lambda v: f"DATETIME '{date_text(v[:3])} {time_text(v[3:])}'", cast_string,
    cmp.datetime_local, datetime_random, edges=DATETIME_EDGES, shrink=datetime_shrink,
)

TIMESTAMP = Gen(
    "TIMESTAMP", "TIMESTAMP", lambda v: f"TIMESTAMP '{date_text(v[:3])} {time_text(v[3:])}+00'", cast_string,
    cmp.timestamp, datetime_random, edges=DATETIME_EDGES, shrink=datetime_shrink,
)

# --------------------------------------------------------------- intervals
# value: (sign_ym, years, months, sign_d, days, sign_t, hours, minutes, seconds, frac)


def interval_random(rng):
    simple = rng.random() < 0.4
    return (
        rng.choice([1, 1, -1]), 0 if simple else rng.randint(0, 9999), 0 if simple else rng.randint(0, 11),
        rng.choice([1, 1, -1]), rng.choice([0, 1, 30, 365, rng.randint(0, 3660000)]),
        rng.choice([1, 1, -1]), rng.choice([0, 1, 23, 24, rng.randint(0, 100000)]), rng.randint(0, 59),
        rng.randint(0, 59), frac_random(rng),
    )


def interval_literal(v):
    s1, y, mo, s2, d, s3, h, mi, s, frac = v
    # a minus sign only where the part is not zero ("-0" is not a clean literal)
    a = "-" if s1 < 0 and (y or mo) else ""
    b = "-" if s2 < 0 and d else ""
    c = "-" if s3 < 0 and (h or mi or s or frac.strip("0")) else ""
    return f"INTERVAL '{a}{y}-{mo} {b}{d} {c}{h}:{mi}:{s}{frac_text(frac)}' YEAR TO SECOND"


def interval_shrink(v):
    zero = (1, 0, 0, 1, 0, 1, 0, 0, 0, "")
    out = [zero]
    out.append((1, 0, 0, 1, 0, 1, 0, 0, 0, v[9]))                    # fraction only
    out.append((1, 0, 0, 1, 0, 1, 0, 0, 0, v[9][:3]))
    out.append((1, 0, 0, 1, 0, 1, 0, 0, 0, v[9][:1]))
    out.append((1, 0, 0, 1, 0, 1, 0, 0, 0, v[9].rstrip("0")))
    out.append((1, 0, 0, 1, 0, v[5], 0, 0, 0, v[9]))                 # sign and fraction only
    out.append((1, 0, 0, 1, 0, v[5], 0, 0, v[8], ""))                # sign and seconds only
    out.append((1, 0, 0, 1, 0, v[5], 0, v[7], 0, ""))                # sign and minutes only
    out.append((1, 0, 0, 1, 0, v[5], v[6], 0, 0, ""))                # sign and hours only
    out.append((v[0], 0, v[2], 1, 0, 1, 0, 0, 0, ""))                # sign and months only
    out.append((1, 0, 0, 1, 0, v[5], v[6], v[7], v[8], v[9]))        # time part only
    out.append((1, 0, 0, v[3], v[4], 1, 0, 0, 0, ""))                # days only
    out.append((v[0], v[1], v[2], 1, 0, 1, 0, 0, 0, ""))             # year-month only
    out.append((1,) + v[1:3] + (1,) + v[4:5] + (1,) + v[6:])         # drop the signs
    out.append(v[:9] + ("",))                                        # drop the fraction
    return [c for c in dict.fromkeys(out) if c != v]


INTERVAL = Gen(
    "INTERVAL", "INTERVAL", interval_literal, cast_string, cmp.interval_bq, interval_random,
    edges=[(1, 0, 0, 1, 0, 1, 0, 0, 0, ""), (1, 1, 2, 1, 3, 1, 4, 5, 6, ""), (1, 0, 0, 1, 0, 1, 0, 0, 0, "5"),
           (1, 0, 0, 1, 0, 1, 0, 0, 0, "000001"), (1, 0, 0, 1, 0, 1, 0, 0, 0, "123"),
           (-1, 1, 2, -1, 3, -1, 4, 5, 6, "5"), (1, 0, 0, 1, 0, -1, 0, 0, 0, "5"), (1, 9999, 11, 1, 0, 1, 0, 0, 0, ""),
           (1, 0, 0, 1, 3660000, 1, 0, 0, 0, ""), (1, 0, 0, 1, 0, 1, 25, 0, 0, ""), (1, 0, 11, 1, 0, 1, 0, 0, 0, ""),
           # negative values whose leading part is zero: the sign has nowhere obvious to go
           (1, 0, 0, 1, 0, -1, 0, 5, 0, ""), (1, 0, 0, 1, 0, -1, 0, 0, 6, ""), (-1, 0, 5, 1, 0, 1, 0, 0, 0, ""),
           (-1, 1, 0, 1, 0, 1, 0, 0, 0, ""), (1, 0, 0, -1, 3, 1, 0, 0, 0, ""), (1, 0, 0, 1, 0, -1, 4, 0, 0, "")],
    shrink=interval_shrink,
)

# ------------------------------------------------------------------ ranges
# value: (start date or None, end date or None), start < end


def range_random(rng):
    a, b = sorted([date_random(rng), date_random(rng)])
    if a == b:
        b = (a[0], a[1], 28) if a[2] < 28 else (min(a[0] + 1, 9999), 1, 1)
    if a == b:
        a = (9998, 1, 1)
    roll = rng.random()
    return (None, b) if roll < 0.15 else (a, None) if roll < 0.3 else (None, None) if roll < 0.35 else (a, b)


def range_literal(v):
    start = date_text(v[0]) if v[0] else "UNBOUNDED"
    end = date_text(v[1]) if v[1] else "UNBOUNDED"
    return f"RANGE<DATE> '[{start}, {end})'"


def range_shrink(v):
    out = [((2000, 1, 1), (2000, 1, 2)), (v[0], None), (None, v[1]), (None, None)]
    return [c for c in dict.fromkeys(out) if c != v]


RANGE_DATE = Gen(
    "RANGE<DATE>", "RANGE<DATE>", range_literal, cast_string, cmp.exact_text, range_random,
    edges=[((2024, 1, 1), (2024, 2, 1)), ((2024, 1, 1), None), (None, (2024, 1, 1)), (None, None),
           ((1, 1, 1), (9999, 12, 31))],
    shrink=range_shrink,
)

# ------------------------------------------------------ arrays and structs
SAFE = 2**53 - 1
WORDS = ["", "a", "x y", "null", "é", "日本", "😀", "it's", "a\"b", "line\nbreak", "\\"]


def small_int(rng):
    return rng.choice([0, 1, -1, SAFE, -SAFE, rng.randint(-1000, 1000), rng.randint(-SAFE, SAFE)])


def array_shrink(v):
    v = list(v)
    out = [(), (0,)] if all(isinstance(x, int) for x in v) else [(), ("a",)]
    if len(v) > 1:
        out += [tuple(v[: len(v) // 2]), tuple(v[len(v) // 2:]), tuple(v[1:]), tuple(v[:-1])]
    out += [(x,) for x in v]
    return [c for c in dict.fromkeys(out) if c != tuple(v) and len(c) <= len(v)]


ARRAY_INT64 = Gen(
    "ARRAY<INT64>", "ARRAY<INT64>",
    lambda v: "[" + ", ".join(str(x) for x in v) + "]" if v else "ARRAY<INT64>[]",
    to_json, cmp.json_value,
    lambda rng: tuple(small_int(rng) for _ in range(rng.choice([0, 1, 2, 3, 10, 50]))),
    edges=[(), (0,), (1, 2, 3), (SAFE, -SAFE)], shrink=array_shrink,
    nullable=False,   # BigQuery returns a NULL array as an empty array
)

ARRAY_STRING = Gen(
    "ARRAY<STRING>", "ARRAY<STRING>",
    lambda v: "[" + ", ".join(string_literal(x) for x in v) + "]" if v else "ARRAY<STRING>[]",
    to_json, cmp.json_value,
    lambda rng: tuple(rng.choice(WORDS + [string_random(rng)]) for _ in range(rng.choice([0, 1, 2, 3, 8]))),
    edges=[(), ("",), ("a", "b"), ("null",), ("",) * 3], shrink=array_shrink,
    nullable=False,
)


def struct_random(rng):
    return (small_int(rng), rng.choice(WORDS + [string_random(rng)]), rng.random() < 0.5)


def struct_literal(v):
    return f"STRUCT({v[0]} AS a, {string_literal(v[1])} AS b, {'TRUE' if v[2] else 'FALSE'} AS c)"


def struct_shrink(v):
    out = [(0, "", False), (v[0], "", False), (0, v[1], False), (0, "", v[2])]
    return [c for c in dict.fromkeys(out) if c != v]


STRUCT = Gen(
    "STRUCT", "STRUCT<a INT64, b STRING, c BOOL>", struct_literal, to_json, cmp.json_value, struct_random,
    edges=[(0, "", False), (1, "x", True), (SAFE, "null", False)], shrink=struct_shrink,
)

ARRAY_STRUCT = Gen(
    "ARRAY<STRUCT>", "ARRAY<STRUCT<a INT64, b STRING, c BOOL>>",
    lambda v: "[" + ", ".join(struct_literal(x) for x in v) + "]" if v else "ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[]",
    to_json, cmp.json_value,
    lambda rng: tuple(struct_random(rng) for _ in range(rng.choice([0, 1, 2, 5]))),
    edges=[(), ((1, "x", True),), ((1, "x", True), (2, "y", False))],
    shrink=lambda v: [c for c in dict.fromkeys([(), tuple(v[:1]), tuple(v[1:]), ((0, "", False),)]) if c != tuple(v)],
    nullable=False,
)

NESTED_STRUCT = Gen(
    "STRUCT in STRUCT", "STRUCT<outer_id INT64, inner_field STRUCT<a INT64, b STRING, c BOOL>>",
    lambda v: f"STRUCT({v[0]} AS outer_id, {struct_literal(v[1:])} AS inner_field)",
    to_json, cmp.json_value,
    lambda rng: (small_int(rng),) + struct_random(rng),
    edges=[(0, 0, "", False), (1, 2, "x", True)],
    shrink=lambda v: [c for c in [(0, 0, "", False), (0,) + v[1:], (v[0], 0, "", False)] if c != v],
)

# -------------------------------------------------------------------- JSON
JSON_WORDS = ["a", "b", "key", "long name", "x1"]


def json_random(rng, depth=0):
    roll = rng.random()
    if depth >= 2 or roll < 0.35:
        return rng.choice([0, 1, -5, 1.5, True, False, None, "text", "", rng.randint(-10**6, 10**6)])
    if roll < 0.65:
        return [json_random(rng, depth + 1) for _ in range(rng.randint(0, 3))]
    return {rng.choice(JSON_WORDS): json_random(rng, depth + 1) for _ in range(rng.randint(0, 3))}


def json_literal(v):
    import json
    return "PARSE_JSON('" + json.dumps(v) + "')"   # words above hold no quotes or backslashes


def json_shrink(v):
    out = [{}, [], 0, "a"]
    if isinstance(v, dict):
        out += [{k: v[k]} for k in v] + list(v.values())
    if isinstance(v, list):
        out += [[x] for x in v] + list(v)
    seen, uniq = set(), []
    for c in out:
        key = repr(c)
        if key not in seen and c != v:
            seen.add(key)
            uniq.append(c)
    return uniq


JSON = Gen(
    "JSON", "JSON", json_literal, to_json, cmp.json_document, json_random,
    edges=[{}, [], {"a": 1}, {"a": {"b": [1, 2, {"c": None}]}}, [1, "a", True, None], "text", 1, 1.5, True, None],
    shrink=json_shrink,
)

# --------------------------------------------------------------- geography


def geo_random(rng):
    return (round(rng.uniform(-180, 180), rng.randint(0, 6)), round(rng.uniform(-90, 90), rng.randint(0, 6)))


GEOGRAPHY = Gen(
    "GEOGRAPHY", "GEOGRAPHY", lambda v: f"ST_GEOGPOINT({v[0]!r}, {v[1]!r})", lambda lit: f"ST_ASTEXT({lit})",
    cmp.geography, geo_random,
    edges=[(1, 2), (0, 0), (-122.4194, 37.7749), (180, 0), (0, 90), (0.000001, -0.000001)],
    shrink=lambda v: [c for c in [(0, 0), (1, 2), (v[0], 0), (0, v[1]), (round(v[0], 1), round(v[1], 1))] if c != v],
)

GENERATORS = [INT64, FLOAT64, NUMERIC, BIGNUMERIC, BOOL, STRING, BYTES, DATE, TIME, DATETIME, TIMESTAMP,
              INTERVAL, RANGE_DATE, ARRAY_INT64, ARRAY_STRING, STRUCT, ARRAY_STRUCT, NESTED_STRUCT, JSON, GEOGRAPHY]
