# DB-TEST-001 ? Model Constraints and Migration Tests

## Current status

**Task 017 / DB-TEST-001: DONE. W1: CLOSED.** The final owner-run eight-module W1 verification passed **198 tests in 1037.62s with zero failures**; the separate rollback-interruption regression passed **1 test**. Master Packet §9.257 is the formal disposition. Task 017's authoritative scope is narrative and has no numbered AC denominator; no percentage is inferred.

The sections below preserve the chronological development and verification record. Earlier PARTIAL/OPEN statements, pending-run instructions, and intermediate 23/179/191/195-pass results are historical and superseded by the final verification recorded near the end of this report. The W2 lineage-head extension is a separate current-head verification gate and does not reopen the completed W1 Outcome.

## Coverage added

`src/tests/test_task017_model_constraints.py` uses isolated temporary SQLite databases and verifies `PRAGMA foreign_keys=1`. Model checks cover Company required fields and Industry FK, Industry code uniqueness, nullable/unique national IDs, FinancialPeriod Gregorian date order/type/identity, ReportVersion version/current uniqueness, FinancialMetric values, MappingDecision values and confidence, NormalizedFinancialFact identity/quality, and DerivedFinancialFactInput source XOR and uniqueness behavior.

Migration checks cover empty upgrade through v8, idempotence/history uniqueness, non-empty legacy baseline recognition without business-row loss, Migration 4 rejection of multiple current ReportVersions without repair or recording v4, and failed migration not being recorded. Existing `src/tests/test_stage1_database_integrity.py` already covers v8 forecast-table removal and preservation of unrelated/input-side rows; it is included in the owner command.

## Limits and gaps

`src/core/jalali.py` implements `validate_jalali_date()` and the new test checks valid and invalid tuples. `FinancialPeriod` uses SQL `Date` columns and only checks Gregorian `end_date >= start_date`; it has no Jalali validation. No Jalali conversion or extra model contract was introduced.

SQLite treats NULL values as distinct for composite UNIQUE constraints. Duplicate `DerivedFinancialFactInput` rows with the same populated source and NULL in the other source column currently pass; the test records that behavior. SQLite cannot establish production concurrency or cross-database constraint equivalence. The legacy test exercises generic non-empty-database recognition, not every historical schema shape.

No model, schema, or migration implementation was changed. No real or owner database was opened. Tests were not run by the agent.

## Owner command

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task017_20261120 src/tests/test_task017_model_constraints.py src/tests/test_stage1_database_integrity.py
```

## Owner-reported Task 016 acceptance

Recorded separately as requested; it does not cover Task 017:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task016_20261120 src/tests/test_excel_adapter.py src/tests/test_excel_canonical_input.py src/tests/test_excel_template_matching.py src/tests/test_canonical_ingestion_admission.py
```

Owner reported **51 passed in 1.59s**. Task 016 remains PARTIAL because approved production templates, real semantic/temporal mappings, and representative real-workbook validation are missing.

## Exact changed files

- `src/tests/test_task017_model_constraints.py` (added)
- `src/tests/test_stage1_database_integrity.py` (Migration 8 input-side table assertion)
- `database/reports/DB_TEST_001_MODEL_MIGRATION_TESTS.md` (added)
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `reply.md`

## PROMPT 5 persistent template lifecycle tests — 2026-12-03

Added owner-run repository/lifecycle tests for persistent resolution, draft rejection, prior-version retirement, company/report uniqueness, clean and historical migration lineage, and preflight failure preservation. Per PROMPT 5 these tests were authored but not executed. Suggested owner commands are listed in the handoff report and use unique `--basetemp` directories.


## W1 consolidated owner verification — 2026-12-14

The owner subsequently ran a broader consolidated W1 command that includes both Task 017 test modules (test_task017_model_constraints.py and test_stage1_database_integrity.py) together with Task 013 parity, clean/historical-v9 lineage, canonical-writer and template-catalog regressions:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w1 src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py
```

**Owner-reported result: 179 passed in 3092.75s; zero failures.** This is a combined W1 regression result, not a standalone execution of the earlier Task 017-only command. The assistant did not run pytest, and the exact local commit SHA was not supplied.

The successful run supersedes the earlier 166 passed / 13 failed combined attempt after test-fixture corrections. It does not remove the following Task 017 limitations:
- FinancialPeriod stores SQL Date values and currently enforces Gregorian end-date ordering; no Jalali validation contract is defined for that legacy model.
- Full behavior across every supported legacy schema shape is not established by the selected synthetic SQLite cases.
- SQLite nullable composite UNIQUE semantics and concurrency limits remain; fixture tests do not prove production database behavior or cross-database equivalence.
- The authoritative Task 017 source in Master Packet §9.39 remains narrative and does not define a numbered AC denominator.

**Disposition:** Task 017 remains PARTIAL. W1 is CLOSED / RECONCILED, but the Wave acceptance percentage remains NOT BASELINED because the Task 017 denominator is unavailable. No new model constraint or Jalali contract is inferred from this test result.


## Consolidated coverage matrix expansion — 2026-12-17

The earlier scope notes above are superseded where they describe Jalali-period enforcement and nullable-source uniqueness as unimplemented gaps. Migration 12 installs real Jalali-date INSERT/UPDATE triggers for `canonical_financial_periods` and two partial unique indexes for the mutually exclusive nullable source columns. The Task 017 tests now exercise these guards through complete supported migration histories rather than calling the migration helper directly:

- Clean lineage: full upgrade v1–v19.
- Historical-v9 lineage: clean v1–v8, historical `codal_excel_source_metadata` v9 marker, then supported continuation through v20.
- Canonical Jalali period: valid leap-year Esfand 30; invalid non-leap Esfand 30; invalid month/day boundaries; invalid INSERT and UPDATE paths.
- Nullable source uniqueness: both source-column indexes, with duplicate attempts issued from separate database connections.
- Migration ledger: exact contiguous version sequence asserted for each lineage.

The legacy `FinancialPeriod` remains Gregorian SQL `Date`; Jalali-native identity is `CanonicalFinancialPeriod`. No Jalali semantics are retrofitted onto the legacy model. The two supported application lineages are clean SQLite and historical-v9 SQLite; no second application database or alternate production backend is in scope. SQLite uniqueness is enforced by database indexes and therefore applies across connections; this test is a multi-connection constraint test, not a throughput or stress benchmark. No live database was opened or modified.

**Latest owner evidence before this expansion:** focused Task 017 run, 19 passed in 3.57s. That result predates the new two-lineage and multi-connection assertions and is not evidence for the latest source revision.

**One consolidated owner verification after Sync:**
```powershell
pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py
```
This single run covers Task 017 and the overlapping W1 integrity/lineage suites. Record exact result and commit SHA. Do not run individual follow-up commands unless this consolidated run fails.

## Consolidated run correction — 2026-12-17

The owner executed the consolidated W1 command and reported **190 passed, 1 failed** in 1094.65s. The sole failure was `test_migration_nine_legacy_lineage_refuses_incomplete_schema`: its fixture inserted only a synthetic v9 ledger row, so the exact-prefix guard correctly rejected the history before the intended incomplete-v9-schema preflight. The fixture has been corrected to create the real clean v1–v8 prefix, append the historical v9 marker, then invoke the supported runner. This preserves the test's intended fail-closed assertion and additionally verifies v9 remains the final ledger row after refusal. Commit: `fb44b1550b2b078b6a172a82c21e62cc781fdcfa`.

After Sync, repeat the same consolidated command above once. No separate focused rerun is requested. The 190-pass result remains valid evidence for the 190 unaffected tests but is not a full-suite pass. Task017/W1 remain PARTIAL/OPEN pending the corrected consolidated result.

### Historical-v9 focused regression verification (owner-reported)

- After correcting the legacy-v9 test to assert successful recovery through migration 20, the owner ran `pytest -q src/tests/test_canonical_writer.py::test_migration_nine_legacy_lineage_recovers_from_v9_marker`.
- Result: **1 passed in 1.39s**.
- This verifies the isolated regression only. The consolidated W1 suite remains pending; no wave/task closure is implied by this focused result.
- Test correction commit: `8d7f191e0fca20a4b8472ca6e13be630548552ec`.

## Task 017 — consolidated acceptance matrix and scope boundary (2026-12-17)

The original §9.39 narrative is the Task's scope authority. To make closure auditable without inventing requirements for every table in the 42-table application schema, its stated scope is reconciled into the following evidence matrix:

| Acceptance group | Existing source evidence | Current disposition |
|---|---|---|
| Model constraints: Company/Industry required fields, FK and uniqueness; FinancialPeriod Gregorian dates/type/identity; ReportVersion version/current uniqueness; FinancialMetric enum checks; MappingDecision enum/confidence checks; NormalizedFinancialFact identity/quality; DerivedFinancialFactInput XOR and source uniqueness | src/tests/test_task017_model_constraints.py | Implemented in test source |
| Migration Runner: empty upgrade, idempotent repeat, exact ledger entries, recognized legacy-baseline row preservation, Migration 4 duplicate-current fail-closed behavior, failed migration not recorded | src/tests/test_task017_model_constraints.py and src/tests/test_canonical_writer.py | Implemented in test source |
| Supported lineage coverage | Clean v1–v20 and historical-v9 v1–v21 complete disposable fixtures; exact contiguous history assertions | Implemented in test source |
| Jalali period semantics | Direct SQL INSERT/UPDATE guards on canonical_financial_periods; leap Esfand 30 accepted, non-leap Esfand 30 and invalid month/day rejected; legacy FinancialPeriod explicitly remains Gregorian SQL Date | Implemented in test source |
| Nullable composite uniqueness | Migration 12 partial unique indexes for each nullable source column; XOR preserved; duplicate attempts from independent SQLite connections rejected | Implemented in test source |
| Owner verification | Consolidated W1 command, including both Task 017 modules and adjacent integrity/lineage suites | Pending current owner run |

### Scope boundary

- “Supported schema coverage” for this Task means the model contracts explicitly enumerated in §9.39 plus the migration/lineage behaviors above. It does not silently expand to every constraint on every unrelated application table.
- The application has one supported database engine: SQLite. A second backend or cross-database equivalence test is not a Task requirement.
- No operational database is to be opened or mutated for this Task. The configured database's state is handled by the separate read-only inventory/operational safety workstream. Production behavior is therefore not a separate live-database test criterion; database-level SQLite behavior is verified on disposable databases using the same SQLite engine and real migrations.
- SQLite uniqueness enforcement is database-level and applies across connections. The two-connection regression is the required contract proof; a performance/stress benchmark is not implied.
- No Jalali contract is added to legacy FinancialPeriod, whose SQL type is Gregorian Date. Jalali-native date identity belongs to CanonicalFinancialPeriod.

The earlier notes that Task 017 still lacked Jalali guards and nullable-source uniqueness are superseded by the migration-aware test coverage described above. The owner reported 191 passed / 0 failed on 2026-12-17. That run predates F-01's later source and lineage-test changes; the post-implementation consolidated run remains pending. No extra production-database test or separate incremental command is requested.

### Historical-v9 recovery regression — corrected test owner result

The previous test expected the clean-lineage Migration 10 preflight while supplying the historical-v9 marker. Source inspection confirmed this is not the correct behavior: the historical-v9 lineage must continue through its dedicated recovery migrations. The test was corrected to assert successful completion through v21, exact contiguous ledger history, the historical v9 marker and creation of the canonical/Market/FX tables.

- Test source commit: 8d7f191e0fca20a4b8472ca6e13be630548552ec.
- Owner ran only the corrected test: 1 passed in 1.39s.
- This is focused regression evidence, not the consolidated W1 result.
- The seven-module consolidated owner command remains in progress/pending. If it passes, no further Task 017 test command is required.
- No operational database, backup, restore or migration was accessed or executed.


### Owner consolidated verification — 2026-12-17

The owner supplied the complete seven-module W1 command result:

- **191 passed, 0 failed** (191 passed in 22842.40s).
- This verifies the Task 017 acceptance matrix on the source revision that was present during that run.
- Subsequent F-01 implementation added clean v20 / historical-v9 v21 and updated lineage test expectations. The 191-pass result does not verify those later source changes; one consolidated post-implementation owner run remains required for W1/Task013 integration.
- No operational database was opened or changed.


### Post-F-01 consolidated run — owner result and common failure (2026-12-17)

The owner ran the full eight-module command after syncing the F-01 retrofit changes and reported **195 passed, 3 failed** (`198` collected). All three failures were in `test_migration_2_foreign_key_retrofit.py` and shared one root cause: `has_sequence` was read while collecting table snapshots before its declaration later in the helper, raising `UnboundLocalError`. The failures occurred in the preservation/actions test, unresolvable-view preflight test, and interruption/ledger rollback test. This is a common implementation-order defect, not three separate behavioral failures.

Correction committed to `src/migrations/runner.py`: determine whether `sqlite_sequence` exists before collecting snapshots. The corrected source has not yet been owner-tested. Task017's prior 191-pass result remains valid for its earlier source revision; the latest post-retrofit run is not yet a pass.


### Follow-up owner test after `has_sequence` fix — 2026-12-17

The owner reran the preservation/actions test. The prior `UnboundLocalError` is resolved; execution advanced to the table rename and exposed a SQLite dependency issue: an existing view referencing `financial_metrics` becomes temporarily invalid after `DROP TABLE`, and SQLite rejects renaming the rebuilt table while that view remains. Correction committed to `src/migrations/runner.py`: preflight and snapshot view DDL, drop views before table rebuilds, then recreate the exact stored DDL after both tables have been rebuilt. This second correction is not yet owner-tested.


## Final owner verification — 2026-12-17

The owner ran the consolidated eight-module W1 command after the final F-01 fixes:

```powershell
pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py src/tests/test_migration_2_foreign_key_retrofit.py
```

**Owner result: 198 passed in 1037.62s (17:17), 0 failed.** Immediately before this batch, the owner also ran `test_retrofit_and_ledger_roll_back_together_on_interruption`: **1 passed in 0.68s**. The full batch includes the final source revision with the sqlite_sequence snapshot-order correction, dependent-view drop/recreate handling, and rollback fixture FK initialization.

Task 017's authoritative §9.39 narrative scope is satisfied by the model/migration tests, exact clean v1–v20 and historical-v9 v1–v21 lineage coverage, Jalali-native CanonicalFinancialPeriod SQL guards, and Migration 12 nullable-source partial unique indexes exercised across independent SQLite connections. The suite also verifies Task 013 AC1–AC6, including the approved F-01 retrofit.

**Task 017 / DB-TEST-001: DONE. Task 013 / DB-MIG-003: DONE.** No numbered AC denominator is fabricated for Task 017. W1 is reconciled and closed. The agent did not execute pytest or migrations; all results above are owner-reported. No operational database was accessed or changed.


## Current lineage-head extension — W2 Industry seed history (2026-12-17)

The F-01 retrofit versions recorded above remain unchanged: clean v20 and historical-v9 v21. W2 Task 003 has now appended a separate terminal migration after F-01: clean v21 `industry_catalog_seed_history` and historical-v9 v22 `industry_catalog_seed_history_after_legacy_v9`. Accordingly, the current full lineage heads are clean v1–v21 and historical-v9 v1–v22.

`src/tests/test_task017_model_constraints.py` has been updated to exercise the new full lineage heads (clean 21 / historical-v9 22), preserving its Jalali direct-SQL and ledger-continuity assertions. This update is included in the coordinated W2 Part 1 owner-run partition; the prior W1 owner result of 198 passed predates this W2 migration and does not verify the new terminal versions. No W1 Task status is changed by this W2 extension; W1 remains CLOSED, while current migration-head verification is pending in W2. No pytest or migration was run by the assistant.
