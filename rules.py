"""Pass / fail / note rules for the MCP database type report.

A server gets a SQL literal of one type and returns JSON. These rules decide
whether what came back is right.

  pass  nothing lost and the shape is what a client expects
  fail  information lost, wrong JSON type or an internal struct leaking
  note  nothing lost but awkward or inconsistent (reported, not called a bug)

Numbers are kept exactly as they were written on the wire (see WireNumber),
because the whole point is to catch values that only look fine after a
forgiving parser has already rounded them.
"""

from __future__ import annotations

import json
import re
from decimal import Decimal, InvalidOperation


class WireNumber:
    """A JSON number kept as the exact text the server sent."""

    def __init__(self, literal: str):
        self.literal = literal

    def __repr__(self) -> str:
        return f"WireNumber({self.literal})"


def parse_wire(text: str):
    """json.loads, but numbers stay as WireNumber so no digits are lost."""
    return json.loads(
        text,
        parse_int=WireNumber,
        parse_float=WireNumber,
        parse_constant=WireNumber,  # bare NaN / Infinity tokens (not valid JSON)
    )


def to_wire(value) -> str:
    """Turn a parsed value back into JSON text, numbers written verbatim."""
    if isinstance(value, WireNumber):
        return value.literal
    if isinstance(value, dict):
        return "{" + ", ".join(f"{json.dumps(k)}: {to_wire(v)}" for k, v in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ", ".join(to_wire(v) for v in value) + "]"
    return json.dumps(value, ensure_ascii=False)


def same(got, expected) -> bool:
    """Exact match between what came back and what the fixture expects."""
    if expected is None:
        return got is None
    if isinstance(expected, bool):
        return got is expected
    if isinstance(expected, (int, float)):
        if not isinstance(got, WireNumber):
            return False
        try:
            return Decimal(got.literal) == Decimal(str(expected))
        except InvalidOperation:
            return False
    if isinstance(expected, str):
        return isinstance(got, str) and got == expected
    if isinstance(expected, list):
        return (
            isinstance(got, list)
            and len(got) == len(expected)
            and all(same(g, e) for g, e in zip(got, expected))
        )
    if isinstance(expected, dict):
        return (
            isinstance(got, dict)
            and set(got) == set(expected)
            and all(same(got[k], expected[k]) for k in expected)
        )
    return False


def why_it_failed(got, expected) -> str:
    """One plain sentence on what went wrong, for the report."""
    if expected is None:
        return "NULL came back as a value"
    if got is None:
        if isinstance(expected, list):
            return "array came back as null"
        return "value came back as null"
    if isinstance(expected, dict) and isinstance(got, list):
        return "field names lost (object came back as a bare array)"
    if isinstance(expected, str) and isinstance(got, dict):
        return "internal struct leaked instead of the canonical text"
    if isinstance(expected, str) and isinstance(got, WireNumber):
        if re.fullmatch(r"-?\d+(\.\d+)?", expected):
            return "number came back with different digits"
        return "came back as a number instead of text"
    if isinstance(expected, (int, float)) and isinstance(got, str):
        return "number came back as a string"
    if isinstance(expected, (dict, list)) and isinstance(got, str):
        return "structured value came back as a string"
    return "differs from the expected value"


def matches_note(got, note: dict) -> bool:
    """A note is a known lossless but awkward form listed in the fixture."""
    if note.get("as") == "number" and not isinstance(got, WireNumber):
        return False
    if "equals" in note:
        return same(got, note["equals"])
    if "regex" in note:
        text = got if isinstance(got, str) else to_wire(got)
        return re.fullmatch(note["regex"], text) is not None
    return False


def classify(got, fixture: dict) -> tuple[str, str]:
    """Return (outcome, reason) for one fixture's result."""
    expected = fixture["expected"]
    if same(got, expected):
        return "pass", ""
    for note in fixture.get("notes", []):
        if matches_note(got, note):
            return "note", note.get("why", "lossless but not the expected form")
    return "fail", why_it_failed(got, expected)
