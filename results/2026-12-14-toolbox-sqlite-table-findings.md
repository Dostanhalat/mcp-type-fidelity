# Generated tests: MCP Toolbox (SQLite), values read from table columns

2026-12-14, seed 1, 156 values across 3 types, 36 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| DATE | 50 | 5 | 45 | 0 | 0 |
| DATETIME | 53 | 4 | 49 | 0 | 0 |
| TIMESTAMP | 53 | 4 | 49 | 0 | 0 |

## Notes

### DATE: date with a time part attached

45 value(s). Example:

```sql
CREATE TABLE tf_repro (i INTEGER, v DATE);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '2024-01-01' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2024-01-01T00:00:00Z"`
- database's own text: `~2024-01-01`
### DATETIME: zone-less datetime came back marked as UTC (Z)

47 value(s). Example:

```sql
CREATE TABLE tf_repro (i INTEGER, v DATETIME);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '2024-01-01 12:34:56' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2024-01-01T12:34:56Z"`
- database's own text: `~2024-01-01 12:34:56`
### DATETIME: datetime text rewritten (T separator or padded fraction)

1 value(s). Example:

```sql
CREATE TABLE tf_repro (i INTEGER, v DATETIME);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '2024-01-01 12:34:56+05:30' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2024-01-01T12:34:56+05:30"`
- database's own text: `~2024-01-01 12:34:56+05:30`
### DATETIME: date with a time part attached

1 value(s). Example:

```sql
CREATE TABLE tf_repro (i INTEGER, v DATETIME);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '2024-01-01' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2024-01-01T00:00:00Z"`
- database's own text: `~2024-01-01`
### TIMESTAMP: zone-less datetime came back marked as UTC (Z)

47 value(s). Example:

```sql
CREATE TABLE tf_repro (i INTEGER, v TIMESTAMP);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '2024-01-01 12:34:56' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2024-01-01T12:34:56Z"`
- database's own text: `~2024-01-01 12:34:56`
### TIMESTAMP: datetime text rewritten (T separator or padded fraction)

1 value(s). Example:

```sql
CREATE TABLE tf_repro (i INTEGER, v TIMESTAMP);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '2024-01-01 12:34:56+05:30' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2024-01-01T12:34:56+05:30"`
- database's own text: `~2024-01-01 12:34:56+05:30`
### TIMESTAMP: date with a time part attached

1 value(s). Example:

```sql
CREATE TABLE tf_repro (i INTEGER, v TIMESTAMP);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '2024-01-01' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2024-01-01T00:00:00Z"`
- database's own text: `~2024-01-01`
