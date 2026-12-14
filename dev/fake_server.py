"""A stand-in MCP server for testing the harness without a database.

It answers execute_sql with canned rows, some right and some wrong on purpose,
so every outcome (pass, fail, note, error) shows up in a test run.
Not part of the report. Start it through the 'fake' entry in servers.yaml.
"""

from mcp.server.mcpserver import MCPServer

server = MCPServer("fake-db")

# SQL fragment -> the raw JSON text for column v
CANNED = {
    "SELECT 42 AS v": "42",
    "9007199254740993": "9007199254740993",                       # note: number, exact
    "SELECT 1.5 AS v": "1.5",
    "CAST('NaN' AS FLOAT64)": '"NaN"',
    "CAST('inf' AS FLOAT64)": '"Infinity"',
    "CAST('-inf' AS FLOAT64)": '"-Infinity"',
    "SELECT NUMERIC": "1.2345678901234568e+28",                   # fail: digits lost
    "BIGNUMERIC": '"1234567890123456789012345678901234567.12345678901234567890123456789012345678"',
    "SELECT TRUE": "true",
    "héllo": '"héllo"',
    "b'\\x00\\xff'": '"AP8="',
    "SELECT DATE '2024": '"2024-01-01"',
    "SELECT TIME '12": '"12:34:56.123456000"',                    # note: padded
    "DATETIME '2024": '"2024-01-01T12:34:56"',
    "TIMESTAMP '2024": '"2024-01-01 12:00:00+00"',                # note: not RFC 3339
    "INTERVAL '1-2": '{"Months": 14, "Days": 3, "Nanos": 14706000000000}',  # fail: struct leak
    "SELECT STRUCT(1 AS a, 'x' AS b) AS v": '[1, "x"]',           # fail: names lost
    "STRUCT(STRUCT(1 AS x)": '{"inner_field": {"x": 1}}',
    "SELECT [1, 2, 3]": "[1, 2, 3]",
    "ARRAY<INT64>[]": "null",                                     # fail: empty as null
    "[STRUCT(1 AS a": '[{"a": 1, "b": "x"}, {"a": 2, "b": "y"}]',
    "SELECT JSON": '"{\\"a\\":1}"',                               # note: escaped string
    "ST_GEOGPOINT": '"POINT(1 2)"',
    "CAST(NULL AS INT64)": "null",
    "CAST(NULL AS STRING)": '"NULL"',                             # fail: NULL as text
    "CAST(NULL AS TIMESTAMP)": "null",
    "CAST(NULL AS STRUCT": "null",
}


@server.tool()
def execute_sql(sql: str) -> str:
    """Run a SQL statement and return rows as JSON."""
    if "RANGE<DATE>" in sql:
        raise ValueError("unsupported type RANGE")                # error path
    for fragment, value in CANNED.items():
        if fragment in sql:
            return "[{\"v\": " + value + "}]"
    return "[]"


if __name__ == "__main__":
    server.run()
