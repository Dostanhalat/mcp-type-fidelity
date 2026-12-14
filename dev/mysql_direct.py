"""Dev check for the MySQL generators, with no MCP server involved.

    python -m dev.mysql_direct --host 127.0.0.1 --user tf --password devpass --database tf
    python -m dev.mysql_direct ... --mode table

Runs the same generated queries through PyMySQL with every type converter turned off, so
each value arrives as MySQL's own text (binary values as base64). That stands in for a
server that converts nothing. 0 errors here means every generated query is valid SQL and
every judge is readable, so errors in a real run belong to the server.
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import json
import sys
from pathlib import Path

import pymysql

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import rules  # noqa: E402
from generators import mysql  # noqa: E402
from harness.generate import batch_sql, findings_markdown, run_all, table_sql  # noqa: E402


def plain(value):
    if isinstance(value, (bytes, bytearray)):
        return base64.b64encode(bytes(value)).decode()
    return value


class MysqlExecutor:
    def __init__(self, conn, mode: str = "literal"):
        self.conn, self.mode, self.queries, self.tables = conn, mode, 0, 0

    def execute(self, sql: str):
        self.queries += 1
        with self.conn.cursor() as cur:
            cur.execute(sql)
            if cur.description is None:
                return None
            names = [d[0] for d in cur.description]
            return [{n: plain(x) for n, x in zip(names, row)} for row in cur.fetchall()]

    def rows(self, gen, values):
        if self.mode != "table":
            raw = self.execute(batch_sql(gen, values))
        else:
            self.tables += 1
            setup, select, drop = table_sql(gen, values, f"tf_{self.tables}")
            try:
                for statement in setup:
                    self.execute(statement)
                raw = self.execute(select)
            finally:
                self.execute(drop)
        # numbers arrive as text with converters off: put them back as JSON numbers
        for row in raw:
            row["i"] = int(row["i"])
        return rules.parse_wire(json.dumps(raw))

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
    parser = argparse.ArgumentParser(description="MySQL generators through PyMySQL (no MCP server)")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=3306)
    parser.add_argument("--user", default="tf")
    parser.add_argument("--password", default="devpass")
    parser.add_argument("--database", default="tf")
    parser.add_argument("--n", type=int, default=40)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--batch", type=int, default=20)
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--mode", choices=["literal", "table"], default="literal")
    args = parser.parse_args()
    conn = pymysql.connect(host=args.host, port=args.port, user=args.user, password=args.password,
                           database=args.database, charset="utf8mb4", conv={}, autocommit=True)
    gens = [g for g in mysql.GENERATORS if not args.only or g.name in args.only]
    if args.mode == "literal":
        gens = [g for g in gens if not getattr(g, "table_only", False)]
    executor = MysqlExecutor(conn, args.mode)
    out = asyncio.run(run_all(executor, gens, args.n, args.seed, args.batch, "mysql-direct",
                              "PyMySQL with converters off (baseline, no MCP server)"))
    out["queries"] = executor.queries
    t = out["total"]
    print(f"\n{t['values']} values: {t['pass']} pass, {t['note']} note, {t['fail']} fail, {t['error']} error")
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    path = results / f"{out['date']}-mysql-direct{'-table' if args.mode == 'table' else ''}-findings.md"
    path.write_text(findings_markdown(out), encoding="utf-8")
    print(f"Saved {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
