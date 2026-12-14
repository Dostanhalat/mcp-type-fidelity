"""Report v1: generated tests with the database as the judge.

    python -m harness.generate --server toolbox-bigquery
    python -m harness.generate --server toolbox-bigquery --n 100 --seed 7
    python -m harness.generate --server toolbox-bigquery --only INTERVAL TIME
    python -m harness.generate --server toolbox-bigquery --dry-run
    python -m harness.generate --server toolbox-postgres --mode table

What it does, per type:
  1. makes values: the fixed edge cases, one NULL and --n random ones
  2. sends them in batches. Each row carries the value twice:
         v  through the server's normal conversion
         j  the database's own text for it (CAST AS STRING, TO_JSON_STRING ...)
  3. a compare function per type decides pass / note / fail  (harness/compare.py)
  4. every failure is shrunk: simpler and simpler values are tried until the
     smallest one that still fails the same way is left
  5. equal failures are grouped into one finding with that smallest example

This style is called property-based testing: instead of listing inputs and
expected outputs by hand, you state a rule that must hold for every input
("what the server returns holds the same information as the database's own
text") and let the machine look for a counterexample.

Two modes:
  literal  (default) every value is typed into the query:  SELECT <literal> AS v
  table    the values are first stored in a real table (CREATE TABLE ... AS SELECT),
           then read back from its column:                  SELECT v FROM <table>
           This is the path real users take. A driver can decode a stored column
           differently from a literal, so both are worth running.

Output: results/<date>-<server>[-table]-generated.json and ...-findings.md
"""

from __future__ import annotations

import argparse
import asyncio
import datetime
import importlib
import json
import os
import random
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import rules  # noqa: E402
from harness.run import load_server  # noqa: E402


def batch_sql(gen, values) -> str:
    """One query for many values of one type. i keeps the rows in order."""
    parts = []
    for i, value in enumerate(values):
        lit = gen.to_sql(value)
        names = (" AS i", " AS v", " AS j") if i == 0 else ("", "", "")
        parts.append(f"SELECT {i}{names[0]}, {lit}{names[1]}, {gen.judge(lit)}{names[2]}")
    return "SELECT * FROM (\n  " + "\n  UNION ALL ".join(parts) + "\n) AS t ORDER BY i"


def table_sql(gen, values, table: str) -> tuple[list[str], str, str]:
    """(setup statements, select, drop) for reading the same values back from a stored column.

    By default the table is made with CREATE TABLE ... AS SELECT, so the column takes the
    type of the literal. A generator can set `column` (for example DATE or TINYINT) to get
    CREATE TABLE (v <column>) plus INSERT instead. That reaches declared types that no
    literal can produce, which is where drivers that convert by declared type differ.
    """
    parts = []
    for i, value in enumerate(values):
        names = (" AS i", " AS v") if i == 0 else ("", "")
        parts.append(f"SELECT {i}{names[0]}, {gen.to_sql(value)}{names[1]}")
    union = "\n  UNION ALL ".join(parts)
    column = getattr(gen, "column", None)
    if column:
        setup = [f"CREATE TABLE {table} (i INTEGER, v {column})", f"INSERT INTO {table} (i, v)\n  {union}"]
    else:
        setup = [f"CREATE TABLE {table} AS\n  {union}"]
    select = f"SELECT i, v, {gen.judge('v')} AS j FROM {table} ORDER BY i"
    return setup, select, f"DROP TABLE IF EXISTS {table}"


def check_result(result) -> None:
    """For statements with no rows to read (CREATE, DROP): only the error flag matters."""
    if getattr(result, "is_error", False) or getattr(result, "isError", False):
        texts = [b.text for b in result.content if getattr(b, "type", "") == "text"]
        raise RuntimeError("tool error: " + "\n".join(texts)[:300])


def rows_from_result(result) -> list[dict]:
    texts = [b.text for b in result.content if getattr(b, "type", "") == "text"]
    if getattr(result, "is_error", False) or getattr(result, "isError", False):
        raise RuntimeError("tool error: " + "\n".join(texts)[:300])
    rows: list = []
    for text in texts:
        parsed = rules.parse_wire(text)
        rows.extend(parsed if isinstance(parsed, list) else [parsed])
    return rows


class McpExecutor:
    """Runs batches through the server's SQL tool."""

    def __init__(self, session, tool: str, arg: str, mode: str = "literal", table_prefix: str = ""):
        self.session, self.tool, self.arg = session, tool, arg
        self.mode, self.table_prefix = mode, table_prefix
        self.queries = 0
        self.tables = 0

    async def call(self, sql: str):
        self.queries += 1
        return await self.session.call_tool(self.tool, {self.arg: sql})

    def repro(self, gen, value) -> str:
        """The smallest thing someone can paste to see a finding."""
        if self.mode == "table":
            table = f"{self.table_prefix}tf_repro"
            setup, _, _ = table_sql(gen, [value], table)
            return ";\n".join(" ".join(x.split()) for x in setup) + f";\nSELECT v FROM {table};\nDROP TABLE {table};"
        return f"SELECT {gen.to_sql(value)} AS v"

    async def rows(self, gen, values) -> list[dict]:
        if self.mode != "table":
            return rows_from_result(await self.call(batch_sql(gen, values)))
        self.tables += 1
        table = f"{self.table_prefix}tf_{os.getpid()}_{self.tables}"
        setup, select, drop = table_sql(gen, values, table)
        try:
            for statement in setup:
                check_result(await self.call(statement))
            return rows_from_result(await self.call(select))
        finally:
            try:
                await self.call(drop)
            except Exception:
                pass

    async def fetch(self, gen, values) -> list[tuple]:
        """-> one (status, v, j) per value. status is 'ok' or an error text."""
        if not values:
            return []
        try:
            rows = await self.rows(gen, values)
            by_i = {int(r["i"].literal): r for r in rows if isinstance(r, dict) and "i" in r}
            if len(by_i) != len(values):
                raise RuntimeError(f"expected {len(values)} rows, got {len(by_i)}")
            return [("ok", by_i[i].get("v"), by_i[i].get("j")) for i in range(len(values))]
        except Exception as exc:
            if len(values) == 1:
                return [(str(exc)[:300], None, None)]
            mid = len(values) // 2     # one bad value must not sink the batch
            return await self.fetch(gen, values[:mid]) + await self.fetch(gen, values[mid:])


def judge_one(gen, value, status, v, j) -> tuple[str, str]:
    from generators.bigquery import NULL
    if status != "ok":
        return "error", status
    if value is NULL:
        return ("pass", "") if v is None else ("fail", "NULL came back as a value")
    if j is None:
        return "error", "the database returned NULL as its own text (harness problem)"
    if isinstance(j, rules.WireNumber):
        j = j.literal
    try:
        return gen.compare(v, j, value)
    except Exception as exc:
        return "error", f"compare crashed: {exc!r}"[:300]


async def shrink(executor, gen, value, reason, got, said, rounds: int = 15):
    """Greedy: keep moving to the first simpler value that fails the same way."""
    for _ in range(rounds):
        candidates = gen.shrink(value)[:20]
        answers = await executor.fetch(gen, candidates)
        for cand, (status, v, j) in zip(candidates, answers):
            outcome, why = judge_one(gen, cand, status, v, j)
            if outcome == "fail" and why == reason:
                value, got, said = cand, v, j
                break
        else:
            break
    return value, got, said


async def run_type(executor, gen, n: int, rng, batch: int) -> dict:
    from generators.bigquery import NULL
    values = list(gen.edges) + ([NULL] if gen.nullable else []) + [gen.random(rng) for _ in range(n)]
    counts = {"pass": 0, "note": 0, "fail": 0, "error": 0}
    groups: dict[tuple, dict] = {}
    for start in range(0, len(values), batch):
        chunk = values[start:start + batch]
        for value, (status, v, j) in zip(chunk, await executor.fetch(gen, chunk)):
            outcome, reason = judge_one(gen, value, status, v, j)
            counts[outcome] += 1
            if outcome == "pass":
                continue
            g = groups.setdefault((outcome, reason), {"outcome": outcome, "reason": reason, "count": 0,
                                                      "value": value, "got": v, "said": j})
            g["count"] += 1
    findings = []
    for g in groups.values():
        value, got, said = g["value"], g["got"], g["said"]
        if g["outcome"] == "fail":
            value, got, said = await shrink(executor, gen, value, g["reason"], got, said)
        findings.append({
            "type": gen.name, "outcome": g["outcome"], "reason": g["reason"], "count": g["count"],
            "sql": executor.repro(gen, value) if hasattr(executor, "repro") else f"SELECT {gen.to_sql(value)} AS v",
            "got": "" if g["outcome"] == "error" else rules.to_wire(got),
            "database_says": said.literal if isinstance(said, rules.WireNumber) else said,
        })
    return {"type": gen.name, "values": len(values), "counts": counts, "findings": findings}


def findings_markdown(out: dict) -> str:
    lines = [f"# Generated tests: {out['label']}", "",
             f"{out['date']}, seed {out['seed']}, {out['total']['values']} values across {len(out['types'])} types, "
             f"{out['queries']} queries.", "",
             "| Type | Values | Pass | Note | Fail | Error |", "|---|---|---|---|---|---|"]
    for t in out["types"]:
        c = t["counts"]
        lines.append(f"| {t['type']} | {t['values']} | {c['pass']} | {c['note']} | {c['fail']} | {c['error']} |")
    for title, kind in (("Failures", "fail"), ("Notes", "note"), ("Errors (check the harness first)", "error")):
        found = [f for t in out["types"] for f in t["findings"] if f["outcome"] == kind]
        if not found:
            continue
        lines += ["", f"## {title}", ""]
        for f in found:
            lines += [f"### {f['type']}: {f['reason']}", "",
                      f"{f['count']} value(s). Smallest example:" if kind == "fail" else f"{f['count']} value(s). Example:",
                      "", "```sql", f["sql"], "```", ""]
            if kind != "error":
                lines += [f"- server returned: `{f['got'][:300]}`", f"- database's own text: `{str(f['database_says'])[:300]}`"]
    return "\n".join(lines) + "\n"


async def run_all(executor, generators, n, seed, batch, server_name, label) -> dict:
    rng = random.Random(seed)
    types = []
    for gen in generators:
        t = await run_type(executor, gen, n, rng, batch)
        c = t["counts"]
        print(f"  {gen.name:18} {t['values']:4} values   {c['pass']:4} pass {c['note']:4} note {c['fail']:4} fail {c['error']:4} error")
        for f in t["findings"]:
            print(f"      {f['outcome']:5} x{f['count']:<4} {f['reason']}\n            {f['sql'][:110]}\n            got {f['got'][:90]}")
        types.append(t)
    total = {k: sum(t["counts"][k] for t in types) for k in ("pass", "note", "fail", "error")}
    total["values"] = sum(t["values"] for t in types)
    return {"server": server_name, "label": label, "date": datetime.date.today().isoformat(), "seed": seed,
            "queries": getattr(executor, "queries", 0), "total": total, "types": types}


def save(out: dict) -> Path:
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    base = results / f"{out['date']}-{out['server']}"
    Path(f"{base}-generated.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    md = Path(f"{base}-findings.md")
    md.write_text(findings_markdown(out), encoding="utf-8")
    return md


async def main_async(args) -> None:
    server = load_server(args.server)
    module = importlib.import_module(f"generators.{server.get('generators', server['fixtures'])}")
    generators = [g for g in module.GENERATORS if not args.only or g.name in args.only]
    if args.mode == "literal":
        skipped = [g.name for g in generators if getattr(g, "table_only", False)]
        generators = [g for g in generators if not getattr(g, "table_only", False)]
        if skipped:
            print("Table mode only, skipped here: " + ", ".join(skipped))
    if not generators:
        sys.exit("No such type. Types: " + ", ".join(g.name for g in module.GENERATORS))

    prefix = server.get("table_prefix", "")
    if args.mode == "table" and server.get("needs_table_prefix") and not prefix:
        sys.exit(f"Table mode on {args.server} needs a dataset: add  table_prefix: your_dataset.  to its entry in servers.yaml")

    if args.dry_run:      # print one small query per type, run nothing
        rng = random.Random(args.seed)
        for gen in generators:
            sample = list(gen.edges[:2]) + [gen.random(rng)]
            if args.mode == "table":
                setup, select, drop = table_sql(gen, sample, prefix + "tf_sample")
                print(f"-- {gen.name}\n" + ";\n".join(setup + [select, drop]) + ";\n")
            else:
                print(f"-- {gen.name}\n{batch_sql(gen, sample)}\n")
        return

    env = {**os.environ, **{k: str(v) for k, v in (server.get("env") or {}).items()}}
    params = StdioServerParameters(command=os.path.expanduser(server["command"]), args=server.get("args", []), env=env)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            executor = McpExecutor(session, server["sql_tool"], server["sql_arg"], args.mode, prefix)
            name, label = args.server, server.get("label", args.server)
            if args.mode == "table":
                name, label = name + "-table", label + ", values read from table columns"
            out = await run_all(executor, generators, args.n, args.seed, args.batch, name, label)
    t = out["total"]
    print(f"\n{t['values']} values: {t['pass']} pass, {t['note']} note, {t['fail']} fail, {t['error']} error "
          f"({out['queries']} queries)")
    print(f"Saved {save(out).relative_to(ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generated tests with the database as the judge")
    parser.add_argument("--server", required=True, help="a name from servers.yaml")
    parser.add_argument("--n", type=int, default=40, help="random values per type (default 40)")
    parser.add_argument("--seed", type=int, default=1, help="same seed, same values (default 1)")
    parser.add_argument("--batch", type=int, default=20, help="values per query (default 20)")
    parser.add_argument("--only", nargs="*", help="run only these types, e.g. INTERVAL TIME")
    parser.add_argument("--mode", choices=["literal", "table"], default="literal",
                        help="literal: values typed into the query (default). table: values stored in a table and read back")
    parser.add_argument("--dry-run", action="store_true", help="print sample queries and exit")
    asyncio.run(main_async(parser.parse_args()))


if __name__ == "__main__":
    main()
