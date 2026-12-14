"""Offline checks for the Postgres compare functions: python -m tests.test_generate_pg

Each case is (compare, what a server might return, Postgres's own text, generated value, expected outcome,
a word that must be in the reason). The "server" answers are the shapes a Go driver hands back when a
value is passed to JSON without care: structs, byte arrays, base64, a Z on zone-less timestamps.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from harness import compare_pg as pg  # noqa: E402
from rules import parse_wire  # noqa: E402

W = parse_wire

CASES = [
    (pg.time_of_day, W('{"Microseconds": 43200500000, "Valid": true}'), "12:00:00.5", None, "fail", "struct"),
    (pg.time_of_day, "12:00:00.5", "12:00:00.5", None, "pass", ""),
    (pg.time_of_day, "12:00:00.500000", "12:00:00.5", None, "note", "fraction"),
    (pg.interval, W('{"Microseconds": 500000, "Days": 0, "Months": 0, "Valid": true}'), "00:00:00.5", None, "fail", "struct"),
    (pg.interval, "1 year 2 mons 3 days 04:05:06", "1 year 2 mons 3 days 04:05:06", None, "pass", ""),
    (pg.interval, "P1Y2M3DT4H5M6S", "1 year 2 mons 3 days 04:05:06", None, "note", "another text form"),
    (pg.interval, "PT-0.5S", "-00:00:00.5", None, "note", "another text form"),
    (pg.interval, "00:00:00.5", "-00:00:00.5", None, "fail", "changed"),
    (pg.interval, "720:00:00", "1 mon", None, "fail", "30 days"),
    (pg.interval, W("2592000000000"), "1 mon", None, "fail", "number"),
    (pg.canonical, W("[160, 238, 188, 153, 156, 11, 78, 248, 187, 109, 107, 185, 189, 56, 10, 17]"),
     "a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11", None, "fail", "byte values"),
    (pg.canonical, "a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11", "a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11", None, "pass", ""),
    (pg.canonical, W('{"Lower": 1, "Upper": 5, "LowerType": 105, "UpperType": 101, "Valid": true}'), "[1,5)", None,
     "fail", "struct"),
    (pg.macaddr, "CAArAQID", "08:00:2b:01:02:03", None, "fail", "base64"),
    (pg.macaddr, "08:00:2b:01:02:03", "08:00:2b:01:02:03", None, "pass", ""),
    (pg.inet, "192.168.1.1/32", "192.168.1.1", None, "note", "mask"),
    (pg.inet, "192.168.1.1/24", "192.168.1.1/24", None, "pass", ""),
    (pg.inet, "192.168.1.0/24", "192.168.1.1/24", None, "fail", "differs"),
    (pg.timestamp_local, "2024-02-29T12:00:00.5Z", "2024-02-29 12:00:00.5", None, "note", "UTC"),
    (pg.timestamp_local, "2024-02-29T12:00:00.5", "2024-02-29 12:00:00.5", None, "pass", ""),
    (pg.timestamp_local, "2024-02-29T20:00:00.5Z", "2024-02-29 12:00:00.5", None, "fail", "changed"),
    (pg.timestamp_local, W("1"), "infinity", None, "fail", "infinity"),
    (pg.timestamp_local, "infinity", "infinity", None, "pass", ""),
    (pg.timestamp_utc, "2024-02-29T12:00:00.5Z", "2024-02-29 12:00:00.500000+00", None, "pass", ""),
    (pg.timestamp_utc, "2024-02-29T12:00:00Z", "2024-02-29 12:00:00.500000+00", None, "fail", "changed"),
    (pg.date, "2024-02-29T00:00:00Z", "2024-02-29", None, "note", "time part"),
    (pg.date, None, "infinity", None, "fail", "infinity"),
    (pg.numeric, "NaN", "NaN", "NaN", "pass", ""),
    (pg.numeric, None, "NaN", "NaN", "fail", "NaN"),
    (pg.numeric, W("1.10"), "1.10", "1.10", "note", "JSON number"),
    (pg.numeric, "1.10", "1.10", "1.10", "pass", ""),
    (pg.numeric, W("12345678901234567000"), "12345678901234567890", "12345678901234567890", "fail", "digits lost"),
    (pg.real, W("0.1"), "0.1", pg.f32(0.1), "pass", ""),
    (pg.real, W("0.10000000149011612"), "0.1", pg.f32(0.1), "note", "widened"),
    (pg.real, W("0.2"), "0.1", pg.f32(0.1), "fail", "32-bit"),
    (pg.bytea, "AP8=", "AP8=", b"\x00\xff", "pass", ""),
    (pg.bytea, "\\x00ff", "AP8=", b"\x00\xff", "note", "hex"),
    (pg.bytea, "AP4=", "AP8=", b"\x00\xff", "fail", "changed"),
]

bad = 0
for fn, v, j, value, want, word in CASES:
    outcome, reason = fn(v, j, value)
    if outcome != want or word not in reason:
        bad += 1
        print(f"WRONG {fn.__name__}: got {outcome!r} {reason!r}, wanted {want!r} with {word!r}   (v={v!r}, j={j!r})")
print("ok" if not bad else f"{bad} wrong", f"({len(CASES)} cases)")
sys.exit(1 if bad else 0)
