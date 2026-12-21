# W1 — Integrity parity and model/migration tests

**State:** CLOSED — BOTH MEMBER TASK OUTCOMES MET (owner-verified 2026-12-17)
**Member Tasks:** 013, 017
**Purpose:** Reconcile integrity semantics, both migration lineages and focused test acceptance evidence.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | **7 / 7 complete** |
| Delivery checklist | **6 / 6 complete** |
| Reconcile checklist | **6 / 6 complete** |
| Task AC inventory | Task 013: 6 / 6 ACs met; Task 017: authoritative narrative scope met (no numbered AC denominator) |

**Calculation rule:** Numeric Wave acceptance progress is withheld because Task 017's authoritative legacy scope is narrative and has no numbered AC denominator. Administrative checklist completion is reported separately and is not an acceptance percentage.

## Task progress and evidence

### Task 013 — DB-MIG-003 — Database integrity parity

**Formal status:** DONE (owner-verified 2026-12-17)
**Authoritative Outcome:** ORM metadata, clean-install migrations, historical-v9 continuation and direct-SQL enforcement agree for the approved integrity scope. F-01 was implemented through the explicitly owner-approved forward-only retrofit.

| AC | Current evidence/disposition | State |
|---|---|---|
| AC1 / F-01 — Actual FK parity | Owner-approved clean v20 / historical-v9 v21 retrofit; exact FK metadata/actions, orphan preflight, preservation and rollback tests passed in final consolidated run. | MET — owner-run verification received |
| AC2 / F-02 — Six NULL/SQL-UNKNOWN variants rejected on INSERT/UPDATE with valid controls across required schema paths | Full-schema behavioral matrix covers all six invalid variants across metadata-created, clean v1–19 and historical-v9 v10–20 schemas; INSERT/UPDATE rejection, six valid controls, guard presence and idempotent reinstallation are exercised. Included in the successful consolidated W1 owner run (179 passed, 0 failed). | MET — owner-run verification received |
| AC3 / F-03 — CanonicalApproval server-default parity | Raw-SQL omitted-column comparison and ORM client-default regression cover metadata-created, clean v1–19 and historical-v9 v10–20 schemas; included in the successful consolidated W1 owner run (179 passed, 0 failed). | MET — owner-run verification received |
| AC4 / F-04 — Jalali parity across both lineages | Direct-SQL invalid/incomplete tuple INSERT/UPDATE and valid/impossible leap-boundary cases cover `market_daily` and `fx_rates` on clean v1–19 and historical-v9 v10–20; included in the successful consolidated W1 owner run (179 passed, 0 failed). | MET — owner-run verification received |
| AC5 — Both lineage ledgers/names/endpoints/docs align | Static crosswalk confirms clean runner v1–19 ending `nullable_check_integrity_guards`; historical continuation v10–20 ending `nullable_check_integrity_guards_after_legacy_v9`; tests assert clean sequential versions and exact historical v10–20 names; Architecture §15 matches both endpoints. Consolidated owner run passed. | MET — static and owner-run evidence |
| AC6 — Evidence and owner-run verification accurately reported | Owner supplied the consolidated command and exact result: **179 passed in 3092.75s**, 0 failures. This is owner-run evidence; the agent did not execute pytest. | MET — result recorded; commit SHA was not supplied |

**Final disposition:** F-01 is implemented as an actual SQLite FK retrofit, not a trigger substitute, and verified in disposable fixtures. Migration 2 remains immutable; no operational DB access or migration was performed.

### Task 017 — DB-TEST-001 — Model and migration tests

**Formal status:** DONE (owner-verified 2026-12-17)
**Current evidence:** `src/tests/test_task017_model_constraints.py` and `src/tests/test_stage1_database_integrity.py` cover declared model constraints, migration runner behavior, and selected synthetic SQLite lineage cases. The owner supplied the consolidated W1 command result **179 passed in 3092.75s (0 failed)**; this run also included both Task 017 modules. The historical 23-pass result remains historical and is superseded as the latest combined verification.

**Residuals recorded by the Master Packet:** Jalali-native CanonicalFinancialPeriod migration-aware coverage was missing from the Task 017 test module and is now added, pending owner verification. Full supported-schema coverage, concurrency behavior and production-database behavior remain unproven. Migration 12 already closes nullable-source uniqueness with two partial indexes; the prior metadata-only test incorrectly treated SQLite NULL-distinct composite UNIQUE behavior as an unmitigated runtime gap.

**Authoritative legacy scope reconciliation:** Master Packet §9.39 is the primary Task 017 definition/evidence record. It specifies model constraint coverage (Company/Industry, FinancialPeriod Gregorian date/type/identity, ReportVersion, FinancialMetric, MappingDecision, NormalizedFinancialFact and DerivedFinancialFactInput), Migration Runner cases (empty/repeated upgrade, legacy baseline preservation, Migration 4 fail-closed behavior, migration failure history), reuse of Stage 1 Migration 8 tests, and explicit SQLite/Jalali/production limitations. The task-specific report and Task Checklist Register corroborate this scope. None of these authoritative current records contains a separately numbered AC set or an explicit Outcome-first contract. This is now documented as a source limitation rather than an uncompleted repository search; no AC denominator is fabricated.

## Dependency and shared-resource review

- Task 013 F-02–F-04 can progress independently of F-01; the Task 013 architecture explicitly separates these workstreams.
- Task 013 and Task 017 both exercise ORM/migration integrity behavior using disposable SQLite fixtures. They can share a coordinated source-review and owner-verification batch, but each Task retains its own acceptance scope.
- Task 013's proposed owner command includes Task 017's focused test module, demonstrating test-level overlap; overlap does not merge their Outcomes or formal statuses.
- No dependency was found that requires Task 017 to wait for the F-01 owner decision.
- Do not change immutable migrations, rebuild tables, rewrite data, access operational/persistent DBs, or run pytest/migrations as the agent.

## Additional static findings

- F-02 implementation in `src/migrations/runner.py` defines all six predicates and installs INSERT/UPDATE guards after fail-closed preflight. The former minimal-table fixture did not establish the required schema matrix; the current test module now adds metadata-created, clean v1–19 and historical-v9 v10–20 full-schema cases, INSERT/UPDATE diagnostics, valid controls and repeat-install idempotency. No pytest was run by the agent.
- F-03 model metadata declares `scope_json='{}'` and `is_active=1`; the current focused test now compares raw-SQL omitted-column server defaults and ORM client defaults across metadata, clean and historical-v9 schemas.
- F-04 focused tests cover invalid/incomplete Jalali tuples and valid/invalid leap-year boundaries for `market_daily` and `fx_rates` on both final migration lineages. Architecture §15, runner endpoint names and lineage test assertions align at source level.
- Task 017's exact available acceptance source is Master Packet §9.39; it is narrative, not a numbered AC contract. The task report and checklist corroborate but do not add numbered criteria.

## DISCOVERY checklist
- [x] Verify Task 013 and Task 017 IDs, titles and formal statuses against the Master Packet.
- [x] Extract Task 013's authoritative Outcome and AC1–AC6 from its task architecture.
- [x] Locate Task 017 source tests, task-specific report, owner command and recorded owner result.
- [x] Record Task 013 owner-reported focused result and distinguish it from agent execution.
- [x] Reconcile Task 017's available authoritative legacy scope in Master Packet §9.39, task report and checklist; record that no numbered Outcome/AC contract exists in those sources.
- [x] Static review of F-02 guard implementation, F-03 model/migration defaults and F-04 lineage-specific Jalali guards completed; F-02 three-schema coverage gap recorded.
- [x] Complete static crosswalk of Task 013 AC2–AC5 against source, both migration lineages and test assertions; freeze the executable scope while retaining Task 017's non-numbered denominator limitation.

## DELIVERY checklist
- [x] Review the Task 013 and Task 017 source/test modules and relevant runner/model/lineage definitions as one coordinated batch.
- [x] Add the F-02 behavioral matrix for metadata-created, clean v1–19 and historical-v9 v10–20 schemas, including valid controls and repeat-install idempotency, without touching operational databases or immutable migrations.
- [x] Extend F-03 raw-SQL server-default and ORM client-default checks to historical-v9 continuation; no production source correction was justified.
- [x] Keep F-01 owner-gated; no schema retrofit or migration was attempted without a separate owner decision.
- [x] Prepare one consolidated owner-run command covering both Tasks' focused suites.
- [x] Perform final static review of the changed test source and scope boundaries; agent did not run pytest or migrations.

## RECONCILE checklist
- [x] Record per-AC evidence and dispositions for Task 013; AC2–AC6 are evidenced, while AC1 remains owner-blocked.
- [x] Document Task 017's authoritative scope source (§9.39) and the absence of a numbered Outcome/AC denominator.
- [x] Reconcile the progress denominator: retain **NOT BASELINED** because Task 017's authoritative §9.39 scope has no numbered AC denominator; do not fabricate a percentage.
- [x] Record exact owner-run command/output; exact local Git commit SHA was not supplied.
- [x] Preserve Task 013 and Task 017 formal status as PARTIAL; no formal status change is justified.
- [x] Append one consolidated Work Log entry after the delivery batch.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 013 / AC1 | Owner-approved forward-only retrofit implemented and verified in both lineages. | None. | MET |
| 013 / AC2–AC4 | Expanded full-lineage tests passed in the consolidated owner run. | Retain evidence; AC1 remains separately owner-blocked. | Verified by owner run |
| 017 | Narrative §9.39 scope is implemented and owner-verified; no numbered AC denominator exists. | Numeric wave percentage only; no blocker to scope-based closure. | MET / denominator not baselined |

## Consolidated owner verification request

Run once from the repository root in PowerShell after syncing the current `master` revision:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w1 src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py
```

This single command covers the expanded Task 013 parity matrix, both lineage suites, Stage 1 integrity, Task 017 model/migration tests and adjacent canonical/template regressions. Owner-reported result: **179 passed in 3092.75s; 0 failed**. The agent did not run this command. The earlier 13-pass and 23-pass results remain historical and are superseded for current combined-suite verification. The local commit SHA was not supplied.

## Evidence and changed files
- `database/قرارداد جذب‌شدهٔ Task 013 در W1 Report` — Task 013 Outcome, AC1–AC6, dependencies and safety.
- `src/tests/test_schema_integrity_parity.py` — Task 013 focused direct-SQL parity matrix.
- `src/tests/test_task017_model_constraints.py` — Task 017 focused model/migration suite.
- `database/reports/DB_TEST_001_MODEL_MIGRATION_TESTS.md` — Task 017 scope, limits and owner command.
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` §§5, 9.39, 9.33 and current Task 013 records.
- `src/tests/test_schema_integrity_parity.py` — expanded full-schema F-02 matrix and F-03 metadata/clean/historical parity.
- **Test source changed; no tests/migrations/database operations were run by agent.** No production source, migration, ORM model or database file changed.

## Reconciliation history

| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Began W1 Discovery; verified Task 013 AC1–AC6, Task 017 owner-run result and test/source overlap. | Task 013 architecture, two focused test modules, Task 017 report and Master Packet. | NOT BASELINED |
| 2026-12-13 | Completed W1 source reconciliation and delivery batch: located Task 017's complete available legacy scope in Master Packet §9.39 (no numbered AC set); added F-02 full-schema behavioral matrix for metadata/clean/historical schemas; extended F-03 parity to historical-v9 and ORM defaults; completed static lineage crosswalk. | `src/tests/test_schema_integrity_parity.py`; Task 017 §9.39/report/checklist; migration runner, model metadata, Architecture §15 and lineage tests. | NOT BASELINED — Task 017 denominator absent; owner rerun pending |


## Owner execution result and fixture corrections — 2026-12-13

The owner supplied the consolidated W1 run output from `zErrors.md`: **166 passed, 13 failed, 179 total** (2876.79s). All 13 failures were isolated to test-fixture setup:
- Twelve F-02 matrix failures: direct-SQL Fact fixtures omitted the required `scenario` column; clean and historical-v9 lineages additionally exercised Migration 17's conversion-policy trigger without seeding matching `financial_metrics` rows and `value_conversion_policy` values. The test fixtures now seed four explicit CURRENCY_IRR Metrics and supply `scenario='BASE'` plus `BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1` for the Fact seed and valid-control rows. Invalid F-02 operations remain invalid specifically through the nullable fields under test.
- One Stage 1 historical-v9 failure: the fixture renamed lineage versions 9–18 but left version 19 with its clean-install name. It now also renames version 19 to `forecast_output_persistence_removed_final_after_legacy_v9`, matching the runner's declared legacy-v9 lineage.

These changes are test-only. No migration, ORM model, production source, configured database or operational database was changed. The 166 passing tests remain useful evidence, but the 13 failing cases do not count as accepted; the corrected revision requires a fresh owner rerun. Formal Task status and Wave acceptance percentage remain unchanged pending that rerun and separate F-01 owner decision.


## Owner verification received — 2026-12-14

- **Result:** 179 passed in 3092.75s; 0 failed.
- **Command:** the consolidated PowerShell command in the section above.
- **Source:** owner-run output supplied in conversation; the assistant did not execute pytest.
- **Revision identity:** exact local commit SHA was not supplied; no SHA-level match is claimed.
- **Task 013:** AC2–AC6 now have owner-run and/or static evidence; AC1 remains BLOCKED pending the explicit decision on any forward-only SQLite FK retrofit/rebuild. Formal status remains PARTIAL.
- **Task 017:** the combined suite passed, but FinancialPeriod Jalali, complete supported-schema and production-behavior limitations remain open. §9.39 still has no numbered AC denominator; formal status remains PARTIAL.
- **Wave:** owner verification received; reconciliation is 5/6 administrative items complete. Acceptance remains NOT BASELINED because Task 017 has no authoritative numbered AC denominator. No Task status or AC was changed.


## W1 closure — 2026-12-14

**Wave disposition: CLOSED / RECONCILED.** All six reconciliation controls are complete. The remaining percentage item is resolved by an explicit NOT BASELINED disposition—not by inventing a denominator—because Task 017's authoritative §9.39 scope has no numbered AC set. Task 013 remains PARTIAL with AC1 owner-blocked; Task 017 remains PARTIAL with its Jalali/model-contract, full supported-schema and production-behavior limitations. These Task residuals are preserved and do not prevent closing the coordinated W1 delivery/reconciliation batch. No formal Task status or Acceptance Criteria changed.

## W1 final cross-wave reconciliation — 2026-12-17

W1 was already CLOSED / RECONCILED on 2026-12-14 after the owner-run 179-pass consolidated verification and completion of its six reconciliation controls. The W2 and W3 owner suites subsequently reused overlapping schema/lineage and PIT/ingestion regression modules; W4 added further migration-transaction and integrity coverage. These later results do not invalidate or silently expand W1's original scope, and no duplicate W1 run is requested.

Task 013 remains PARTIAL: AC2–AC6 have evidence; AC1 still requires the explicit owner decision on any forward-only SQLite FK retrofit/rebuild. Task 017 remains PARTIAL: Jalali FinancialPeriod contract, full supported-schema coverage, SQLite nullable composite UNIQUE/concurrency behavior and production behavior remain outside the established 179-test result. Its authoritative scope still has no numbered AC denominator.

**Final disposition:** W1 remains **CLOSED / RECONCILED**; Tasks 013/017 remain PARTIAL. Discovery 7/7, Delivery 6/6, Reconcile 6/6. Acceptance remains NOT BASELINED. No formal Task status or AC changed; no operational DB or migration was accessed.


## Status correction — 2026-12-17

A prior administrative reconciliation incorrectly labeled this Wave CLOSED while one or more member Tasks remained PARTIAL. That closure was premature and is superseded. Owner test results and completed Discovery/Delivery/Reconcile checklists are evidence inputs only; they do not satisfy the member Task Outcomes or Acceptance Criteria. **This Wave remains OPEN until every member Task reaches its authoritative completion criteria or a formally approved scope disposition.** The dated historical reconciliation below is retained as history, not current closure authority.

## Task 017 — current technical remediation (2026-12-17)

Source review found that the earlier nullable-UNIQUE limitation statement was incomplete: Migration 12 already installs two partial unique indexes on `derived_financial_fact_inputs`, separately covering non-NULL `normalized_fact_id` and `derived_input_fact_id`. The old Task 017 test exercised only the metadata-declared composite UNIQUE constraint and therefore asserted the SQLite NULL-distinct gap without applying the migration that closes it.

Commit `1d05e68cd97385ea576d45e889deacbc1538139f` corrects that evidence defect:
- Replaces the stale test that expected duplicate nullable-source rows to succeed with a test that applies Migration 12 and asserts the duplicate is rejected while the XOR source rule remains enforced.
- Adds direct-SQL INSERT and UPDATE regression coverage for the Jalali-native `canonical_financial_periods` table: valid leap-year Esfand 30 (1403/12/30) is accepted; invalid non-leap Esfand 30 (1402/12/30) is rejected.
- The tests use isolated metadata-created SQLite fixtures; they do not open or modify the configured application database.

**Owner verification required:** after Sync, run:
`pytest src/tests/test_task017_model_constraints.py -q`

This source change is not yet verified by an owner test run. Task 017 remains PARTIAL until the focused tests pass and its remaining supported-schema/concurrency/production scope is reconciled. The legacy `FinancialPeriod` stores Gregorian SQL dates; Jalali-native period semantics belong to `CanonicalFinancialPeriod`, so no false Jalali contract is imposed on the legacy Gregorian table.


## Task 017 — full-lineage and cross-connection coverage expansion (2026-12-17)

The focused owner run reported 19 passed in 3.57s for the previous revision. The test suite has since been expanded; that result is historical for the earlier revision only. Current source now executes CanonicalFinancialPeriod Jalali INSERT/UPDATE guards through both supported full migration histories (clean v1–v19 and historical-v9 v1–v20), checks leap-year/non-leap Esfand 30 and month/day boundaries, asserts exact ledger continuity, and tests both nullable-source partial unique indexes across independent SQLite connections. The migration-4 fixture now uses exact migration identities so the intended fail-closed duplicate-current preflight is reached.

One consolidated owner verification is requested after Sync; command is recorded in `database/reports/DB_TEST_001_MODEL_MIGRATION_TESTS.md` and covers all seven W1 regression modules. Do not request separate incremental runs. Task 017 remains PARTIAL pending that single result and reconciliation of the full W1 closure matrix. No operational database was opened or modified.

## Consolidated W1 run — single fixture correction (2026-12-17)

Owner reported 190 passed / 1 failed in 1094.65s. The only failure was the historical-v9 incomplete-schema preflight test, whose fixture skipped the required clean v1–v8 prefix and therefore hit exact-prefix validation too early. Corrected the fixture to build the supported v1–v8 history, append the historical v9 marker, and then assert the intended v9 schema-preflight rejection with ledger unchanged. Commit `fb44b1550b2b078b6a172a82c21e62cc781fdcfa`; exact file content fetched and verified after commit. Repeat the same consolidated W1 command once after Sync; no separate targeted run. W1 remains OPEN until all member Tasks meet their closure criteria.

### Historical-v9 focused regression verification (owner-reported)

- After correcting the legacy-v9 test to assert successful recovery through migration 20, the owner ran `pytest -q src/tests/test_canonical_writer.py::test_migration_nine_legacy_lineage_recovers_from_v9_marker`.
- Result: **1 passed in 1.39s**.
- This verifies the isolated regression only. The consolidated W1 suite remains pending; no wave/task closure is implied by this focused result.
- Test correction commit: `8d7f191e0fca20a4b8472ca6e13be630548552ec`.

## W1 final technical scope reconciliation — 2026-12-17

This section supersedes earlier residual notes that incorrectly treated Task 017's supported scope as requiring an unbounded audit of every application table or a live operational-database test.

### Task 017 / DB-TEST-001
The exact §9.39 scope is now mapped to a finite acceptance matrix in database/reports/DB_TEST_001_MODEL_MIGRATION_TESTS.md: specified ORM model constraints; Migration Runner empty/idempotent/ledger/legacy-baseline/preflight/failure behavior; clean v1–v20 and historical-v9 v1–v21 lineage coverage; Jalali-native CanonicalFinancialPeriod INSERT/UPDATE behavior; and Migration 12 nullable-source partial uniqueness across independent SQLite connections. The old FinancialPeriod remains Gregorian. No second database backend exists, and operational DB access is prohibited; live production DB testing is not a valid additional criterion. All technical coverage is present in test source. The current consolidated owner run is the sole remaining verification gate for this Task.

### Task 013 / DB-MIG-003
F-02 through F-04, lineage/ledger alignment and test evidence are covered by the current parity test source and migration histories. F-01 is different: three FK declarations were added through Migration 2's legacy ALTER path without physical SQLite FK metadata. A complete forward-only retrofit proposal is now recorded in database/قرارداد جذب‌شدهٔ Task 013 در W1 Report §10. It specifies exact FK actions, clean-v20/historical-v9-v21 versions, fail-closed orphan preflight, data/index/trigger/extension-column preservation, transaction/ledger atomicity and verification tests. The owner selected option 1 on 2026-12-17; source implementation is recorded in the later F-01 implementation section. No operational migration is authorized.

### W1 closure rule
If the current consolidated owner run passes, Task 017's test-verification gate is satisfied. Task 013 can close only after F-01 receives one explicit disposition and the remaining AC evidence is reconciled. W1 then closes in the same reconciliation; no new test command is required solely for administrative closure. Until those two facts are recorded, W1 remains OPEN.

### Historical-v9 recovery regression — corrected test owner result

The previous test expected the clean-lineage Migration 10 preflight while supplying the historical-v9 marker. Source inspection confirmed this is not the correct behavior: the historical-v9 lineage must continue through its dedicated recovery migrations. The test was corrected to assert successful completion through v21, exact contiguous ledger history, the historical v9 marker and creation of the canonical/Market/FX tables.

- Test source commit: 8d7f191e0fca20a4b8472ca6e13be630548552ec.
- Owner ran only the corrected test: 1 passed in 1.39s.
- This is focused regression evidence, not the consolidated W1 result.
- The seven-module consolidated owner command remains in progress/pending. If it passes, no further Task 017 test command is required.
- No operational database, backup, restore or migration was accessed or executed.


## W1 owner consolidated result and F-01 implementation — 2026-12-17

### Task 017 owner evidence
The owner ran the seven-module consolidated command and reported **191 passed, 0 failed** (191 passed in 22842.40s). This is valid evidence for the Task 017 source revision used in that run. It is not evidence for the subsequent F-01 source changes below.

### Task 013 / F-01 source implementation
The owner had explicitly approved option 1. GitHub access was restored and the forward-only implementation has now been committed to master:

- src/migrations/runner.py: connection-native SQLite table rebuild helper; clean v20 migration_2_foreign_key_retrofit; historical-v9 v21 migration_2_foreign_key_retrofit_after_legacy_v9; sqlite_foreign_keys_off=True so enforcement is disabled before the migration transaction and restored afterwards.
- src/tests/test_migration_2_foreign_key_retrofit.py: direct rebuild fixture with data/extension-column/index/trigger preservation, FK metadata and delete-action checks, three orphan fail-closed cases, and clean/historical lineage endpoints.
- Existing lineage tests were updated to expect clean v20 and historical-v9 v21.

The migration checks all three orphan classes before DDL, preserves the captured table SQL plus explicit column data, snapshots/restores table indexes and triggers, validates views after rebuild, runs PRAGMA foreign_key_check, and verifies the exact three FK relationships/actions. Migration 2 remains unchanged. This is source/test implementation only; no migration or other operation was run against an application database.

### Current acceptance state
- Task 017: prior owner run PASS on its tested revision; post-F-01 consolidated integration verification remains pending because lineage assertions and source changed afterwards.
- Task 013 F-01: implementation authored; owner verification pending.
- W1: remains OPEN. Do not close until one consolidated post-implementation run passes and the resulting AC evidence is reconciled.


### One consolidated post-implementation verification command

Run once from D:\\winprojects\\analyzer after syncing master; no isolated preliminary run is requested:

```powershell
pytest -q --basetemp .pytest_wave_w1 src/tests/test_schema_integrity_parity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_template_catalog_repository.py src/tests/test_migration_2_foreign_key_retrofit.py
```

The agent did not run pytest. The 191-pass owner result predates these F-01 changes; this single consolidated execution is the remaining verification gate.


### F-01 owner run failure and correction — 2026-12-17

The owner ran the complete eight-module W1 command: **195 passed, 3 failed**. All three failures share the same `UnboundLocalError`: `has_sequence` was referenced during snapshot collection before it was assigned. They were confined to the new retrofit tests (preservation/actions, invalid-view preflight, interruption/ledger rollback). This was traced to declaration order in `src/migrations/runner.py`.

A correction was committed: `has_sequence` is now detected before table snapshots are collected. The fix is source-verified on GitHub but has not yet been executed by the owner. W1 remains OPEN; Task013 F-01 remains implemented but not owner-verified. Do not close the wave based on the earlier 191-pass result or the 195/3 run.


### Second F-01 verification issue — 2026-12-17

After the `has_sequence` ordering fix, the owner reran the preservation/actions test. It advanced past snapshot collection and failed during `ALTER TABLE ... RENAME` because SQLite rejected a temporarily unresolved dependent view (`v_metric_extension`). The retrofit now snapshots and preflights view definitions, drops views before rebuilding tables, and recreates their original DDL after both rebuilds. This correction is committed but not yet owner-tested. W1 remains OPEN.


## Final closure reconciliation — 2026-12-17

The owner supplied the final consolidated eight-module W1 execution: **198 passed, 0 failed in 1037.62s (17:17)**. The focused rollback interruption test immediately before the batch also passed: **1 passed in 0.68s**. The exact consolidated command is recorded in the Task 017 report and Master Packet §9.257.

### Final member Task dispositions

- **Task 013 / DB-MIG-003: DONE.** AC1–AC6 are met. F-01's owner-approved clean-v20 / historical-v9-v21 FK retrofit is implemented and owner-verified; F-02 NULL guards, F-03 server-default parity, F-04 Jalali parity, lineage/ledger alignment and evidence reporting are covered by the same consolidated run.
- **Task 017 / DB-TEST-001: DONE.** Its authoritative §9.39 narrative scope is covered and owner-verified, including the specified ORM contracts, migration runner behaviors, both full lineages, Jalali-native CanonicalFinancialPeriod direct-SQL behavior, and Migration 12 nullable-source uniqueness across independent connections. No numbered AC denominator is invented.

The earlier OPEN/PARTIAL and AC1-blocked statements in this report are historical and superseded by this final reconciliation. The wave's two member Outcomes are met; **W1 is CLOSED**. Wave acceptance percentage remains NOT BASELINED because Task 017's authoritative contract is narrative and has no numbered AC denominator; this does not prevent closure against the documented scope.

The agent did not run pytest or migrations. No operational or persistent database was opened, modified, backed up, restored, or migrated.


## Current migration-head extension by W2 — 2026-12-17

The F-01 retrofit migrations remain at clean v20 / historical-v9 v21, exactly as owner-approved and verified for Task 013. W2 Task 003 has appended a separate Industry seed-history migration after those retrofit steps: clean v21 and historical-v9 v22. The Task 017 lineage test module `src/tests/test_task017_model_constraints.py` now asserts the new full heads (clean 21 / historical-v9 22) while retaining the original Task 017 behavioral assertions.

The W1 owner result of 198 passed predates this W2 migration; it is not represented as verification of the new terminal migration. The updated Task 017 module is included in W2 Part 1's nine-module owner verification batch. W1 remains CLOSED because its member Task Outcomes remain met; current-head verification belongs to W2's open implementation batch. No Task status or acceptance criterion is changed here. The assistant did not run pytest or migrations.


## Task 013 — absorbed architecture and execution contract

The former standalone `قرارداد جذب‌شدهٔ Task 013 در W1 Report` is consolidated here. Task 013 / DB-MIG-003 is DONE (AC1–AC6) under Master Packet §9.257. Its accepted scope was integrity parity across ORM metadata, clean-install and historical-v9 migration lineages, and direct-SQL behavior:

- **F-01:** owner-approved forward-only FK retrofit; Migration 2 immutable; fail-closed orphan preflight; preserve rows, schema objects and sequences; verify exact FK metadata and `foreign_key_check`.
- **F-02:** reject six NULL/SQL-UNKNOWN integrity variants on INSERT and UPDATE, with valid controls, across metadata and both lineages; preflight and idempotency required; no data rewriting.
- **F-03:** CanonicalApproval server-default parity (`is_active=1`, `scope_json='{}'`) between metadata and migration schemas.
- **F-04:** direct-SQL Jalali date enforcement parity for `market_daily` and `fx_rates` across both lineages, including incomplete/impossible dates and leap boundaries.
- **AC5–AC6:** exact migration names/ledgers/docs aligned; owner-run evidence accurately recorded.

Final owner evidence: eight-module W1 run **198 passed / 0 failed in 1037.62s** plus separate rollback-interruption test **1 passed**. This evidence is scoped to the tested revision; later migration heads require their own verification. No operational database migration is authorized by this contract. The detailed historical design and command are retained in the Master Packet/W1 reconciliation record, not as a separate prompt file.


## Absorbed source reports — Task 013 and Task 017

The complete integrity-parity audit and model/migration test report are consolidated verbatim. Their historical intermediate status/test counts are preserved as history; the final W1 disposition remains the 198-pass owner run and Task 013/017 DONE under Master Packet §9.257.


---

### Absorbed: DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md

# DB-MIG-003 â€” ORM / migration / schema-contract alignment audit

**Historical review baseline: 2026-12-02 — PARTIAL. Current disposition: Task 013 / DB-MIG-003 is DONE; W1 is CLOSED under Master Packet §9.257 and the final W1 report.** This file remains the historical ORM/migration/schema-alignment audit and preserves its dated findings, source snapshots, owner evidence and follow-up history. Its older PARTIAL statements describe the state at the time they were written; they are not the current Task status. The report's original scope reconciled owner-verified historical-v9 recovery, migrations 10–13, the independent candidate audit and controlled restoration recorded in Master Packet §9.59. No live database was opened in this report's source-review sections.

## Current discrepancy and evidence matrix

| Area | Current finding | Evidence / safe disposition |
|---|---|---|
| Historical schema and migration lineage | Historical v9 is `codal_excel_source_metadata`; current clean-install v9 is a different migration. The runner now has an explicit legacy-v9 continuation path using versions 10â€“13, without rewriting the old v9 row. | Owner-run synthetic lineage tests: 3 passed. Recovery candidate and restored main DB report exact v1â€“v13 legacy ledger. Keep lineage names immutable. |
| Existing table/data preservation | All 19 pre-existing tables were compared between the historical working copy and recovery candidate; columns and row content matched. All 505 raw facts and both source metadata fields were retained. | Independent audit PASS; restored DB SHA256 `5419c5aaa7525fe4ac2040b56b277798a9f90c3bd09763e7bac5b4ca0bad6463`. |
| Derived input XOR + uniqueness | The former nullable composite UNIQUE defect has a forward-only correction: two branch-specific partial unique indexes for normalized-source and derived-source rows. | Migration 12 in the legacy lineage (recorded as version 13) and independent audit confirm required indexes. Preflight checks duplicates before DDL. |
| Jalali date validity | Direct-SQL calendar validity is now enforced for Market/FX date tuples, canonical period endpoints, share observations, and software lifecycle dates. Period start/end ordering is also enforced. | Migration 12 (legacy lineage version 13) installs SQLite triggers. Audit confirms required trigger presence; Migration 12 tests include leap-year parity and invalid-date cases. |
| Market/FX Jalali identity | Market/FX completeness and identity constraints were introduced by the forward migration path; FX rate-type vocabulary includes `EXCHANGE_CENTER`. | Owner-run independent audit confirms relevant triggers and FX DDL constraints. |
| Canonical/share-history schema | Canonical tables and share-history/lifecycle tables exist; required indexes and append-only/date guards were independently inspected. | Candidate audit confirms 13 expected canonical/lifecycle tables, required indexes and triggers. The owner's prefix-only query counted 12 `canonical_%` tables; `company_software_lifecycle` is the 13th table and does not share that prefix. |
| Legacy numeric storage and reads | Legacy-only behavior: RawFinancialFact.value, NormalizedFinancialFact.value_irr, and DerivedFinancialFact.value_irr use Numeric(30,4), and the legacy Stage 5 query uses float. Owner evidence found 505 non-null raw values (497 SQLite INTEGER and 8 REAL with fractions); normalized/derived tables were empty in that inventory. The eight known fractional records are non-BANK FZAR/METALS temporary data and remain unchanged. This is not a blocker to the canonical BANK contract. | Preserve legacy behavior and all eight historical METALS rows. Any later treatment requires source-semantic review and a separately approved, auditable forward-only migration. |
| FK actions and ORM relationships | FK actions vary; no SQLAlchemy `relationship()` declarations were found in the inspected model modules. | Not a defect unless the contract requires ORM cascade semantics. Database FK behavior remains authoritative with SQLite foreign-key enforcement enabled. |
| Migration-created objects | Some indexes/triggers are raw SQLite migration DDL and are not represented by `Base.metadata.create_all()`. | The independent audit checked the required indexes/triggers for the recovered v1â€“13 database. Any future migration must extend the explicit DDL inventory and verification. |
| Canonical/legacy boundary and derived output | Canonical adapters remain opt-in/fail-closed; legacy branch remains separate. Derived forecast/KPI/weighted-share outputs remain runtime-only under the existing design. | No change to formulas, legacy branch, or output persistence was part of recovery. Production caller/mappings remain open under DB-IMPL-002. |
| Application-shell integration | The Analyzer application shell/navigation is not yet implemented; share-history menu registration cannot yet be connected to a real host. | DB-IMPL-003 remains PARTIAL. Do not create a disconnected placeholder application shell solely to close this item. |

## Resolved since the prior audit

1. Historical v9 lineage is no longer an unreconciled runner blocker: an explicit legacy continuation path is implemented and exercised on the populated historical database copy.
2. Nullable derived-input uniqueness is corrected forward-only using two partial unique indexes.
3. Direct-SQL Jalali calendar validity and period-order guards are implemented by migration triggers.
4. Historical recovery candidate was independently audited; the owner-authorized restore to the application database passed and the restored database was read-only verified.

## Remaining work to close DB-MIG-003

1. Reconcile the implemented canonical schema with the proposed logical design documents through an explicit mapping/disposition; do not assume naming equivalence.
2. Obtain owner acceptance for the relevant regression suite after the latest runner and recovery-lineage changes. Previously reported full-suite result (2,014 passed) predates the final historical-v9 recovery work.
3. Keep DB-IMPL-002 production mappings/caller and DB-IMPL-003 application-shell integration as separate blockers; database restoration does not clear them.

The BANK numeric persistence contract is settled and its implementation conformance is described below. The matrix below completes the source-level ORM and migration-object inventory; physical target verification remains based on existing owner evidence and was not repeated here.

## BANK-only numeric persistence conformance - 2026-12-02

Master Packet ?3.4 records the settled owner decision (2026-11-13): Decimal parsing, ROUND_HALF_UP integer conversion, SQLite INTEGER storage, and signed-64-bit bounds. The older unresolved-gate text in this report is superseded. Inspection of canonical_admission.py shows the integer is formed from the candidate Decimal. canonical_writer.py recomputes from that same source Decimal and rejects a mismatch; it does not round the integer a second time. canonical_fact_provenance.source_decimal_text preserves the original Decimal representation. Admission and writer both reject non-finite values and enforce signed 64-bit range for the persisted integer.

Conformance contract: no binary float in financial parsing or rounding; one approved Decimal ROUND_HALF_UP conversion at the persistence boundary; admission/writer consistency validation; exact source representation in approved provenance; signed-64-bit overflow rejection. Preserve the eight historical FZAR/METALS fractional rows unchanged. Any later treatment requires source-semantic review and a separately approved, auditable forward-only migration. No new policy decision is required.

## Acceptance boundary

DB-MIG-003 remains **PARTIAL**. The recovered database's physical integrity, historical data preservation, migration ledger, and selected migration-created objects have strong owner-run evidence. This is not equivalent to complete ORM/schema/logical-contract reconciliation, nor does it authorize a broad numeric migration. No tests or database operations were run by the agent for this report update.


## Version-aware ORM-to-physical-schema matrix - source contract, 2026-12-02

The table below serializes current SQLAlchemy Base metadata (column SQLAlchemy type, nullability, PK, and FK delete action), then records ORM unique/check/index declarations. It describes the current source contract, not a fresh physical inspection. Owner evidence recorded the restored historical target at v13; this review did not open the database. Version applicability: legacy tables form the v1-v3 baseline and remain retained; Market/FX tables are v1/v5/v6 and v10; canonical financial tables are introduced at clean v9 or historical v10; share/lifecycle tables at clean v11 or historical v12; migration metadata is created by the runner.

SQLite uses declared-type affinity and dynamic storage classes; SQLAlchemy DATE/DATETIME serialize as ISO text values, while declared DATE/DATETIME affinity is NUMERIC under SQLite rules. Numeric remains in legacy/market/FX declarations. Declared type does not guarantee a stored value class.

### Legacy identity, reports and financial facts

| Table | Columns: type, nullability, PK/FK | Unique, checks, ORM indexes |
|---|---|---|
| companies | company_id INTEGER NOT NULL PK<br>national_id VARCHAR(20) NULL<br>ticker VARCHAR(50) NOT NULL<br>company_name VARCHAR(200) NOT NULL<br>industry_id INTEGER NOT NULL FK->industries.industry_id (ON DELETE NO ACTION)<br>codal_symbol VARCHAR(50) NULL<br>fiscal_year_end VARCHAR(10) NULL<br>status VARCHAR(30) NOT NULL<br>is_active BOOLEAN NOT NULL<br>created_at DATETIME NULL | Unique: UNNAMED(national_id); UNIQUE(national_id) |
| derived_financial_fact_inputs | input_id INTEGER NOT NULL PK<br>derived_fact_id INTEGER NOT NULL FK->derived_financial_facts.derived_fact_id (ON DELETE NO ACTION)<br>normalized_fact_id INTEGER NULL FK->normalized_financial_facts.fact_id (ON DELETE NO ACTION)<br>derived_input_fact_id INTEGER NULL FK->derived_financial_facts.derived_fact_id (ON DELETE NO ACTION)<br>input_role VARCHAR(100) NOT NULL | Unique: uq_derived_fact_input(derived_fact_id, normalized_fact_id, derived_input_fact_id, input_role)<br>Checks: chk_derived_input_source: (normalized_fact_id IS NOT NULL AND derived_input_fact_id IS NULL) OR (normalized_fact_id IS NULL AND derived_input_fact_id IS NOT NULL) |
| derived_financial_facts | derived_fact_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>period_id INTEGER NOT NULL FK->financial_periods.period_id (ON DELETE NO ACTION)<br>metric_id INTEGER NOT NULL FK->financial_metrics.metric_id (ON DELETE NO ACTION)<br>value_irr NUMERIC(30, 4) NULL<br>formula_code VARCHAR(100) NOT NULL<br>formula_version VARCHAR(30) NOT NULL<br>source_report_version_id INTEGER NOT NULL FK->report_versions.report_version_id (ON DELETE NO ACTION)<br>quality_status VARCHAR(20) NOT NULL<br>data_cutoff_datetime DATETIME NOT NULL<br>calculated_at DATETIME NOT NULL | Unique: uq_derived_financial_fact(company_id, period_id, metric_id, formula_code, formula_version, source_report_version_id)<br>Checks: chk_derived_quality_status: quality_status IN ('VALID','MISSING','ESTIMATED','SUSPICIOUS') |
| financial_metrics | metric_id INTEGER NOT NULL PK<br>metric_code VARCHAR(100) NOT NULL<br>metric_name VARCHAR(200) NOT NULL<br>category VARCHAR(50) NOT NULL<br>industry_id INTEGER NULL FK->industries.industry_id (ON DELETE SET NULL)<br>statement_type VARCHAR(30) NULL<br>parent_metric_id INTEGER NULL FK->financial_metrics.metric_id (ON DELETE SET NULL)<br>value_type VARCHAR(30) NOT NULL<br>flow_or_stock VARCHAR(10) NOT NULL<br>sign_convention VARCHAR(20) NOT NULL<br>is_derived BOOLEAN NOT NULL | Unique: UNNAMED(metric_code); UNIQUE(metric_code)<br>Checks: chk_metric_flow_stock: flow_or_stock IN ('FLOW','STOCK'); chk_metric_sign_convention: sign_convention IN ('NATURAL','EXPENSE_POSITIVE','EXPENSE_NEGATIVE'); chk_metric_statement_type: statement_type IS NULL OR statement_type IN ('INCOME','BALANCE_SHEET','CASH_FLOW','EQUITY','GENERAL') |
| financial_periods | period_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>period_type VARCHAR(20) NOT NULL<br>start_date DATE NOT NULL<br>end_date DATE NOT NULL<br>fiscal_year INTEGER NOT NULL<br>fiscal_quarter INTEGER NULL<br>months_length INTEGER NOT NULL<br>is_ytd BOOLEAN NOT NULL | Unique: uq_company_period(company_id, fiscal_year, period_type, end_date)<br>Checks: chk_period_dates: end_date >= start_date; chk_period_type: period_type IN ('MONTH','QUARTER','SEMI_ANNUAL','NINE_MONTH','ANNUAL','TTM') |
| industries | industry_id INTEGER NOT NULL PK<br>industry_code VARCHAR(50) NOT NULL<br>industry_name VARCHAR(150) NOT NULL<br>parent_industry_id INTEGER NULL FK->industries.industry_id (ON DELETE SET NULL) | Unique: UNNAMED(industry_code); UNIQUE(industry_code) |
| mapping_decisions | mapping_decision_id INTEGER NOT NULL PK<br>raw_fact_id INTEGER NOT NULL FK->raw_financial_facts.raw_fact_id (ON DELETE NO ACTION)<br>metric_id INTEGER NULL FK->financial_metrics.metric_id (ON DELETE NO ACTION)<br>mapping_rule_id INTEGER NULL FK->mapping_rules.mapping_rule_id (ON DELETE NO ACTION)<br>mapping_method VARCHAR(30) NOT NULL<br>confidence NUMERIC(5, 2) NULL<br>review_status VARCHAR(20) NOT NULL<br>composition_role VARCHAR(20) NULL<br>transformation_spec TEXT NULL<br>reviewer VARCHAR(150) NULL<br>reviewed_at DATETIME NULL<br>note TEXT NULL | Checks: chk_mapping_confidence: confidence IS NULL OR (confidence >= 0 AND confidence <= 100); chk_mapping_review_status: review_status IN ('AUTO_MAPPED','REVIEW_REQUIRED','APPROVED','REJECTED','UNMAPPED'); chk_mapping_composition_role: composition_role IS NULL OR composition_role IN ('COMPONENT','SUBTOTAL','TOTAL','DISCLOSURE'); chk_mapping_method: mapping_method IN ('TITLE_EXACT','ALIAS','PATTERN','POSITION','MANUAL','DERIVED') |
| mapping_rules | mapping_rule_id INTEGER NOT NULL PK<br>rule_code VARCHAR(100) NOT NULL<br>rule_version VARCHAR(30) NOT NULL<br>description TEXT NULL<br>is_active BOOLEAN NOT NULL | Unique: uq_mapping_rule_version(rule_code, rule_version) |
| normalized_financial_fact_inputs | input_id INTEGER NOT NULL PK<br>normalized_fact_id INTEGER NOT NULL FK->normalized_financial_facts.fact_id (ON DELETE NO ACTION)<br>raw_fact_id INTEGER NOT NULL FK->raw_financial_facts.raw_fact_id (ON DELETE NO ACTION)<br>mapping_decision_id INTEGER NOT NULL FK->mapping_decisions.mapping_decision_id (ON DELETE NO ACTION)<br>input_role VARCHAR(20) NOT NULL | Unique: uq_normalized_fact_input(normalized_fact_id, raw_fact_id, mapping_decision_id)<br>Checks: chk_normalized_input_role: input_role IN ('DIRECT','COMPONENT','TOTAL','SUBTOTAL','DISCLOSURE') |
| normalized_financial_facts | fact_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>period_id INTEGER NOT NULL FK->financial_periods.period_id (ON DELETE NO ACTION)<br>metric_id INTEGER NOT NULL FK->financial_metrics.metric_id (ON DELETE NO ACTION)<br>raw_fact_id INTEGER NULL FK->raw_financial_facts.raw_fact_id (ON DELETE NO ACTION)<br>mapping_decision_id INTEGER NULL FK->mapping_decisions.mapping_decision_id (ON DELETE NO ACTION)<br>value_irr NUMERIC(30, 4) NULL<br>source_report_version_id INTEGER NOT NULL FK->report_versions.report_version_id (ON DELETE NO ACTION)<br>normalization_rule_id INTEGER NULL<br>quality_status VARCHAR(20) NOT NULL | Unique: uq_normalized_fact(company_id, period_id, metric_id, source_report_version_id)<br>Checks: chk_normalized_quality_status: quality_status IN ('VALID','MISSING','ESTIMATED','RESTATED','SUSPICIOUS','UNMAPPED') |
| raw_financial_facts | raw_fact_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>report_version_id INTEGER NOT NULL FK->report_versions.report_version_id (ON DELETE NO ACTION)<br>period_id INTEGER NOT NULL FK->financial_periods.period_id (ON DELETE NO ACTION)<br>raw_item_name VARCHAR(300) NOT NULL<br>raw_item_code VARCHAR(100) NULL<br>value NUMERIC(30, 4) NULL<br>unit VARCHAR(50) NULL<br>currency VARCHAR(20) NULL<br>source_section VARCHAR(150) NULL<br>source_row INTEGER NULL<br>source_column VARCHAR(100) NULL | No ORM UNIQUE, CHECK or secondary index declared. |
| report_versions | report_version_id INTEGER NOT NULL PK<br>report_id INTEGER NOT NULL FK->reports.report_id (ON DELETE NO ACTION)<br>version_number INTEGER NOT NULL<br>publication_datetime DATETIME NOT NULL<br>is_current_version BOOLEAN NOT NULL<br>is_restated BOOLEAN NOT NULL<br>supersedes_version_id INTEGER NULL FK->report_versions.report_version_id (ON DELETE NO ACTION)<br>created_at DATETIME NULL | Unique: uq_report_version(report_id, version_number)<br>Indexes: uq_report_current_version(report_id) UNIQUE |
| reports | report_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>report_type VARCHAR(100) NOT NULL<br>codal_tracking_id VARCHAR(100) NULL<br>title VARCHAR(300) NOT NULL<br>financial_period_id INTEGER NOT NULL FK->financial_periods.period_id (ON DELETE NO ACTION)<br>source_url VARCHAR(500) NULL<br>original_report_id INTEGER NULL FK->reports.report_id (ON DELETE NO ACTION)<br>is_correction BOOLEAN NOT NULL<br>created_at DATETIME NULL | Unique: UNNAMED(codal_tracking_id); UNIQUE(codal_tracking_id) |

### Market, FX and share-history

| Table | Columns: type, nullability, PK/FK | Unique, checks, ORM indexes |
|---|---|---|
| canonical_share_observations | share_observation_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE CASCADE)<br>shares_outstanding BIGINT NOT NULL<br>effective_jalali_year INTEGER NOT NULL<br>effective_jalali_month INTEGER NOT NULL<br>effective_jalali_day INTEGER NOT NULL<br>recorded_at DATETIME NOT NULL<br>supersedes_observation_id INTEGER NULL FK->canonical_share_observations.share_observation_id (ON DELETE NO ACTION) | Unique: uq_share_observation_successor(supersedes_observation_id)<br>Checks: chk_share_observation_month: effective_jalali_month BETWEEN 1 AND 12; chk_share_observation_day: effective_jalali_day BETWEEN 1 AND 31; chk_share_observation_year: effective_jalali_year > 0; chk_share_observation_nonnegative: shares_outstanding >= 0<br>Indexes: uq_share_observation_root_identity(company_id, effective_jalali_year, effective_jalali_month, effective_jalali_day) UNIQUE |
| company_software_lifecycle | company_id INTEGER NOT NULL PK FK->companies.company_id (ON DELETE CASCADE)<br>software_use_start_jalali_year INTEGER NOT NULL<br>software_use_start_jalali_month INTEGER NOT NULL<br>software_use_start_jalali_day INTEGER NOT NULL | Checks: chk_software_start_month: software_use_start_jalali_month BETWEEN 1 AND 12; chk_software_start_day: software_use_start_jalali_day BETWEEN 1 AND 31; chk_software_start_year: software_use_start_jalali_year > 0 |
| share_count_history | share_history_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>effective_date DATE NOT NULL<br>shares_outstanding INTEGER NOT NULL<br>capital NUMERIC(24, 2) NOT NULL<br>source VARCHAR(100) NULL | Unique: uq_company_share_date(company_id, effective_date) |
| corporate_actions | action_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>announcement_date DATE NULL<br>effective_date DATE NOT NULL<br>action_type VARCHAR(50) NOT NULL<br>old_share_count INTEGER NULL<br>new_share_count INTEGER NULL<br>ratio NUMERIC(18, 8) NULL<br>source VARCHAR(100) NULL | Unique: uq_company_action_date_type(company_id, effective_date, action_type) |
| fx_conversion_rules | rule_id INTEGER NOT NULL PK<br>metric_type VARCHAR(30) NOT NULL<br>conversion_method VARCHAR(50) NOT NULL<br>rate_type VARCHAR(30) NOT NULL<br>description VARCHAR(300) NULL | Checks: chk_fx_rule_rate_type: rate_type IN ('FREE_MARKET','EXCHANGE_CENTER','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR'); chk_fx_metric_type: metric_type IN ('FLOW','STOCK','MARKET_VALUE') |
| fx_rates | fx_rate_id INTEGER NOT NULL PK<br>rate_date DATE NULL<br>jalali_year INTEGER NULL<br>jalali_month INTEGER NULL<br>jalali_day INTEGER NULL<br>currency_from VARCHAR(10) NOT NULL<br>currency_to VARCHAR(10) NOT NULL<br>rate NUMERIC(18, 4) NOT NULL<br>rate_type VARCHAR(30) NOT NULL<br>source VARCHAR(100) NULL | Unique: uq_fx_rate(rate_date, currency_from, currency_to, rate_type)<br>Checks: chk_fx_jalali_identity_complete: (jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL) OR (jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL); chk_fx_jalali_month: jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12); chk_fx_jalali_day: jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31); chk_fx_rate_type: rate_type IN ('FREE_MARKET','EXCHANGE_CENTER','OPERATIONAL','OFFICIAL','ESTIMATED','MANUAL_OPERATOR')<br>Indexes: uq_fx_jalali_identity(jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) UNIQUE |
| market_daily | market_data_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>trade_date DATE NULL<br>jalali_year INTEGER NULL<br>jalali_month INTEGER NULL<br>jalali_day INTEGER NULL<br>open_price NUMERIC(18, 2) NULL<br>high_price NUMERIC(18, 2) NULL<br>low_price NUMERIC(18, 2) NULL<br>close_price NUMERIC(18, 2) NULL<br>adjusted_close NUMERIC(18, 2) NULL<br>volume INTEGER NULL<br>value NUMERIC(24, 2) NULL<br>trade_count INTEGER NULL<br>source VARCHAR(100) NULL | Unique: uq_company_trade_date(company_id, trade_date)<br>Checks: chk_jalali_day: jalali_day IS NULL OR (jalali_day >= 1 AND jalali_day <= 31); chk_market_jalali_identity_complete: (jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL) OR (jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL); chk_jalali_month: jalali_month IS NULL OR (jalali_month >= 1 AND jalali_month <= 12)<br>Indexes: uq_market_daily_jalali_identity(company_id, jalali_year, jalali_month, jalali_day) UNIQUE |

### Canonical financial inputs

| Table | Columns: type, nullability, PK/FK | Unique, checks, ORM indexes |
|---|---|---|
| canonical_approvals | approval_id INTEGER NOT NULL PK<br>approval_ref VARCHAR(200) NOT NULL<br>approval_kind VARCHAR(40) NOT NULL<br>external_identity VARCHAR(200) NOT NULL<br>scope_json TEXT NOT NULL<br>is_active BOOLEAN NOT NULL | Unique: UNNAMED(approval_ref); uq_canonical_approval_identity(approval_kind, external_identity, approval_ref); UNIQUE(approval_ref) |
| canonical_company_fiscal_calendars | company_id INTEGER NOT NULL PK FK->companies.company_id (ON DELETE CASCADE)<br>fiscal_year_start_month INTEGER NOT NULL<br>source_identity VARCHAR(200) NOT NULL<br>approval_ref VARCHAR(200) NOT NULL FK->canonical_approvals.approval_ref (ON DELETE NO ACTION) | Checks: chk_canonical_fiscal_start_month: fiscal_year_start_month BETWEEN 1 AND 12 |
| canonical_dimension_members | member_id INTEGER NOT NULL PK<br>dimension_set_id INTEGER NOT NULL FK->canonical_dimension_sets.dimension_set_id (ON DELETE CASCADE)<br>dimension_id VARCHAR(200) NOT NULL<br>dimension_value_id VARCHAR(200) NOT NULL<br>dimension_approval_ref VARCHAR(200) NOT NULL FK->canonical_approvals.approval_ref (ON DELETE NO ACTION)<br>value_approval_ref VARCHAR(200) NOT NULL FK->canonical_approvals.approval_ref (ON DELETE NO ACTION) | Unique: uq_canonical_dimension_member(dimension_set_id, dimension_id) |
| canonical_dimension_sets | dimension_set_id INTEGER NOT NULL PK<br>canonical_key VARCHAR(2000) NOT NULL | Unique: UNNAMED(canonical_key); UNIQUE(canonical_key) |
| canonical_fact_provenance | provenance_id INTEGER NOT NULL PK<br>fact_id INTEGER NOT NULL FK->canonical_financial_facts.fact_id (ON DELETE CASCADE)<br>source_identity VARCHAR(200) NOT NULL<br>revision_identity VARCHAR(200) NOT NULL<br>source_artifact_sha256 VARCHAR(64) NOT NULL<br>worksheet_ordinal INTEGER NOT NULL<br>worksheet_name VARCHAR(200) NOT NULL<br>source_coordinate VARCHAR(30) NOT NULL<br>source_value_kind VARCHAR(20) NOT NULL<br>extraction_owner VARCHAR(200) NOT NULL<br>source_decimal_text TEXT NOT NULL<br>source_token TEXT NULL<br>approval_references_json TEXT NOT NULL | Unique: UNNAMED(fact_id); UNIQUE(fact_id) |
| canonical_financial_facts | fact_id INTEGER NOT NULL PK<br>report_version_id INTEGER NOT NULL FK->canonical_report_versions.canonical_report_version_id (ON DELETE NO ACTION)<br>period_id INTEGER NOT NULL FK->canonical_financial_periods.period_id (ON DELETE NO ACTION)<br>metric_id INTEGER NOT NULL FK->financial_metrics.metric_id (ON DELETE NO ACTION)<br>dimension_set_id INTEGER NOT NULL FK->canonical_dimension_sets.dimension_set_id (ON DELETE NO ACTION)<br>temporal_type VARCHAR(10) NOT NULL<br>duration_basis VARCHAR(12) NULL<br>value_integer BIGINT NULL<br>value_state VARCHAR(24) NOT NULL<br>value_origin VARCHAR(24) NOT NULL<br>source_unit VARCHAR(100) NOT NULL<br>source_currency VARCHAR(30) NOT NULL<br>source_scale VARCHAR(50) NOT NULL<br>scenario VARCHAR(12) NOT NULL | Unique: uq_canonical_fact_identity(report_version_id, period_id, metric_id, dimension_set_id)<br>Checks: chk_canonical_fact_value_state: (value_state = 'REPORTED_VALUE' AND value_integer IS NOT NULL) OR (value_state = 'ZERO_FALLBACK' AND value_integer = 0) OR (value_state = 'REPORTED_NULL' AND value_integer IS NULL); chk_canonical_fact_basis: (temporal_type = 'INSTANT' AND duration_basis IS NULL) OR (temporal_type = 'DURATION' AND duration_basis IN ('YTD','STANDALONE')); chk_canonical_fact_origin: value_origin IN ('SOURCE_REPORTED','ZERO_FALLBACK'); chk_canonical_fact_origin_state: (value_state = 'ZERO_FALLBACK' AND value_origin = 'ZERO_FALLBACK') OR (value_state IN ('REPORTED_VALUE','REPORTED_NULL') AND value_origin = 'SOURCE_REPORTED'); chk_canonical_fact_scenario: scenario IN ('ACTUAL','FORECAST','PLAN'); chk_canonical_fact_temporal: temporal_type IN ('INSTANT','DURATION') |
| canonical_financial_periods | period_id INTEGER NOT NULL PK<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>temporal_type VARCHAR(10) NOT NULL<br>start_year INTEGER NOT NULL<br>start_month INTEGER NOT NULL<br>start_day INTEGER NOT NULL<br>end_year INTEGER NOT NULL<br>end_month INTEGER NOT NULL<br>end_day INTEGER NOT NULL<br>months_length INTEGER NULL | Unique: uq_canonical_period_identity(company_id, temporal_type, start_year, start_month, start_day, end_year, end_month, end_day)<br>Checks: chk_canonical_period_months: months_length IS NULL OR months_length >= 0; chk_canonical_period_components: start_year > 0 AND end_year > 0 AND start_month BETWEEN 1 AND 12 AND end_month BETWEEN 1 AND 12 AND start_day BETWEEN 1 AND 31 AND end_day BETWEEN 1 AND 31; chk_canonical_period_month_length_semantics: (temporal_type = 'INSTANT' AND months_length = 0) OR (temporal_type = 'DURATION' AND (months_length IS NULL OR months_length > 0)); chk_canonical_period_order: start_year < end_year OR (start_year = end_year AND (start_month < end_month OR (start_month = end_month AND start_day <= end_day))); chk_canonical_period_temporal: temporal_type IN ('INSTANT','DURATION'); chk_canonical_period_range: (temporal_type = 'INSTANT' AND start_year = end_year AND start_month = end_month AND start_day = end_day) OR (temporal_type = 'DURATION' AND (start_year < end_year OR start_month < end_month OR start_day < end_day)) |
| canonical_identity_bindings | binding_id INTEGER NOT NULL PK<br>identity_kind VARCHAR(40) NOT NULL<br>external_identity VARCHAR(200) NOT NULL<br>internal_id INTEGER NOT NULL<br>approval_ref VARCHAR(200) NOT NULL FK->canonical_approvals.approval_ref (ON DELETE NO ACTION)<br>is_active BOOLEAN NOT NULL | Unique: uq_canonical_binding_external(identity_kind, external_identity) |
| canonical_ingestion_audits | ingestion_id INTEGER NOT NULL PK FK->ingestion_runs.ingestion_id (ON DELETE CASCADE)<br>records_accepted INTEGER NOT NULL<br>records_duplicate INTEGER NOT NULL<br>records_rejected INTEGER NOT NULL<br>error_code VARCHAR(80) NULL | Checks: chk_canonical_audit_counts: records_accepted >= 0 AND records_duplicate >= 0 AND records_rejected >= 0 |
| canonical_report_versions | canonical_report_version_id INTEGER NOT NULL PK<br>canonical_report_id INTEGER NOT NULL FK->canonical_reports.canonical_report_id (ON DELETE NO ACTION)<br>external_version_id VARCHAR(200) NOT NULL<br>version_number INTEGER NOT NULL<br>publication_datetime DATETIME NOT NULL<br>is_audited BOOLEAN NOT NULL<br>is_restated BOOLEAN NOT NULL<br>scenario_approval_ref VARCHAR(200) NOT NULL FK->canonical_approvals.approval_ref (ON DELETE NO ACTION)<br>source_identity VARCHAR(200) NOT NULL<br>revision_identity VARCHAR(200) NOT NULL<br>source_artifact_sha256 VARCHAR(64) NOT NULL<br>extraction_standard_id VARCHAR(200) NOT NULL<br>extraction_standard_approval_ref VARCHAR(200) NOT NULL FK->canonical_approvals.approval_ref (ON DELETE NO ACTION)<br>template_id VARCHAR(200) NOT NULL<br>template_version VARCHAR(100) NOT NULL<br>template_sha256 VARCHAR(64) NOT NULL<br>template_approval_ref VARCHAR(200) NOT NULL FK->canonical_approvals.approval_ref (ON DELETE NO ACTION)<br>extraction_owner VARCHAR(200) NOT NULL<br>supersedes_version_id INTEGER NULL FK->canonical_report_versions.canonical_report_version_id (ON DELETE NO ACTION)<br>created_at DATETIME NOT NULL | Unique: uq_canonical_source_revision(canonical_report_id, source_identity, revision_identity); UNNAMED(external_version_id); uq_canonical_report_version_number(canonical_report_id, version_number); UNIQUE(external_version_id)<br>Checks: chk_canonical_version_positive: version_number > 0 |
| canonical_reports | canonical_report_id INTEGER NOT NULL PK<br>external_report_id VARCHAR(200) NOT NULL<br>company_id INTEGER NOT NULL FK->companies.company_id (ON DELETE NO ACTION)<br>report_type_id VARCHAR(200) NOT NULL<br>title VARCHAR(300) NOT NULL<br>created_at DATETIME NOT NULL | Unique: UNNAMED(external_report_id); UNIQUE(external_report_id) |

### Ingestion and migration metadata

| Table | Columns: type, nullability, PK/FK | Unique, checks, ORM indexes |
|---|---|---|
| schema_migrations (runner-only) | version INTEGER NOT NULL PK<br>name VARCHAR(200) NOT NULL<br>applied_at DATETIME NOT NULL | No declared unique/check/index; created by _ensure_migration_table. |
| ingestion_runs | ingestion_id INTEGER NOT NULL PK<br>source VARCHAR(50) NOT NULL<br>started_at DATETIME NOT NULL<br>finished_at DATETIME NULL<br>status VARCHAR(20) NOT NULL<br>records_found INTEGER NULL<br>records_inserted INTEGER NULL<br>records_updated INTEGER NULL<br>records_failed INTEGER NULL<br>error_log VARCHAR NULL | No ORM UNIQUE, CHECK or secondary index declared. |

### Intentional metadata/version differences and migration-only objects

- forecast_versions and forecast_input_refs are defined on separate LegacyForecastBase metadata, created at v7 and dropped at v8. They are not part of current Base.metadata and must not be treated as current tables after successful v8.
- Clean v1-v8 models contain legacy Gregorian financial_periods, reports and facts. Canonical Jalali periods and facts are additive (canonical_financial_periods, canonical_financial_facts) and keyed to canonical report versions; do not merge or rename them.
- DerivedFinancialFactInput ORM has one nullable composite UNIQUE constraint, which does not prevent duplicate rows for nullable branches in SQLite. Clean migration v12 / historical v13 adds the actual branch-specific partial unique indexes uq_derived_input_normalized_source_role and uq_derived_input_derived_source_role. This is an intentional migration-only correction.
- Clean v4 installs uq_report_current_version (partial unique index). Clean v9 installs uq_company_ticker and partial uq_company_codal_symbol; these are migration-only objects and are absent from declarative model indexes.
- Migration v10 (historical v11) creates uq_market_daily_jalali_identity and uq_fx_jalali_identity as partial unique indexes; it also creates trg_market_jalali_identity_{insert,update}_complete and trg_fx_jalali_identity_{insert,update}_complete after preflight, and rebuilds FX tables for the approved rate_type vocabulary.
- Migration v11 (historical v12) installs six lifecycle/share triggers: trg_company_use_start_immutable, trg_company_use_start_no_delete, trg_share_observations_no_update, trg_share_observations_no_delete, trg_share_observation_insert_guard, and trg_share_observation_supersedes_guard.
- Migration v12 (historical v13) installs two derived-input partial unique indexes, Jalali validity INSERT/UPDATE triggers for market_daily, fx_rates, canonical period start/end, share effective date and software-use start, plus canonical period date-order INSERT/UPDATE triggers.
- Model FKs are authoritative for database FK targets/actions. Source model classes do not declare SQLAlchemy relationship() properties; no relationship declaration gap is claimed. No actual mismatch was established by this source-only matrix beyond the documented migration-only objects and separate legacy/canonical contracts.

### Review outcome

No additional concrete, safe BANK ORM/schema change was justified by this source review. Numeric conformance is covered in the dated section above. Existing admission/writer and temporal tests already exercise Decimal rounding, signed 64-bit limits, provenance, multi-period allocation and all-or-nothing admission; this review made no duplicate test suite. No tests, database inspection, or migration were run.

## PROMPT 4 completion note â€” 2026-12-03

The source-level matrix was checked for unresolved table constraint entries; `raw_financial_facts` and `ingestion_runs` now explicitly state that the ORM declares no secondary UNIQUE, CHECK or index constraints. The matrix's type legend distinguishes SQLAlchemy declarations from SQLite affinity/storage behavior. Migration-only objects and intentional legacy/canonical period and numeric differences remain documented separately.

Task 013 / DB-MIG-003 remains **PARTIAL**. This matrix is source evidence, not a fresh physical comparison; remaining gates are target-specific schema verification, reconciliation of proposed DB-DES-009 entities with implemented `canonical_*` tables, and owner acceptance. No source-level concrete BANK ORM defect met the prompt's safe-fix threshold. No ORM or schema change was justified; no database was accessed and no test was executed.

## PROMPT 5 ORM/schema source alignment — 2026-12-03

ORM declarations now include the controlled BANK report-type catalog, company/report template identity, immutable version rows, normalized worksheet/layout/range/header/column/span structures, and the nullable exact template-version FK on canonical report versions. Clean-install schema is migration 13; historical-v9 continuation is migration 14. The catalog migration adds transaction-scoped preflight and guards; no legacy report-type value is rewritten. Source declarations have not been compared with a database by the implementer. Owner-run migration/schema tests remain required, so Task 013 / DB-MIG-003 remains PARTIAL.


## PROMPT 6 source review — 2026-12-03

The owner supplied the PROMPT 6 implementation report in `reply.md`. Source review confirms that the catalog migration function is shared by clean-install migration 13 and historical-v9 continuation migration 14, and that the implementation now defines parent/child bounds guards, direct-parent-only `INHERIT` guards, and guards against adding local HEADER ranges or column slots to an inherited child. The repository materializes inherited child headers by reference and does not create child column slots for `PARENT` inheritance. The added tests cover representative invalid child bounds, invalid inheritance binding, inherited slot non-duplication, and trigger presence in both synthetic lineages.

**Two migration/schema acceptance issues remain:**

1. The new trigger DDL was added inside the already-numbered catalog migration function used by migrations 13 and 14. A database that has already recorded migration 13 or 14 will not replay that migration, so it will not receive newly added triggers merely because the migration function changed in source. A separate forward migration is required for already-migrated databases, with distinct clean and historical-v9 lineage numbering/names. Until then, the new guards are present only on databases where the catalog migration is executed after these source changes.
2. The parent-bounds trigger validates a SUBTABLE when that child is inserted or updated. It does not validate existing children when a TABLE parent's bounds are narrowed or otherwise changed. A parent update can therefore leave a child outside the parent's new bounds. Add a parent-update guard (or equivalent constraint strategy) and a regression test before claiming the parent/child bounds invariant is complete.

The design also requires extraction spans to be non-overlapping within a node/column, lie inside BODY ranges, and map to a defined owned or inherited slot (DB-DES-008 §2.8). Those semantics remain an explicit acceptance gate; the Prompt 6 changes described in `reply.md` do not establish them.

**Test evidence:** the 137-pass output appended to `reply.md` is the PROMPT 5 focused suite, not the PROMPT 6 command. PROMPT 6 tests remain unverified by owner execution. The agent reports AST syntax validation only; no test, migration, or database was run in this review.

**Disposition:** Task 013 / DB-MIG-003 remains **PARTIAL**. Required next work: add a forward migration for the new catalog guards on both lineages; guard parent-bound reductions; complete extraction-span semantic constraints; then obtain owner-run focused tests and target-specific schema comparison. No database was accessed or modified.


## PROMPT 7 source review and owner-run regression evidence — 2026-12-03

The owner supplied the PROMPT 7 implementation report and test output in `reply.md`. Source review confirms that the clean-install lineage now adds migration 14, `template_catalog_guard_hardening`, after catalog migration 13, while the historical-v9 continuation adds migration 15, `template_catalog_guard_hardening_after_legacy_v9`, after its catalog migration 14. The existing migration definitions remain in place. The new forward migration installs the catalog guards, including the TABLE-parent UPDATE guard, same-node/same-column span overlap guards, BODY containment guards, and effective local/direct-parent inherited slot checks.

The repository adds span validation for inclusive row intervals, BODY containment, effective OWN/INHERIT slot resolution, and same-node/same-column overlap. Tests cover parent-bound reduction, valid parent updates, child-bound validation, inherited-slot resolution without copied slots, span overlap and adjacency, BODY rejection, missing slots, and direct-SQL trigger behavior. Five implementation/test files were reported changed: `src/migrations/runner.py`, `src/ingestion/excel/template_repository.py`, `src/tests/test_template_catalog_repository.py`, `src/tests/test_historical_v9_recovery_lineage.py`, and `src/tests/test_migration_12_constraints.py`.

**Owner-run test evidence (separate executions):**

| Prompt | Focused test modules | Result |
|---|---|---:|
| PROMPT 6 | template catalog repository, historical-v9 lineage, Migration 12 constraints | **44 passed in 1,140.79s** |
| PROMPT 7 | historical-v9 lineage, template catalog repository, Migration 12 constraints | **46 passed in 14.29s** |

These are distinct test runs and are not additive evidence for a single suite. The PROMPT 7 result is the latest focused owner-run result. No test was executed by the agent in this review, and no physical database/schema comparison or migration execution was performed.

**Remaining acceptance gaps identified in source review:**

1. DB-DES-008 §9.2 further requires extraction targets to be uniquely owned across nodes within the same worksheet/template version. The new overlap checks are scoped to the same node and source column; cross-node overlap is not enforced by the repository or the new triggers.
2. The historical-v9 regression verifies that the new trigger names exist, but the behavioral parent-range and extraction-span assertions are exercised through the clean-install test fixture. Add behavioral coverage against a historical-v9 migrated fixture as well, as required by PROMPT 7.
3. Review and guard against later mutations to BODY ranges or effective column slots that could invalidate spans already stored. The current span triggers validate INSERT/UPDATE of spans; the source review did not establish equivalent protection when the referenced BODY range or slot definition is subsequently changed or removed.
4. The two required documentation files were not updated by the agent. This review records the implementation and remaining gates here and in Master Packet §9.71.

**Disposition:** Task 013 / DB-MIG-003 remains **PARTIAL**. The owner-run 46-pass result is positive focused regression evidence, but does not close cross-node ownership, historical-lineage behavioral coverage, mutation-after-span integrity, or physical schema acceptance. No task status or dashboard percentage is promoted. No database was accessed or modified.


## PROMPT 10 static integrity review — 2026-12-03

This review used the files present in the supplied ZIP. No implementation or test file was changed. The codebase already contains clean migration 15 `template_catalog_mutation_hardening` after clean migration 14, and Historical-v9 migration 16 `template_catalog_mutation_hardening_after_legacy_v9` after historical migration 15. The existing identifiers are preserved. The migration helper installs the same mutation-hardening function on both paths; this is source-level evidence only and does not establish physical schema state.

**Prompt 8 owner-run evidence (reported by the owner):** 50 passed in 17.20 seconds. This result is historical owner evidence and was not reproduced in this review. Prompt 7 evidence remains 46 passed in 14.29 seconds. No owner-run Prompt 10 result was present.

**Integrity review findings**

| Rule | Source-level enforcement observed | Regression evidence / remaining gap |
|---|---|---|
| Extraction span BODY and effective OWN/direct-parent INHERIT slot | Repository validation and SQLite span INSERT/UPDATE triggers; BODY and slot mutation guards | Existing tests include repository and direct-SQL coverage; test outcomes beyond the reported Prompt 7/8 owner runs are not asserted here. Full mutation matrix is not established by source inspection alone. |
| Same-node overlap and cross-node ownership | Repository validation plus SQLite INSERT/UPDATE cross-node triggers, scoped by worksheet/version and inclusive row overlap | Historical-v9 suite asserts cross-node trigger names; it does not behaviorally prove direct SQL overlap INSERT/UPDATE on the final Historical-v9 fixture. Add those behavioral cases, including adjacency and worksheet/version isolation. |
| BODY range and slot mutation | SQLite UPDATE/DELETE guards and corresponding repository methods are present | Multi-field slot UPDATE needs explicit proof that resulting slot identity/dependencies are preserved; current slot guard is keyed from OLD slot identity. Test node/source column changes together, safe replacements and harmless metadata changes. |
| Header binding mutation | SQLite UPDATE/DELETE guards and repository mutation methods are present | Coverage of combined binding changes and replacement semantics remains incomplete from the available source evidence. |
| Migration lineage/idempotency | Clean v15 and Historical-v9 v16 definitions; lineage test definitions check upgrade repeat and expected ledger/version | No migrations were executed. Trigger-name presence is not behavior proof. Atomic rollback and all mutation guards require owner-run tests. |

The archive did not include DB-MIG-003 implementation history beyond the two specified documentation files and relevant source/test files. No new migration is proposed from this static review: the required v15/v16 forward migrations are already present. No physical schema verification is claimed.

**Remaining acceptance gaps:** add behavioral direct-SQL INSERT and UPDATE ownership tests on the final Historical-v9 fixture; complete the combined slot-field and safe-replacement mutation matrix; obtain owner-run Prompt 10 tests; and perform the separately approved physical schema acceptance. Exact source locations include `src/tests/test_historical_v9_recovery_lineage.py` (lineage tests), `src/migrations/runner.py` (`_apply_template_catalog_mutation_hardening`, trigger DDL and migration list), and `src/ingestion/excel/template_repository.py` (slot mutation validation).

Task 013 / DB-MIG-003 remains **PARTIAL**. No tests, migrations, database operations or Git operations were performed for this review.

## Historical-v9 direct-SQL regression follow-up — 2026-12-03

The Historical-v9 final-schema test fixture is exercised through migration 16 in `historical_catalog_session`. Two additional regression definitions were added to `src/tests/test_template_catalog_repository.py`:

| Test | Direct behavior covered |
|---|---|
| `test_historical_v9_direct_sql_cross_node_span_guards_are_behavioral` | Rejects cross-node overlapping INSERT and UPDATE through direct SQL; verifies no partial row/state change after failure; accepts adjacent/self-update cases and confirms worksheet and template-version isolation. |
| `test_historical_v9_combined_slot_identity_mutation_is_rejected_with_inherited_span` | Attempts a combined `node_id` + `source_column_index` slot UPDATE through direct SQL; verifies the guard rejects it and preserves the original slot, inherited child binding, and span. The unique `(node_id, source_column_index)` identity prevents a replacement row from coexisting at the old identity, so this test establishes safe rejection rather than replacement-based allowance. |

This closes the specific source-level regression-definition gaps identified in the Prompt 10 review for Historical-v9 overlap INSERT/UPDATE and combined slot-field mutation. Existing clean-lineage coverage remains the evidence for template-version isolation; existing BODY tests continue to cover range invalidation and replacement behavior. No production code or migration definition was changed in this follow-up.

**Verification boundary:** tests were not run by the implementer/reviewer. Owner-run focused results are pending. No migration or database operation was executed, and no physical schema acceptance is claimed. Task 013 / DB-MIG-003 remains **PARTIAL** pending owner-run test results and separate physical schema acceptance.


## Owner-run Historical-v9 regression verification — 2026-12-03

The owner executed the focused command against the updated working tree:

`python -m pytest src/tests/test_template_catalog_repository.py src/tests/test_historical_v9_recovery_lineage.py -q`

**Result: 20 passed in 6.99s.** The run includes the two new Historical-v9 behavioral regressions described above and the existing tests in both selected modules. The cross-node overlap direct-SQL INSERT/UPDATE guards and combined Slot identity mutation rejection with inherited-span preservation therefore have passing focused-test evidence.

This result is not a full-suite result and does not constitute physical schema acceptance on a persistent database. No migration or database operation is reported for this test run. Task 013 / DB-MIG-003 remains **PARTIAL** pending the separately required physical schema acceptance and remaining acceptance criteria.



---

### Absorbed: DB_TEST_001_MODEL_MIGRATION_TESTS.md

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

