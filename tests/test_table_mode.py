"""Offline checks for table mode: python -m tests.test_table_mode

A fake session stands in for the MCP server. It records every statement, so the test can
check the order (create, select, drop), that the table is dropped even when the select
fails, and that one bad value is isolated instead of sinking its batch.
"""

import asyncio
import copy
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from generators.postgres import INTEGER  # noqa: E402
from harness.generate import McpExecutor, table_sql  # noqa: E402


def result(text: str, error: bool = False):
    return SimpleNamespace(content=[SimpleNamespace(type="text", text=text)], isError=error)


class FakeSession:
    """Holds tables in memory. A table that contains the value 13 fails on SELECT."""

    def __init__(self):
        self.log, self.tables = [], {}

    async def call_tool(self, tool, args):
        sql = args["sql"]
        self.log.append(sql.split()[0] + " " + re.search(r"tf_\w+", sql).group(0))
        name = re.search(r"tf_\w+", sql).group(0)
        if sql.startswith("CREATE") or sql.startswith("INSERT"):
            self.tables.setdefault(name, []).extend(int(x) for x in re.findall(r"'(-?\d+)'::INTEGER", sql))
            return result("null")
        if sql.startswith("SELECT"):
            if 13 in self.tables[name]:
                return result("cannot encode 13", error=True)
            return result(json.dumps([{"i": i, "v": v, "j": str(v)} for i, v in enumerate(self.tables[name])]))
        del self.tables[name]
        return result("null")


def main() -> int:
    bad = 0

    def check(name, ok):
        nonlocal bad
        bad += not ok
        print(("pass  " if ok else "FAIL  ") + name)

    setup, select, drop = table_sql(INTEGER, [1, 2], "tf_x")
    check("create stores the literals", len(setup) == 1 and setup[0].startswith("CREATE TABLE tf_x AS") and "'2'::INTEGER" in setup[0])
    check("select reads the column and judges the column", select == "SELECT i, v, (v)::text AS j FROM tf_x ORDER BY i")
    check("drop names the table", drop == "DROP TABLE IF EXISTS tf_x")

    session = FakeSession()
    ex = McpExecutor(session, "execute_sql", "sql", mode="table")
    got = asyncio.run(ex.fetch(INTEGER, [1, 2, 3]))
    check("three good values come back", [g[0] for g in got] == ["ok"] * 3 and [g[1].literal for g in got] == ["1", "2", "3"])
    check("order is create, select, drop", [x.split()[0] for x in session.log] == ["CREATE", "SELECT", "DROP"])
    check("nothing left behind", session.tables == {})

    session = FakeSession()
    ex = McpExecutor(session, "execute_sql", "sql", mode="table")
    got = asyncio.run(ex.fetch(INTEGER, [1, 13, 3, 4]))
    check("the bad value is isolated", [g[0] == "ok" for g in got] == [True, False, True, True])
    check("its error text is kept", "cannot encode 13" in got[1][0])
    check("tables are dropped after failures too", session.tables == {})

    ex = McpExecutor(FakeSession(), "execute_sql", "sql", mode="table", table_prefix="ds.")
    typed = copy.copy(INTEGER)
    typed.column = "SMALLINT"
    setup, _, _ = table_sql(typed, [1, 2], "tf_y")
    check("a declared column gives CREATE then INSERT", [x.split()[0] for x in setup] == ["CREATE", "INSERT"]
          and "(i INTEGER, v SMALLINT)" in setup[0])
    session = FakeSession()
    got = asyncio.run(McpExecutor(session, "execute_sql", "sql", mode="table").fetch(typed, [5, 6]))
    check("declared column round trip", [g[1].literal for g in got] == ["5", "6"]
          and [x.split()[0] for x in session.log] == ["CREATE", "INSERT", "SELECT", "DROP"])

    check("repro is three statements with the prefix", ex.repro(INTEGER, 7).count(";") == 3 and "ds.tf_repro" in ex.repro(INTEGER, 7))
    ex = McpExecutor(FakeSession(), "execute_sql", "sql")
    check("literal mode repro is unchanged", ex.repro(INTEGER, 7) == "SELECT '7'::INTEGER AS v")

    print("ok" if not bad else f"{bad} wrong")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
