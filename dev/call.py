"""Send one SQL statement through a server's SQL tool and print the raw result.

    python -m dev.call --server toolbox-sqlite "SELECT 9e999 AS v"

Prints the error flag and every content block exactly as the server sent them,
which is what an issue report needs.
"""

from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness.run import load_server  # noqa: E402


async def main_async(server_name: str, sql: str) -> None:
    server = load_server(server_name)
    env = {**os.environ, **{k: str(v) for k, v in (server.get("env") or {}).items()}}
    params = StdioServerParameters(command=os.path.expanduser(server["command"]), args=server.get("args", []), env=env)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(server["sql_tool"], {server["sql_arg"]: sql})
    print("isError:", bool(getattr(result, "isError", False) or getattr(result, "is_error", False)))
    print("content blocks:", len(result.content))
    for block in result.content:
        print(repr(getattr(block, "text", block)))


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a server's raw answer to one SQL statement")
    parser.add_argument("--server", required=True, help="a name from servers.yaml")
    parser.add_argument("sql")
    args = parser.parse_args()
    asyncio.run(main_async(args.server, args.sql))


if __name__ == "__main__":
    main()
