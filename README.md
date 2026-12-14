# MCP database type report

Does an MCP database server hand an AI agent the same value the database holds?

This harness sends one value of every data type through a server's SQL tool, over MCP, and checks what comes back. Each type gets one of three marks:

- **pass**: nothing lost and the shape is what a client expects
- **fail**: information lost, wrong JSON type or an internal struct leaking
- **note**: nothing lost but awkward or inconsistent

## Results

<!-- report:start -->
_No results yet._
<!-- report:end -->

## Run it

```
pip install -r requirements.txt
python -m harness.run --server toolbox-bigquery
python -m harness.report
```

`servers.yaml` says how to start each server. `fixtures/<database>.yaml` lists the types, the SQL for each and the expected output. [RULES.md](RULES.md) says what counts as correct for each kind of type and why. `rules.py` and `harness/compare*.py` hold the code for it.

## Generated tests (v1)

The table above checks one hand-picked value per type. The generated tests check hundreds, and the database itself is the judge:

```
python -m harness.generate --server toolbox-bigquery            # 40 random values per type plus edge cases
python -m harness.generate --server toolbox-bigquery --only INTERVAL TIME --n 200
python -m harness.generate --server toolbox-bigquery --dry-run  # print sample queries, run nothing
python -m tests.test_generate                                    # offline self-test, no database
```

Every value is sent twice in one query: `v` goes through the server's normal conversion and `j` is the database's own text for the same value (`CAST AS STRING`, `TO_JSON_STRING`). A compare function per type (`harness/compare.py`) checks that `v` still holds what `j` holds. Failures are shrunk to the smallest value that still fails the same way and grouped, so 40 failing values become one finding with a one-line repro. This is property-based testing with the database as the oracle.

`generators/<database>.py` holds the value generators. Output goes to `results/<date>-<server>-generated.json` and `-findings.md`.

## Add a server

Add an entry to `servers.yaml` with the command that starts it, the name of its SQL tool and which fixtures file to use. If the database is new, add `fixtures/<database>.yaml`.
