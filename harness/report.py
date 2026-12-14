"""Turn the newest results file of each server into the README table.

    python -m harness.report

Writes the table between the report markers in README.md and prints it.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- report:start -->", "<!-- report:end -->"
MARK = {"pass": "✅ pass", "fail": "❌ fail", "note": "⚠️ note", "error": "💥 error"}


def newest_results() -> list[dict]:
    """One results file per server: the latest by date in the file name."""
    latest: dict[str, Path] = {}
    for path in sorted((ROOT / "results").glob("*.json")):
        server = json.loads(path.read_text(encoding="utf-8"))["server"]
        latest[server] = path  # sorted by name, so the last one wins
    return [json.loads(p.read_text(encoding="utf-8")) for p in latest.values()]


def code(text: str) -> str:
    return "`" + text.replace("|", "\\|").replace("`", "'") + "`" if text else ""


def build() -> str:
    runs = newest_results()
    if not runs:
        return "_No results yet. Run `python -m harness.run --server <name>` first._"

    types: list[str] = []
    for run in runs:
        for cell in run["cells"]:
            if cell["type"] not in types:
                types.append(cell["type"])

    lines = ["| Type | " + " | ".join(r["label"] for r in runs) + " |",
             "|---|" + "---|" * len(runs)]
    for t in types:
        row = [t.replace("<", "&lt;")]
        for run in runs:
            cell = next((c for c in run["cells"] if c["type"] == t), None)
            row.append(MARK[cell["outcome"]] if cell else "")
        lines.append("| " + " | ".join(row) + " |")

    lines.append("")
    for run in runs:
        c = run["counts"]
        lines.append(f"**{run['label']}**, run {run['date']}: "
                     f"{c['pass']} pass, {c['fail']} fail, {c['note']} note, {c['error']} error")

    for outcome, title in (("fail", "Fails"), ("note", "Notes"), ("error", "Errors")):
        rows = [(run, cell) for run in runs for cell in run["cells"] if cell["outcome"] == outcome]
        if not rows:
            continue
        lines += ["", f"### {title}", "",
                  "| Server | Type | Expected | Got | Why | Known |", "|---|---|---|---|---|---|"]
        for run, cell in rows:
            known = f"[link]({cell['known']})" if cell.get("known") else ""
            lines.append(f"| {run['label']} | {cell['type'].replace('<', '&lt;')} | {code(cell['expected'])} | "
                         f"{code(cell['got'][:80])} | {cell['reason']} | {known} |")
    return "\n".join(lines)


def main() -> None:
    table = build()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if START in text and END in text:
        head, rest = text.split(START, 1)
        tail = rest.split(END, 1)[1]
        readme.write_text(f"{head}{START}\n{table}\n{END}{tail}", encoding="utf-8")
    print(table)


if __name__ == "__main__":
    main()
