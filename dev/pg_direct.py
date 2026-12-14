"""Dev check for the Postgres generators, with no MCP server involved.

    python -m dev.pg_direct                      (uses PG* env vars or the flags below)
    python -m dev.pg_direct --only INTERVAL --n 100

Runs the same generated queries straight through psql and lets Postgres's own
to_json stand in for the server. Two uses:
  1. proves every generated query is valid SQL and every judge is readable
     (0 errors here means errors in a real run belong to the server)
  2. shows what Postgres itself does with each type when asked for JSON,
     a baseline to hold a server's answers against
"""

from __future__ import annotations

import argparse
import asyncio
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import rules  # noqa: E402
from generators import postgres  # noqa: E402
from harness.generate import batch_sql, findings_markdown, run_all, table_sql  # noqa: E402


class PsqlExecutor:
    def __init__(self, psql_args: list[str], mode: str = "literal"):
        self.psql_args, self.mode, self.queries, self.tables = psql_args, mode, 0, 0

    def psql(self, sql: str) -> str:
        self.queries += 1
        done = subprocess.run(["psql", *self.psql_args, "-X", "-At", "-q", "-v", "ON_ERROR_STOP=1", "-c", sql],
                              capture_output=True, text=True, env={**os.environ, "PGTZ": "UTC"})
        if done.returncode != 0:
            raise RuntimeError(done.stderr.strip()[:300])
        return done.stdout

    def run(self, sql: str):
        return rules.parse_wire(self.psql(
            f"SELECT coalesce(json_agg(row_to_json(q) ORDER BY q.i), '[]') FROM ({sql}) q"))

    def run_table(self, gen, values):
        self.tables += 1
        setup, select, drop = table_sql(gen, values, f"tf_{os.getpid()}_{self.tables}")
        try:
            for statement in setup:
                self.psql(statement)
            return self.run(select.replace(" ORDER BY i", ""))
        finally:
            try:
                self.psql(drop)
            except Exception:
                pass

    async def fetch(self, gen, values):
        if not values:
            return []
        try:
            rows = self.run_table(gen, values) if self.mode == "table" else self.run(batch_sql(gen, values))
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
    parser = argparse.ArgumentParser(description="Postgres generators through psql (no MCP server)")
    parser.add_argument("--n", type=int, default=40)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--batch", type=int, default=20)
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--mode", choices=["literal", "table"], default="literal")
    parser.add_argument("--psql", nargs=argparse.REMAINDER, default=[],
                        help="everything after --psql goes to psql, e.g. --psql -h localhost -U postgres -d postgres")
    args = parser.parse_args()
    gens = [g for g in postgres.GENERATORS if not args.only or g.name in args.only]
    executor = PsqlExecutor(args.psql, args.mode)
    out = asyncio.run(run_all(executor, gens, args.n, args.seed, args.batch, "postgres-direct",
                              "Postgres to_json (baseline, no MCP server)"))
    out["queries"] = executor.queries
    t = out["total"]
    print(f"\n{t['values']} values: {t['pass']} pass, {t['note']} note, {t['fail']} fail, {t['error']} error")
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    path = results / f"{out['date']}-postgres-direct-findings.md"
    path.write_text(findings_markdown(out), encoding="utf-8")
    print(f"Saved {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
