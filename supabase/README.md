# Engineering 365 database

On 20 December 2026 the dedicated Mumbai project accepted two versioned migrations. The release registry contains Days 001 and 002 with their project names, pinned GitHub commits, dates, categories, demo links, test counts, benchmarks and independent reference results. Each has one synthetic solver run. Replaying the import twice produced two releases and two examples. We compared every field read under the anonymous database role against the source payload. Both matched.

## Access model

| Relation | Anonymous | Signed in |
|---|---|---|
| engineering365_releases | Published rows only | Same |
| engineering365_examples | Examples of published releases only | Same |
| engineering365_runs | No access | Read own rows, insert day and parameters for published releases |

The first two tables hold sanitized public material. Private runs derive ownership from the authenticated subject. Parameters must be JSON objects up to 16 KiB in their Postgres text representation. Public clients have no permission to edit release data. The demos still export locally. They collect no login or simulation data for this database.

[Policy checks](tests/access.sql) passed in a rollback-only rehearsal and again on the migrated instance. Two temporary JWT subjects exercised owner reads, peer isolation, spoof prevention, draft denial and size limits with real PostgreSQL roles. No identities or private test runs remained. The security advisor reported zero findings at check time. Two unused indexes on the empty private table were retained for ownership and foreign-key queries. Separate browser logins and HTTP API traffic remain untested. Verify actual auth sessions and owner isolation before enabling personal cloud saves.

## Reproduce and extend

1. Use the chronological migrations once on an empty dedicated Supabase project. Match the migration history before any retry. The earlier unapplied draft was renamed to match its assigned remote version. Never run the CI bootstrap on a hosted database.
2. In CI, a disposable PostgreSQL service provides a minimal auth schema and UID function using [bootstrap.sql](tests/bootstrap.sql). The workflow applies the migrations, runs policy tests and checks duplicate and conflicting imports. It needs no production credentials.
3. For each new verified release, review benchmark-results/NNN.json, benchmark-results/NNN-reference.json and supabase/examples/NNN.json. Include only public synthetic or licensed, sanitized data. The first two samples come from the bar CLI and the cargo CLI on their default cases. The latter stores the complete input and the peak and first-crossing summaries. The timing series for Day 002 is the original integrated measurement. Its separate packaging benchmark remains in benchmark-results/002-standalone.json.
4. Run python3 scripts/release_sql.py DAY with the integer day. Review the generated transaction before executing it through the authorized Supabase connection. Never paste privileged keys into the client or repository. Repeating an identical payload is safe. A mismatch aborts the transaction and requires investigation. Verify the stored fields under the anonymous role, then record the outcome in the journal.

[Supabase row security](https://supabase.com/docs/guides/database/postgres/row-level-security) · [Data API permissions](https://supabase.com/docs/guides/api/securing-your-api)

## 21 December 2026

Day 003 adds a public five-gauge study. The example identifies the pinned bridge fixture and includes the study parameters, chosen member IDs, margins, selected outage and shared reading. The same two migrations apply. An anonymous-role query returned one matching record, including the benchmark series. CI now replays all three imports and tests rejection of a conflicting Day 003 entry.

## 22 December 2026

Day 004 uses the same two migrations. Its example stores a reference to the pinned geometry, load controls, optimal and nominal plans and the shared observation. The insert-only import matched an anonymous-role read field for field. PostgreSQL confirmed row-level security on all three tables, no anonymous write grants and no anonymous read grant on private runs. CI includes all four imports and a conflicting Day 004 entry. Personal cloud saves remain disabled.

## 23 December 2026

Day 005 uses the existing migrations. The sample records the simulated input, selected designs, boundary speeds and worst support witnesses. A fresh anonymous-role read matched every field in the public release and example. Row-level security remained enabled on all three tables. The anonymous role has no private run read privileges and no table write grants. CI replays all five releases and checks a conflicting Day 005 import.

## 24 December 2026

Day 006 uses the two existing migrations. Its synthetic case records the input ramp, first contact status, peak phase and arc sets. The anonymous-role query matched all release and example fields. Row-level security remained enabled. No anonymous private reads or table write grants. CI replays all six releases and checks a conflicting Day 006 import.

## 25 December 2026

Day 007 records the synthetic chirp, five candidate summaries, baseline, settings and benchmark data. No schema change. The public-role database read matched the complete payload and the private table remained inaccessible to that role. The example uses mm, ms, Hz, degrees, kN/m, N and J as documented in the standalone solver.
