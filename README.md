# MCP database type report

Does an MCP database server hand an AI agent the same value the database holds?

This harness sends one value of every data type through a server's SQL tool, over MCP, and checks what comes back. Each type gets one of three marks:

- **pass**: nothing lost and the shape is what a client expects
- **fail**: information lost, wrong JSON type or an internal struct leaking
- **note**: nothing lost but awkward or inconsistent

## Results

<!-- report:start -->
| Type | MCP Toolbox (BigQuery) |
|---|---|
| INT64 | ✅ pass |
| INT64 above 2^53 | ⚠️ note |
| FLOAT64 | ✅ pass |
| FLOAT64 NaN | ✅ pass |
| FLOAT64 Infinity | ✅ pass |
| FLOAT64 -Infinity | ✅ pass |
| NUMERIC | ✅ pass |
| BIGNUMERIC | ✅ pass |
| BOOL | ✅ pass |
| STRING | ✅ pass |
| BYTES | ✅ pass |
| DATE | ✅ pass |
| TIME | ⚠️ note |
| DATETIME | ✅ pass |
| TIMESTAMP | ✅ pass |
| INTERVAL | ✅ pass |
| STRUCT | ✅ pass |
| STRUCT in STRUCT | ✅ pass |
| ARRAY&lt;INT64> | ✅ pass |
| ARRAY (empty) | ✅ pass |
| ARRAY&lt;STRUCT> | ✅ pass |
| JSON | ⚠️ note |
| GEOGRAPHY | ✅ pass |
| RANGE&lt;DATE> | ❌ fail |
| NULL (INT64) | ✅ pass |
| NULL (STRING) | ✅ pass |
| NULL (TIMESTAMP) | ✅ pass |
| NULL (STRUCT) | ✅ pass |
| INT64 minimum | ⚠️ note |
| INT64 at 2^53 - 1 | ✅ pass |
| FLOAT64 smallest | ✅ pass |
| FLOAT64 largest | ✅ pass |
| NUMERIC small negative | ✅ pass |
| STRING (empty) | ✅ pass |
| STRING emoji | ✅ pass |
| STRING tab and newline | ✅ pass |
| STRING with quotes | ✅ pass |
| BYTES (empty) | ✅ pass |
| DATE minimum | ✅ pass |
| DATE maximum | ✅ pass |
| TIMESTAMP microseconds | ✅ pass |
| TIMESTAMP minimum | ✅ pass |
| TIMESTAMP with offset | ✅ pass |
| DATETIME microseconds | ⚠️ note |
| TIME midnight | ✅ pass |
| INTERVAL negative | ✅ pass |
| INTERVAL zero | ✅ pass |
| INTERVAL half second | ⚠️ note |
| STRUCT with NULL field | ✅ pass |
| INTERVAL in STRUCT | ✅ pass |
| NaN in STRUCT | ✅ pass |
| BYTES in STRUCT | ✅ pass |
| NUMERIC in STRUCT | ✅ pass |
| NaN in ARRAY | ✅ pass |
| TIMESTAMP in ARRAY | ✅ pass |
| INTERVAL in ARRAY | ✅ pass |
| NULL in ARRAY&lt;STRUCT> | ✅ pass |
| STRUCT > ARRAY > STRUCT | ✅ pass |
| RANGE&lt;DATE> bounded | ❌ fail |
| JSON array | ⚠️ note |
| GEOGRAPHY polygon | ✅ pass |

**MCP Toolbox (BigQuery)**, run 2026-12-13: 52 pass, 2 fail, 7 note, 0 error

### Fails

| Server | Type | Expected | Got | Why | Known |
|---|---|---|---|---|---|
| MCP Toolbox (BigQuery) | RANGE&lt;DATE> | `"[2024-01-01, UNBOUNDED)"` | `{"start": "2024-01-01", "end": null}` | internal struct leaked instead of the canonical text | [link](https://github.com/googleapis/mcp-toolbox/pull/4812) |
| MCP Toolbox (BigQuery) | RANGE&lt;DATE> bounded | `"[2024-01-01, 2024-02-01)"` | `{"start": "2024-01-01", "end": "2024-02-01"}` | internal struct leaked instead of the canonical text | [link](https://github.com/googleapis/mcp-toolbox/pull/4812) |

### Notes

| Server | Type | Expected | Got | Why | Known |
|---|---|---|---|---|---|
| MCP Toolbox (BigQuery) | INT64 above 2^53 | `"9007199254740993"` | `9007199254740993` | exact on the wire as a number, but JavaScript clients round it |  |
| MCP Toolbox (BigQuery) | TIME | `"12:34:56.123456"` | `"12:34:56.123456000"` | padded to 9 decimals |  |
| MCP Toolbox (BigQuery) | JSON | `{"a": 1}` | `"{\"a\":1}"` | JSON came back as an escaped string, so the client parses twice |  |
| MCP Toolbox (BigQuery) | INT64 minimum | `"-9223372036854775808"` | `-9223372036854775808` | exact on the wire as a number, but JavaScript clients round it |  |
| MCP Toolbox (BigQuery) | DATETIME microseconds | `"2024-01-01T12:34:56.123456"` | `"2024-01-01T12:34:56.123456000"` | same value, different separator or zero padding |  |
| MCP Toolbox (BigQuery) | INTERVAL half second | `"0-0 0 0:0:0.500"` | `"0-0 0 0:0:0.5"` | same value, different number of decimals | [link](https://github.com/googleapis/mcp-toolbox/pull/4630) |
| MCP Toolbox (BigQuery) | JSON array | `[1, 2]` | `"[1,2]"` | JSON came back as an escaped string, so the client parses twice |  |
<!-- report:end -->

## Run it

```
pip install -r requirements.txt
python -m harness.run --server toolbox-bigquery
python -m harness.report
```

`servers.yaml` says how to start each server. `fixtures/<database>.yaml` lists the types, the SQL for each and the expected output. `rules.py` holds the pass, fail and note logic.

## Add a server

Add an entry to `servers.yaml` with the command that starts it, the name of its SQL tool and which fixtures file to use. If the database is new, add `fixtures/<database>.yaml`.
