// Copyright 2026 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

package postgres

import (
	"context"
	"regexp"
	"testing"
	"time"

	"github.com/googleapis/mcp-toolbox/internal/testutils"
	"github.com/googleapis/mcp-toolbox/tests"
)

const (
	issue4466 = "https://github.com/googleapis/mcp-toolbox/issues/4466"
	issue4615 = "https://github.com/googleapis/mcp-toolbox/issues/4615"
	issue4625 = "https://github.com/googleapis/mcp-toolbox/issues/4625"
	issue4637 = "https://github.com/googleapis/mcp-toolbox/issues/4637"
	issue4715 = "https://github.com/googleapis/mcp-toolbox/issues/4715"
	issue4738 = "https://github.com/googleapis/mcp-toolbox/issues/4738"
	// notFiled marks failures this suite found that have no issue yet.
	notFiled = "no issue filed yet"

	// Judges that are not a plain cast to text.
	judgeJSON   = "to_json(v)::text"
	judgeBase64 = `translate(encode(v, 'base64'), E'\n', '')`
	judgeMoment = `CASE WHEN isfinite(v) THEN to_char(v AT TIME ZONE 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS.US"Z"') ELSE v::text END`
	// to_json keeps an inet host free of the /32 that a cast to text adds.
	judgeInet = "to_json(v) #>> '{}'"
)

var postgresTypeFidelityCases = []tests.TypeFidelityCase{
	{Name: "smallint", SQL: "32767::smallint", Kind: tests.FidelityInteger},
	{Name: "integer", SQL: "42::integer", Kind: tests.FidelityInteger},
	{Name: "bigint", SQL: "42::bigint", Kind: tests.FidelityInteger},
	{Name: "bigint above 2^53", SQL: "9007199254740993::bigint", Kind: tests.FidelityInteger},
	{Name: "bigint minimum", SQL: "'-9223372036854775808'::bigint", Kind: tests.FidelityInteger},
	{Name: "real", SQL: "'0.1'::real", Kind: tests.FidelityFloat32},
	{Name: "double precision", SQL: "1.5::double precision", Kind: tests.FidelityFloat64},
	{Name: "double precision NaN", SQL: "'NaN'::double precision", Kind: tests.FidelityFloat64, Known: issue4466},
	{Name: "double precision Infinity", SQL: "'Infinity'::double precision", Kind: tests.FidelityFloat64, Known: issue4466},
	{Name: "numeric", SQL: "'12345678901234567890123456789.123456789'::numeric", Kind: tests.FidelityDecimal},
	{Name: "numeric keeps its scale", SQL: "'1.10'::numeric(10,2)", Kind: tests.FidelityDecimal},
	{Name: "numeric NaN", SQL: "'NaN'::numeric", Kind: tests.FidelityDecimal},
	{Name: "boolean", SQL: "TRUE", Kind: tests.FidelityBool},
	{Name: "bytea", SQL: `'\x00ff'::bytea`, Judge: judgeBase64, Kind: tests.FidelityBytes},
	{Name: "date", SQL: "'2024-01-01'::date", Kind: tests.FidelityDate},
	{Name: "date infinity", SQL: "'infinity'::date", Kind: tests.FidelityDate, Known: notFiled},
	{Name: "time", SQL: "'12:34:56.123456'::time", Kind: tests.FidelityTime, Known: issue4625},
	{Name: "time with time zone", SQL: "'12:34:56+05:30'::timetz", Kind: tests.FidelityText},
	{Name: "timestamp", SQL: "'2024-01-01 12:34:56'::timestamp", Kind: tests.FidelityTimestamp},
	{Name: "timestamptz", SQL: "'2024-01-01 12:00:00+00'::timestamptz", Judge: judgeMoment, Kind: tests.FidelityMoment},
	{Name: "timestamptz infinity", SQL: "'infinity'::timestamptz", Judge: judgeMoment, Kind: tests.FidelityMoment, Known: notFiled},
	{Name: "interval", SQL: "'1 year 2 mons 3 days 04:05:06'::interval", Kind: tests.FidelityText, Known: issue4615},
	{Name: "interval negative fraction", SQL: "'-00:00:00.5'::interval", Kind: tests.FidelityText, Known: issue4615},
	{Name: "uuid", SQL: "'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11'::uuid", Kind: tests.FidelityText},
	{Name: "json", SQL: `'{"a": 1}'::json`, Kind: tests.FidelityJSON},
	{Name: "jsonb", SQL: `'{"a": [1, "x", null]}'::jsonb`, Kind: tests.FidelityJSON},
	{Name: "jsonb number above 2^53", SQL: `'{"n": 9007199254740993}'::jsonb`, Kind: tests.FidelityJSON, Known: notFiled},
	{Name: "integer array", SQL: "ARRAY[1, 2, 3]", Judge: judgeJSON, Kind: tests.FidelityJSON},
	{Name: "integer array empty", SQL: "'{}'::integer[]", Judge: judgeJSON, Kind: tests.FidelityJSON},
	{Name: "integer array with a NULL inside", SQL: "ARRAY[1, NULL, 3]", Judge: judgeJSON, Kind: tests.FidelityJSON},
	{Name: "text array", SQL: "ARRAY['a', 'b,c', NULL]::text[]", Judge: judgeJSON, Kind: tests.FidelityJSON},
	{Name: "integer array with two dimensions", SQL: "ARRAY[[1, 2], [3, 4]]", Judge: judgeJSON, Kind: tests.FidelityJSON, Known: notFiled},
	{Name: "int4range", SQL: "'[1,5)'::int4range", Kind: tests.FidelityText, Known: issue4715},
	{Name: "daterange", SQL: "'[2024-01-01,)'::daterange", Kind: tests.FidelityText, Known: issue4715},
	{Name: "inet", SQL: "'192.168.1.1'::inet", Judge: judgeInet, Kind: tests.FidelityText},
	{Name: "cidr", SQL: "'192.168.1.0/24'::cidr", Kind: tests.FidelityText},
	{Name: "macaddr", SQL: "'08:00:2b:01:02:03'::macaddr", Kind: tests.FidelityText, Known: issue4637},
	{Name: "bit varying", SQL: "B'10101'::bit varying", Kind: tests.FidelityText, Known: issue4738},
	{Name: "point", SQL: "point(1.5, 2)", Kind: tests.FidelityText},
	{Name: "NULL integer", SQL: "NULL::integer", Kind: tests.FidelityNull},
	{Name: "NULL text", SQL: "NULL::text", Kind: tests.FidelityNull},
	{Name: "NULL timestamptz", SQL: "NULL::timestamptz", Kind: tests.FidelityNull},
	{Name: "NULL array", SQL: "NULL::integer[]", Kind: tests.FidelityNull},
	{Name: "NULL jsonb", SQL: "NULL::jsonb", Kind: tests.FidelityNull},
}

func TestPostgresTypeFidelity(t *testing.T) {
	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Minute)
	defer cancel()

	PostgresHost, PostgresPort, containerCleanup := setupPostgresTestContainer(ctx, t)
	t.Cleanup(containerCleanup)

	runPostgresTypeFidelity(ctx, t, PostgresHost, PostgresPort)
}

// runPostgresTypeFidelity starts a server with one execute-sql tool on the
// given Postgres and runs the shared suite against it.
func runPostgresTypeFidelity(ctx context.Context, t *testing.T, host, port string) {
	t.Helper()
	sourceConfig := getPostgresVars(t, host, port)

	toolsFile := map[string]any{
		"sources": map[string]any{
			"my-instance": sourceConfig,
		},
		"tools": map[string]any{
			"my-exec-sql-tool": map[string]any{
				"type":        "postgres-execute-sql",
				"source":      "my-instance",
				"description": "Tool to execute sql",
			},
		},
	}

	cmd, cleanup, err := tests.StartCmd(ctx, toolsFile)
	if err != nil {
		t.Fatalf("command initialization returned an error: %s", err)
	}
	t.Cleanup(cleanup)

	waitCtx, waitCancel := context.WithTimeout(ctx, 10*time.Second)
	defer waitCancel()
	out, err := testutils.WaitForString(waitCtx, regexp.MustCompile(`Server ready to serve`), cmd.Out)
	if err != nil {
		t.Logf("toolbox command logs: \n%s", out)
		t.Fatalf("toolbox didn't start successfully: %s", err)
	}

	tests.RunTypeFidelityTest(t, "my-exec-sql-tool", "v::text", postgresTypeFidelityCases)
}
