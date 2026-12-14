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
	"bytes"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"math"
	"math/big"
	"strconv"
	"strings"
	"time"
)

// FidelityKind says how a value a tool returned is compared with the
// database's own text for that value.
type FidelityKind int

const (
	// FidelityText is for types whose only right form is the database's own
	// text: intervals, ranges, UUIDs, network addresses, bit strings, points.
	FidelityText FidelityKind = iota
	FidelityInteger
	FidelityFloat32
	FidelityFloat64
	FidelityDecimal
	FidelityBool
	FidelityBytes
	FidelityDate
	FidelityTime
	// FidelityTimestamp is a date and time with no zone.
	FidelityTimestamp
	// FidelityMoment is a timestamp with a zone. The database's text must be
	// RFC 3339 (see the Judge field of TypeFidelityCase).
	FidelityMoment
	// FidelityJSON is for arrays, records and JSON columns. The database's
	// text must be its own JSON for the value.
	FidelityJSON
	FidelityNull
)

// FidelityVerdict is the result of one comparison.
type FidelityVerdict int

const (
	// FidelityPass: nothing lost and the value is in the expected form.
	FidelityPass FidelityVerdict = iota
	// FidelityNote: nothing lost, but the form is not the expected one.
	FidelityNote
	// FidelityFail: the stored value cannot be recovered from what came back.
	FidelityFail
)

// maxInteroperableInt is the largest integer every JSON parser reads exactly
// (RFC 8259, section 6).
var maxInteroperableInt = big.NewInt(1<<53 - 1)

// DecodeFidelityJSON parses JSON and keeps every number as the exact text
// that was sent, so a value that was rounded on the way cannot hide.
func DecodeFidelityJSON(text string) (any, error) {
	dec := json.NewDecoder(strings.NewReader(text))
	dec.UseNumber()
	var out any
	if err := dec.Decode(&out); err != nil {
		return nil, err
	}
	return out, nil
}

// CheckFidelity compares v, the value a tool returned (decoded with
// DecodeFidelityJSON), with j, the database's own text for the same value.
func CheckFidelity(kind FidelityKind, v any, j string) (FidelityVerdict, string) {
	switch kind {
	case FidelityNull:
		if v == nil {
			return FidelityPass, ""
		}
		return FidelityFail, "NULL came back as a value"
	case FidelityInteger:
		return checkInteger(v, j)
	case FidelityFloat32:
		return checkFloat(v, j, 32)
	case FidelityFloat64:
		return checkFloat(v, j, 64)
	case FidelityDecimal:
		return checkDecimal(v, j)
	case FidelityBool:
		return checkBool(v, j)
	case FidelityBytes:
		return checkBytes(v, j)
	case FidelityDate:
		return checkDate(v, j)
	case FidelityTime:
		return checkTime(v, j)
	case FidelityTimestamp:
		return checkTimestamp(v, j)
	case FidelityMoment:
		return checkMoment(v, j)
	case FidelityJSON:
		return checkJSON(v, j)
	default:
		return checkText(v, j)
	}
}

func describe(v any) string {
	switch v.(type) {
	case nil:
		return "null"
	case bool:
		return "a boolean"
	case json.Number:
		return "a number"
	case string:
		return "a string"
	case []any:
		return "an array"
	default:
		return "an object"
	}
}

// leaked names the two shapes that only the server's source code explains.
func leaked(v any) (string, bool) {
	switch x := v.(type) {
	case map[string]any:
		return "internal struct leaked instead of the database's text", true
	case []any:
		for _, item := range x {
			if _, ok := item.(json.Number); !ok {
				return "", false
			}
		}
		return "came back as an array of byte values instead of text", len(x) > 0
	}
	return "", false
}

func sameNumber(a, b string) bool {
	x, ok1 := new(big.Rat).SetString(a)
	y, ok2 := new(big.Rat).SetString(b)
	return ok1 && ok2 && x.Cmp(y) == 0
}

// trimFraction drops trailing zeros from fractional seconds:
// 12:00:00.500000 becomes 12:00:00.5 and 12:00:00.000 becomes 12:00:00.
func trimFraction(text string) string {
	var out strings.Builder
	for i := 0; i < len(text); i++ {
		if text[i] != '.' {
			out.WriteByte(text[i])
			continue
		}
		end := i + 1
		for end < len(text) && text[end] >= '0' && text[end] <= '9' {
			end++
		}
		if digits := strings.TrimRight(text[i+1:end], "0"); digits != "" {
			out.WriteString("." + digits)
		}
		i = end - 1
	}
	return out.String()
}

func checkText(v any, j string) (FidelityVerdict, string) {
	s, ok := v.(string)
	if ok && s == j {
		return FidelityPass, ""
	}
	if reason, ok := leaked(v); ok {
		return FidelityFail, reason
	}
	if !ok {
		return FidelityFail, "came back as " + describe(v)
	}
	if !strings.Contains(j, "/") && (s == j+"/32" || s == j+"/128") {
		return FidelityNote, "host address came back with its full-length mask attached"
	}
	return FidelityFail, "text differs from the database's text"
}

func checkInteger(v any, j string) (FidelityVerdict, string) {
	switch x := v.(type) {
	case string:
		if x == j {
			return FidelityPass, ""
		}
		return FidelityFail, "integer changed"
	case json.Number:
		if x.String() == j {
			if n, ok := new(big.Int).SetString(j, 10); ok && n.CmpAbs(maxInteroperableInt) > 0 {
				return FidelityNote, "exact on the wire as a number, but outside the range every JSON parser reads exactly (RFC 8259)"
			}
			return FidelityPass, ""
		}
		if sameNumber(x.String(), j) {
			return FidelityNote, "integer written in another form (exponent or decimal point)"
		}
		return FidelityFail, "integer changed (digits lost)"
	}
	return FidelityFail, "integer came back as " + describe(v)
}

func significantDigits(number string) int {
	digits := strings.TrimLeft(number, "+-")
	if i := strings.IndexAny(digits, "eE"); i >= 0 {
		digits = digits[:i]
	}
	digits = strings.Replace(digits, ".", "", 1)
	return len(strings.Trim(digits, "0"))
}

func checkFloat(v any, j string, bits int) (FidelityVerdict, string) {
	want, err := strconv.ParseFloat(j, 64)
	if err != nil {
		return FidelityFail, fmt.Sprintf("could not read the database's text %q", j)
	}
	if math.IsNaN(want) || math.IsInf(want, 0) {
		name := "NaN"
		if math.IsInf(want, 1) {
			name = "Infinity"
		} else if math.IsInf(want, -1) {
			name = "-Infinity"
		}
		if v == name {
			return FidelityPass, ""
		}
		return FidelityFail, "NaN or Infinity came back as " + describe(v)
	}
	same := func(got float64) bool {
		if bits == 32 {
			return float32(got) == float32(want)
		}
		return got == want
	}
	switch x := v.(type) {
	case json.Number:
		got, err := strconv.ParseFloat(x.String(), 64)
		if err != nil || !same(got) {
			return FidelityFail, "float changed (does not read back to the same value)"
		}
		if bits == 32 && significantDigits(x.String()) > 9 {
			return FidelityNote, "32-bit float widened to 64 bits (extra digits that were never stored)"
		}
		return FidelityPass, ""
	case string:
		if got, err := strconv.ParseFloat(x, 64); err == nil && same(got) {
			return FidelityNote, "float sent as a string"
		}
		return FidelityFail, "float changed"
	}
	return FidelityFail, "float came back as " + describe(v)
}

func checkDecimal(v any, j string) (FidelityVerdict, string) {
	if j == "NaN" {
		if v == "NaN" {
			return FidelityPass, ""
		}
		return FidelityFail, "numeric NaN came back as " + describe(v)
	}
	switch x := v.(type) {
	case string:
		if x == j {
			return FidelityPass, ""
		}
		if sameNumber(x, j) {
			return FidelityNote, "same decimal, different text (padding or exponent)"
		}
		return FidelityFail, "decimal changed (digits lost)"
	case json.Number:
		if sameNumber(x.String(), j) {
			return FidelityNote, "decimal sent as a JSON number (exact on the wire, but JSON parsers round long values)"
		}
		return FidelityFail, "decimal changed (digits lost)"
	case map[string]any:
		return FidelityFail, "internal struct leaked instead of the number"
	}
	return FidelityFail, "decimal came back as " + describe(v)
}

func checkBool(v any, j string) (FidelityVerdict, string) {
	want := j == "true" || j == "t"
	switch x := v.(type) {
	case bool:
		if x == want {
			return FidelityPass, ""
		}
		return FidelityFail, "boolean flipped"
	case json.Number:
		if (x.String() == "1") == want && (x.String() == "1" || x.String() == "0") {
			return FidelityNote, "boolean sent as 1 or 0"
		}
	case string:
		if strings.EqualFold(x, strconv.FormatBool(want)) {
			return FidelityNote, "boolean sent as a string"
		}
	}
	return FidelityFail, "boolean came back as " + describe(v)
}

// checkBytes expects j to be the standard base64 of the bytes.
func checkBytes(v any, j string) (FidelityVerdict, string) {
	s, ok := v.(string)
	if !ok {
		return FidelityFail, "bytes came back as " + describe(v)
	}
	if s == j {
		return FidelityPass, ""
	}
	want, err := base64.StdEncoding.DecodeString(j)
	if err != nil {
		return FidelityFail, fmt.Sprintf("could not read the database's base64 %q", j)
	}
	if strings.EqualFold(s, `\x`+hex.EncodeToString(want)) {
		return FidelityNote, `bytes as hex text (\x...) instead of base64`
	}
	for _, enc := range []*base64.Encoding{base64.RawStdEncoding, base64.URLEncoding, base64.RawURLEncoding} {
		if got, err := enc.DecodeString(s); err == nil && bytes.Equal(got, want) {
			return FidelityNote, "bytes in another base64 form (url-safe or unpadded)"
		}
	}
	return FidelityFail, "bytes changed"
}

func isInfinite(j string) bool {
	return j == "infinity" || j == "-infinity"
}

func checkDate(v any, j string) (FidelityVerdict, string) {
	s, ok := v.(string)
	if !ok {
		return FidelityFail, "date came back as " + describe(v)
	}
	if s == j {
		return FidelityPass, ""
	}
	if !isInfinite(j) && (strings.HasPrefix(s, j+"T") || strings.HasPrefix(s, j+" ")) {
		return FidelityNote, "date with a time part attached"
	}
	return FidelityFail, "date changed"
}

func checkTime(v any, j string) (FidelityVerdict, string) {
	s, ok := v.(string)
	if !ok {
		if reason, leak := leaked(v); leak {
			return FidelityFail, reason
		}
		return FidelityFail, "time came back as " + describe(v)
	}
	if s == j {
		return FidelityPass, ""
	}
	if trimFraction(s) == trimFraction(j) {
		return FidelityNote, "fraction padded or trimmed"
	}
	return FidelityFail, "time changed"
}

func checkTimestamp(v any, j string) (FidelityVerdict, string) {
	s, ok := v.(string)
	if !ok {
		return FidelityFail, "timestamp came back as " + describe(v)
	}
	if isInfinite(j) {
		if s == j {
			return FidelityPass, ""
		}
		return FidelityFail, "infinity timestamp came back as another text"
	}
	if s == strings.Replace(j, " ", "T", 1) {
		return FidelityPass, ""
	}
	bare := strings.TrimSuffix(strings.TrimSuffix(s, "Z"), "+00:00")
	if trimFraction(strings.Replace(bare, "T", " ", 1)) == trimFraction(j) {
		if bare != s {
			return FidelityNote, "zone-less timestamp came back marked as UTC"
		}
		return FidelityNote, "space separator or padded fraction"
	}
	return FidelityFail, "timestamp changed"
}

// checkMoment expects j in RFC 3339 and compares the moment itself, so the
// same moment shown at another offset is a note and a moved moment fails.
func checkMoment(v any, j string) (FidelityVerdict, string) {
	s, ok := v.(string)
	if !ok {
		return FidelityFail, "timestamp came back as " + describe(v)
	}
	if isInfinite(j) {
		if s == j {
			return FidelityPass, ""
		}
		return FidelityFail, "infinity timestamp came back as another text"
	}
	want, err := time.Parse(time.RFC3339Nano, j)
	if err != nil {
		return FidelityFail, fmt.Sprintf("could not read the database's text %q", j)
	}
	got, err := time.Parse(time.RFC3339Nano, s)
	if err != nil {
		return FidelityFail, "timestamp without a time zone or in an unreadable form"
	}
	if !got.Equal(want) {
		return FidelityFail, "moment moved by " + got.Sub(want).String()
	}
	if !strings.HasSuffix(s, "Z") {
		return FidelityNote, "same moment, but not in UTC with Z"
	}
	return FidelityPass, ""
}

func sameJSON(got, want any) bool {
	switch w := want.(type) {
	case json.Number:
		g, ok := got.(json.Number)
		return ok && sameNumber(g.String(), w.String())
	case map[string]any:
		g, ok := got.(map[string]any)
		if !ok || len(g) != len(w) {
			return false
		}
		for k, item := range w {
			other, ok := g[k]
			if !ok || !sameJSON(other, item) {
				return false
			}
		}
		return true
	case []any:
		g, ok := got.([]any)
		if !ok || len(g) != len(w) {
			return false
		}
		for i := range w {
			if !sameJSON(g[i], w[i]) {
				return false
			}
		}
		return true
	default:
		return got == want
	}
}

func checkJSON(v any, j string) (FidelityVerdict, string) {
	want, err := DecodeFidelityJSON(j)
	if err != nil {
		return FidelityFail, fmt.Sprintf("could not read the database's JSON %q", j)
	}
	if sameJSON(v, want) {
		return FidelityPass, ""
	}
	if s, ok := v.(string); ok {
		if inner, err := DecodeFidelityJSON(s); err == nil && sameJSON(inner, want) {
			return FidelityNote, "sent as a JSON string (needs a second parse)"
		}
		return FidelityFail, "structured value came back as a string"
	}
	_, wantList := want.([]any)
	_, wantObject := want.(map[string]any)
	_, gotList := v.([]any)
	switch {
	case v == nil && wantList:
		return FidelityFail, "array came back as null"
	case v == nil:
		return FidelityFail, "value came back as null"
	case wantObject && gotList:
		return FidelityFail, "field names lost (object came back as a bare array)"
	}
	return FidelityFail, "differs from the database's own JSON"
}
