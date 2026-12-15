"""Run every check on one or more servers and print one table.

    python -m harness.all --server toolbox-postgres
    python -m harness.all --server toolbox-postgres toolbox-mysql
    python -m harness.all --all
    python -m harness.all --all --readme        also writes the results into README.md
    python -m harness.all --server reference-sqlite --strict   exit 1 on any fail or error (CI)
    python -m harness.all --server A B --from-results 2026-12-14   rebuild the README results, run nothing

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
import re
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


UNREADABLE = "the call returned no readable result, so the other values in it were lost too"


def short_link(url: str) -> str:
    """https://github.com/googleapis/mcp-toolbox/pull/4812 -> mcp-toolbox#4812. Plain notes stay as they are."""
    if not url.startswith("https://"):
        return url
    parts = url.rstrip("/").split("/")
    return f"[{parts[-3]}#{parts[-1]}]({url})" if len(parts) >= 5 else url


JSON_TEXT = re.compile(r"^text that reads as JSON came back as (an? |)(\w+) instead of a string$")


def merge_json_text(why: dict[str, int]) -> dict[str, int]:
    """Text that looks like JSON can come back as any JSON type; one line says it instead of six."""
    kinds, total, out = [], 0, {}
    for r, n in why.items():
        m = JSON_TEXT.match(r)
        if m:
            kinds.append(m.group(1) + m.group(2)); total += n
        else:
            out[r] = n
    if kinds:
        merged = f"text that reads as JSON came back as JSON ({', '.join(kinds)}) instead of a string"
        out = {merged: total, **out}
    return out


def tracked_text(links: list) -> str:
    """'Tracked: links' for issue links, 'Note: text' for plain notes, 'Tracked: no issue yet' for nothing."""
    if links and not any(str(u).startswith("https://") for u in links):
        return "Note: " + "; ".join(links)
    return "Tracked: " + (", ".join(short_link(u) for u in links) if links else "no issue yet")


def failing_types(name: str, today: str | None = None) -> list[str]:
    """One line per type that failed in any check, newest results of this server, with known links."""
    server = run.load_server(name)
    database = server.get("generators") or server.get("fixtures") or ""
    known_file = ROOT / "known.yaml"
    known = (yaml.safe_load(known_file.read_text(encoding="utf-8")) or {}).get(database, {}) if known_file.exists() else {}
    today = today or datetime.date.today().isoformat()
    reasons: dict[str, dict[str, int]] = {}
    for suffix in ("-generated.json", "-table-generated.json"):
        path = ROOT / "results" / f"{today}-{name}{suffix}"
        if not path.exists():
            continue
        for t in json.loads(path.read_text(encoding="utf-8"))["types"]:
            for f in t["findings"]:
                if f["outcome"] in ("fail", "error"):
                    reason = f["reason"] if f["outcome"] == "fail" else UNREADABLE
                    seen = reasons.setdefault(t["type"], {})
                    seen[reason] = max(seen.get(reason, 0), f["count"])
    fixtures = ROOT / "results" / f"{today}-{name}.json"
    if fixtures.exists():
        for cell in json.loads(fixtures.read_text(encoding="utf-8"))["cells"]:
            if cell["outcome"] in ("fail", "error") and not any(cell["type"].startswith(t) for t in reasons):
                reason = cell["reason"] if cell["outcome"] == "fail" else UNREADABLE
                reasons.setdefault(cell["type"], {})[reason] = 1
    lines = []
    for type_name, why in reasons.items():
        why = merge_json_text(why)
        entry = known.get(type_name) or next((v for k, v in known.items() if type_name.startswith(k + " ")), None) or []
        if isinstance(entry, dict):
            parts = []
            for r, n in why.items():
                links = next((v for k, v in entry.items() if k in r), [])
                t = tracked_text(links)
                parts.append(f"{r} ({n}), {t[0].lower()}{t[1:]}")
            lines.append(f"- **{type_name.replace('<', '&lt;')}**: " + "; ".join(parts))
            continue
        text = "; ".join(f"{r} ({n})" for r, n in why.items())
        lines.append(f"- **{type_name.replace('<', '&lt;')}**: {text}. {tracked_text(entry)}")
    return lines


def readme_section(results: dict[str, list], date: str | None = None) -> str:
    date = date or datetime.date.today().isoformat()
    out = [f"Run on {date}, 40 random values per type plus edge cases, seed 1.", "",
           summary(results), "",
           "Each count is one value, not one bug: a bug that breaks 40 values counts 40 times. "
           "**Note** means the value arrived intact but in an unexpected form, and [RULES.md](RULES.md) "
           "says where that line is for every type. The bugs behind the fails are listed below, "
           "each with the issue that tracks it.", ""]
    for name in results:
        label = run.load_server(name).get("label", name)
        lines = failing_types(name, date)
        out += [f"**{label}**: no failures." if not lines else f"**{label}**:", *lines, ""]
    return "\n".join(out).rstrip()


def write_readme(section: str) -> None:
    start, end = "<!-- results:start -->", "<!-- results:end -->"
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if start not in text or end not in text:
        sys.exit("README.md has no results markers")
    head, rest = text.split(start, 1)
    readme.write_text(f"{head}{start}\n{section}\n{end}{rest.split(end, 1)[1]}", encoding="utf-8")


def summary(results: dict[str, list]) -> str:
    lines = ["| Server | Check | Pass | Note | Fail | Error |", "|---|---|---|---|---|---|"]
    for name, rows in results.items():
        for check, counts in rows:
            if isinstance(counts, str):
                lines.append(f"| {name} | {check} | {counts} | | | |")
            else:
                lines.append(f"| {name} | {check} | " + " | ".join(str(counts[k]) for k in KINDS) + " |")
    return "\n".join(lines)


def saved_results(names: list[str], date: str) -> dict[str, list]:
    """The counts of a run that already happened, read from results/."""
    results = {}
    for name in names:
        rows = []
        for check, suffix, key in (("fixtures", "", "counts"), ("literal", "-generated", "total"),
                                   ("table", "-table-generated", "total")):
            path = ROOT / "results" / f"{date}-{name}{suffix}.json"
            if path.exists():
                rows.append((check, counts_of(path, key)))
        results[name] = rows
    return results


async def main_async(args) -> None:
    names = servers_to_test(args.server, args.all)
    if not names:
        sys.exit("Name a server with --server, or use --all")
    if args.from_results:
        date = args.from_results
        results = saved_results(names, date)
        write_readme(readme_section(results, date))
        print(summary(results) + "\n\nWrote the results into README.md")
        return
    results = {}
    for name in names:
        results[name] = await check_server(name, args.n, args.seed, args.batch)
    table = summary(results)
    out = ROOT / "results" / f"{datetime.date.today().isoformat()}-summary.md"
    out.write_text(f"# Type fidelity summary\n\n{table}\n", encoding="utf-8")
    print("\n" + table + f"\n\nSaved {out.relative_to(ROOT)}")
    if args.readme:
        write_readme(readme_section(results))
        print("Wrote the results into README.md")
    if args.strict:
        bad = [f"{name} {check}" for name, rows in results.items() for check, counts in rows
               if isinstance(counts, str) and not counts.startswith("skipped")
               or isinstance(counts, dict) and (counts["fail"] or counts["error"])]
        if bad:
            sys.exit("Fail or error in: " + ", ".join(bad))


def main() -> None:
    parser = argparse.ArgumentParser(description="Run fixtures and both generated modes, print one table")
    parser.add_argument("--server", nargs="*", help="one or more names from servers.yaml")
    parser.add_argument("--all", action="store_true", help="every server in servers.yaml that has generators")
    parser.add_argument("--n", type=int, default=40, help="random values per type (default 40)")
    parser.add_argument("--seed", type=int, default=1, help="same seed, same values (default 1)")
    parser.add_argument("--batch", type=int, default=20, help="values per query (default 20)")
    parser.add_argument("--readme", action="store_true", help="write the results into README.md")
    parser.add_argument("--strict", action="store_true", help="exit 1 on any fail or error")
    parser.add_argument("--from-results", metavar="DATE", help="don't run anything: rebuild the README from the results saved on DATE")
    asyncio.run(main_async(parser.parse_args()))


if __name__ == "__main__":
    main()
