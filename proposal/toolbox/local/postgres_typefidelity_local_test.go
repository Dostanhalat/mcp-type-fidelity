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
	"os"
	"testing"
	"time"
)

// TestPostgresTypeFidelityLocal runs the same suite against a Postgres that
// is already running, for machines without Docker. It is a convenience for
// local runs and not part of the proposal.
//
//	POSTGRES_HOST=127.0.0.1 POSTGRES_PORT=5432 POSTGRES_DATABASE=postgres \
//	POSTGRES_USER=postgres POSTGRES_PASS=... \
//	go test ./tests/postgres/ -run TestPostgresTypeFidelityLocal -v
func TestPostgresTypeFidelityLocal(t *testing.T) {
	host, port := os.Getenv("POSTGRES_HOST"), os.Getenv("POSTGRES_PORT")
	if host == "" || port == "" {
		t.Skip("POSTGRES_HOST and POSTGRES_PORT are not set")
	}
	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Minute)
	defer cancel()

	runPostgresTypeFidelity(ctx, t, host, port)
}
