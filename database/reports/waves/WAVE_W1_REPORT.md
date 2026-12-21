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
- `database/DB_MIG_003_TASK_ARCHITECTURE_AND_EXECUTION_PROMPT_V1.md` — Task 013 Outcome, AC1–AC6, dependencies and safety.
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
F-02 through F-04, lineage/ledger alignment and test evidence are covered by the current parity test source and migration histories. F-01 is different: three FK declarations were added through Migration 2's legacy ALTER path without physical SQLite FK metadata. A complete forward-only retrofit proposal is now recorded in database/DB_MIG_003_TASK_ARCHITECTURE_AND_EXECUTION_PROMPT_V1.md §10. It specifies exact FK actions, clean-v20/historical-v9-v21 versions, fail-closed orphan preflight, data/index/trigger/extension-column preservation, transaction/ledger atomicity and verification tests. The owner selected option 1 on 2026-12-17; source implementation is recorded in the later F-01 implementation section. No operational migration is authorized.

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

The former standalone `DB_MIG_003_TASK_ARCHITECTURE_AND_EXECUTION_PROMPT_V1.md` is consolidated here. Task 013 / DB-MIG-003 is DONE (AC1–AC6) under Master Packet §9.257. Its accepted scope was integrity parity across ORM metadata, clean-install and historical-v9 migration lineages, and direct-SQL behavior:

- **F-01:** owner-approved forward-only FK retrofit; Migration 2 immutable; fail-closed orphan preflight; preserve rows, schema objects and sequences; verify exact FK metadata and `foreign_key_check`.
- **F-02:** reject six NULL/SQL-UNKNOWN integrity variants on INSERT and UPDATE, with valid controls, across metadata and both lineages; preflight and idempotency required; no data rewriting.
- **F-03:** CanonicalApproval server-default parity (`is_active=1`, `scope_json='{}'`) between metadata and migration schemas.
- **F-04:** direct-SQL Jalali date enforcement parity for `market_daily` and `fx_rates` across both lineages, including incomplete/impossible dates and leap boundaries.
- **AC5–AC6:** exact migration names/ledgers/docs aligned; owner-run evidence accurately recorded.

Final owner evidence: eight-module W1 run **198 passed / 0 failed in 1037.62s** plus separate rollback-interruption test **1 passed**. This evidence is scoped to the tested revision; later migration heads require their own verification. No operational database migration is authorized by this contract. The detailed historical design and command are retained in the Master Packet/W1 reconciliation record, not as a separate prompt file.
