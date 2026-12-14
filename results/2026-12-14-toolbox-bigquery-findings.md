# Generated tests: MCP Toolbox (BigQuery)

2026-12-14, seed 1, 976 values across 20 types, 79 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| INT64 | 51 | 33 | 18 | 0 | 0 |
| FLOAT64 | 55 | 55 | 0 | 0 | 0 |
| NUMERIC | 52 | 52 | 0 | 0 | 0 |
| BIGNUMERIC | 47 | 47 | 0 | 0 | 0 |
| BOOL | 43 | 43 | 0 | 0 | 0 |
| STRING | 68 | 68 | 0 | 0 | 0 |
| BYTES | 49 | 49 | 0 | 0 | 0 |
| DATE | 48 | 48 | 0 | 0 | 0 |
| TIME | 48 | 15 | 33 | 0 | 0 |
| DATETIME | 47 | 11 | 36 | 0 | 0 |
| TIMESTAMP | 47 | 47 | 0 | 0 | 0 |
| INTERVAL | 58 | 26 | 15 | 17 | 0 |
| RANGE<DATE> | 46 | 1 | 0 | 45 | 0 |
| ARRAY<INT64> | 44 | 44 | 0 | 0 | 0 |
| ARRAY<STRING> | 45 | 45 | 0 | 0 | 0 |
| STRUCT | 44 | 44 | 0 | 0 | 0 |
| ARRAY<STRUCT> | 43 | 43 | 0 | 0 | 0 |
| STRUCT in STRUCT | 43 | 43 | 0 | 0 | 0 |
| JSON | 51 | 1 | 50 | 0 | 0 |
| GEOGRAPHY | 47 | 47 | 0 | 0 | 0 |

## Failures

### INTERVAL: interval in an unreadable form

8 value(s). Smallest example:

```sql
SELECT INTERVAL '0-0 0 -4:5:6.5' YEAR TO SECOND AS v
```

- server returned: `"0-0 0 -4:5:6.-5"`
- database's own text: `0-0 0 -4:5:6.500`
### INTERVAL: interval changed (a minus sign was lost)

9 value(s). Smallest example:

```sql
SELECT INTERVAL '0-0 0 -0:0:0.5' YEAR TO SECOND AS v
```

- server returned: `"0-0 0 0:0:0.5"`
- database's own text: `0-0 0 -0:0:0.500`
### RANGE<DATE>: internal struct leaked instead of the canonical text

45 value(s). Smallest example:

```sql
SELECT RANGE<DATE> '[2000-01-01, 2000-01-02)' AS v
```

- server returned: `{"start": "2000-01-01", "end": "2000-01-02"}`
- database's own text: `[2000-01-01, 2000-01-02)`

## Notes

### INT64: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

18 value(s). Example:

```sql
SELECT 9007199254740992 AS v
```

- server returned: `9007199254740992`
- database's own text: `9007199254740992`
### TIME: fraction padded or trimmed

33 value(s). Example:

```sql
SELECT TIME '23:59:59.999999' AS v
```

- server returned: `"23:59:59.999999000"`
- database's own text: `23:59:59.999999`
### DATETIME: space separator or padded fraction

36 value(s). Example:

```sql
SELECT DATETIME '9999-12-31 23:59:59.999999' AS v
```

- server returned: `"9999-12-31T23:59:59.999999000"`
- database's own text: `9999-12-31 23:59:59.999999`
### INTERVAL: same interval, fraction digits padded or trimmed

15 value(s). Example:

```sql
SELECT INTERVAL '0-0 0 0:0:0.5' YEAR TO SECOND AS v
```

- server returned: `"0-0 0 0:0:0.5"`
- database's own text: `0-0 0 0:0:0.500`
### JSON: JSON sent as an escaped string (needs a second parse)

50 value(s). Example:

```sql
SELECT PARSE_JSON('{}') AS v
```

- server returned: `"{}"`
- database's own text: `{}`
