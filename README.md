# mcp-type-fidelity

Does an MCP database server hand an agent the same value the database holds?

An agent that reads a database through MCP only sees the JSON the server sends back. If the server turns a time of day into `{"Microseconds": 45296123456}`, rounds a 19 digit number or drops the minus sign of an interval, the agent gets a wrong answer and nothing tells it so. This tool finds those cases. It sends thousands of values of every type through a server's SQL tool and checks each one against the database's own answer.

So far it has found or confirmed **20 distinct type bugs in MCP Toolbox**: 3 fixed, 3 fixes in review, 9 already reported by others and confirmed here and 5 newly reported. Each one is linked below.

![test](https://github.com/Dostanhalat/mcp-type-fidelity/actions/workflows/test.yml/badge.svg)

## Results

<!-- results:start -->
Run on 2026-12-14, 40 random values per type plus edge cases, seed 1.

| Server | Check | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| toolbox-bigquery | fixtures | 54 | 8 | 2 | 0 |
| toolbox-bigquery | literal | 762 | 152 | 62 | 0 |
| toolbox-bigquery | table | 761 | 153 | 62 | 0 |
| toolbox-postgres | fixtures | 26 | 8 | 11 | 2 |
| toolbox-postgres | literal | 900 | 273 | 346 | 6 |
| toolbox-postgres | table | 900 | 273 | 346 | 6 |
| toolbox-sqlite | fixtures | 15 | 2 | 4 | 1 |
| toolbox-sqlite | literal | 545 | 18 | 29 | 2 |
| toolbox-sqlite | table | 402 | 161 | 29 | 2 |
| toolbox-mysql | fixtures | 13 | 4 | 3 | 0 |
| toolbox-mysql | literal | 367 | 126 | 151 | 0 |
| toolbox-mysql | table | 587 | 126 | 288 | 0 |
| reference-sqlite | fixtures | 19 | 3 | 0 | 0 |
| reference-sqlite | literal | 527 | 67 | 0 | 0 |
| reference-sqlite | table | 526 | 68 | 0 | 0 |

Each count is one value, not one bug: a bug that breaks 40 values counts 40 times. **Note** means the value arrived intact but in an unexpected form, and [RULES.md](RULES.md) says where that line is for every type. The bugs behind the fails are listed below, each with the issue that tracks it.

**MCP Toolbox (BigQuery)**:
- **INTERVAL**: interval in an unreadable form (8); interval changed (a minus sign was lost) (9). Tracked: [mcp-toolbox#4817](https://github.com/googleapis/mcp-toolbox/pull/4817), [google-cloud-go#21160](https://github.com/googleapis/google-cloud-go/pull/21160)
- **RANGE&lt;DATE>**: internal struct leaked instead of the canonical text (45). Tracked: [mcp-toolbox#4812](https://github.com/googleapis/mcp-toolbox/pull/4812)

**MCP Toolbox (Postgres)**:
- **REAL**: the call returned no readable result, so the other values in it were lost too (3). Tracked: [mcp-toolbox#4466](https://github.com/googleapis/mcp-toolbox/issues/4466)
- **DOUBLE PRECISION**: the call returned no readable result, so the other values in it were lost too (3). Tracked: [mcp-toolbox#4466](https://github.com/googleapis/mcp-toolbox/issues/4466)
- **DATE**: infinity date came back as a number (2). Tracked: [mcp-toolbox#4466](https://github.com/googleapis/mcp-toolbox/issues/4466)
- **TIME**: internal struct leaked instead of the time text (48). Tracked: [mcp-toolbox#4625](https://github.com/googleapis/mcp-toolbox/issues/4625)
- **TIMESTAMP**: infinity timestamp came back as a number (2). Tracked: [mcp-toolbox#4466](https://github.com/googleapis/mcp-toolbox/issues/4466)
- **TIMESTAMPTZ**: moment moved by seconds (the local offset has seconds, which hh:mm cannot show) (7), note: not reported, it needs a date before 1883 and a server not in UTC (local offsets then had seconds); infinity timestamp came back as a number (2), tracked: [mcp-toolbox#4466](https://github.com/googleapis/mcp-toolbox/issues/4466)
- **INTERVAL**: internal struct leaked instead of the interval text (54). Tracked: [mcp-toolbox#4615](https://github.com/googleapis/mcp-toolbox/issues/4615)
- **JSON**: JSON document changed (3). Tracked: [mcp-toolbox#4466](https://github.com/googleapis/mcp-toolbox/issues/4466)
- **JSONB**: JSON document changed (3). Tracked: [mcp-toolbox#4466](https://github.com/googleapis/mcp-toolbox/issues/4466)
- **INTEGER[][]**: differs from the database's own JSON (44). Tracked: [mcp-toolbox#4842](https://github.com/googleapis/mcp-toolbox/issues/4842)
- **INT4RANGE**: internal struct leaked instead of the canonical text (47). Tracked: [mcp-toolbox#4715](https://github.com/googleapis/mcp-toolbox/issues/4715)
- **DATERANGE**: internal struct leaked instead of the canonical text (45). Tracked: [mcp-toolbox#4715](https://github.com/googleapis/mcp-toolbox/issues/4715)
- **MACADDR**: MAC address came back as base64 bytes (43). Tracked: [mcp-toolbox#4637](https://github.com/googleapis/mcp-toolbox/issues/4637)
- **BIT VARYING**: internal struct leaked instead of the canonical text (46). Tracked: [mcp-toolbox#4738](https://github.com/googleapis/mcp-toolbox/issues/4738)

**MCP Toolbox (SQLite)**:
- **REAL**: the call returned no readable result, so the other values in it were lost too (2). Tracked: [mcp-toolbox#4839](https://github.com/googleapis/mcp-toolbox/issues/4839)
- **TEXT**: text that reads as JSON came back as JSON (null, a boolean, a number, an object, an array) instead of a string (13); string changed (1). Tracked: [mcp-toolbox#4583](https://github.com/googleapis/mcp-toolbox/issues/4583)
- **VARCHAR(50)**: text that reads as JSON came back as JSON (null, a boolean, a number, an object, an array) instead of a string (14); string changed (1). Tracked: [mcp-toolbox#4583](https://github.com/googleapis/mcp-toolbox/issues/4583)

**MCP Toolbox (MySQL)**:
- **BIGINT UNSIGNED**: number came back as base64 of its digits (25). Tracked: [mcp-toolbox#4840](https://github.com/googleapis/mcp-toolbox/issues/4840)
- **FLOAT**: float changed (does not read back to the same 32-bit float) (35). Note: not a server bug: MySQL's own text protocol sends FLOAT with 6 significant digits
- **VARBINARY**: bytes sent as text instead of base64 (13); bytes sent as text (bytes that aren't UTF-8 replaced, data lost) (37). Tracked: [mcp-toolbox#4838](https://github.com/googleapis/mcp-toolbox/issues/4838)
- **BLOB**: bytes sent as text instead of base64 (7); bytes sent as text (bytes that aren't UTF-8 replaced, data lost) (40). Tracked: [mcp-toolbox#4838](https://github.com/googleapis/mcp-toolbox/issues/4838)
- **JSON**: JSON document changed (2). Tracked: [mcp-toolbox#4736](https://github.com/googleapis/mcp-toolbox/pull/4736)
- **BIT(16)**: BIT came back as raw bytes (31); BIT changed (14). Tracked: [mcp-toolbox#4750](https://github.com/googleapis/mcp-toolbox/issues/4750), [mcp-toolbox#4751](https://github.com/googleapis/mcp-toolbox/pull/4751)
- **TIMESTAMP**: timestamp moved by a whole number of hours (session time zone read as UTC) (44). Tracked: [mcp-toolbox#4841](https://github.com/googleapis/mcp-toolbox/issues/4841)
- **POINT**: geometry came back as raw bytes (43). Tracked: [mcp-toolbox#4838](https://github.com/googleapis/mcp-toolbox/issues/4838)

**Reference server (SQLite, faithful)**: no failures.
<!-- results:end -->

Every row has three checks:

- **fixtures**: one hand-picked value per type, with the expected JSON written down (`fixtures/<database>.yaml`)
- **literal**: generated values typed into the query as SQL literals
- **table**: the same generated values stored in a real table column and read back, which is how an agent usually meets them

**Reference server** is a small MCP server over SQLite in `dev/sqlite_server.py` that converts nothing it can't convert faithfully. It runs in CI on every push and has to come back with 0 fail and 0 error. A failure there would be a bug in this tool, not in a server.

## How it works

Every generated test query returns the same value twice in one row:

```sql
SELECT v, CAST(v AS STRING) AS j FROM (SELECT INTERVAL '0-0 0 -0:0:0.5' YEAR TO SECOND AS v)
```

Column `v` goes through the server's normal conversion to JSON. Column `j` is the database's own text for the same value. A compare function for each type checks that `v` still holds what `j` holds. **The database is the judge**, so no expected output is written down for generated values.

- **Values**: for each type, a fixed set of edge cases (zero, limits, NaN, infinity, the first integer above 2^53, empty arrays, NULL) plus 40 random ones from a seed
- **Shrinking**: every failure is cut down to the smallest value that still fails the same way, and equal failures are grouped. 40 failing values become one finding with a one-line repro
- **Batching**: values are sent 20 to a query, and a batch that errors is split in half until the bad value is found
- **Marks**: pass, note, fail or error. [RULES.md](RULES.md) says exactly what each mark means for every kind of type and why. `tests/test_rules.py` runs at least one example for every rule

Databases covered: BigQuery, PostgreSQL, MySQL and SQLite, 83 generated types in all.

## Run it

```
pip install -r requirements.txt
cp servers.example.yaml servers.yaml
python -m harness.all --server reference-sqlite
```

The reference server needs nothing else. For a real server, edit its entry in `servers.yaml` (database host, user, project) and run it by name, or run every server with `--all`. Output goes to `results/`: a summary table, a findings file per server with one repro per failure, and the raw JSON.

| Command | What it runs |
|---|---|
| `python -m harness.all --server NAME` | fixtures, literal and table for one or more servers |
| `python -m harness.all --all --readme` | every server, and the results above |
| `python -m harness.run --server NAME` | fixtures only |
| `python -m harness.generate --server NAME --only INTERVAL --n 200` | generated tests for chosen types |
| `python -m dev.pg_direct` (also `mysql_direct`, `sqlite_direct`) | the same queries straight against the database with no MCP server, to prove every query and judge works |

## Add your server

1. Add an entry to `servers.yaml`. The harness starts the server itself over stdio, so nothing has to be running first:

   ```yaml
   my-server:
     label: My MCP server (Postgres)
     fixtures: postgres      # which file in fixtures/
     generators: postgres    # which file in generators/
     command: my-mcp-server
     args: ["--stdio"]
     env:
       DATABASE_URL: postgres://user:pass@127.0.0.1:5432/postgres
     sql_tool: execute_sql   # the tool that runs a SQL statement
     sql_arg: sql            # the name of its SQL argument
   ```

2. Run `python -m harness.all --server my-server`.

A server on one of the four databases needs nothing else. A new database needs a fixtures file and a generators file, and the existing ones show the shape. If your server's tool returns rows in a shape the harness doesn't read, please open an issue.

## For MCP Toolbox

[proposal/toolbox](proposal/toolbox) shows the same idea as a Go test suite in the Toolbox's own test layout: a shared `RunTypeFidelityTest`, the rules in Go and a 44 case Postgres table. Known failures link to their issues and skip themselves until a fix lands. It is a sketch for discussion, not a pull request. It complements the open data type tests in [#4303](https://github.com/googleapis/mcp-toolbox/pull/4303) and [#4304](https://github.com/googleapis/mcp-toolbox/pull/4304): those check that the HTTP API and MCP return the same thing, and this checks both against the database.

## What it has found so far

Fixes from these runs that are merged into [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox):

- [#4628](https://github.com/googleapis/mcp-toolbox/pull/4628): BigQuery STRUCT values lost their field names
- [#4630](https://github.com/googleapis/mcp-toolbox/pull/4630): BigQuery INTERVAL came back as a Go struct
- [#4699](https://github.com/googleapis/mcp-toolbox/pull/4699): BigQuery NaN and Infinity broke the row

In review: [mcp-toolbox#4812](https://github.com/googleapis/mcp-toolbox/pull/4812) (BigQuery RANGE), [mcp-toolbox#4817](https://github.com/googleapis/mcp-toolbox/pull/4817) (INTERVAL fraction digits) and [google-cloud-go#21160](https://github.com/googleapis/google-cloud-go/pull/21160) (INTERVAL losing its minus sign when the hours are zero). Every failure in the results lists the issue that tracks it, from [known.yaml](known.yaml). To report a new one, `python -m dev.call --server NAME "SELECT ..."` prints the server's raw answer to a single query.

## Limits

- It checks single values. Column names, row order, row limits, error messages and schema tools are out of scope.
- A server is tested through its SQL tool only. Tools with fixed statements and parameters are not tested.
- The generated values are random but seeded, so a run is repeatable. A different seed finds different edge cases.

## License

Apache 2.0, see [LICENSE](LICENSE).
