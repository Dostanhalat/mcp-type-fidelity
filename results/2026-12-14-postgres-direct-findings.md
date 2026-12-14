# Generated tests: Postgres to_json (baseline, no MCP server)

2026-12-14, seed 1, 1525 values across 31 types, 97 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| SMALLINT | 46 | 46 | 0 | 0 | 0 |
| INTEGER | 46 | 46 | 0 | 0 | 0 |
| BIGINT | 51 | 37 | 14 | 0 | 0 |
| REAL | 53 | 53 | 0 | 0 | 0 |
| DOUBLE PRECISION | 55 | 55 | 0 | 0 | 0 |
| NUMERIC | 54 | 2 | 13 | 39 | 0 |
| NUMERIC(10,2) | 47 | 1 | 46 | 0 | 0 |
| BOOLEAN | 43 | 43 | 0 | 0 | 0 |
| TEXT | 69 | 69 | 0 | 0 | 0 |
| BYTEA | 49 | 1 | 48 | 0 | 0 |
| DATE | 50 | 50 | 0 | 0 | 0 |
| TIME | 49 | 49 | 0 | 0 | 0 |
| TIMETZ | 44 | 44 | 0 | 0 | 0 |
| TIMESTAMP | 49 | 49 | 0 | 0 | 0 |
| TIMESTAMPTZ | 49 | 3 | 46 | 0 | 0 |
| INTERVAL | 55 | 55 | 0 | 0 | 0 |
| UUID | 45 | 45 | 0 | 0 | 0 |
| JSON | 56 | 56 | 0 | 0 | 0 |
| JSONB | 56 | 56 | 0 | 0 | 0 |
| INTEGER[] | 47 | 47 | 0 | 0 | 0 |
| BIGINT[] | 46 | 46 | 0 | 0 | 0 |
| TEXT[] | 51 | 51 | 0 | 0 | 0 |
| NUMERIC[] | 45 | 45 | 0 | 0 | 0 |
| INTEGER[][] | 45 | 45 | 0 | 0 | 0 |
| INT4RANGE | 48 | 48 | 0 | 0 | 0 |
| DATERANGE | 46 | 46 | 0 | 0 | 0 |
| INET | 49 | 49 | 0 | 0 | 0 |
| CIDR | 46 | 46 | 0 | 0 | 0 |
| MACADDR | 44 | 44 | 0 | 0 | 0 |
| BIT VARYING | 47 | 47 | 0 | 0 | 0 |
| POINT | 45 | 45 | 0 | 0 | 0 |

## Failures

### NUMERIC: sent as a JSON number where a string is needed to keep every digit

39 value(s). Smallest example:

```sql
SELECT '123456789.1234567'::numeric AS v
```

- server returned: `123456789.1234567`
- database's own text: `123456789.1234567`

## Notes

### BIGINT: exact on the wire as a number, but JavaScript clients round it

14 value(s). Example:

```sql
SELECT '-9223372036854775808'::BIGINT AS v
```

- server returned: `-9223372036854775808`
- database's own text: `-9223372036854775808`
### NUMERIC: decimal sent as a JSON number (exact here, but not for long values)

13 value(s). Example:

```sql
SELECT '0'::numeric AS v
```

- server returned: `0`
- database's own text: `0`
### NUMERIC(10,2): decimal sent as a JSON number (exact here, but not for long values)

46 value(s). Example:

```sql
SELECT '0'::numeric(10,2) AS v
```

- server returned: `0.00`
- database's own text: `0.00`
### BYTEA: bytes as Postgres hex text (\x...) instead of base64

48 value(s). Example:

```sql
SELECT '\x'::bytea AS v
```

- server returned: `"\\x"`
- database's own text: ``
### TIMESTAMPTZ: same instant, but not RFC 3339 with Z

46 value(s). Example:

```sql
SELECT '0001-01-01 00:00:00+00'::timestamptz AS v
```

- server returned: `"0001-01-01T00:00:00+00:00"`
- database's own text: `0001-01-01 00:00:00.000000+00`
