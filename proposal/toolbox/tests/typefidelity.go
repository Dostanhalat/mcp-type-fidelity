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

package tests

import (
	"fmt"
	"net/http"
	"testing"
)

// TypeFidelityCase is one value sent through a source's execute-sql tool.
type TypeFidelityCase struct {
	Name string
	// SQL is an expression that produces the value.
	SQL string
	// Judge is an expression over the column v that produces the database's
	// own text for the value. Empty means the suite's default.
	Judge string
	Kind  FidelityKind
	// Known links the issue that tracks a failure the maintainers already
	// know about. The case is skipped while it fails and reported as soon as
	// it passes, so the table cannot go stale.
	Known string
}

// RunTypeFidelityTest checks that the execute-sql tool returns each value
// without losing anything. Every case runs
//
//	SELECT v, <judge> AS j FROM (SELECT <sql> AS v) AS t
//
// so the same row holds the value after the source's conversion (v) and the
// database's own text for it (j). The database is the judge: no expected
// output is written down in the test.
func RunTypeFidelityTest(t *testing.T, toolName, defaultJudge string, cases []TypeFidelityCase) {
	for _, tc := range cases {
		t.Run(tc.Name, func(t *testing.T) {
			judge := tc.Judge
			if judge == "" {
				judge = defaultJudge
			}
			stmt := fmt.Sprintf("SELECT v, %s AS j FROM (SELECT %s AS v) AS t", judge, tc.SQL)

			verdict, reason, got := runTypeFidelityCase(t, toolName, stmt, tc.Kind)
			switch {
			case verdict == FidelityFail && tc.Known != "":
				t.Skipf("known failure (%s): %s\n  %s\n  got %s", tc.Known, reason, stmt, got)
			case verdict == FidelityFail:
				t.Errorf("%s\n  %s\n  got %s", reason, stmt, got)
			case tc.Known != "":
				t.Errorf("this case passes now: remove its Known link (%s)", tc.Known)
			case verdict == FidelityNote:
				t.Logf("note: %s\n  got %s", reason, got)
			}
		})
	}
}

// runTypeFidelityCase returns the verdict, the reason and a printable form
// of what the tool returned.
func runTypeFidelityCase(t *testing.T, toolName, stmt string, kind FidelityKind) (FidelityVerdict, string, string) {
	t.Helper()
	statusCode, mcpResp, err := InvokeMCPTool(t, toolName, map[string]any{"sql": stmt}, nil)
	if err != nil {
		return FidelityFail, "tool call failed", err.Error()
	}
	if statusCode != http.StatusOK {
		return FidelityFail, "tool call failed", fmt.Sprintf("status %d", statusCode)
	}
	if mcpResp.Error != nil {
		return FidelityFail, "tool call failed", mcpResp.Error.Message
	}
	text := ""
	for _, content := range mcpResp.Result.Content {
		if content.Type == "text" {
			text += content.Text
		}
	}
	if mcpResp.Result.IsError {
		return FidelityFail, "tool returned an error for a valid query", text
	}

	parsed, err := DecodeFidelityJSON(text)
	if err != nil {
		return FidelityFail, "result is not valid JSON", text
	}
	row, ok := parsed.(map[string]any)
	if !ok {
		return FidelityFail, "result is not a single row", text
	}
	v, found := row["v"]
	if !found {
		return FidelityFail, "result has no column v", text
	}
	got := fmt.Sprintf("%v", v)
	if kind == FidelityNull {
		verdict, reason := CheckFidelity(kind, v, "")
		return verdict, reason, got
	}
	j, ok := row["j"].(string)
	if !ok {
		t.Fatalf("the judge column is not text, fix the case's Judge expression: %s", text)
	}
	verdict, reason := CheckFidelity(kind, v, j)
	return verdict, reason, got + "   (database says " + j + ")"
}
