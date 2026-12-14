# Generated tests: MCP Toolbox (SQLite)

2026-12-14, seed 1, 594 values across 11 types, 57 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| INTEGER | 51 | 33 | 18 | 0 | 0 |
| REAL | 53 | 51 | 0 | 0 | 2 |
| TEXT | 71 | 57 | 0 | 14 | 0 |
| BLOB | 51 | 51 | 0 | 0 | 0 |
| JSON | 50 | 50 | 0 | 0 | 0 |
| BOOLEAN | 43 | 43 | 0 | 0 | 0 |
| DATE | 50 | 50 | 0 | 0 | 0 |
| DATETIME | 53 | 53 | 0 | 0 | 0 |
| TIMESTAMP | 53 | 53 | 0 | 0 | 0 |
| DECIMAL(10,2) | 48 | 48 | 0 | 0 | 0 |
| VARCHAR(50) | 71 | 56 | 0 | 15 | 0 |

## Failures

### TEXT: text that reads as JSON came back as null instead of a string

1 value(s). Smallest example:

```sql
SELECT 'null' AS v
```

- server returned: `null`
- database's own text: `~null`
### TEXT: text that reads as JSON came back as a boolean instead of a string

2 value(s). Smallest example:

```sql
SELECT 'true' AS v
```

- server returned: `true`
- database's own text: `~true`
### TEXT: text that reads as JSON came back as a number instead of a string

6 value(s). Smallest example:

```sql
SELECT '1' AS v
```

- server returned: `1`
- database's own text: `~1`
### TEXT: string changed

1 value(s). Smallest example:

```sql
SELECT '"quoted"' AS v
```

- server returned: `"quoted"`
- database's own text: `~"quoted"`
### TEXT: text that reads as JSON came back as an object instead of a string

2 value(s). Smallest example:

```sql
SELECT '{"a": 1}' AS v
```

- server returned: `{"a": 1}`
- database's own text: `~{"a": 1}`
### TEXT: text that reads as JSON came back as an array instead of a string

2 value(s). Smallest example:

```sql
SELECT '[1, 2]' AS v
```

- server returned: `[1, 2]`
- database's own text: `~[1, 2]`
### VARCHAR(50): text that reads as JSON came back as null instead of a string

1 value(s). Smallest example:

```sql
SELECT 'null' AS v
```

- server returned: `null`
- database's own text: `~null`
### VARCHAR(50): text that reads as JSON came back as a boolean instead of a string

2 value(s). Smallest example:

```sql
SELECT 'true' AS v
```

- server returned: `true`
- database's own text: `~true`
### VARCHAR(50): text that reads as JSON came back as a number instead of a string

7 value(s). Smallest example:

```sql
SELECT '1' AS v
```

- server returned: `1`
- database's own text: `~1`
### VARCHAR(50): string changed

1 value(s). Smallest example:

```sql
SELECT '"quoted"' AS v
```

- server returned: `"quoted"`
- database's own text: `~"quoted"`
### VARCHAR(50): text that reads as JSON came back as an object instead of a string

2 value(s). Smallest example:

```sql
SELECT '{"a": 1}' AS v
```

- server returned: `{"a": 1}`
- database's own text: `~{"a": 1}`
### VARCHAR(50): text that reads as JSON came back as an array instead of a string

2 value(s). Smallest example:

```sql
SELECT '[1, 2]' AS v
```

- server returned: `[1, 2]`
- database's own text: `~[1, 2]`

## Notes

### INTEGER: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

18 value(s). Example:

```sql
SELECT CAST('9007199254740992' AS INTEGER) AS v
```

- server returned: `9007199254740992`
- database's own text: `~9007199254740992`

## Errors (check the harness first)

### REAL: Expecting value: line 1 column 1 (char 0)

2 value(s). Example:

```sql
SELECT 9e999 AS v
```

