"""Run every fixture through one MCP database server and save what comes back.

    python -m harness.run --server toolbox-bigquery
    python -m harness.run --server toolbox-bigquery --only struct interval

What it does:
  1. starts the server from servers.yaml and connects to it as an MCP client
  2. for each fixture calls the server's SQL tool with  SELECT <sql> AS v
  3. pulls the value of v out of the tool result
  4. asks rules.classify() for pass / fail / note
  5. writes results/<date>-<server>.json
"""

from __future__ import annotations

import argparse
import asyncio
import datetime
import json
import os
import sys
from pathlib import Path

import yaml
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import rules  # noqa: E402


def load_server(name: str) -> dict:
    servers = yaml.safe_load((ROOT / "servers.yaml").read_text(encoding="utf-8"))
    if name not in servers:
        sys.exit(f"Unknown server '{name}'. In servers.yaml: {', '.join(servers)}")
    return servers[name]


def load_fixtures(name: str) -> list[dict]:
    return yaml.safe_load((ROOT / "fixtures" / f"{name}.yaml").read_text(encoding="utf-8"))


def extract_value(result) -> tuple[object, str]:
    """Get the value of column v from a tool result.

    Servers differ in how they return rows: one text block holding a JSON list
    of rows, one text block per row, or a single row object. All three end up
    as a list of row dicts here. Returns (value, raw_text).
    """
    texts = [block.text for block in result.content if getattr(block, "type", "") == "text"]
    raw_text = "\n".join(texts)
    if getattr(result, "is_error", False) or getattr(result, "isError", False):
        raise RuntimeError(f"tool error: {raw_text[:300]}")

    rows: list = []
    for text in texts:
        parsed = rules.parse_wire(text)
        if isinstance(parsed, list):
            rows.extend(parsed)
        else:
            rows.append(parsed)
    if not rows:
        raise RuntimeError("no rows returned")
    row = rows[0]
    if not isinstance(row, dict) or "v" not in row:
        raise RuntimeError(f"row has no column v: {raw_text[:300]}")
    return row["v"], raw_text


async def run(server_name: str, only: list[str] | None) -> Path:
    server = load_server(server_name)
    fixtures = load_fixtures(server["fixtures"])
    if only:
        fixtures = [f for f in fixtures if f["id"] in only]

    # The SDK passes only a few environment variables by default. Database
    # servers need the rest (credentials, HOME), so pass everything.
    env = {**os.environ, **{k: str(v) for k, v in (server.get("env") or {}).items()}}
    params = StdioServerParameters(
        command=os.path.expanduser(server["command"]),
        args=server.get("args", []),
        env=env,
    )

    cells = []
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tool_names = [t.name for t in (await session.list_tools()).tools]
            if server["sql_tool"] not in tool_names:
                sys.exit(f"Tool '{server['sql_tool']}' not found. Server has: {', '.join(tool_names)}")

            for fx in fixtures:
                sql = f"SELECT {fx['sql']} AS v"
                cell = {"id": fx["id"], "type": fx["type"], "sql": sql,
                        "expected": json.dumps(fx["expected"], ensure_ascii=False),
                        "known": fx.get("known", "")}
                try:
                    result = await session.call_tool(server["sql_tool"], {server["sql_arg"]: sql})
                    value, raw = extract_value(result)
                    outcome, reason = rules.classify(value, fx)
                    cell.update(outcome=outcome, reason=reason, got=rules.to_wire(value))
                except Exception as exc:  # one bad type must not stop the run
                    cell.update(outcome="error", reason=str(exc)[:300], got="")
                cells.append(cell)
                print(f"  {cell['outcome']:5}  {str(fx['type']):22} {str(cell['got'])[:60]}")

    counts = {k: sum(c["outcome"] == k for c in cells) for k in ("pass", "fail", "note", "error")}
    out = {
        "server": server_name,
        "label": server.get("label", server_name),
        "date": datetime.date.today().isoformat(),
        "counts": counts,
        "cells": cells,
    }
    results_dir = ROOT / "results"
    results_dir.mkdir(exist_ok=True)
    path = results_dir / f"{out['date']}-{server_name}.json"
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n{counts['pass']} pass, {counts['fail']} fail, {counts['note']} note, {counts['error']} error")
    print(f"Saved {path.relative_to(ROOT)}")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--server", required=True, help="a name from servers.yaml")
    parser.add_argument("--only", nargs="*", help="run only these fixture ids")
    args = parser.parse_args()
    asyncio.run(run(args.server, args.only))


if __name__ == "__main__":
    main()
