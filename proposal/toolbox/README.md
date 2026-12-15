# Sketch: a shared type fidelity suite for MCP Toolbox

This folder shows what the idea behind this repo could look like inside [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox), written in Go and laid out the way the Toolbox lays out its own tests. It is a sketch for discussion and not a pull request.

## The files

| File | What it is |
|---|---|
| `tests/typefidelity.go` | `RunTypeFidelityTest`, a shared suite next to `RunExecuteSqlToolInvokeTest`. A source calls it with a table of cases |
| `tests/typefidelity_check.go` | The comparison rules from [RULES.md](../../RULES.md) in plain Go. Standard library only |
| `tests/typefidelity_check_test.go` | A unit test for the rules, built from answers the Postgres source returned on a real run. It needs no database |
| `tests/postgres/postgres_typefidelity_test.go` | The Postgres table (44 cases) and `TestPostgresTypeFidelity`, which uses the same Postgres container as `TestPostgres` |
| `local/postgres_typefidelity_local_test.go` | Runs the same suite against a Postgres that is already running. For local runs without Docker, not part of the proposal |

## How it works

Every case is one SQL expression. The suite sends it through the source's execute-sql tool as

```sql
SELECT v, v::text AS j FROM (SELECT '1 year 2 mons'::interval AS v) AS t
```

Column `v` goes through the source's normal conversion to JSON. Column `j` is the database's own text for the same value. The suite checks that `v` still holds what `j` holds, so no expected output is written down in the test. The database is the judge.

Each case ends in one of three ways:

- **pass**: nothing was lost and the value is in the expected form
- **note**: nothing was lost, but the form is unusual (a date with a time part attached, a long integer sent as a JSON number). Notes are logged and do not fail the test
- **fail**: the stored value cannot be recovered from what came back

## Known failures stay honest

A case can carry a link to the issue that tracks it:

```go
{Name: "time", SQL: "'12:34:56.123456'::time", Kind: tests.FidelityTime, Known: issue4625},
```

While the case fails it is skipped and the link is printed. The day a fix lands the case passes, and the suite reports that the link must be removed. The table can't go stale in either direction.

## What a new source adds

One table and one call:

```go
var mysqlTypeFidelityCases = []tests.TypeFidelityCase{
	{Name: "bigint", SQL: "CAST(42 AS SIGNED)", Kind: tests.FidelityInteger},
	{Name: "datetime", SQL: "CAST('2024-01-01 12:34:56' AS DATETIME)", Kind: tests.FidelityTimestamp},
}

tests.RunTypeFidelityTest(t, "my-exec-sql-tool", "CAST(v AS CHAR)", mysqlTypeFidelityCases)
```

The second argument is the source's default judge: the expression that asks the database for its own text.

## What the Postgres table covers today

44 cases: integers, floats, NaN and Infinity, numeric, boolean, bytea, date, time, timestamp, timestamptz, interval, uuid, json and jsonb, arrays, ranges, network types, bit strings, points and NULLs.

13 of them carry a `Known` marker. 9 link to issues that are already open in the Toolbox. 4 are failures this approach found that have no issue yet:

- `infinity` in a date or timestamptz comes back as the number `1`
- an array with two dimensions comes back flattened
- a jsonb number above 2^53 comes back rounded

## Related work in the Toolbox

- [#1237](https://github.com/googleapis/mcp-toolbox/issues/1237) asks for data type tests in the integration suite. This sketch is one answer to it.
- [#4303](https://github.com/googleapis/mcp-toolbox/pull/4303) and [#4304](https://github.com/googleapis/mcp-toolbox/pull/4304) add data type tests that check the HTTP API and MCP return the same result. This sketch checks something they don't: that the result matches what the database holds. The two fit together, and the case tables could be shared.

## Not in the sketch yet

The Python tool in this repo also generates hundreds of random values per type and shrinks every failure to its smallest example. In Go that part would map to fuzz tests or a property testing library. The sketch keeps to the fixed table because a fixed table is the smallest thing that can be reviewed and merged.
