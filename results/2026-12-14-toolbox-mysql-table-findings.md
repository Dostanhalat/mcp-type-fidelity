# Generated tests: MCP Toolbox (MySQL), values read from table columns

2026-12-14, seed 1, 1001 values across 21 types, 764 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| BIGINT | 51 | 33 | 18 | 0 | 0 |
| BIGINT UNSIGNED | 47 | 3 | 19 | 25 | 0 |
| TINYINT | 46 | 46 | 0 | 0 | 0 |
| BOOLEAN | 43 | 43 | 0 | 0 | 0 |
| YEAR | 45 | 45 | 0 | 0 | 0 |
| DOUBLE | 50 | 50 | 0 | 0 | 0 |
| FLOAT | 47 | 12 | 0 | 35 | 0 |
| DECIMAL(65,30) | 48 | 48 | 0 | 0 | 0 |
| DECIMAL(10,2) | 46 | 46 | 0 | 0 | 0 |
| VARCHAR | 63 | 63 | 0 | 0 | 0 |
| ENUM | 44 | 44 | 0 | 0 | 0 |
| SET | 44 | 44 | 0 | 0 | 0 |
| VARBINARY | 49 | 2 | 0 | 47 | 0 |
| BLOB | 49 | 2 | 0 | 47 | 0 |
| BIT(16) | 46 | 1 | 0 | 45 | 0 |
| DATE | 46 | 1 | 45 | 0 | 0 |
| TIME | 48 | 48 | 0 | 0 | 0 |
| DATETIME | 45 | 1 | 44 | 0 | 0 |
| TIMESTAMP | 45 | 1 | 0 | 44 | 0 |
| JSON | 55 | 53 | 0 | 2 | 0 |
| POINT | 44 | 1 | 0 | 43 | 0 |

## Failures

### BIGINT UNSIGNED: number came back as base64 of its digits

25 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('9223372036854775808' AS UNSIGNED) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"OTIyMzM3MjAzNjg1NDc3NTgwOA=="`
- database's own text: `9223372036854775808`
### FLOAT: float changed (does not read back to the same 32-bit float)

35 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(16777216.0 AS FLOAT) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `16777200`
- database's own text: `16777200`
### VARBINARY: bytes sent as text instead of base64

13 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, X'00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"\u0000"`
- database's own text: `AA==`
### VARBINARY: bytes sent as text (bytes that aren't UTF-8 replaced, data lost)

34 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, X'ff' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"�"`
- database's own text: `/w==`
### BLOB: bytes sent as text instead of base64

7 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v BLOB);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, X'00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"\u0000"`
- database's own text: `AA==`
### BLOB: bytes sent as text (bytes that aren't UTF-8 replaced, data lost)

40 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v BLOB);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, X'ff' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"�"`
- database's own text: `/w==`
### BIT(16): BIT came back as raw bytes

31 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v BIT(16));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, b'10' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"\u0000\u0002"`
- database's own text: `10`
### BIT(16): BIT changed

14 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v BIT(16));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, b'11101101100110' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `";f"`
- database's own text: `11101101100110`
### TIMESTAMP: timestamp moved by a whole number of hours (session time zone read as UTC)

44 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v TIMESTAMP(6));
INSERT INTO tf_repro (i, v) SELECT 0 AS i, CAST('2000-01-01 00:00:00' AS DATETIME(6)) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"2000-01-01T00:00:00Z"`
- database's own text: `946702800.000000`
### JSON: JSON document changed

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(CONVERT(X'7b226e223a20393030373139393235343734303939337d' USING utf8mb4) AS JSON) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"n": 9007199254740992}`
- database's own text: `{"n": 9007199254740993}`
### POINT: geometry came back as raw bytes

43 value(s). Smallest example:

```sql
CREATE TABLE tf_repro (i INTEGER, v POINT);
INSERT INTO tf_repro (i, v) SELECT 0 AS i, ST_GeomFromText('POINT(1.5 2.0)') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"\u0000\u0000\u0000\u0000\u0001\u0001\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000�?\u0000\u0000\u0000\u0000\u0000\u0000\u0000@"`
- database's own text: `POINT(1.5 2)`

## Notes

### BIGINT: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

18 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('9007199254740992' AS SIGNED) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `9007199254740992`
- database's own text: `9007199254740992`
### BIGINT UNSIGNED: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

19 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('9007199254740993' AS UNSIGNED) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `9007199254740993`
- database's own text: `9007199254740993`
### DATE: date with a time part attached

45 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1000-01-01' AS DATE) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"1000-01-01T00:00:00Z"`
- database's own text: `1000-01-01`
### DATETIME: zone-less datetime came back marked as UTC (Z)

44 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1000-01-01 00:00:00' AS DATETIME(6)) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"1000-01-01T00:00:00Z"`
- database's own text: `1000-01-01 00:00:00.000000`
