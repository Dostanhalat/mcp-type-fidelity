"""Offline checks for the MySQL compare functions: python -m tests.test_generate_mysql

The "server" answers are what a Go server produces when it hands the MySQL driver's raw
bytes to string() or to a JSON encoder, and when it reads TIMESTAMP text in the wrong zone.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from harness import compare_mysql as my  # noqa: E402
from rules import parse_wire  # noqa: E402

W = parse_wire

CASES = [
    (my.integer, W("18446744073709551615"), "18446744073709551615", 2**64 - 1, "note", "JavaScript"),
    (my.integer, "MTg0NDY3NDQwNzM3MDk1NTE2MTU=", "18446744073709551615", 2**64 - 1, "fail", "base64 of its digits"),
    (my.integer, W("42"), "42", 42, "pass", ""),
    (my.binary, "AP8=", "AP8=", b"\x00\xff", "pass", ""),
    (my.binary, "\x00�", "AP8=", b"\x00\xff", "fail", "data lost"),
    (my.binary, "abc", "YWJj", b"abc", "fail", "instead of base64"),
    (my.bit, "1010", "1010", None, "pass", ""),
    (my.bit, W("10"), "1010", None, "note", "number"),
    (my.bit, "\x00\n", "1010", None, "fail", "raw bytes"),
    (my.bit, "AAo=", "1010", None, "fail", "raw bytes"),
    (my.text_or_number, W("2024"), "2024", 2024, "pass", ""),
    (my.text_or_number, "2024", "2024", 2024, "note", "string"),
    (my.boolean, W("1"), "1", True, "pass", ""),
    (my.boolean, True, "1", True, "pass", ""),
    (my.boolean, W("0"), "1", True, "fail", "a number"),
    (my.date, "2024-01-01", "2024-01-01", None, "pass", ""),
    (my.date, "2024-01-01T00:00:00Z", "2024-01-01", None, "note", "time part"),
    (my.datetime_local, "2024-01-01T12:34:56.5Z", "2024-01-01 12:34:56.500000", None, "note", "UTC"),
    (my.datetime_local, "2024-01-01T17:34:56.5Z", "2024-01-01 12:34:56.500000", None, "fail", "changed"),
    (my.timestamp, "2024-01-01T12:00:00Z", "1704110400.000000", None, "pass", ""),
    (my.timestamp, "2024-01-01T07:00:00-05:00", "1704110400", None, "pass", ""),
    (my.timestamp, "2024-01-01T07:00:00Z", "1704110400.000000", None, "fail", "whole number of hours"),
    (my.timestamp, "2024-01-01 07:00:00", "1704110400", None, "note", "no offset"),
    (my.timestamp, "2024-01-01T12:00:00.5Z", "1704110400.500000", None, "pass", ""),
    (my.geometry, "POINT(1.5 2)", "POINT(1.5 2)", None, "pass", ""),
    (my.geometry, "AAAAAAEBAAAAAAAAAAAA+D8AAAAAAAAAQA==", "POINT(1.5 2)", None, "fail", "raw bytes"),
]

bad = 0
for fn, v, j, value, want, word in CASES:
    outcome, reason = fn(v, j, value)
    if outcome != want or word not in reason:
        bad += 1
        print(f"WRONG {fn.__name__}: got {outcome!r} {reason!r}, wanted {want!r} with {word!r}   (v={v!r}, j={j!r})")
print("ok" if not bad else f"{bad} wrong", f"({len(CASES)} cases)")
sys.exit(1 if bad else 0)
