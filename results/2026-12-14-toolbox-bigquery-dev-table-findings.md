# Generated tests: MCP Toolbox dev build (BigQuery), values read from table columns

2026-12-14, seed 1, 976 values across 20 types, 3782 queries.

| Type | Values | Pass | Note | Fail | Error |
|---|---|---|---|---|---|
| INT64 | 51 | 0 | 0 | 0 | 51 |
| FLOAT64 | 55 | 0 | 0 | 0 | 55 |
| NUMERIC | 52 | 0 | 0 | 0 | 52 |
| BIGNUMERIC | 47 | 0 | 0 | 0 | 47 |
| BOOL | 43 | 0 | 0 | 0 | 43 |
| STRING | 68 | 0 | 0 | 0 | 68 |
| BYTES | 49 | 0 | 0 | 0 | 49 |
| DATE | 48 | 0 | 0 | 0 | 48 |
| TIME | 48 | 0 | 0 | 0 | 48 |
| DATETIME | 47 | 0 | 0 | 0 | 47 |
| TIMESTAMP | 47 | 0 | 0 | 0 | 47 |
| INTERVAL | 58 | 0 | 0 | 0 | 58 |
| RANGE<DATE> | 46 | 0 | 0 | 0 | 46 |
| ARRAY<INT64> | 44 | 0 | 0 | 0 | 44 |
| ARRAY<STRING> | 45 | 0 | 0 | 0 | 45 |
| STRUCT | 44 | 0 | 0 | 0 | 44 |
| ARRAY<STRUCT> | 43 | 0 | 0 | 0 | 43 |
| STRUCT in STRUCT | 43 | 0 | 0 | 0 | 43 |
| JSON | 51 | 0 | 0 | 0 | 51 |
| GEOGRAPHY | 47 | 0 | 0 | 0 | 47 |

## Errors (check the harness first)

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_5" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 0 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_6" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 1 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_8" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -1 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_10" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 2147483648 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_11" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 9007199254740991 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_14" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 9007199254740992 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_15" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 9007199254740993 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_17" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -9007199254740993 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_19" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 9223372036854775807 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_20" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, (-9223372036854775807 - 1) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_24" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS INT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_25" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -48993 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_27" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 506456969 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_29" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -11251104016787155 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_30" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 10074287469015986 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_33" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -8931321067572903 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_34" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -1530340648387019 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_36" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -8659086330061188717 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_38" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -16 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_39" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -1203382463404039 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_44" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -7960894859281952 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_45" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 1765361027151260729 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_47" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 759558717 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_49" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 2866568342424311 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_50" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 10 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_53" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -1182320765771866561 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_54" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -1416026806 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_56" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -630123448 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_58" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 11117629349736280 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_59" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -2773949017710161 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_63" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -2945937933825649 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_64" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 10322618201084030 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_66" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 3950919067777414 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_68" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 3 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_69" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 1442090922070958989 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_72" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -21341 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_73" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -328792427192129288 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_75" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 3380433526360617 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_77" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 5702624653163573784 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_78" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 3248299688291118736 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_82" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 14 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_83" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 2943553709104211 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_85" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 7695030109588991 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_87" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -8950104768081912 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_88" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 3839630683064855706 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_91" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 5618315319235403330 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_93" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -18145 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_94" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 5 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_96" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -12 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_98" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, -239 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_99" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, 2247959063175812 AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_104" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('0.0' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_105" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-0.0' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_107" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1.5' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_109" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('0.1' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_110" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1e+21' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_113" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1e+22' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_114" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1e-07' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_116" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1.2345678901234568e+17' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_118" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1.7976931348623157e+308' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_119" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('5e-324' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_123" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('2.2250738585072014e-308' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_124" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('nan' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_126" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('inf' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_128" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-inf' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_129" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_132" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-781.0227' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_133" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-419.4' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_135" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('54.8' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_137" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('648202804562374.4' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_138" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-3.5599646722534815e+184' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_143" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-375.99' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_144" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-6.239213904973742e-190' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_146" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('460.3' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_148" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('0.43165554714977483' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_149" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-205.0' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_152" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1.6022759262970464e+21' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_153" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-5.588005039546468e+227' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_155" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('4.779087973395612e-271' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_157" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('1.516919255761133e+27' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_158" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('426299378713854.5' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_162" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-576.0' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_163" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('7.170288127131186e+16' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_165" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('2.978798057425179e-11' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_167" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-4.952837954403293e-293' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_168" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('7.01053321926542e-79' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_171" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('5.702805702451802e-11' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_172" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('0.8698864279223623' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_174" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-3.0613823087475666e-91' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_176" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('7.931314920328573e-103' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_177" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('8.759078035646308e+98' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_181" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-0.4' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_183" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('402324713019119.6' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_184" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-598.29' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_187" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('5.633405356310336e-11' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_188" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-5.739404072383725e-203' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_190" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('932187471893627.2' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_191" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('8.37692750149296e+21' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_195" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('0.5325204151469501' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_196" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('8.468023041648421e-12' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_198" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('76.42' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_199" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('600208830132249.6' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_202" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('-0.003194295299960239' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_203" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('887.989798' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_205" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('8.872651047169628e-11' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### FLOAT64: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_206" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST('5.405063197653739e+27' AS FLOAT64) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_211" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '0' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_212" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '1' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_214" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-1' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_216" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '0.1' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_217" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '1.10' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_220" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '123456789.123456789' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_221" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '0.000000001' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_223" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '99999999999999999999999999999.999999999' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_225" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-99999999999999999999999999999.999999999' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_226" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '9007199254740993' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_230" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '12345678901234567890123456789.123456789' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_231" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS NUMERIC) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_233" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '1.622519' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_235" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '19839145498174104090161033962.172321' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_236" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '484751350004.95765611' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_239" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '1439875428343351417.1953640' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_240" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-4351899913.303614811' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_242" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-0.5772' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_244" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '182222541894232805983246.82034' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_245" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '684878706524706900592.9224469' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_250" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-3702858733577365894.3' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_251" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '52.83444852' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_253" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '91198962246390765682808.1414129' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_255" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '736662572973169861443.6' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_256" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-0.879' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_259" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '34324283449472857613.963410190' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_260" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '185946858501775486597.16' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_262" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '49837986427983580' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_264" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '659917340626421905.468427' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_265" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '780481961517028.21' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_269" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-9438335411857880248459.3686' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_270" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '9534930965634312979294782.2275' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_272" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '134113657120.090' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_274" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-789754' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_275" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-1363776233478963745791.31' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_278" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-7569436220062809642174008' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_279" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '4161307243765443309925698.80' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_281" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '83861491421203600.187851' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_283" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '8.07' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_284" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '7084145140604524614163883558.697127' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_288" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '88042356851652910.485645545' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_290" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '812555917477561.90208794' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_291" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '5556479588202439212690.184134198' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_293" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '328609574339736758371463086.8' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_295" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-98.996057' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_296" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '814858984' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_299" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '69947428792824069.05664011' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_301" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '745756717526.2024' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_302" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '4648.464657376' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_304" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-23.2' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_306" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-0.4' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### NUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_307" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, NUMERIC '-620169083865018614427031.6' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_312" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '0' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_313" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '0.1' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_315" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '0.00000000000000000000000000000000000001' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_317" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '11111111111111111111111111111111111111.11111111111111111111111111111111111111' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_318" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '578960446186580977117854925043439539266.34992332820282019728792003956564819967' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_321" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-578960446186580977117854925043439539266.34992332820282019728792003956564819968' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_322" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS BIGNUMERIC) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_324" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '8761971269328468478395710540.874138443622436890' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_326" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-26447447375973529297820858235977512243.18092139389465004931345498601552' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_327" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '51114534.805012653154085152946199879686434820' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_331" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '3364804.84847261518' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_332" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '90947221923755422676192449080268170.69645669701700019288584957393185' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_334" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '5654096.66' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_336" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '398205182875190736263.1355377573676819742206610127' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_337" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '22814076386083622531882269083630.838981367190618170' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_340" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-47462928587868' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_341" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '3745249429155244456497022.433198938639287631120066' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_343" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '92881362.4365234257841843704991957490052211693' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_345" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-61368294013967893402883646647122.80707368531106732983868533591507' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_346" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-47098196168.946457087' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_351" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '5299841956680991098.0155580591718758802553292916586554950' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_352" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-684991124612484.3314708438185548' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_354" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '56280986233192981473057595.30070248003182083374378' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_356" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '3923949697507019969551638.7998' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_357" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '979724849698444090775387375266.01504804605549031511246953028954466871' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_360" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-90933366392450477220568587.59194846041718' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_361" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-65301988822401300601000855090837344988.4323603870556109' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_363" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '33241.05217230450' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_365" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '3210301134486304355579661637.529131648455' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_366" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '56780524249282272221943.5524741628571251278003' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_370" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-58551260493034596350349.03123584223149888986798728536143' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_371" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-302752051.93317395' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_373" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '5.7800578527185' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_375" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '959175614150253544476042401669345979.4942525165893672730' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_376" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '108879758297606.88729' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_379" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '573.84175322705952977093907' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_380" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-67154225229843867788428984934205.1668297787530' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_382" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-862762.778909' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_384" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '7645294208018375751607467581268697825.2529333721160725854606774496' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_385" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '172727181855785958.97576832383' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_388" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '590560555996343.566' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_390" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '65993319563' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_391" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-605162182526658843.322822' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_394" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-2625959205233797012879235245167087333.040483111651798742655666583312330' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_395" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '9791028006462356590872859.05131620522407071961789812869' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_397" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '-86757113995115131910863147.909684609049773' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BIGNUMERIC: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_398" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, BIGNUMERIC '78048277499258668967.340127154484218270779585208349' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_403" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_404" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_406" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS BOOL) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_408" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_409" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_412" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_413" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_415" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_417" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_418" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_422" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_423" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_425" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_427" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_428" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_431" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_432" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_434" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_436" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_437" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_442" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_443" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_445" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_447" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_448" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_451" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_452" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_454" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_456" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_457" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_461" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_462" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_464" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_466" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_467" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_470" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_471" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_473" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_475" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_476" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_478" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_480" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FALSE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BOOL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_481" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TRUE AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_486" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, '' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_487" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([32]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_489" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([97]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_491" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_492" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([78, 85, 76, 76]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_495" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([116, 114, 117, 101]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_496" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([49, 50, 51]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_498" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([49, 101, 53]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_500" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([78, 97, 78]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_501" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([123, 34, 97, 34, 58, 32, 49, 125]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_505" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([91, 49, 44, 32, 50, 93]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_506" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([39]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_508" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([34]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_510" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([92]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_511" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([92, 110]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_514" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([108, 105, 110, 101, 49, 10, 108, 105, 110, 101, 50]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_515" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([116, 97, 98, 9, 104, 101, 114, 101]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_517" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([233]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_519" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([128512]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_520" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([128105, 8205, 128187]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_525" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([101, 769]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_526" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([8203]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_528" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([65279]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_530" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([1]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_531" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([127]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_534" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([60, 47, 115, 99, 114, 105, 112, 116, 62]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_535" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_537" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS STRING) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_539" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([128105, 8205, 49]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_540" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([60, 91]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_544" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([127881, 1501, 1501, 7, 37, 45, 223, 248, 48, 32, 49, 127482, 25991, 252, 223, 1088, 95, 27, 1585, 13, 8205, 97, 8203, 35486, 1080, 26085, 241, 92, 1585, 89, 1585, 127462, 60, 88, 92, 248, 160, 10, 26085, 8205, 233, 27, 1513, 10, 1055, 1055, 65279, 91, 39, 45, 160, 1501, 8205, 1575, 38, 127881, 88, 1575, 37, 128105]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_545" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([1575, 1585]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_547" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([27, 127, 127, 27, 1, 27, 7, 27, 1, 1, 27, 127, 27, 1, 27, 7, 1, 127, 127, 1]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_549" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([45, 59, 45, 96, 45]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_550" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([32]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_553" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([60, 123, 60, 38, 125, 60, 38, 93]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_554" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([57]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_556" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([13, 10, 10]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_558" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([1501, 127, 1055, 25991, 248, 1055, 252, 35486, 35486, 60, 25991, 26412, 97, 8205, 1088, 248, 37, 197, 59, 32, 1080, 1575, 233, 96, 45, 38, 57, 20013, 1581, 252, 59, 89, 127482, 252, 1575, 39, 35486, 223, 26085, 7, 127482, 1500, 32, 49, 57, 248, 34, 127, 769, 123, 127462, 98, 45, 127462, 8205, 62, 39, 42, 98, 1055]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_559" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([27, 27, 27]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_564" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([97, 97, 48]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_565" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([20013]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_567" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([197, 233, 241, 233, 241, 197, 241, 248, 248, 197, 197, 233, 223, 197, 233, 248, 241, 223, 241, 248]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_569" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([32]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_570" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([1, 27, 7, 127, 1, 27, 27, 27, 127, 127, 127, 27, 1, 7, 127, 127, 7, 7, 1, 1, 27, 7, 7, 27, 127, 1, 127, 127, 1, 1, 7, 127, 127, 27, 1, 7, 7, 27, 127, 27, 1, 27, 7, 7, 7, 1, 7, 127, 7, 1, 127, 27, 1, 7, 1, 1, 127, 127, 7, 7]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_573" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([60, 93, 91, 123, 93, 62, 60, 62]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_574" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([128187, 127482, 128105]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_576" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([93, 1055, 128187, 1080, 1575]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_578" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([7, 127, 1]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_579" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([1493, 57]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_583" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([127]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_584" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([127462]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_586" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([248]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_588" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([10, 32, 10, 10, 9]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_589" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([38, 91, 123, 91, 62, 123, 91, 123]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_592" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([1088]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_593" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([57]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_595" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([8203]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_597" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([9, 13]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_598" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([127462, 127462, 127482]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_602" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([13, 125, 65279, 125, 32]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_603" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([89, 97, 89, 89, 99, 49, 48, 57, 90, 97, 48, 90, 88, 88, 90, 97, 97, 48, 49, 88]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_605" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([96, 34, 59, 39, 92]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_606" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([160, 160, 8203]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_609" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([223]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_610" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([27, 128187, 42, 90, 1585, 128512, 1575, 7, 128105, 1074, 128187, 1500, 125, 88, 32, 8203, 127881, 59, 8205, 59, 62, 7, 1, 1, 45, 1074, 128512, 8205, 1090, 1493, 127462, 1576, 38, 1585, 1090, 197, 1501, 62, 62, 127, 223, 1080, 99, 57, 1080, 1581, 59, 1080, 1088, 65279, 99, 59, 8205, 39, 223, 95, 39, 1581, 48, 45]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_612" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([65279]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRING: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_613" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CODE_POINTS_TO_STRING([1055, 1110, 1074, 1090, 1090, 1088, 1080, 1110, 1074, 1055, 1080, 1080, 1074, 1090, 1074, 1080, 1055, 1088, 1090, 1074, 1110, 1080, 1074, 1074, 1090, 1090, 1090, 1074, 1110, 1080, 1088, 1088, 1055, 1080, 1080, 1074, 1055, 1090, 1110, 1080, 1110, 1088, 1088, 1090, 1090, 1055, 1110, 1088, 1074, 1090, 1088, 1080, 1110, 1110, 1090, 1090, 1088, 1088, 1080, 1088]) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_618" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, b'' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_619" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('00') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_621" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('ff') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_623" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('00ff') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_624" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('616263') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_627" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('fbff') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_628" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('000000') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_630" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2c2d2e2f303132333435363738393a3b3c3d3e3f404142434445464748494a4b4c4d4e4f505152535455565758595a5b5c5d5e5f606162636465666768696a6b6c6d6e6f707172737475767778797a7b7c7d7e7f808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9fa0a1a2a3a4a5a6a7a8a9aaabacadaeafb0b1b2b3b4b5b6b7b8b9babbbcbdbebfc0c1c2c3c4c5c6c7c8c9cacbcccdcecfd0d1d2d3d4d5d6d7d8d9dadbdcdddedfe0e1e2e3e4e5e6e7e8e9eaebecedeeeff0f1f2f3f4f5f6f7f8f9fafbfcfdfeff') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_632" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS BYTES) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_633" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('ccd9fa') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_637" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('11260cbc7f4f6dcae38bdaadf6ae291c') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_638" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('f05a2e') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_640" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('21') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_642" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('5d') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_643" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('63ebcd8a87') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_646" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('35caed7b24a0440dc11c94b008e0a205a1c81ae431d8cf3f0805d1b259cf144992') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_647" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('55f0968311c8d24aa557e8c94028c985c8fa11945189c68c3f82043d36ef4dee7b') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_649" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('15732837') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_651" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('133a') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_652" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('81') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_657" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('4bb13a19c77251fa57b4cb57a62419079832e62c00188f9c82eac43c729c400cbb') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_658" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('30dc4f8c3abf816ca848720375f7b741d1afdae139801b97a3656a757bc0b18300fb47daf72e8d337037dacf483ae16e526e8bbba7b1804c0f7183f608af085966847525dabcbd613602c8ada8d2af83ce8db426df72f1b1900e361b5773e096d8cc0222') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_660" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('4e6af2c9fc32d154fc6e9e12989647809bf344dfaaa46b8e149f96fe9987519486') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_662" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('4c84c6e2fd56c4142f69a21a9c14d437') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_663" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('4205b07bb5de7b2a10ab09e30d568f6b') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_666" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('94541613fec739c293df1975aad6f9682daccf5b78f824d6ca6f82009010852b5c') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_667" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('e5de9c3398') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_669" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('f4') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_671" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('826a40') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_672" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('cc') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_676" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('98') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_677" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('c3') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_679" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('318352662559c10b70cf0902d4591bca') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_681" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('6151712ee7ab806282c67e95834b88b98d70600b356f8d56a470531070c686836c') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_682" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('c015104efe') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_685" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('9abbcfb665928f87f74eb648c71f248526fc6ae89d1489ac02fddcdcd8bbf863dd') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_686" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('94312952acbbdbc33fc01ade663975f4c458447031b1a5e155c1f75e13657f433d') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_688" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('0602be926d') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_690" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('9f') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_691" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('412250') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_695" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('8942256252d56ec9fa5820ff7c68254d7d604b8421be28b68e5bf0dd71403cdedb') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_696" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('72e3c8aa5d1a18bced52eebfb44fea66') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_698" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('906a417090362d74d96d99fc1fc0681b9e996bdb06e9a6d67c35561ac35308fdf8bcda0edfc779041666a11245e05be74a4980c32f3f24c4f7bb6b13d170f665567964ad98f4786d903f0512a12d5be929d1471647a3b7e761cced2bc9bb05916cb6bf03') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_699" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('e4cf') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_702" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('589970a8aa') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_703" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('141a095d') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_705" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('a612888b217f0642d3b18aff13c5389cd67f75df8705024df34cb3277e4f43cd47a96342463b41118e8bb4034a0420e9ddcb9e44c8dab8e5b395f35f89049f751bff1e0328ed017d43c8c6718d5d6f522ea9b12c3e7668a8e52adcb6545c34b55efc28e9') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_707" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('6f202280a8c8bca7dc2461d2b1feb13de5a804739bd247628e17539e1d3888395c') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### BYTES: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_708" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, FROM_HEX('7eefdc1b48fcb895c02ddf4277dbf920b95e1f686109b1797ad2d4547800701d4f2e0c488875b8aa463082d3b6151fea13a19f99c79dc5f7963d0536d9256a3f047df0246cae6d9792eeee6becc02a0f259ae66897d45ecac0ed717efc079589f2fcb438') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_713" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '0001-01-01' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_714" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '9999-12-31' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_716" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1970-01-01' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_718" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1969-12-31' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_719" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2000-02-29' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_722" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2024-02-29' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_723" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1582-10-10' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_725" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS DATE) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_727" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1965-04-23' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_728" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '3523-07-02' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_732" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2884-12-22' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_733" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '6121-09-05' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_735" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '8385-12-06' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_737" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1900-09-18' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_738" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '7624-11-10' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_741" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2208-01-23' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_742" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '9482-06-14' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_744" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '3570-05-07' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_746" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '9457-08-27' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_747" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2000-05-09' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_752" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1079-02-11' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_753" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '4707-09-27' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_755" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '3718-09-11' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_757" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1582-05-23' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_758" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '4066-07-27' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_761" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2000-07-08' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_762" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '9999-03-15' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_764" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '6218-04-10' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_766" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '4397-01-10' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_767" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1969-12-14' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_771" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1969-12-14' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_772" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2437-02-25' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_774" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '2024-07-04' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_776" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '5877-11-11' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_777" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '5018-08-02' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_780" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '9156-11-07' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_781" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1969-03-10' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_783" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '5542-09-27' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_785" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '0001-03-05' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_786" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '5554-08-06' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_790" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '1969-01-18' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_791" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '9321-01-14' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_793" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '7601-01-26' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_794" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '6376-02-04' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_797" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '9331-01-26' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_798" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '8181-04-12' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_800" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '6714-08-28' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATE: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_801" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATE '3102-01-05' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_806" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '00:00:00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_807" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '23:59:59.999999' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_809" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '12:00:00.5' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_811" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '12:00:00.500' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_812" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '12:00:00.000001' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_815" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '01:02:03.100000' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_816" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '00:00:00.001' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_818" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS TIME) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_820" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '15:30:16.81678' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_821" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '16:18:50' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_825" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '01:57:56.25317' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_826" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '11:07:37.1395' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_828" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '05:55:10.1348' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_830" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '18:04:31.876588' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_831" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '15:51:11.0' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_834" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '05:19:11.3' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_835" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '04:44:15.217886' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_837" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '12:39:40.88674' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_839" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '15:08:42.60' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_840" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '08:39:50.7' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_845" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '06:09:57.70532' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_846" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '09:37:49.529196' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_848" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '21:53:04' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_850" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '00:54:01' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_851" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '02:56:55.8' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_854" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '08:03:13.54532' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_855" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '13:05:22' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_857" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '13:28:53.8100' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_859" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '04:26:49.31' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_860" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '21:57:10.805944' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_864" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '04:28:03' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_865" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '09:10:48' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_867" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '19:20:01.4' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_869" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '03:14:16.731240' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_870" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '20:53:15.2' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_873" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '07:37:39.103952' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_874" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '08:52:06' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_876" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '09:14:24.824' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_878" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '04:19:52' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_879" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '09:33:06.76' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_883" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '20:48:06' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_884" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '12:30:41' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_886" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '09:44:30.523783' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_887" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '16:47:50.26' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_890" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '22:57:47.57' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_891" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '07:03:15' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_893" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '11:04:44' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_894" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIME '06:27:21.77799' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_899" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '0001-01-01 00:00:00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_900" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '9999-12-31 23:59:59.999999' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_902" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '1970-01-01 00:00:00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_904" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '2024-02-29 12:00:00.5' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_905" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '2000-01-01 00:00:00.000001' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_908" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '1969-12-31 23:59:59.999' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_909" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS DATETIME) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_911" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7358-06-02 06:58:43.281' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_913" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '6801-04-11 03:53:00.36' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_914" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '1969-11-25 11:58:14' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_918" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '4091-10-09 09:11:51' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_919" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '5701-12-05 22:36:48.77139' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_921" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '1346-04-06 06:27:08.69510' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_923" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '8962-08-26 18:22:18.5501' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_924" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '4479-01-22 16:30:17' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_927" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7018-12-15 18:56:35.28' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_928" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '1969-04-11 06:47:07.6' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_930" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '4144-10-24 04:05:16.49' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_932" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7425-07-01 04:19:32.2' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_933" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7654-09-24 15:54:57' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_938" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '4819-07-15 03:41:34.60490' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_939" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '1970-09-01 04:34:03.51' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_941" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '2000-09-25 04:05:33.816527' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_943" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '5370-11-10 15:35:04.0' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_944" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '3363-10-20 22:23:30.2' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_947" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '2176-07-25 01:04:22.455' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_948" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '6664-07-16 14:23:20.22744' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_950" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '9464-08-20 01:18:33.572727' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_952" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '2478-04-11 02:43:35.2664' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_953" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '0001-11-16 11:05:53.767' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_957" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7000-05-16 16:09:20.3' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_958" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '1995-02-26 10:09:30.827203' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_960" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '5480-11-24 08:31:18' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_962" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '3516-01-19 10:25:51.346' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_963" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7238-06-27 21:47:17' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_966" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '0557-05-07 23:37:06.045' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_967" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '2024-05-18 08:23:09.016750' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_969" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7648-11-08 04:20:09.72' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_971" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '5645-04-21 22:42:56.90' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_972" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '4520-11-22 14:29:30.6613' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_975" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '0910-06-04 21:24:34.523147' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_977" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7678-06-15 17:05:31.819' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_978" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '2159-07-03 23:09:58.16832' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_981" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '9999-02-03 20:21:07.6616' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_982" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '7391-05-24 13:59:28.98927' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_984" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '6343-02-11 08:40:53.4' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### DATETIME: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_985" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, DATETIME '0714-02-25 05:46:42' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_990" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '0001-01-01 00:00:00+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_991" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9999-12-31 23:59:59.999999+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_993" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1970-01-01 00:00:00+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_995" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2024-02-29 12:00:00.5+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_996" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2000-01-01 00:00:00.000001+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_999" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1969-12-31 23:59:59.999+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1000" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS TIMESTAMP) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1002" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1970-06-02 05:26:28+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1004" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9271-07-04 21:25:03+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1005" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2038-08-21 12:20:08.929+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1009" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2294-09-05 04:37:15.03+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1010" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '7504-06-16 20:27:33+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1012" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '3909-12-13 08:39:59+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1014" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '5308-02-26 16:54:52.64+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1015" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2038-08-19 17:23:16+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1018" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1494-12-12 12:28:23.87768+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1019" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '0001-08-28 10:48:14+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1021" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9999-12-06 22:30:07.27+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1023" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1239-03-21 08:48:30.2304+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1024" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '8910-09-15 19:18:52.04+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1029" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '3252-04-06 09:04:16.6+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1030" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9601-05-24 05:29:56.15953+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1032" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2038-10-06 14:39:08.625+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1034" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '0053-03-07 08:13:40+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1035" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '0001-08-10 07:33:48+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1038" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9890-03-28 06:11:56+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1039" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2814-08-11 01:28:39.4928+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1041" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '8551-01-08 03:28:59.385142+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1043" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2000-05-04 00:00:58.8205+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1044" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '0001-01-09 07:01:46.797+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1048" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1465-04-06 11:45:47+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1049" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2367-06-07 14:24:28.9913+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1051" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1900-02-24 09:33:23+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1053" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1970-04-18 09:49:56.126+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1054" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1582-04-27 02:27:04.29344+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1057" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9396-08-28 12:07:06.7763+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1058" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '2463-11-09 10:40:12+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1060" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '6594-05-11 03:40:08.57+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1062" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9244-01-02 22:29:08.783449+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1063" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9999-06-08 10:20:12+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1066" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '3457-07-25 04:32:52+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1068" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '0479-07-05 12:22:39.92183+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1069" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '3270-08-16 12:49:45.4808+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1072" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '4269-01-13 23:33:25.2+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1073" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1628-07-04 22:30:25+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1075" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '9242-02-08 10:58:24.5436+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### TIMESTAMP: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1076" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, TIMESTAMP '1900-11-13 19:46:02.39+00' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1081" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 0:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1082" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '1-2 3 4:5:6' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1084" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 0:0:0.5' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1086" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 0:0:0.000001' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1087" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 0:0:0.123' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1090" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-1-2 -3 -4:5:6.5' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1091" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 -0:0:0.5' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1093" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '9999-11 0 0:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1095" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 3660000 0:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1096" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 25:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1100" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-11 0 0:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1101" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 -0:5:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1103" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 -0:0:6' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1105" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-0-5 0 0:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1106" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-1-0 0 0:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1109" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 -3 0:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1110" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 -4:0:0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1112" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS INTERVAL) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1114" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 1 6893:21:55.5635' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1115" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '1168-3 30 -0:29:32.64177' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1120" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '232-8 1 24:51:21.802313' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1121" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 -365 0:44:42.6' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1123" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '9047-9 1267704 0:3:6.436' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1125" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '4027-4 365 -23:18:38.163371' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1126" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '9313-8 0 24:5:12' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1129" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '7715-1 365 24:27:30.094' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1130" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '9782-1 -2239780 -0:14:34.0' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1132" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '686-2 365 -9513:49:28.536' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1134" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '6237-4 0 1:36:36.06191' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1135" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '6867-8 30 -1:31:31.2813' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1139" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 2623158 1:20:25.497956' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1140" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-9427-1 904818 32314:43:22.81103' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1142" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '3933-11 1 -11014:10:3.495' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1144" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '6942-5 6227 -1:11:24' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1145" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 1 1:51:15.93696' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1148" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 1 23:9:35.95292' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1149" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 0 23:17:22.390334' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1151" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 -365 -23:45:58.57' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1153" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '7512-8 -30 1:34:9.18166' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1154" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-7505-1 365 1:27:33.516485' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1159" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 2784895 0:54:14' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1160" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 -365 -0:59:25.6763' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1162" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 30 -86376:57:43.997' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1163" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '6129-11 1 23:2:37.12' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1166" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 -365 0:26:20.5' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1167" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 1677432 -0:43:40.312616' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1169" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-4015-7 0 0:58:22' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1171" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '2236-7 1 -23:12:30.287' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1172" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-6836-0 0 0:11:41' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1176" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 1 39106:14:50.793' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1177" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '-853-3 -30 24:49:2.12725' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1179" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '658-11 30 45517:32:47.82' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1180" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 30 24:57:21.077206' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1183" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 -365 24:51:47' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1184" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 365 0:33:20.2' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1186" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 3581885 -0:52:2' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1188" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '7514-7 365 1:18:19.01' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### INTERVAL: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1189" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, INTERVAL '0-0 30 24:8:17.4985' YEAR TO SECOND AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1194" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2024-01-01, 2024-02-01)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1195" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2024-01-01, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1197" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, 2024-01-01)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1199" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1200" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0001-01-01, 9999-12-31)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1203" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS RANGE<DATE>) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1204" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, 8700-04-25)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1206" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0691-03-23, 1817-02-14)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1208" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1209" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[6524-02-10, 7868-03-20)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1213" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[7522-03-19, 8037-11-05)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1214" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2038-08-19, 2171-04-02)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1216" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1218" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1900-08-27, 5988-10-02)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1219" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1083-10-09, 4147-12-24)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1222" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0554-05-16, 2681-02-22)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1223" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, 8969-04-02)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1225" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2000-11-20, 9700-11-06)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1227" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[3033-01-25, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1228" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1582-01-27, 2000-06-14)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1233" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2000-02-12, 9845-03-28)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1234" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, 5216-08-21)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1236" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[4805-04-13, 9664-07-01)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1238" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, 9623-03-23)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1239" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0098-06-12, 2024-07-11)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1242" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0594-03-02, 6288-03-23)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1243" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0001-02-05, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1245" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1970-03-10, 3005-08-01)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1247" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1969-09-25, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1248" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[6949-12-09, 9876-09-25)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1252" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, 7628-11-19)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1253" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0730-04-04, 1582-11-25)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1255" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[3787-09-21, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1257" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1911-07-15, 9629-11-05)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1258" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2024-11-16, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1261" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1118-12-28, 4277-12-26)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1262" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2125-09-21, 9999-03-17)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1264" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[0001-10-18, 9999-09-12)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1266" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[2038-11-22, 7531-08-19)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1267" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[4516-06-15, 9999-03-06)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1270" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1272" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[8041-10-04, 8853-11-06)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1273" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1970-09-15, 4915-02-20)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1275" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[UNBOUNDED, 8728-08-19)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1277" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[1270-11-10, 2000-12-05)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### RANGE<DATE>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1278" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, RANGE<DATE> '[5300-11-09, UNBOUNDED)' AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1283" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<INT64>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1284" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [0] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1286" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [1, 2, 3] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1288" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991, -9007199254740991] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1289" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991, 0, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1292" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991, 9007199254740991] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1293" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [0, 0] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1295" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-9007199254740991, -9007199254740991, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1297" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-887, 9007199254740991, 270137748922934] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1298" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [1, 1, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1302" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-1, 9007199254740991, -1, -9007199254740991, -9007199254740991, -9007199254740991, 0, -9007199254740991, 116, -9007199254740991, -9007199254740991, -7280950876911942, -6990569393465476, 9007199254740991, -1, -9007199254740991, 9007199254740991, -9007199254740991, 9007199254740991, 811, -9007199254740991, 0, 0, -2193803721759599, -1, -848, -38, 373, -1, 9007199254740991, -74, 0, 0, 720, -55, -8544109719013314, 0, 1, 591, -2228858227057304, 0, 121, 1, -1, -9007199254740991, 0, 1, 516, 540, -4252977578067795] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1303" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [0, 0, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1305" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-7367333738765636] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1307" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<INT64>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1308" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<INT64>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1311" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-9007199254740991] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1312" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991, 1, -9007199254740991, 9007199254740991, -9007199254740991, 6394414295350103, -1, -9007199254740991, 785, -1132629550707101] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1314" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-776] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1316" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991, -9007199254740991] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1317" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1322" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [0, -1, -9007199254740991, -4274015502631486, 2466256814216753, -1, -9007199254740991, 0, -130371813729759, -9007199254740991, -226, 793, 1, -9007199254740991, -2366266151481925, 9007199254740991, 665, -1, -1, 945, 0, -9007199254740991, 0, 0, 0, -9007199254740991, 9007199254740991, -9007199254740991, 9007199254740991, 650, -691, 9007199254740991, -4964388705270855, 6353552916372157, -9007199254740991, -555, -560, -9007199254740991, -6317917091492437, 9007199254740991, -9007199254740991, 0, 1, -1, 6871240003298588, -9007199254740991, 1, 3881745226229149, -9007199254740991, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1323" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [1, -159, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1325" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-5963049393542083] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1327" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-1235407986695961, -1, 537, 1, 0, -1, 1, -1, 0, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1328" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<INT64>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1331" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991, -798] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1332" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991, -5360237075339218, 592, 4718872805089758, 711, -1, 5623808991539340, 0, -1, 1, 1, -9007199254740991, -192, 1, -9007199254740991, -8327548729348896, 0, -342, 9007199254740991, -4525118219360219, -6176662302281194, -1, -9007199254740991, -233, -9007199254740991, 9007199254740991, -9007199254740991, 9007199254740991, 9007199254740991, -1, 9007199254740991, 174, 9007199254740991, 0, 9007199254740991, 2044087734920464, 9007199254740991, 0, -2795049396990302, 8944764062639119, 1, 2657119659168998, 1, 1, 1, 9007199254740991, -587, 3912487741622340, -1, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1334" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-1, 192, -8960022566959362, 3894696480167550, 9007199254740991, 0, -1, 9007199254740991, 1, -7323419735119159, -9007199254740991, -1, -1, 1, 1, -9007199254740991, 710130816133269, 5819663953449140, -4287471647013010, 94, 1, -9007199254740991, -1, 9007199254740991, 932, 442, 1, -2626386491658793, 745, -5629094984494182, 0, -9007199254740991, 0, -105976563351829, 1, 1, -1, -8426982774215861, -1, 9007199254740991, 9007199254740991, -31, -665, -1, 9007199254740991, 9007199254740991, 694, -9007199254740991, 2069464860479787, -664] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1336" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [0, -9007199254740991, -188, 1, 3395279988134010, 1, -1, 1, -1, 9007199254740991] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1337" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-1, 1, -9007199254740991, 2841649723499714, 0, 1, 0, -1, 57, -5658380327732205] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1341" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-5546806851067099, 6956879398516614, -406, 9007199254740991, 9007199254740991, 0, -1, -881, -1, -1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1342" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-9007199254740991, 0, -9007199254740991, -1, 1, 9007199254740991, 3693150676046719, 7532352615991334, -3717324571913815, 1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1344" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [1, -873, 9007199254740991, 1, -1, 7465542583611090, -623, 1, 9007199254740991, -2895253548269497] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1346" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [1, 919, 0, 585, -1, -9007199254740991, -9007199254740991, 1, 0, 642, 504, 9007199254740991, 750, 153, -1, -1, -9007199254740991, 0, 0, -1, 0, -1, -4590897635036465, 9007199254740991, 0, 9007199254740991, 9007199254740991, 9007199254740991, 0, 9007199254740991, -9007199254740991, 1, -1, 7211326543504110, 5320947719117508, 1, 0, 9007199254740991, -1, 0, -1, 1, 1754493401172161, -9007199254740991, 1, 1, 1, 740, 0, -1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1347" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [9007199254740991] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1350" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [1, -9007199254740991, 3811109312815268, -1, -9007199254740991, 9007199254740991, -1, -1, -533, -1, -9007199254740991, 0, -7379827312120769, -2902389067498242, 1, 351303865479027, -9007199254740991, -9007199254740991, -9007199254740991, -690, -1, -9007199254740991, 658, 9007199254740991, -9007199254740991, 0, 1, 1, -257, -1, 0, 491, -1, 0, 1, -9007199254740991, -9007199254740991, -1, 9007199254740991, -504, 1, 1, 1, 3119998907205629, -1, -940, 0, 9007199254740991, 630, 0] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1351" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-9007199254740991, 0, 1, 9007199254740991, -1, -9007199254740991, 600, 1, 9007199254740991, 1195295189952292] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1353" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [0, -9007199254740991, 723, -1, -9007199254740991, 0, -1, 73614824856792, 3442585360704003, 9007199254740991, 9007199254740991, 0, -4885371445941390, -335, -9007199254740991, -1, 6748672541956597, 9007199254740991, 0, -115, -1, -9007199254740991, 0, -1, -205, -642, 1, 1, 772, -9007199254740991, -9007199254740991, 1, 0, -1, 687, 0, 1, -938, -1, 9007199254740991, -1, -9007199254740991, 393, 1, 0, 9007199254740991, -336, 9007199254740991, 845, 472] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1355" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [561, 0, -117, -1, -9007199254740991, 9007199254740991, -7509430266732019, 9007199254740991, 0, -5430702550060865] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1356" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [0] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1359" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [173518440807966, 343, 9007199254740991, -2584773533188641, -9007199254740991, 762534068861895, 9007199254740991, 9007199254740991, 471, -933] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1360" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<INT64>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1362" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-684, -9007199254740991, -9007199254740991] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<INT64>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1363" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [-1] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1368" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1369" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [''] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1371" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([98])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1373" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1374" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ['', '', ''] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1377" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]), CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([128512]), CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([105, 116, 39, 115]), CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]), CODE_POINTS_TO_STRING([105, 116, 39, 115])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1378" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1380" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ['', CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]), CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([92]), CODE_POINTS_TO_STRING([92])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1382" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1383" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [''] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1387" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1388" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1390" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1392" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([120, 32, 121])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1393" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([128512]), CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([128512]), CODE_POINTS_TO_STRING([92]), CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]), CODE_POINTS_TO_STRING([233])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1396" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([97, 34, 98]), CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([252, 252, 241, 197, 233, 233, 197, 241, 252, 241, 197, 233, 233, 252, 248, 197, 223, 241, 252, 248, 197, 197, 233, 223, 223, 252, 197, 252, 252, 197, 248, 233, 248, 233, 241, 241, 233, 233, 241, 241, 197, 197, 197, 197, 223, 252, 197, 241, 233, 223, 248, 248, 233, 248, 241, 233, 241, 241, 252, 241])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1397" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([97])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1399" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([110, 117, 108, 108]), ''] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1401" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([97, 34, 98]), CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([128512]), CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([97, 34, 98]), CODE_POINTS_TO_STRING([128512])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1402" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1407" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([92]), '', CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([32, 1581, 1585, 1493, 1493]), CODE_POINTS_TO_STRING([97, 34, 98]), CODE_POINTS_TO_STRING([97, 34, 98]), CODE_POINTS_TO_STRING([105, 116, 39, 115]), CODE_POINTS_TO_STRING([105, 116, 39, 115])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1408" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1410" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([62, 1513, 1055, 252, 95, 1090, 57, 57]), CODE_POINTS_TO_STRING([128512]), CODE_POINTS_TO_STRING([128512]), CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([92]), CODE_POINTS_TO_STRING([110, 117, 108, 108])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1412" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([128512])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1413" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([128512]), CODE_POINTS_TO_STRING([160, 98, 1088]), CODE_POINTS_TO_STRING([128512])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1416" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([92]), '', CODE_POINTS_TO_STRING([105, 116, 39, 115])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1417" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([233]), CODE_POINTS_TO_STRING([110, 117, 108, 108])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1419" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([233]), CODE_POINTS_TO_STRING([128512])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1421" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([105, 116, 39, 115]), CODE_POINTS_TO_STRING([92]), CODE_POINTS_TO_STRING([13, 241, 128105, 1605, 8205, 127482, 1581, 128105, 49, 160, 47, 7, 252, 47, 10, 128105, 32, 223, 47, 1581]), CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([233]), CODE_POINTS_TO_STRING([97, 34, 98])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1422" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([97, 34, 98]), CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([96, 1576])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1426" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1427" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([110, 117, 108, 108])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1429" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ['', CODE_POINTS_TO_STRING([97])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1431" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([105, 116, 39, 115]), CODE_POINTS_TO_STRING([92]), CODE_POINTS_TO_STRING([97, 34, 98])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1432" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1435" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1436" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([105, 116, 39, 115]), CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]), CODE_POINTS_TO_STRING([97]), CODE_POINTS_TO_STRING([97, 34, 98]), CODE_POINTS_TO_STRING([92]), CODE_POINTS_TO_STRING([26085, 26412]), CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([105, 116, 39, 115])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1438" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1440" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([120, 32, 121]), CODE_POINTS_TO_STRING([97, 34, 98])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1441" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([105, 116, 39, 115])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1444" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1445" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]), CODE_POINTS_TO_STRING([120, 32, 121])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1447" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([105, 116, 39, 115])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1449" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRING>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRING>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1450" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [CODE_POINTS_TO_STRING([110, 117, 108, 108]), CODE_POINTS_TO_STRING([97])] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1455" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS a, '' AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1456" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS a, CODE_POINTS_TO_STRING([120]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1458" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1460" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS STRUCT<a INT64, b STRING, c BOOL>) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1461" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1464" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([233]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1465" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1467" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1469" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS a, '' AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1470" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-420 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1474" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1475" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1477" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(2773663430481991 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1479" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(542 AS a, CODE_POINTS_TO_STRING([128512]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1480" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1483" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(76 AS a, CODE_POINTS_TO_STRING([241, 98, 65279, 20013, 8203, 127881, 45, 1513]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1484" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-3707614304440538 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1486" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS a, CODE_POINTS_TO_STRING([97]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1488" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, '' AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1489" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-612 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1494" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1495" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1497" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1499" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-296 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1500" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS a, '' AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1503" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1504" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-21 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1506" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1508" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, '' AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1509" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-5215371208023417 AS a, CODE_POINTS_TO_STRING([92]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1513" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS a, CODE_POINTS_TO_STRING([233]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1514" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1516" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1518" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(7231853329193735 AS a, CODE_POINTS_TO_STRING([233]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1519" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-295 AS a, CODE_POINTS_TO_STRING([233]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1522" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([233]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1523" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS a, CODE_POINTS_TO_STRING([92]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1525" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS a, '' AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1527" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1528" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([1500, 32, 1501]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1531" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS a, CODE_POINTS_TO_STRING([128512]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1532" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1534" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(7997568008252276 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1535" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1540" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1541" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(1 AS a, CODE_POINTS_TO_STRING([120]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1543" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(1 AS a, CODE_POINTS_TO_STRING([120]) AS b, TRUE AS c), STRUCT(2 AS a, CODE_POINTS_TO_STRING([121]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1545" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1546" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-778 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c), STRUCT(1 AS a, CODE_POINTS_TO_STRING([65279, 48, 127881, 769, 1605, 93, 125, 1110]) AS b, TRUE AS c), STRUCT(1 AS a, CODE_POINTS_TO_STRING([97]) AS b, FALSE AS c), STRUCT(1 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c), STRUCT(588 AS a, CODE_POINTS_TO_STRING([97]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1549" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(787 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1550" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-1 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c), STRUCT(-1 AS a, CODE_POINTS_TO_STRING([233]) AS b, FALSE AS c), STRUCT(0 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c), STRUCT(9007199254740991 AS a, '' AS b, FALSE AS c), STRUCT(1 AS a, '' AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1552" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-729 AS a, CODE_POINTS_TO_STRING([128512]) AS b, TRUE AS c), STRUCT(-1 AS a, CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1554" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1555" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(1 AS a, CODE_POINTS_TO_STRING([233]) AS b, TRUE AS c), STRUCT(3049104808252577 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1559" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(1 AS a, '' AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1560" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(1 AS a, CODE_POINTS_TO_STRING([128512]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1562" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1564" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-115 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, TRUE AS c), STRUCT(720 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c), STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, FALSE AS c), STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, FALSE AS c), STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1565" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1568" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(3260830875629110 AS a, CODE_POINTS_TO_STRING([128512]) AS b, FALSE AS c), STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1569" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1571" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(0 AS a, '' AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1573" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(0 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1574" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([233]) AS b, TRUE AS c), STRUCT(-1 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, FALSE AS c), STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([128512]) AS b, FALSE AS c), STRUCT(1 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c), STRUCT(7076109922088270 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1579" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1580" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1582" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1584" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-1 AS a, CODE_POINTS_TO_STRING([97]) AS b, FALSE AS c), STRUCT(-252 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1585" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(0 AS a, CODE_POINTS_TO_STRING([92]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1588" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-1 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c), STRUCT(-1 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1589" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-601293386518773 AS a, '' AS b, TRUE AS c), STRUCT(0 AS a, CODE_POINTS_TO_STRING([128512]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1591" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1593" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1594" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-389 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, TRUE AS c), STRUCT(0 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1598" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(1 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1599" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1601" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(2015316473116036 AS a, CODE_POINTS_TO_STRING([97]) AS b, FALSE AS c), STRUCT(0 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, FALSE AS c), STRUCT(1 AS a, CODE_POINTS_TO_STRING([92]) AS b, TRUE AS c), STRUCT(889 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c), STRUCT(1 AS a, CODE_POINTS_TO_STRING([32, 32, 32]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1603" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(1 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1604" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-1 AS a, CODE_POINTS_TO_STRING([7, 27, 1, 7, 27, 1, 27, 127, 1, 7, 1, 1, 127, 27, 7, 1, 127, 127, 7, 127]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1607" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1608" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1610" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(9007199254740991 AS a, '' AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1612" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1613" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1615" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(-1 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, FALSE AS c), STRUCT(1 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c), STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, TRUE AS c), STRUCT(138 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, FALSE AS c), STRUCT(0 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, FALSE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1617" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ARRAY<STRUCT<a INT64, b STRING, c BOOL>>[] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### ARRAY<STRUCT>: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1618" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, [STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c), STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, TRUE AS c), STRUCT(-1 AS a, CODE_POINTS_TO_STRING([9, 32, 47, 1585, 197]) AS b, TRUE AS c), STRUCT(0 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c), STRUCT(-6115219331031398 AS a, '' AS b, TRUE AS c)] AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1623" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS outer_id, STRUCT(0 AS a, '' AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1624" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(2 AS a, CODE_POINTS_TO_STRING([120]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1626" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS STRUCT<outer_id INT64, inner_field STRUCT<a INT64, b STRING, c BOOL>>) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1628" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS outer_id, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1629" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS outer_id, STRUCT(4850046321756264 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1632" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS outer_id, STRUCT(9007199254740991 AS a, '' AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1633" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([97]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1635" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-9007199254740991 AS outer_id, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1637" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(844 AS outer_id, STRUCT(0 AS a, '' AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1638" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(0 AS a, CODE_POINTS_TO_STRING([128512]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1642" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(2704233895204127 AS outer_id, STRUCT(1 AS a, '' AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1643" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS outer_id, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1645" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS outer_id, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1647" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS outer_id, STRUCT(0 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1648" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS outer_id, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1651" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(354 AS outer_id, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1652" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-9007199254740991 AS outer_id, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([233]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1654" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(1 AS a, CODE_POINTS_TO_STRING([128512]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1656" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([88, 127881, 1500, 1, 1575, 248, 197, 252, 92, 65279, 42, 125, 1500, 89, 47, 32, 45, 97, 8205, 35486]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1657" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(-155769035888305 AS a, CODE_POINTS_TO_STRING([128512]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1662" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([233]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1663" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(358 AS outer_id, STRUCT(0 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1665" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS outer_id, STRUCT(0 AS a, '' AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1667" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-9007199254740991 AS outer_id, STRUCT(1 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1668" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS outer_id, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([120, 32, 121]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1671" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-9007199254740991 AS outer_id, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([92]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1672" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(-726 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1674" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(404 AS outer_id, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([26085, 26412]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1676" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS outer_id, STRUCT(0 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1677" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-1 AS outer_id, STRUCT(0 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1681" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(865 AS outer_id, STRUCT(-236 AS a, CODE_POINTS_TO_STRING([233]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1682" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(0 AS outer_id, STRUCT(-1 AS a, CODE_POINTS_TO_STRING([233]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1684" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(1 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1686" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(8453653045718903 AS outer_id, STRUCT(1 AS a, CODE_POINTS_TO_STRING([97]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1687" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS outer_id, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([97, 34, 98]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1690" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(6882455695166998 AS outer_id, STRUCT(1 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1691" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(855 AS outer_id, STRUCT(0 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1693" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS outer_id, STRUCT(882 AS a, CODE_POINTS_TO_STRING([105, 116, 39, 115]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1695" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(-2242124488173861 AS outer_id, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([92]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1696" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS outer_id, STRUCT(-9007199254740991 AS a, CODE_POINTS_TO_STRING([128512]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1698" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS outer_id, STRUCT(878 AS a, CODE_POINTS_TO_STRING([110, 117, 108, 108]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1700" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(1 AS outer_id, STRUCT(440 AS a, CODE_POINTS_TO_STRING([97]) AS b, TRUE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### STRUCT in STRUCT: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1701" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, STRUCT(9007199254740991 AS outer_id, STRUCT(9007199254740991 AS a, CODE_POINTS_TO_STRING([108, 105, 110, 101, 10, 98, 114, 101, 97, 107]) AS b, FALSE AS c) AS inner_field) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1706" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1707" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1709" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"a": 1}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1711" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"a": {"b": [1, 2, {"c": null}]}}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1712" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[1, "a", true, null]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1715" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('"text"') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1716" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('1') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1718" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('1.5') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1720" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('true') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1721" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('null') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1725" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS JSON) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1726" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('-5') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1728" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"long name": [1.5, 772775], "b": [null, -433379]}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1730" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1731" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('1') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1734" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('0') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1735" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('""') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1737" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1739" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"long name": {"key": 0}}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1740" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('["text", {"key": 1}]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1745" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1746" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"long name": [1, true, 1]}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1748" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1750" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('-857066') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1751" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[1, 0, {"a": "text", "key": true}]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1754" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"x1": [false, null], "a": [null], "long name": {"b": false}}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1755" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"a": [], "key": {}, "b": true}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1757" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"x1": -439007}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1759" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('false') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1760" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('-5') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1764" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[false, {"b": "text", "key": null}]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1765" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1767" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"x1": [true, "", "text"], "a": 1.5, "key": [-5]}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1769" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"x1": {}}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1770" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('0') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1773" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"key": [1.5, -847581, 527707]}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1774" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{"long name": null}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1776" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('0') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1778" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[[], true]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1779" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('916788') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1783" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[[]]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1784" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('1.5') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1786" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('"text"') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1788" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[[], [], null]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1789" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1792" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('{}') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1794" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[false, 0]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1795" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[-5]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1797" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('[{"a": ""}]') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1799" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('56733') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### JSON: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1800" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, PARSE_JSON('true') AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1805" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(1, 2) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1806" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(0, 0) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1808" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-122.4194, 37.7749) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1810" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(180, 0) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1811" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(0, 90) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1814" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(1e-06, -1e-06) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1815" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, CAST(NULL AS GEOGRAPHY) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1817" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-16.202009, 86.300395) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1819" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-110.5209, 67.389012) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1820" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(59.03, -33.54) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1824" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(136.121652, 0.0) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1825" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-149.751, 79.034478) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1827" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-75.0, 36.814) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1829" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-26.52, -4.252) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1830" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-2.0, -1.69674) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1833" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-153.47, 81.9) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1834" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-87.246458, 72.976) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1836" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-88.31368, 54.239) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1838" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(98.74, -39.655599) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1839" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-3.1772, 48.54) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1844" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(84.94, -25.71446) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1845" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(166.88563, -3.0) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1847" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(89.54483, -32.02253) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1849" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(52.0, -54.35071) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1850" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(73.14, 23.7348) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1853" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-39.91472, 25.711796) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1854" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-135.78228, 2.0101) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1856" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(54.21907, -51.3) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1858" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-64.0, -80.1) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1859" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(56.5, -57.81) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1863" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-169.410726, 65.1) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1864" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(82.21, 30.7) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1866" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-178.74, -73.2582) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1868" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(149.91, 36.0) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1869" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-14.11445, -11.036) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1872" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-143.0, 61.09109) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1873" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-171.1322, -35.9) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1875" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(42.32, 79.44655) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1877" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(92.71, 13.25) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1878" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-6.2184, -32.9961) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1881" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-154.6, 84.637) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1883" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(86.839, 12.85) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1884" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-169.5662, -23.416) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1887" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(96.6, 55.989) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1888" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(51.5215, 6.6627) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1890" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-107.6955, -88.29) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

### GEOGRAPHY: tool error: error processing GCP request: failed to insert dry run job: googleapi: Error 400: Table "tf_92495_1891" must be qualified with a dataset (e.g. dataset.table)., invalid

1 value(s). Example:

```sql
CREATE TABLE tf_repro AS SELECT 0 AS i, ST_GEOGPOINT(-96.245276, -68.119) AS v;
SELECT v FROM tf_repro;
DROP TABLE tf_repro;
```

