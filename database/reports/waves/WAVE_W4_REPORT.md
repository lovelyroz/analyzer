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
