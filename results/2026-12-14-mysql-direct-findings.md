# Generated tests: PyMySQL with converters off (baseline, no MCP server)

2026-12-14, seed 1, 644 values across 13 types, 40 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| BIGINT | 51 | 51 | 0 | 0 | 0 |
| BIGINT UNSIGNED | 47 | 47 | 0 | 0 | 0 |
| DOUBLE | 50 | 1 | 49 | 0 | 0 |
| FLOAT | 47 | 1 | 46 | 0 | 0 |
| DECIMAL(65,30) | 48 | 48 | 0 | 0 | 0 |
| DECIMAL(10,2) | 46 | 46 | 0 | 0 | 0 |
| VARCHAR | 63 | 63 | 0 | 0 | 0 |
| VARBINARY | 49 | 49 | 0 | 0 | 0 |
| BLOB | 49 | 49 | 0 | 0 | 0 |
| DATE | 46 | 46 | 0 | 0 | 0 |
| TIME | 48 | 48 | 0 | 0 | 0 |
| DATETIME | 45 | 45 | 0 | 0 | 0 |
| JSON | 55 | 1 | 54 | 0 | 0 |

## Notes

### DOUBLE: float sent as a string

49 value(s). Example:

```sql
SELECT CAST(0.0 AS DOUBLE) AS v
```

- server returned: `"0"`
- database's own text: `0`
### FLOAT: float sent as a string

46 value(s). Example:

```sql
SELECT CAST(0.0 AS FLOAT) AS v
```

- server returned: `"0"`
- database's own text: `0`
### JSON: JSON sent as an escaped string (needs a second parse)

54 value(s). Example:

```sql
SELECT CAST(CONVERT(X'7b7d' USING utf8mb4) AS JSON) AS v
```

- server returned: `"{}"`
- database's own text: `{}`
