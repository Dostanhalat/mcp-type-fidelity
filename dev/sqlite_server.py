"""A small, faithful MCP server over SQLite: the reference the harness is tested against.

It has one tool, execute_sql, and converts values by storage class only: INTEGER and
REAL become JSON numbers, TEXT stays a string whatever it looks like, BLOB becomes
base64, Infinity becomes the string "Infinity". It guesses nothing, so a run against it
should show no failures, and anything that does fail is a problem in the harness.

    python -m harness.all --server reference-sqlite
"""

import base64
import json
import math
import os
import sqlite3

from mcp.server.mcpserver import MCPServer

server = MCPServer("reference-sqlite")
db = sqlite3.connect(os.environ.get("SQLITE_DATABASE", ":memory:"), check_same_thread=False)
db.isolation_level = None


def to_json(value):
    if isinstance(value, bytes):
        return base64.b64encode(value).decode()
    if isinstance(value, float) and math.isinf(value):
        return "Infinity" if value > 0 else "-Infinity"
    if isinstance(value, float) and value != value:
        return "NaN"
    return value


@server.tool()
def execute_sql(sql: str) -> str:
    """Run one SQL statement and return the rows as a JSON list of objects."""
    cur = db.execute(sql)
    if cur.description is None:
        return "null"
    names = [d[0] for d in cur.description]
    return json.dumps([{n: to_json(x) for n, x in zip(names, row)} for row in cur.fetchall()], ensure_ascii=False)


if __name__ == "__main__":
    server.run()
