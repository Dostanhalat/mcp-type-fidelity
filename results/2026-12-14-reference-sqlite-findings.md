# Generated tests: Reference server (SQLite, faithful)

2026-12-14, seed 1, 594 values across 11 types, 35 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| INTEGER | 51 | 33 | 18 | 0 | 0 |
| REAL | 53 | 53 | 0 | 0 | 0 |
| TEXT | 71 | 71 | 0 | 0 | 0 |
| BLOB | 51 | 51 | 0 | 0 | 0 |
| JSON | 50 | 1 | 49 | 0 | 0 |
| BOOLEAN | 43 | 43 | 0 | 0 | 0 |
| DATE | 50 | 50 | 0 | 0 | 0 |
| DATETIME | 53 | 53 | 0 | 0 | 0 |
| TIMESTAMP | 53 | 53 | 0 | 0 | 0 |
| DECIMAL(10,2) | 48 | 48 | 0 | 0 | 0 |
| VARCHAR(50) | 71 | 71 | 0 | 0 | 0 |

## Notes

### INTEGER: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

18 value(s). Example:

```sql
SELECT CAST('9007199254740992' AS INTEGER) AS v
```

- server returned: `9007199254740992`
- database's own text: `~9007199254740992`
### JSON: JSON sent as an escaped string (needs a second parse)

49 value(s). Example:

```sql
SELECT json('{}') AS v
```

- server returned: `"{}"`
- database's own text: `~{}`
