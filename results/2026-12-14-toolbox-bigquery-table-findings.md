# Generated tests: MCP Toolbox (BigQuery), values read from table columns

2026-12-14, seed 1, 976 values across 20 types, 237 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| INT64 | 51 | 33 | 18 | 0 | 0 |
| FLOAT64 | 55 | 54 | 1 | 0 | 0 |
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
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 -4:5:6.5' YEAR TO SECOND AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `"0-0 0 -4:5:6.-5"`
- database's own text: `0-0 0 -4:5:6.500`
### INTERVAL: interval changed (a minus sign was lost)

9 value(s). Smallest example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 -0:0:0.5' YEAR TO SECOND AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `"0-0 0 0:0:0.5"`
- database's own text: `0-0 0 -0:0:0.500`
### RANGE<DATE>: internal struct leaked instead of the canonical text

45 value(s). Smallest example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2000-01-01, 2000-01-02)' AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `{"start": "2000-01-01", "end": "2000-01-02"}`
- database's own text: `[2000-01-01, 2000-01-02)`

## Notes

### INT64: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

18 value(s). Example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, 9007199254740992 AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `9007199254740992`
- database's own text: `9007199254740992`
### FLOAT64: negative zero lost its sign

1 value(s). Example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, CAST('-0.0' AS FLOAT64) AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `0`
- database's own text: `0`
### TIME: fraction padded or trimmed

33 value(s). Example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, TIME '23:59:59.999999' AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `"23:59:59.999999000"`
- database's own text: `23:59:59.999999`
### DATETIME: space separator or padded fraction

36 value(s). Example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, DATETIME '9999-12-31 23:59:59.999999' AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `"9999-12-31T23:59:59.999999000"`
- database's own text: `9999-12-31 23:59:59.999999`
### INTERVAL: same interval, fraction digits padded or trimmed

15 value(s). Example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 0:0:0.5' YEAR TO SECOND AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `"0-0 0 0:0:0.5"`
- database's own text: `0-0 0 0:0:0.500`
### JSON: JSON sent as an escaped string (needs a second parse)

50 value(s). Example:

```sql
CREATE TABLE type_fidelity.tf_repro AS SELECT 0 AS i, PARSE_JSON('{}') AS v;
SELECT v FROM type_fidelity.tf_repro;
DROP TABLE type_fidelity.tf_repro;
```

- server returned: `"{}"`
- database's own text: `{}`
