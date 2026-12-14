# Generated tests: MCP Toolbox (Postgres), values read from table columns

2026-12-14, seed 1, 1525 values across 31 types, 639 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| SMALLINT | 46 | 46 | 0 | 0 | 0 |
| INTEGER | 46 | 46 | 0 | 0 | 0 |
| BIGINT | 51 | 36 | 15 | 0 | 0 |
| REAL | 53 | 50 | 0 | 0 | 3 |
| DOUBLE PRECISION | 55 | 52 | 0 | 0 | 3 |
| NUMERIC | 54 | 2 | 52 | 0 | 0 |
| NUMERIC(10,2) | 47 | 1 | 46 | 0 | 0 |
| BOOLEAN | 43 | 43 | 0 | 0 | 0 |
| TEXT | 69 | 69 | 0 | 0 | 0 |
| BYTEA | 49 | 49 | 0 | 0 | 0 |
| DATE | 50 | 1 | 47 | 2 | 0 |
| TIME | 49 | 1 | 0 | 48 | 0 |
| TIMETZ | 44 | 44 | 0 | 0 | 0 |
| TIMESTAMP | 49 | 1 | 46 | 2 | 0 |
| TIMESTAMPTZ | 49 | 1 | 39 | 9 | 0 |
| INTERVAL | 55 | 1 | 0 | 54 | 0 |
| UUID | 45 | 45 | 0 | 0 | 0 |
| JSON | 56 | 53 | 0 | 3 | 0 |
| JSONB | 56 | 53 | 0 | 3 | 0 |
| INTEGER[] | 47 | 47 | 0 | 0 | 0 |
| BIGINT[] | 46 | 46 | 0 | 0 | 0 |
| TEXT[] | 51 | 51 | 0 | 0 | 0 |
| NUMERIC[] | 45 | 45 | 0 | 0 | 0 |
| INTEGER[][] | 45 | 1 | 0 | 44 | 0 |
| INT4RANGE | 48 | 1 | 0 | 47 | 0 |
| DATERANGE | 46 | 1 | 0 | 45 | 0 |
| INET | 49 | 21 | 28 | 0 | 0 |
| CIDR | 46 | 46 | 0 | 0 | 0 |
| MACADDR | 44 | 1 | 0 | 43 | 0 |
| BIT VARYING | 47 | 1 | 0 | 46 | 0 |
| POINT | 45 | 45 | 0 | 0 | 0 |

## Failures

### DATE: infinity date came back as a number

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 'infinity'::date AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `1`
- database's own text: `infinity`
### TIME: internal struct leaked instead of the time text

48 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '00:00:00'::time AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"Microseconds": 0, "Valid": true}`
- database's own text: `00:00:00`
### TIMESTAMP: infinity timestamp came back as a number

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 'infinity'::timestamp AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `1`
- database's own text: `infinity`
### TIMESTAMPTZ: moment moved by seconds (the local offset has seconds, which hh:mm cannot show)

7 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '0001-01-01 00:00:00+00'::timestamptz AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"0000-12-31T19:03:58-04:56"`
- database's own text: `0001-01-01 00:00:00.000000+00`
### TIMESTAMPTZ: infinity timestamp came back as a number

2 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 'infinity'::timestamptz AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `1`
- database's own text: `infinity`
### INTERVAL: internal struct leaked instead of the interval text

54 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '0 years 1 mons 0 days 0:00:00'::interval AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"Microseconds": 0, "Days": 0, "Months": 1, "Valid": true}`
- database's own text: `1 mon`
### JSON: JSON document changed

3 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '{"n": 9007199254740993}'::json AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"n": 9007199254740992}`
- database's own text: `{"n": 9007199254740993}`
### JSONB: JSON document changed

3 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '{"n": 9007199254740993}'::jsonb AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"n": 9007199254740992}`
- database's own text: `{"n": 9007199254740993}`
### INTEGER[][]: differs from the database's own JSON

44 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY[[0]]::integer[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `[0]`
- database's own text: `[[0]]`
### INT4RANGE: internal struct leaked instead of the canonical text

47 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '[1,)'::int4range AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"Lower": 1, "Upper": null, "LowerType": 105, "UpperType": 85, "Valid": true}`
- database's own text: `[1,)`
### DATERANGE: internal struct leaked instead of the canonical text

45 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '[2000-01-01,2000-01-02)'::daterange AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"Lower": "2000-01-01T00:00:00Z", "Upper": "2000-01-02T00:00:00Z", "LowerType": 105, "UpperType": 101, "Valid": true}`
- database's own text: `[2000-01-01,2000-01-02)`
### MACADDR: MAC address came back as base64 bytes

43 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '01:02:03:04:05:06'::macaddr AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"AQIDBAUG"`
- database's own text: `01:02:03:04:05:06`
### BIT VARYING: internal struct leaked instead of the canonical text

46 value(s). Smallest example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, B'0'::bit varying AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `{"Bytes": "AA==", "Len": 1, "Valid": true}`
- database's own text: `0`

## Notes

### BIGINT: exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)

15 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '-9223372036854775808'::BIGINT AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `-9223372036854775808`
- database's own text: `-9223372036854775808`
### NUMERIC: decimal sent as a JSON number (exact here, but not for long values)

13 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '0'::numeric AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `0`
- database's own text: `0`
### NUMERIC: exact on the wire as a number, but longer than a double holds, so most JSON parsers round it

39 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '123456789.123456789'::numeric AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `123456789.123456789`
- database's own text: `123456789.123456789`
### NUMERIC(10,2): decimal sent as a JSON number (exact here, but not for long values)

46 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '0'::numeric(10,2) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `0`
- database's own text: `0.00`
### DATE: date with a time part attached

47 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '0001-01-01'::date AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"0001-01-01T00:00:00Z"`
- database's own text: `0001-01-01`
### TIMESTAMP: zone-less timestamp came back marked as UTC (Z)

46 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '0001-01-01 00:00:00'::timestamp AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"0001-01-01T00:00:00Z"`
- database's own text: `0001-01-01 00:00:00`
### TIMESTAMPTZ: same moment, shown with a non-UTC offset

39 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '9999-12-31 23:59:59.999999+00'::timestamptz AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"9999-12-31T18:59:59.999999-05:00"`
- database's own text: `9999-12-31 23:59:59.999999+00`
### INET: host address came back with its full-length mask attached

28 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '192.168.1.1'::inet AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

- server returned: `"192.168.1.1/32"`
- database's own text: `192.168.1.1`

## Errors (check the harness first)

### REAL: Expecting value: line 1 column 1 (char 0)

3 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 'nan'::real AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DOUBLE PRECISION: Expecting value: line 1 column 1 (char 0)

3 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 'nan'::double precision AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

