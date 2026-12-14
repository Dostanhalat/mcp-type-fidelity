"""One example per line of RULES.md, run against the compare code: python -m tests.test_rules

RULES.md says what counts as a faithful value. This file keeps that page honest. Every rule
there has an id (R1, R2 ...), every case here names the rule it shows, and the test fails if
a rule has no case, a case names a rule that isn't on the page or the code disagrees with
the page.

A case is (rule, compare function, what the server returned, the database's own text,
the value that was sent, the outcome the page promises).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from generators import bigquery as bq  # noqa: E402
from harness import compare as cmp  # noqa: E402
from harness import compare_mysql as my  # noqa: E402
from harness import compare_pg as pg  # noqa: E402
from harness import compare_sqlite as sq  # noqa: E402
from harness.generate import judge_one  # noqa: E402
from rules import parse_wire as W  # noqa: E402


def null_rule(v, j, value):
    return judge_one(bq.INT64, bq.NULL, "ok", v, j)


BIG = 9007199254740993          # 2^53 + 1, the first integer a double cannot hold
GEOJSON = W('{"type": "Point", "coordinates": [1, 2]}')

CASES = [
    # R1 integers
    ("R1", cmp.integer, W("42"), "42", 42, "pass"),
    ("R1", cmp.integer, str(BIG), str(BIG), BIG, "pass"),
    ("R1", cmp.integer, W(str(BIG)), str(BIG), BIG, "note"),
    ("R1", cmp.integer, W("4.2e1"), "42", 42, "note"),
    ("R1", cmp.integer, W("9007199254740992"), str(BIG), BIG, "fail"),
    ("R1", my.integer, "OTIyMzM3MjAzNjg1NDc3NTgwOA==", "9223372036854775808", 2**63, "fail"),
    # R2 floats
    ("R2", cmp.floating, W("1.5"), "1.5", 1.5, "pass"),
    ("R2", cmp.floating, "1.5", "1.5", 1.5, "note"),
    ("R2", cmp.floating, W("0"), "-0", -0.0, "note"),
    ("R2", pg.real, W("0.10000000149011612"), "0.1", pg.f32(0.1), "note"),
    ("R2", pg.real, W("16777200"), "16777216", 16777216.0, "fail"),
    # R3 NaN and Infinity
    ("R3", cmp.floating, "NaN", "NaN", float("nan"), "pass"),
    ("R3", cmp.floating, "-Infinity", "-inf", float("-inf"), "pass"),
    ("R3", cmp.floating, W("NaN"), "NaN", float("nan"), "fail"),
    ("R3", cmp.floating, None, "NaN", float("nan"), "fail"),
    # R4 decimals
    ("R4", cmp.decimal, "1.10", "1.10", None, "pass"),
    ("R4", cmp.decimal, "1.1", "1.10", None, "note"),
    ("R4", cmp.decimal, W("1.10"), "1.10", None, "note"),
    ("R4", cmp.decimal, W("123456789.1234567"), "123456789.1234567", None, "note"),
    ("R4", cmp.decimal, W("12345678901234567000"), "12345678901234567890", None, "fail"),
    ("R4", pg.numeric, W('{"Int": 110, "Exp": -2, "Valid": true}'), "1.10", None, "fail"),
    # R5 booleans
    ("R5", cmp.boolean, True, "true", True, "pass"),
    ("R5", sq.boolean, W("1"), "1", True, "pass"),
    ("R5", cmp.boolean, W("1"), "true", True, "note"),
    ("R5", cmp.boolean, "false", "false", False, "note"),
    ("R5", cmp.boolean, "yes", "true", True, "fail"),
    # R6 strings
    ("R6", cmp.string, "héllo", "héllo", "héllo", "pass"),
    ("R6", sq.text, W("94105"), "94105", "94105", "fail"),
    ("R6", sq.text, None, "null", "null", "fail"),
    ("R6", sq.text, "hi", '"hi"', '"hi"', "fail"),
    # R7 bytes
    ("R7", cmp.byte_string, "AP8=", "AP8=", b"\x00\xff", "pass"),
    ("R7", cmp.byte_string, "AP8", "AP8=", b"\x00\xff", "note"),
    ("R7", pg.bytea, "\\x00ff", "AP8=", b"\x00\xff", "note"),
    ("R7", my.binary, "\x00�", "AP8=", b"\x00\xff", "fail"),
    ("R7", cmp.byte_string, "AP4=", "AP8=", b"\x00\xff", "fail"),
    # R8 dates
    ("R8", cmp.date, "2024-01-01", "2024-01-01", None, "pass"),
    ("R8", pg.date, "infinity", "infinity", None, "pass"),
    ("R8", cmp.date, "2024-01-01T00:00:00Z", "2024-01-01", None, "note"),
    ("R8", cmp.date, "2024-01-02", "2024-01-01", None, "fail"),
    ("R8", pg.date, W("1"), "infinity", None, "fail"),
    # R9 times of day
    ("R9", cmp.time_of_day, "23:59:59.999999", "23:59:59.999999", None, "pass"),
    ("R9", cmp.time_of_day, "23:59:59.999999000", "23:59:59.999999", None, "note"),
    ("R9", pg.time_of_day, W('{"Microseconds": 45296123456, "Valid": true}'), "12:34:56.123456", None, "fail"),
    # R10 date and time with no zone
    ("R10", cmp.datetime_local, "2024-01-01T12:34:56", "2024-01-01 12:34:56", None, "pass"),
    ("R10", cmp.datetime_local, "2024-01-01T12:34:56.123456000", "2024-01-01 12:34:56.123456", None, "note"),
    ("R10", pg.timestamp_local, "2024-01-01T12:34:56Z", "2024-01-01 12:34:56", None, "note"),
    ("R10", pg.timestamp_local, "2024-01-01T12:34:56-05:00", "2024-01-01 12:34:56", None, "fail"),
    ("R10", pg.timestamp_local, "2024-01-01T20:34:56", "2024-01-01 12:34:56", None, "fail"),
    # R11 moments
    ("R11", cmp.timestamp, "2024-01-01T12:00:00Z", "2024-01-01 12:00:00+00", None, "pass"),
    ("R11", cmp.timestamp, "2024-01-01T12:00:00+00:00", "2024-01-01 12:00:00+00", None, "note"),
    ("R11", cmp.timestamp, "2024-01-01T07:00:00-05:00", "2024-01-01 12:00:00+00", None, "note"),
    ("R11", my.timestamp, "2000-01-01 00:00:00", "946702800", None, "note"),
    ("R11", cmp.timestamp, "2024-01-01T12:00:00-05:00", "2024-01-01 12:00:00+00", None, "fail"),
    ("R11", cmp.timestamp, "0000-12-31T19:03:58-04:56", "0001-01-01 00:00:00+00", None, "fail"),
    ("R11", cmp.timestamp, "2024-01-01T12:00:00", "2024-01-01 12:00:00+00", None, "fail"),
    ("R11", my.timestamp, "2000-01-01T00:00:00Z", "946702800", None, "fail"),
    # R12 intervals
    ("R12", cmp.interval_bq, "1-2 3 4:5:6", "1-2 3 4:5:6", None, "pass"),
    ("R12", cmp.interval_bq, "0-0 0 0:0:0.5", "0-0 0 0:0:0.500", None, "note"),
    ("R12", pg.interval, "P1Y2M3DT4H5M6S", "1 year 2 mons 3 days 04:05:06", None, "note"),
    ("R12", cmp.interval_bq, "0-0 0 0:0:0.500", "0-0 0 -0:0:0.500", None, "fail"),
    ("R12", cmp.interval_bq, W('{"Years": 1, "Months": 2, "Days": 3}'), "1-2 3 0:0:0", None, "fail"),
    ("R12", pg.interval, W("2592000000000"), "1 mon", None, "fail"),
    ("R12", pg.interval, "720:00:00", "1 mon", None, "fail"),
    # R13 arrays
    ("R13", cmp.json_value, W("[1, null, 3]"), "[1,null,3]", None, "pass"),
    ("R13", cmp.json_value, W("[]"), "[]", None, "pass"),
    ("R13", cmp.json_value, "[1, 2, 3]", "[1,2,3]", None, "note"),
    ("R13", cmp.json_value, None, "[]", None, "fail"),
    ("R13", cmp.json_value, W("[1, 2, 3, 4]"), "[[1,2],[3,4]]", None, "fail"),
    # R14 structs
    ("R14", cmp.json_value, W('{"a": 1, "b": {"x": "y"}}'), '{"a":1,"b":{"x":"y"}}', None, "pass"),
    ("R14", cmp.json_value, W('[1, ["y"]]'), '{"a":1,"b":{"x":"y"}}', None, "fail"),
    # R15 JSON columns
    ("R15", cmp.json_document, W('{"a": [1, "x", null]}'), '{"a":[1,"x",null]}', None, "pass"),
    ("R15", cmp.json_document, '{"a":1}', '{"a":1}', None, "note"),
    ("R15", cmp.json_document, W('{"n": 9007199254740992}'), '{"n":9007199254740993}', None, "fail"),
    # R16 NULL
    ("R16", null_rule, None, None, None, "pass"),
    ("R16", null_rule, "NULL", None, None, "fail"),
    ("R16", null_rule, W("0"), None, None, "fail"),
    # R17 types that only have a text form
    ("R17", pg.canonical, "a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11", "a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11", None, "pass"),
    ("R17", cmp.geography, "POINT(1 2)", "POINT(1 2)", None, "pass"),
    ("R17", pg.inet, "192.168.1.1/32", "192.168.1.1", None, "note"),
    ("R17", cmp.geography, GEOJSON, "POINT(1 2)", None, "note"),
    ("R17", cmp.exact_text, W('{"start": "2024-01-01", "end": null}'), "[2024-01-01, UNBOUNDED)", None, "fail"),
    ("R17", pg.canonical, W('{"Lower": 1, "Upper": 5, "LowerType": 105, "UpperType": 101, "Valid": true}'), "[1,5)", None, "fail"),
    ("R17", pg.canonical, W("[160, 238, 188, 153]"), "a0eebc99", None, "fail"),
    ("R17", pg.macaddr, "CAArAQID", "08:00:2b:01:02:03", None, "fail"),
    ("R17", my.geometry, "\x00\x00\x00\x00\x01\x01", "POINT(1 2)", None, "fail"),
    ("R17", my.bit, "\x00\x02", "10", None, "fail"),
]


def main():
    page = (ROOT / "RULES.md").read_text(encoding="utf-8")
    on_page = set(re.findall(r"^\| \*\*(R\d+)\*\*", page, re.M))
    tested = {case[0] for case in CASES}
    bad = 0
    for rule in sorted(on_page - tested, key=lambda r: int(r[1:])):
        bad += 1
        print(f"NO CASE for {rule}, which is on the page")
    for rule in sorted(tested - on_page, key=lambda r: int(r[1:])):
        bad += 1
        print(f"NOT ON THE PAGE: {rule}")
    for rule, fn, v, j, value, want in CASES:
        outcome, reason = fn(v, j, value)
        if outcome != want:
            bad += 1
            print(f"WRONG {rule} {fn.__name__}: got {outcome!r} ({reason}), the page says {want!r}   (v={v!r}, j={j!r})")
    print("ok" if not bad else f"{bad} wrong", f"({len(CASES)} cases, {len(on_page)} rules)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
