"""Offline checks for the SQLite compare functions: python -m tests.test_generate_sqlite

The "server" answers are the shapes a server produces when it guesses a type from the
value because SQLite cannot tell it the column type.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from harness import compare as cmp  # noqa: E402
from harness import compare_sqlite as sq  # noqa: E402
from rules import parse_wire  # noqa: E402

W = parse_wire
text, blob, integer = sq.unseal(sq.text), sq.unseal(sq.blob), sq.unseal(cmp.integer)
date, stamp, boolean = sq.unseal(sq.date_text), sq.unseal(sq.datetime_text), sq.unseal(sq.boolean)

CASES = [
    (text, "abc", "~abc", "abc", "pass", ""),
    (text, W("94105"), "~94105", "94105", "fail", "a number"),
    (text, True, "~true", "true", "fail", "a boolean"),
    (text, None, "~null", "null", "fail", "null"),
    (text, W('{"a": 1}'), '~{"a": 1}', '{"a": 1}', "fail", "an object"),
    (text, W("7"), "~007", "007", "fail", "a number"),
    (text, "abd", "~abc", "abc", "fail", "changed"),
    (text, "abc", W("123"), "abc", "error", "text mark"),
    (text, "abc", "abc", "abc", "error", "text mark"),
    (integer, W("42"), "~42", 42, "pass", ""),
    (integer, W("9007199254740993"), "~9007199254740993", 9007199254740993, "note", "JavaScript"),
    (integer, W("9007199254740992"), "~9007199254740993", 9007199254740993, "fail", "digits lost"),
    (blob, "AP8=", "~00FF", b"\x00\xff", "pass", ""),
    (blob, W("123"), "~313233", b"123", "fail", "a number"),
    (blob, "AP4=", "~00FF", b"\x00\xff", "fail", "changed"),
    (date, "2024-01-01", "~2024-01-01", "2024-01-01", "pass", ""),
    (date, "2024-01-01T00:00:00Z", "~2024-01-01", "2024-01-01", "note", "time part"),
    (date, "2024-03-01T00:00:00Z", "~2024-02-30", "2024-02-30", "fail", "changed"),
    (date, "not a date", "~not a date", "not a date", "pass", ""),
    (stamp, "2024-01-01 12:34:56", "~2024-01-01 12:34:56", "2024-01-01 12:34:56", "pass", ""),
    (stamp, "2024-01-01T12:34:56Z", "~2024-01-01 12:34:56", "2024-01-01 12:34:56", "note", "marked as UTC"),
    (stamp, "2024-01-01T07:04:56Z", "~2024-01-01 12:34:56+05:30", "2024-01-01 12:34:56+05:30", "note", "same moment"),
    (stamp, "2024-01-01T12:34:56Z", "~2024-01-01 12:34:56+05:30", "2024-01-01 12:34:56+05:30", "fail", "offset replaced"),
    (stamp, "2024-01-01T12:34:56Z", "~2024-01-01T12:34:56", "2024-01-01T12:34:56", "note", "marked as UTC"),
    (stamp, "2024-01-01T12:34:56", "~2024-01-01 12:34:56", "2024-01-01 12:34:56", "note", "T separator"),
    (stamp, "2024-01-01T00:00:00Z", "~2024-01-01", "2024-01-01", "note", "time part"),
    (stamp, "2024-01-01T13:34:56Z", "~2024-01-01 12:34:56", "2024-01-01 12:34:56", "fail", "changed"),
    (boolean, W("1"), "~1", True, "pass", ""),
    (boolean, True, "~1", True, "pass", ""),
    (boolean, W("0"), "~1", True, "fail", "a number"),
]

bad = 0
for fn, v, j, value, want, word in CASES:
    outcome, reason = fn(v, j, value)
    if outcome != want or word not in reason:
        bad += 1
        print(f"WRONG {fn.__name__}: got {outcome!r} {reason!r}, wanted {want!r} with {word!r}   (v={v!r}, j={j!r})")
print("ok" if not bad else f"{bad} wrong", f"({len(CASES)} cases)")
sys.exit(1 if bad else 0)
