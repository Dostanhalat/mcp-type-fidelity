"""Offline test for the generated tests: a pretend database with bugs planted on purpose.

    python -m tests.test_generate

No server and no BigQuery needed. FakeExecutor answers like a correct server
except for the planted bugs, and the test checks that each one is found and
shrunk to a small example.
"""

import asyncio
import base64
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import rules
from generators import bigquery as bq
from harness import generate


def interval_text(v, pad=True):
    s1, y, mo, s2, d, s3, h, mi, s, frac = v
    a = "-" if s1 < 0 and (y or mo) else ""
    b = "-" if s2 < 0 and d else ""
    c = "-" if s3 < 0 and (h or mi or s or frac.strip("0")) else ""
    frac = frac.rstrip("0")
    if frac and pad:
        frac = frac.ljust(3 if len(frac) <= 3 else 6, "0")
    return f"{a}{y}-{mo} {b}{d} {c}{h}:{mi}:{s}" + ("." + frac if frac else "")


def struct_obj(v):
    return {"a": v[0], "b": v[1], "c": v[2]}


class FakeExecutor:
    """(v as wire JSON text, j) for a few types; bugs listed in BUGS are switched on."""

    def __init__(self, bugs):
        self.bugs, self.queries = bugs, 0

    def answer(self, gen, value):
        if value is bq.NULL:
            return "null", None
        n = gen.name
        if n == "INT64":
            return str(value), str(value)
        if n == "INTERVAL":
            good = interval_text(value)
            sent = value
            if "interval" in self.bugs and value[5] < 0 and value[6] == 0:
                sent = value[:5] + (1,) + value[6:]           # minus sign dropped when the hours are zero
            return json.dumps(interval_text(sent, pad="interval_trim" not in self.bugs)), good
        if n == "STRUCT":
            wire = json.dumps(list(value) if "struct" in self.bugs else struct_obj(value), ensure_ascii=False)
            return wire, json.dumps(struct_obj(value), ensure_ascii=False)
        if n == "ARRAY<INT64>":
            good = json.dumps(list(value))
            return ("null" if "empty_array" in self.bugs and not value else good), good
        if n == "NUMERIC":
            from decimal import Decimal
            text = format(Decimal(value).normalize(), "f")
            return (repr(float(value)) if "numeric" in self.bugs else json.dumps(text)), text
        if n == "BYTES":
            b64 = base64.b64encode(value).decode()
            return json.dumps(b64), b64
        if n == "STRING":
            return json.dumps(value, ensure_ascii=False), value
        raise KeyError(n)

    async def fetch(self, gen, values):
        self.queries += 1
        out = []
        for value in values:
            wire, j = self.answer(gen, value)
            out.append(("ok", rules.parse_wire(wire), j))
        return out


TYPES = [bq.INT64, bq.INTERVAL, bq.STRUCT, bq.ARRAY_INT64, bq.NUMERIC, bq.BYTES, bq.STRING]


def run(bugs):
    return asyncio.run(generate.run_all(FakeExecutor(bugs), TYPES, 60, 3, 20, "fake", "fake"))


def fails(out):
    return {(f["type"], f["reason"]): f for t in out["types"] for f in t["findings"] if f["outcome"] == "fail"}


def main():
    clean = run(set())
    assert clean["total"]["fail"] == 0 and clean["total"]["error"] == 0, clean["total"]
    assert clean["total"]["note"] > 0            # INT64 above 2^53 as a number

    out = run({"interval", "struct", "empty_array", "numeric"})
    found = fails(out)
    assert out["total"]["error"] == 0, out["total"]

    f = found[("INTERVAL", "interval changed (a minus sign was lost)")]
    assert "-0:" in f["sql"], f["sql"]
    f = found[("STRUCT", "field names lost (object came back as a bare array)")]
    assert f["sql"] == "SELECT STRUCT(0 AS a, '' AS b, FALSE AS c) AS v", f["sql"]
    f = found[("ARRAY<INT64>", "array came back as null")]
    assert f["sql"] == "SELECT ARRAY<INT64>[] AS v", f["sql"]
    assert any(t == "NUMERIC" for t, _ in found), found.keys()
    trimmed = run({"interval_trim"})             # same interval, fewer fraction digits: a note, not a failure
    assert trimmed["total"]["fail"] == 0, trimmed["total"]
    assert any(f["reason"] == "same interval, fraction digits padded or trimmed"
               for t in trimmed["types"] for f in t["findings"]), "trimmed fraction was not noted"
    for (t, reason), f in found.items():
        print(f"found  {t:14} x{f['count']:<3} {reason}\n       smallest: {f['sql']}\n       got {f['got']}   database says {f['database_says']}")
    print(generate.findings_markdown(out)[:400])
    print("ok")


if __name__ == "__main__":
    main()
