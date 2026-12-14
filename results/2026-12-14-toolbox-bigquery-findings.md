# Generated tests: MCP Toolbox (BigQuery)

2026-12-14, seed 1, 118 values across 1 types, 9 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| INTERVAL | 118 | 53 | 0 | 65 | 0 |

## Failures

### INTERVAL: fraction digits differ from the database's canonical text

38 value(s). Smallest example:

```sql
SELECT INTERVAL '0-0 0 0:0:0.5' YEAR TO SECOND AS v
```

- server returned: `"0-0 0 0:0:0.5"`
- database's own text: `0-0 0 0:0:0.500`
### INTERVAL: text differs from the database's canonical text

27 value(s). Smallest example:

```sql
SELECT INTERVAL '0-0 0 -0:0:0.5' YEAR TO SECOND AS v
```

- server returned: `"0-0 0 0:0:0.5"`
- database's own text: `0-0 0 -0:0:0.500`
