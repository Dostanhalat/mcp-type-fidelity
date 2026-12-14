# Generated tests: MCP Toolbox (SQLite), values read from table columns

2026-12-14, seed 1, 594 values across 11 types, 197 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| INTEGER | 51 | 33 | 18 | 0 | 0 |
| REAL | 53 | 51 | 0 | 0 | 2 |
| TEXT | 71 | 57 | 0 | 14 | 0 |
| BLOB | 51 | 51 | 0 | 0 | 0 |
| JSON | 50 | 50 | 0 | 0 | 0 |
| BOOLEAN | 43 | 43 | 0 | 0 | 0 |
| DATE | 50 | 5 | 45 | 0 | 0 |
| DATETIME | 53 | 4 | 49 | 0 | 0 |
| TIMESTAMP | 53 | 4 | 49 | 0 | 0 |
| DECIMAL(10,2) | 48 | 48 | 0 | 0 | 0 |
| VARCHAR(50) | 71 | 56 | 0 | 15 | 0 |

## Failures

### TEXT: text that reads as JSON came back as null instead of a string

1 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 'null' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `null`
- database's own text: `~null`
### TEXT: text that reads as JSON came back as a boolean instead of a string

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 'true' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `true`
- database's own text: `~true`
### TEXT: text that reads as JSON came back as a number instead of a string

6 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '1' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `1`
- database's own text: `~1`
### TEXT: string changed

1 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '"quoted"' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"quoted"`
- database's own text: `~"quoted"`
### TEXT: text that reads as JSON came back as an object instead of a string

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '{"a": 1}' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"a": 1}`
- database's own text: `~{"a": 1}`
### TEXT: text that reads as JSON came back as an array instead of a string

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '[1, 2]' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `[1, 2]`
- database's own text: `~[1, 2]`
### VARCHAR(50): text that reads as JSON came back as null instead of a string

1 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v VARCHAR(50));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, 'null' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `null`
- database's own text: `~null`
### VARCHAR(50): text that reads as JSON came back as a boolean instead of a string

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v VARCHAR(50));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, 'true' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `true`
- database's own text: `~true`
### VARCHAR(50): text that reads as JSON came back as a number instead of a string

7 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v VARCHAR(50));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '1' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `1`
- database's own text: `~1`
### VARCHAR(50): string changed

1 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v VARCHAR(50));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '"quoted"' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"quoted"`
- database's own text: `~"quoted"`
### VARCHAR(50): text that reads as JSON came back as an object instead of a string

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v VARCHAR(50));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '{"a": 1}' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"a": 1}`
- database's own text: `~{"a": 1}`
### VARCHAR(50): text that reads as JSON came back as an array instead of a string

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v VARCHAR(50));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, '[1, 2]' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `[1, 2]`
- database's own text: `~[1, 2]`

## Notes

### INTEGER: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

18 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('9007199254740992' AS INTEGER) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `9007199254740992`
- database's own text: `~9007199254740992`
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

## Errors (check the harness first)

### REAL: Expecting value: line 1 column 1 (char 0)

2 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 9e999 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

