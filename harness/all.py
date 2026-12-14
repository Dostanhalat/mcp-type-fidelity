"""Run every check on one or more servers and print one table.

    python -m harness.all --server toolbox-postgres
    python -m harness.all --server toolbox-postgres toolbox-mysql
    python -m harness.all --all

For each server: the hand-picked fixtures, the generated tests with values typed into the
query, and the generated tests with values read back from table columns. Table mode is
skipped for a server that needs a dataset (table_prefix) and has none configured.

The single-mode commands still exist for working on one thing at a time:
    python -m harness.run --server X                 fixtures only
    python -m harness.generate --server X            generated, literal
    python -m harness.generate --server X --mode table
"""

from __future__ import annotations

import argparse
import asyncio
import datetime
import json
import sys
from argparse import Namespace
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import generate, run  # noqa: E402

KINDS = ("pass", "note", "fail", "error")


def servers_to_test(names: list[str] | None, everything: bool) -> list[str]:
    servers = yaml.safe_load((ROOT / "servers.yaml").read_text(encoding="utf-8"))
    if everything:
        return [name for name, cfg in servers.items() if (cfg.get("generators") or cfg.get("fixtures")) and not name.startswith("fake")]
    unknown = [n for n in names or [] if n not in servers]
    if unknown:
        sys.exit(f"Unknown server(s): {', '.join(unknown)}. In servers.yaml: {', '.join(servers)}")
    return names or []


def counts_of(path: Path, key: str) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    counts = data[key]
    return {k: counts.get(k, 0) for k in KINDS}


async def check_server(name: str, n: int, seed: int, batch: int) -> list[tuple[str, dict | str]]:
    server = run.load_server(name)
    today = datetime.date.today().isoformat()
    rows: list[tuple[str, dict | str]] = []

    print(f"\n=== {name}: fixtures")
    try:
        await run.run(name, None)
        rows.append(("fixtures", counts_of(ROOT / "results" / f"{today}-{name}.json", "counts")))
    except (Exception, SystemExit) as exc:
        rows.append(("fixtures", f"did not run: {str(exc)[:120]}"))

    modes = ["literal", "table"]
    if server.get("needs_table_prefix") and not server.get("table_prefix"):
        modes = ["literal"]
        rows.append(("table", "skipped: add table_prefix to this server in servers.yaml"))
    for mode in modes:
        print(f"\n=== {name}: generated, {mode}")
        args = Namespace(server=name, n=n, seed=seed, batch=batch, only=None, mode=mode, dry_run=False)
        try:
            await generate.main_async(args)
            suffix = "-table" if mode == "table" else ""
            rows.append((mode, counts_of(ROOT / "results" / f"{today}-{name}{suffix}-generated.json", "total")))
        except (Exception, SystemExit) as exc:
            rows.append((mode, f"did not run: {str(exc)[:120]}"))
    return rows


def summary(results: dict[str, list]) -> str:
    lines = ["| Server | Check | Pass | Note | Fail | Error |", "|---|---|---|---|---|---|"]
    for name, rows in results.items():
        for check, counts in rows:
            if isinstance(counts, str):
                lines.append(f"| {name} | {check} | {counts} | | | |")
            else:
                lines.append(f"| {name} | {check} | " + " | ".join(str(counts[k]) for k in KINDS) + " |")
    return "\n".join(lines)


async def main_async(args) -> None:
    names = servers_to_test(args.server, args.all)
    if not names:
        sys.exit("Name a server with --server, or use --all")
    results = {}
    for name in names:
        results[name] = await check_server(name, args.n, args.seed, args.batch)
    table = summary(results)
    out = ROOT / "results" / f"{datetime.date.today().isoformat()}-summary.md"
    out.write_text(f"# Type fidelity summary\n\n{table}\n", encoding="utf-8")
    print("\n" + table + f"\n\nSaved {out.relative_to(ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run fixtures and both generated modes, print one table")
    parser.add_argument("--server", nargs="*", help="one or more names from servers.yaml")
    parser.add_argument("--all", action="store_true", help="every server in servers.yaml that has generators")
    parser.add_argument("--n", type=int, default=40, help="random values per type (default 40)")
    parser.add_argument("--seed", type=int, default=1, help="same seed, same values (default 1)")
    parser.add_argument("--batch", type=int, default=20, help="values per query (default 20)")
    asyncio.run(main_async(parser.parse_args()))


if __name__ == "__main__":
    main()
