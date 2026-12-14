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
	"strings"
	"testing"
)

// The answers below are what the Postgres source returned on a real run, so
// this test pins the comparison logic to observed behavior and needs no
// database.
func TestCheckFidelity(t *testing.T) {
	tcs := []struct {
		name   string
		kind   FidelityKind
		got    string // the JSON the tool returned for the value
		judge  string // the database's own text
		want   FidelityVerdict
		reason string // a word that must appear in the reason
	}{
		{"integer", FidelityInteger, `42`, "42", FidelityPass, ""},
		{"integer as a string", FidelityInteger, `"9007199254740993"`, "9007199254740993", FidelityPass, ""},
		{"integer above 2^53 as a number", FidelityInteger, `9007199254740993`, "9007199254740993", FidelityNote, "RFC 8259"},
		{"integer rounded", FidelityInteger, `9007199254740992`, "9007199254740993", FidelityFail, "digits lost"},
		{"real", FidelityFloat32, `0.1`, "0.1", FidelityPass, ""},
		{"real widened", FidelityFloat32, `0.10000000149011612`, "0.1", FidelityNote, "widened"},
		{"double", FidelityFloat64, `1.5`, "1.5", FidelityPass, ""},
		{"NaN as a string", FidelityFloat64, `"NaN"`, "NaN", FidelityPass, ""},
		{"NaN as null", FidelityFloat64, `null`, "NaN", FidelityFail, "null"},
		{"numeric as a string", FidelityDecimal, `"1.10"`, "1.10", FidelityPass, ""},
		{"numeric as a long number", FidelityDecimal, `12345678901234567890123456789.123456789`, "12345678901234567890123456789.123456789", FidelityNote, "JSON number"},
		{"numeric rounded", FidelityDecimal, `12345678901234567000`, "12345678901234567890", FidelityFail, "digits lost"},
		{"boolean", FidelityBool, `true`, "true", FidelityPass, ""},
		{"bytea", FidelityBytes, `"AP8="`, "AP8=", FidelityPass, ""},
		{"bytea as hex", FidelityBytes, `"\\x00ff"`, "AP8=", FidelityNote, "hex"},
		{"date", FidelityDate, `"2024-01-01"`, "2024-01-01", FidelityPass, ""},
		{"date with a time part", FidelityDate, `"2024-01-01T00:00:00Z"`, "2024-01-01", FidelityNote, "time part"},
		{"date infinity as a number", FidelityDate, `1`, "infinity", FidelityFail, "number"},
		{"time as a struct", FidelityTime, `{"Microseconds": 45296123456, "Valid": true}`, "12:34:56.123456", FidelityFail, "struct"},
		{"timetz", FidelityText, `"12:34:56+05:30"`, "12:34:56+05:30", FidelityPass, ""},
		{"timestamp marked as UTC", FidelityTimestamp, `"2024-01-01T12:34:56Z"`, "2024-01-01 12:34:56", FidelityNote, "UTC"},
		{"timestamp", FidelityTimestamp, `"2024-01-01T12:34:56"`, "2024-01-01 12:34:56", FidelityPass, ""},
		{"timestamptz", FidelityMoment, `"2024-01-01T12:00:00Z"`, "2024-01-01T12:00:00.000000Z", FidelityPass, ""},
		{"timestamptz at a local offset", FidelityMoment, `"2024-01-01T07:00:00-05:00"`, "2024-01-01T12:00:00.000000Z", FidelityNote, "not in UTC"},
		{"timestamptz before standard time", FidelityMoment, `"0000-12-31T19:03:58-04:56"`, "0001-01-01T00:00:00.000000Z", FidelityFail, "moved by -2s"},
		{"timestamptz with no zone", FidelityMoment, `"2024-01-01T12:00:00"`, "2024-01-01T12:00:00.000000Z", FidelityFail, "time zone"},
		{"interval as a struct", FidelityText, `{"Microseconds": 14706000000, "Days": 3, "Months": 14, "Valid": true}`, "1 year 2 mons 3 days 04:05:06", FidelityFail, "struct"},
		{"uuid", FidelityText, `"a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11"`, "a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11", FidelityPass, ""},
		{"range as a struct", FidelityText, `{"Lower": 1, "Upper": 5, "LowerType": 105, "UpperType": 101, "Valid": true}`, "[1,5)", FidelityFail, "struct"},
		{"inet with a mask attached", FidelityText, `"192.168.1.1/32"`, "192.168.1.1", FidelityNote, "mask"},
		{"macaddr as base64", FidelityText, `"CAArAQID"`, "08:00:2b:01:02:03", FidelityFail, "differs"},
		{"jsonb", FidelityJSON, `{"a": [1, "x", null]}`, `{"a": [1, "x", null]}`, FidelityPass, ""},
		{"jsonb number above 2^53", FidelityJSON, `{"n": 9007199254740992}`, `{"n": 9007199254740993}`, FidelityFail, "differs"},
		{"array", FidelityJSON, `[1, null, 3]`, `[1,null,3]`, FidelityPass, ""},
		{"empty array as null", FidelityJSON, `null`, `[]`, FidelityFail, "null"},
		{"two dimensional array flattened", FidelityJSON, `[1, 2, 3, 4]`, `[[1,2],[3,4]]`, FidelityFail, "differs"},
		{"record as a bare array", FidelityJSON, `[1, "x"]`, `{"a":1,"b":"x"}`, FidelityFail, "field names"},
		{"null", FidelityNull, `null`, "", FidelityPass, ""},
		{"null as a string", FidelityNull, `"NULL"`, "", FidelityFail, "NULL"},
	}
	for _, tc := range tcs {
		t.Run(tc.name, func(t *testing.T) {
			v, err := DecodeFidelityJSON(tc.got)
			if err != nil {
				t.Fatalf("bad test input %q: %s", tc.got, err)
			}
			verdict, reason := CheckFidelity(tc.kind, v, tc.judge)
			if verdict != tc.want {
				t.Fatalf("got verdict %d (%s), want %d", verdict, reason, tc.want)
			}
			if !strings.Contains(reason, tc.reason) {
				t.Fatalf("got reason %q, want it to contain %q", reason, tc.reason)
			}
		})
	}
}
