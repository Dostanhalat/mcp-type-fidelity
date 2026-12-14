"""Dev check for the SQLite generators, with no MCP server involved.

    python -m dev.sqlite_direct
    python -m dev.sqlite_direct --mode table --only DATE DATETIME

Runs the same generated queries through Python's sqlite3 module, which hands back each
value by its storage class and guesses nothing. 0 errors here means every generated query
is valid SQL and every judge is readable, so errors in a real run belong to the server.
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import json
import math
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import rules  # noqa: E402
from generators import sqlite  # noqa: E402
from harness.generate import batch_sql, findings_markdown, run_all, table_sql  # noqa: E402


def plain(value):
    """What a server that guesses nothing would put on the wire."""
    if isinstance(value, bytes):
        return base64.b64encode(value).decode()
    if isinstance(value, float) and (math.isinf(value) or value != value):
        return "NaN" if value != value else ("Infinity" if value > 0 else "-Infinity")
    return value


class SqliteExecutor:
    def __init__(self, mode: str = "literal"):
        self.db, self.mode, self.queries, self.tables = sqlite3.connect(":memory:"), mode, 0, 0

    def select(self, sql: str):
        self.queries += 1
        cur = self.db.execute(sql)
        names = [d[0] for d in cur.description]
        rows = [{n: plain(x) for n, x in zip(names, row)} for row in cur.fetchall()]
        return rules.parse_wire(json.dumps(rows))

    def rows(self, gen, values):
        if self.mode != "table":
            return self.select(batch_sql(gen, values))
        self.tables += 1
        setup, select, drop = table_sql(gen, values, f"tf_{self.tables}")
        try:
            for statement in setup:
                self.queries += 1
                self.db.execute(statement)
            return self.select(select)
        finally:
            self.db.execute(drop)

    async def fetch(self, gen, values):
        if not values:
            return []
        try:
            rows = self.rows(gen, values)
            by_i = {int(r["i"].literal): r for r in rows}
            if len(by_i) != len(values):
                raise RuntimeError(f"expected {len(values)} rows, got {len(by_i)}")
            return [("ok", by_i[i].get("v"), by_i[i].get("j")) for i in range(len(values))]
        except Exception as exc:
            if len(values) == 1:
                return [(str(exc)[:300], None, None)]
            mid = len(values) // 2
            return await self.fetch(gen, values[:mid]) + await self.fetch(gen, values[mid:])


def main() -> None:
    parser = argparse.ArgumentParser(description="SQLite generators through Python's sqlite3 (no MCP server)")
    parser.add_argument("--n", type=int, default=40)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--batch", type=int, default=20)
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--mode", choices=["literal", "table"], default="literal")
    args = parser.parse_args()
    gens = [g for g in sqlite.GENERATORS if not args.only or g.name in args.only]
    executor = SqliteExecutor(args.mode)
    out = asyncio.run(run_all(executor, gens, args.n, args.seed, args.batch, "sqlite-direct",
                              "Python sqlite3 (baseline, no MCP server)"))
    out["queries"] = executor.queries
    t = out["total"]
    print(f"\n{t['values']} values: {t['pass']} pass, {t['note']} note, {t['fail']} fail, {t['error']} error")
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    path = results / f"{out['date']}-sqlite-direct{'-table' if args.mode == 'table' else ''}-findings.md"
    path.write_text(findings_markdown(out), encoding="utf-8")
    print(f"Saved {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
