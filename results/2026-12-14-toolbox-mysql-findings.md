# Generated tests: MCP Toolbox (MySQL)

2026-12-14, seed 1, 644 values across 13 types, 62 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| BIGINT | 51 | 33 | 18 | 0 | 0 |
| BIGINT UNSIGNED | 47 | 3 | 19 | 25 | 0 |
| DOUBLE | 50 | 50 | 0 | 0 | 0 |
| FLOAT | 47 | 17 | 0 | 30 | 0 |
| DECIMAL(65,30) | 48 | 48 | 0 | 0 | 0 |
| DECIMAL(10,2) | 46 | 46 | 0 | 0 | 0 |
| VARCHAR | 63 | 63 | 0 | 0 | 0 |
| VARBINARY | 49 | 2 | 0 | 47 | 0 |
| BLOB | 49 | 2 | 0 | 47 | 0 |
| DATE | 46 | 1 | 45 | 0 | 0 |
| TIME | 48 | 48 | 0 | 0 | 0 |
| DATETIME | 45 | 1 | 44 | 0 | 0 |
| JSON | 55 | 53 | 0 | 2 | 0 |

## Failures

### BIGINT UNSIGNED: number came back as base64 of its digits

25 value(s). Smallest example:

```sql
SELECT CAST('9223372036854775808' AS UNSIGNED) AS v
```

- server returned: `"OTIyMzM3MjAzNjg1NDc3NTgwOA=="`
- database's own text: `9223372036854775808`
### FLOAT: float changed (does not read back to the same 32-bit float)

30 value(s). Smallest example:

```sql
SELECT CAST(16777216.0 AS FLOAT) AS v
```

- server returned: `16777200`
- database's own text: `16777200`
### VARBINARY: bytes sent as text instead of base64

10 value(s). Smallest example:

```sql
SELECT X'00' AS v
```

- server returned: `"\u0000"`
- database's own text: `AA==`
### VARBINARY: bytes sent as text (bytes that aren't UTF-8 replaced, data lost)

37 value(s). Smallest example:

```sql
SELECT X'ff' AS v
```

- server returned: `"�"`
- database's own text: `/w==`
### BLOB: bytes sent as text instead of base64

7 value(s). Smallest example:

```sql
SELECT X'00' AS v
```

- server returned: `"\u0000"`
- database's own text: `AA==`
### BLOB: bytes sent as text (bytes that aren't UTF-8 replaced, data lost)

40 value(s). Smallest example:

```sql
SELECT X'ff' AS v
```

- server returned: `"�"`
- database's own text: `/w==`
### JSON: JSON document changed

2 value(s). Smallest example:

```sql
SELECT CAST(CONVERT(X'7b226e223a20393030373139393235343734303939337d' USING utf8mb4) AS JSON) AS v
```

- server returned: `{"n": 9007199254740992}`
- database's own text: `{"n": 9007199254740993}`

## Notes

### BIGINT: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

18 value(s). Example:

```sql
SELECT CAST('9007199254740992' AS SIGNED) AS v
```

- server returned: `9007199254740992`
- database's own text: `9007199254740992`
### BIGINT UNSIGNED: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

19 value(s). Example:

```sql
SELECT CAST('9007199254740993' AS UNSIGNED) AS v
```

- server returned: `9007199254740993`
- database's own text: `9007199254740993`
### DATE: date with a time part attached

45 value(s). Example:

```sql
SELECT CAST('1000-01-01' AS DATE) AS v
```

- server returned: `"1000-01-01T00:00:00Z"`
- database's own text: `1000-01-01`
### DATETIME: zone-less datetime came back marked as UTC (Z)

44 value(s). Example:

```sql
SELECT CAST('1000-01-01 00:00:00' AS DATETIME(6)) AS v
```

- server returned: `"1000-01-01T00:00:00Z"`
- database's own text: `1000-01-01 00:00:00.000000`
