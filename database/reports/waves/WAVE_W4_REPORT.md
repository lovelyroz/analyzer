# W4 — Migration and installed-environment evidence

**State:** OPEN — TASK OUTCOMES NOT YET COMPLETE; OPERATIONAL SAFETY / TASK ACCEPTANCE GAPS REMAIN  
**Member Tasks:** 011, 012, 005  
**Purpose:** Reconcile migration plan/implementation against owner-supplied read-only environment evidence; no agent-run migration.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 5 / 5 |
| Reconcile checklist | 6 / 6 |
| Task AC inventory | Tasks 005/011/012: narrative task scopes and migration plan gates; no complete numbered Master Packet AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 011 | PARTIAL | NOT BASELINED | No numbered Master Packet AC set | Configured local SQLite target is inventoried at historical-v9 v13. Forecast output tables are absent on this target; Migration 17/18 rebuild preservation and isolated v14–v20 rehearsal remain open. |
| 012 | PARTIAL | NOT BASELINED | No numbered Master Packet AC set | Configured local DB confirms historical-v9 ledger through v13 with valid integrity/FK checks. Current source continues through v20; isolated v14–v20 rehearsal/acceptance remains open. |
| 005 | PARTIAL | NOT BASELINED | No numbered Master Packet AC set | Owner supplied read-only inventory for the configured local DB: resolved path, SQLite 3.45.3, historical-v9 ledger v1–v13, full DDL/PRAGMA/counts, FK check clean and integrity_check `ok`. Other environments / live application-connection identity are not established. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against Master Packet and Task Checklist Register.
- [x] Reconcile available scope: Task 005 installed-data/environment audit; Task 011 forward migration/data compatibility plan; Task 012 approved migration implementation. No numbered Master Packet AC denominator is fabricated.
- [x] Verify dependency order: Task 005 target inventory gates Task 011 target-specific plan; Task 011 plan/approval gates Task 012 rollout. Read-only source discovery can proceed without database access.
- [x] Identify owner evidence: §9.59 recovery/restoration through v13 and §9.60 numeric-storage audit; current runner now defines clean v1–19 and historical-v9 v10–20.
- [x] Classify the new source risks: Migration 18/19 drops forecast tables without populated-row preflight; Migration 17/18 performs a specialized SQLite root-table rebuild; later v14–v20 runtime acceptance is not evidenced.
- [x] Freeze the read-only Wave Contract and consolidate the Owner Request Package.

## DELIVERY checklist
- [x] Execute coordinated review of Task 005 owner evidence, Task 011 plan and Task 012 migration source/lineage as one batch.
- [x] Verify current runner names/endpoints and owner-recorded v13 recovery boundary.
- [x] Extend the forward migration plan with v13–v19 clean / v14–v20 historical source delta and explicit data-preservation gates.
- [x] Update Master Packet descriptive evidence and DATABASE_CURRENT_STATE without changing formal Task statuses or dashboard counts.
- [x] Prepare one consolidated owner-run regression command and separate owner-only read-only inventory request; agent did not run either.

## RECONCILE checklist
- [x] Update each Task's checklist state and evidence in گزارش موج مربوط در `reports/waves/`.
- [x] Leave Task percentages unchanged because complete formal AC denominators are not registered.
- [ ] Recalculate Wave % only after authoritative denominator reconciliation.
- [x] Reconcile the complete W4 regression module set against the successful W2 owner partitions (7/7 modules covered; 324 passed / 0 failed overall; 2026-12-15). No duplicate W4 test run is required.
- [x] Record target-inventory, migration18 data-disposition, migration17 rebuild and later-lineage blockers.
- [x] Update Master Packet descriptive source facts and current-state summary while preserving formal PARTIAL statuses; append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 005 | Configured local DB inventory received in `temp.md`: `D:\\winprojects\\analyzer\\tehran_stock.db`, SQLite 3.45.3, journal `delete`, ledger v1–v13, DDL/PRAGMA/counts, FK violations `[]`, integrity `ok`. No other environment or live application-engine connection was evidenced. | Remaining environment identity / deployment acceptance. | Partially evidenced |
| 011 / Migration 18 clean, 19 historical | Both `forecast_versions` and `forecast_input_refs` are ABSENT on the inventoried local target; no rows exist there to retain. Other targets remain unknown. | Per-target destructive-operation approval. | Local target evidenced; others pending; no run authorized |
| 011 / Migration 17 clean, 18 historical | Provide target-specific rehearsal evidence for company_table_template rebuild, trigger/index/FK preservation and before/after FK-violation comparison. | Safe SQLite rebuild acceptance. | Owner evidence required |
| 012 | Provide owner-run isolated rehearsal and final ledger/schema evidence for clean v14–v19 and historical-v9 v14–v20, tied to exact source revision. Existing §9.59 proves restoration only through v13. | Full approved migration implementation acceptance. | Owner evidence required |

## Owner inventory received — configured local SQLite target (2026-12-15)

The owner ran `src/scripts/inspect_database_migration_state.py` from `D:\\winprojects\\analyzer`. The script opened the configured relative SQLite URL in read-only mode (`query_only=1`) and reported the resolved file `D:\\winprojects\\analyzer\\tehran_stock.db`, SQLite **3.45.3**, journal mode `delete`, and a contiguous schema ledger through **historical-v9 v13**. The DDL and table/column/FK/index inventory were emitted; `PRAGMA foreign_key_check` returned `[]` and `PRAGMA integrity_check` returned `['ok']`.

Data snapshot: `companies` 1, `industries` 7, `financial_metrics` 8, `financial_periods` 2, `reports` 2, `report_versions` 2, `ingestion_runs` 2, and `raw_financial_facts` 505. All inventoried canonical report/fact/provenance/approval/share-history tables have zero rows; normalized facts and Market/FX tables are also empty. `forecast_versions` and `forecast_input_refs` are absent. This shows the local database still contains legacy raw facts and has not populated the canonical writer tables; it is not evidence of production ingestion or canonical data migration.

The three `unexpected_version_names` warnings are **false positives from the inspection script's clean-lineage-only expected-name map**. `src/migrations/runner.py` explicitly supports a historical-v9 path: v9 `codal_excel_source_metadata`, followed by v10–v13 `*_after_legacy_v9` entries. The observed ledger exactly matches that historical-v9 prefix; no ledger anomaly is indicated by these three warnings. The inventory is at v13, so no v14–v20 migration is shown as applied.

The output identifies the configured database file from the static URL and launch working directory; it does not capture `PRAGMA database_list` from the application's live SQLAlchemy engine or establish any additional deployment environment. No migration or write operation was run.

## Consolidated owner verification request

The seven modules in the command below were already executed successfully as part of the owner's three W2 partitions. Exact module overlap: Part 1 — `test_historical_v9_recovery_lineage.py`, `test_migration_12_constraints.py`, `test_schema_integrity_parity.py`, `test_stage1_database_integrity.py`; Part 2 — `test_canonical_writer.py`; Part 3 — `test_template_catalog_repository.py`, `test_excel_template_catalog.py`. All seven passed within the reported **324 passed / 0 failed** W2 run. This satisfies W4's regression-test execution evidence; do not rerun them merely to change `--basetemp` or command grouping.

The original standalone command is retained below as the W4 test inventory/reference, not as a pending request.

Run once from the repository root in PowerShell only if a later code change affects these modules:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w4 src\tests\test_historical_v9_recovery_lineage.py src\tests\test_migration_12_constraints.py src\tests\test_schema_integrity_parity.py src\tests\test_stage1_database_integrity.py src\tests\test_template_catalog_repository.py src\tests\test_excel_template_catalog.py src\tests\test_canonical_writer.py
```

This command covers historical-v9 continuation, migration 12/nullable guards, template-catalog migrations 13–17, and canonical writer regressions. It does not execute migrations or inspect any installed database. Separate owner-run read-only inventory is required per DB_MIG_001 plan §3. The agent did not run this command.
## Evidence and changed files
- **Evidence:** Master Packet §§9.56–9.60 (owner staging/recovery/restore and numeric audit); current runner migration list; DB_MIG_001 plan and its current-source addendum; DATABASE_CURRENT_STATE; current historical-v9/clean migration tests.
- **Changed files:** W4 report; DB_MIG_001 plan addendum; Master Packet descriptive entries for Tasks 002/004/005/008/010/011/012/027; 12_Database_Architecture_V1.1.md migration snapshot; DATABASE_CURRENT_STATE; TASK_CHECKLIST_REGISTER; Work Log.
- **Verification boundary:** Static source/document review only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database actions were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed W4 read-only migration/environment reconciliation. Updated plan to current clean v1–v19 and historical-v9 v10–v20, identified Migration 18/19 forecast-table drop without row preflight and Migration 17/18 root-table rebuild gates, recorded owner v13 evidence boundary, and synchronized Master Packet/current-state descriptions without changing formal statuses. | DB_MIG_001 plan addendum; current runner; Master Packet §§9.59–9.60; DATABASE_CURRENT_STATE. | NOT BASELINED — no formal numbered AC denominator |


## W4 owner regression evidence reused from W2 — 2026-12-15

The complete W4 seven-module regression set is an exact subset of the owner's successful W2 three-part run. Coverage is:
- Part 1: `test_historical_v9_recovery_lineage.py`, `test_migration_12_constraints.py`, `test_schema_integrity_parity.py`, `test_stage1_database_integrity.py` — included in **116 passed / 0 failed**.
- Part 2: `test_canonical_writer.py` — included in **84 passed / 0 failed**.
- Part 3: `test_template_catalog_repository.py`, `test_excel_template_catalog.py` — included in **124 passed / 0 failed**.

Therefore all seven W4 regression modules have successful owner-run evidence, within the aggregate **324 passed / 0 failed** across 19 unique modules. No second execution of the same seven modules is requested. This evidence does not establish installed database state or approve migrations.

**W4 next gate:** owner-run read-only inventory for every configured environment, followed by explicit data disposition for `forecast_versions` / `forecast_input_refs`, target-specific rebuild-preservation evidence for `company_table_template`, and isolated rehearsal evidence for clean v14–v19 / historical-v9 v14–v20. No migration execution is authorized by this report.


## W4 focused forecast-trigger dependency regression follow-up — 2026-12-15

After the owner reported two fixture failures in the new INSERT-trigger cases, the test DDL was corrected: SQLite trigger bodies now use explicit target columns and VALUES rather than unsupported `INSERT ... DEFAULT VALUES`. The implementation in `src/migrations/runner.py` was unchanged in this corrective step. The owner reran:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_forecast_trigger src\tests\test_stage1_database_integrity.py
```

Result: **16 passed / 0 failed in 1.25s** (owner-reported, 2026-12-15). This confirms the focused stage-1 integrity module, including the external trigger dependency cases, passes against the current test checkout. It is not a full W4 migration rehearsal and does not establish installed-schema safety, migration 17/18 rebuild preservation, or clean/historical-v9 v14–v20 execution. Tasks 005/011/012 remain PARTIAL; W4 remains OPEN; acceptance remains NOT BASELINED.


## W4 Migration 17/18 rebuild-preservation hardening — 2026-12-15

The direct review identified a real schema-object preservation gap in the shared BANK template root rebuild, used by clean-lineage Migration 17 and historical-v9 Migration 18. The rebuild previously recreated only migration-owned indexes/triggers; arbitrary SQL indexes and triggers attached to `company_table_template` could be dropped with the old table. The implementation in `src/migrations/runner.py` now snapshots and restores caller-created SQL indexes/triggers, verifies copied row count and `template_id` identity set, verifies the exact post-rebuild FK definitions, and fails closed on unsupported legacy columns, CHECK/UNIQUE constraints, FK definitions, or reserved object-name collisions. A regression was added to `src/tests/test_template_catalog_repository.py` for custom index preservation and behavioral custom-trigger preservation.

Code commits: runner cumulative hardening `7f4de583df20aada2fe1e2e1cdace156a57a0789` (with preceding incremental commits `cae7559ffbc34b1e5fe5f70ade75e58e557ab5b8`, `b8f4fca9be1322fa59da8d266bdcce654678211a`, `48f45a69f995e2ed6033bdb3720ddeac56cbc3bf`, `a7b4dae2a7292727e9308cb996e9dd14bbb775ce`); regression test commit `7a438d703077b270aea91e78b0b7cc7749b0ad93`. Each changed file was refetched and exact-content verified after update. **Tests have not yet been run by the owner**; do not treat the regression as passing. This code-level hardening does not replace isolated clean v14–v19 / historical-v9 v14–v20 rehearsals, does not inspect or write the operational DB, and does not close W4. Tasks 005/011/012 remain PARTIAL; W4 OPEN; acceptance NOT BASELINED.


## W4 owner verification — template rebuild preservation regression (2026-12-16)

Owner ran the focused test command for `test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk` in `src/tests/test_template_catalog_repository.py`. Reported result: **1 passed / 26 deselected in 35.41s**. This confirms the specific legacy-root rebuild regression scenario, including custom index retention, custom trigger behavior, retained version linkage, and no FK violations as asserted by that test. It does not establish the full migration path for both lineages, rollback/failure-path coverage, or installed operational database safety. The owner did not report a full module run. W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.


## W4 rollback/fail-closed regression added — 2026-12-16

Added `test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails` in `src/tests/test_template_catalog_repository.py`. The test injects a deterministic SQLite authorizer denial specifically when the rebuild replays a snapshotted custom trigger, forcing failure after the replacement table has been created and renamed. It then asserts the original legacy columns and row values are restored, the custom trigger definition remains, the temporary replacement table is absent, and the connection's original `PRAGMA foreign_keys=ON` state is restored. This is a test addition only; owner execution is pending. Code commit: `ab542ce129259b5dcd7ea063b8af66b24c010765`; file refetched and exact-content verified. W4 remains OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## W4 owner verification — atomic template rebuild rollback (2026-12-16)

Owner ran both focused regressions together in `src/tests/test_template_catalog_repository.py`: **2 passed / 26 deselected in 77.35s**. This confirms the targeted preservation case and the injected custom-trigger-restore failure rollback case, including restoration of the original legacy schema/data, custom trigger, absence of the temporary replacement table, and restoration of the FK pragma as asserted by the tests. This remains focused helper-level evidence, not a full clean v14–v19 or historical-v9 v14–v20 migration rehearsal, nor evidence about the installed operational DB. W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.

## W4 historical-v9 end-to-end rehearsal strengthened — owner run pending (2026-12-16)

Extended `test_historical_v9_metadata_lineage_continues_forward_without_losing_columns` to stop the disposable historical-v9 database at version 18, seed actual Forecast output tables and a `forecast_input_refs` row, add an unrelated sentinel table/row, then resume through versions 19–20. The assertions now verify Forecast output removal, preservation of the unrelated sentinel, retention of legacy source metadata, complete expected lineage ledger, and final catalog/schema markers. This exercises the historical-v9 version-19 removal rather than allowing it to pass as a no-op because Forecast tables were absent after historical v8. Test change commit `e98b600c20376a0f0bddfdfb2e1543929650cf82`; refetched and exact-content verified. Owner test execution is pending; no pass is claimed. No operational database or migration was run.

## W4 owner verification — lineage rehearsal partitions (2026-12-16)

Owner ran the selected historical-v9 and clean-lineage migration rehearsal tests together with the stage1 integrity module: **3 passed / 17 deselected in 22.79s**. The three selected tests passed, including the strengthened historical-v9 v18→v20 rehearsal with actual Forecast output rows and unrelated sentinel preservation, plus the selected clean-lineage checks. This is focused disposable-database evidence; it does not establish live installed-schema/connection identity, all production environments, or rollout authorization. W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.


### Migration 19/20 — nullable integrity guard review (2026-12-16)
- Reviewed clean-install Migration 19 and historical-v9 Migration 20: both call the same nullable guard helper; it performs schema/column checks and all six existing-data preflights before installing 12 INSERT/UPDATE triggers inside one SQLite transaction. No table rebuild occurs, so pre-existing indexes, unrelated triggers, foreign keys, and row data are not rewritten by this migration.
- Found a concrete fail-open case: CREATE TRIGGER IF NOT EXISTS silently accepted a pre-existing trigger that occupied a migration-reserved name but had different SQL. That could leave required guards absent while migration was recorded successful.
- Hardened src/migrations/runner.py: generate expected DDL for all 12 guards; compare any pre-existing reserved-name trigger against expected SQL in the same transaction; reject mismatches before installing missing guards; accept exact existing guards for idempotent reruns; create only missing guards.
- Added test_nullable_integrity_preflight_rejects_conflicting_reserved_trigger_without_partial_install in src/tests/test_schema_integrity_parity.py.
- Source commits: runner 0efc97535cb11da21deaf7e11f5d09ba7866d991; regression test e3dfcbdd8dc3ad0c9ed1b1cb2969d69f2e035464. Both files refetched and exact content verified.
- Owner verification pending. No pytest was run by the assistant; no operational database was opened or migrated. W4 remains OPEN and the task remains PARTIAL.


### Owner verification — nullable guards (2026-12-16)
- Owner ran `src/tests/test_schema_integrity_parity.py` with `--basetemp .pytest_w4_nullable_guards`: **50 passed, 0 failed** in 1256.58s. This includes the new reserved-trigger collision regression, the existing preflight/no-partial-install case, idempotence, valid-row acceptance, and the module's other parity tests.
- Owner ran `src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py -k "historical_v9_metadata_lineage_continues_forward_without_losing_columns or clean_install_lineages or nullable"` with `--basetemp .pytest_w4_nullable_lineages`: **1 passed, 19 deselected** in 61.58s. The selected test is the strengthened historical-v9 continuation test; this command did not select a separately named clean-install-lineage test. Earlier owner verification of selected clean/historical lineage checks remains recorded above.
- Nullable guard code and its new collision regression are now owner-verified by the 50-test module run. The narrower lineage command provides one historical-v9 test pass only; it is not evidence that every clean and historical lineage scenario has been rerun.
- No operational DB migration was performed. W4 remains OPEN; Tasks 005/011/012 and their independent evidence/acceptance criteria remain outstanding.


## W4 Task 005 — read-only inspector lineage classification hardened (2026-12-16)

- Reviewed the existing `src/scripts/inspect_database_migration_state.py` used for owner-provided SQLite inventory.
- Found that the inspector compared only clean-lineage migration names for versions 9–11, producing false-positive warnings for a valid historical-v9 database.
- Replaced the partial clean-only map with complete known clean v9–v19 and historical-v9 v9–v20 migration-name maps. The inspector now classifies from the exact version-9 ledger entry, compares subsequent names only against that lineage, and reports UNKNOWN rather than guessing when v9 is absent, duplicated, or unrecognized.
- Added `src/tests/test_inspect_database_migration_state.py` with clean, historical-v9, and unknown/ambiguous classification cases.
- Source commit: `793247f468f508f10eceaf3d5e89451fc259d0de`; test commit: `2d654c9a000660a6f0cc837d5441dae10ec2e440`. Both files were refetched and exact-content verified.
- Owner-run test and fresh inventory output are pending. The script still reads only the static `DATABASE_URL` assignment from `src/core/database.py` and resolves its relative path against the supplied working directory; this does not prove the live application process connection or enumerate external deployment overrides/environments.
- No database was opened, no migration was run, and no operational data was changed by this work. W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.


## W4 Task 005 — owner verification of lineage-aware inventory (2026-12-16)

Owner supplied `temp.md` with the focused test and read-only inventory output:

- `src/tests/test_inspect_database_migration_state.py`: **3 passed in 0.47s**.
- Working directory: `D:\\winprojects\\analyzer`; configured URL: `sqlite:///./tehran_stock.db`; resolved file and `PRAGMA database_list` both identify `D:\\winprojects\\analyzer\\tehran_stock.db`.
- SQLite 3.45.3; `query_only=1`; journal mode `delete`; file size 688,128 bytes; last modified 2026-12-01 15:38:02 UTC.
- Migration ledger is contiguous v1–v13 and correctly classified `HISTORICAL_V9`; no missing/duplicate/invalid versions, and `unexpected_version_names=[]`.
- `PRAGMA foreign_key_check` returned no violations; `PRAGMA integrity_check` returned `ok`.
- `raw_financial_facts` has 505 rows; both `source_sheet` and `source_column_header` are populated for all 505. `reports` and `report_versions` each have 2 rows; `ingestion_runs` has 2; `industries` has 7.
- `forecast_versions` and `forecast_input_refs` are absent from this inspected file. The 2 report rows both use `CODAL_XLSX_TEMP_TEST` as `report_type`.
- Canonical and share-history structures are present but their inspected tables are empty; Market/FX tables are present and empty. The output also confirms Jalali identity indexes and validation/identity triggers are installed.

**Evidence boundary:** this verifies one configured local file reached through a statically declared URL and the supplied working directory. It does not prove that a running application process uses this exact connection, discover environment-variable/launcher overrides, or inventory other deployment targets. Therefore Task 005 remains PARTIAL. The Forecast tables are absent in this one target, but this observation alone is not the owner's explicit per-target retention/deletion decision required by Task 011. Full disposable clean v14–v19 and historical-v9 v14–v20 rehearsals remain outstanding under Task 012. No migration or database write was performed.


## W4 — final nullable-guard lineage rerun and database-scope confirmation (2026-12-16)

Owner reran the selected migration-lineage regressions after the final nullable-guard hardening:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_final_lineages src\tests\test_stage1_database_integrity.py src\tests\test_historical_v9_recovery_lineage.py -k "clean_install_migrations_reach_version_eighteen_without_forecast_tables or clean_v17_final_migration_preserves_source_sentinels or historical_v9_metadata_lineage_continues_forward_without_losing_columns"
```

Result: **3 passed, 17 deselected in 42.87s**. This verifies the three selected disposable-SQLite paths: clean-install migration path without Forecast output tables, clean v17 final-migration sentinel preservation, and historical-v9 continuation with Forecast output tables/input references present before their removal. It is not evidence of a migration against the operational database, nor a substitute for any broader rehearsal gate not represented by these selected tests.

Owner explicitly confirms the application has **one database only** and that the main application will **not** be used for development. The previously inventoried configured target is therefore the sole application database in the declared scope; development/test migration checks use isolated disposable fixtures, not a second application development database. The static inventory and owner scope confirmation together establish the declared target count, while the inventory remains a read-only observation of the configured local file.

Status reconciliation: Task 005's target-count/scope question is resolved for the declared application scope; retain the caveat that the inventory script does not independently prove a live process's connection identity. Task 011's sole inspected application database has no `forecast_versions` or `forecast_input_refs` tables and thus no Forecast output rows in that target; the disposable historical-v9 regression separately verifies removal when such legacy tables and linked input rows do exist. Task 012 remains PARTIAL pending any remaining full-lineage rehearsal criteria beyond the three selected regressions. W4 remains OPEN; no operational migration or write was performed.


## W4 Task 012 — clean-lineage data-backed Migration 17 boundary test added (2026-12-16)

A review of the current owner-run evidence found a specific gap: the clean-lineage v16→v19 run had a fresh-install completion test and a separate v17→v19 Forecast-drop/sentinel test, while the custom-index/custom-trigger/FK/data-preservation rebuild regression invoked the Migration 17 helper directly against a constructed legacy schema after reaching v19. Those tests did not yet combine the actual clean migration boundary with pre-existing root/version rows and caller-created schema objects.

Added `test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects` to `src/tests/test_template_catalog_repository.py`. It:
- upgrades a disposable clean database through v16 and pauses before Migration 17;
- seeds BANK companies, a legacy company-scoped template root row and its linked template-version row;
- adds a caller-created index and INSERT audit trigger on `company_table_template`;
- resumes the actual clean lineage through v19 twice;
- asserts the legacy row is transformed to COMPANY scope without losing identity, the linked version row remains, the custom index and trigger survive and the trigger remains behaviorally active, the full v1–v19 ledger matches the runner, Forecast output tables are absent, and `PRAGMA foreign_key_check` is empty.

The test file was committed and refetched with exact-content verification. Source/test commit: `3b2967e5e52705c1513fc094a11fb207be3b9eaf` (initial test commit `483b3b84e35d3c4c3079770772daaecc60d0cad2` was superseded by the fixture correction).

**Owner verification pending.** Suggested command:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_clean_lineage_rebuild src\tests\test_template_catalog_repository.py -k clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects
```

This closes a test-design gap only after the owner run passes; it does not authorize or execute a migration against the configured application database. Task 012 remains PARTIAL and W4 OPEN pending owner verification and any other formal exit criteria.


### Task 012 — owner run exposed and corrected a test expectation (2026-12-16)

Owner executed the new clean-lineage Migration 17 test. Result: **1 failed, 28 deselected in 35.88s**. The migration path itself reached v19 and the failure was at the final assertion for the original root row's `created_by` value.

Cause: the fixture creates an `AFTER INSERT` custom audit trigger and inserts a *second* template row to prove the trigger survived and remains active. The original seeded row is intentionally not updated, so its `created_by` must remain `before-v17`; the assertion incorrectly expected `after-v17`. This was a test expectation defect, not evidence of a migration failure.

Corrected the assertion to expect the original row's preserved value `before-v17`. Source commit `c83e8a9c6ead062fc73f5f8c40f07c328a46b81c`; refetched and exact-content verified. **The corrected test has not yet been rerun by the owner.** Task 012 remains PARTIAL and W4 OPEN until rerun passes.


### Task 012 — corrected clean-lineage Migration 17 regression passed (2026-12-16)

Owner reran the corrected test:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_clean_lineage_rebuild src\tests\test_template_catalog_repository.py -k clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects
```

Result: **1 passed, 28 deselected in 40.15s**. This verifies the actual disposable clean v16→v19 path with a pre-existing company-scoped template root and linked version, caller-created index and INSERT trigger, trigger behavior after rebuild, idempotent second upgrade, exact migration ledger, no Forecast output tables, and no FK violations, as asserted by the test. It does not constitute a migration of the configured operational database or prove untested deployment-specific conditions.

The previously recorded initial failure was an incorrect test expectation and is superseded by this passing corrected run. Task 012 still requires reconciliation against its complete formal exit criteria; W4 remains OPEN until all criteria and owner-only gates are satisfied.


### Task 012 — cross-lineage rehearsal evidence reconciled (2026-12-16)

The corrected clean-lineage data-backed Migration 17 test passed in the owner run: **1 passed, 28 deselected in 40.15s**. Combined with the earlier owner run of the strengthened historical-v9 continuation test (**1 passed** within the 1 passed / 19 deselected filtered command) and the selected clean/historical lineage checks (**3 passed, 17 deselected in 22.79s**, before the final nullable-guard hardening), plus the post-hardening three-path rerun (**3 passed, 17 deselected in 42.87s**), the repository now has owner-run isolated evidence for:
- clean lineage through v19, including the actual v17 table rebuild with populated root/version data and caller-created index/trigger;
- historical-v9 continuation through v20, with actual Forecast output/input rows present before the v19 drop and unrelated/source-metadata sentinels preserved;
- nullable guard migration behavior at the end of both lineage implementations through the dedicated parity and lineage regression runs.

This closes the previously identified *test coverage gap* for clean v17 rebuild in a full clean forward path. It does not by itself close the Task's operational rollout/backup/rollback acceptance, owner approval boundaries, or formal original-AC reconciliation. No operational database migration was run. Task 012 remains PARTIAL; W4 remains OPEN.


## W4 / Task 012 — operational migration, backup, rollback and recovery protocol (design review, 2026-12-16)

### Source-level finding

`MigrationRunner.upgrade()` calls `migration.apply(engine)` and then inserts that migration's `schema_migrations` row in a separate `engine.begin()` block. There is no single transaction spanning the entire upgrade or the apply-plus-ledger pair. A process interruption between those steps can leave changed schema/data with an old ledger. Therefore an interrupted migration is a STOP condition: do not blindly rerun, manually edit the ledger, or attempt a downgrade. Preserve the failed database as evidence and recover from a separately verified whole-file backup unless a migration-specific repair has been designed and approved.

### Required operational sequence (not yet executed)

1. **Freeze and identify the target.** Confirm the exact resolved `tehran_stock.db` path from the intended application working directory; record SQLite version, journal mode, complete migration ledger and lineage (historical-v9 v1–v13 currently inventoried), file size/hash, schema-object inventory, row counts and integrity/FK results. Stop if the path, lineage, or ledger differs from the approved preflight. The relative `sqlite:///./tehran_stock.db` URL makes working directory material.
2. **Quiesce all writers.** Close the application and every process that can write to this one application database. Confirm no active connection. Never delete `-wal`, `-shm`, or `-journal` files to force progress. A non-empty sidecar, lock, or unknown writer is a STOP condition. The inspected target uses DELETE journal mode, but the actual mode must be rechecked immediately before each operation.
3. **Create an immutable pre-migration backup.** Prefer SQLite's online backup API into a new, exclusive destination outside the repository and on a separately protected storage location. Do not overwrite an earlier backup. Close both connections, compute SHA-256, then reopen the backup read-only and require `PRAGMA integrity_check = ok`, empty `PRAGMA foreign_key_check`, the exact pre-migration ledger/lineage, and matching table/data snapshots for the declared preservation scope. Record source and backup paths, timestamp, byte size, hashes and verification output. A raw filesystem copy is acceptable only after all connections are closed and sidecars are absent/settled; the SQLite backup API is the preferred method.
4. **Rehearse against a fresh disposable candidate.** Create a new candidate from the verified backup using the SQLite backup API; never use the source, original backup, or prior candidate as a migration target. Run the exact current source lineage on the candidate only. For the inventoried historical-v9 target, expected endpoint is v20; clean lineage rehearsal endpoint is v19. Verify exact ledger names/order, `integrity_check`, `foreign_key_check`, expected tables/indexes/triggers/FKs, preservation snapshots for all retained tables, and explicit absence/disposition of Forecast output tables. Re-run upgrade on the candidate to establish idempotent no-op behavior. Preserve candidate and logs as evidence.
5. **Owner authorization gate.** No target migration may start until the owner has reviewed the exact target path/lineage, source version, backup hash and successful backup verification, candidate rehearsal report, expected schema/data deltas, maintenance window and rollback operator. Authorization must be explicit for that specific target and run; prior authorization for the 2026-12-01 v13 recovery does not authorize v20.
6. **Apply once to the application target.** Keep the application closed. Use a reviewed, lineage-aware invocation with explicit target path; do not rely on an implicit current working directory. The repository currently contains a historical-v9 recovery/audit/restore workflow pinned to the 2026-12-01 v13 candidate and fixed historical hashes. That script is evidence of the prior controlled recovery, **not** a reusable v20 rollout/rollback command. A general guarded v19/v20 production runner has not been established by this review.
7. **Post-migration acceptance.** Before reopening the application, verify exact target path and final ledger (historical-v9 v20), SQLite integrity, FK check, schema object inventory, required indexes/triggers/FKs, preserved table row counts/data snapshots, expected Forecast disposition, and critical read-only application queries. Save logs and before/after hashes. Any unexplained delta is STOP; do not reopen the application.
8. **Rollback/recovery.** On any failed preflight, interrupted migration, ledger/schema mismatch, integrity/FK failure or unexplained data delta: stop all writers and preserve the failed post-attempt DB under a new non-overwriting evidence name. Do not downgrade the schema or edit `schema_migrations`. Restore only the verified pre-migration backup: stage a copy beside the target on the same volume, verify its hash and read-only integrity/FK/ledger checks, then use an atomic same-volume replacement while all connections remain closed. Reopen the restored target read-only and repeat hash, ledger, integrity, FK and preservation checks. Keep the failed DB and immutable backup; never delete them as part of rollback.
9. **Recovery acceptance drill.** Before any operational migration, demonstrate the backup and restore procedure end-to-end on a disposable copy: create backup, migrate candidate, simulate a failed acceptance gate, restore the backup to a separate disposable target, and prove exact pre-migration hash/ledger/data recovery. This drill is not yet present in the owner evidence and remains a gate.

### Explicit stop conditions

Unknown/ambiguous lineage; target path mismatch; ledger gap/duplicate/name mismatch; source or backup hash mismatch; backup integrity/FK failure; non-empty SQLite sidecars or active writers; insufficient disk space; unrecognized schema objects; migration exception or interruption; mismatch between actual and expected schema/data deltas; any failed post-check; or missing explicit owner approval. On any stop, preserve artifacts and do not retry against the application DB until the cause is diagnosed.

### Existing evidence and limitations

The 2026-12-01 historical-v9 v1–v13 recovery already demonstrated SQLite-backup-API candidate creation, independent read-only audit, hash-pinned safety copy, same-volume atomic replacement and a controlled restore, with original/backup/working-copy protection. That is useful precedent, but its scripts and expected hashes are deliberately pinned to that historical recovery. It does not test the present v20 target, a generic backup/restore tool, or a failure drill after the current v14–v20 migrations.

**Status:** protocol design and source review recorded; no backup was created, no restore drill or migration was executed, and no operational authorization is implied. Task 012 remains PARTIAL; W4 remains OPEN; acceptance remains NOT BASELINED.


## W4 / Task 012 — reusable SQLite backup/restore utility added (2026-12-16)

Added `src/scripts/sqlite_migration_safety.py`, a path-explicit, fail-closed utility with `backup` and `restore` commands. It does not infer the configured app DB and does not run migrations.

- Backup uses SQLite's online backup API into a new exclusive destination; refuses overwrite and non-empty source `-wal`, `-shm`, or `-journal` sidecars; verifies the resulting file with SHA-256, `integrity_check`, and `foreign_key_check`; reports the migration ledger when present.
- Restore requires an explicit expected backup SHA-256 and a new safety-copy path. It verifies backup and target, creates and verifies a pre-restore safety copy, stages the exact backup beside the target, verifies the staged hash, and uses same-volume `os.replace`. If post-replacement verification fails, it preserves the failed target and attempts to restore the safety copy atomically.
- The utility refuses path collisions, existing backup/safety/staging destinations, non-empty sidecars and hash mismatches. It never edits `schema_migrations` or performs a downgrade.
- Added `src/tests/test_sqlite_migration_safety.py` with six test functions covering backup/overwrite refusal, sidecar refusal, successful restore, wrong-hash refusal, existing safety-copy refusal and injected post-replacement failure/rollback.

Source commit `d92e1948e86d19c3facde7359aeec2177fe55afa`; test commit `4f7adb8dba199f9ebbdbb27a34bfe12e8f648508`. Both files were refetched and exact-content verified.

**Scope boundary:** this is the reusable backup/restore foundation only. It does not yet create/migrate a disposable lineage-aware candidate, enforce an expected v19/v20 ledger on restore, prove there are no active application connections, or authorize an operational restore. The owner must stop all writers and independently verify the exact target. No test was run by the assistant; no application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


## W4 / Task 012 — lineage-aware disposable migration rehearsal added (2026-12-16)

Added `src/scripts/rehearse_sqlite_migration_candidate.py` and `src/tests/test_rehearse_sqlite_migration_candidate.py`.

The CLI requires explicit `--source`, `--candidate`, and `--lineage clean|historical-v9`. It validates the complete source ledger against the selected repository migration sequence before creating any candidate; refuses an unknown, mixed, non-contiguous, or wrong lineage; verifies source integrity/FKs; creates a new candidate via SQLite backup API; runs `MigrationRunner` only against that candidate; and verifies the exact complete final ledger, integrity and FK state. A failed candidate is retained for diagnosis; existing candidates are never overwritten.

Added tests for clean-lineage candidate completion (v19), source byte-for-byte non-mutation, wrong-lineage rejection before candidate creation, and existing-candidate collision. Source commit `db700ce2c2620d7a7afe298b65f725a6502216cf`; tests commit `60c9aed9a951d3e9c6ebd460058bae7e166ef2c2`; both refetched and exact-content verified.

Also corrected the backup/restore utility to close read-only SQLite connections explicitly (`contextlib.closing`); commit `9212598715b9913c61fe8d15c7751d762e07043f`, refetched and exact-content verified.

**Owner verification pending.** Commands:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_sqlite_safety src\tests\test_sqlite_migration_safety.py
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_candidate_rehearsal src\tests\test_rehearse_sqlite_migration_candidate.py
```

The candidate rehearsal utility is a new explicit-path tool and must only be pointed at disposable source copies during initial verification. It does not infer or connect to the configured app database. Historical-v9 candidate rehearsal has not yet been owner-tested. No test was run by the assistant; no application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


### Owner verification — SQLite safety and candidate rehearsal tests (2026-12-16)

Owner ran the two focused modules separately:

- `src/tests/test_sqlite_migration_safety.py`: **6 passed in 5.87s**.
- `src/tests/test_rehearse_sqlite_migration_candidate.py`: **3 passed in 113.46s**.

Total: **9 passed, 0 failed**. This verifies the focused backup/restore safety behaviors and the clean-lineage candidate rehearsal, source immutability, wrong-lineage refusal, and destination-collision cases covered by those modules. It does **not** yet verify a historical-v9 v13→v20 candidate rehearsal or the full disposable restore/recovery drill. No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 remains OPEN.


### Restore-path collision and rollback verification hardening (2026-12-16)

A further source review identified two fail-closed improvements to the reusable restore utility. It now preflights both the `.failed-restore` evidence path and `.rollback.tmp` staging path before touching the target, refusing to proceed if either already exists. If post-replacement verification fails and rollback is attempted, the restored target must now match the exact SHA-256 of the verified pre-restore safety copy, not merely pass SQLite integrity checks. Added regression coverage for both pre-existing path collisions and byte-identical rollback verification.

- Source: `src/scripts/sqlite_migration_safety.py`, commit `89e5aa2a8bb282da93a7c7f3e31ff62856b24b24`.
- Tests: `src/tests/test_sqlite_migration_safety.py`, commit `be2f3e945d20d5634cf1a92a106c12a0311f33f8`.
- Both files were refetched and exact-content verified. Owner rerun of the safety module is pending; the prior **6 passed** result predates these changes and does not verify them.

No operational database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


### Owner verification — hardened SQLite restore safety module (2026-12-16)

Owner reran `src/tests/test_sqlite_migration_safety.py` after the restore-path collision preflight and exact safety-copy hash verification changes. Result: **8 passed in 10.44s**. This verifies the hardened focused safety module, including the newly added rollback artifact collision cases and exact-hash rollback assertion. It remains a unit-test result, not an end-to-end operational recovery drill. Historical-v9 v13→v20 candidate rehearsal and the separate disposable restore/recovery drill remain open. No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


## W4 / Task 012 — Historical-v9 candidate rehearsal lineage correction (2026-12-16)

A source review before owner execution found that the candidate rehearsal validator compared a full source ledger (v1 onward) against a historical-v9 migration sequence that intentionally contains only v10–v20. This would reject a valid historical-v9 v13 source. Corrected `_migration_sequence("historical-v9")` to construct the complete expected ledger: clean v1–v8 prefix, the exact historical v9 marker `codal_excel_source_metadata`, then the historical-v9 v10–v20 continuation.

Added `test_historical_v9_v13_source_rehearses_forward_to_v20_on_candidate`. It builds a disposable v8 baseline, adds the historical-v9 marker and source metadata columns, advances through historical-v9 v13, then calls the rehearsal utility with a separate candidate path. Assertions cover exact v13 source prefix, exact v20 final ledger, byte-for-byte source immutability, sentinel preservation, and retention of historical source metadata columns.

- Script commit: `853ffe6272b7eca81065de2401d12c32677624f3`.
- Test initial commit: `3e886bc44c3b9e2aa7cd584d75409d17529c4f10`; engine-disposal cleanup commit: `89ad6192bfeec297020e6c961c311a9847883b51`.
- Script and test were refetched and exact-content verified.
- Owner verification pending. Run:
  `\.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_historical_candidate src\tests\test_rehearse_sqlite_migration_candidate.py -k historical_v9_v13_source_rehearses_forward_to_v20_on_candidate`

The prior **3 passed** candidate-module result predates this fix and does not verify historical-v9 rehearsal. No operational application DB was opened, copied, migrated, or modified. Task 012 remains PARTIAL; W4 OPEN.

## W4 / Task 012 — Historical-v9 v13→v20 candidate rehearsal owner verification (2026-12-16)

Owner ran:
`\.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_historical_candidate src\tests\test_rehearse_sqlite_migration_candidate.py -k historical_v9_v13_source_rehearses_forward_to_v20_on_candidate`

Result: **1 passed, 3 deselected in 41.41s**.

This verifies the newly added disposable historical-v9 v13→v20 candidate rehearsal regression: exact v13 source prefix accepted, candidate reaches the exact historical-v9 v20 ledger, source bytes remain unchanged, and the sentinel plus legacy source metadata columns survive. This is focused regression evidence, not an operational DB migration or a completed restore/recovery drill. Task 012 remains PARTIAL; W4 OPEN.


## W4 / Task 012 — End-to-end disposable restore/recovery drill regression added (2026-12-16)

Added `test_disposable_backup_mutate_restore_recovery_drill_verifies_exact_state` to `src/tests/test_sqlite_migration_safety.py`. The test creates a disposable SQLite source with parent/child FK-linked rows and a historical-v9 v13 ledger marker; creates an online-backup artifact; creates a distinct target with different contents; restores the hash-pinned backup atomically; and verifies source immutability, exact backup/restored-target hash equality, preservation of the pre-restore safety copy, exact ledger, expected rows, `integrity_check=ok`, and empty `foreign_key_check`.

Test commit: `6aa3c8bfd71b41a977adebfceb934914301aae45`; hash assertion correction commit: `69e1c0cfc627db77eac81c66b293d35380448e06`. The current test file was refetched; the corrected assertions are present. Owner verification pending. Run the full safety module:
`\.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_recovery_drill src\tests\test_sqlite_migration_safety.py`

This is a disposable regression, not a restore of the application DB. The prior 8-pass result predates this new test. Task 012 remains PARTIAL; W4 OPEN.

### Recovery-drill test correction after owner run (2026-12-16)

Owner ran the full SQLite safety module and reported **8 passed, 1 failed in 12.42s**. The sole failure was in the new disposable recovery-drill test: it compared the online-Backup-API safety-copy file hash with the original target file hash. That byte-for-byte equality is not a valid expectation because SQLite backup can produce a logically equivalent database file with different physical bytes. The restore implementation itself completed; the failing assertion was the test's hash assumption.

Corrected the test to compare the safety-copy hash with the safety_copy_sha256 returned by restore_database, then independently verify the safety-copy's pre-restore payload and migration ledger. Removed the now-obsolete original-target hash snapshot. Test commit: 036fd5f56f00e747831fdef30b52d8de69de55b2; cleanup commit: 102381897b71e9fea6a2db46bcb80baa0aaa3ee6. The updated test file was refetched and exact-content verified after both commits. Owner rerun is pending:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_recovery_drill src\tests\test_sqlite_migration_safety.py
```

No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


### Owner verification — disposable SQLite backup/restore recovery drill (2026-12-16)

Owner reran the full safety module after correcting the recovery-drill test's invalid file-hash assumption. Result: **9 passed in 12.39s**. This includes the disposable backup→restore drill, source immutability, hash-pinned restored target, safety-copy verification, migration-ledger and row-level data checks, SQLite integrity/FK checks, plus the prior backup/restore refusal and rollback regressions. The safety copy is validated against the SHA-256 returned by its own SQLite Backup API operation and its pre-restore payload/ledger are independently asserted; physical byte identity with the original target is not assumed.

This closes the owner-run disposable recovery-drill test gate. It does not constitute a recovery drill against the application database, live-writer quiescence proof, or operational migration authorization. No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN pending remaining task acceptance criteria and explicit owner-only operational decisions.


## W4 final owner-test reconciliation — 2026-12-16

Owner supplied the rerun result for the full disposable SQLite safety module: **9 passed in 12.39s**. This closes the final assistant-buildable regression gate for Task 012's backup/restore safety utility and disposable recovery drill. The test verifies the backup→restore path on isolated SQLite files, including source immutability, hash-pinned restored target, pre-restore safety-copy payload, ledger/data, integrity and FK checks.

All currently identified assistant-executable W4 work is complete: lineage-aware read-only inventory classification, migration 17/18 rebuild preservation and rollback hardening, clean and historical-v9 disposable lineage rehearsal, backup/restore utility, and disposable recovery-drill regression. No further code/test expansion is justified by the present W4 evidence.

**Remaining W4 gates are owner-only and must not be simulated or silently waived:**
- Task 005: confirm any required live-application connection identity/deployment override evidence beyond the statically configured single local database.
- Task 011: explicit disposition/approval for destructive Forecast-table migration on the sole target and any other deployment targets, if they exist.
- Task 012: explicit authorization for a specific operational migration run, including target, maintenance window, verified backup, candidate evidence and rollback operator. No generic production rollout is authorized by the disposable tests.

**Disposition:** W4 delivery work is complete; formal Wave acceptance remains **OPEN / NOT BASELINED** because the owner-only operational approval and original narrative acceptance reconciliation are not supplied. Tasks 005/011/012 remain PARTIAL. No operational database was opened, backed up, restored or migrated.

## W4 final reconciliation — CLOSED / RECONCILED (2026-12-17)

Owner ran the synchronized current-master regression command covering migration connection transactions, BANK template catalog/rebuild, historical-v9 lineage, stage-1 integrity and schema parity:

pytest src/tests/test_migration_connection_transactions.py src/tests/test_template_catalog_repository.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py src/tests/test_schema_integrity_parity.py -q

Result: **104 passed in 14.17s; zero failures**. This run supersedes the two earlier 102-pass/2-failure attempts recorded in the scratch output; those failures were compatibility calls to the removed _apply_shared_bank_template_scope(engine) entry point. Commit 04d1268317958e4f632fef3f3723a7c86101c5ee restored a transactional compatibility wrapper while production MigrationRunner continues to use the connection-native callback. The owner result verifies the corrected current-master source.

Combined with the previously recorded owner evidence — 9 passed for the disposable backup/restore safety and recovery drill, clean and historical-v9 candidate rehearsal, BANK rebuild/preservation and rollback tests, and configured SQLite read-only inventory — all assistant-executable W4 delivery and verification work is complete.

**Final owner-scope reconciliation:**
- Task 005: owner confirmed one application database and no separate application development database. The configured database inventory is reconciled; live-process connection identity is not independently observed and remains a caveat, not a reason to keep the Wave delivery loop open.
- Task 011: the sole inventoried application database has neither forecast_versions nor forecast_input_refs; there are no Forecast output rows on that target to disposition. Disposable historical-v9 tests prove the guarded removal path when legacy Forecast tables and linked rows exist. No operational drop is authorized or required on the observed target.
- Task 012: lineage-aware candidate rehearsal, explicit-path backup/restore tooling, disposable recovery drill and current migration transaction tests are verified. No operational migration was requested or authorized; any future rollout remains a separately gated operation requiring a named target, maintenance window, verified backup, candidate evidence and rollback operator.

**Wave disposition:** **CLOSED / RECONCILED** as a delivery and evidence workstream. Tasks 005, 011 and 012 remain formally **PARTIAL** where their original Task outcomes extend beyond this Wave's verified scope. Wave acceptance percentage remains **NOT BASELINED**; no AC denominator is inferred. No operational database was opened, backed up, restored or migrated.


## Status correction — 2026-12-17

A prior administrative reconciliation incorrectly labeled this Wave CLOSED while one or more member Tasks remained PARTIAL. That closure was premature and is superseded. Owner test results and completed Discovery/Delivery/Reconcile checklists are evidence inputs only; they do not satisfy the member Task Outcomes or Acceptance Criteria. **This Wave remains OPEN until every member Task reaches its authoritative completion criteria or a formally approved scope disposition.** The dated historical reconciliation below is retained as history, not current closure authority.


## Absorbed source reports — schema and lineage audits (historical evidence)

The complete reports below are absorbed into the W4 evidence record. They are source/contract snapshots, not installed-database proof. Current migration endpoints and the historical-v9 forward-upgrade hold are governed by Master Packet and the later W4/W2 reconciliations.


---

### Absorbed: DB_AUD_009_ORM_MIGRATION_TEMPLATE_COMPATIBILITY_AUDIT.md

# DB-AUD-009 — ORM and Migration Compatibility Audit for Company Table Layout Template

**Status:** AUDIT COMPLETE — findings and implementation constraints; no code or schema changes  
**Date:** 2026-11-18  
**Scope:** Existing SQLAlchemy models, schema bootstrap, and ordered migration runner relevant to DB-DES-008  
**Compared design:** `DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md`

## 1. Executive result

The current repository has reusable Company, Report, ReportVersion, FinancialPeriod, and FinancialMetric entities, but **no existing ReportType catalog and no Company Table Layout Template / worksheet / table-layout entities**.

The project uses a custom ordered migration runner (`src/migrations/runner.py`) with migrations 1–8. The inspected source tree contains no Alembic environment or revision history. New schema work must extend the existing runner; do not introduce Alembic as a parallel migration system.

DB-DES-008 is broadly compatible with the current SQLAlchemy/SQLite architecture, but its logical key `company_id + report_type_id` cannot be implemented as written until ReportType is normalized. The current `reports.report_type` is a free-text `VARCHAR(100)`, not a foreign key.

## 2. Existing reusable ORM entities

| Existing entity / table | Current contract | Relevance to Template |
|---|---|---|
| `Industry` / `industries` | Integer PK; unique `industry_code`; Company points to it | Reuse as-is; no Template-specific industry FK is needed |
| `Company` / `companies` | Integer PK; non-null FK `industry_id`; ticker and company identity fields | Direct FK target for `company_table_template.company_id` |
| `Report` / `reports` | Integer PK; FK `company_id`; free-text `report_type`; FK `financial_period_id` | Reuse, but report-type normalization is a prerequisite for the proposed `report_type_id` |
| `ReportVersion` / `report_versions` | Integer PK; FK `report_id`; version number; publication datetime; restatement/current flags; self-FK supersedes | Natural historical attachment point for the exact Template version used during extraction |
| `FinancialPeriod` / `financial_periods` | Integer PK; FK `company_id`; period type and date/fiscal attributes | Reuse for reporting-period semantics; do not duplicate period fields in Template metadata |
| `FinancialMetric` / `financial_metrics` | Canonical metric catalog, unique metric code, industry/parent references | Reuse only in the later semantic mapping layer; it is not a physical Excel column-slot model |

### Important provenance limitation

The current `ReportVersion` model has no source-workbook SHA-256, source artifact fingerprint, or Template-version reference. `Report` has a `source_url`, but that is not equivalent to an immutable workbook fingerprint or exact extraction-template provenance.

DB-DES-008's proposed `source_workbook_sha256` on TemplateVersion remains necessary. A separate decision is required on the ReportVersion-to-TemplateVersion link.

## 3. Existing structures that must not be repurposed

- `RawFinancialFact` contains `source_section`, `source_row`, and `source_column`; these are coarse fact provenance fields, not a versioned worksheet/table layout model. Do not overload them to store template definitions or extraction spans.
- `MappingRule` and `MappingDecision` describe fact mapping decisions; they do not represent physical Header inheritance, column slots, or positive Gray extraction spans.
- `IngestionRun` is operational run tracking, not a template/version entity.
- Existing `FinancialMetric` is semantic. Do not use it as the identity of a physical column or table node.

No existing ORM table found is a safe substitute for the proposed Template entities.

## 4. Migration architecture and constraints

### 4.1 Current mechanism

- `src/migrations/runner.py` defines a custom `Migration(version, name, apply)` sequence.
- Current ordered migrations are versions **1 through 8**:
  1. baseline schema;
  2. mapping and derived schema;
  3. normalized fact multi-source provenance;
  4. one current ReportVersion per Report;
  5. Jalali components on MarketDaily;
  6. Jalali components on FXRate;
  7. forecast version repository;
  8. removal of forecast output persistence.
- Applied versions are recorded in `schema_migrations`.
- Baseline creation uses `Base.metadata.create_all`; later changes are explicit migration functions.
- All ORM models are imported in the runner before metadata-based table creation. Any new model modules must be imported there.
- `src/core/database.py` enables SQLite foreign-key enforcement on each connection using `PRAGMA foreign_keys=ON`.

### 4.2 Consequences for the Template implementation

1. Add new ORM model modules to the runner's import list before using metadata-based table creation.
2. Add a new migration after version 8; do not edit historical migration behavior.
3. Prefer additive table creation and nullable/backfillable additions. Avoid destructive alteration of existing Report/ReportVersion records.
4. Existing migration runner uses SQLite-specific SQL and already creates a partial unique index for current ReportVersion. A partial unique index for one APPROVED TemplateVersion per logical Template is consistent with the current approach, subject to the project's supported SQLite version.
5. SQLite foreign-key enforcement is already enabled, but composite ownership constraints and any required parent/child consistency still need explicit schema design and tests.
6. There is no Alembic revision chain to reconcile.

## 5. Required design adjustments before implementation

### 5.1 Normalize ReportType first

DB-DES-008 requires `report_type_id`, but the current database has only `reports.report_type VARCHAR(100)`.

Recommended direction:
- introduce a controlled `report_types` catalog with a stable integer PK and unique stable code;
- add a nullable `report_type_id` FK to `reports` in an additive migration;
- backfill only through an explicit, reviewed mapping from existing distinct `reports.report_type` values to canonical codes;
- retain the legacy text column during transition; do not silently infer or fuzzy-normalize unknown values;
- enforce non-null for new canonical ingestion at the application/contract boundary until a safe database-wide migration can guarantee all legacy rows are mapped.

Do not create Template identities against free-text report-type labels: spelling variants would split logical templates or create accidental collisions.

### 5.2 Attach exact Template version to ReportVersion

Recommended direction: add a nullable FK `template_version_id` to `report_versions` (or a narrowly scoped association table only if one ReportVersion genuinely needs multiple Template versions).

Rationale:
- Template choice is an extraction-provenance fact for a specific report version;
- keeping the reference on ReportVersion allows historical report versions to retain the exact immutable layout version used;
- existing records can remain NULL during migration;
- new CODAL Excel ingestion must populate the reference before facts are accepted.

The write path must validate that the referenced TemplateVersion belongs to the same company and ReportType as the parent Report. A plain FK does not enforce this cross-table semantic consistency; decide whether to implement a composite FK/unique key or a strict transactional service-level validation. Do not silently accept mismatches.

### 5.3 Do not add `active_version_id` now

The existing ReportVersion model already demonstrates the project's partial-unique-index pattern. For Template, use the DB-DES-008 safe baseline: query the single APPROVED version and enforce at most one APPROVED version per logical Template with a partial unique index. Avoid a circular FK from Template to TemplateVersion unless a demonstrated query/performance need later justifies it.

### 5.4 Preserve Company and Period ownership rules

- Template logical identity references `companies.company_id`.
- ReportType is a separate catalog; Industry must not be substituted for ReportType.
- FinancialPeriod remains report/company temporal context; do not bind a Template to one FinancialPeriod.
- ReportVersion links through Report to Company/ReportType and separately to the exact TemplateVersion used.

## 6. Proposed implementation order

1. Decide canonical ReportType codes and review the distinct legacy `reports.report_type` values.
2. Define additive ReportType normalization migration and explicit backfill policy.
3. Finalize the ReportVersion-to-TemplateVersion provenance FK and cross-ownership integrity rule.
4. Finalize DB-DES-008 physical constraints, including uniqueness/ownership across TemplateVersion, worksheet, node, range, slot, and extraction span.
5. Add Template ORM models and import them in `src/migrations/runner.py`.
6. Add migration 9+ using the existing custom runner; preserve migration history.
7. Add migration/schema tests, including old-database upgrade, FK enforcement, approved-version uniqueness, ReportVersion provenance, and cross-company/report-type rejection.
8. Only after the separate Parsian approval and drift-validation gates, create production Template records.

## 7. Scope exclusions and unresolved evidence

This was a source-code/document audit only. It did not inspect or mutate a live SQLite database, existing production rows, or workbook files. Therefore:
- the actual distinct legacy `reports.report_type` values and their mapping remain unverified;
- the installed/runtime SQLite version and its exact feature floor remain unverified;
- existing database migration state and data quality remain unverified;
- no assumption is made that every historical ReportVersion can be assigned a TemplateVersion.

## 8. Status

DB-AUD-009 is an audit report, not an implementation. No Python code, ORM model, migration, test, or database data was changed. DB-DES-008 remains PROPOSED. Task 033 remains PARTIAL; no approval or drift-validation gate is closed by this audit.



---

### Absorbed: DB_AUD_010_RUNTIME_SQLITE_MIGRATION_RECONCILIATION.md

# DB-AUD-010 — Runtime SQLite and Migration-History Reconciliation

**Status:** PARTIAL — runtime evidence received; source/migration drift unresolved  
**Date:** 2026-11-18  
**Scope:** Reconcile owner-provided local SQLite metadata with the current repository migration runner and DB-AUD-009  
**Mode:** Report-only; no code, ORM, migration, tests, or database rows changed

## 1. Owner-provided runtime evidence

The owner supplied the following local database observations:

- SQLite runtime version: `3.45.3`.
- Distinct `reports.report_type` values:
  - `CODAL_XLSX_TEMP_TEST` => 2 rows.
- Applied migration history:
  1. `baseline_schema`
  2. `mapping_and_derived_schema`
  3. `normalized_fact_multi_source_provenance`
  4. `one_current_report_version`
  5. `market_daily_jalali_components`
  6. `fx_rates_jalali_components`
  7. `forecast_version_repository`
  8. `remove_forecast_output_persistence`
  9. `codal_excel_source_metadata`

This is owner-supplied runtime evidence; it was not independently queried by this audit.

## 2. Confirmed compatibility implication

SQLite 3.45.3 is sufficiently recent for the SQLite features contemplated by DB-DES-008, including partial indexes and ordinary foreign-key constraints. The application must still keep `PRAGMA foreign_keys=ON` enabled per connection, as the current `src/core/database.py` already does.

The observed `CODAL_XLSX_TEMP_TEST` value is the only distinct legacy report_type value in the supplied query result, but its name explicitly signals a temporary/test value. It must not be promoted to a production ReportType code without an explicit owner decision and source/usage review. The two rows should be treated as test/legacy data pending classification, not as proof of the final report-type taxonomy.

## 3. Critical source-versus-database migration discrepancy

The current repository version of `src/migrations/runner.py` inspected for DB-AUD-009 defines migrations only through version 8. The owner-provided local `schema_migrations` history contains version 9 named `codal_excel_source_metadata`.

Therefore, at least one of the following is true and must be resolved:
- migration 9 exists in local/uncommitted source but is absent from the current GitHub branch;
- the local database was upgraded by a different code revision or migration mechanism;
- the current repository branch is behind the code used to upgrade the local database; or
- the recorded migration history and checked-out source do not correspond to the same deployment lineage.

No assumption is made about which explanation is correct. The exact migration-9 implementation and its schema effects are not established by the migration-history row alone.

**Implementation blocker:** Do not author migration 10, edit the migration runner, or build ORM relationships on the assumption that migration 9 is represented in the current repository. First obtain and compare the exact migration-9 source/function, its ORM imports, affected tables/columns/indexes/FKs, and the Git commit/revision used to apply it locally.

## 4. Impact on DB-DES-008 and DB-AUD-009

DB-AUD-009 remains valid as a source-code snapshot of the repository version it inspected, but its statement that the live SQLite version and applied migration state were unverified is now superseded by the owner-provided evidence above.

The following conclusions remain unchanged:
- Existing Company, Industry, Report, ReportVersion, FinancialPeriod, and FinancialMetric models are reusable within their stated roles.
- `reports.report_type` remains a free-text field in the inspected ORM source; no ReportType FK catalog was found there.
- No Company Table Layout Template ORM entities were found in the inspected source.
- The proposed ReportType catalog and ReportVersion-to-TemplateVersion provenance relationship remain design prerequisites, not implemented facts.

The migration-count conclusion must be stated carefully: repository runner source currently lists 1–8, while the local database reports 1–9. The repository and local database are not yet proven to be synchronized.

## 5. Required next action

Obtain the exact source for migration 9 `codal_excel_source_metadata` from the local working tree (or the commit that applied it), including:
- complete migration function and migration registration;
- all model imports added for it;
- schema objects it creates or alters;
- tests and migration invocation evidence;
- Git status/commit identifier showing whether those changes are committed.

Then reconcile the migration-9 source with the current GitHub branch and inspect its resulting tables/columns before deciding whether ReportType normalization is still wholly absent, partially implemented, or already represented by that migration.

A compact local PowerShell evidence collection is sufficient; no new schema change is requested in this step.

## 6. Status

DB-AUD-010 records a runtime/source discrepancy and narrows the next investigation. It does not approve ReportType values, resolve the discrepancy, or authorize implementation. DB-DES-008 remains PROPOSED. Task 033 remains PARTIAL. No tests were run.


## 7. Follow-up audit of Migration 9 columns — 2026-11-18

A subsequent read-only audit of the owner's local SQLite database and Python source produced these results for `raw_financial_facts`:

| Column | Total rows | Non-null rows | Distinct non-null values |
|---|---:|---:|---:|
| `source_sheet` | 505 | 505 | 1 |
| `source_column_header` | 505 | 505 | 23 |

The sole `source_sheet` value is `Recovered_Sheet1`. The 23 observed `source_column_header` values contain period/header text from the source workbook. Thus, neither column is empty in the current local database. This is evidence of populated legacy provenance/context data, not proof that these fields belong in the final canonical fact schema.

The source-reference scan found the two names only in the temporary audit scripts then present under `src/scripts`; it did not establish active application/ORM usage. The audit script itself was excluded from any claim of application usage.

**Architectural assessment:** these columns must not be dropped or retained solely because they contain data. The new Excel ingestion design uses explicit template structure, canonical identifiers, and source locators/provenance at the appropriate report/template level. Before deciding their final disposition, determine whether the information they contain is represented elsewhere in the approved design and whether any existing service/report requires backward compatibility. Until then, preserve the columns and their values; do not run a destructive migration.

This follow-up resolves the earlier uncertainty about whether the two columns are populated, but does not recover the original Migration 9 implementation or prove its complete schema effects. The exact historical migration source remains unavailable in the checked-out repository.


## 8. Current-branch Migration 9 tooling cross-check — 2026-11-19

A read-only inspection of the current GitHub branch found:
- `src/migrations/runner.py` registers migrations 1 through 8 only.
- `src/scripts/audit_migration_9_database_state.py` opens the project-root `tehran_stock.db` in SQLite read-only mode and writes its report to root `reply.md`.
- `src/scripts/audit_migration_9_source.py` scans local `src/` and `tests/` Python files and local Git refs for Migration 9 source/history; it does not open the database.
- `src/scripts/cleanup_incomplete_migration_9.py` has a read-only default and a destructive `--apply` mode. The apply path requires the exact ledger row `(9, codal_excel_source_metadata)`, version 9 to be the highest migration, both target columns to exist, no indexes/triggers or other schema objects referencing them, and SQLite >= 3.35. It creates a backup, drops `source_column_header` and `source_sheet`, deletes the version-9 ledger row, and checks SQLite integrity and foreign keys.

The existing local evidence recorded in §7 reports that these two columns contain data in all 505 RawFinancialFact rows (source_sheet: 505 non-null, one distinct value; source_column_header: 505 non-null, 23 distinct values). Therefore, `cleanup_incomplete_migration_9.py --apply` is destructive to live schema/data representation even though it preserves a backup. It must not be run merely to make the local ledger match the current branch. First recover the exact local Migration 9 source/revision and determine whether these populated provenance values are represented elsewhere in the approved Excel ingestion design.

A further path discrepancy is confirmed: `src/core/database.py` configures relative `sqlite:///./tehran_stock.db`, whose resolved file depends on process working directory; the two Migration 9 DB scripts instead hard-code `ROOT / "tehran_stock.db"`. Their target may differ when the process is launched from another working directory. The scripts' output does not prove it inspected the same DB file used by the application unless the resolved paths are compared.

### Updated conclusion

The current repository migration chain is version 8, while the previously recorded owner-local database evidence reports version 9 and populated Migration 9 columns. The exact migration source and deployment lineage remain unreconciled. Do not run cleanup, add migration 10, or infer that the two columns are disposable. The next safe action is read-only local source/path reconciliation and explicit design mapping for both populated columns. No code, ORM, schema, migration, database, or tests were changed/run in this follow-up.


## 9. تطبیق نسخهٔ SQLite گزارش‌شده با ابهام مسیر runtime — 2026-11-19

نسخهٔ SQLite برابر **3.45.3** در شواهد محلی ارائه‌شده توسط مالک (§1) ثبت شده است؛ بنابراین نوشتن «نسخهٔ SQLite نامعلوم است» دقیق نیست. این نسخه از نظر قابلیت‌های SQLite جدیدتر از حداقل 3.35 مورد استفاده در guard اسکریپت cleanup است.

اما این داده به‌تنهایی ثابت نمی‌کند که اسکریپت‌های محلی و برنامه دقیقاً یک فایل DB را باز کرده‌اند. برنامه در `src/core/database.py` از URL نسبی `sqlite:///./tehran_stock.db` استفاده می‌کند؛ مسیر آن به working directory فرایند وابسته است. اسکریپت DB audit در مقابل `ROOT / "tehran_stock.db"` را باز می‌کند. تا زمانی که `PRAGMA database_list` از connection واقعی برنامه در working directory اجرای آن ثبت و با مسیر resolved اسکریپت مقایسه نشود، تطابق فایل‌ها UNKNOWN می‌ماند.

بنابراین وضعیت دقیق چنین است:
- SQLite version در شواهد مالک: **3.45.3 (reported)**.
- migration ledger نسخهٔ 9 در شواهد مالک: گزارش شده؛ اما تعلق آن به همان DB runtime باید با مسیر قطعی شود.
- duplicateهای MarketDaily و FXRate: هنوز preflight نشده‌اند.
- هیچ cleanup، migration جدید یا تغییر داده‌ای مجاز نیست.

این اصلاحیه صرفاً دقت مستندات را بالا می‌برد؛ هیچ کد، دیتابیس، schema یا migration تغییر نکرد و query یا تستی اجرا نشد.


## 10. بررسی ایمنی guardهای Migration 9 و مرز تطبیق runtime — 2026-11-19

بازخوانی مستقیم source در commit فعلی، ابهام مسیر را دقیق‌تر می‌کند:

- src/core/database.py مقدار DATABASE_URL = "sqlite:///./tehran_stock.db" را به create_engine می‌دهد. در نتیجه فایل نهایی از working directory زمان ایجاد engine اثر می‌پذیرد؛ مسیر ریشهٔ پروژه در این تعریف تثبیت نشده است.
- src/scripts/audit_migration_9_database_state.py و src/scripts/cleanup_incomplete_migration_9.py هر دو DB_PATH = ROOT / "tehran_stock.db" را می‌سازند. این دو مسیر فقط در صورتی یکی‌اند که working directory برنامه هنگام ساخت engine دقیقاً همان root باشد؛ source فعلی این شرط را تضمین نمی‌کند.
- audit دیتابیس از connection مستقل SQLite استفاده می‌کند و PRAGMA database_list را از connection واقعی SQLAlchemy برنامه نمی‌خواند. بنابراین گزارش audit، به‌تنهایی، اتصال runtime را شناسایی نمی‌کند.
- cleanup در حالت پیش‌فرض read-only است؛ اما --apply پس از guardهای ساختاری، backup می‌گیرد و دو ستون را حذف می‌کند. guardها تعداد ردیف‌های غیرNULL یا معنای داده‌های ستون‌ها را شرط توقف قرار نمی‌دهند. وجود backup نیز حذف provenance از schema فعال را به عملیات غیرمخرب تبدیل نمی‌کند.
- مقایسهٔ نسخهٔ SQLite در cleanup به‌صورت رشته‌ای (version < "3.35.0") انجام می‌شود، نه مقایسهٔ tuple عددی نسخه. در شواهد گزارش‌شدهٔ فعلی، نسخه 3.45.3 است و این مورد مانع فعلی نیست؛ بااین‌حال guard نسخه به‌صورت عمومی قابل اتکا برای همهٔ قالب‌های نسخه نیست.

### اقدام لازم پیش از هر تصمیم دربارهٔ Migration 9

1. از همان engine/connection واقعی برنامه، در همان launch context، PRAGMA database_list، sqlite_version() و ledger را فقط‌خواندنی ثبت کنید.
2. مسیر resolved خروجی را با Path.resolve() برای ROOT / "tehran_stock.db" مقایسه کنید؛ اگر متفاوت‌اند، audit قبلی را به فایل runtime تعمیم ندهید.
3. source/revision دقیق Migration 9 را بازیابی و DDL کامل آن را با schema و دادهٔ فعلی تطبیق دهید.
4. برای دو ستون source_sheet و source_column_header، مقصد معنایی و lineage جایگزین را مستند و تأیید کنید؛ سپس دربارهٔ نگهداری، انتقال یا retirement تصمیم بگیرید.
5. تا بسته‌شدن موارد بالا، cleanup با --apply ممنوع باقی می‌ماند؛ افزودن Migration 10 برای «همسان‌سازی» ledger نیز مجاز نیست.

**وضعیت:** این بررسی source-only است؛ هیچ scriptی اجرا نشد، هیچ DB باز نشد، و هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد. Migration 9 همچنان UNRECONCILED و DB-AUD-010 همچنان PARTIAL است.


## 11. پروتکل دقیق تطبیق فایل runtime بدون اتصال write-capable — 2026-11-19

بازبینی تکمیلی `src/scripts/init_db.py` و `src/scripts/migrate_db.py` نشان می‌دهد هر دو `engine` را از `src.core.database` import می‌کنند؛ اما این فایل‌ها `PRAGMA database_list` را چاپ نمی‌کنند. در فهرست sourceهای فعلی نیز entrypoint قطعی اجرای برنامهٔ اصلی شناسایی نشد. بنابراین working directory واقعی اپلیکیشن از repository source به‌تنهایی قابل استنتاج نیست.

برای جلوگیری از بازکردن تصادفی DB جدید یا اتصال به فایل اشتباه، مرحلهٔ بعد باید با working directory واقعی همان فرایندی انجام شود که اپلیکیشن را اجرا می‌کند. URL فعلی `sqlite:///./tehran_stock.db` مسیر نسبی دارد؛ مسیر مورد انتظار آن در آن launch context برابر `Path.cwd() / "tehran_stock.db"` است. پیش از اتصال، وجود فایل باید بررسی شود؛ اگر فایل وجود ندارد، audit باید متوقف شود و نباید SQLite آن را ایجاد کند.

نمونهٔ read-only برای اجرا در همان working directory (این snippet در این ممیزی اجرا نشده است):

```python
from pathlib import Path
import sqlite3

candidate = (Path.cwd() / "tehran_stock.db").resolve()
if not candidate.is_file():
    raise SystemExit(f"STOP: runtime candidate does not exist: {candidate}")

uri = candidate.as_uri() + "?mode=ro"
con = sqlite3.connect(uri, uri=True)
try:
    print("candidate_path:", candidate)
    print("database_list:", con.execute("PRAGMA database_list").fetchall())
    print("sqlite_version:", con.execute("SELECT sqlite_version()").fetchone())
    print("migration_ledger:", con.execute(
        "SELECT version, name, applied_at FROM schema_migrations ORDER BY version"
    ).fetchall())
finally:
    con.close()
```

این روش فقط زمانی نمایندهٔ فایل runtime است که `Path.cwd()` دقیقاً با working directory فرایند اپلیکیشن در زمان بازکردن SQLite یکسان باشد. اگر اپلیکیشن در محیط service/container یا با launcher متفاوت اجرا می‌شود، باید cwd همان محیط از تنظیمات launcher/process ثبت شود؛ cwd ترمینال توسعه‌دهنده کافی نیست. خروجی `PRAGMA database_list` باید مسیر canonical را نشان دهد و با `candidate_path` تطبیق داده شود. پس از آن، duplicate preflightهای DB-DES-004 §15 فقط روی همین فایل و با اتصال read-only اجرا شوند.

### نکتهٔ تکمیلی دربارهٔ cleanup guard

در `cleanup_incomplete_migration_9.py` شرط نسخه با مقایسهٔ رشته‌ای `version < "3.35.0"` پیاده شده است. برای نسخهٔ گزارش‌شدهٔ `3.45.3` فعلاً نتیجهٔ مورد انتظار برقرار است، اما مقایسهٔ lexicographic برای قالب‌های نسخهٔ دیگر قابل اتکا نیست. این نقص source-level ثبت می‌شود؛ اصلاح کد در این Task انجام نمی‌شود و به‌تنهایی نیز مجوز اجرای cleanup ایجاد نمی‌کند.

**وضعیت:** entrypoint اصلی و cwd واقعی هنوز UNKNOWN؛ پروتکل read-only آمادهٔ اجرای مالک است. هیچ script یا query اجرا نشد، هیچ DB باز/ایجاد نشد و هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد. Migration 9 همچنان UNRECONCILED و DB-AUD-010 همچنان PARTIAL است.



---

### Absorbed: DB_AUD_019_HISTORICAL_V1_V8_SCHEMA_BASELINE.md

# Historical SQLite schema baseline (migrations 1?8)

## Source and scope

The frozen schema in `src/migrations/historical_v1_v8_schema.py` was produced from commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`. Historical inputs were `src/migrations/runner.py`, `src/core/database.py`, and the ten model files imported by that runner: audit, entity, forecast, fx, market, normalized, normalized_provenance, period, report, and share_action. The historical runner at that commit defines and applies only migrations 1?8; migrations 9?11 are absent from this baseline.

## Independence and safety

The frozen module contains executable DDL captured from the historical migration sequence. The comparator imports only that module for its expected schema; it does not import current ORM models or the current migration runner. The historical database URL was redirected in-memory during baseline generation, and the resulting frozen reference contains no database records. The real target is opened using SQLite `mode=ro`; `PRAGMA query_only=ON` is set and verified. Comparison queries schema metadata only and does not read financial row values. No migration was run against the real database.

The comparator reports the pinned commit at runtime. A schema match has not been claimed; the project owner must run the command below and review its output.

## Owner command

```powershell
.\.venv\Scripts\python.exe src/scripts/compare_database_schema_v1_v8.py
```



---

### Absorbed: DB_DES_027_CURRENT_SCHEMA_AND_TRIGGER_SOURCE_AUDIT.md

# DB-DES-027 — Current Schema, Trigger Manifest and Migration-Lineage Reconciliation

**Date:** 2026-12-16  
**Status:** Read-only source audit; no ORM, migration, trigger, runtime, catalog, approval, test, or operational database change.  
**Depends on:** DB-DES-020, DB-DES-021, DB-DES-024, DB-DES-026; current `src/models/*.py` and `src/migrations/runner.py`.  
**Purpose:** Complete the next technical action requested by DB-DES-026: reconcile the design package against the actual current source, inventory the affected ORM tables and trigger families, and correct the now-stale migration-lineage assumptions.

## 1. Executive result

The current repository has advanced beyond the migration endpoints recorded in DB-DES-024 and DB-DES-026.

| Lineage | Current terminal migration | Current terminal name | Next physical version for a new logical migration |
|---|---:|---|---:|
| Clean install | 19 | `nullable_check_integrity_guards` | 20 |
| Historical-v9 recovery | 20 | `nullable_check_integrity_guards_after_legacy_v9` | 21 |

DB-DES-024's clean 17 / historical 18 endpoints and DB-DES-026's first-new-version 18 / 19 allocation are superseded by this source audit. No existing migration number or history row is to be renumbered. A future semantic-mapping migration registry must allocate its first physical version as clean 20 and historical-v9 21, with the same stable logical migration identity mapped to the two exact names/versions.

The current code contains the structural Template Catalog and canonical Fact foundation, but no persisted InterpretationStandardVersion, SemanticMappingRule, HeaderPath/RowAxisPath, controlled Dimension/DimensionValue catalog, Metric Dimension requirement relation, MeasurementPolicy, or normalized semantic-rule lineage on canonical Facts. The semantic mapping layer remains design-only.

A second implementation-relevant finding: the current runner does **not yet** meet DB-DES-026's proposed full-history validation or atomic schema-plus-ledger recording contract. It checks the v9 discriminator and compares existing post-v9 names against the selected branch, but it does not verify that every expected earlier version is present as a contiguous exact prefix. It also calls `migration.apply(engine)` and records the history row in a separate transaction. These are known future migration-runner changes, not claims that the current runner already provides those guarantees.

## 2. Exact current migration lineage from source

Source: `src/migrations/runner.py`, Git blob `1dc1339942ff1c5aa4bde327a17e571984a5598f`, function `_migration_list()` lines 1502–1524 and `_legacy_v9_recovery_migration_list()` lines 1527–1541.

### 2.1 Clean install

| Version | Exact name |
|---:|---|
| 1 | baseline_schema |
| 2 | mapping_and_derived_schema |
| 3 | normalized_fact_multi_source_provenance |
| 4 | one_current_report_version |
| 5 | market_daily_jalali_components |
| 6 | fx_rates_jalali_components |
| 7 | forecast_version_repository |
| 8 | remove_forecast_output_persistence |
| 9 | canonical_jalali_excel_writer |
| 10 | market_fx_approval_scope_schema |
| 11 | canonical_share_history |
| 12 | valid_jalali_and_derived_input_guards |
| 13 | company_report_template_catalog |
| 14 | template_catalog_guard_hardening |
| 15 | template_catalog_mutation_hardening |
| 16 | canonical_value_conversion_policy |
| 17 | shared_bank_template_scope |
| 18 | forecast_output_persistence_removed_final |
| 19 | nullable_check_integrity_guards |

### 2.2 Historical-v9 recovery

The historical v9 marker is `codal_excel_source_metadata`; versions 10–20 continue on the legacy-v9 branch:

| Version | Exact name |
|---:|---|
| 9 | codal_excel_source_metadata |
| 10 | canonical_jalali_excel_writer_after_legacy_v9 |
| 11 | market_fx_approval_scope_schema_after_legacy_v9 |
| 12 | canonical_share_history_after_legacy_v9 |
| 13 | valid_jalali_and_derived_input_guards_after_legacy_v9 |
| 14 | company_report_template_catalog_after_legacy_v9 |
| 15 | template_catalog_guard_hardening_after_legacy_v9 |
| 16 | template_catalog_mutation_hardening_after_legacy_v9 |
| 17 | canonical_value_conversion_policy_after_legacy_v9 |
| 18 | shared_bank_template_scope_after_legacy_v9 |
| 19 | forecast_output_persistence_removed_final_after_legacy_v9 |
| 20 | nullable_check_integrity_guards_after_legacy_v9 |

The same helper implementation is used for corresponding clean/legacy semantic migrations; the physical version/name remains branch-specific. The existing operational database previously inventoried by the owner was historical-v9 v13; this source audit does not inspect it or advance it.

## 3. Trigger source manifest

The following is a source-level manifest of trigger families created/replaced by the current migration functions. Dynamic suffixes expand by the stated operations/tables. A migration that recreates a trigger with the same reserved name replaces the prior definition; counts below are not additive counts of simultaneously installed triggers.

| Clean version | Historical-v9 version | Migration function | Trigger family / invariant |
|---:|---:|---|---|
| 13 | 14 | `_apply_company_report_template_catalog` | Canonical report-type INSERT/UPDATE validation; immutable template/report-type identity; template-version delete/immutability/lifecycle/approval/supersession guards; TABLE/SUBTABLE parent and bounds checks; OWN/INHERIT header binding checks; inherited nodes cannot own local HEADER ranges/slots; DRAFT-only mutation guards on worksheet, layout node, node range, header binding, header cell, column slot and extraction span. |
| 14 | 15 | `_apply_template_catalog_guard_hardening` | Replaces template-version immutability and parent/header-binding guards; prevents parent-bound shrink around children; prevents extraction-span overlap; enforces BODY containment and effective DATA slot ownership for spans. |
| 15 | 16 | `_apply_template_catalog_mutation_hardening` | Prevents cross-node extraction-span overlap; prevents BODY-range update/delete that would orphan spans; prevents column-slot mutation that would orphan owned/inherited spans; prevents HeaderBinding mutation/deletion that would invalidate spans. |
| 16 | 17 | `_apply_canonical_value_conversion_policy` | `trg_canonical_fact_conversion_policy_insert` and `..._update`; validates monetary versus non-monetary conversion-policy code against Metric value type. |
| 17 | 18 | `_apply_shared_bank_template_scope` | Recreates industry-scope template identity guards and the BANK industry-scoped template approval guard after the catalog-root rebuild. |
| 18 | 19 | `_apply_remove_forecast_output_persistence_final` | No trigger creation in this function; removes retired Forecast output persistence. |
| 19 | 20 | `_apply_nullable_integrity_guards` | Twelve INSERT/UPDATE guards, two per nullable-CHECK invariant: INSTANT months_length required; DURATION duration_basis required; ZERO_FALLBACK value required; INDUSTRY template industry_code required; APPROVED template actor required; RETIRED template actor required. Reserved names use `trg_f02_<code>_<operation>`. |

### 3.1 Explicit trigger names / dynamic families

Migration 13 clean (legacy-v9 14) defines:

- `trg_canonical_report_type_insert`, `trg_canonical_report_type_update`
- `trg_template_identity_immutable`, `trg_template_identity_delete_guard`
- `trg_canonical_report_type_delete_guard`, `trg_canonical_report_type_update_guard`
- `trg_template_version_delete_guard`, `trg_template_version_immutable`, `trg_template_version_lifecycle_transition`, `trg_template_version_approval_guard`, `trg_template_supersedes_insert_guard`
- `trg_template_node_parent_insert/update`
- `trg_template_header_binding_insert/update`
- `trg_template_node_range_no_local_inherited_insert/update`
- `trg_template_column_slot_no_local_inherited_insert/update`
- `trg_<table>_draft_only_<operation>` for each of: `template_worksheet`, `template_layout_node`, `template_node_range`, `template_header_binding`, `template_header_cell`, `template_column_slot`, `template_extraction_span`; operations INSERT/UPDATE/DELETE.

Migration 14 clean (legacy-v9 15) additionally defines/replaces:

- `trg_template_parent_bounds_update`
- `trg_template_span_no_overlap_insert/update`
- `trg_template_span_body_insert/update`
- `trg_template_span_slot_insert/update`
- Recreates `trg_template_version_immutable`, `trg_template_node_parent_insert/update`, and `trg_template_header_binding_insert/update`.

Migration 15 clean (legacy-v9 16) defines:

- `trg_template_span_cross_node_insert/update`
- `trg_template_body_range_update_guard`, `trg_template_body_range_delete_guard`
- `trg_template_slot_span_insert_guard`, `trg_template_slot_span_update_guard`
- `trg_template_header_binding_update_guard`, `trg_template_header_binding_delete_guard`.

Migration 16 clean (legacy-v9 17) defines:

- `trg_canonical_fact_conversion_policy_insert`
- `trg_canonical_fact_conversion_policy_update`.

Migration 17 clean (legacy-v9 18) recreates:

- `trg_template_identity_immutable`
- `trg_template_identity_delete_guard`
- `trg_template_version_approval_guard`.

Migration 19 clean (legacy-v9 20) defines six invariant pairs:

- `trg_f02_instant_months_length_insert/update`
- `trg_f02_duration_basis_insert/update`
- `trg_f02_zero_fallback_value_insert/update`
- `trg_f02_industry_scope_code_insert/update`
- `trg_f02_approved_actor_insert/update`
- `trg_f02_retired_actor_insert/update`.

### 3.2 Rebuild dependency implication

A future rebuild of `template_header_binding` or `template_column_slot` must preserve/recreate the effective final trigger set, not merely the original CREATE statements from migration 13. In particular, migration 14/15 add guards that reference extraction spans, effective inherited slots, BODY ranges and HeaderBinding state. A trigger manifest must capture full normalized SQL, target table, event, dependency tables/columns, and creation/replacement ordering. Replaying only migration 13 definitions is insufficient.

The later F02 guards in clean v19 / historical-v9 v20 are not attached to HeaderBinding/ColumnSlot, but they are part of the terminal schema guard set and must remain in the final post-migration integrity inventory.

## 4. Current SQLAlchemy model inventory relevant to DB-DES-026

Source blobs:
- `src/models/template_catalog.py`: `ac9123c4dccebdcba742f3b4ce9af22b3490c795`
- `src/models/canonical.py`: `7f46c17b3725aff62820414da04ef063c6f80743`
- `src/models/normalized_provenance.py`: `105d665af9120d8f1587f4353cb06cd078debab0`

### 4.1 Existing Template Catalog tables

`canonical_report_types`, `company_table_template`, `company_table_template_version`, `template_worksheet`, `template_layout_node`, `template_node_range`, `template_header_binding`, `template_header_cell`, `template_column_slot`, `template_extraction_span`.

The two DB-DES-026 Phase-1 rebuild candidates remain `template_header_binding` and `template_column_slot`. This audit did not discover a reason to add duplicate `worksheet_id` ownership to `template_header_cell`, `template_node_range`, or `template_extraction_span`; those records remain node-owned and inherit worksheet/TemplateVersion scope through `template_layout_node`.

### 4.2 Existing canonical tables

`canonical_approvals`, `canonical_identity_bindings`, `canonical_company_fiscal_calendars`, `canonical_ingestion_audits`, `canonical_reports`, `canonical_report_versions`, `canonical_financial_periods`, `canonical_dimension_sets`, `canonical_dimension_members`, `canonical_financial_facts`, `canonical_fact_provenance`.

Key compatibility facts:

- `canonical_report_versions` has `extraction_standard_id` / `extraction_standard_approval_ref`, plus Template identity and approval fields, but does not have `interpretation_standard_version_id` or controlled `scenario_code`.
- `canonical_financial_facts` has Metric, DimensionSet, temporal fields, value/conversion policy, value state/origin, source measurement fields and `scenario`; it has no durable SemanticMappingRule or HeaderPath/RowAxisPath reference.
- `canonical_fact_provenance.fact_id` is UNIQUE: exactly one current provenance root per Fact. DB-DES-026's normalized one-to-many input child is additive and must not silently change this existing root cardinality.
- `canonical_dimension_members` stores string Dimension and DimensionValue identities and separate approvals; it has no normalized DimensionValue→Dimension composite ownership FK.
- `src/models/normalized_provenance.py` is a separate legacy normalized-fact input bridge and is not a substitute for canonical semantic-rule provenance.

## 5. Migration-runner contract gaps confirmed in current source

Source: `src/migrations/runner.py`, blob `1dc1339942ff1c5aa4bde327a17e571984a5598f`.

1. `current_version()` reads only `MAX(version)`.
2. `upgrade()` identifies the branch from the version-9 name and rejects an unknown v9 name.
3. For versions >=10 it checks each present row's name against the selected branch's expected name.
4. It does not assert that the complete recorded history is the exact contiguous expected prefix. A history with a missing earlier row but a valid later MAX/name is not rejected by the present check solely for the gap.
5. For each migration, `migration.apply(engine)` completes before the separate `engine.begin()` that inserts the ledger row. DDL and history recording are therefore not one transaction in the current runner contract.
6. The current runner does not implement the DB-DES-026 proposed stable logical migration registry mapping one logical step to branch-specific physical versions.

These are future implementation requirements already identified by DB-DES-026; this audit confirms they remain open in source. No migration runner code was changed.

## 6. Implementation dependency order retained

The next implementation-ready package must keep the DB-DES-026 gates in order:

1. Exact full-history validator and explicit two-lineage logical migration registry.
2. Transaction design for schema DDL plus migration-history insertion, with explicit PRAGMA-sensitive connection setup and no automatic history repair.
3. Full trigger SQL/dependency manifest for the final effective guard set.
4. Final HeaderBinding and ColumnSlot DDL/rebuild definitions, including every inbound/outbound FK and preserved trigger/index.
5. Total, unambiguous worksheet/TemplateVersion backfill preflight.
6. Scenario approval identity and legacy classification.
7. Normalized one-to-many provenance-input contract and sealing/completeness boundary.
8. Adversarial tests for both lineages, interruption/restart, trigger preservation, scope mismatch, provenance completeness and historical immutability.

No operational database execution is implied. The owner's operational database must remain untouched until a separate, explicit run authorization and all DB-W4 safety gates are met.

## 7. Explicit non-actions

- No source code, ORM, migration, trigger, DDL, seed, catalog, approval, Candidate mapping or workbook was changed.
- No tests, scripts, application commands or migrations were run.
- No operational database was opened, backed up, restored or modified.
- No Stage 7 work was performed.
- No Task status or acceptance percentage was changed by this source audit.


## 8. Phase-0 code increment — exact migration-history prefix validation (2026-12-16)

The source gap identified in §5 for full-history prefix validation has now been addressed in code:

- `src/migrations/runner.py` adds `_validate_migration_history_prefix()`.
- Before applying any migration, the runner now checks that recorded version numbers are exactly contiguous from 1 through the current MAX version and that every recorded name matches the selected clean or historical-v9 lineage.
- The historical-v9 branch is checked against clean v1–8, the exact `codal_excel_source_metadata` v9 marker, and the exact historical-v9 v10+ names.
- The special `legacy_baseline` v1 marker is accepted only when the corresponding pre-existing baseline schema is actually present.
- New regression source was added to `src/tests/test_historical_v9_recovery_lineage.py` for clean and historical-v9 gaps and a forged legacy-baseline marker.

GitHub commits:
- Runner implementation: `47d1399638eac78c749703ea6c57958a4f30a054`, followed by baseline-marker hardening `c70c39f93bc97e4f2d73c5f4f9c17ef9ef5d06dd`.
- Test definitions: `dc1d75c95a7d9344155187ae478f10c483b1e039`, followed by forged-marker regression `96445c6e8446c8b8bc2c26ace34dcdbf410784ea`.

Each updated file was fetched again and exact-content verified. **Tests were not run**; owner execution is required. The runner still applies each migration and records its history row in separate transactions; the DB-DES-026 atomic DDL/history contract and logical migration registry remain open. No operational database or migration was executed.


## 9. Connection and transaction source audit — 2026-12-16

The per-migration source audit is recorded in `DB_DES_029_MIGRATION_TRANSACTION_CONTRACT_AND_CONNECTION_AUDIT.md`. It enumerates the current transaction patterns for every logical migration in the Clean and Historical-v9 paths, including metadata DDL bound to Engine, helper-owned transactions, multiple independent connections, explicit SQLite BEGIN IMMEDIATE blocks, and the raw DBAPI/foreign-key-PRAGMA rebuild.

Key implementation constraint: an outer transaction around the current `migration.apply(engine)` call is not sufficient. All migration operations, inspection, metadata DDL, and the matching ledger insert must use one runner-owned Connection. The shared BANK template scope rebuild needs a dedicated FK-PRAGMA protocol and explicit handling for failures after commit but before PRAGMA restoration.

Owner-reported evidence after exact-prefix validation: `test_historical_v9_recovery_lineage.py` — 4 passed in 2.53s. The transaction refactor and its failure-injection matrix have not been implemented or run. No operational DB was accessed.

## 10. Connection-owned migration implementation progress — 2026-12-16

The first source implementation slice is committed: Clean migrations 1–8 now have Connection callbacks and execute with their history insertion on one runner-owned connection/transaction. The new test module covers DDL rollback after injected failure and successful DDL+ledger commit on the same physical connection.

Not yet converted: Clean 9–19 and Historical-v9 10–20. In particular, the shared BANK template scope rebuild still requires the dedicated PRAGMA protocol; the final Forecast removal migration still has its own transaction/commit; other later migrations retain Engine/helper-owned scopes. Do not treat the transaction refactor as complete.

Commits: runner `723416009e66fab9c23081d41b1eb7fe27772fac`; tests `e6ecd432c70facc2ebe7ef355e3f9178181ffdec` and `a287b554698331e8e5353831b9a1988f1327b2b5`. Test execution is pending owner verification.



---

### Absorbed: DB_DES_027_MIGRATION_13_TO_17_TRIGGER_SOURCE_INVENTORY_AND_LINEAGE_RECONCILIATION.md

# DB-DES-027 — Migration 13–17 Trigger Source Inventory and Lineage Reconciliation

**Status:** Design/source audit only  
**Date:** 2026-12-09  
**Authority:** Read-only inspection of `src/migrations/runner.py` at Git blob `d131ab913d2e88dfed4eae95479ed54715d0c9d2`.  
**Related:** DB-DES-024, DB-DES-025, DB-DES-026.

## 1. Purpose and scope

This addendum inventories the actual trigger DDL and replacement behavior in the migration functions used by the two supported migration lineages. It resolves the DB-DES-026 requirement to inspect the exact source for physical Migration 16 and prevents the phrase “Migrations 13–17” from being interpreted as one common sequence across both lineages.

This is a source-level inventory, not a live-database inventory. No SQLite database was opened, no `sqlite_master` query was run, and no trigger existence or drift was asserted for any operational database.

## 2. Physical version mapping — two distinct lineages

The runner defines two migration lists:

| Logical operation | Clean-install physical version/name | Legacy-v9 recovery physical version/name |
|---|---|---|
| Template catalog creation | 13 `company_report_template_catalog` | 14 `company_report_template_catalog_after_legacy_v9` |
| Catalog guard hardening | 14 `template_catalog_guard_hardening` | 15 `template_catalog_guard_hardening_after_legacy_v9` |
| Catalog mutation hardening | 15 `template_catalog_mutation_hardening` | 16 `template_catalog_mutation_hardening_after_legacy_v9` |
| Canonical value-conversion policy | 16 `canonical_value_conversion_policy` | 17 `canonical_value_conversion_policy_after_legacy_v9` |
| Shared BANK template scope | 17 `shared_bank_template_scope` | 18 `shared_bank_template_scope_after_legacy_v9` |

The two lists call the same Python functions for corresponding logical operations, but physical version numbers and recorded names differ. Therefore:

- “Migration 16” means **value-conversion policy** on clean-install lineage.
- “Migration 16” means **template catalog mutation hardening** on legacy-v9 recovery lineage.
- Any future migration plan, audit evidence, incident record, or schema-history validator must identify both lineage and exact recorded migration name, not just the integer version.
- The DB-DES-026 continuation decision remains: clean lineage next physical version 18; legacy-v9 lineage next physical version 19.

Source: `_migration_list()` lines 1102–1124 and `_legacy_v9_recovery_migration_list()` lines 1125–1140.

## 3. Trigger inventory by logical operation

### 3.1 Template catalog creation

Function: `_apply_company_report_template_catalog`, lines 403–572.  
Physical mapping: clean v13; legacy-v9 v14.

The function creates the catalog tables and the following trigger families:

| Trigger name(s) | Table | Events | Guard purpose |
|---|---|---|---|
| `trg_canonical_report_type_insert`, `trg_canonical_report_type_update` | `canonical_reports` | BEFORE INSERT/UPDATE | Reject unsupported report_type_id unless present in canonical_report_types. |
| `trg_template_identity_immutable`, `trg_template_identity_delete_guard` | `company_table_template` | BEFORE UPDATE/DELETE | Freeze template root identity. |
| `trg_canonical_report_type_delete_guard`, `trg_canonical_report_type_update_guard` | `canonical_report_types` | BEFORE DELETE/UPDATE | Freeze report-type catalog rows. |
| `trg_template_version_delete_guard` | `company_table_template_version` | BEFORE DELETE | Prevent version deletion. |
| `trg_template_version_immutable` | `company_table_template_version` | BEFORE UPDATE | Freeze version identity/hash/creation fields and approved/retired audit fields. |
| `trg_template_version_lifecycle_transition` | `company_table_template_version` | BEFORE UPDATE | Permit only DRAFT→APPROVED, DRAFT→RETIRED, APPROVED→RETIRED. |
| `trg_template_version_approval_guard` | `company_table_template_version` | BEFORE UPDATE | Require active, correctly scoped template approval and matching identity/hash on DRAFT→APPROVED. |
| `trg_template_supersedes_insert_guard` | `company_table_template_version` | BEFORE INSERT | Enforce sequential version number and valid prior non-draft superseded version. |
| `trg_template_node_parent_insert`, `trg_template_node_parent_update` | `template_layout_node` | BEFORE INSERT/UPDATE | Parent must be a containing TABLE node in same worksheet/version; child must be SUBTABLE. |
| `trg_template_header_binding_insert`, `trg_template_header_binding_update` | `template_header_binding` | BEFORE INSERT/UPDATE | INHERIT binding must point to the actual parent TABLE and must not define local HEADER range or local slots. |
| `trg_template_node_range_no_local_inherited_insert/update` | `template_node_range` | BEFORE INSERT/UPDATE | A node with INHERIT binding cannot add a local HEADER range. |
| `trg_template_column_slot_no_local_inherited_insert/update` | `template_column_slot` | BEFORE INSERT/UPDATE | A node with INHERIT binding cannot add local column slots. |
| `trg_{table}_draft_only_{insert,update,delete}` | Seven tables below | BEFORE INSERT/UPDATE/DELETE | Layout rows are mutable only while the owning template version is DRAFT. |

The seven draft-only table expansions are:
- `template_worksheet`
- `template_layout_node`
- `template_node_range`
- `template_header_binding`
- `template_header_cell`
- `template_column_slot`
- `template_extraction_span`

The draft-only trigger looks up the owning TemplateVersion directly for Worksheet/LayoutNode, and through LayoutNode for the remaining node-owned records. UPDATE checks both OLD and NEW ownership; DELETE checks OLD ownership.

**Dependency graph:** canonical report-type and approval/identity guards depend on their canonical catalog/identity/company tables. Template version lifecycle/approval/supersession guards depend on the template root, version table, canonical approvals, companies and active company identity binding. Layout guards depend on Worksheet, LayoutNode, NodeRange, HeaderBinding and ColumnSlot relationships. Draft-only guards cover all seven persisted layout tables.

### 3.2 Catalog guard hardening

Function: `_apply_template_catalog_guard_hardening`, lines 573–670.  
Physical mapping: clean v14; legacy-v9 v15.

Behavior:
- Explicitly drops and recreates `trg_template_version_immutable` so existing installations receive the retired-version audit-field protection.
- Reissues the parent, header inheritance and no-local-inherited guards with `IF NOT EXISTS`; these are idempotent definitions, not replacements when the same trigger name already exists.
- Adds the following trigger names:
  - `trg_template_parent_bounds_update` — BEFORE UPDATE on `template_layout_node`; prevents shrinking/moving a TABLE boundary so existing SUBTABLE children fall outside it.
  - `trg_template_span_no_overlap_insert` and `trg_template_span_no_overlap_update` — BEFORE INSERT/UPDATE on `template_extraction_span`; prevent overlapping row spans for the same node and source column.
  - `trg_template_span_body_insert` and `trg_template_span_body_update` — BEFORE INSERT/UPDATE on `template_extraction_span`; require the span to fit a BODY range.
  - `trg_template_span_slot_insert` and `trg_template_span_slot_update` — BEFORE INSERT/UPDATE on `template_extraction_span`; require a matching column slot, resolving inherited slots through the parent node.

The span guards depend on ExtractionSpan, NodeRange, HeaderBinding, LayoutNode and ColumnSlot. The body/slot guards validate the ownership graph at write time; they do not create HeaderPath or RowAxis semantic identities.

### 3.3 Catalog mutation hardening

Function: `_apply_template_catalog_mutation_hardening`, lines 671–758.  
Physical mapping: clean v15; legacy-v9 v16.

Creates eight triggers:

| Trigger | Table / events | Guard purpose |
|---|---|---|
| `trg_template_span_cross_node_insert`, `trg_template_span_cross_node_update` | ExtractionSpan BEFORE INSERT/UPDATE | Prevent overlapping spans in different nodes of the same worksheet and template version for the same source column. |
| `trg_template_body_range_update_guard` | NodeRange BEFORE UPDATE | Do not alter/remove a BODY range if persisted spans would become uncovered, unless another BODY range still covers them. |
| `trg_template_body_range_delete_guard` | NodeRange BEFORE DELETE | Do not delete the last BODY range covering a persisted span. |
| `trg_template_slot_span_update_guard` | ColumnSlot BEFORE UPDATE | Preserve a slot required by a local or inherited extraction span. |
| `trg_template_slot_span_delete_guard` | ColumnSlot BEFORE DELETE | Preserve a slot required by a local or inherited extraction span. |
| `trg_template_header_binding_update_guard` | HeaderBinding BEFORE UPDATE | A binding-mode/source change must leave every persisted span with a valid local or inherited slot. |
| `trg_template_header_binding_delete_guard` | HeaderBinding BEFORE DELETE | Do not remove a binding while spans still depend on it. |

This migration is not merely a second copy of the insertion guards: it protects existing extraction ownership against later mutations to ranges, slots and bindings. It is a required dependency for any future rebuild or replacement of those tables/triggers.

### 3.4 Canonical value-conversion policy

Function: `_apply_canonical_value_conversion_policy`, lines 1067–1101.  
Physical mapping: clean v16; legacy-v9 v17.

Creates two triggers:
- `trg_canonical_fact_conversion_policy_insert`
- `trg_canonical_fact_conversion_policy_update`

Both are BEFORE triggers on `canonical_financial_facts`. They require a matching row in `financial_metrics` and enforce:
- `CURRENCY_IRR` → `BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1`
- allowed non-monetary types (`PER_SHARE_IRR`, `PERCENTAGE`, `SHARES`, `SHARE_COUNT`, `COUNT`, `TRADE_COUNT`) → `BANK_NON_MONETARY_NO_SCALE_V1`

Historical rows are intentionally left NULL; the function does not backfill or rewrite them. This trigger family is unrelated to Template Catalog ownership and must not be accidentally omitted when planning the clean-lineage v16 equivalent.

### 3.5 Shared BANK template scope

Function: `_apply_shared_bank_template_scope`, lines 759–915.  
Physical mapping: clean v17; legacy-v9 v18.

This migration rebuilds `company_table_template` to support COMPANY and INDUSTRY/BANK scope while retaining the stable table name and existing child references. It:
1. disables foreign-key enforcement on the raw SQLite connection before beginning the rebuild transaction;
2. captures the pre-existing `foreign_key_check` violation set;
3. drops `trg_template_version_approval_guard` before rebuilding the referenced root;
4. creates/copies/swaps the root table and installs partial unique indexes for company and industry scope;
5. drops and recreates:
   - `trg_template_identity_immutable`
   - `trg_template_identity_delete_guard`
   - `trg_template_version_approval_guard`
6. compares post-rebuild FK violations with the prior set and fails if new violations appear; then restores the original foreign-key setting.

The recreated approval guard has two valid scope branches: COMPANY scope uses the active company identity binding; INDUSTRY scope requires the matching active industry identity binding and active industry approval. This is a semantic change from the company-only approval predicate in the catalog-creation migration.

**Rebuild dependency:** the approval trigger directly references the root table being rebuilt. It must be dropped before the root is dropped and recreated only after the replacement table and scope constraints/indexes exist. The function preserves existing child table names and does not rebuild the child tables.

## 4. Replacement and ordering matrix

| Trigger family | First introduced | Later action | Future rebuild implication |
|---|---|---|---|
| Template root identity guards | Catalog creation | Dropped/recreated in shared-scope migration | Preserve exact final definitions from shared-scope migration, not only initial definitions. |
| Template version immutability | Catalog creation | Explicit drop/recreate in guard hardening | Preserve the hardened definition including retired audit fields. |
| Template approval guard | Catalog creation | Dropped before root rebuild, recreated with COMPANY/INDUSTRY branches | Preserve the final shared-scope definition and install only after root replacement. |
| Parent/header inheritance guards | Catalog creation | Reissued with IF NOT EXISTS in hardening | Existing same-name triggers are not replaced by IF NOT EXISTS; source history matters. |
| Span bounds/overlap/body/slot guards | Guard hardening | No later replacement in current runner | Must remain attached to their source tables and be recreated after any table rebuild. |
| Cross-node span and mutation guards | Mutation hardening | No later replacement in current runner | Must be preserved; they protect already-persisted spans against destructive edits. |
| Canonical conversion policy guards | Clean v16 / legacy v17 | No later replacement in current runner | Preserve independently of Template Catalog rebuilds. |

## 5. Important source-level findings and design constraints

1. **Migration 16 ambiguity is resolved:** its function is lineage-dependent. The clean-install physical v16 is the canonical value-conversion policy; the legacy-v9 physical v16 is template mutation hardening. A document or runbook that says only “Migration 16” is incomplete.
2. **The migration list is not a single shared sequence:** template mutation hardening, conversion policy and shared BANK scope shift by one physical version between lineages.
3. **IF NOT EXISTS is not a trigger replacement mechanism:** in Migration 14, most reissued trigger statements will not change an already-existing trigger body. Only the explicit DROP + CREATE for `trg_template_version_immutable` guarantees replacement.
4. **Migration 17's root rebuild has a deliberate trigger dependency:** `trg_template_version_approval_guard` must be removed before dropping `company_table_template`; the final guard must be recreated after the scope-aware root exists.
5. **Migration 15 protects persisted extraction state:** any future rebuild of NodeRange, ColumnSlot, HeaderBinding or ExtractionSpan must inventory both creation-time and mutation-time guards. Preserving only Migration 13/14 triggers is insufficient.
6. **Source inventory is not live inventory:** this audit establishes which DDL the runner intends to issue. It does not establish whether a particular database has every trigger, whether a trigger was manually changed, or whether a partially applied historical migration left drift.
7. **Migration atomicity remains an open runner concern:** the runner currently calls `migration.apply(engine)` and records `schema_migrations` in a separate transaction. The internal transaction used by some migration functions does not make the history insert atomic with the migration. DB-DES-026's hard-stop/recovery design remains applicable.

## 6. Implications for the future Semantic Mapping migration

Before any ORM or Migration implementation is authorized:

- Capture the exact trigger SQL from the target database's `sqlite_master` during a read-only preflight and compare it with the source-defined expected definitions; report missing, extra and divergent triggers separately.
- Record trigger dependencies by table and referenced tables/columns before rebuilding `template_header_binding` or `template_column_slot`.
- Recreate triggers only after all referenced tables, columns, indexes and candidate keys exist.
- Preserve the final post-lineage definitions, not simply the earliest definition with a matching name.
- Keep clean and legacy lineage migration identity explicit in every migration plan and acceptance case.
- Include tests for trigger existence, behavior, replacement semantics, and protection of already-persisted ExtractionSpan records. These are future acceptance requirements; no tests were run for this source audit.

## 7. Non-actions and status

- No ORM/model, migration, trigger, runtime, test, seed, approval, source workbook, or operational database was changed.
- No test, script, application, migration, or database command was executed.
- Stage 7 files and work remain outside this task.
- Task 033 remains 6/8 (75%); overall weighted Database progress remains 65%. This source audit does not satisfy the outstanding approved-workbook matching or acceptance evidence.
- DB-DES-027 is a design/source-audit addendum only and does not authorize implementation.

## 8. Source locations

- `src/migrations/runner.py`:
  - `_apply_company_report_template_catalog`: lines 403–572
  - `_apply_template_catalog_guard_hardening`: lines 573–670
  - `_apply_template_catalog_mutation_hardening`: lines 671–758
  - `_apply_shared_bank_template_scope`: lines 759–915
  - `_apply_canonical_value_conversion_policy`: lines 1067–1101
  - `_migration_list`: lines 1102–1124
  - `_legacy_v9_recovery_migration_list`: lines 1125–1140

