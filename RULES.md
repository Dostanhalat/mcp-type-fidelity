# What counts as a faithful value

An MCP database server reads a value from a database and hands an agent JSON. This page says when that JSON is right. Every check in this tool follows these rules. `tests/test_rules.py` runs at least one example for every rule below, so the page and the code can't drift apart.

## The judge is the database

Every test query returns the same value twice in one row. Column `v` goes through the server's normal conversion. Column `j` is the database's own text for that value (`CAST(... AS STRING)`, `::text`, `TO_JSON_STRING` and so on). So the reference for every value is what the database itself says it is.

## Two questions decide every mark

**1. Can a client get the stored value back from the JSON alone?** If not, the mark is **fail**. There are four ways to fail:

| Way to fail | What it means | Example |
|---|---|---|
| Changed | A digit, a sign or a moment is different | `9007199254740993` comes back as `9007199254740992` |
| Merged | Two values the database treats as different come back looking the same | the text `'123'` comes back as the number `123`, NaN comes back as `null`, a 2 by 2 array comes back as a flat list of 4 |
| Leaked | The value arrives in a form only the server's source code explains: the layout of a struct in the server's language, or the driver's raw bytes | `{"Microseconds": 45296123456, "Valid": true}` for a time of day |
| Not JSON | The reply can't be parsed as JSON | a bare `NaN` token |

**2. Is it in the expected form for its kind?** If yes, the mark is **pass**. If the value is all there but the form is different, the mark is **note**.

A fail has to be something a maintainer would call a bug. Anything that depends on the client or on taste is a note. Notes are listed in every report, but they are never counted as failures.

A fourth mark, **error**, means the tool call failed or returned nothing readable. `dev/*_direct.py` runs the same queries straight against the database, so a query that works there and errors through the server is a finding about the server.

## Expected forms

JSON has no native form for most database types. Where it has none, the expected form comes from a published convention:

| Kind | Expected form | Why this form |
|---|---|---|
| Integers | JSON number, or a string of the same digits | [RFC 8259 section 6](https://www.rfc-editor.org/rfc/rfc8259#section-6): only integers from -(2^53 - 1) to 2^53 - 1 read the same in every JSON parser. [ProtoJSON](https://protobuf.dev/programming-guides/json/) writes 64-bit integers as strings for this reason |
| NaN and Infinity | the strings `"NaN"`, `"Infinity"`, `"-Infinity"` | RFC 8259 does not allow them as numbers. ProtoJSON uses these three strings |
| Decimals | string with every digit | A double carries 15 significant digits. A JSON number also drops the scale (`1.10` reads back as `1.1`) |
| Bytes | standard base64 with padding | [RFC 4648 section 4](https://www.rfc-editor.org/rfc/rfc4648#section-4), the form ProtoJSON writes |
| Moments (a timestamp with a zone) | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) in UTC, ending in `Z` | The form ProtoJSON writes for `Timestamp` |
| Booleans, strings, arrays, objects, NULL | JSON's own type | JSON has one |
| Everything else (dates, times, intervals, ranges, UUIDs, network addresses, geography) | the database's own text | No convention exists. The database's text is the one form the database itself reads back |

## The rules

| | Kind | Pass | Note | Fail |
|---|---|---|---|---|
| **R1** | Integers | The exact digits as a number inside the RFC 8259 range, or as a string at any size | An exact number outside that range (parsers built on doubles round it). Exponent form | Digits changed. Base64 of the digits |
| **R2** | Floats | A number that reads back to the same double (the same 32-bit float for a 32-bit column) | Sent as a string. `-0` came back as `0`. A 32-bit float widened to 64 bits (`0.1` as `0.10000000149011612`) | Reads back to a different value |
| **R3** | NaN and Infinity | `"NaN"`, `"Infinity"`, `"-Infinity"` | | A bare token. `null`. Anything else |
| **R4** | Decimals | A string with the database's exact text | A string with other padding. An exact JSON number of any length | Digits lost. A struct |
| **R5** | Booleans | `true` or `false`. `1` or `0` in SQLite and MySQL, which store nothing else | `1`, `0`, `"true"` or `"false"` in a database that has a real boolean | Anything else |
| **R6** | Strings | The same string | | Anything else. That includes text that reads as JSON (`'123'`, `'true'`, `'null'`, `'{"a": 1}'`) coming back as a number, boolean, null or object |
| **R7** | Bytes | Standard base64 | URL-safe or unpadded base64. Postgres hex text (`\x00ff`) | Bytes sent as text. Bytes changed |
| **R8** | Dates | The database's text (`2024-01-01`, or `infinity` in Postgres) | A midnight time part attached (`2024-01-01T00:00:00Z`) | Another date. A number |
| **R9** | Times of day | The database's text | Fraction padded or trimmed | A struct. A number. Another time |
| **R10** | Date and time with no zone | The same clock time with a `T` and no zone | A space separator. A padded fraction. A `Z` added | Another clock time. A non-UTC offset added |
| **R11** | Moments | The same moment in RFC 3339 with `Z` | The same moment at another offset or as `+00:00`. In MySQL, no offset at all | The moment moved. No zone where the database's text has one |
| **R12** | Intervals | The database's text | The same interval spelled another way (padded fraction, ISO 8601) | A struct. One number. A lost minus sign. Months, days and time folded into one unit |
| **R13** | Arrays | A JSON array with the same elements and nesting. Empty is `[]`. A NULL inside stays `null` | The right array sent as a JSON string | `null` for an empty array. Nesting flattened. An element changed |
| **R14** | Structs and records | An object with its field names at every level | | A bare array (field names lost) |
| **R15** | JSON columns | The document as JSON | The document as an escaped string (needs a second parse) | The document changed, for example big numbers rounded |
| **R16** | NULL | `null` | | Anything else: `"NULL"`, `0`, `""` |
| **R17** | Types with only a text form | The database's text | An `inet` host with `/32` attached. GeoJSON for geography | A struct. Raw bytes. Base64. An array of byte values. Any other text |

Values inside arrays and structs are judged against the database's own JSON for the whole value (see Limits).

## What differs per database

- **BigQuery.** `INTERVAL` and `RANGE` have a canonical text and that text is the expected form. `GEOGRAPHY` is expected as WKT.
- **Postgres.** `date` and `timestamp` can hold `infinity` and `-infinity`, which must come back as that text. `numeric` can hold `NaN`.
- **MySQL.** `BOOLEAN` is `TINYINT(1)`, so `1` and `0` pass. `TIMESTAMP` is a moment, but MySQL prints it in the session's time zone with no offset. A server that passes that text through has changed nothing, so it gets a note. A server that stamps the same clock time as UTC has moved the moment and fails. `BIT` is expected as its bit string, with its number as a note.
- **SQLite.** There are no column types, only five storage classes. A server can't ask what a column is, so it must not guess from the value: text stays a string even when it reads as a number. Dates are plain text and must come back as the same text. A rewrite that keeps the moment is a note. One that moves it fails.

## Calls a reader may disagree with

1. **A long integer or decimal sent as an exact JSON number is a note, not a fail.** Nothing is lost on the wire and a client with an exact parser gets the right value. A client with a standard parser does not: JavaScript turns `9007199254740993` into `9007199254740992` without an error. This is the note most worth acting on. It stays a note because the server sent the right digits.
2. **A leak fails even when nothing is lost.** `{"Lower": 1, "Upper": 5, "LowerType": 105, "UpperType": 101}` holds everything the range `[1,5)` holds. It still fails, because a client has to read the server's source code to learn that 105 means an inclusive bound.
3. **`Z` on a value that has no zone is a note.** The digits are right, but the `Z` claims something the database never stored.
4. **Negative zero is a note.** `-0` and `0` are different floats, but every database here says they are equal.
5. **For types this tool can't parse, any other text fails.** UUIDs, ranges, network addresses and bit strings are compared as text. If a server returns a correct value in a spelling this tool doesn't know, that is a bug in this tool. Please open an issue.

## Rules that maintainers have already confirmed

Three of these rules match fixes that were reviewed and merged into Google's MCP Toolbox for Databases:

- R14, struct field names: [googleapis/mcp-toolbox#4628](https://github.com/googleapis/mcp-toolbox/pull/4628)
- R12, an interval as its canonical text and not a struct: [googleapis/mcp-toolbox#4630](https://github.com/googleapis/mcp-toolbox/pull/4630)
- R3, NaN and Infinity as strings: [googleapis/mcp-toolbox#4699](https://github.com/googleapis/mcp-toolbox/pull/4699)

## Limits

- The rules cover single values. They say nothing about column names, row order, row limits, error messages or schema tools.
- Inside arrays and structs the reference is the database's own JSON for the whole value, so the notes about long numbers (R1, R4) are not repeated for numbers inside them.
- The hand-written fixtures (`fixtures/*.yaml`) check one value per type against a fixed expected value. The generated tests check hundreds per type against the database. Both follow this page. Where they could differ, the generated tests are the reference.
