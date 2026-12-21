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



## Absorbed source reports — migration transaction contracts (historical evidence)

The following complete design and audit reports are consolidated into the W4 record. They define implementation and verification contracts; they do not authorize execution against a persistent database. Later current-source findings and the forward-upgrade hold in the main W4 report supersede dated migration-head snapshots.


---

### Absorbed: DB_DES_029_MIGRATION_TRANSACTION_CONTRACT_AND_CONNECTION_AUDIT.md

# DB-DES-029 — Migration transaction contract and per-migration connection audit

Date: 2026-12-16  
Status: IMPLEMENTATION DESIGN / SOURCE AUDIT — NOT EXECUTED

## 1. Purpose

Define the safe transaction boundary required before adding the next semantic-mapping migrations. The required invariant is:

> For each physical migration, its schema/data changes and exactly one matching `schema_migrations` row are committed on the same database connection and in the same recoverable transaction. If the migration fails before commit, neither the schema changes nor its ledger row may remain committed.

This is a source-level design. No operational database was opened, no migration was executed, and no tests were run in this work.

## 2. Current runner behavior

Current source: `src/migrations/runner.py`.

`Migration.apply` is typed as `Callable[[Engine], None]`. `MigrationRunner.upgrade()` calls `migration.apply(self.engine)` and only afterwards opens a separate `engine.begin()` to insert the history row. That is not an atomic unit.

The migration functions do not share a single connection contract. They use a mixture of:
- `Base.metadata.create_all(bind=engine)` and `LegacyForecastBase.metadata.create_all(bind=engine)`;
- one or more independent `engine.connect()` / `engine.begin()` scopes;
- helpers such as `_add_column_if_missing(engine, ...)` that open their own transactions;
- raw DBAPI access through `engine.raw_connection()`;
- SQLite `BEGIN IMMEDIATE` inside selected migration-owned transactions.

Wrapping the existing call in an outer `engine.begin()` would not solve this: inner Engine operations may check out other physical connections, while nested `begin()` on a Connection is not a general replacement for those Engine scopes.

## 3. Source inventory by migration

| Clean physical version | Historical-v9 physical version | Logical migration | Current transaction pattern | Required conversion |
|---:|---:|---|---|---|
| 1 | pre-existing v1–8 prefix | baseline_schema | Metadata create_all bound to Engine | Bind all DDL to runner-owned Connection |
| 2 | pre-existing v1–8 prefix | mapping_and_derived_schema | Repeated helper-owned transactions plus metadata create_all | Connection-aware column helper and create_all |
| 3 | pre-existing v1–8 prefix | normalized_fact_multi_source_provenance | Metadata create_all bound to Engine | Bind to runner-owned Connection |
| 4 | pre-existing v1–8 prefix | one_current_report_version | Separate read connection and write transaction | Preflight and index creation on same Connection |
| 5 | pre-existing v1–8 prefix | market_daily_jalali_components | Per-column helper transactions | Connection-aware helper |
| 6 | pre-existing v1–8 prefix | fx_rates_jalali_components | Per-column helper transactions | Connection-aware helper |
| 7 | pre-existing v1–8 prefix | forecast_version_repository | Legacy metadata create_all bound to Engine | Bind to runner-owned Connection |
| 8 | pre-existing v1–8 prefix | remove_forecast_output_persistence | Migration-owned transaction | Use runner-owned Connection; remove inner transaction |
| 9 | 10 | canonical_jalali_excel_writer | Multiple read/write connections, helper transactions, metadata create_all | Consolidate all preflight, DDL and data work on one Connection |
| 10 | 11 | market_fx_approval_scope_schema | One Engine transaction with explicit BEGIN IMMEDIATE | Use runner-owned Connection and preserve early write lock |
| 11 | 12 | canonical_share_history | Metadata create_all then a separate trigger transaction | Consolidate create_all and triggers |
| 12 | 13 | valid_jalali_and_derived_input_guards | Engine inspection then separate write transaction | Run preflight and DDL on runner-owned Connection |
| 13 | 14 | company_report_template_catalog | Explicit BEGIN IMMEDIATE inside Engine transaction | Move DDL and seed/preflight to runner-owned Connection |
| 14 | 15 | template_catalog_guard_hardening | Explicit BEGIN IMMEDIATE inside Engine transaction | Move to runner-owned Connection |
| 15 | 16 | template_catalog_mutation_hardening | Explicit BEGIN IMMEDIATE inside Engine transaction | Move to runner-owned Connection |
| 16 | 17 | canonical_value_conversion_policy | Column helper transaction then trigger transaction | Consolidate on runner-owned Connection |
| 17 | 18 | shared_bank_template_scope | Raw DBAPI connection, PRAGMA foreign_keys OFF, BEGIN IMMEDIATE, custom commit/rollback/restore | Dedicated PRAGMA-aware runner protocol; see §5 |
| 18 | 19 | forecast_output_persistence_removed_final | Dedicated connection, explicit BEGIN IMMEDIATE and custom commit/rollback | Reuse runner-owned Connection; no local commit |
| 19 | 20 | nullable_check_integrity_guards | Preflight plus trigger creation in Engine transaction | Move to runner-owned Connection |

The two lineages share logical migration identity but retain their existing physical version/name pairs. No historical version is renumbered.

## 4. Required API and transaction ownership

Target contract:

- `Migration.apply` accepts a SQLAlchemy `Connection`, not an `Engine`.
- `MigrationRunner.upgrade()` checks out one connection for one migration.
- The runner owns transaction begin, history insertion, commit and rollback.
- Migration functions and helpers must not call `Engine.connect()`, `Engine.begin()`, `Engine.raw_connection()`, `Connection.commit()` or `Connection.rollback()` to create independent transaction boundaries.
- All SQLAlchemy inspection and metadata DDL must be bound to that same Connection: `inspect(connection)`, `metadata.create_all(bind=connection, ...)`.
- The matching history row is inserted through that same Connection only after migration apply and postconditions succeed.
- Any exception before commit rolls back both migration effects and the history insert.
- The runner must not auto-repair a schema-ahead/ledger-behind state. It must stop and preserve evidence; recovery remains a separate explicit process.

For SQLite, the transaction must acquire its write reservation before migration preflight that could otherwise race with a writer. Where required, use a physical `BEGIN IMMEDIATE` on the checked-out DBAPI connection and coordinate SQLAlchemy transaction state explicitly; do not issue a second BEGIN from inside an already active transaction.

## 5. PRAGMA-sensitive migration 17/18

`_apply_shared_bank_template_scope()` is the exceptional migration. It rebuilds `company_table_template` while temporarily disabling SQLite foreign-key enforcement. SQLite does not allow changing `PRAGMA foreign_keys` in the middle of a transaction.

The final protocol must therefore be:

1. Check out the exact Connection that will execute the migration and insert the ledger row.
2. Read and record the original `PRAGMA foreign_keys` value before beginning a transaction.
3. Set `PRAGMA foreign_keys=OFF` on that same DBAPI connection, outside a transaction; verify it is OFF.
4. Start the physical `BEGIN IMMEDIATE` on that connection.
5. Execute the complete rebuild, object preservation, row equality checks, FK-delta check, and all migration postconditions on that connection.
6. Insert the exact historical-v9 or clean physical ledger row on that same connection, still inside the transaction.
7. Commit once.
8. Restore the original FK PRAGMA outside the transaction and verify the restored value.
9. Re-run read-only FK/integrity and ledger postconditions after restore.
10. If any step before commit fails, roll back and restore the original PRAGMA. If commit succeeds but PRAGMA restoration or post-commit verification fails, do not claim rollback: preserve the database and enter explicit recovery/stop handling. A committed migration plus failed connection cleanup is not safely reversible by pretending the transaction rolled back.

The runner must distinguish a transaction that has not committed from a post-commit connection-restoration failure. It must never insert a second history row or automatically retry this migration after an ambiguous commit outcome.

## 6. SQLite transaction semantics and connection setup

- A SQLAlchemy `Connection.begin()` alone is not sufficient evidence that the SQLite driver emitted a physical BEGIN before DDL under sqlite3 legacy transaction control.
- The implementation must explicitly control the physical transaction boundary for SQLite and test it using the actual DBAPI connection.
- PRAGMA-sensitive setup must occur before the physical transaction. Do not toggle `foreign_keys` after BEGIN.
- `foreign_key_check` is a diagnostic query and does not replace enabling FK enforcement for subsequent writes.
- Preserve the original per-connection FK setting, including when it was already OFF; do not assume it is always ON.
- Any connection event or engine-level FK initialization must be reconciled with migration 17's temporary OFF state. Do not introduce an event hook that silently re-enables FKs while the rebuild is in progress.
- The implementation must not change the configured application database URL, discover or switch database files, or open the owner's operational DB.

## 7. Required test matrix before considering the contract implemented

All tests use disposable SQLite files and are source additions only; the owner runs them locally.

1. For both Clean and Historical-v9, a migration that performs DDL and then raises leaves neither its schema effects nor its history row.
2. A successful migration commits its DDL and exact matching ledger row together.
3. A simulated failure immediately before commit rolls back both.
4. A simulated connection interruption/ambiguous commit is detected and does not trigger blind replay.
5. The runner uses one physical DBAPI connection for apply and ledger insert.
6. SQLite DDL is demonstrably inside the intended physical transaction, not merely a SQLAlchemy logical transaction.
7. Migration 17/18 restores FK PRAGMA to its original ON and OFF states in success and pre-commit failure cases.
8. Migration 17/18 preserves caller-created indexes/triggers, exact row values, and the pre-existing FK violation set; no new FK violations are introduced.
9. Existing migration 18/19 Forecast dependency checks remain on the same connection and rollback correctly.
10. Repeated `upgrade()` remains idempotent after a fully committed migration.
11. Exact-prefix validation rejects gaps, wrong names and mixed lineages before any schema change.
12. No test references the configured operational DB path; all use `tmp_path` disposable databases.

## 8. Implementation sequence

1. Introduce a runner-owned transaction executor and connection-based Migration type without changing migration behavior yet.
2. Convert connection-independent migrations and metadata helpers first (v1–8, 11, 13–16, 19/20).
3. Convert multi-connection preflight migrations (v4, v9, v10, v12, v16) and remove helper-owned transactions.
4. Convert the Forecast-removal migration to caller-owned transaction without local commit.
5. Implement the special FK-PRAGMA protocol for shared BANK scope rebuild last, with explicit state handling.
6. Add logical migration registry entries for each shared logical identity and its clean/historical physical pair.
7. Run the new transaction matrix and the existing lineage/integrity/rebuild suites locally by owner.
8. Only after owner evidence, append the exact trigger manifest and continue to HeaderBinding/ColumnSlot rebuild design.

Do not attempt a mechanical global replacement of `engine.begin()` with `connection.begin()`; it would create nested transaction errors and would not solve the raw-connection/PRAGMA boundary.

## 9. Current implementation state and non-actions

- Exact full-history prefix validation is implemented in `src/migrations/runner.py`; the owner reported `test_historical_v9_recovery_lineage.py`: 4 passed in 2.53s.
- The connection-owned atomic DDL/history contract described here is NOT implemented.
- Stable logical migration registry is NOT implemented.
- No migration, migration rehearsal, operational DB read/write, backup or restore was executed.
- No tests were run by the assistant. The only test evidence in this document is the owner-reported four-test result above.
- No Task acceptance status or percentage is changed by this design.
## 10. First implementation slice — connection-owned migrations 1–8 (2026-12-16)

The Clean lineage migrations 1–8 now use a connection-native callback contract:

- `Migration.apply_connection` accepts a SQLAlchemy `Connection`.
- The runner checks out one connection, begins a transaction, and on SQLite issues `BEGIN IMMEDIATE` so DDL participates in a physical transaction under sqlite3 legacy transaction control.
- The migration callback and matching `schema_migrations` insert execute on that same connection before one commit.
- Failures before commit roll back the transaction.
- Migrations 1–8 were converted: baseline schema, mapping/derived schema, normalized provenance, current ReportVersion index, Market Jalali components, FX Jalali components, Forecast repository, and removal of retired Forecast output persistence.
- A new test module covers rollback of DDL after an injected failure and commit of DDL plus ledger on one physical checkout.

Source commit: `723416009e66fab9c23081d41b1eb7fe27772fac`.  
Test source commit: `e6ecd432c70facc2ebe7ef355e3f9178181ffdec`; connection identity assertion correction: `a287b554698331e8e5353831b9a1988f1327b2b5`.

This is deliberately incremental. Clean migrations 9–19 and Historical-v9 migrations 10–20 still use the legacy Engine-owned callback and separate ledger transaction. The special shared BANK rebuild, Forecast removal finalization, and remaining preflight/DDL migrations have not been converted. The new tests have NOT been run by the assistant or owner yet.




---

### Absorbed: DB_DES_029_SQLITE_REBUILD_ENGINE_AND_MIGRATION_ATOMICITY_CONTRACT.md

# DB-DES-029 — SQLite Rebuild Engine and Migration Atomicity Contract

**Status:** DESIGN ONLY — NOT IMPLEMENTATION AUTHORIZATION  
**Date:** 2026-12-09  
**Scope:** SQLite schema migrations, controlled table rebuilds, migration-history integrity, and restart/failure behavior.  
**Depends on:** DB-DES-024, DB-DES-025, DB-DES-026, DB-DES-027, DB-DES-028.

## 1. Purpose and non-goals

This contract defines the minimum architecture required before a reusable SQLite table-rebuild facility or the semantic-mapping forward migrations may be implemented.

It addresses two coupled hazards:

1. A table rebuild can alter or lose dependent schema objects and referential relationships even when copied rows appear correct.
2. The current runner applies a migration and records its `schema_migrations` row in separate transactions. A process failure between those operations can leave schema changes committed while history still says the migration is pending.

The target is a migration execution unit in which the selected lineage, schema/data transformation, dependent-object reconstruction, postconditions, and migration-history insertion have one unambiguous commit outcome.

This document does **not** authorize changes to ORM models, migration code, triggers, data, or any operational database. It does not claim that the current runner already satisfies this contract. It does not prescribe a universal SQL generator that guesses arbitrary table definitions or dependencies.

## 2. Source-grounded current-state findings

The current `src/migrations/runner.py` establishes the following:

- `Migration.apply` is typed as `Callable[[Engine], None]`; migrations receive an Engine rather than a Runner-owned Connection.
- `MigrationRunner.upgrade()` calls `migration.apply(self.engine)` and then inserts the history row in a separate `engine.begin()` block. The schema operation and history record are therefore not one transaction.
- The runner selects clean-install versus legacy-v9 recovery by the recorded v9 name. It checks names of already-applied migrations from version 10 onward against the selected list, but does not yet validate the entire ordered history, all gaps, duplicates, or every pre-v9 name against a complete lineage manifest.
- `_sqlite_rebuild_rate_type_check` is deliberately limited to `fx_rates` and `fx_conversion_rules`; it refuses any other table that references the target. It copies the table columns, drops the original, renames the replacement, and recreates only captured explicit index/trigger SQL. It is not a general inbound-FK rebuild.
- `_apply_shared_bank_template_scope` uses a dedicated raw DBAPI connection, turns `PRAGMA foreign_keys` off before `BEGIN IMMEDIATE`, rebuilds one known root table, manually recreates known indexes/triggers, compares the post-rebuild FK violation set against the baseline, commits, and restores the original FK setting. This is a specialized migration implementation, not a reusable general facility.
- Several migration functions open their own `engine.begin()` blocks. Some also issue `BEGIN IMMEDIATE` inside those blocks. A connection-owned transaction API therefore requires a deliberate migration-interface refactor; simply wrapping existing Engine-based functions in another transaction is unsafe and may create nested/independent transaction behavior.

These are source observations, not live-database findings. No operational database was inspected.

## 3. Design principles

1. **Runner owns the connection and transaction.** A migration must not independently open another Engine connection for schema/data work.
2. **History is part of the migration transaction.** A migration is either wholly committed with its history row or wholly rolled back without it.
3. **Lineage is explicit.** Physical version integers are meaningful only together with the exact lineage identity and migration name.
4. **Rebuild is manifest-driven.** Every table rebuild declares its source/target schema, copy mapping, dependencies, and acceptance checks. No generic inference from ORM metadata alone.
5. **Fail closed.** Unknown schema, unknown history, unexpected objects, unclassified FK violations, or failed postconditions stop before commit.
6. **Preserve user data and historical meaning.** No silent coercion, inferred values, deletion of unknown rows, or rewriting of old migration history.
7. **No blind retry after ambiguous outcomes.** A database that cannot be proven to be at a known pre- or post-migration state is quarantined for explicit recovery.
8. **SQLite-specific mechanics are explicit.** Connection-scoped PRAGMAs, transaction start, DDL behavior, and FK validation are part of the contract, not incidental implementation details.

## 4. Migration identity and complete history validation

### 4.1 Logical identity

Every migration must have a stable logical identifier independent of its physical integer, for example:

- `template_binding_column_slot_worksheet_scope_v1`
- `semantic_mapping_catalog_v1`

The logical identifier is a design requirement for future runner metadata or a deterministic lineage manifest. Existing `schema_migrations(version, name, applied_at)` rows must not be rewritten to retrofit identifiers.

### 4.2 Known physical lineages

The currently documented lineages remain distinct:

| Logical operation | Clean-install | Legacy-v9 recovery |
|---|---:|---:|
| Template Catalog | 13 | 14 |
| Catalog guard hardening | 14 | 15 |
| Catalog mutation hardening | 15 | 16 |
| Canonical value-conversion policy | 16 | 17 |
| Shared BANK template scope | 17 | 18 |
| First future continuation | 18 | 19 |

The next semantic-mapping migrations must use the physical continuation appropriate to the selected lineage. A version number alone must never select a migration.

### 4.3 Required validation before any new migration

The Runner must read the complete history ordered by version and validate:

- exactly one row per version (the PK should enforce this, but preflight still verifies schema compatibility);
- versions form the exact permitted sequence for the selected lineage, with only explicitly documented legacy baseline exceptions;
- every recorded `(version,name)` pair matches the selected manifest;
- no unexpected version, duplicate logical operation, unknown name, mixed-lineage name, gap, or out-of-order legacy condition exists;
- the v9 identity is recognized before selecting a post-v9 lineage;
- the current schema fingerprint/inventory is compatible with the last recorded migration boundary.

Do not use `MAX(version)` as a substitute for validating all rows. Do not infer a lineage from whichever migration name happens to be largest. Do not repair a history gap by inserting a guessed row.

The known `legacy_baseline` adoption case must remain an explicit, narrowly scoped exception with its own schema preconditions; it must not become a general mechanism for accepting missing history.

## 5. Runner-owned atomic migration unit

### 5.1 Required execution shape

The target API is conceptually:

- `Migration.apply(connection, context)`
- `MigrationRunner` owns the Connection, lineage selection, transaction, and history insertion.
- `context` carries immutable migration identity and declared execution capabilities; it does not permit a migration to open an independent connection.

For a normal transactional migration, the required unit is:

1. Acquire one dedicated connection.
2. Validate lineage/history and migration preconditions.
3. Begin one explicit write transaction (the SQLite implementation must use a deliberate `BEGIN IMMEDIATE` strategy where required).
4. Execute all DDL, data transformations, index/trigger creation, and migration postconditions through that same connection.
5. Insert the exact `schema_migrations` row through that same connection.
6. Commit once.
7. Release the connection.

Any exception before commit rolls back both schema/data changes and the history insertion.

### 5.2 No independent Engine transactions inside migrations

A migration in the new API must not call:

- `engine.begin()`;
- `engine.connect()` to perform part of the same migration;
- `engine.raw_connection()` to create a second connection;
- a helper that silently opens its own connection.

Connection-scoped helpers receive the caller's Connection or the same DBAPI connection explicitly. A migration may use read-only metadata helpers only if they are bound to that same connection and do not start independent transactions.

The existing migrations are not compatible with this contract merely by changing the function annotation. Their transaction boundaries must be individually refactored and reviewed. No such refactor is authorized by this design document.

### 5.3 Transaction API and SQLAlchemy boundary

The implementation must choose and document one supported SQLAlchemy/SQLite transaction-control pattern. It must not mix an already-active SQLAlchemy transaction with a second raw `BEGIN` statement.

In particular, issuing `BEGIN IMMEDIATE` after an SQLAlchemy transaction has already emitted a DBAPI BEGIN can fail with a nested-transaction error. Conversely, relying on implicit/legacy sqlite3 transaction behavior without a tested contract is unacceptable.

The implementation design must specify:

- how the SQLAlchemy Connection is acquired;
- how `BEGIN IMMEDIATE` is issued exactly once;
- how SQLAlchemy's transaction state tracks the DBAPI transaction;
- how commit/rollback is performed;
- how connection invalidation and process interruption are handled;
- which SQLAlchemy and sqlite3 versions are supported.

Do not claim that the current `with engine.begin()` plus `BEGIN IMMEDIATE` pattern is universally safe. It requires an explicit, version-tested transaction-control design.

### 5.4 Atomicity boundary

For the supported transactional migrations, all of the following belong to the same transaction:

- target table creation;
- source data copy/backfill;
- source table replacement/drop;
- index creation;
- trigger drop/recreation;
- migration-specific validation;
- final FK check;
- history-row insertion.

A migration must not commit internally. A migration that cannot meet this atomicity boundary must be classified as a separately designed exceptional protocol and must not be run through the ordinary migration path.

## 6. SQLite foreign-key PRAGMA protocol

### 6.1 Connection scope

`PRAGMA foreign_keys` is connection-scoped. It must be read, changed, and restored on the exact DBAPI connection used for the rebuild. Setting it on one pooled connection and performing DDL on another is invalid.

### 6.2 Timing

SQLite does not allow changing `PRAGMA foreign_keys` while a transaction is active; an attempted change does not provide the intended enforcement transition. Therefore:

- read the original setting before starting the migration transaction;
- if the declared rebuild plan requires FK enforcement to be disabled, set it before beginning the transaction;
- verify the resulting setting before proceeding;
- begin the transaction on that same connection;
- never toggle it mid-transaction;
- after commit or rollback, restore the original setting on the same connection and verify restoration before returning the connection to the pool.

If restoration fails, invalidate/discard the connection rather than returning a connection with unknown FK behavior to the pool.

### 6.3 Prefer FK-on rebuilds where feasible

A rebuild plan must first assess whether it can be performed with foreign-key enforcement enabled. Do not disable FKs by default.

If inbound references or SQLite's table-replacement mechanics make FK-off necessary, the migration manifest must declare why, identify all affected references, and include explicit pre/post FK validation. `PRAGMA defer_foreign_keys` is not a general substitute for this protocol and must not be assumed to make arbitrary DROP/rename sequences safe.

### 6.4 Baseline and post-rebuild FK violations

Capture a deterministic baseline `PRAGMA foreign_key_check` result before structural changes, represented with enough information to compare table, rowid, parent table, and FK identifier. After reconstruction, run the same check.

For a database with historical violations, the migration may proceed only if:
- the baseline is captured and classified;
- no new violation appears;
- no baseline violation disappears or changes identity unexpectedly unless the migration explicitly repairs it under a separately approved data policy;
- all references affected by the target rebuild are independently validated.

Set subtraction of raw tuples is necessary but not sufficient if table renames change reported table names or rowids. The manifest must define stable comparison semantics for the specific rebuild. Unknown or unclassifiable differences are a hard stop.

A clean database must end with an empty FK-check result.

## 7. Rebuild manifest: required per-table declaration

The facility is reusable at the mechanics level, but every rebuild remains explicitly specified. A rebuild manifest must contain:

1. **Identity:** migration logical ID, lineage(s), target table, source schema fingerprint, expected target schema fingerprint, and reserved shadow name.
2. **Preconditions:** required source columns, table SQL, expected PK/unique keys, row-count bounds if applicable, and data invariants.
3. **Inbound references:** every table and FK that references the target, including composite columns, actions, and deferred status.
4. **Outbound references:** every FK declared by the target and its parent keys/actions.
5. **Schema objects:** explicit indexes, partial indexes, triggers attached to the target, triggers on other tables that reference it, and views or other schema SQL that depend on it.
6. **Copy mapping:** ordered destination columns and explicit source expressions/defaults for every destination column. No `SELECT *` and no implicit reliance on column order.
7. **Data semantics:** deterministic backfill rules, NULL policy, default policy, type conversion policy, and explicit handling of rows that cannot be mapped.
8. **Sequence behavior:** whether the table uses AUTOINCREMENT and the expected `sqlite_sequence` behavior.
9. **Reconstruction plan:** exact create/copy/validate/swap sequence and ordered recreation of dependent objects.
10. **Postconditions:** row/key equality or approved transformation proof, FK checks, uniqueness checks, trigger inventory equality, schema fingerprint, and migration-history row.
11. **Failure policy:** rollback expectations, reserved-name collision behavior, and recovery/stop instructions.

A generic engine may validate and execute this manifest. It must not synthesize missing pieces by guessing.

## 8. Schema-object dependency inventory

Before a rebuild, inspect the actual database schema on the migration connection, not only ORM metadata or source migration text.

At minimum inventory:

- `sqlite_master` table/index/trigger/view entries and their SQL;
- `PRAGMA table_xinfo` (not only table_info) for columns, including hidden/generated columns where supported;
- `PRAGMA index_list` and `PRAGMA index_xinfo`;
- `PRAGMA foreign_key_list` for the target and every table that references it;
- `PRAGMA table_list` where supported, to identify virtual/shadow table situations;
- `sqlite_sequence` when AUTOINCREMENT applies;
- views and triggers whose SQL refers to the target or to objects being replaced.

The inventory must distinguish:
- objects attached to the target table;
- objects attached elsewhere but referencing the target;
- objects with explicit dependencies on other objects being rebuilt;
- application-level dependencies not represented in SQLite schema SQL.

SQLite does not expose a complete dependency graph for arbitrary SQL expressions. Text search of SQL definitions is only a candidate discovery aid, not proof of dependency absence. If a view, trigger, virtual table, generated expression, or extension dependency cannot be classified safely, stop and require an explicit migration-specific treatment.

Preserve caller-created indexes/triggers only when their SQL and semantics are compatible with the target schema. If a caller-created object cannot be recreated unchanged, do not silently drop or rewrite it; stop for an explicit compatibility decision.

## 9. Deterministic table rebuild sequence

The following is a required planning sequence, not a universal executable recipe. Exact ordering must be validated against the target's inbound FK graph and SQLite version.

### Phase A — preflight, before destructive DDL

1. Confirm selected lineage and exact pending migration identity.
2. Verify the source table's normalized DDL against the expected source contract.
3. Inventory all inbound/outbound FKs and schema objects.
4. Confirm the reserved shadow name is absent from all relevant SQLite namespaces.
5. Validate source data against the destination constraints before copying.
6. Record row count, primary-key set, unique-key sets, AUTOINCREMENT sequence, schema-object definitions, and FK baseline.
7. Verify all dependent trigger/view definitions can be reconstructed.
8. Confirm backup/recovery policy for the operational deployment; the migration itself must not silently create an unmanaged backup file.

### Phase B — transactional reconstruction

1. Apply the declared connection-level FK mode before transaction start.
2. Begin the single migration transaction.
3. Drop only the explicitly listed dependent triggers/views that must be removed to avoid invalid intermediate references. Record their exact definitions in the migration manifest/source, not as an opaque runtime cache alone.
4. Create the shadow table using explicit target DDL, including column types, nullability, defaults, CHECK constraints, collations, generated-column semantics where supported, PK/UNIQUE constraints, and outbound FKs.
5. Copy rows with an explicit ordered column list and explicit expressions.
6. Validate copied row count and key/value equivalence before touching the original table.
7. Reconcile AUTOINCREMENT state where required; never assume copying max IDs alone preserves the prior sequence high-water mark.
8. Perform the declared swap using the migration-specific FK-safe sequence. The implementation must account for SQLite's ALTER TABLE rename behavior and how inbound FK declarations are rewritten. Do not assume that renaming the old table aside and renaming the shadow table into place is equivalent to dropping/replacing the original.
9. Recreate indexes and triggers in dependency order, including cross-table triggers. Recreate views only after all referenced objects exist.
10. Run all postconditions and FK checks.
11. Insert the migration-history row.
12. Commit once.

### Phase C — after transaction

1. Restore the connection's original FK PRAGMA setting and verify it.
2. Return the connection to the pool only if its transaction and PRAGMA state are known.
3. Emit a concise migration result including logical identity, physical lineage/version, and verified postconditions.

If any phase before commit fails, rollback must restore the pre-migration schema/data/history state. If a failure occurs after commit but before the caller receives success, the next invocation must inspect and validate the complete history and post-schema state; it must not blindly reapply the migration.

## 10. Data and schema preservation requirements

For every rebuild, prove preservation or an explicitly approved transformation for:

- every primary key and composite key;
- every row, including rows with NULLs and unusual but valid values;
- all non-target columns and their exact values;
- type affinity and declared type;
- NOT NULL, DEFAULT, CHECK, UNIQUE and collation semantics;
- PK ordering and AUTOINCREMENT behavior;
- outbound FK targets, columns, ON UPDATE/DELETE actions and deferrability;
- inbound FK references and their parent-column targets;
- partial and expression indexes;
- attached and cross-table triggers;
- dependent views;
- any table-specific SQLite features in use.

Use explicit canonical serialization/hashing outside SQLite when a cryptographic digest is required. Core SQLite does not provide a guaranteed built-in SHA-256 function. A hash is supplementary evidence, not a replacement for key-set, row-count, constraint, and semantic validation.

Do not rely solely on row counts: a delete plus duplicate insert can preserve count. Do not rely solely on a digest without a stable serialization definition. For small/medium migration tables, exact ordered key/value comparison may be preferable; for larger tables, use deterministic chunked comparison with documented ordering and serialization.

## 11. Failure, restart, and recovery states

### 11.1 Supported ordinary outcomes

- **Preflight rejected:** no schema/data/history mutation occurred.
- **Transactional failure before commit:** transaction rolled back; old schema/data and absent history row remain.
- **Committed success:** new schema/data and exact history row are both present.
- **Commit outcome uncertain to caller:** reopen a fresh connection and validate complete lineage history plus migration-specific postconditions. If both prove committed, report already applied; if both prove not applied and the old schema is intact, a controlled retry may be considered. Any mixed/ambiguous state is a hard stop.

### 11.2 Forbidden recovery behavior

- Blindly rerunning a migration after a schema-applied/history-missing state.
- Manually inserting a missing `schema_migrations` row to silence the runner.
- Deleting or editing historical migration rows.
- Treating `IF NOT EXISTS` as proof that a partially applied migration is safe to resume.
- Dropping an unexpected shadow table or object without proving its ownership and state.
- Continuing when schema and history disagree.

### 11.3 Exceptional non-transactional work

If a future migration includes an operation that SQLite cannot roll back transactionally, it must not be mixed into the ordinary atomic migration path. It requires a separately approved journaled protocol with durable phases, idempotent phase markers, backup/restore evidence, crash injection acceptance, and operator recovery instructions. No such exception is currently authorized.

## 12. Runner refactor requirements

Before the semantic-mapping migrations are implemented, the runner must be refactored to:

1. Represent both physical lineages explicitly and validate the complete ordered history.
2. Introduce stable logical migration identities without rewriting historical rows.
3. Pass a Runner-owned Connection and immutable migration context to each new migration.
4. Ensure each migration performs no independent connection/transaction work.
5. Insert the migration history row within the same transaction as schema/data work.
6. Provide a dedicated, documented SQLite transaction-start strategy compatible with SQLAlchemy's transaction state and `BEGIN IMMEDIATE`.
7. Provide connection-scoped FK PRAGMA handling, restoration, and pool invalidation on restoration failure.
8. Support migration-specific preflight/postcondition hooks within the same connection.
9. Fail closed on unknown history, schema drift, unexpected shadow names, unclassified schema objects, or incomplete postconditions.
10. Keep legacy migration behavior frozen; any conversion to the new API must preserve the exact existing lineage semantics and be separately reviewed.

The refactor itself should be split into an independently testable runner change before introducing the semantic-mapping table rebuilds. Do not combine runner architecture changes and a large semantic data migration into one opaque release.

## 13. Application to DB-DES-028

For the planned `TemplateHeaderBinding` and `TemplateColumnSlot` rebuilds:

- the two target tables must have separate explicit manifests, even if a single logical migration coordinates them;
- `worksheet_id` backfill must derive only from the owning `TemplateLayoutNode` and must prove exactly one owner row for every source row;
- HeaderBinding owner and source-node relationships must be validated against the same worksheet and template version, including direct-parent semantics for INHERIT;
- ColumnSlot's new composite candidate key and FK must be validated without altering existing node-scoped uniqueness;
- all attached triggers and the cross-table dependent triggers identified in DB-DES-028 must be dropped/recreated in a declared order;
- `TemplateNodeRange`, `TemplateHeaderCell`, and `TemplateExtractionSpan` must not gain redundant worksheet columns under the current V1 decision;
- existing trigger SQL must be captured from the actual database and compared with the expected source definition before replacement;
- pre/post row/key equality, exact worksheet ownership, FK baseline comparison, and trigger inventory must all pass before history insertion.

The migration must not begin if the live schema's trigger inventory differs from the known migration lineage in a way that cannot be explained. Source-code inventory alone is not sufficient evidence of the operational database state.

## 14. Acceptance matrix for future implementation

| ID | Acceptance condition | Required evidence |
|---|---|---|
| M29-01 | Full history validation | clean and legacy lineage fixtures; unknown name, gap, mixed lineage, duplicate and out-of-order cases rejected |
| M29-02 | Atomic schema + history | forced failure after DDL, after copy, after trigger recreation, and before history insert leaves old schema/data/history intact |
| M29-03 | Commit uncertainty handling | reopen-and-verify distinguishes committed from rolled-back state; ambiguous state hard-stops |
| M29-04 | Connection ownership | instrumentation proves one DBAPI connection for PRAGMA, DDL, copy, checks and history |
| M29-05 | FK PRAGMA discipline | FK setting changed only before transaction; restored after commit/rollback; failed restoration invalidates connection |
| M29-06 | Inbound/outbound FK preservation | composite and action-specific fixtures pass; no new violations; clean DB ends with none |
| M29-07 | Schema-object preservation | indexes, partial/expression indexes, triggers and views match declared expected inventory |
| M29-08 | Data preservation | exact key/value comparison, row count, sequence and approved transformation checks |
| M29-09 | Shadow collision safety | unexpected reserved object causes stop without deletion |
| M29-10 | Existing specialized migrations | FX and shared BANK migrations retain their behavior and historical lineage on supported fixtures |
| M29-11 | DB-DES-028 target rebuild | worksheet ownership, OWN/INHERIT, spans and all dependent trigger guards preserved |
| M29-12 | No operational side effects | migration tests use disposable fixtures; production/active DB is never used for acceptance testing |

Tests for this matrix must include process/crash simulation where feasible, not only Python exceptions. The implementation agent must not claim crash safety solely from unit tests that raise an exception in-process.

## 15. Implementation sequence and stop gates

1. **Read-only preflight specification:** finalize lineage fixtures and schema-object inventory format.
2. **Runner transaction architecture:** implement and test connection ownership, history atomicity, and failure handling independently of semantic mapping.
3. **Migration API adaptation:** refactor migrations in controlled batches; verify each lineage on disposable databases.
4. **Reusable rebuild executor:** implement only the mechanics described by explicit manifests; do not add heuristic schema inference.
5. **DB-DES-028 migration:** implement HeaderBinding/ColumnSlot rebuild only after live preflight, trigger inventory, and runner gates pass.
6. **Semantic mapping migrations:** proceed in DB-DES-024's staged order only after the preceding gates are closed.

A failure at any gate blocks downstream migrations. No schema or operational database change is authorized by DB-DES-029.

## 16. Explicit status and boundaries

- DB-DES-029 is a design contract only.
- No ORM, Python migration, runner, trigger, schema, seed, approval, source data, or operational database was changed.
- No tests, scripts, database commands, or migrations were executed.
- No cryptographic digest was computed for operational data.
- Stage 7 files and tasks were not touched.
- Database Task 033 remains 6/8 (75%); weighted Database progress remains 65%. This design work does not satisfy the pending workbook fingerprint/reference-workbook acceptance criteria.
- Next step: a read-only reconciliation of this contract against the exact SQLAlchemy/SQLite transaction APIs and the current migration functions, followed by a separately scoped authorization before any runner implementation.



---

### Absorbed: DB_DES_030_SQLALCHEMY_SQLITE_TRANSACTION_API_RECONCILIATION.md

# DB-DES-030 — SQLAlchemy/SQLite Transaction API Reconciliation for the Migration Runner

**Status:** READ-ONLY SOURCE RECONCILIATION / DESIGN DECISION  
**Date:** 2026-12-09  
**Depends on:** DB-DES-024 through DB-DES-029  
**Scope:** `src/migrations/runner.py`, SQLAlchemy Connection/Engine transaction boundaries, sqlite3 PRAGMA behavior, and a safe refactor sequence.

## 1. Purpose

DB-DES-029 established the target contract for atomic migrations and controlled SQLite rebuilds. This addendum reconciles that contract with the current source implementation and identifies which parts are directly supported by SQLAlchemy/SQLite semantics, which are current implementation defects, and which require a version-pinned integration test before implementation.

This is a source-level design review. No test, Python command, migration, SQLite database, or application was executed.

## 2. Exact current API surface in `runner.py`

The current source declares:

```python
@dataclass(frozen=True)
class Migration:
    version: int
    name: str
    apply: Callable[[Engine], None]
```

The runner invokes `migration.apply(self.engine)`; only after that function returns does it open a new `engine.begin()` block and insert the `schema_migrations` row. Thus the migration operation and its history insertion are structurally separate.

The current functions also have materially different transaction behavior:

| Function / family | Current connection behavior | Atomicity implication |
|---|---|---|
| `_apply_baseline` | `Base.metadata.create_all(bind=engine)` | Uses Engine-level connection management; not Runner-owned transaction. |
| `_add_column_if_missing` | Inspects Engine, then opens its own `engine.begin()` for ALTER | Cannot participate in an outer Runner transaction; a migration can partially commit additive changes. |
| `_apply_mapping_and_derived_schema` | Calls helper repeatedly, then metadata create_all on Engine | Several independent transaction/connection boundaries. |
| `_apply_report_current_version_index` | Read via `engine.connect()`, then index creation in `engine.begin()` | Preflight and DDL are not protected by one write transaction. |
| `_apply_canonical_jalali_excel_schema` | Multiple independent connects/begins plus metadata create_all | Not a single atomic migration unit. |
| `_apply_market_fx_approval_scope_schema` | `engine.begin()`, then FX rebuild and additive DDL/triggers | FX rebuild shares this connection; however Runner history remains separate. |
| `_apply_canonical_share_history` | metadata create_all on Engine, then separate `engine.begin()` | Multiple boundaries. |
| `_apply_valid_jalali_and_derived_input_guards` | Preflight via Engine inspector; then `engine.begin()` for validation/indexes/triggers | Preflight can race with schema/data changes; Runner history separate. |
| `_apply_template_catalog_guard_hardening` | `engine.begin()`, then executes raw `BEGIN IMMEDIATE` as first SQL statement | Relies on SQLite driver transaction mode and SQLAlchemy begin-event behavior; not a portable nested-transaction pattern. |
| `_apply_template_catalog_mutation_hardening` | Same `engine.begin()` + first-statement `BEGIN IMMEDIATE` pattern | Same qualification. |
| `_apply_canonical_value_conversion_policy` | Calls `_add_column_if_missing` before a separate trigger transaction | Column addition may commit even if later trigger creation/history insertion fails. |
| `_apply_shared_bank_template_scope` | `engine.raw_connection()`; raw cursor, FK OFF, `BEGIN IMMEDIATE`, internal commit/rollback, own PRAGMA restoration | Bypasses SQLAlchemy Connection ownership and commits schema independently of Runner history. |

The above differences mean the migration API cannot be converted safely by changing only `Callable[[Engine], None]` to `Callable[[Connection], None]`. Each migration must be adapted so every schema inspection, validation, DDL statement, data copy, trigger operation, and metadata operation is bound to the supplied Connection.

## 3. Important qualification: SQLAlchemy transaction state vs SQLite BEGIN

SQLAlchemy 2.x tracks a logical `Connection` transaction. The SQLite DBAPI driver may, depending on Python/sqlite3 transaction-control mode and SQLAlchemy dialect configuration, defer emitting a physical `BEGIN` for some statement classes.

Consequently, two statements that look similar at the Python layer are not equivalent in every configuration:

- Entering `with engine.begin() as connection` creates SQLAlchemy transaction scope.
- Executing literal `BEGIN IMMEDIATE` through that Connection may or may not be the first physical BEGIN, depending on driver transaction mode and whether an earlier statement already caused a DBAPI transaction to start.

The current two Template Catalog functions execute `BEGIN IMMEDIATE` as their first SQL statement inside `engine.begin()`. This source shape is not enough to prove it fails, nor enough to certify it across supported Python/sqlite3/SQLAlchemy versions. The design must not label it a definite nested-BEGIN bug without a version-specific reproduction. It is an undocumented dependency that must be replaced by one deliberate transaction-start mechanism and tested.

The current code's environment notes report Python 3.12.9 and SQLAlchemy 2.0.54. Those are the only version facts available in project context; they are not a substitute for checking the actual local runtime at implementation time. The repository dependency manifest was not available at the expected `pyproject.toml` / `requirements.txt` paths during this source review, so no supported version range can be asserted from those files.

## 4. Recommended transaction-start architecture

### 4.1 Use a Runner-owned SQLAlchemy Connection

The new migration signature should accept a SQLAlchemy `Connection` plus immutable context, not an Engine:

```python
MigrationApply = Callable[[Connection, MigrationContext], None]
```

The Runner should acquire one dedicated Connection for each migration. All operations for that migration must use it. No migration helper may call `engine.connect()`, `engine.begin()`, `engine.raw_connection()`, or Engine-bound `metadata.create_all()` for part of the same migration.

### 4.2 Use a tested SQLite begin-event strategy, not ad hoc BEGIN statements

The preferred SQLAlchemy-documented pattern to evaluate is explicit sqlite3 transaction control:

- configure the DBAPI connection so sqlite3 does not independently emit implicit BEGIN statements;
- configure the SQLAlchemy `begin` event to emit the chosen BEGIN statement (for this migration connection, `BEGIN IMMEDIATE`);
- let SQLAlchemy's `Connection.begin()` / `Engine.begin()` own the transaction lifecycle and commit/rollback;
- do not issue a second literal BEGIN from inside a migration.

This pattern must be implemented with a migration-scoped Engine/Connection configuration or a carefully scoped event strategy. Do not attach a global begin listener to the application's shared Engine without evaluating the effect on ordinary application transactions and read/write concurrency. A migration-specific Engine using the same URL/pool configuration, or an explicitly isolated connection configuration, is a candidate; the implementation must document pool and connection disposal behavior.

An alternative direct DBAPI transaction controller is possible but would make SQLAlchemy's transaction state harder to reason about. It should not be selected unless a version-pinned proof demonstrates correct rollback, invalidation, and pool behavior.

### 4.3 Why not mix `Connection.begin()` and manual BEGIN

Do not call `connection.begin()` and then issue `BEGIN IMMEDIATE` from a migration. Do not issue manual `BEGIN IMMEDIATE` after any SQL that could have started a physical transaction. The transaction-start statement belongs in one central, tested hook.

### 4.4 DDL and transactional behavior

SQLite supports transactional DDL for ordinary table/index/trigger changes when they are executed inside a transaction. The implementation must still test the actual supported driver mode and avoid statements or operations that implicitly commit. No current source-level evidence establishes that all existing migration operations share one such transaction.

## 5. PRAGMA foreign_keys protocol mapped to the existing code

The current shared BANK migration has a useful SQLite-specific property: it obtains one raw DBAPI connection, reads `PRAGMA foreign_keys`, disables it before `BEGIN IMMEDIATE`, performs the rebuild, commits, restores the setting, and returns that raw connection.

However, it violates the new Runner ownership/atomic-history contract because:
- it obtains a connection outside the Runner's SQLAlchemy Connection;
- it commits internally;
- the history insert occurs later on another connection;
- restoration errors are swallowed in the exception path, so the caller cannot know that the pooled connection's FK state was restored;
- the post-rebuild comparison only checks that no new FK violation tuple appears, which is a migration-specific preservation rule, not a general proof that all inbound references remain semantically correct.

The future API should expose a narrowly scoped connection-level rebuild context. It must use the same DBAPI connection underlying the Runner-owned SQLAlchemy Connection. The FK mode must be selected before the transaction begins. If FK restoration must occur after commit/rollback, the runner's connection lifecycle must keep that connection checked out until restoration is verified; otherwise it must invalidate/discard the connection.

A failed PRAGMA restoration must be surfaced as a migration/connection failure, not swallowed. The Runner must not return a connection with unknown FK enforcement state to the pool.

## 6. New concrete atomicity defects exposed by this reconciliation

Beyond the history insertion gap already recorded in DB-DES-029, the current source shows intra-migration partial-commit risks:

1. `_add_column_if_missing` opens its own transaction. Any migration calling it and then performing later work can leave the column committed while later work fails.
2. `_apply_canonical_value_conversion_policy` adds `value_conversion_policy` through that helper before creating its triggers in a separate transaction. A trigger failure can leave the column without the intended guards and without a history row.
3. `_apply_mapping_and_derived_schema` calls the additive helper repeatedly; a later failure can leave only a subset of the intended columns added.
4. `_apply_canonical_jalali_excel_schema` performs preflight, indexes, approval table creation, and metadata creation through multiple connections/transactions.
5. `_apply_canonical_share_history` creates tables before opening the transaction that installs triggers.
6. `_apply_valid_jalali_and_derived_input_guards` runs schema inspection before its transaction; the preflight and subsequent DDL do not have a single connection/transaction boundary.
7. `_apply_baseline` and metadata `create_all` calls need a connection-bound form if they are to participate in Runner-owned atomicity. The future implementation should use the same Connection as the bind, and prove behavior for the supported SQLAlchemy version.

These findings strengthen the case for a migration-by-migration refactor. They do not justify retroactively rewriting existing migration history or editing old databases.

## 7. Lineage/history validation: exact current limitation

The current `upgrade()` does not validate the entire ordered history:

- It calculates `current` using `MAX(version)`.
- It identifies the lineage by the version-9 name.
- For `current >= 10`, it reads only rows with `version >= 10` and checks each recorded name against the selected manifest.
- It does not prove that all expected earlier versions exist, that the history is contiguous, or that the full ordered prefix exactly matches the selected lineage.
- It also does not reject a missing intermediate version when a later version exists if all remaining recorded pairs happen to match.

The future validator should compare the complete ordered history against an explicitly permitted prefix for the selected lineage. The `legacy_baseline` adoption path is a special case and must be represented as an explicit alternate prefix, not treated as a generic missing-v1 exception. No history repair is allowed.

## 8. Recommended implementation sequence

### Gate A — test the transaction mechanism in isolation

Before changing production Runner code, add disposable SQLite integration tests for the exact supported versions/configuration:

- SQLAlchemy logical transaction state and physical sqlite3 transaction state before/after begin;
- one `BEGIN IMMEDIATE` emitted exactly once;
- DDL, DML and trigger creation rolled back together after injected failures;
- transaction commit/rollback updates SQLAlchemy state correctly;
- connection invalidation and pool checkout after FK PRAGMA restoration failure;
- FK setting changed only outside transaction and restored on same DBAPI connection;
- concurrent writer behavior and busy timeout under `BEGIN IMMEDIATE`.

The test harness must use disposable databases only. Do not point it at the active application DB.

### Gate B — introduce Connection-based migration API

Add the new type/context and a Runner path that can execute a small isolated test migration with one Connection and one history insert. Do not convert all old migrations in the same change.

### Gate C — full history validator

Implement exact lineage manifests and complete-prefix validation with fixtures for:
- clean lineage;
- legacy-v9 lineage;
- legacy-baseline adoption;
- missing versions;
- unknown names;
- mixed lineage;
- out-of-order rows;
- schema/history disagreement.

### Gate D — adapt old migrations in batches

Refactor every helper and migration to accept the same Connection. For metadata operations, bind metadata creation to the supplied Connection. Remove hidden Engine acquisition from migration call paths. Preserve each historical migration's logical effect and exact names/versions.

### Gate E — move history insertion into the migration transaction

Only after all operations in a migration use the same Connection can the history insert be moved inside that transaction. A partial conversion must not be advertised as atomic.

### Gate F — rebuild executor

Implement the explicit manifest executor only after the runner transaction and history gates pass. Then apply DB-DES-028's two table-specific rebuild manifests.

## 9. Acceptance criteria added by DB-DES-030

| ID | Acceptance condition | Evidence |
|---|---|---|
| M30-01 | Supported versions pinned | Repository dependency metadata and runtime CI matrix explicitly identify SQLAlchemy, Python, and SQLite versions |
| M30-02 | One transaction-start strategy | Exactly one physical `BEGIN IMMEDIATE`; SQLAlchemy transaction state agrees with DBAPI state |
| M30-03 | One connection per migration | Connection identity instrumentation covers inspector, DDL, copy, triggers, FK checks and history insert |
| M30-04 | No hidden Engine use | Static/runtime audit finds no independent Engine connection or transaction in migrated functions/helpers |
| M30-05 | Intra-migration rollback | Injected failure after each schema/data phase restores pre-migration schema, data and absent history row |
| M30-06 | Atomic history | DDL and `schema_migrations` row commit or rollback together |
| M30-07 | PRAGMA lifecycle | FK mode changed before transaction, verified after change, restored after completion, failed restoration invalidates connection |
| M30-08 | Full history prefix | Every row is checked in order against exact clean/legacy/legacy-baseline manifest |
| M30-09 | Existing migration compatibility | Both lineages upgrade correctly on disposable fixtures; historical names/versions unchanged |
| M30-10 | No active DB use | All acceptance tests use isolated temporary SQLite databases |

## 10. Explicit conclusions and boundaries

- The current runner is not transaction-atomic at either the migration/history boundary or several intra-migration boundaries.
- The current `_apply_shared_bank_template_scope` is a raw-DBAPI, internally committing special case and cannot be placed inside a Runner-owned transaction without refactoring.
- The current `engine.begin()` + first-statement `BEGIN IMMEDIATE` pattern is version/driver-mode-sensitive. This review does not label it definitely broken; it requires a pinned integration test and one centralized transaction-start mechanism.
- The project environment notes identify Python 3.12.9 and SQLAlchemy 2.0.54, but repository dependency manifest/version policy was not confirmed from the expected root paths.
- The current lineage validator checks recorded post-v9 names but not the complete ordered prefix.
- No code, migration, ORM, trigger, test, data, or operational database was changed. No command or test was executed.
- Stage 7 remains untouched.
- Database Task 033 remains 6/8 (75%); weighted Database progress remains 65%. This work does not close workbook acceptance.
- Next authorized design step: define the smallest independently testable Runner refactor contract and exact test fixture matrix. Implementation still requires separate authorization.



---

### Absorbed: DB_DES_031_RUNNER_TRANSACTION_BOUNDARY_AND_TEST_FIXTURE_CONTRACT.md

# DB-DES-031 — قرارداد حداقلی مرز تراکنش Runner و ماتریس Fixtureهای آزمون

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: MigrationRunner، transaction boundary، lineage validation و آزمون‌های SQLite موقت  
مراجع: DB-DES-024 تا DB-DES-030

## 1. هدف و دامنه

این سند کوچک‌ترین گام مستقل و قابل‌آزمون برای تبدیل قرارداد DB-DES-029/030 به طراحی اجرایی را تعریف می‌کند. هدف، اثبات یک transaction boundary واحد میان DDL/DML یک Migration و درج ردیف `schema_migrations` است؛ بدون آنکه در این مرحله Migrationهای موجود، ORM، Triggerها یا دیتابیس عملیاتی تغییر کنند.

این سند فقط قرارداد و طرح آزمون است. ایجاد فایل آزمون، تغییر Runner، اجرای تست یا Migration و تغییر دیتابیس نیازمند مجوز اجرایی جداگانه است.

## 2. شواهد موجود در سورس

بررسی نسخهٔ فعلی `src/migrations/runner.py` با blob SHA برابر `d131ab913d2e88dfed4eae95479ed54715d0c9d2`:

1. `Migration.apply` فعلی از نوع `Callable[[Engine], None]` است.
2. `MigrationRunner.upgrade` هر Migration را با Engine اجرا می‌کند و سپس درج history را در یک `engine.begin()` جداگانه انجام می‌دهد.
3. `_add_column_if_missing` خودش `engine.begin()` باز می‌کند؛ در نتیجه حتی یک Migration واحد ممکن است چند commit مستقل داشته باشد.
4. `_apply_canonical_value_conversion_policy` افزودن ستون را از مسیر helper و ساخت Triggerها را در transaction دیگری انجام می‌دهد.
5. `_apply_baseline` از `Base.metadata.create_all(bind=engine)` استفاده می‌کند و اتصال را از Runner دریافت نمی‌کند.
6. `_apply_shared_bank_template_scope` از raw DBAPI connection استفاده می‌کند، transaction را خودش مدیریت می‌کند و در مسیر خطا شکست restoration مربوط به PRAGMA را نادیده می‌گیرد.
7. Runner تاریخچهٔ کامل مرتب‌شده را اعتبارسنجی نمی‌کند: تکیه بر `MAX(version)` و کنترل نام‌های ثبت‌شدهٔ v10 به بعد برای کشف همهٔ gapها، prefix نامعتبر یا نسخهٔ گم‌شده کافی نیست.
8. آزمون‌های موجود مرتبط عبارت‌اند از `test_stage1_database_integrity.py` و `test_migration_12_constraints.py`. اولی clean install تا v17 و چند مسیر legacy را پوشش می‌دهد؛ دومی رفتار Migration 12 را روی SQLite موقت بررسی می‌کند. آزمون مستقل Runner transaction/history و هویت اتصال در فهرست فعلی دیده نشد.

## 3. کوچک‌ترین قرارداد API پیشنهادی

### 3.1 جداسازی API جدید از Migrationهای قدیمی

- API جدید Migration باید یک SQLAlchemy `Connection` و یک context تغییرناپذیر دریافت کند.
- context حداقل شامل `logical_migration_id`، `lineage_id`، `physical_version`، `migration_name` و اطلاعات نسخهٔ schema/runner موردنیاز باشد.
- Migration جدید مجاز به `Engine.connect()`، `Engine.begin()`، گرفتن raw connection مستقل یا commit/rollback نیست.
- امضای فعلی Engine-based تا زمانی که تمام Migrationهای موجود مرحله‌ای منتقل نشده‌اند، باید به‌عنوان مسیر legacy صریح و قابل‌شناسایی باقی بماند؛ wrapper ظاهری که Engine را به Migration جدید بدهد، این قرارداد را برقرار نمی‌کند.
- هر Migration باید دقیقاً یک نوع اجرا داشته باشد: Connection-native یا Legacy Engine-bound. نوع اجرا باید در manifest صریح باشد و بر اساس introspection تابع حدس زده نشود.
- در مرحلهٔ نخست، مسیر Connection-native فقط برای یک migration آزمایشی/آینده قابل استفاده است؛ Runner نباید Migration قدیمی را به‌اشتباه atomic اعلام کند.

### 3.2 مرز واحد تراکنش

برای هر Migration جدید، ترتیب منطقی چنین است:

1. انتخاب lineage و اعتبارسنجی کامل history پیش از هر تغییر schema.
2. گرفتن یک اتصال از Engine.
3. تنظیم transaction mode و PRAGMAهای لازم روی همان DBAPI connection، پیش از آغاز transaction.
4. آغاز transaction واحد توسط Runner.
5. اجرای تمام inspectهای وابسته به همان snapshot، DDL، DML، backfill، index/trigger، postcondition و کنترل FK از همان Connection.
6. درج ردیف `schema_migrations` روی همان Connection و پیش از commit.
7. commit واحد توسط Runner.
8. بازیابی و تأیید PRAGMAهای موقت، در صورت استفاده؛ شکست restoration باید به‌عنوان خطای جدی گزارش و Connection invalidate/discard شود.

هیچ Migration حق ندارد transaction را commit کند یا transaction تو در تو/مستقل باز کند. درج history بیرون از transaction Migration ممنوع است.

### 3.3 آغاز تراکنش SQLite

- استفاده از manual `BEGIN` پراکنده در بدنهٔ Migration ممنوع است.
- روش دقیق transaction control هنوز باید با نسخه‌های پشتیبانی‌شدهٔ Python/sqlite3/SQLAlchemy در fixtureهای disposable اثبات شود.
- گزینهٔ بررسی‌شونده در DB-DES-030، کنترل صریح sqlite3 transaction mode به‌همراه SQLAlchemy `begin` event برای اجرای `BEGIN IMMEDIATE` است؛ این سند آن را بدون آزمون نسخه‌محور، تصمیم نهایی یا پیاده‌سازی‌شده تلقی نمی‌کند.
- این سازوکار باید migration-scoped باشد و نباید بدون بررسی اثر جانبی روی Engine مشترک برنامه به‌صورت global نصب شود.
- آزمون باید اثبات کند BEGIN دقیقاً یک‌بار اجرا شده، هیچ implicit BEGIN متعارضی رخ نداده و transaction واقعی پیش از اولین DDL/DML فعال بوده است.

### 3.4 PRAGMA foreign_keys

- تغییر `PRAGMA foreign_keys` تنها در صورت نیاز مستند و روی DBAPI connection متعلق به همان Migration مجاز است.
- تغییر باید پیش از شروع transaction انجام شود؛ تغییر آن در transaction فعال قابل اتکا نیست.
- مقدار اولیه، مقدار موقت، مرحلهٔ restore و نتیجهٔ read-back باید ثبت/قابل‌آزمون باشد.
- مسیر موفق و مسیر exception هر دو باید restore را اجرا کنند.
- اگر restore یا read-back شکست خورد، خطا نباید swallow شود؛ Connection باید invalidate/discard شود و Runner نباید آن را به pool سالم بازگرداند.
- fixture باید ثابت کند اتصال بعدی از pool، PRAGMA مورد انتظار را دارد و اتصال خراب reuse نشده است.

## 4. قرارداد lineage و history

### 4.1 دو lineage موجود

- Clean lineage: نسخه‌های 1 تا 17؛ continuation فیزیکی بعدی v18.
- Legacy-v9 lineage: تاریخچهٔ v1 تا v9 متعلق به شاخهٔ قدیمی؛ ادامهٔ شناخته‌شدهٔ فعلی تا v18؛ continuation فیزیکی بعدی v19.
- شناسهٔ منطقی Migration از شمارهٔ فیزیکی مستقل است.
- تاریخچهٔ legacy-v9 نباید با تاریخچهٔ clean ادغام یا بازشماری شود.

### 4.2 اعتبارسنجی کامل

پیش از اعمال هر Migration، Runner باید تمام ردیف‌های history را به‌ترتیب بخواند و با manifest همان lineage تطبیق دهد:

- نسخه‌ها باید prefix کامل و بدون gap از مسیر مورد انتظار باشند؛
- هر زوج `(version, name)` باید دقیقاً با manifest همان lineage تطبیق کند؛
- نسخهٔ تکراری، نسخهٔ اضافه، نام اشتباه، gap، ترتیب غیرمجاز یا ترکیب دو lineage باید fail-closed شود؛
- انتخاب lineage باید بر پایهٔ شواهد معتبر history باشد، نه فقط `MAX(version)`؛
- تاریخچهٔ خالی و baseline legacy باید مسیرهای مجزا و صریح داشته باشند؛
- هیچ ردیف history برای نسخه‌ای که عملیاتش انجام نشده است نباید درج شود.

### 4.3 وضعیت نامعلوم پس از قطع ارتباط

اگر نتیجهٔ commit برای Runner نامعلوم باشد، اجرای مجدد کور ممنوع است. Runner باید در اتصال تازه، history و postconditionهای همان migration را بررسی کند:

- history و postcondition هر دو حاضر و منطبق: migration اعمال‌شده تلقی می‌شود.
- هر دو غایب و schema در حالت قبل: retry فقط پس از اثبات وضعیت قبل مجاز است.
- یکی حاضر و دیگری غایب، یا schema مبهم/نیمه‌کاره: hard stop و نیازمند recovery مستند.
- درج دستی history، حذف shadow ناشناخته یا تکرار خودکار Migration ممنوع است.

## 5. معماری حداقلی پیاده‌سازی مرحله‌ای

### Milestone A — transaction harness مستقل

یک helper محدود و مستقل برای گرفتن Connection، آغاز transaction واحد، اجرای callback و commit/rollback طراحی شود. این milestone هنوز هیچ Migration production را تغییر نمی‌دهد. هدف آن اثبات API transaction روی نسخه‌های واقعی وابستگی‌هاست.

### Milestone B — Connection-native synthetic migration

در آزمون‌ها یک Migration مصنوعی و فقط برای fixture تعریف شود که:
- یک جدول یا ستون آزمایشی ایجاد کند؛
- یک ردیف داده درج کند؛
- postcondition را بررسی کند؛
- history row را در همان Connection درج کند.

این مسیر فقط برای اثبات رفتار harness و Runner آزمایشی است و نباید به‌عنوان اثبات atomicity Migrationهای فعلی گزارش شود.

### Milestone C — lineage validator مستقل

Validator باید ورودی history rows و manifest را بگیرد و بدون اتصال به دیتابیس، prefix کامل و خطاهای lineage را تشخیص دهد. تست‌های pure unit برای آن کافی‌اند؛ سپس همان validator روی fixtureهای SQLite اجرا می‌شود.

### Milestone D — اتصال Validator و harness به Runner

فقط پس از عبور A تا C، Runner می‌تواند مسیر اجرای Connection-native را برای migrationهای جدید فعال کند. اجرای Migrationهای legacy همچنان باید با وضعیت non-atomic مشخص باشد تا زمان انتقال واقعی.

### Milestone E — انتقال دسته‌ای Migrationهای قدیمی

هر Migration قدیمی به‌صورت جداگانه Connection-native شود؛ helperهای Engine-bound، metadata عملیات، raw DBAPI و transactionهای داخلی حذف/بازطراحی شوند. هر دسته باید آزمون regression و شکست‌میانی مخصوص داشته باشد. Migration بعدی تا بسته‌شدن قبلی منتقل نشود.

### Milestone F — فعال‌سازی ادعای atomicity و rebuild

فقط وقتی تمام Migrationهای مسیر منتخب Connection-native شده‌اند، Runner می‌تواند atomicity کامل را برای آن lineage اعلام کند. سپس rebuild executor طبق DB-DES-029 و manifestهای DB-DES-028 مجاز به اتصال خواهد بود.

## 6. ماتریس دقیق Fixtureهای آزمون

تمام fixtureها باید دیتابیس SQLite موقت و مستقل بسازند؛ هیچ fixture یا تستی نباید به `tehran_stock.db` یا مسیر عملیاتی برنامه متصل شود. برای آزمون pool/connection lifecycle از فایل SQLite موقت استفاده شود؛ برای آزمون‌های صرفاً منطقی می‌توان از in-memory استفاده کرد.

| شناسه | Fixture / حالت | تزریق رفتار | انتظار الزامی |
|---|---|---|---|
| F01 | empty clean DB | اجرای دو Migration مصنوعی متوالی | history prefix و schema/data هر دو کامل؛ نسخه نهایی دقیق |
| F02 | clean history prefix | history معتبر تا v17 | انتخاب clean lineage؛ continuation فقط از v18 |
| F03 | legacy-v9 prefix | history معتبر legacy تا v18 | انتخاب legacy lineage؛ continuation فقط از v19 |
| F04 | missing version | حذف یک نسخهٔ میانی از history | fail-closed پیش از هر DDL؛ schema بدون تغییر |
| F05 | wrong name | نام نادرست برای نسخهٔ موجود | fail-closed؛ بدون درج history یا تغییر schema |
| F06 | extra/future version | نسخهٔ خارج از manifest | fail-closed؛ بدون تفسیر مجدد lineage |
| F07 | mixed lineage | ترکیب نام‌های clean و legacy | fail-closed؛ عدم اجرای Migration بعدی |
| F08 | duplicate/out-of-order history | تزریق تاریخچهٔ ناسازگار در fixture | تشخیص conflict؛ هیچ عملیات schema |
| F09 | failure after DDL | exception پس از CREATE/ALTER و قبل از history | rollback هم‌زمان schema، data و history |
| F10 | failure after data copy | exception پس از درج/کپی داده و پیش از history | rollback کامل داده و schema |
| F11 | failure after history insert | exception پیش از commit پس از INSERT history | history و تغییر schema/data همگی rollback |
| F12 | commit success | Migration کامل | دقیقاً یک ردیف history با همان Connection و commit واحد |
| F13 | connection identity | ثبت DBAPI connection identity در callback، postcondition و history insert | تمام مراحل یک DBAPI connection واحد |
| F14 | BEGIN behavior | instrument کردن شروع تراکنش | یک BEGIN مورد انتظار؛ بدون BEGIN دوم/implicit متعارض |
| F15 | FK pragma success | خاموش/روشن‌کردن مجاز در fixture کنترل‌شده | تغییر پیش از transaction، restore و read-back موفق |
| F16 | FK pragma exception | exception داخل Migration | rollback و restore در مسیر خطا؛ خطای اصلی حفظ شود |
| F17 | FK restore failure | شبیه‌سازی شکست restore/read-back | خطا propagate شود؛ Connection invalidate/discard؛ reuse نشود |
| F18 | pool reuse | گرفتن اتصال بعد از F15/F16/F17 | هیچ PRAGMA تغییرکرده یا state transaction باقی نماند |
| F19 | FK postcondition | درج دادهٔ دارای FK نامعتبر در callback | failure قبل commit؛ هیچ history ثبت نشود |
| F20 | idempotent completed history | اجرای دوباره پس از موفقیت | هیچ اجرای تکراری؛ version unchanged |
| F21 | ambiguous restart state | شبیه‌سازی history/schema ناسازگار پس از قطع ارتباط | hard stop؛ نه retry خودکار و نه history patch |
| F22 | legacy migration boundary | اجرای مسیر Engine-bound قدیمی در harness | مسیر با برچسب legacy/non-atomic؛ عدم ادعای atomicity |
| F23 | metadata binding | create_all/inspect در مسیر جدید | همه عملیات به Connection داده‌شده bind شوند؛ Engine جدید ساخته نشود |
| F24 | SQLite version behavior | اجرای آزمون transaction contract روی نسخهٔ SQLite واقعی پشتیبانی‌شده | رفتار transaction/DDL ثبت و با نسخهٔ اعلام‌شده منطبق باشد |

## 7. سناریوهای خاص که نباید با یکدیگر خلط شوند

1. موفقیت synthetic migration در F01/F12 فقط harness را اثبات می‌کند؛ atomicity Migrationهای موجود را اثبات نمی‌کند.
2. آزمون failure پس از DDL در SQLite باید روی نسخهٔ واقعی اجرا شود؛ فرض transactional بودن همهٔ DDLها بدون fixture ممنوع است.
3. تست PRAGMA با in-memory connection جایگزین تست pool lifecycle روی فایل موقت نیست.
4. تست lineage validator به‌تنهایی جایگزین اجرای آن روی history واقعی هر دو lineage نیست.
5. آزمون مسیر clean نباید fixture legacy را با patch کردن صرفاً `MAX(version)` شبیه‌سازی کند؛ تمام ردیف‌های prefix و نام‌های واقعی باید در fixture حضور داشته باشند.
6. هیچ تستی حق ندارد با دستکاری تاریخچهٔ دیتابیس عملیاتی اجرا شود.

## 8. معیارهای پذیرش اجرایی

- M31-01: امضای Connection-native و immutable context دقیق و بدون ابهام تعریف شده باشد.
- M31-02: مرز transaction فقط یک مالک (Runner) داشته باشد.
- M31-03: یک DBAPI connection برای Migration، postcondition و history insert اثبات شود.
- M31-04: DDL، DML و history insert در failure injection واحد rollback شوند.
- M31-05: transaction begin روی نسخه‌های پشتیبانی‌شدهٔ Python/sqlite3/SQLAlchemy اثبات شود.
- M31-06: PRAGMA lifecycle در success و exception و pool reuse ایمن باشد.
- M31-07: validator همهٔ prefixهای clean و legacy را با زوج‌های مرتب version/name بررسی کند.
- M31-08: تمام حالت‌های gap، wrong name، mixed lineage، extra version و duplicate fail-closed شوند.
- M31-09: وضعیت commit نامعلوم بدون retry یا history patch کور مدیریت شود.
- M31-10: migrationهای Engine-bound صریحاً legacy/non-atomic باقی بمانند تا انتقال واقعی هرکدام تکمیل شود.
- M31-11: آزمون‌های production path فقط روی SQLite موقت اجرا شوند.
- M31-12: هیچ ادعای atomicity برای کل lineage تا انتقال همهٔ Migrationهای آن صادر نشود.

## 9. موارد خارج از دامنه

- هیچ تغییر در `src/migrations/runner.py` یا Migrationهای موجود.
- هیچ ORM، Trigger، DDL production یا migration version جدید.
- هیچ rebuild مربوط به TemplateHeaderBinding/TemplateColumnSlot.
- هیچ seed، approval، data backfill یا تغییر دیتابیس عملیاتی.
- هیچ تغییر در Stage 7، `reply.md` یا `zErrors.md`.
- هیچ اجرای تست، اسکریپت یا فرمان برنامه‌ای در این مرحله.

## 10. نتیجه و قدم بعدی

این سند کوچک‌ترین قرارداد آزمون‌پذیر برای Runner را مشخص می‌کند و وابستگی‌ها را به شش milestone جدا می‌کند. گام اجرایی بعدی، در صورت صدور مجوز، فقط Milestone A و B است: ساخت transaction harness و synthetic migration روی SQLite موقت، همراه با fixtureهای F09 تا F18. این کار نباید Migrationهای production یا دیتابیس عملیاتی را تغییر دهد.

تا پیش از مجوز، وضعیت همچنان DESIGN ONLY است و هیچ Task اجرایی یا درصد پیشرفت Workbook/Database بر اساس این سند بسته نمی‌شود.



---

### Absorbed: DB_DES_032_EXACT_MIGRATION_LINEAGE_MANIFEST_AND_LEGACY_BASELINE_RECONCILIATION.md

# DB-DES-032 — قرارداد دقیق Manifest تاریخچهٔ Migration و تفکیک Legacy Baseline

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: MigrationRunner، manifest تاریخچه، انتخاب lineage و سازگاری نصب‌های قدیمی  
مراجع: DB-DES-024 تا DB-DES-031؛ سورس فعلی `src/migrations/runner.py`

## 1. هدف

DB-DES-031 قرارداد کلی validator را تعریف کرد، اما پیش از Milestone C باید مشخص باشد validator دقیقاً چه تاریخچه‌هایی را معتبر می‌شناسد. این سند نام و شمارهٔ Migrationهای قابل اثبات از سورس را تثبیت می‌کند و یک ابهام مهم را جدا می‌سازد: مسیر فعلی `legacy_baseline` با clean baseline یک lineage یکسان نیست.

این سند فقط تحلیل سورس و قرارداد طراحی است. هیچ کد، Migration، تست، ORM، دیتابیس یا داده‌ای تغییر نکرده و هیچ فرمان یا تستی اجرا نشده است.

## 2. شواهد مستقیم از Runner

نسخهٔ بررسی‌شدهٔ `src/migrations/runner.py` همان blob ثبت‌شده در DB-DES-030/031 است: `d131ab913d2e88dfed4eae95479ed54715d0c9d2`.

Runner فعلی:
- `current_version()` از `MAX(version)` استفاده می‌کند.
- lineage را با نام Migration شمارهٔ 9 انتخاب می‌کند.
- برای نسخه‌های 10 به بعد فقط ردیف‌های موجود را با نام مورد انتظار مقایسه می‌کند؛ وجود تمام نسخه‌های میانی، ترتیب کامل، نام‌های نسخه‌های 1 تا 9 و prefix معتبر را اثبات نمی‌کند.
- در دیتابیس غیرخالی فاقد جدول history، یک ردیف `(1, legacy_baseline)` درج می‌کند.
- برای clean install، Migration شمارهٔ 1 با نام `baseline_schema` اجرا می‌شود.
- درج history هر Migration پس از اجرای آن و در transaction جداگانه انجام می‌شود.

## 3. Manifestهای قابل اثبات

### 3.1 Clean install lineage

| نسخه | نام دقیق ثبت‌شده |
|---:|---|
| 1 | `baseline_schema` |
| 2 | `mapping_and_derived_schema` |
| 3 | `normalized_fact_multi_source_provenance` |
| 4 | `one_current_report_version` |
| 5 | `market_daily_jalali_components` |
| 6 | `fx_rates_jalali_components` |
| 7 | `forecast_version_repository` |
| 8 | `remove_forecast_output_persistence` |
| 9 | `canonical_jalali_excel_writer` |
| 10 | `market_fx_approval_scope_schema` |
| 11 | `canonical_share_history` |
| 12 | `valid_jalali_and_derived_input_guards` |
| 13 | `company_report_template_catalog` |
| 14 | `template_catalog_guard_hardening` |
| 15 | `template_catalog_mutation_hardening` |
| 16 | `canonical_value_conversion_policy` |
| 17 | `shared_bank_template_scope` |

Continuation بعدی این lineage، در صورت تصویب طراحی مهاجرت آینده، شمارهٔ فیزیکی 18 خواهد بود.

### 3.2 Legacy-v9 recovery lineage

نام‌های ثبت‌شده برای continuation از نسخهٔ 10:

| نسخه | نام دقیق ثبت‌شده |
|---:|---|
| 10 | `canonical_jalali_excel_writer_after_legacy_v9` |
| 11 | `market_fx_approval_scope_schema_after_legacy_v9` |
| 12 | `canonical_share_history_after_legacy_v9` |
| 13 | `valid_jalali_and_derived_input_guards_after_legacy_v9` |
| 14 | `company_report_template_catalog_after_legacy_v9` |
| 15 | `template_catalog_guard_hardening_after_legacy_v9` |
| 16 | `template_catalog_mutation_hardening_after_legacy_v9` |
| 17 | `canonical_value_conversion_policy_after_legacy_v9` |
| 18 | `shared_bank_template_scope_after_legacy_v9` |

نشانگر انتخاب این مسیر در سورس فعلی، نام v9 برابر `codal_excel_source_metadata` است. ادامهٔ فیزیکی بعدی آن v19 خواهد بود.

**محدودیت شواهد:** سورس فعلی نام دقیق نسخه‌های 1 تا 8 این تاریخچهٔ تاریخی را در این تابع تعریف نمی‌کند. بنابراین این سند برای آن نسخه‌ها نامی جعل یا از clean lineage کپی نمی‌کند. این prefix تا زمان بازیابی مستند تاریخچهٔ واقعی، یک بخش تاریخیِ opaque است که فقط با شواهد منبع معتبر قابل پذیرش خواهد بود.

### 3.3 Adopted legacy baseline — مسیر جداگانه

اگر جدول‌های برنامه از قبل وجود داشته باشند ولی `schema_migrations` خالی یا غایب باشد، Runner فعلی می‌تواند `(1, legacy_baseline)` درج کند و سپس Migrationهای بعدی clean list را از v2 ادامه دهد.

این مسیر نباید با clean install یکی گرفته شود:
- v1 برابر `legacy_baseline` است، نه `baseline_schema`.
- Migration 1 در این مسیر اجرا نشده؛ Runner فقط وجود schema قبلی را تشخیص داده و آن را adopt کرده است.
- پذیرش این مسیر بدون اثبات ساختار schema موجود، خطر ثبت history نادرست را دارد.
- اگر این مسیر حفظ شود، باید lineage مستقل با preflight schema fingerprint/structural contract و معیارهای قابل اثبات داشته باشد؛ در غیر این صورت باید fail-closed شود و adoption دستی/مستند جداگانه لازم باشد.

## 4. ماتریس تصمیم lineage برای Validator آینده

| شناسهٔ مسیر | شرط شناسایی | prefix قابل‌پذیرش | ادامهٔ فیزیکی | وضعیت طراحی |
|---|---|---|---:|---|
| CLEAN | تاریخچه از v1 با `baseline_schema` و نام‌های دقیق جدول 3.1 | تمام زوج‌های version/name از 1 تا N، بدون gap | 18 | قابل manifest |
| LEGACY_V9 | v9 دقیقاً `codal_excel_source_metadata` به‌علاوهٔ شواهد معتبر prefix تاریخی v1–v8 | v1–v8 فقط با manifest تاریخی بازیابی‌شده؛ v10+ دقیقاً مطابق جدول 3.2 | 19 | prefix تاریخی هنوز نیازمند evidence |
| ADOPTED_BASELINE | v1 دقیقاً `legacy_baseline` و schema موجود پیش از adoption | فقط با preflight مستقل و نسخه‌بندی‌شده؛ نه با فرض clean | باید جداگانه تعیین شود | باز؛ fail-closed تا تعریف |
| UNKNOWN / MIXED | هر نام/نسخه/ترتیب یا ترکیب خارج از manifest | هیچ | ندارد | رد قطعی |

نکته: جدول 3.2 نام‌های v10–v18 را مشخص می‌کند، اما به‌تنهایی اثبات‌کنندهٔ اعتبار v1–v8 نیست. صرف مشاهدهٔ نام v9 نباید برای پذیرش تمام prefix قبلی کافی تلقی شود.

## 5. قرارداد دقیق مقایسهٔ History

Validator آینده باید تمام ردیف‌ها را با `ORDER BY version` بخواند و موارد زیر را کنترل کند:

1. version عدد صحیح مثبت و یکتا باشد؛ کلید اصلی فعلی uniqueness را پشتیبانی می‌کند، ولی validator باید دادهٔ واقعی را نیز کنترل کند.
2. هیچ نسخهٔ مفقود یا gap در prefix پذیرفته‌شده وجود نداشته باشد.
3. برای هر نسخهٔ شناخته‌شده، نام دقیق مطابق manifest همان lineage باشد.
4. هیچ نسخهٔ اضافه، آینده، خارج از ترتیب یا متعلق به lineage دیگر وجود نداشته باشد.
5. هیچ lineage بر اساس `MAX(version)` به‌تنهایی انتخاب نشود.
6. انتخاب lineage باید قبل از هر DDL/DML و بدون تغییر history انجام شود.
7. prefix تاریخی opaque فقط در صورت وجود manifest بازیابی‌شده و تأییدشده پذیرفته شود؛ در غیر این صورت hard stop.
8. `legacy_baseline` نباید با تغییر نام یا normalize کردن رشته به `baseline_schema` تبدیل شود.
9. history ثبت‌شده نباید به‌صورت خودکار patch، حذف یا بازشماری شود.

## 6. پیامد برای DB-DES-031 و Milestone C

پیش از پیاده‌سازی validator:
- manifest clean v1–v17 می‌تواند به‌صورت صریح و کامل تعریف شود.
- manifest legacy-v9 برای v10–v18 روشن است، ولی prefix v1–v8 باید از تاریخچهٔ مستند قبلی یا fixture واقعیِ معتبر بازیابی شود.
- مسیر `legacy_baseline` باید تصمیم صریح داشته باشد: lineage مستقل با preflight قابل اثبات، یا رد و نیاز به recovery کنترل‌شده.
- fixtureهای F02/F03/F04/F05/F06/F07/F08 در DB-DES-031 باید برای هر lineage به‌صورت prefix واقعی و کامل ساخته شوند؛ ساختن fixture legacy با جعل نام‌های نسخه‌های 1–8 ممنوع است.
- F20 (idempotency) باید برای هر lineage معتبر جداگانه آزموده شود.
- اگر شواهد کافی برای prefix تاریخی وجود نداشته باشد، رفتار صحیح validator «رد» است، نه حدس.

## 7. تصمیم‌های باز، بدون فرض پنهان

1. آیا مسیر `legacy_baseline` باید در نسخهٔ آینده پشتیبانی شود یا به recovery دستی و مستند منتقل گردد؟
2. منبع معتبر نام‌های v1–v8 در legacy-v9 چیست؟ نسخهٔ قدیمی Runner، فایل تاریخچهٔ migration، fixture نگهداری‌شده یا artifact release؟
3. آیا نصب‌های موجود با history ناقص/غایب باید فقط با ابزار recovery جداگانه پذیرفته شوند؟
4. برای adoption یک schema بدون history، کدام fingerprint ساختاری و کدام نسخهٔ مدل باید مبنای پذیرش باشد؟

این موارد صرفاً تصمیم‌های طراحی/بازیابی هستند و از سورس فعلی قابل استنتاج قطعی نیستند. تا پاسخ مستند، validator باید fail-closed باشد.

## 8. مرزبندی و نتیجه

- DB-DES-032 صرفاً سند طراحی و reconciliation سورس است.
- هیچ فایل کد، Migration، ORM، Trigger، تست، schema، داده یا دیتابیس عملیاتی تغییر نکرد.
- هیچ تست، اسکریپت یا فرمانی اجرا نشد.
- هیچ history واقعی یا عملیاتی خوانده یا تغییر داده نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ این سند معیار Workbook acceptance را نمی‌بندد.
- Milestone C هنوز مجوز پیاده‌سازی ندارد؛ گام بعدی پس از این سند، بازیابی شواهد تاریخی legacy v1–v8 و تعیین تکلیف `legacy_baseline` است، نه نوشتن validator بر پایهٔ حدس.

## 9. تأیید GitHub

- Commit نهایی سند پس از تکمیل metadata: `e3997a9040d72b12d77e3d12354a11126147da46`.
- SHA محتوای نهایی تأییدشده: `3b766b2c6e5b5064bddce9128e48f5dc670ef0b3`.



## Absorbed source reports — recovery policy and verifier (historical evidence)

The following recovery-policy, artifact, verifier and synthetic-fixture contracts are absorbed verbatim. They define design and validation boundaries only; they do not authorize Recovery, Phase B, SQLite access, restore or migration against persistent databases. The current Master Packet and later W4/Task 038 disposition control formal status and current safety gates.


---

### Absorbed: DB_DES_033_SOURCE_CONTROL_MIGRATION_HISTORY_ARCHAEOLOGY_AND_LEGACY_RECOVERY_POLICY.md

# DB-DES-033 — Source-Control Archaeology و تصمیم پشتیبانی از Legacy-v9 و Adopted Baseline

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: بازیابی شواهد Git برای تاریخچهٔ Migration، تعیین حد اعتبار manifest و سیاست recovery  
مراجع: DB-DES-024 تا DB-DES-032؛ تاریخچهٔ Git فایل `src/migrations/runner.py`

## 1. هدف و نتیجهٔ اصلی

DB-DES-032 دو مانع را باز گذاشت: نام‌های v1–v8 در lineage تاریخی‌ای که v9 آن `codal_excel_source_metadata` بوده، و سیاست مسیر `legacy_baseline`.

این سند تاریخچهٔ قابل‌دسترسی Git را بررسی می‌کند و مرز شواهد را مشخص می‌سازد. نتیجهٔ مهم این است که در تاریخچهٔ قابل بازیابی فایل فعلی، مدرک کافی برای بازسازی نام‌های v1–v8 مربوط به legacy-v9 پیدا نشد. نام‌های clean lineage نباید به‌عنوان جانشین آن‌ها استفاده شوند.

تصمیم طراحی برای مسیر adopted baseline نیز تثبیت می‌شود: **adoption خودکار schema فاقد history در مسیر upgrade آینده پشتیبانی نشود**. چنین پایگاهی باید از مسیر recovery کنترل‌شده، مستقل و صریح عبور کند؛ نه اینکه Runner آن را با درج یک ردیف `legacy_baseline` به‌طور ضمنی معتبر اعلام کند.

این سند فقط تحلیل تاریخچهٔ Git و تصمیم طراحی است. هیچ کد، Migration، تست، ORM، دیتابیس یا داده‌ای تغییر نکرده و هیچ تست یا فرمانی اجرا نشده است.

## 2. شواهد Git بررسی‌شده

### 2.1 تاریخچهٔ فایل فعلی

Git history برای مسیر `src/migrations/runner.py` تا commitهای قابل‌دسترسی مخزن بررسی شد. قدیمی‌ترین نقطهٔ قابل مشاهدهٔ این مسیر در تاریخچهٔ فعلی به بازهٔ ایجاد Stage 1 Database Architecture در 2026-09-16 می‌رسد.

- Commit ایجاد معماری Stage 1: `e411464f7b2177450b909e507a82c3bdfff3daca`.
- Parent آن: `6cf4d7152efdc8afb477c4174df1c5d208262c01`.
- در tree مربوط به parent، مسیر `src/migrations/runner.py` وجود نداشت.
- در نسخهٔ Runner قابل بازیابی از commit `e411464f7b2177450b909e507a82c3bdfff3daca`، فقط Migrationهای v1 و v2 در فهرست فعلی آن نسخه دیده می‌شوند.
- در commit `07dab699195b008a7e030a695a657b0de6b32b02`، فهرست Runner تا v5 گسترش یافته و همچنان شامل clean names است.
- در commitهای بعدی، مسیر clean به v7، سپس v8 و v9 توسعه یافته است؛ این تاریخچه، مسیر clean فعلی را توضیح می‌دهد، نه prefix تاریخی legacy-v9 را.

### 2.2 شواهد مسیر recovery

Commit `3c76860cd8d27a87c4441ddcec70b23c4629793b` تابع `_legacy_v9_recovery_migration_list` را اضافه می‌کند. Diff آن نشان می‌دهد:

- Runner، نام v9 برابر `codal_excel_source_metadata` را به‌عنوان یکی از دو نام مجاز v9 تشخیص می‌دهد.
- برای این مسیر، continuation مستقل از v10 آغاز می‌شود.
- نام‌های v10 به بعد با suffix مشخص `_after_legacy_v9` ثبت می‌شوند.
- این تغییر، v1–v8 قدیمی را تعریف یا بازسازی نمی‌کند.

در سورس فعلی نیز فقط continuation v10–v18 legacy-v9 تعریف شده است. بنابراین v9 marker و continuation آن قابل اثبات‌اند، اما prefix v1–v8 این lineage از شواهد فعلی به دست نمی‌آید.

### 2.3 محدودیت نتیجهٔ جست‌وجو

جست‌وجوی تاریخچهٔ مسیر فعلی و جست‌وجوی مخزن، منبع قطعی برای نام‌های قدیمی v1–v8 آشکار نکرد. این نتیجه به معنی اثبات عدم وجود آن نام‌ها در تمام cloneها، branchهای حذف‌شده، release artifactها یا backupهای خارج از مخزن نیست. فقط می‌گوید در شواهد Git قابل دسترسی و بررسی‌شده، manifest معتبر آن prefix وجود ندارد.

بنابراین هیچ نامی برای v1–v8 حدس زده نمی‌شود و نام‌های clean v1–v8 به legacy-v9 نسبت داده نمی‌شوند.

## 3. Manifest نهایی قابل‌پذیرش

| Lineage | بخش قابل اثبات | بخش غیرقابل اثبات | سیاست پذیرش |
|---|---|---|---|
| CLEAN | v1–v17 با زوج‌های دقیق version/name در DB-DES-032 | ندارد در محدودهٔ سورس فعلی | پذیرش prefix کامل و مرتب؛ ادامهٔ آینده از v18 |
| LEGACY_V9 | marker دقیق v9 و continuation v10–v18 | نام و هویت v1–v8 | تا بازیابی artifact معتبر، هیچ history دارای این prefix به‌صورت خودکار پذیرفته نشود؛ continuation فقط با preflight و مدرک مستقل prefix |
| ADOPTED_BASELINE | رفتار فعلی Runner که در schema موجود و history غایب، `(1, legacy_baseline)` درج می‌کند | منشأ، نسخه، completeness و سازگاری schema قبلی | حذف از مسیر upgrade خودکار آینده؛ فقط recovery کنترل‌شده |
| UNKNOWN / MIXED | هیچ | هر تاریخچهٔ خارج از manifest | hard stop |

### شرط بازیابی LEGACY_V9

برای فعال‌شدن پذیرش خودکار این lineage، یکی از منابع زیر باید با شناسه و hash دقیق ارائه و با ساختار schema تطبیق داده شود:

1. نسخهٔ قدیمی Runner که واقعاً نام v1–v8 را ثبت کرده باشد؛
2. فایل یا snapshot واقعی `schema_migrations` از پایگاه متعلق به همین lineage، همراه با provenance و زنجیرهٔ نسخه؛
3. release artifact یا backup معتبر که migration source و ترتیب اجرا را نگه داشته باشد؛
4. fixture تاریخی حفظ‌شده در مخزن که از یک اجرای واقعی و قابل ردیابی مشتق شده باشد.

یک فایل تست تازه که نام‌ها را حدس زده باشد، سند معماری، یا تطبیق ظاهری schema برای اثبات نام history کافی نیست.

## 4. تصمیم طراحی برای ADOPTED_BASELINE

مسیر فعلی `legacy_baseline` برای دیتابیسی است که جدول‌های برنامه را دارد ولی history ندارد. صرف وجود جدول‌ها، نام جدول‌ها یا شباهت ظاهری schema، اثبات نمی‌کند تمام Migrationهای لازم اجرا شده‌اند.

**تصمیم:** Runner آینده نباید در مسیر upgrade عادی چنین پایگاهی را خودکار adopt کند یا history مصنوعی بسازد.

رفتار مورد انتظار:
1. اگر schema غیرخالی و history غایب/خالی باشد، Runner پیش از هر DDL/DML متوقف شود.
2. خطا باید روشن کند که پایگاه به recovery کنترل‌شده نیاز دارد و هیچ history به‌طور خودکار درج نشده است.
3. ابزار recovery مستقل باید ابتدا backup و inventory فقط‌خواندنی schema را مطالبه کند.
4. پذیرش recovery باید بر اساس manifest نسخه‌دار و دقیق شامل table/column/index/trigger/FK و postconditionهای ضروری باشد؛ صرف fingerprint متنی یا نام جدول کافی نیست.
5. هر baseline recovery باید شناسهٔ مستقل، provenance، گزارش preflight و تأیید صریح مالک داشته باشد؛ نباید به `baseline_schema` یا clean lineage تبدیل‌نام شود.
6. اگر schema با هیچ manifest بازیابی‌شده منطبق نباشد، recovery نیز fail-closed است؛ اصلاح دستی history یا حدس نسخه مجاز نیست.

این تصمیم، رفتار فعلی را توصیف نمی‌کند و مجوز تغییر آن نیست؛ قرارداد هدف برای Runner آینده است.

## 5. اثر بر History Validator و Fixtureها

- CLEAN fixtureها باید از manifest دقیق v1–v17 ساخته شوند و prefixهای ناقص، gap، نام اشتباه و نسخهٔ اضافه را رد کنند.
- LEGACY_V9 fixture مثبت تا زمان بازیابی artifact معتبر v1–v8 ساخته نشود. fixtureهای منفی می‌توانند نشان دهند prefix ناقص/opaque رد می‌شود.
- ADOPTED_BASELINE fixture باید ثابت کند schema غیرخالی بدون history قبل از هر تغییر متوقف می‌شود؛ fixture مثبت adoption خودکار وجود نداشته باشد.
- History validator نباید از v9 marker به‌تنهایی برای تأیید v1–v8 استفاده کند.
- هیچ fixture مصنوعی نباید به‌عنوان شاهد تاریخچهٔ واقعی نصب قدیمی معرفی شود.
- پس از بازیابی artifact معتبر، manifest legacy-v9 باید جداگانه و با hash منبع ثبت شود؛ سپس می‌توان آزمون positive lineage را طراحی کرد.

## 6. تغییرات لازم در اسناد قبلی

DB-DES-032 همچنان برای manifest clean و continuationهای v10+ معتبر است. این سند فقط دو تصمیم را تکمیل می‌کند:
- Legacy-v9 تا زمان بازیابی prefix واقعی v1–v8، برای upgrade خودکار fail-closed می‌ماند.
- Adopted legacy baseline از مسیر upgrade خودکار آینده خارج و به recovery مستقل منتقل می‌شود.

DB-DES-031 ماتریس fixtureها را همچنان به‌عنوان قرارداد آزمون حفظ می‌کند؛ برای Legacy-v9 باید positive fixture به evidence gate وابسته شود، نه به نام‌های ساختگی.

## 7. وضعیت و مرزبندی

- DB-DES-033 فقط source-control archaeology و تصمیم طراحی است.
- هیچ Runner، Migration، ORM، Trigger، تست، schema، seed، approval، داده یا دیتابیس عملیاتی تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و پیشرفت وزنی Database همچنان 65% است؛ این سند معیار Workbook acceptance را نمی‌بندد.
- Milestone C هنوز مجوز پیاده‌سازی ندارد. گام بعدی می‌تواند تعریف قرارداد دقیق preflight و recovery manifest برای پایگاه‌های فاقد history باشد؛ اما اجرای آن نیازمند مجوز اجرایی مستقل است.

## 8. تأیید GitHub

- Commit ایجاد سند: `dd2db2c75fddde70b1bb60afdc68b462ec0a368e`.


## 9. Addendum — بازیابی منبع تاریخی واقعی برای prefix نسخه‌های ۱ تا ۸ (2026-12-21)

یافتهٔ جدید، نتیجهٔ محدودیت §2.3 و شرط §3 را به‌روزرسانی می‌کند:

- commit منبع تاریخی: `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`.
- فایل واقعی `src/migrations/runner.py` در همان commit، تابع `_migration_list()` و زوج‌های دقیق version/name برای v1 تا v8 را تعریف می‌کند.
- blob فایل Runner در آن commit: `ac30993810182898b0333ab9eb744bc43b520149`.
- نام‌های ثبت‌شده در این Runner دقیقاً عبارت‌اند از: `baseline_schema`, `mapping_and_derived_schema`, `normalized_fact_multi_source_provenance`, `one_current_report_version`, `market_daily_jalali_components`, `fx_rates_jalali_components`, `forecast_version_repository`, `remove_forecast_output_persistence`.
- Git compare بین commit تاریخی و commit معرفی‌کنندهٔ recovery یعنی `3c76860cd8d27a87c4441ddcec70b23c4629793b)، همان commit تاریخی را به‌عنوان merge-base نشان می‌دهد؛ recovery commit با 996 commit جلوتر در همان زنجیره قرار دارد. پس artifact تاریخی، جدّ واقعی مسیر recovery است، نه یک فایل موازی یا حدسی.
- در commit recovery، parent برابر `baaf0f14fb23c12c180e2712d48b6de56fed9a3e` است و tree آن، فایل `src/migrations/historical_v1_v8_schema.py` و گزارش `DB_AUD_019_HISTORICAL_V1_V8_SCHEMA_BASELINE.md` را نیز در بر دارد. ماژول frozen schema، همان commit تاریخی را در `HISTORICAL_COMMIT` pin کرده است.
- ledger عملیاتی و backup که مالک ارائه کرده، هر هشت زوج v1–v8 را دقیقاً با همین Runner تاریخی منطبق می‌کند؛ v9 marker و v10+ continuation نیز جداگانه با recovery lineage منطبق‌اند.

**Disposition:** شکاف شواهد منبع برای نام‌های legacy-v9 v1–v8 بسته شد؛ prefix اکنون SOURCE-VERIFIED است. این نتیجه به‌تنهایی schema inventory، data invariants، snapshot qualification، runtime capabilities یا مجوز اجرای migration را تأیید نمی‌کند. بنابراین فقط evidence gate مربوط به اصالت prefix بسته می‌شود؛ مجوز upgrade یا recovery صادر نمی‌شود.

DB-DES-040 و DB-DES-052 باید بر همین مبنا خوانده شوند. بندهای قدیمی این سند که بازیابی artifact v1–v8 را هنوز شرط آینده می‌دانند، با این Addendum superseded هستند.



---

### Absorbed: DB_DES_034_CONTROLLED_RECOVERY_PREFLIGHT_AND_MANIFEST_CONTRACT.md

# DB-DES-034 — قرارداد Preflight و Recovery کنترل‌شده برای پایگاه فاقد Migration History

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: تعریف قرارداد read-only preflight، manifest نسخه‌دار، provenance و تأیید مالک برای پایگاه دارای schema و فاقد history  
مراجع: DB-DES-024 تا DB-DES-033؛ به‌ویژه DB-DES-029، DB-DES-031، DB-DES-032 و DB-DES-033

## 1. هدف و مرز تصمیم

DB-DES-033 مقرر کرد که upgrade عادی نباید schema غیرخالی با history غایب/خالی را به‌صورت خودکار adopt کند. این سند قرارداد لازم برای ارزیابی چنین پایگاهی در مسیر recovery مستقل را مشخص می‌کند.

این قرارداد مجوز اجرای recovery، درج history، تغییر schema یا اصلاح داده نیست. هدف آن جلوگیری از تبدیل شباهت ظاهری schema به ادعای نادرست دربارهٔ lineage است. تا زمان صدور مجوز اجرایی مستقل، رفتار مجاز فقط توقف fail-closed و تهیهٔ طرح/گزارش است.

## 2. طبقه‌بندی ورودی و تصمیم اولیه

Recovery preflight باید ابتدا وضعیت ورودی را به یکی از طبقات زیر تقسیم کند:

| وضعیت ورودی | شرط قابل مشاهده | نتیجه |
|---|---|---|
| EMPTY_DATABASE | هیچ جدول کاربری و هیچ migration history وجود ندارد | فقط مسیر clean install؛ خارج از recovery |
| KNOWN_CLEAN | history کامل و منطبق با manifest CLEAN | مسیر upgrade عادی طبق validator |
| KNOWN_LEGACY_V9 | history کامل و دارای prefix واقعی اثبات‌شده و manifest معتبر | فقط پس از بازیابی evidence v1–v8 |
| HISTORY_ABSENT_SCHEMA_PRESENT | schema برنامه غیرخالی و history غایب/خالی | توقف Runner عادی؛ ارجاع به recovery مستقل |
| HISTORY_PARTIAL_OR_MALFORMED | history ناقص، دارای gap، نام ناسازگار، ترتیب نامعتبر یا lineage مختلط | hard stop؛ recovery فقط با evidence اختصاصی |
| UNKNOWN_SCHEMA | schema با هیچ manifest معتبر منطبق نیست | hard stop؛ بدون حدس یا adoption |
| UNREADABLE_OR_UNSTABLE | خطای خواندن، تغییر هم‌زمان، snapshot ناپایدار یا inventory ناقص | preflight نامعتبر؛ تکرار فقط پس از تثبیت منبع |

وجود جدول `schema_migrations` به‌تنهایی نشانهٔ history معتبر نیست. صفر ردیف، جدول ناقص یا محتوای غیرقابل‌خواندن باید جداگانه ثبت شود.

## 3. اصل بنیادین: جداسازی مشاهده، تطبیق و مجوز

سه مرحله باید مستقل بمانند:

1. **Observation:** ثبت دقیق آنچه در فایل دیتابیس و محیط قابل مشاهده است، بدون تفسیر lineage.
2. **Manifest matching:** مقایسهٔ inventory مشاهده‌شده با یک manifest نسخه‌دار و دارای منشأ مشخص.
3. **Authorization:** تصمیم صریح مالک برای اجرای recovery مشخص روی یک snapshot مشخص.

قبولی در مرحلهٔ اول یا دوم، مجوز مرحلهٔ سوم نیست. امضای تأیید مالک نیز mismatch یا فقدان evidence فنی را معتبر نمی‌کند.

## 4. قرارداد Backup و تثبیت منبع

پیش از هر recovery اجرایی، باید:

- مسیر و هویت فایل منبع، اندازه، زمان snapshot و SHA-256 فایل backup ثبت شود.
- backup مستقل و قابل بازیابی تهیه شود؛ صرف کپی فایل در حالی که connection یا writer فعال است کافی نیست.
- روش backup با وضعیت SQLite سازگار باشد؛ در حضور WAL، snapshot باید با روش SQLite-aware گرفته شود و فایل اصلی به‌تنهایی بدون تعیین تکلیف WAL/SHM، backup کامل فرض نشود.
- integrity check و foreign-key check روی **نسخهٔ backup** انجام شود، نه دیتابیس عملیاتی.
- نسخهٔ SQLite و تنظیمات مؤثر محیط ثبت شود.
- hash منبع پس از inventory مجدداً بررسی شود تا تغییر ناخواستهٔ snapshot آشکار شود.
- اگر امکان تهیهٔ backup معتبر یا تثبیت منبع وجود ندارد، preflight به وضعیت BLOCKED برود.

هیچ مرحله‌ای نباید دیتابیس عملیاتی را برای «امتحان کردن» recovery تغییر دهد.

## 5. Schema Inventory و Fingerprint نسخه‌دار

Fingerprint باید از inventory ساختاری canonical و قابل بازتولید محاسبه شود؛ hash مستقیم خروجی خام یا متن نامرتب `sqlite_master` کافی نیست.

### 5.1 اقلام الزامی inventory

- جدول‌ها و تعریف SQL آن‌ها از `sqlite_schema/sqlite_master`، شامل نوع object و نام؛
- ستون‌ها با `PRAGMA table_xinfo`، شامل ترتیب، نوع اعلام‌شده، nullability، default، PK و hidden/generated status؛
- تمام indexها، ترتیب ستون‌ها، unique بودن، partial predicate و SQL تعریف index؛
- تمام triggerها، جدول متصل، زمان‌بندی و متن SQL کامل؛
- تمام viewها و متن SQL کامل؛
- تمام FKها با `PRAGMA foreign_key_list`، شامل target، ستون‌ها، ترتیب، on_update، on_delete و match؛
- `sqlite_sequence` برای جدول‌های AUTOINCREMENT؛
- CHECK constraintها، collationها، generated columns و table options قابل مشاهده در DDL؛
- وضعیت و نتیجهٔ `PRAGMA integrity_check` و `PRAGMA foreign_key_check`؛
- اشیای ناشناخته یا خارج از namespace برنامه، بدون حذف یا نادیده‌گرفتن آن‌ها.

### 5.2 Canonicalization

- ترتیب objectها و فیلدهای inventory باید deterministic باشد.
- متن SQL نباید با regex ساده به‌گونه‌ای normalize شود که تفاوت معنایی از بین برود.
- هم inventory خام و هم representation canonical ذخیره شوند.
- الگوریتم hash و نسخهٔ canonicalization صریحاً ثبت شود؛ تغییر الگوریتم به معنی نسخهٔ جدید fingerprint است.
- fingerprint کلی به‌تنهایی کافی نیست؛ hashهای جداگانه برای هر object و بخش‌های حساس نیز لازم‌اند تا mismatch قابل توضیح باشد.
- SQLite core تابع عمومی SHA-256 ندارد؛ محاسبهٔ fingerprint در ابزار کنترل‌شدهٔ بیرون از SQL انجام شود و نتیجه با inventory همان snapshot پیوند بخورد.

### 5.3 داده و وابستگی

Schema fingerprint، محتوای داده را اثبات نمی‌کند. برای recoveryهایی که به داده یا cardinality وابسته‌اند، preflight باید فقط queryهای read-only و manifest-defined را اجرا کند و شمارش‌ها، nullها، duplicateها، orphanها و دامنه‌های کلیدی را جداگانه ثبت کند. این شواهد باید از fingerprint ساختاری متمایز بمانند.

## 6. Recovery Manifest

هر manifest باید immutable، نسخه‌دار و دارای هویت مستقل باشد و حداقل شامل موارد زیر شود:

1. `manifest_id`، نسخه، تاریخ ایجاد، مالک فنی و وضعیت approval؛
2. lineage هدف و محدودهٔ version/schema که قرار است اثبات شود؛
3. منبع evidence، شناسهٔ artifact، SHA-256، provenance و زنجیرهٔ نگهداری؛
4. نسخهٔ SQLite و محدودهٔ نسخه‌های پشتیبانی‌شده؛
5. canonicalization version و الگوریتم fingerprint؛
6. inventory کامل مورد انتظار و hash هر object؛
7. اشیای الزامی، اختیاری، مجازِ اضافه و ممنوع؛
8. شروط داده‌ای read-only، cardinality و invariantهای لازم؛
9. FK/integrity baseline و نحوهٔ مقایسهٔ دقیق؛
10. postconditionهای مورد انتظار پس از recovery؛
11. عملیات مجاز و ممنوع، از جمله هر جدول/ستون/trigger که نباید تغییر کند؛
12. روش backup، restore و rollback؛
13. ابزار و نسخهٔ verifier و hash آن؛
14. شناسهٔ گزارش preflight و approval لازم.

Manifest فاقد source evidence یا manifest ساخته‌شده از روی همان دیتابیس ناشناخته، نمی‌تواند به‌تنهایی lineage تاریخی را اثبات کند.

## 7. سیاست تطبیق

تطبیق باید سه‌حالته باشد، نه یک boolean ساده:

- **EXACT_MATCH:** تمام objectهای الزامی و حساس دقیقاً مطابق manifest هستند و هیچ object ناشناخته/ممنوع یا mismatch حل‌نشده وجود ندارد.
- **EXPLAINED_VARIANCE:** تفاوت‌ها فقط در allowlist صریح manifest هستند و هر مورد با evidence و اثر فنی مشخص شده است. این وضعیت به‌تنهایی اجازهٔ اجرا نیست و به approval اختصاصی نیاز دارد.
- **MISMATCH / INDETERMINATE:** هر تفاوت توضیح‌نداده‌شده، object ناشناخته، evidence ناقص، inventory ناقص یا نتیجهٔ متناقض. نتیجه hard stop است.

موارد زیر هرگز با امتیاز شباهت، نام جدول یا حدس نسخه قابل پذیرش نیستند:
- history ناقص یا prefix ناشناخته؛
- trigger/index/view مفقود یا اضافهٔ توضیح‌نداده‌شده؛
- FK متفاوت یا violation جدید؛
- ستون، default، CHECK، collation یا ترتیب کلید ناسازگار؛
- نسخهٔ نامعلوم schema یا artifact فاقد provenance؛
- snapshot ناپایدار یا hash متغیر.

برای legacy-v9، حتی تطبیق schema با continuation v10–v18، فقدان prefix تاریخی v1–v8 را جبران نمی‌کند. تا evidence معتبر آن prefix بازیابی نشود، positive recovery manifest برای آن lineage صادر نمی‌شود.

## 8. گزارش Preflight و Provenance

گزارش باید immutable و به snapshot مشخص متصل باشد و شامل این فیلدها باشد:

- `preflight_id` و زمان UTC؛
- منبع و مشخصات backup، SHA-256 و hash مجدد پس از inventory؛
- نسخهٔ verifier، runtime، SQLite و canonicalizer؛
- manifest ID/version/hash؛
- schema fingerprint و object-level hashes؛
- نتیجهٔ integrity/FK و تمام queryهای read-only اجراشده؛
- فهرست دقیق match، variance، mismatch و unknown object؛
- محدودیت‌ها، خطاها و evidence مفقود؛
- نتیجهٔ نهایی: EXACT_MATCH، EXPLAINED_VARIANCE، MISMATCH، INDETERMINATE یا BLOCKED؛
- توصیهٔ فنی و عملیات recovery پیشنهادی، بدون اجرای آن؛
- شناسهٔ backup و دستورالعمل restore؛
- پیوند به approval مالک در صورت صدور.

گزارش باید قابل ممیزی باشد؛ تغییر snapshot یا manifest، preflight جدید می‌خواهد.

## 9. تأیید صریح مالک

Approval باید به همهٔ این موارد bind شود:

- شناسه و SHA-256 backup/snapshot؛
- `manifest_id`، نسخه و hash؛
- `preflight_id` و hash گزارش؛
- عملیات دقیق و ترتیب آن؛
- lineage و مقصد history؛
- محدودهٔ جداول/داده‌هایی که مجاز به تغییرند؛
- postconditionها و روش rollback؛
- هویت تأییدکننده و زمان تأیید.

Approval عمومی مانند «دیتابیس را درست کن» یا تأیید یک گزارش قدیمی کافی نیست. هر تغییر در backup، manifest، عملیات یا نسخهٔ ابزار، approval قبلی را نامعتبر می‌کند. مالک نمی‌تواند با approval، evidence گمشده یا mismatch فنی را waive کند؛ چنین مواردی نیازمند evidence جدید و manifest اصلاح‌شده‌اند.

## 10. اجرای Recovery — قرارداد آینده، نه مجوز فعلی

در صورت صدور مجوز اجرایی جداگانه، recovery باید در ابزار مستقل و خارج از مسیر upgrade عادی انجام شود:

1. verify دوبارهٔ hash backup، manifest، preflight و approval؛
2. بازکردن فقط snapshot/working copy تأییدشده؛
3. اجرای preconditionهای manifest؛
4. اجرای عملیات صریح و محدود، بدون ساخت history از روی حدس؛
5. ثبت lineage/recovery identity مستقل و provenance عملیات؛
6. اجرای postconditionها و مقایسهٔ FK/integrity با baseline؛
7. ثبت نتیجهٔ recovery و hash نهایی؛
8. توقف و حفظ working copy در صورت هر mismatch؛
9. انتشار جایگزین فقط پس از تأیید نهایی و امکان restore.

Recovery نباید پایگاه ناشناخته را به CLEAN یا LEGACY_V9 تبدیل‌نام کند. شناسهٔ recovery باید provenance مستقل خود را حفظ کند. هیچ ردیف history نباید صرفاً برای عبور از Runner درج شود.

## 11. Rollback، شکست و وضعیت مبهم

- backup اصلی هرگز overwrite نمی‌شود.
- هر عملیات اجرایی باید یا کاملاً commit شود یا working copy کنار گذاشته و از backup بازیابی شود.
- شکست precondition، postcondition، FK check، integrity check یا ثبت provenance به معنی عدم پذیرش recovery است.
- قطع ارتباط یا crash در نقطهٔ نامعلوم، وضعیت را AMBIGUOUS می‌کند؛ retry کور ممنوع است.
- برای تعیین وضعیت، working copy باید دوباره inventory شود و با preflight و postconditionهای همان عملیات مقایسه گردد.
- history دستی، حذف shadow table ناشناخته، اصلاح بی‌سند trigger یا ادامه از روی `MAX(version)` ممنوع است.
- اگر restore معتبر ممکن نیست، recovery متوقف و escalation لازم است؛ تغییر بیشتر برای «درست کردن وضعیت» ممنوع.

## 12. ماتریس پذیرش طراحی

| ID | سناریو | نتیجهٔ لازم |
|---|---|---|
| D34-01 | schema غیرخالی، history غایب | توقف upgrade عادی، بدون DDL/DML |
| D34-02 | history خالی با schema موجود | همان hard stop؛ با clean اشتباه نشود |
| D34-03 | schema و history هر دو خالی | فقط clean-install path |
| D34-04 | inventory object ناقص/ناپایدار | BLOCKED |
| D34-05 | trigger/index/view ناشناخته | MISMATCH، بدون حذف |
| D34-06 | FK mismatch یا violation جدید | MISMATCH |
| D34-07 | exact manifest match روی backup | فقط واجد شرایط بررسی approval؛ نه اجرای خودکار |
| D34-08 | explained variance در allowlist | نیازمند approval اختصاصی و precondition تکمیلی |
| D34-09 | unknown variance | hard stop |
| D34-10 | hash backup پس از preflight تغییر کند | preflight و approval نامعتبر |
| D34-11 | manifest یا verifier عوض شود | preflight جدید و approval جدید |
| D34-12 | legacy-v9 بدون evidence v1–v8 | عدم صدور positive manifest |
| D34-13 | قطع ارتباط در حین recovery | AMBIGUOUS؛ بدون retry کور |
| D34-14 | شکست postcondition | عدم انتشار working copy؛ restore |
| D34-15 | recovery history provenance مستقل ندارد | رد |
| D34-16 | owner approval به snapshot دیگری متصل است | رد |
| D34-17 | foreign_keys یا integrity baseline نامعلوم است | BLOCKED |
| D34-18 | backup در حضور WAL به‌صورت ناسازگار کپی شده | BLOCKED |

## 13. ترتیب وابستگی و Gateهای آینده

1. بازیابی artifact معتبر legacy-v9 v1–v8؛ در صورت عدم بازیابی، آن lineage برای auto-upgrade بسته می‌ماند.
2. تعریف manifestهای معتبر فقط از source evidence مستقل و قابل hash.
3. طراحی verifier read-only و canonical inventory؛ اجرای آن فقط روی backup/fixture مجاز.
4. تعریف backup/restore و failure injection در fixtureهای موقت.
5. طراحی ابزار recovery مستقل با approval binding.
6. اجرای recovery فقط با مجوز صریح، روی نسخهٔ backup/working copy؛ هرگز روی DB عملیاتی برای آزمایش.
7. پس از recovery، اتصال به Runner فقط از طریق lineage/recovery contract صریح و بدون جعل تاریخچه.

این Gateها مجوز پیاده‌سازی نیستند و هیچ‌یک از milestones اجرایی DB-DES-031 یا تصمیمات DB-DES-029 را خودکار فعال نمی‌کنند.

## 14. وضعیت و مرزبندی

- DB-DES-034 صرفاً قرارداد طراحی است.
- هیچ کد، Runner، Migration، ORM، Trigger، schema، داده، history، approval یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد.
- هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ DB-DES-034 هیچ‌یک از معیارهای Workbook acceptance را نمی‌بندد.
- Milestone C و هر recovery اجرایی همچنان فاقد مجوز پیاده‌سازی‌اند.

## 15. تأیید GitHub

- Commit ایجاد سند: `049689f7205654d5ff63b4a60e8033e4092636e4`.
- Commit نهایی اصلاح metadata و تأیید محتوای سند: `fac0e2451b612d4ce65c343148827bc7145fbf95`.



---

### Absorbed: DB_DES_035_RECOVERY_ARTIFACT_SERIALIZATION_AND_SCHEMA_V1.md

# DB-DES-035 — قرارداد Serialization و Schema نسخه‌دار برای Recovery Manifest و Preflight Report

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی یا recovery  
محدوده: تعریف قرارداد دقیق داده، serialization، canonicalization، hash و اعتبارسنجی برای artifactهای DB-DES-034  
مراجع: DB-DES-029 تا DB-DES-034؛ به‌ویژه DB-DES-032، DB-DES-033 و DB-DES-034

## 1. هدف و مرز

DB-DES-034 محتوای لازم برای Recovery Manifest و Preflight Report را تعیین کرد، اما برای ساخت verifier مستقل هنوز قرارداد serialization کافی نبود. این سند شکل نسخه‌دار artifactها و قواعد تولید/اعتبارسنجی hash را مشخص می‌کند تا دو پیاده‌سازی مستقل، از ورودی یکسان به خروجی canonical و digest یکسان برسند.

این سند فقط قرارداد طراحی است. نه JSON Schema اجرایی تولید می‌کند، نه verifier یا recovery tool می‌سازد، نه manifest واقعی برای هیچ دیتابیس صادر می‌کند و نه مجوز تغییر history یا schema می‌دهد.

## 2. اصول پایه و نسخه‌بندی

سه artifact مستقل تعریف می‌شوند:

1. **Recovery Manifest**: انتظارهای از پیش تعیین‌شده و مبتنی بر evidence مستقل.
2. **Preflight Report**: مشاهدهٔ immutable از یک backup/snapshot و نتیجهٔ تطبیق آن با یک Manifest مشخص.
3. **Recovery Authorization**: تأیید مالک برای عملیات دقیق روی backup، Manifest و Report مشخص.

هر artifact باید این envelope مشترک را داشته باشد:

| فیلد | نوع | الزام | معنا |
|---|---|---|---|
| `artifact_type` | string | اجباری | یکی از `recovery_manifest`، `preflight_report`، `recovery_authorization` |
| `schema_version` | string | اجباری | نسخهٔ قرارداد ساختاری، فعلاً `1.0.0` |
| `artifact_id` | string | اجباری | شناسهٔ پایدار و یکتا؛ مستقل از filename |
| `created_at_utc` | string | اجباری | RFC 3339 UTC با پسوند `Z` |
| `producer` | object | اجباری | نام ابزار، نسخه و build identity |
| `payload` | object | اجباری | محتوای مختص artifact |
| `integrity` | object | اجباری | الگوریتم، canonicalization و digest |

قواعد نسخه:
- تغییر سازگارِ افزایشی که مصرف‌کنندهٔ قدیمی بتواند طبق سیاست صریح فیلد ناشناخته آن را تحمل کند، افزایش MINOR است.
- تغییر معنایی، حذف/تغییر نوع فیلد، تغییر canonicalization یا تغییر معنای hash، MAJOR جدید می‌خواهد.
- اصلاح متن/توضیح بدون تغییر قرارداد داده، PATCH است.
- مصرف‌کننده باید MAJOR ناشناخته را رد کند. در V1، فیلد ناشناخته در payloadهای امنیتی/تطبیقی به‌صورت پیش‌فرض رد می‌شود؛ فقط extension namespace صریح و allowlisted قابل قبول است.
- `artifact_type` و `schema_version` هیچ‌گاه از filename یا مسیر فایل استنتاج نمی‌شوند.

## 3. قواعد عمومی نوع و serialization

### 3.1 انواع

- شناسه‌ها و enumها رشته‌اند؛ مقدار خالی یا whitespace-only ممنوع است.
- زمان‌ها رشتهٔ RFC 3339 در UTC و با `Z` هستند؛ timezone محلی و timestamp بدون offset ممنوع است.
- تعدادها، ordinalها و versionهای فیزیکی integer غیرمنفی‌اند؛ Boolean به‌جای integer پذیرفته نیست.
- اندازه‌ها بر حسب byte و integer هستند.
- digestها رشتهٔ lowercase hexadecimal با طول متناسب الگوریتم‌اند؛ برای SHA-256 دقیقاً 64 کاراکتر.
- مقدار ناموجود با `null` نمایش داده می‌شود؛ رشتهٔ خالی، `0` و `null` قابل جایگزینی با یکدیگر نیستند.
- floating-point، NaN و Infinity در artifactهای V1 ممنوع‌اند. مقادیر اندازه‌گیری/داده‌ای که لازم‌اند باید با نوع integer یا رشتهٔ decimal canonical و قرارداد مستقل تعریف شوند.
- مسیر فایل محلی، username یا متن آزاد به‌تنهایی هویت artifact یا evidence نیست؛ شناسه و digest لازم‌اند.

### 3.2 Canonical JSON

V1 از JSON UTF-8 و قواعد canonicalization مبتنی بر RFC 8785 (JCS) استفاده می‌کند، با محدودیت‌های دامنه‌ای این سند:
- ورودی ابتدا باید JSON معتبر و بدون کلید تکراری باشد؛ parser موظف است duplicate key را رد کند.
- UTF-8 معتبر الزامی است؛ BOM مجاز نیست.
- کلیدهای object طبق JCS مرتب می‌شوند؛ ترتیب آرایه‌ها حفظ می‌شود و هر آرایه‌ای که از نظر معنایی set است باید پیش از serialization با کلید مرتب‌سازی تعریف‌شده در این سند مرتب شود.
- Unicode stringها به‌صورت خودکار NFC/NFD نمی‌شوند؛ متن دقیق ثبت‌شده حفظ می‌شود. فیلدهای enum/identifier باید از alphabet تعریف‌شده استفاده کنند.
- عددهای JSON فقط integer امن و غیرمنفی/مجاز طبق schema هستند؛ floating-point ممنوع است.
- whitespace بیرونی یا indentation در digest دخیل نیست؛ digest روی UTF-8 canonical bytes محاسبه می‌شود.
- فایل نمایشی می‌تواند pretty-printed باشد؛ canonical bytes جداگانه از همان object ساخته می‌شود.

### 3.3 Hash و domain separation

- الگوریتم پایه: SHA-256.
- digest روی canonical bytes محاسبه می‌شود، نه روی نام فایل، timestamp فایل‌سیستم یا JSON pretty-printed.
- هر نوع artifact prefix ثابت domain دارد تا digestهای انواع مختلف قابل اشتباه نباشند:
  - Manifest: `ANALYZER-RECOVERY-MANIFEST-V1\n`
  - Preflight: `ANALYZER-PREFLIGHT-REPORT-V1\n`
  - Authorization: `ANALYZER-RECOVERY-AUTHORIZATION-V1\n`
- فرمول: `SHA256(UTF8(domain_prefix) || canonical_payload_bytes)`.
- شیء `integrity` از محاسبهٔ digest خودش حذف می‌شود؛ در غیر این صورت self-reference ایجاد می‌شود. الگوریتم و canonicalization در envelope باقی می‌مانند و بخشی از domain/versioning هستند.
- هر object در inventory نیز digest مستقل با domain اختصاصی `ANALYZER-SQLITE-OBJECT-V1\n` دارد.
- digest فقط تمامیت بایت‌های canonical را اثبات می‌کند؛ منشأ artifact، هویت سازنده، صحت snapshot یا اختیار مالک را به‌تنهایی اثبات نمی‌کند.

## 4. قرارداد Recovery Manifest V1

### 4.1 ساختار payload

| مسیر | نوع | الزام | شرح |
|---|---|---|---|
| `manifest_id` | string | اجباری | UUID یا شناسهٔ immutable |
| `manifest_version` | string | اجباری | نسخهٔ مستقل Manifest، مانند `1.0.0` |
| `status` | enum | اجباری | `DRAFT`، `REVIEWED`، `APPROVED_FOR_MATCHING`، `RETIRED` |
| `target_lineage` | enum | اجباری | lineage دقیق مورد ادعا؛ نه مقدار حدسی |
| `source_evidence[]` | object[] | اجباری، حداقل 1 | شواهد مستقل سازندهٔ Manifest |
| `sqlite_compatibility` | object | اجباری | نسخه/محدودهٔ SQLite و compile/runtime requirements |
| `canonicalization` | object | اجباری | الگوریتم، نسخه و قواعد inventory |
| `expected_inventory` | object | اجباری | اشیای مورد انتظار و policyهای تطبیق |
| `data_invariants[]` | object[] | اجباری؛ خالی مجاز | queryهای read-only و invariantهای داده |
| `integrity_baseline` | object | اجباری | انتظار integrity/FK و نحوهٔ مقایسه |
| `postconditions[]` | object[] | اجباری؛ خالی فقط با توجیه | شروط بعد از recovery آینده |
| `recovery_scope` | object | اجباری | عملیات مجاز/ممنوع و محدودهٔ تغییر |
| `backup_restore` | object | اجباری | روش تهیه، نگهداری و بازیابی backup |
| `verifier_requirement` | object | اجباری | هویت/نسخه و digest ابزار verifier |
| `approval_policy` | object | اجباری | حداقل شرایط approval مستقل |

### 4.2 Source Evidence

هر evidence object باید شامل این موارد باشد:
- `evidence_id`: شناسهٔ یکتا درون Manifest؛
- `kind`: یکی از `source_control_commit`، `release_artifact`، `schema_snapshot`، `owner_attestation` یا `other_traceable_artifact`؛
- `locator`: شناسهٔ قابل بازیابی (برای Git commit، full commit SHA؛ برای artifact، URI/شناسهٔ مخزن)؛
- `sha256`: digest محتوای دقیق evidence؛
- `captured_at_utc`: زمان ثبت؛
- `provenance_note`: توضیح کوتاه منشأ و زنجیرهٔ نگهداری.

Evidence باید مستقل از دیتابیس ناشناخته باشد. Manifestی که تنها از روی همان snapshot ساخته شده باشد، مجاز به ادعای lineage تاریخی نیست.

### 4.3 Lineage

`target_lineage` فقط یکی از شناسه‌های versioned و صریح باشد، مانند:
- `CLEAN_V1`
- `LEGACY_V9_V1` فقط وقتی prefix v1–v8 با evidence معتبر بازیابی شده باشد.
- `CONTROLLED_RECOVERY_<stable-id>` برای recovery مستقل که lineage تاریخی CLEAN/LEGACY_V9 را اثبات نمی‌کند.

`ADOPTED_BASELINE`، `UNKNOWN` و `LEGACY_V9` بدون prefix اثبات‌شده نباید به‌عنوان lineage قابل upgrade تعریف شوند. Manifest برای legacy-v9 تا زمان evidence معتبر v1–v8 نمی‌تواند به وضعیت `APPROVED_FOR_MATCHING` برسد.

### 4.4 Expected Inventory

هر object به‌صورت رکورد typed ثبت شود:

| فیلد | نوع | شرح |
|---|---|---|
| `object_type` | enum | `table`، `index`، `trigger`، `view`، `sequence` |
| `object_name` | string | نام دقیق SQLite object |
| `attached_to` | string/null | جدول متصل؛ برای trigger الزامی |
| `requiredness` | enum | `REQUIRED`، `OPTIONAL`، `FORBIDDEN` |
| `canonical_definition` | object | representation ساختاری typed |
| `definition_sha256` | string | digest canonical definition |
| `variance_policy` | enum | `EXACT_ONLY`، `ALLOWLISTED_VARIANCE` |
| `allowed_variances[]` | object[] | موارد دقیق مجاز؛ فقط در حالت allowlist |

Canonical definition باید بر اساس object_type تفکیک شود:
- table: ترتیب ستون‌ها، type، nullability، default، PK ordinal، hidden/generated، CHECK، collation و table options؛
- index: unique، ترتیب key columns، expression، collation، sort order و partial predicate؛
- trigger: attached table، timing، event، WHEN و SQL body کامل؛
- view: SQL definition کامل؛
- sequence: مقدار ثبت‌شدهٔ sequence برای جدول متناظر.

ترتیب ستون‌ها و کلیدها معنایی است و نباید مرتب‌سازی الفبایی شود. مجموعهٔ objectها با tuple مرتب‌سازی `(object_type, object_name)` مرتب می‌شود. ترتیب FKهای یک جدول با ordinal و sequence منبع حفظ می‌شود. هیچ SQLی با regex ساده normalize یا از نظر معنایی بازنویسی نمی‌شود؛ raw SQL و parsed representation هر دو نگهداری می‌شوند.

Object ناشناخته فقط وقتی مجاز است که در allowlist Manifest با نام/نوع/hash یا قاعدهٔ دقیق bounded تعریف شده باشد. wildcard کلی برای trigger/index/view ناشناخته مجاز نیست.

### 4.5 Data invariants و Scope

هر invariant باید دارای `invariant_id`، query identifier/version، read_only=true، پارامترهای صریح، خروجی مورد انتظار، مقایسه‌گر، حد مجاز و توضیح باشد. SQL آزادِ دریافت‌شده از ورودی غیرقابل اعتماد نباید بدون allowlist و review اجرا شود.

Recovery scope باید فهرست عملیات را به شکل ordered typed steps تعریف کند؛ هر step شامل `operation_id`، نوع عملیات، objectهای هدف، ورودی‌های لازم، preconditions و postconditions است. `forbidden_operations` صریحاً شامل حدس history، درج نسخهٔ ساختگی، حذف object ناشناخته و تغییر backup اصلی است.

## 5. قرارداد Preflight Report V1

### 5.1 ساختار payload

| مسیر | نوع | الزام | شرح |
|---|---|---|---|
| `preflight_id` | string | اجباری | شناسهٔ immutable |
| `snapshot` | object | اجباری | هویت backup و hashهای قبل/بعد |
| `environment` | object | اجباری | OS/runtime/Python/SQLite/verifier |
| `manifest_reference` | object | اجباری | ID، version و digest Manifest |
| `observed_inventory` | object | اجباری | inventory خام و canonical snapshot |
| `schema_fingerprint` | object | اجباری | الگوریتم، canonicalizer و root digest |
| `object_results[]` | object[] | اجباری | نتیجهٔ هر object |
| `data_invariant_results[]` | object[] | اجباری؛ خالی مجاز | نتیجهٔ queryهای read-only |
| `integrity_results` | object | اجباری | integrity/FK و baseline comparison |
| `history_observation` | object | اجباری | ردیف‌های کامل history، بدون تفسیر پنهان |
| `limitations[]` | object[] | اجباری؛ خالی مجاز | خطاها، evidence مفقود و محدودیت‌ها |
| `match_result` | enum | اجباری | `EXACT_MATCH`، `EXPLAINED_VARIANCE`، `MISMATCH`، `INDETERMINATE`، `BLOCKED` |
| `recommendation` | object | اجباری | پیشنهاد فنی؛ بدون اجرای عملیات |
| `authorization_reference` | object/null | اجباری | در preflight اولیه null |

### 5.2 Snapshot identity

`snapshot` باید `snapshot_id`، منبع منطقی، backup artifact ID، اندازهٔ byte، SHA-256 قبل از inventory، SHA-256 پس از inventory، زمان تثبیت و روش backup را داشته باشد. هر دو digest باید برابر باشند؛ عدم برابری نتیجه را `BLOCKED` می‌کند.

مسیر محلی صرفاً locator است و هویت snapshot محسوب نمی‌شود. برای WAL، روش SQLite-aware و شناسهٔ snapshot سازگار باید ثبت شود؛ وجود یا عدم وجود WAL/SHM و نحوهٔ ادغام آن‌ها در backup مستند می‌شود.

### 5.3 Inventory و Fingerprint

`observed_inventory` باید هم `raw_capture` و هم `canonical_objects` را ثبت کند. raw capture برای ممیزی نگهداری می‌شود؛ canonical objects برای مقایسه و hash است. هیچ objectی صرفاً به علت خارج بودن از namespace برنامه حذف نمی‌شود.

Root fingerprint از فهرست مرتب‌شدهٔ `(object_type, object_name, object_digest)` ساخته می‌شود. digest هر object از canonical typed definition آن و domain prefix مربوط ساخته می‌شود. این fingerprint با data invariantها یکی نیست.

### 5.4 History observation

history به‌صورت آرایهٔ مرتب‌شدهٔ کامل از زوج `version` و `migration_name` ثبت می‌شود؛ به‌علاوهٔ وجود/عدم وجود جدول، ساختار جدول، تعداد ردیف‌ها و هر خطای خواندن. نتیجهٔ طبقه‌بندی lineage باید جداگانه ثبت شود و نباید جایگزین raw observation شود.

در مورد legacy-v9، گزارش باید صریحاً نشان دهد آیا evidence prefix v1–v8 وجود دارد؛ صرف v9 marker و continuation کافی نیست. در مورد history غایب/خالی با schema موجود، نتیجه باید hard stop باشد.

## 6. قرارداد Recovery Authorization V1

Authorization یک artifact مستقل است و نباید به‌صورت Boolean در Manifest یا Report درج شود. payload حداقل شامل:
- `authorization_id` و `authorization_version`؛
- `decision`: فقط `APPROVE_EXACT_SCOPE` یا `REJECT`؛
- `approver_identity` و `approved_at_utc`؛
- `snapshot_id` و SHA-256 backup؛
- Manifest ID/version/SHA-256؛
- Preflight ID/SHA-256؛
- فهرست دقیق ordered operation IDها و hash آن‌ها؛
- lineage/recovery target؛
- postcondition set/hash؛
- backup/restore plan ID/hash؛
- expiry یا شرط انقضا؛
- روش ثبت هویت/امضای قابل ممیزی طبق policy سازمانی.

تغییر در هر یک از bindingها، حتی اگر متن توضیحی باشد که در hash عملیات دخیل است، Authorization را نامعتبر می‌کند. Authorization هیچ‌گاه MISMATCH، INDETERMINATE، BLOCKED یا evidence مفقود را قابل قبول نمی‌کند. برای `EXPLAINED_VARIANCE`، varianceها باید تک‌به‌تک در scope و approval ذکر شوند.

این قرارداد روش احراز هویت یا زیرساخت امضای دیجیتال را انتخاب نمی‌کند؛ آن تصمیم باید پیش از پیاده‌سازی ابزار اجرایی و با توجه به قابلیت واقعی محیط گرفته شود. نام approver در یک رشتهٔ JSON به‌تنهایی امضای معتبر نیست.

## 7. قواعد اعتبارسنجی و رد

Verifier آینده باید به ترتیب:
1. envelope، artifact_type و schema_version را اعتبارسنجی کند؛
2. duplicate keys، UTF-8، انواع، enumها و timestampها را کنترل کند؛
3. canonical bytes و digest را دوباره محاسبه کند؛
4. سازگاری referenceها و hashهای متقاطع را کنترل کند؛
5. Manifest را از حیث evidence، lineage، وضعیت و policy بررسی کند؛
6. Report را به snapshot و Manifest دقیق bind کند؛
7. تمام object/data/integrity/history results را بررسی کند؛
8. نتیجه را طبق سخت‌گیرانه‌ترین finding تعیین کند؛
9. Authorization را فقط پس از قبولی مراحل پیشین بررسی کند.

ترتیب اولویت نتیجه: `BLOCKED` بر `INDETERMINATE` بر `MISMATCH` بر `EXPLAINED_VARIANCE` بر `EXACT_MATCH` غلبه دارد. نتیجهٔ بالاتر هرگز با رأی اکثریت یا امتیاز شباهت کنار زده نمی‌شود.

موارد رد قطعی:
- schema_version یا artifact_type ناشناخته؛
- digest نامعتبر یا mismatch؛
- duplicate JSON key؛
- unknown field در بخش امنیتی بدون extension allowlist؛
- source evidence فاقد digest/provenance؛
- hash snapshot قبل و بعد متفاوت؛
- inventory ناقص یا object ناشناخته؛
- history gap، نام ناسازگار، lineage مختلط یا prefix اثبات‌نشده؛
- query غیر read-only یا invariant بدون نسخه/شناسه؛
- approval متصل به artifact/snapshot/operation دیگری؛
- floating-point یا مقدار زمان غیر UTC؛
- هر attempt برای تعبیر Manifest ساخته‌شده از snapshot ناشناخته به‌عنوان اثبات lineage.

## 8. نمونهٔ ساختاری حداقلی (غیرقابل استفاده برای Recovery واقعی)

نمونهٔ زیر فقط shape را نشان می‌دهد؛ مقادیر placeholder، evidence واقعی نیستند و digest آن محاسبه نشده است. این نمونه نباید به‌عنوان Manifest معتبر، matchable یا قابل approval استفاده شود:

```json
{
  "artifact_type": "recovery_manifest",
  "schema_version": "1.0.0",
  "artifact_id": "example-only-not-valid",
  "created_at_utc": "2026-12-09T00:00:00Z",
  "producer": {
    "name": "example-verifier",
    "version": "0.0.0",
    "build_sha256": "0000000000000000000000000000000000000000000000000000000000000000"
  },
  "payload": {
    "manifest_id": "example-only-not-valid",
    "manifest_version": "1.0.0",
    "status": "DRAFT",
    "target_lineage": "CLEAN_V1",
    "source_evidence": [],
    "sqlite_compatibility": {},
    "canonicalization": {
      "format": "RFC8785-JCS",
      "version": "1"
    },
    "expected_inventory": {
      "objects": [],
      "unknown_object_policy": "REJECT"
    },
    "data_invariants": [],
    "integrity_baseline": {},
    "postconditions": [],
    "recovery_scope": {
      "operations": [],
      "forbidden_operations": ["GUESS_MIGRATION_HISTORY", "MODIFY_ORIGINAL_BACKUP"]
    },
    "backup_restore": {},
    "verifier_requirement": {},
    "approval_policy": {}
  },
  "integrity": {
    "algorithm": "SHA-256",
    "canonicalization": "RFC8785-JCS",
    "digest": "0000000000000000000000000000000000000000000000000000000000000000"
  }
}
```

خالی بودن evidence، inventory و بخش‌های الزامی در این مثال عمدی است تا روشن باشد نمونه، fixture مثبت یا manifest عملیاتی نیست.

## 9. سازگاری با DB-DES-034 و گام بعدی

- DB-DES-034 همچنان مرجع policy و مراحل Preflight/Recovery است؛ DB-DES-035 فقط representation دقیق‌تر آن را تعریف می‌کند.
- این سند ادعای وجود Manifest معتبر برای CLEAN یا LEGACY_V9 نمی‌کند.
- بازیابی evidence legacy-v9 v1–v8 همچنان شرط مستقل است؛ قرارداد serialization آن مانع را برطرف نمی‌کند.
- هیچ artifact اجرایی، verifier، recovery runner، signature service یا JSON Schema runtime ایجاد نشده است.
- پیاده‌سازی آینده باید ابتدا schema validator و canonicalization را روی fixtureهای synthetic بسازد و test کند؛ سپس read-only inventory verifier را فقط روی SQLite fixture/backup مستقل توسعه دهد. این کار نیازمند Task اجرایی و مجوز مستقل است.
- هیچ recovery یا migration روی دیتابیس عملیاتی مجاز یا انجام‌شده نیست.

## 10. وضعیت و مرزبندی

- DB-DES-035 صرفاً DESIGN ONLY است.
- هیچ کد، Runner، Migration، ORM، Trigger، schema، history، approval، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد.
- Stage 7، `STAGE7_MASTER_WORKING_PACKET.md`، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ این سند هیچ معیار Workbook acceptance را نمی‌بندد.
- Milestone C و recovery اجرایی همچنان فاقد مجوز پیاده‌سازی‌اند.

## 11. تأیید GitHub

- Creation commit: `d797fca356447d46effd6cc642e011e968183307`.
- Verification metadata commit: `f7fb7dd56d30fd099005330800a0e931e94fc49c`.



---

### Absorbed: DB_DES_036_READ_ONLY_RECOVERY_VERIFIER_AND_SYNTHETIC_FIXTURE_MATRIX.md

# DB-DES-036 — قرارداد Verifier فقط‌خواندنی و ماتریس Fixtureهای مصنوعی

**Status:** DESIGN ONLY  
**Date:** 2026-12-09  
**Depends on:** DB-DES-034 و DB-DES-035  
**Scope:** اعتبارسنجی artifactهای Recovery و مقایسهٔ read-only یک SQLite snapshot با Manifest؛ فقط روی fixture یا backup مستقل و مجاز.  
**Out of scope:** پیاده‌سازی Verifier یا Recovery Runner، Migration، approval/signature service، اجرای Recovery، اتصال به دیتابیس عملیاتی و تغییر schema یا داده.

---

## 1. هدف و اصل طراحی

DB-DES-034 مرزهای Preflight و Recovery کنترل‌شده را تعیین کرد و DB-DES-035 قالب، serialization، canonicalization و digest artifactها را تعریف کرد. این سند قرارداد آزمون‌پذیر Verifier آینده را مشخص می‌کند تا:

1. artifactها پیش از هر دسترسی به SQLite از نظر envelope، schema، canonical bytes و digest بررسی شوند؛
2. binding بین Manifest، Preflight Report، snapshot و Authorization دقیقاً کنترل شود؛
3. inventory از SQLite فقط‌خواندنی و کامل جمع‌آوری و با Manifest مقایسه شود؛
4. data invariantها، integrity/FK و migration history مستقل از schema fingerprint ارزیابی شوند؛
5. هر وضعیت ناقص، ناشناخته، ناپایدار یا متناقض fail-closed شود؛
6. هیچ مسیر اعتبارسنجی به DDL/DML، تعمیر خودکار، patch کردن history یا تغییر فایل منبع منتهی نشود.

Verifier ابزار تشخیصی/اعتبارسنجی است، نه ابزار ترمیم. نتیجهٔ EXACT_MATCH نیز به‌تنهایی مجوز Recovery نیست.

## 2. مدل اجرا و مرز امنیتی

### 2.1 دو فاز مستقل

**Phase A — Artifact-only validation**

ورودی: Manifest، Preflight Report و در صورت نیاز Authorization. این فاز نباید SQLite را باز کند. ابتدا syntax و duplicate-key، سپس envelope/schema، typeها و enumها، canonicalization و digest، و در پایان referenceها و bindingهای متقاطع بررسی می‌شوند.

**Phase B — Snapshot verification**

ورودی: Manifest معتبر و snapshot/backup مشخص؛ Preflight Report موجود می‌تواند مرجع مقایسه باشد یا Report جدید ساخته شود. این فاز فقط مجاز به بازکردن snapshot در حالت read-only است. اتصال read-write، اجرای SQL ورودی آزاد، تغییر PRAGMA مؤثر بر فایل، ایجاد فایل جانبی کنار منبع و هر DDL/DML ممنوع است.

Phase B نباید برای کامل‌کردن artifact ناقص چیزی حدس بزند یا Manifest/Authorization را تغییر دهد. Report جدید باید ID مستقل داشته باشد.

### 2.2 تضمین عدم تغییر

- ورودی باید backup مستقل و تثبیت‌شده باشد؛ دیتابیس عملیاتی زنده ورودی مجاز نیست.
- از SQLite read-only open/URI استفاده شود؛ در صورت شکست، read-write fallback مطلقاً ممنوع است.
- پیش و پس از inventory، SHA-256 کل snapshot محاسبه و مقایسه شود. تغییر digest، ناتوانی در hash یا ناپایداری منبع نتیجه را BLOCKED می‌کند.
- queryهای داخلی فقط از فهرست ثابت و versioned ابزار انتخاب شوند؛ SQL دلخواه Manifest اجرا نشود.
- در حضور WAL/SHM، snapshot فقط وقتی قابل ارزیابی است که روش backup سازگار با SQLite و وضعیت فایل‌های همراه مستند باشد. کپی خام فایل اصلی بدون تعیین تکلیف WAL/SHM معتبر نیست.
- read-only mode جایگزین اثبات backup سازگار نیست؛ immutable snapshot mode نیز فقط برای backup تثبیت‌شده قابل بررسی است.

### 2.3 نتایج استاندارد

| نتیجه | معنا |
|---|---|
| ARTIFACT_INVALID | artifact از نظر syntax، schema، digest یا binding نامعتبر است |
| BLOCKED | ارزیابی به علت ناپایداری، unreadable بودن منبع یا پیش‌شرط مفقود ممکن نیست |
| INDETERMINATE | شواهد لازم موجود نیست یا تفسیر قطعی ممکن نیست |
| MISMATCH | شواهد قابل ارزیابی با Manifest/Policy تعارض دارند |
| EXPLAINED_VARIANCE | تمام اختلاف‌ها دقیقاً با variance مجاز و bounded در Manifest توضیح داده شده‌اند |
| EXACT_MATCH | تمام کنترل‌ها کامل و بدون variance تأیید شده‌اند |

اولویت نتیجهٔ Phase B: BLOCKED بر INDETERMINATE بر MISMATCH بر EXPLAINED_VARIANCE بر EXACT_MATCH غلبه دارد. ARTIFACT_INVALID در Phase A مانع ورود به Phase B است.

## 3. ترتیب الزامی اعتبارسنجی

### 3.1 Phase A — Artifact validation

1. سقف اندازه و تعداد artifactها کنترل شود؛ عبور از سقف BLOCKED است، نه مجوز parse ناقص.
2. UTF-8 معتبر، نبود BOM و JSON syntax کنترل شود.
3. duplicate key در تمام عمق objectها رد شود؛ انتخاب خاموش مقدار اول/آخر ممنوع است.
4. envelope شامل artifact_type، schema_version، artifact_id، created_at_utc، producer، payload و integrity بررسی شود.
5. artifact_type و schema_version باید دقیقاً در registry پشتیبانی‌شده باشند؛ نسخهٔ ناشناخته یا security-critical field ناشناخته رد شود.
6. typeها، enumها، required/optional fields، محدودیت طول و قالب شناسه‌ها طبق schema همان نسخه کنترل شوند.
7. timestampها باید UTC و در قالب canonical پذیرفته‌شده باشند؛ timezone مبهم یا offset غیرمجاز رد شود.
8. floating-point، NaN/Infinity و مقدار خارج از محدوده رد شوند؛ هر فیلد عددی باید integer domain صریح داشته باشد.
9. canonical bytes طبق RFC 8785/JCS و محدودیت‌های DB-DES-035 بازسازی شوند؛ normalization ضمنی Unicode ممنوع است.
10. digest با domain prefix مختص artifact و حذف بخش self-referential integrity دوباره محاسبه شود.
11. referenceها، نسخه‌ها، digestها و شناسه‌های متقاطع Manifest، Report و Authorization کنترل شوند.
12. تنها پس از عبور کامل Phase A، Phase B مجاز است.

### 3.2 Phase B — Snapshot verification

1. استقلال backup و provenance آن کنترل شود.
2. hash اولیه و هویت snapshot و شواهد WAL/SHM ثبت شود.
3. snapshot در حالت read-only باز شود؛ fallback ممنوع است.
4. environment، نسخهٔ SQLite و قابلیت‌های لازم برای تفسیر inventory ثبت شوند.
5. raw inventory کامل از SQLite catalog و PRAGMAهای فقط‌خواندنی مجاز جمع‌آوری شود.
6. objectهای پشتیبانی‌شده canonicalize و object digest و root fingerprint محاسبه شوند.
7. queryهای ثابت و versioned برای integrity، FK، history و data invariantها اجرا شوند.
8. هر نتیجه با Manifest و policy دقیق آن مقایسه شود.
9. hash نهایی snapshot محاسبه شود؛ عدم برابری با hash اولیه BLOCKED است.
10. Report جدید شامل نتایج خام، limitations، provenance، نسخهٔ Verifier و build digest تولید شود.

### 3.3 قواعد نتیجه‌گیری

- MAX(version)، تعداد migrationها یا آخرین marker به‌تنهایی معیار lineage نیست.
- کل history مرتب‌شده باید با manifest همان lineage تطبیق داده شود.
- schema fingerprint، data invariant، integrity/FK و history چهار دسته شاهد مستقل‌اند.
- object ناشناخته یا غیرقابل canonicalize هرگز بی‌صدا حذف نمی‌شود.
- variance فقط وقتی EXPLAINED_VARIANCE است که object/field، مقدار observed، مقدار expected، دامنهٔ مجاز و علت در Manifest دقیقاً تعریف شده باشند.
- similarity score، درصد تطبیق یا رأی اکثریت برای عبور از mismatch ممنوع است.

## 4. قرارداد SQLite Inventory

### 4.1 Raw inventory الزامی

حداقل موارد زیر باید بدون حذف object ثبت شوند:

- تمام ردیف‌های قابل مشاهده در sqlite_schema شامل table، index، trigger و view با SQL خام؛
- table_xinfo برای هر جدول/view قابل introspection، با ترتیب ستون، type، nullability، default، PK ordinal و hidden/generated status؛
- index_list و index_xinfo، شامل uniqueness، ترتیب key، collation، sort direction، expression و partial predicate؛
- foreign_key_list برای هر جدول، شامل id/seq، parent، from/to، on_update، on_delete و match؛
- triggerهای متصل به جدول و SQL کامل آن‌ها؛
- view definitionها؛
- sqlite_sequence در صورت وجود و محتوای آن؛
- PRAGMA user_version و application_id؛
- وجود/عدم وجود catalog و خطاهای هر مرحلهٔ introspection.

sqlite_autoindex و objectهای داخلی SQLite باید با منشأ مشخص ثبت شوند؛ نباید با objectهای برنامه یکی دانسته یا بدون policy حذف شوند.

### 4.2 Canonical representation

- raw SQL عیناً حفظ شود؛ بازنویسی SQL با regex ساده ممنوع است.
- parsed representation فقط برای constructهایی معتبر است که parser پشتیبانی‌شده بدون ابهام تفسیر کند.
- construct ناشناخته، virtual table/module ناشناخته یا جزئیات غیرقابل introspection باید INDETERMINATE/MISMATCH شود؛ fingerprint ناقص نباید کامل معرفی شود.
- ترتیب ستون‌ها، کلیدها و اجزای معنایی index حفظ شود؛ فقط مجموعهٔ objectها بر اساس (object_type, object_name) مرتب می‌شود.
- canonicalizer دارای ID و نسخهٔ دقیق است؛ تغییر canonicalization نیازمند نسخه و fixtureهای سازگاری است.
- root fingerprint فقط از objectهای canonical و کامل ساخته می‌شود. raw capture و limitations نیز حفظ می‌شوند.

### 4.3 تفکیک Schema و Data

Schema fingerprint محتوای ردیف‌های business table را اثبات نمی‌کند. هر data invariant باید شناسه، نسخه، پارامترهای typed، query implementation ثابت، comparator و expected result داشته باشد. فقط query IDهای داخلی و versioned مجازند. SQL آزاد یا expression دلخواه از Manifest نباید اجرا شود.

## 5. قرارداد Migration History

Verifier باید وجود/عدم وجود جدول history، schema دقیق، تعداد و تمام ردیف‌های مرتب‌شده، duplicate version، gap، ترتیب غیرمنتظره، نام migration ناسازگار، خطای خواندن و evidence prefix را ثبت کند.

قواعد قطعی:

1. Clean lineage فقط با تمام tupleهای exact و manifest معتبر پذیرفته می‌شود.
2. Legacy-v9 بدون evidence معتبر v1–v8 قابل پذیرش یا upgrade نیست؛ marker v9 و continuation prefix را ثابت نمی‌کند.
3. History غایب/خالی همراه schema غیرخالی، adopted baseline خودکار نیست و hard stop می‌شود.
4. history ناقص، mixed، دارای gap، نسخهٔ اضافه یا نام متفاوت mismatch است.
5. تا زمان بازیابی artifact تاریخی واقعی و قابل hash، fixture مثبت legacy-v9 برای prefix v1–v8 ساخته نمی‌شود؛ fixture منفی برای رد prefix opaque/ناقص الزامی است.
6. Verifier هرگز history را درج، حذف، مرتب، rename یا repair نمی‌کند.

## 6. Authorization و استفاده از نتیجه

- Authorization فقط پس از موفقیت کامل Artifact validation و Preflight verification بررسی می‌شود.
- APPROVE_EXACT_SCOPE باید به snapshot ID/hash، Manifest ID/version/hash، Report ID/hash، operation IDs/hash مرتب، postconditions و restore plan bind شده باشد.
- تغییر هر binding، انقضای authorization یا تفاوت scope باعث رد آن می‌شود.
- Authorization نمی‌تواند BLOCKED، INDETERMINATE، MISMATCH یا evidence مفقود را waive کند.
- Verifier فقط اعتبار ساختاری binding را اعلام می‌کند؛ هویت approver یا امضای دیجیتال تنها با زیرساخت مستقل و قابل اعتماد قابل تأیید است. رشتهٔ نام approver احراز هویت نیست.
- حتی Authorization معتبر نیز Recovery را اجرا نمی‌کند؛ اجرا نیازمند ابزار و مجوز مستقل است.

## 7. مدل خطا و رفتار Fail-Closed

| وضعیت | نتیجه | رفتار الزامی |
|---|---|---|
| JSON خراب، duplicate key، UTF-8/BOM نامعتبر | ARTIFACT_INVALID | توقف پیش از SQLite |
| schema/type ناشناخته یا field امنیتی ناشناخته | ARTIFACT_INVALID | توقف پیش از SQLite |
| digest یا cross-reference نامعتبر | ARTIFACT_INVALID | توقف پیش از SQLite |
| snapshot ناپایدار یا hash ابتدا/انتها متفاوت | BLOCKED | بستن اتصال؛ عدم retry خودکار |
| backup/WAL provenance ناکافی | BLOCKED | عدم inventory قطعی |
| SQLite unreadable یا permission denied | BLOCKED | بدون read-write fallback |
| canonicalization ناقص یا construct ناشناخته | INDETERMINATE | عدم صدور EXACT_MATCH |
| object/FK/history ناسازگار | MISMATCH | عدم repair یا حذف |
| invariant ناموجود/غیرقابل اجرا | INDETERMINATE | عدم فرض قبولی |
| variance دقیقاً allowlist شده | EXPLAINED_VARIANCE | ثبت مقدار خام و قاعده |
| همهٔ کنترل‌ها کامل و بدون اختلاف | EXACT_MATCH | فقط نتیجهٔ تطبیق؛ نه مجوز اجرا |

هر خطا باید مرحله، check ID، نوع خطا، evidence قابل ثبت و limitation را گزارش کند. secret، credential و دادهٔ business غیرضروری نباید در log درج شوند.

## 8. ماتریس Fixtureهای Synthetic

تمام fixtureها باید در مسیر موقت ایزوله و با دادهٔ کاملاً مصنوعی ساخته شوند. هیچ fixtureای نباید از DB عملیاتی، backup واقعی کاربر یا فایل موجود پروژه کپی شود. هر تست فایل مستقل داشته باشد.

### 8.1 Artifact و Serialization

| ID | سناریو | انتظار |
|---|---|---|
| V01 | Manifest معتبر و digest صحیح | قبول Phase A |
| V02 | Report معتبر و bind‌شده به Manifest | قبول Phase A |
| V03 | Authorization با تمام bindingهای exact | اعتبار ساختاری؛ بدون action |
| V04 | duplicate key در عمق تو‌در‌تو | ARTIFACT_INVALID |
| V05 | UTF-8 نامعتبر یا BOM | ARTIFACT_INVALID |
| V06 | floating-point، NaN یا Infinity | ARTIFACT_INVALID |
| V07 | schema version یا artifact type ناشناخته | ARTIFACT_INVALID |
| V08 | security-critical field ناشناخته | ARTIFACT_INVALID |
| V09 | تغییر payload بدون به‌روزرسانی digest | ARTIFACT_INVALID |
| V10 | domain prefix اشتباه در digest | ARTIFACT_INVALID |
| V11 | Report با Manifest ID درست ولی digest قدیمی | ARTIFACT_INVALID |
| V12 | Authorization متصل به snapshot/Report/operation دیگر | رد Authorization |
| V13 | timestamp غیر UTC یا مبهم | ARTIFACT_INVALID |
| V14 | ترتیب غیرcanonical آرایهٔ set-like | رد یا canonical mismatch طبق schema |

### 8.2 Snapshot و Read-only

| ID | سناریو | انتظار |
|---|---|---|
| V15 | SQLite synthetic سالم و backup identity معتبر | Phase B قابل اجرا |
| V16 | تغییر فایل بین hash ابتدا و انتها | BLOCKED |
| V17 | فایل غیر SQLite یا خراب | BLOCKED |
| V18 | read-only open ناموفق | BLOCKED؛ بدون fallback |
| V19 | WAL/SHM تعیین‌تکلیف‌نشده | BLOCKED |
| V20 | hash و byte length قبل/بعد برابر | invariant عدم mutation پاس |
| V21 | نام object یا metadata حاوی SQL تزریقی | فقط داده؛ هیچ SQL ورودی اجرا نشود |
| V22 | symlink/locator تغییرپذیر یا snapshot identity مبهم | BLOCKED تا تثبیت هویت |

### 8.3 Schema Inventory و Fingerprint

| ID | سناریو | انتظار |
|---|---|---|
| V23 | schema synthetic دقیقاً مطابق Manifest | inventory exact |
| V24 | ستون اضافه/مفقود یا ترتیب ستون متفاوت | MISMATCH |
| V25 | type/nullability/default/PK ordinal متفاوت | MISMATCH |
| V26 | uniqueness/order/collation متفاوت در index | MISMATCH |
| V27 | partial index یا expression index متفاوت | MISMATCH |
| V28 | trigger اضافه/مفقود یا SQL متفاوت | MISMATCH |
| V29 | view اضافه/مفقود یا definition متفاوت | MISMATCH |
| V30 | FK parent/column/action متفاوت | MISMATCH |
| V31 | CHECK یا generated expression ناشناخته | INDETERMINATE |
| V32 | object ناشناخته خارج از allowlist | MISMATCH |
| V33 | object مجاز با variance دقیق bounded | EXPLAINED_VARIANCE |
| V34 | sqlite_sequence متفاوت با policy | MISMATCH یا EXPLAINED_VARIANCE طبق policy |
| V35 | canonicalizer قادر به parse کامل SQL نیست | INDETERMINATE |
| V36 | ترتیب enumeration objectها عوض شود، معنا ثابت باشد | root fingerprint پس از sort ثابت |
| V37 | ترتیب ستون‌ها یا index keyها عوض شود | fingerprint متفاوت |

### 8.4 Data، Integrity و History

| ID | سناریو | انتظار |
|---|---|---|
| V38 | تمام data invariantهای synthetic پاس شوند | data checks pass |
| V39 | invariant شکست بخورد | MISMATCH |
| V40 | invariant ناشناخته/غیرقابل اجرا | INDETERMINATE |
| V41 | integrity_check یا FK check شکست بخورد | MISMATCH |
| V42 | clean history کامل و مطابق Manifest | history exact |
| V43 | gap، duplicate یا نام migration متفاوت | MISMATCH |
| V44 | history غایب/خالی با schema غیرخالی | hard stop؛ عدم adoption |
| V45 | legacy-v9 بدون prefix evidence v1–v8 | رد پذیرش؛ INDETERMINATE/BLOCKED |
| V46 | history مختلط clean و legacy-v9 | MISMATCH |
| V47 | migration version اضافه پس از آخرین مورد Manifest | MISMATCH |
| V48 | schema history متفاوت یا خواندن ناقص | MISMATCH یا BLOCKED طبق علت |
| V49 | schema exact ولی data invariant ناموفق | MISMATCH |
| V50 | schema/data pass ولی snapshot hash ناپایدار | BLOCKED |

### 8.5 Authorization و Report

| ID | سناریو | انتظار |
|---|---|---|
| V51 | authorization منقضی | رد Authorization |
| V52 | scope approval متفاوت از operation set | رد Authorization |
| V53 | Report ناقص یا cross-hash نادرست | ARTIFACT_INVALID |
| V54 | mismatch فنی همراه approval معتبر | همچنان رد؛ waiver ممنوع |
| V55 | limitation حل‌نشده | INDETERMINATE یا BLOCKED |
| V56 | exact match بدون Authorization | گزارش exact؛ بدون Recovery action |
| V57 | exact match با Authorization معتبر | گزارش authorization-valid؛ بدون Recovery action |
| V58 | failure هنگام تولید Report | snapshot دست‌نخورده؛ بدون mutation |

## 9. حداقل معیارهای پذیرش پیاده‌سازی آینده

1. Artifact-only validation بدون بازکردن SQLite قابل اجرا باشد.
2. duplicate key، digest، canonicalization و cross-reference هر سه artifact type آزموده شوند.
3. schema/field امنیتی ناشناخته permissive پذیرفته نشود.
4. تمام SQLite readها از مسیر read-only و queryهای ثابت انجام شوند؛ fallback وجود نداشته باشد.
5. raw و canonical inventory هر دو قابل بازبینی و به snapshot hash متصل باشند.
6. ستون، index، trigger، view، FK، CHECK و history در fixtureهای مثبت و منفی پوشش داده شوند.
7. schema، data invariant، integrity/FK و history مستقل ارزیابی شوند.
8. legacy-v9 فاقد evidence v1–v8 و adopted baseline fail-closed بمانند.
9. V01–V58 به تست مستقل یا تست پارامتری قابل trace تبدیل شوند؛ موارد negative-only صریح مشخص شوند.
10. hash و byte length snapshot قبل/بعد برابر باشند و هیچ فایل جانبی/تغییر ناخواسته ایجاد نشود.
11. در هیچ مسیر موفق یا خطا DDL/DML، migration، repair، history patch یا Recovery action رخ ندهد.
12. Report نسخهٔ Verifier، build digest، limitationها و نتیجهٔ هر check را ثبت کند.
13. تست‌ها فقط روی fixture موقت اجرا شوند؛ این معیارها مجوز اجرای ابزار روی DB عملیاتی نیستند.

## 10. Milestoneها و مرز مجوز

| Milestone | دامنه | پیش‌نیاز | وضعیت |
|---|---|---|---|
| A | Artifact schema/canonicalization validator و V01–V14 | DB-DES-035 | طراحی‌شده؛ پیاده‌سازی‌نشده |
| B | Read-only SQLite inventory و V15–V37 | A | طراحی‌شده؛ پیاده‌سازی‌نشده |
| C | Data/integrity/history checks و V38–V50 | B و evidence معتبر lineage | طراحی‌شده؛ پیاده‌سازی‌نشده |
| D | Authorization binding و V51–V58 | A تا C و تصمیم مستقل identity/signature | طراحی‌شده؛ پیاده‌سازی‌نشده |
| E | Recovery runner و اجرای عملیات مجاز | قرارداد و مجوز مستقل، backup/restore اثبات‌شده | خارج از دامنه |

این سند فقط طراحی Milestoneهای A تا D را تثبیت می‌کند. شروع هر پیاده‌سازی نیازمند Task اجرایی و مجوز مستقل است. Milestone E از قبولی Verifier نتیجه نمی‌شود و نیازمند تصمیم جداگانه است.

## 11. وابستگی‌ها و موارد حل‌نشده

- DB-DES-032/033 مرجع lineage و source-control evidence باقی می‌مانند. بازیابی artifact واقعی prefix legacy-v9 v1–v8 همچنان باز است.
- canonicalizer کامل برای تمام extensionها و constructهای SQLite ادعا نمی‌شود؛ دامنهٔ پشتیبانی باید versioned و صریح باشد.
- روش امن تشخیص snapshot immutable و backup همراه WAL/SHM باید در پیاده‌سازی با fixture و مستندات SQLite اثبات شود.
- سقف اندازهٔ artifact، تعداد objectها، timeout و resource limits باید در configuration نسخه‌دار تعیین شوند.
- هویت approver و امضای دیجیتال به زیرساخت واقعی و تصمیم مستقل نیاز دارد.
- این سند Manifest معتبر CLEAN یا LEGACY_V9 ایجاد نمی‌کند؛ وجود قرارداد Verifier به معنی وجود baseline قابل اعتماد نیست.

## 12. وضعیت و مرزبندی

- DB-DES-036 صرفاً DESIGN ONLY است.
- هیچ کد، JSON Schema اجرایی، Verifier، Recovery Runner، Migration، ORM، Trigger، schema، history، approval، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد و هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، STAGE7_MASTER_WORKING_PACKET.md، reply.md و zErrors.md دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ این سند هیچ معیار Workbook acceptance را نمی‌بندد.
- Milestone E و هر Recovery اجرایی همچنان فاقد مجوز پیاده‌سازی‌اند.

## 13. تأیید GitHub

- Creation commit: d837ed7ae5d82a8b9db28654699b287185bd6b0d.


## 14. Amendment 1 — SQLite compatibility constraints (2026-12-09)

This section incorporates DB-DES-037 as normative design constraints for any future Milestone A–D implementation. Where an earlier generic statement could be read more permissively, this amendment controls.

### 14.1 Snapshot and WAL contract

- Phase B MUST consume a separately identified, stable snapshot; a live application database is not an eligible input.
- A plain copy of the main database file MUST NOT be treated as a consistent backup when WAL may contain committed state. Snapshot provenance must identify the SQLite-consistent backup method or the exact coordinated main/WAL/SHM artifact set.
- mode=ro is not proof that opening the database cannot create or alter sidecar files. The verifier environment must prevent writes beside the source artifact and report any sidecar or metadata change as BLOCKED.
- immutable=1 is permitted only when independent evidence establishes that the snapshot is stable and cannot change during verification. It MUST NOT be used as a generic workaround for WAL/read-only failures.
- Before/after hashes remain necessary but do not replace snapshot-consistency evidence.

### 14.2 Capability preflight

- Before inventory, record SQLite runtime version and, when available, source/build identity and relevant compile options.
- A versioned capability profile must probe every required introspection feature. Missing table_xinfo, table_list, index_list, index_xinfo, or required output columns must produce INDETERMINATE/BLOCKED according to the missing requirement; silent fallback to a weaker inventory is prohibited.
- Empty or unrecognized PRAGMA output must not be interpreted as proof that an object or feature is absent.

### 14.3 Index and schema SQL evidence

- Preserve exact sqlite_schema.sql text for indexes and virtual-table declarations as raw evidence.
- index_list and index_xinfo are complementary metadata, not a complete reconstruction of expression-index expressions or partial-index predicates.
- Semantic canonicalization of expression/partial index SQL is allowed only with a complete, explicitly versioned parser for the supported grammar. Otherwise retain raw SQL and return INDETERMINATE for semantic equivalence; regex-based rewriting or guessed normalization is prohibited.
- Preserve key-column order, DESC, collation, expression markers, and key-versus-auxiliary distinction.

### 14.4 Virtual tables and extensions

- Inventory virtual-table declarations, module names, associated shadow-table classification, and raw creation SQL separately from ordinary tables.
- Do not load extensions or invoke unknown virtual-table modules to complete inventory.
- Without an explicitly supported module and safe-read contract, do not query virtual-table contents and do not issue EXACT_MATCH. Catalog capture may continue, with the limitation recorded as INDETERMINATE/BLOCKED.

### 14.5 Fixed PRAGMA/query allowlist

- The verifier must use a fixed, versioned allowlist of catalog queries and introspection PRAGMAs. Manifest-supplied SQL is never executable.
- PRAGMA assignment forms and state-changing operations (including journal-mode setters, WAL checkpoint, optimize, and vacuum operations) are forbidden.
- foreign_key_check and integrity_check remain distinct checks with explicit expected-result parsing; silence or successful statement execution alone is not evidence of success.

### 14.6 Required synthetic regression cases

Extend the future fixture/test plan to cover independently: (a) WAL snapshot with a coordinated sidecar set; (b) source directory where sidecar creation is prevented; (c) mutable snapshot incorrectly presented as immutable; (d) runtime lacking a required introspection capability; (e) expression index and partial index whose SQL predicates differ; (f) unknown virtual-table module and its shadow tables; (g) unknown/state-changing PRAGMA rejection; and (h) source hash/metadata stability failure.

These cases refine the existing V01–V58 matrix; they do not authorize access to a project database or implementation of Milestone E.

### 14.7 Authorization boundary

This amendment remains DESIGN ONLY. Implementation of Milestones A–D still requires a separately registered and authorized implementation task limited to disposable synthetic fixtures. Milestone E and all operational recovery remain out of scope and require separate explicit authorization.



---

### Absorbed: DB_DES_037_SQLITE_READ_ONLY_VERIFIER_COMPATIBILITY_REVIEW.md

# DB-DES-037 — بازبینی سازگاری فنی SQLite برای Read-only Verifier

**Status:** DESIGN REVIEW ONLY  
**Date:** 2026-12-09  
**Depends on:** DB-DES-034، DB-DES-035 و DB-DES-036  
**Scope:** بازبینی قرارداد read-only inventory و snapshot با اتکا به مستندات رسمی SQLite؛ بدون پیاده‌سازی یا دسترسی به دیتابیس پروژه.  
**Out of scope:** کدنویسی Verifier، ساخت fixture، بازکردن هر DB واقعی، Migration، Recovery و تغییر schema/data.

## 1. نتیجهٔ اجرایی

DB-DES-036 از نظر جهت‌گیری fail-closed درست است، اما پیش از تبدیل به قرارداد اجرایی باید پنج نکته را صریح‌تر کند:

1. `mode=ro` به‌تنهایی تضمین عدم ایجاد فایل جانبی در WAL نیست.
2. `immutable=1` یک ادعای قوی دربارهٔ تغییرناپذیری فایل است، نه یک گزینهٔ عمومی برای «read-only امن»؛ استفادهٔ نادرست می‌تواند نتیجهٔ نادرست یا SQLITE_CORRUPT بدهد.
3. `index_xinfo` به‌تنهایی expression و predicate یک partial index را بازسازی نمی‌کند؛ SQL خام `sqlite_schema` باید evidence اصلی این بخش بماند.
4. `table_list`، `table_xinfo` و برخی PRAGMAها به نسخهٔ SQLite وابسته‌اند؛ نبود قابلیت باید صریحاً به INDETERMINATE/BLOCKED منجر شود، نه inventory ناقصِ ظاهراً کامل.
5. virtual table و shadow table باید به‌عنوان یک مجموعهٔ ساختاری ویژه شناسایی شوند؛ صرف فهرست‌کردن نام جدول‌ها برای fingerprint کافی نیست.

هیچ‌یک از این موارد مجوز تغییر دامنهٔ Recovery یا ورود به Milestone E نیست.

## 2. WAL، read-only و snapshot identity

مستند رسمی SQLite می‌گوید از نسخهٔ 3.22.0 به بعد، WAL database در حالت read-only فقط در شرایط مشخص قابل بازشدن است: فایل‌های `-wal` و `-shm` موجود و خواندنی باشند، یا دایرکتوری اجازهٔ ساخت آن‌ها بدهد، یا اتصال با `immutable` باز شود. بنابراین `mode=ro` الزاماً به معنی «هیچ sidecar ساخته نمی‌شود» نیست.

**تصمیم پیشنهادی برای Verifier:**

- ورودی Phase B فقط یک snapshot مستقل و تثبیت‌شده باشد؛ فایل live برنامه ورودی مجاز نیست.
- مسیر ترجیحی، backup سازگار SQLite (مانند SQLite Online Backup API یا artifact معادلِ اثبات‌شده) است؛ کپی فایل اصلی به‌تنهایی در حضور WAL کافی نیست.
- اگر snapshot در WAL mode باقی مانده، Manifest باید دقیقاً تعیین کند که `-wal` و `-shm` جزو snapshot هستند یا backup به‌صورت سازگار materialize شده است. ترکیب فایل‌های متعلق به زمان‌های متفاوت ممنوع است.
- اجرای Verifier باید در محیط/دایرکتوری ایزوله‌ای باشد که امکان نوشتن کنار source را ندارد؛ وجود فایل جانبی تازه، تغییر metadata یا هر تغییر در source باید BLOCKED تلقی شود.
- `immutable=1` فقط وقتی مجاز است که provenance مستقل، تثبیت کامل snapshot و عدم تغییر هم‌زمان را ثابت کند. این گزینه نباید برای دور زدن خطای read-only یا WAL استفاده شود.
- hash ابتدا/انتها همچنان کنترل لازم است، اما جایگزین اثبات سازگاری snapshot و provenance فایل‌های WAL/SHM نیست.

منابع رسمی: SQLite WAL، بخش Read-Only Databases؛ SQLite URI، پارامترهای `mode=ro` و `immutable=1`.

## 3. نسخه و قابلیت‌های introspection

قرارداد باید قبل از جمع‌آوری inventory، نسخهٔ runtime SQLite و قابلیت‌های موردنیاز را ثبت کند. دست‌کم:

| قابلیت | ملاحظهٔ سازگاری | رفتار لازم در نبود قابلیت |
|---|---|---|
| `PRAGMA table_xinfo` | برای hidden/generated columns لازم است؛ جایگزین `table_info` ساده نیست | INDETERMINATE؛ کاهش خاموش به table_info ممنوع |
| `PRAGMA table_list` | از SQLite 3.37.0 در دسترس است؛ نوع‌های table/view/shadow/virtual و STRICT را گزارش می‌کند | اگر قرارداد به آن متکی است، INDETERMINATE |
| `PRAGMA index_list` | partial flag و origin را گزارش می‌کند | خروجی ناقص/ستون غیرمنتظره باید ثبت و طبق capability profile ارزیابی شود |
| `PRAGMA index_xinfo` | key و auxiliary columns، ترتیب، collation و expression marker را گزارش می‌کند | بدون آن، fingerprint کامل index صادر نشود |
| `PRAGMA foreign_key_list` | اجزای FK را گزارش می‌کند؛ enforcement state را به‌تنهایی ثابت نمی‌کند | inventory و وضعیت enforcement جدا ثبت شوند |

**قاعدهٔ نسخه‌بندی:** Verifier باید یک capability profile نسخه‌دار داشته باشد. هر PRAGMA با خروجی خالی یا نبودن ستون مورد انتظار نباید خودکار «بدون object» تفسیر شود. نسخهٔ SQLite، source ID/build fingerprint در صورت دسترس، compile options مرتبط و خروجی خام capability probes در Report ثبت شوند. خروجی PRAGMAها به‌عنوان قرارداد پایدار بین همهٔ نسخه‌ها فرض نشود.

## 4. Indexها: expression و partial

SQLite مستند می‌کند که `index_xinfo` برای expression index مقدار `cid=-2` و نام ستون NULL می‌دهد؛ `index_list` نیز partial بودن index را گزارش می‌کند. این metadata برای تشخیص وجود این ویژگی‌ها مفید است، اما متن expression یا شرط WHERE را کامل بازسازی نمی‌کند.

**الزام اصلاحی:**

- SQL اصلی هر index از `sqlite_schema.sql` حفظ شود.
- `index_list` و `index_xinfo` فقط metadata مکمل باشند.
- برای expression/partial index، canonicalizer فقط وقتی مجاز به fingerprint معنایی است که parser دقیق و versioned تمام expression/predicate را parse کند؛ در غیر این صورت raw SQL نگهداری و نتیجه INDETERMINATE باشد.
- regex normalization، حذف پرانتز/فاصله بدون parser، یا حدس معادل‌بودن expressionها ممنوع است.
- ترتیب key columns، DESC، collation و key-vs-auxiliary بودن حفظ شود.

## 5. Virtual tables و shadow tables

Virtual tableها با moduleهای ثبت‌شده در connection کار می‌کنند و عملیات SQL روی آن‌ها می‌تواند callbackهای module را اجرا کند. Shadow tables نیز ممکن است به پیاده‌سازی module وابسته باشند. در نتیجه، حتی query ظاهراً read-only روی virtual table ناشناخته نباید بدون ارزیابی module و اثرات جانبی مجاز فرض شود.

**سیاست محافظه‌کارانه:**

- وجود `CREATE VIRTUAL TABLE` در `sqlite_schema` باید به‌عنوان capability/extension dependency مستقل ثبت شود.
- نام module و SQL کامل virtual table ثبت شود؛ module ناشناخته یا loadable extension غیرقابل اثبات باعث INDETERMINATE/BLOCKED شود.
- `table_list` اگر در دسترس است، نوع `virtual` و `shadow` را ثبت کند؛ shadow tableها نباید به‌عنوان جدول business عادی fingerprint شوند.
- هیچ extension/module جدیدی برای «کامل کردن inventory» بارگذاری نشود.
- تا وقتی safe-read contract یک module مشخص تعریف نشده، هیچ query داده‌ای روی virtual table اجرا نشود؛ catalog capture خام به‌تنهایی می‌تواند ادامه یابد، اما EXACT_MATCH ممنوع است.

## 6. PRAGMA و مرز read-only

مستند SQLite تصریح می‌کند PRAGMAها extension اختصاصی SQLite هستند، برخی PRAGMAها side effect دارند و PRAGMA ناشناخته ممکن است بدون خطا نادیده گرفته شود. پس عبارت کلی «فقط PRAGMAهای read-only» کافی نیست.

- فهرست دقیق PRAGMAهای مجاز باید در کد Verifier ثابت و versioned باشد.
- نام PRAGMA و خروجی مورد انتظار باید از قبل شناخته شده باشد؛ موفقیت بی‌خطا به‌تنهایی اثبات اجرای PRAGMA موردنظر نیست.
- هیچ PRAGMA با assignment، هیچ `journal_mode` setter، `wal_checkpoint`، `optimize`، `incremental_vacuum` یا تغییر تنظیم connection/database در inventory مجاز نیست.
- فقط queryهای catalog/PRAGMAهای introspection صریحاً allowlist‌شده اجرا شوند.
- `foreign_key_check` و `integrity_check` به‌عنوان checks مجزا ثبت شوند؛ نبود خطا یا نبود ردیف باید طبق خروجی/نسخهٔ مورد انتظار تفسیر شود، نه از روی سکوت.

## 7. تغییرات پیشنهادی مشخص برای DB-DES-036

| بخش DB-DES-036 | تکمیل لازم |
|---|---|
| §2.2 | افزودن محدودیت WAL/SHM و خطر sidecar در mode=ro؛ تعریف immutable به‌عنوان حالت مشروط |
| §3.2 | افزودن capability preflight پیش از inventory؛ ثبت SQLite version/source/build |
| §4.1 | الزام SQL خام index/virtual table و ثبت table_list در صورت پشتیبانی |
| §4.2 | جلوگیری از canonical fingerprint برای expression/partial/virtual constructs بدون parser/module پشتیبانی‌شده |
| §4.3 | تعریف allowlist ثابت PRAGMA/query و رد unknown PRAGMA به‌عنوان قابلیت اثبات‌نشده |
| §8 | افزودن fixtureهای مستقل برای WAL sidecar، immutable روی منبع تغییرپذیر، SQLite قدیمی فاقد table_list، expression/partial index با predicate متفاوت، virtual table ناشناخته و shadow table |

این موارد باید در نسخهٔ بعدی قرارداد/fixture matrix لحاظ شوند؛ این بازبینی به‌تنهایی DB-DES-036 را تغییر نمی‌دهد.

## 8. مواردی که همچنان حل‌نشده می‌مانند

- روش استاندارد و قابل‌ممیزی ساخت snapshot برای فایل DB برنامه در Windows و در حضور WAL/SHM هنوز باید به یک پروتکل اجرایی مشخص تبدیل شود.
- محدودهٔ دقیق پشتیبانی SQLite runtime باید در policy پروژه تعیین شود؛ مستندات این بازبینی minimum version عمومی برای کل Verifier تعیین نمی‌کنند.
- parser قابل‌اعتماد برای تمام grammarهای SQLite یا همهٔ extensionها مفروض نیست؛ در نبود parser، fail-closed همان رفتار درست است.
- این سند هیچ ادعایی دربارهٔ وضعیت واقعی فایل عملیاتی `tehran_stock.db` ندارد؛ آن فایل باز یا بررسی نشده است.

## 9. مرزبندی و شواهد

- این سند فقط بازبینی طراحی مبتنی بر مستندات رسمی SQLite است.
- هیچ کد، تست، fixture، JSON Schema، Runner، Migration، ORM، Trigger، schema، history، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد؛ هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است. هیچ معیار Workbook acceptance با این سند بسته نمی‌شود.
- Milestone A تا D و هر Recovery اجرایی همچنان نیازمند مجوز مستقل‌اند؛ Milestone E خارج از دامنه باقی می‌ماند.

## منابع رسمی

- SQLite Write-Ahead Logging: https://www.sqlite.org/wal.html
- SQLite URI Parameters: https://www.sqlite.org/uri.html
- SQLite PRAGMA documentation: https://www.sqlite.org/pragma.html
- SQLite Virtual Table Mechanism: https://www.sqlite.org/vtab.html
- SQLite Partial Indexes: https://www.sqlite.org/partialindex.html



## Absorbed source report — DB-MIG-001 forward migration plan

The complete historical migration/data-compatibility plan is consolidated verbatim. Its version snapshots and candidate recommendations are historical; current lineage heads, installed-database evidence and forward-upgrade holds are governed by the latest Master Packet/W4 reconciliations.

---

### Absorbed: DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md

# DB-MIG-001 â€” Forward Migration and Data Compatibility Plan

**Date:** 2026-12-02  
**Status:** PLAN COMPLETE; DB-MIG-001 remains PARTIAL pending target-specific read-only evidence, external-consumer inventory, and owner acceptance. Historical-v9 continuation is implemented in source and owner evidence records a restored v13 target.
**Scope:** Safe rollout sequencing and data compatibility for the current SQLite migration chain and the canonical financial/share-history transition.  
**Mode:** Repository/document review only. No database was opened, changed, backed up, or migrated; no tests were run.

## 1. Decision and immediate stop condition

This plan does not authorize running MigrationRunner.upgrade() against any owner or production database. Current source supports a clean-install path through v12 and a separate historical-v9 continuation through v13. Owner evidence records the restored historical-v9 database at v13; this review did not reopen it. The application database URL is relative (sqlite:///./tehran_stock.db), so the target file still depends on process working directory and must be proven before any future database operation.

The safe next action is a read-only owner inventory through the exact application connection and launch context. Until it identifies the target file and reconciles its full migration ledger and schema with an exact source revision, do not run `init_db.py`, `migrate_db.py`, cleanup scripts, or the migration runner; do not change a ledger row to make it match this checkout.

### PROMPT 4 source reconciliation â€” 2026-12-03

Source and migration tests were reviewed without executing them or opening a database. The two paths remain distinct: clean initialization registers versions 1â€“12, while the historical v9 lineage keeps its legacy v9 name and continues through lineage-specific versions 10â€“13. Current tests assert the clean path ends at 12 and exercise historical-v9 prerequisites and continuation. The migration plan's source evidence, prerequisite gates, migration-created partial indexes, rebuild/preflight behavior, trigger inventory and version-aware model expectations are the implementation record for Task 011. No migration was run as part of this review.

Task 011 / DB-MIG-001 remains **PARTIAL**. Completing a source plan does not establish the exact target lineage, deployment-side consumers, or owner acceptance. No task/dashboard status is promoted.

## 2. Evidence labels and reconciliation

| Label | Repository evidence or report | Use in this plan |
|---|---|---|
| **Current source fact** | src/migrations/runner.py registers clean-install versions 1-12 and a separate historical-v9 continuation at versions 10-13. It validates recorded names against the selected lineage and refuses conflicts. | Describes source only; it does not establish current target state. |
| **Historical source snapshot** | DB-AUD-009 inspected an earlier runner containing versions 1â€“8 and found no Alembic setup. | Its compatibility findings remain useful; its migration count is superseded by current source. Do not introduce Alembic as a parallel system. |
| **Owner-reported runtime evidence** | DB-AUD-010 records SQLite 3.45.3, ledger versions 1â€“9 with v9 `codal_excel_source_metadata`, two reports with `CODAL_XLSX_TEMP_TEST`, and 505 populated raw-fact rows with `source_sheet` and `source_column_header`. | Historical, owner-supplied and not independently tied to the current application file. Recheck read-only; do not infer present state or promote the test report type. |
| **Current design/implementation evidence** | DB-DES-009/010 remain proposals/contracts with unresolved decisions. DB-IMPL-001/002/003 and current ORM/runner describe implemented `canonical_*` tables, the fail-closed read bridge, and share history. | These are not automatically interchangeable: DB-DES-009's proposed names/shape (including `financial_facts`) differ from the implemented `canonical_financial_facts` family. Owner/design reconciliation is a gate before any further physical migration. |

DB-AUD-010 also documents that the application resolves the relative SQLite URL from its process CWD, whereas audit/cleanup scripts used the repository root path. `PRAGMA database_list` from the real application connection and `Path.resolve()` in that same launch context are required to prove target identity. A reported SQLite version alone does not prove that the audit examined the application database. This older observation does not override the now-supported historical-v9 recovery path; see the 2026-12-02 source reconciliation at the end of this plan.

## 3. Forward-only sequence

No new schema migration is proposed for immediate execution. Steps 0-3 remain safety gates. The clean-install path is versions 1-12; historical-v9 continuation is versions 10-13 under distinct names. Future changes must be numbered after the verified target maximum.

### Step 0 â€” Freeze and identify the target (owner, read-only)

1. Record the exact application commit/build, launcher/working directory, resolved database path, file size/mtime, SQLite version, journal mode, and `PRAGMA database_list` from the same connection the application uses. Stop if the expected file does not exist; never let SQLite silently create an empty candidate.
2. Export, read-only, `schema_migrations` ordered by version; `sqlite_master` table/index/trigger/view definitions; `PRAGMA table_info`, `foreign_key_list`, and `index_list`; `PRAGMA foreign_key_check`; and `PRAGMA integrity_check`. Record exact output and a database-file fingerprint.
3. Record row counts and relevant duplicate/null/orphan summaries for every retained table, especially the data classes in Â§4. Recheck the reported v9 metadata columns and report-type values without treating the 2026-11-18 observations as current facts.
4. Compare that inventory to the exact deployment source revision, not just this checkout. Do not write to the database in this step.

**Gate:** if target path, schema, migration lineage, or source revision is ambiguous, stop. Owner resolves it before any migration plan is applied.

### Step 1 â€” Create and prove a restorable backup (owner, before any write)

1. Quiesce application writers and record the backup point. For SQLite, make a consistent backup using SQLite's backup API or a documented checkpoint-and-copy procedure that accounts for WAL/SHM files; do not assume copying only the main file is consistent while writers are active.
2. Store the backup outside the migration workspace with access controls and retention metadata. Record source path, timestamp, size, hash, SQLite version, and schema ledger.
3. Open a separate copy read-only and verify `integrity_check`, `foreign_key_check`, key row counts, and that it restores/opens as expected. Preserve an untouched pre-migration copy.

**Gate:** no verified restore means no migration. A backup is a recovery point, not approval to discard source rows or provenance.

### Step 2 - Reconcile historical version 9 before touching later versions

The clean-install runner uses canonical_jalali_excel_writer at v9; the supported historical lineage preserves codal_excel_source_metadata at v9 and uses a separate v10-v13 continuation.

- If the database has the supported historical v9 name, use the explicit legacy-v9 continuation only after all v10 prerequisites have been verified; incomplete schemas fail closed. Do not relabel, delete, or recreate the v9 ledger entry; do not run cleanup_incomplete_migration_9.py --apply. Unknown v9 names or incompatible v10+ history remain hard stops.
- If the exact v9 source cannot be recovered, preserve all observed objects and values, including `source_sheet`/`source_column_header`; mapping 505 non-null rows in the earlier report does not prove those columns are redundant.
- Only when the target ledger and schema are proven to match one supported lineage may that corresponding path proceed.

**Gate:** the owner approves a written reconciliation and target-specific plan. No inferred equivalence between migration names is acceptable.

### Step 3 â€” Apply or verify the existing chain, in order

Run only on a restored staging copy first. Confirm each completed version and its expected objects before proceeding. The runner inserts each ledger row after the migration function returns; migration functions can contain multiple transactions, so a process interruption can leave partial schema changes with no ledger row. If schema objects exist without the matching ledger record, stop and reconcile; do not blindly rerun or drop them.

| Version | Current runner name | Dependencies and material effects | Data compatibility / gate |
|---:|---|---|---|
| 1 | `baseline_schema` | Base tables from current metadata, excluding the canonical tables reserved for v9/v11. | For an existing non-empty database without a ledger, runner records `legacy_baseline` as v1; this is not proof that every current ORM constraint exists. Inventory before accepting it. |
| 2 | `mapping_and_derived_schema` | Adds mapping/derived tables; adds columns to `financial_metrics` and `normalized_financial_facts`. | Additive, but compare definitions and backfilled defaults. Preserve raw/normalized rows. |
| 3 | `normalized_fact_multi_source_provenance` | Creates `normalized_financial_fact_inputs`, FK-linked to normalized/raw/mapping records. | Preserve existing provenance and verify no orphan references. |
| 4 | `one_current_report_version` | Preflights multiple current versions; creates partial unique index on `report_versions(report_id)` for current rows. | Stop on duplicates; owner must classify/fix explicitly, retaining all report versions. |
| 5 | `market_daily_jalali_components` | Adds nullable Jalali year/month/day to `market_daily`. | No Gregorian-to-Jalali inference is permitted. Existing NULLs remain NULL until approved source evidence supports an update. |
| 6 | `fx_rates_jalali_components` | Adds nullable Jalali year/month/day to `fx_rates`. | Same no-inference rule; preserve the original `rate_date` and all rows. |
| 7 | `forecast_version_repository` | Creates `forecast_versions` and `forecast_input_refs`. | Inventory contents even if these tables are expected empty; retain/export records before v8. |
| 8 | `remove_forecast_output_persistence` | Drops `forecast_input_refs` and `forecast_versions`. | Destructive. Do not apply where either table has rows until an owner-approved preservation/retention destination and verified export/archive are established. Once dropped, forward-only rollback requires restoring a backup or a separately designed recovery migration; recreating empty tables is not data recovery. |
| 9 | `canonical_jalali_excel_writer` | After v1â€“8: checks duplicate company ticker/CODAL symbols; creates canonical approvals, identity/report/version, fiscal calendar, ingestion audit, Jalali periods, dimensions, facts and provenance tables. | Stop on duplicate symbols. Additive with respect to legacy facts. Do not backfill legacy rows or remove `source_sheet`/`source_column_header`; preserve all existing schema objects. Require exact v9 name/source reconciliation above. |
| 10 | `market_fx_approval_scope_schema` | Requires SQLite and completed v9 tables; checks duplicate/partial Jalali Market/FX identities; rebuilds FX tables to extend `rate_type`; adds approval `scope_json`, fact-provenance `source_token`, partial unique indexes and completeness triggers. | Stop on duplicates/partial identities or unexpected FK references. Compare all original FX table DDL, indexes and triggers before/after the rebuild; preserve rows exactly and verify all schema objects, not only values. Do not auto-populate Jalali keys from Gregorian dates. |
| 11 | `canonical_share_history` | Creates company software-use lifecycle and append-only share observations; adds immutability, effective-start, correction-lineage, update/delete guards. FKs depend on `companies` and self-reference. | Additive and separate from legacy `share_count_history`/`corporate_actions`; do not import or merge those histories. Review `ON DELETE CASCADE` implications and prohibit company hard-delete while retained share history exists unless the owner approves an archival policy. |
| 12 | valid_jalali_and_derived_input_guards | Requires v11 tables; checks duplicate derived-input sources, complete/valid Jalali tuples and ordered canonical periods; adds two branch-specific partial unique indexes and direct-SQL validity/order triggers. | Preflight rejects conflicts and invalid dates before DDL; no rows are rewritten. |

Clean installs proceed from v9 through v12. Historical-v9 databases preserve v9 codal_excel_source_metadata and continue with lineage-specific v10-v13 names; each sequence applies the corresponding canonical writer, Market/FX scope, share-history and Jalali/derived-input guards. Each path requires matching ledger names and schema prerequisites. Matching version/name alone does not prove matching DDL.

### Step 4 - Reconcile any future canonical physical-design changes after the current migration chains

DB-DES-009 proposes a distinct physical layout (for example `report_types`, redesigned Jalali `financial_periods`, dimension catalogs/set-members and `financial_facts`); current DB-IMPL-001 instead implements the `canonical_*` family and Migration 9/10. DB-DES-010 remains a proposed Stage 5 query contract, while DB-IMPL-002/003 implement opt-in reads against current canonical tables and preserve the legacy branch. Before authoring another migration, the owner and design authority must issue one reconciled physical contract mapping each proposed entity/field/constraint to the implemented schema and explicitly decide which proposal is superseded, extended, or still required.

After approval, future migrations must be additive and versioned after the verified current maximum (12 on the clean-install path or 13 on the historical-v9 path; owner evidence records historical v13, but this review did not verify a target DB). In dependency order: catalogs/identity and immutable ReportVersion metadata; period semantics and dimension identities; fact tables and value checks; provenance; then approved consumers/feature flags. Make new columns nullable or tables additive during coexistence; populate/backfill only by deterministic, auditable, owner-approved mapping; validate before tightening constraints. If a table rebuild is unavoidable in SQLite, use a dedicated reviewed migration that copies every row and preserves/recreates all indexes, triggers, views, and inbound FKs; preflight reserved names and dependent objects. Do not dual-write or silently union old/new facts. Do not convert Stage 5/6 consumers until parity and owner acceptance under DB-DES-010/DB-IMPL-002 are complete.

## 4. Retention and compatibility matrix

| Data/object family | Plan disposition | Compatibility rule |
|---|---|---|
| `companies`, `industries` | Retain as identity roots. | Preserve PKs, unique company identifiers, and inbound FKs. Do not merge company rows without an owner identity map. Canonical share lifecycle currently cascades on company delete, so operational hard deletion must be blocked or explicitly governed. |
| `reports`, `report_versions` | Retain all report/version history; extend only through reviewed additive changes. | Preserve report IDs, version IDs, publication times, current/restatement flags, `supersedes_version_id`, and partial current-version index. Do not rewrite historical report type or assign a template/standard/revision key by guess. Current `reports.report_type` is free text; earlier reported `CODAL_XLSX_TEMP_TEST` requires classification. |
| Legacy `financial_periods` and facts | Retain schema and rows during transition; do not reinterpret Gregorian dates. | `FinancialPeriod` currently uses Gregorian `Date` columns; DB-DES-009 proposes canonical Jalali periods. Do not overwrite/convert dates without a proven source mapping and owner approval. Preserve period and fact PKs/FKs. |
| `raw_financial_facts`, `normalized_financial_facts`, normalized provenance, mapping and derived facts | Retain, including every row, column, FK and provenance locator. Deprecated for new canonical Excel writes only after that boundary is approved; not retirement-authorized. | No automatic backfill into canonical tables and no dual-write. The prior audit reported 505 raw rows with both `source_sheet` and `source_column_header` populated; verify current target. Preserve auditability and legacy readers until separately migrated. |
| Current `canonical_*` financial tables | Retain and migrate only via their exact approved chain. | Preserve report/revision identity, integer values and value-state distinctions (`REPORTED_VALUE`, `REPORTED_NULL`, `ZERO_FALLBACK`), Jalali period identity, dimensions, approval references and provenance. Never replace a missing or reported NULL with zero. No bulk normalization absent a reviewed mapping. |
| Ingestion runs/audits and provenance | Retain as operational/audit records. | Keep run outcomes and source/approval/version references. Do not cascade-delete or flatten provenance as a cleanup shortcut. Validate FK integrity and source identities after any rebuild. |
| `market_daily`, `fx_rates`, `fx_conversion_rules` | Retain rows; preserve Gregorian and nullable Jalali identities and existing uniqueness. Apply v10 only under its preflight. | Do not derive Jalali values from Gregorian dates without approved evidence. Preserve rate type, approvals, source tokens, exact values and conversion rules. Check duplicates before partial unique indexes. |
| Legacy `share_count_history`, `corporate_actions` | Retain untouched for legacy consumers. | Do not copy to canonical manual observations or merge semantics. Canonical mode never falls back to these tables. |
| `company_software_lifecycle`, `canonical_share_observations` | Retain as separate append-only operational history after v11. | Preserve all observations, microsecond UTC recording instants and explicit supersession lineage. No backfill before software-start date; no weighted-average persistence. Confirm company-delete behavior before rollout. |
| `forecast_versions`, `forecast_input_refs` | v8 deprecates/drops persistence; migration is potentially data-destructive. | Count and export before v8, retain an owner-approved archive if populated, verify consumers do not require these rows, and get explicit retention decision. Runtime forecasts remain read-only/in-memory under current contract. |
| Unknown/user-created indexes, triggers, views, tables | Preserve until inventoried and mapped. | Never assume ORM metadata describes the entire SQLite schema. In particular compare every dependent object around v10 FX table rebuild. |

## 5. Foreign keys, indexes, and constraint verification

Before/after inventories must verify these dependency families in topological order: `industries â†’ companies`; `companies â†’ reports / financial_periods / market_daily / canonical fiscal calendar / share history`; `financial_periods + report_versions + companies â†’ raw/normalized facts`; `raw facts + mapping rules â†’ mapping decisions â†’ derived facts and input provenance`; `reports â†’ report_versions` and the ReportVersion supersession self-reference; `ingestion_runs â†’ canonical ingestion audit`; canonical reports â†’ versions â†’ canonical facts; canonical periods, financial metrics and dimension sets â†’ canonical facts â†’ fact provenance; approvals â†’ identity bindings, fiscal calendars, report versions and dimension members; and company/share observation self-reference for correction lineage. Validate every FK with `PRAGMA foreign_key_check` while `PRAGMA foreign_keys` is enabled on the application connection.

Compare uniqueness and checks by name and definition, not only by ORM model intent: one current ReportVersion partial unique index; company ticker/CODAL symbol uniqueness added by v9; canonical report version/source-revision identities; canonical period identity; canonical fact identity `(report_version_id, period_id, metric_id, dimension_set_id)`; Market/FX Jalali partial natural keys; and share-history unique root identity/successor plus nonnegative/value/date checks. DB constraints that are partial, trigger-based, or SQLite-specific must be confirmed in `sqlite_master`; table reflection alone can miss them.

## 6. Preflight, execution, recovery, idempotency, verification

### Preflight stop conditions

- Application file path cannot be proven; database file missing; inconsistent/active writer state; no verified restorable backup.
- Migration ledger has gaps, duplicate versions, unknown names, a maximum higher than this source, or schema objects that do not match the recorded version. Specifically any v9 name other than `canonical_jalali_excel_writer` is a hard stop for this runner.
- `integrity_check` is not `ok`; `foreign_key_check` returns rows; orphaned references; unknown dependent objects; duplicate current ReportVersions, company symbols, or Market/FX Jalali identities; partial Jalali identities; or unexpected FX inbound FKs.
- v8 forecast tables contain data without explicit retention disposition; report type/source revision mappings are guessed; legacy fact conversion/backfill lacks deterministic lineage; semantic/period/unit/dimension mappings remain ambiguous.
- SQLite version/features do not satisfy the migration operation, or foreign keys are not enabled. The owner-reported 3.45.3 is historical evidence only; verify target runtime.

### Execution and failure recovery

1. Rehearse on a restored copy of the exact target; record exact source revision and migration output.
2. Apply one version at a time in ascending order; capture pre/post ledger and schema fingerprints and row counts. Do not combine data repair with schema migration unless a reviewed plan explicitly makes that repair deterministic and atomic.
3. On error, stop writers and preserve the failed file and logs. Inspect ledger and schema read-only. Because a migration body may commit partial DDL before the runner records its version, do not rerun blindly. Decide whether to restore the pre-migration backup or write a reviewed forward repair; do not hand-edit `schema_migrations`.
4. There is no general down-migration guarantee. Before accepted post-migration writes, restore the verified backup to recover. After new writes, restoration loses those writes; reconcile them first or use a separately reviewed forward recovery. Do not promise rollback by dropping new tables or recreating an older schema.

### Idempotency and post-migration checks

Current migrations use `IF NOT EXISTS`/add-column guards in places but are not universally atomic or safe against a partial unledgered run. Treat the ledger as necessary but insufficient. Confirm exact expected DDL, every FK/index/trigger, row counts and stable key/value checksums for retained data, source lineage, `integrity_check='ok'`, zero `foreign_key_check` rows, and expected current version/name sequence. Compare preserved legacy columns/values and canonical provenance samples against the pre-migration inventory. Run owner-approved tests on the staging copy with the same application interpreter, then a read-only smoke check through the actual application connection. Production cutover requires separate owner approval; this plan does not perform it.

## 7. Unresolved inventory and owner decisions

These items cannot be resolved from the checked-out repository. The owner must provide a read-only inventory or an explicit decision; no value may be inferred.

| ID | Required evidence/decision | Why it blocks |
|---|---|---|
| U1 | Exact target DB resolved from the running app's actual CWD/connection, file identity/fingerprint, SQLite version and journal mode. | Relative URL may point to a different file than repository-root audit scripts. |
| U2 | Full current ledger and exact application/deployment source revision, including complete v9 implementation and DDL. | Current source's v9 name conflicts with owner-reported `codal_excel_source_metadata`; v10/11 cannot safely follow until reconciled. |
| U3 | Whether the prior `source_sheet`/`source_column_header` columns exist on the target, their row-level values, dependents, and approved preservation/mapping. | Earlier report found 505/505 populated; cleanup is destructive and lineage unresolved. |
| U4 | Counts/retention decision for `forecast_versions` and `forecast_input_refs` before v8 drops them; archive format, owner, and retention duration if nonempty. | Prevents silent loss of forecast history/provenance. |
| U5 | Actual duplicate/orphan/null/partial-date inventory for ReportVersions, company symbols, Market/FX, every FK family, and all custom tables/indexes/triggers/views. | v4, v9 and v10 may stop or rebuild structures; ORM metadata is not the complete deployed schema. |
| U6 | Classification of every distinct `reports.report_type`, including whether `CODAL_XLSX_TEMP_TEST` is disposable test data or must be retained/mapped. | DB-DES-009's `MONTHLY_ACTIVITY` and `PERIODIC_FINANCIAL` catalog is proposed; don't coerce text. |
| U7 | Owner/design decision reconciling DB-DES-009 proposed entity names/period design (`financial_facts`, Jalali `financial_periods`, report/template/standard links) with implemented `canonical_*` schema and migrations 9â€“11. | Avoid two competing canonical schemas or a destructive redesign. |
| U8 | Per-environment row counts and source fidelity for `raw_financial_facts`, normalized/derived facts and provenance; whether any consumers outside this repository read/write them. | No automatic backfill, dual-write, or retirement can be justified by a single local empty-table snapshot. |
| U9 | Whether any existing canonical or legacy data needs backfill into the implemented canonical tables, with an approved row-level mapping and reconciliation totals. | Current contracts prohibit inferred semantic equivalence; design often calls for no automatic backfill. |
| U10 | Company hard-delete policy and retention/archive decision for v11 share-history rows with `ON DELETE CASCADE`. | A company deletion could remove append-only share history. |
| U11 | Supported SQLite minimum across all deployment targets; v10's table rebuild compatibility and any trigger/index/view dependencies. | Owner-reported 3.45.3 covers one reported runtime only; source implementation has SQLite-specific rebuild behavior. |
| U12 | Which deployed clients/consumers require legacy FinancialPeriod, forecast persistence, normalized facts, share history, Market/FX fields, and report-version behavior. | Deprecation and retirement require consumer evidence, not just repository grep. |

## 8. Reconciliation with existing decisions and status

This plan follows DB-AUD-009's custom-runner/additive-migration findings while replacing its historical 1â€“8 count with current source 1â€“11. It carries forward DB-AUD-010's version-9 and path mismatch as unresolved owner evidence, including the populated metadata columns; it does not repeat or reverse their prior audits. It honors DB-DES-009's non-destructive transition, integer/Decimal/value-state/provenance decisions and open physical-model gates, while explicitly reconciling its proposed names with DB-IMPL-001's implemented `canonical_*` schema. It follows DB-DES-010's no implicit legacy/canonical union, PIT/version/provenance, no persisted derived outputs, and staged consumer switch constraints. DB-IMPL-002 and DB-IMPL-003 keep canonical reads opt-in, legacy behavior intact, and share histories separate. Its older migration count and historical-v9 stop condition are superseded by the dated source reconciliation at the end of this plan.

DB-MIG-001 is **PARTIAL**: the actionable repository-level plan is delivered, but target-specific migration approval is blocked on U1â€“U12, especially the exact target path and migration-9 lineage. DB-MIG-001 must not be marked DONE based on this document alone. Recommended next task: **DB-MIG-002A â€” Read-only target database and Migration-9 lineage inventory**, with owner-supplied read-only output and no schema writes; only after that, obtain explicit approval of this plan and scope the implementation task.

## 9. Owner inventory addendum â€” 2026-11-29

The owner subsequently ran the read-only inventory from the application working directory. The actual target is `D:\\winprojects\\analyzer\\tehran_stock.db` (CWD `D:\\winprojects\\analyzer`), 688,128 bytes, modified `2026-11-18T11:52:53.995774+00:00`, SQLite 3.45.3, journal mode `delete`. `PRAGMA database_list` confirmed the same file and `PRAGMA query_only=1` was active.

The current ledger contains versions 1â€“8 only, with names matching the current runner's v1â€“v8 sequence and no reported ledger anomalies. There is no v9 row. The target contains 505 `raw_financial_facts`; `source_sheet` and `source_column_header` are absent. It contains one company, two reports (both `CODAL_XLSX_TEMP_TEST`), two report versions, two financial periods, seven industries and eight financial metrics. `forecast_versions` and `forecast_input_refs` are absent. All current canonical financial and share-history tables are absent; legacy `share_count_history` and `corporate_actions` are present but empty. No Migration 10/11 named indexes/triggers were found. Foreign-key check is clean and integrity check is `ok`.

This target therefore does not currently contain the alternate v9 ledger entry described by DB-AUD-010. The old evidence reflects a prior state. Its file modification time matches to the second (after converting UTC to Tehran time) the historical backup filename `tehran_stock_before_migration9_cleanup_20261118_152253.db`. That is strong circumstantial evidence the old cleanup script was applied, but the backup must be located and verified before relying on it. The 505 raw fact rows remain in the current file.

The current target appears to be at the current runner's v8 boundary, so the alternate-v9 ledger-name guard is not presently triggered. This does not authorize migration. Verify the cleanup backup and compare the full target schema against exact v1â€“v8 definitions and current v9 preconditions; review custom objects/external consumers; classify the two temporary reports; then obtain explicit approval for a staging-copy rehearsal. Migrations 9â€“11 remain unapplied and unauthorized.

The owner-run inventory output is recorded in `reply.md`. The diagnostic script itself was not found on GitHub `master` during independent review; commit/upload `src/scripts/inspect_database_migration_state.py` before considering it a maintained repository utility. No write, backup, migration, or test was performed for this addendum.


## 10. Owner backup comparison and legacy locator disposition â€” 2026-11-29

The owner verified the pre-cleanup backup `tehran_stock_before_migration9_cleanup_20261118_152253.db` in read-only mode. It passes `PRAGMA integrity_check` (`ok`) and contains ledger versions 1â€“9, with version 9 named `codal_excel_source_metadata`. Its 505 `raw_financial_facts` rows all have non-NULL `source_sheet` and `source_column_header`; there are 23 distinct source-column headers.

The owner compared the backup with the current target `tehran_stock.db`:
- Both contain exactly 505 `raw_financial_facts` rows and the same complete set of `raw_fact_id` values.
- All 12 columns shared by the two schemas are byte/value-identical across all 505 rows (zero differing rows).
- The complete non-SQLite schema-object inventories each contain 21 objects; there are no objects only on either side. The only changed object definition is `raw_financial_facts`.
- The table DDL differs only by the two columns `source_sheet` and `source_column_header`. Its primary key, three foreign keys, and index inventory are otherwise identical.
- The backup and target hashes differ, as expected for distinct schema states. No data was written during these checks.

### Disposition of the two historical columns

**Do not restore `source_sheet` or `source_column_header` to the current database or the active `RawFinancialFact` ORM model.** This is the compatibility decision for the current V1 design, not a claim that the historical values never existed or had no audit value.

Rationale:
1. The approved Master Packet Â§3.4/Â§3.11 decisions require minimum provenance (company, report/version and period) but do not require a permanent per-fact workbook/sheet/cell locator; the exact locator is optional when a concrete need exists. The 2026-11-13 reconciliation explicitly removed the blanket exact-locator persistence requirement.
2. The active legacy ORM `RawFinancialFact` and current ingestion DTO/writer expose `source_section`, `source_row`, and `source_column`, but not these two fields. Reintroducing database-only columns would create schema/ORM drift and would not restore a supported write/read contract.
3. The 505 records are attached to the two currently inventoried `CODAL_XLSX_TEMP_TEST` reports, not proven production financial inputs. Their classification remains a separate open decision; no automatic reclassification or deletion is authorized.
4. The approved BANK periodic header dictionary retains its explicitly approved raw-header variants. Future canonical records identify their source artifact, extraction standard and template version through the canonical report-version contract; the old per-row locator fields are not the active canonical provenance design.

**Preservation rule:** retain the verified pre-cleanup backup unchanged as historical evidence until the legacy/test report disposition and any external-consumer review are closed. Do not copy its two columns back, discard the backup, delete the 505 legacy facts, or treat the old v9 implementation as equivalent to current Migration 9. If a later, evidenced consumer requires the old values, recover them from this backup through a separately reviewed, explicit export/mappingâ€”not by silently changing the active ORM/schema.

This comparison confirms the current target is at ledger v8 and that the former alternate v9 state is represented by the verified backup, not the live target. The backup-verification gate is closed. The exact historical v9 source remains unrecovered; retain that as a historical lineage gap, but it does not justify relabeling the ledger or restoring the old migration. U1 (target identity) and U3 (two-column preservation/disposition) are resolved by owner evidence and the decision above; U4 (v7 forecast tables before v8) is resolved because both tables are absent from the current target. U2 is narrowed: target ledger v8 matches the current v1â€“v8 names, while the old v9 source is historical and not in the live ledger. The independent schema-comparison gate is now closed by the owner-run result in Â§11 below. Remaining gates are review of external consumers/custom objects (U8/U12), classification/retention decision for the two `CODAL_XLSX_TEMP_TEST` reports (U6), and the remaining physical-design/deployment decisions (U5/U7/U9/U10/U11 as applicable). No migration or staging rehearsal was run or authorized by this addendum.


## 11. Owner-run historical v1â€“v8 schema comparison â€” 2026-11-29

The owner executed `src/scripts/compare_database_schema_v1_v8.py` from the application working directory. The expected schema is based on the frozen historical commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87` (post-v8/pre-v9), not the current ORM metadata or current migration runner.

Recorded execution evidence:

- Working directory: `D:\\winprojects\\analyzer`
- Historical baseline commit: `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`
- Target: `D:\\winprojects\\analyzer\\tehran_stock.db`
- `PRAGMA query_only=1`
- Target and expected SQLite version: `3.45.3`
- Result: **`status: MATCH`**
- Compared: tables, columns, nullability, PKs, FKs, indexes, triggers and views
- Scope: schema only; no row values read

This closes the target-schema comparison gate against the exact historical v1â€“v8 baseline. No migration, database write, backup operation or staging rehearsal was performed. This result does not recover the source/DDL for the old `codal_excel_source_metadata` v9, nor resolve external-consumer/custom-object review, disposition of the two temporary reports, the remaining physical-design/deployment decisions, or owner authorization. DB-MIG-001 remains **PARTIAL** and DB-MIG-002 remains **OPEN**.

## Repository dependency and disposition audit ? 2026-11-29

**Status remains PARTIAL.** This addendum records the repository-level consumer scan for DB-MIG-001 / DB-MIG-002A, based on current checked-out sources and owner-provided target/backup evidence in Master Packet ??9.52?9.54. Per owner preference, no Git command was run. Repository search cannot establish the absence of external deployment consumers.

### A1. Dependency matrix

| Table / model / columns | Exact repository consumer(s) | Kind / reachability | Migration exposure and action |
|---|---|---|---|
| `raw_financial_facts` / `RawFinancialFact`: company, report version, period, raw item/value/unit/currency/source fields | `src/ingestion/service.py::ingest_codal_report`; `src/scripts/audit_legacy_raw_fact_links.py`; `audit_legacy_raw_fact_provenance.py`; `audit_migration_9_database_state.py`; `audit_migration_9_column_usage.py`; `cleanup_incomplete_migration_9.py` | ORM writer callable as service; maintenance SQL. No app host caller found; production reachability uncertain. Owner evidence records 505 rows; old locator columns absent from current target/model. | v8 drops only forecast-output tables; current v9 adds canonical structures and indexes. Historical v9 `codal_excel_source_metadata` is unrecovered and must not be equated to current v9. Preserve facts; do not restore locators. Check external consumers separately. |
| `normalized_financial_facts` / `NormalizedFinancialFact`: company, period, metric, `value_irr`, source version, optional raw/mapping IDs | `src/forecast/queries.py::_period_rows`, `load_financial_fact_periods`, `load_financial_facts`; called from `src/forecast/service.py::generate_forecast` when canonical bindings are omitted | ORM PIT reader; service branch is callable. No app caller identified; external Python caller uncertain. | v2/v3 add mapping/provenance structures; v8 drops forecast result persistence, not normalized facts; current v9?11 otherwise separate/additive. Preserve legacy path and do not silently switch consumers. |
| `financial_periods`, `reports`, `report_versions` / `FinancialPeriod`, `Report`, `ReportVersion` | `src/ingestion/service.py::ingest_codal_report`; `src/forecast/queries.py::_period_rows`/`load_share_history`; `src/core/point_in_time.py::select_report_version`; `src/forecast/canonical_adapter.py::load_stage5_input` uses legacy forecast period | ORM ingestion, PIT joins and period selection; callable services, no UI host found. | v4 creates partial unique `uq_report_current_version`; v9 canonical family is separate. Preserve history and v4 index; `reports.report_type` remains free text. |
| Mapping/derived/provenance legacy tables | Definitions `src/models/normalized.py`, `normalized_provenance.py`; created in `src/migrations/runner.py::_apply_mapping_and_derived_schema` (v2) and `_apply_normalized_provenance_schema` (v3); inspected by `src/scripts/audit_normalized_derived_fact_links.py` | Migration/schema and maintenance SQL; no production writer/reader found in source. | Do not infer deletion from a prior zero-row snapshot. `DerivedFinancialFactInput` has a confirmed SQLite nullable-UNIQUE gap; see DB-MIG-003 audit. |
| `forecast_versions`, `forecast_input_refs` / `LegacyForecastBase` | `src/models/forecast.py`; runner v7 `_apply_forecast_version_repository`, v8 `_apply_remove_forecast_output_persistence`; results/references are in-memory in `src/forecast/service.py` and consumed by `src/valuation/engine.py` | Migration-only persistence in repository; runtime DTO use. No runtime DB writer found. | v8 drops both tables. Owner evidence says target already v8 and tables absent. Preserve the no-output-persistence boundary; verify no external SQL reader before future migration. |
| `share_count_history`, `corporate_actions` / legacy share models | `src/forecast/queries.py::load_share_history`; `src/forecast/builder.py::build_weighted_average_shares`; legacy branch in `src/forecast/service.py::generate_forecast` | ORM read/calculation; no app caller identified. | v11 adds separate canonical history and triggers; it does not rewrite legacy tables. Preserve legacy branch; canonical mode must not fall back. |
| `canonical_*`, approvals, dimensions, provenance | `src/ingestion/canonical_admission.py`; `canonical_writer.py`; `src/forecast/canonical_queries.py`/`canonical_adapter.py`; `src/kpi/canonical_adapter.py` | Canonical writer and opt-in readers; no real production caller/binding found. | v9 creates; v10 extends approval/provenance and Market/FX rules; v11 separate. Keep fail-closed approvals; no production mapping is evidenced. |
| `market_daily`, `fx_rates`, `fx_conversion_rules` / Market/FX ORM | `src/ingestion/market/ingestion.py::ingest_market_daily`; `src/ingestion/market/queries.py`; `src/ingestion/service.py::ingest_fx_rates`; `src/ingestion/fx/ingestion.py`; `src/ingestion/common/identity.py` | ORM ingestion/queries and workbook adapters; no application launcher found, so external reachability unknown. | v5/v6 add Jalali components; v10 preflights duplicates/partial dates, rebuilds FX checks and creates partial indexes/triggers. On any approved rehearsal compare row values/checksums and all DDL before/after; never infer Jalali dates from Gregorian. |
| `schema_migrations` | `src/migrations/runner.py::MigrationRunner.upgrade`; read-only scripts `src/scripts/inspect_database_migration_state.py` and migration-9 audits | Migration ledger and diagnostics. | Current source v1?11; owner evidence: target v1?8 and backup old v9 name. Never relabel. |

The matrix is evidence about this checkout only. It does not establish absence of external SQL, scheduled jobs, copied database deployments or callers. Owner evidence says the exact target was `D:\winprojects\analyzer\tehran_stock.db`, ledger 1?8, with owner-run read-only v1?v8 `status: MATCH`; this batch did not reopen it.

### A2. `CODAL_XLSX_TEMP_TEST`

`src/models/report.py::Report.report_type` is required free text without enum/check/FK. `src/ingestion/service.py::ingest_codal_report` accepts and normalizes the caller string without special handling for this literal. Current canonical admission requires explicit approvals; `src/ingestion/canonical_writer.py::_validate_report_calendar` only admits `PERIODIC_FINANCIAL` for its reviewed BANK calendar path. Search found no production branch resolving the temporary literal. Owner inventory records two reports, but neither intended operational type nor fixture status is established. A deterministic reclassification is unsafe; no record was read or changed here.

**Owner decision, per each report:** (1) retain as unclassified legacy/test (preserves data but unavailable to approved canonical BANK path); (2) name an evidence-backed approved operational report type (requires the exact type/source evidence or risks misclassification); or (3) authorize a separately reviewed archival/removal plan (affects report/version/raw-fact history and must state retention/export requirements). No update/delete is authorized.

### A3. Migration-9 lineage and staging-copy question

Known: current source names v9 `canonical_jalali_excel_writer`; backup ledger was owner-reported as `codal_excel_source_metadata`; its exact source revision, function, DDL and imports remain UNKNOWN. Existing current models/tests/schema evidence does not reconstruct that implementation. Current runner deliberately stops when an existing v9 ledger name differs. No equivalence is assumed.

The owner-verified v8 target/schema match is a viable starting point for a **separate verified staging copy**. A rehearsal of current-source v9?v11 could be meaningful if labeled only as current implementation behavior and the old lineage remains explicitly unrecovered; it cannot establish what historical v9 did or authorize production. It was not run. Before it: owner authorization, verified duplicate plus integrity/FK checks, custom-object/external-consumer review, report disposition and explicit acceptance of the lineage risk.

**Open gates:** recover/record historical v9 gap; owner disposition of both reports; deployment-side consumer/custom-object inventory; explicit staging-copy approval; reconcile proposed DB-DES physical design with implemented `canonical_*`. DB-MIG-001 stays **PARTIAL**, DB-MIG-002 stays **OPEN**. No tests, Git commands, migration, database access or rehearsal were performed by agent.

## 12. Owner-run successful current-source v9?v11 staging rehearsal ? 2026-12-01

**Superseding evidence note:** This owner-run log postdates earlier sections that state no staging rehearsal had occurred. Those statements remain accurate as historical notes for their dates; for the current rehearsal result, this section supersedes them. The rehearsal used a separate staging database:

`D:\migration-staging\analyzer_migration_rehearsal_20261201_124354.db`

The UTF-16LE `migration-staging/migration_rehearsal.log` records SQLite **3.45.3**, `REHEARSAL_RESULT=PASS`, and these successful current-source migrations and retained-data checksums:

| Version | Current migration name | Result | Retained-data SHA256 |
|---:|---|---|---|
| 9 | `canonical_jalali_excel_writer` | PASS | `5acd62b9377da29cdd74a863ab9eed979708a94b0aaaf357f7c584bdb6878f48` |
| 10 | `market_fx_approval_scope_schema` | PASS | `32c112170026619a1381aa7fb1d8aac5dd7248fb7a3dcab15bbc6bfe26450685` |
| 11 | `canonical_share_history` | PASS | `69b312c18283c6f4b99494edbfb278ac9498881b0dea425d43ac18fcc03efdb6` |
| 12 | valid_jalali_and_derived_input_guards | Requires v11 tables; checks duplicate derived-input sources, complete/valid Jalali tuples and ordered canonical periods; adds two branch-specific partial unique indexes and direct-SQL validity/order triggers. | Preflight rejects conflicts and invalid dates before DDL; no rows are rewritten. |

The final ledger contains versions 1?12 with the expected current-source names: `baseline_schema`, `mapping_and_derived_schema`, `normalized_fact_multi_source_provenance`, `one_current_report_version`, `market_daily_jalali_components`, `fx_rates_jalali_components`, `forecast_version_repository`, `remove_forecast_output_persistence`, `canonical_jalali_excel_writer`, `market_fx_approval_scope_schema`, and `canonical_share_history`. Final schema SHA256: `2ce26a84d51a1bfc22feb72cd2411f66289ebd524291afa3a8aa11456555a237`.

The log records source SHA256 before and after as `0587f13ebfc5634cf0a4fcdbec9eb49117783e3081cf1ed8f331d6e0e8689818`, and backup SHA256 before and after as `3c0c1480685f6874ae4a5c2d2ee625f51a370c0e89bffa5978607eb50ff86cfd`. `ORIGINAL_AND_BACKUP_UNCHANGED=1`; no source or backup data changed.

**Scope and limits:** This proves only that the current-source migrations 9?11 ran successfully on an independently verified staging copy made from the v1?v8 target. It does not recover the historical `codal_excel_source_metadata` v9 implementation, classify or modify the two `CODAL_XLSX_TEMP_TEST` reports, or establish the absence of external consumers or deployment-side custom objects. No production/live database migration was performed. This rehearsal does not close the remaining acceptance or deployment gates; DB-MIG-001 remains **PARTIAL** and DB-MIG-002 remains **OPEN**.

## 13. Migration 12 ? database-enforced Jalali validity and derived-input uniqueness ? 2026-12-01

Migration 12 (`valid_jalali_and_derived_input_guards`) was added to the current runner as forward-only SQLite DDL. Migrations 1?11 and Migration 2's table constraint were left intact. This records implementation and authored tests only; per owner instruction, no migration or test was executed by the agent.

**Date-column inventory and previous coverage:** `market_daily(jalali_year, jalali_month, jalali_day)` and `fx_rates(jalali_year, jalali_month, jalali_day)` previously allowed all-null or complete tuples and bounded month/day, but did not enforce positive/representable year or month-specific day counts. `canonical_financial_periods(start_year/start_month/start_day, end_year/end_month/end_day)` bounded components and ordered the range, but allowed impossible month/day combinations. `canonical_share_observations(effective_jalali_year/month/day)` and `company_software_lifecycle(software_use_start_jalali_year/month/day)` bounded year/month/day separately, without actual month lengths or leap-day validation. The nullable four-column UNIQUE constraint on `derived_financial_fact_inputs` was insufficient for duplicates because SQLite treats NULL values as distinct.

Migration 12 preflights the required v11 tables/columns, duplicates in both derived-input source branches, every existing Jalali date tuple, and canonical period order before creating any index or trigger. Invalid or incomplete existing values produce an explicit RuntimeError; rows are not deleted, rewritten or inferred. The two indexes are `uq_derived_input_normalized_source_role` on `(derived_fact_id, normalized_fact_id, input_role)` with `normalized_fact_id IS NOT NULL`, and `uq_derived_input_derived_source_role` on `(derived_fact_id, derived_input_fact_id, input_role)` with `derived_input_fact_id IS NOT NULL`.

SQLite INSERT/UPDATE guards cover both optional Market/FX tuples, both canonical-period endpoints, share-observation effective dates, and company software-use start dates. Two additional canonical-period triggers protect start/end ordering. All names are prefixed `trg_` and distinguish table/date role and operation. Market/FX accept all three NULL components or a valid complete tuple; partial tuples are rejected.

**Leap-year compatibility:** the implementation was checked against the installed `jdatetime` **6.1.1** source. `jdatetime.date.isleap()` returns true when `year % 33` is one of `{1, 5, 9, 13, 17, 22, 26, 30}`; its constructor also limits years to 1?9377. The SQLite expression encodes that same rule and range, alongside the month-length rules. No Python UDF or Gregorian-date conversion is used.

Added `src/tests/test_migration_12_constraints.py` for both uniqueness branches, accepted source variants, duplicate preflight preservation, leap/date boundaries, and exhaustive parity checks comparing the actual Migration 12 SQLite predicate with `jdatetime` for every supported year 1â€“9377 (including explicit lower/upper bounds), direct SQL INSERT/UPDATE guards on all date tables, period ordering, idempotency and data/schema preservation. An initially incorrect test expectation for 1406/12/30 was corrected; the accepted-date cases now include a verified leap-day case (1403/12/30) and the maximum supported year (9377/12/30). Existing migration-version assertions were advanced to 12 in the related migration/canonical-share/integrity/constraint tests. Syntax was checked with Python AST parsing only. Tests and migrations remain unrun; owner execution is required before acceptance. Task 011 / DB-MIG-001 remains PARTIAL; Task 012 / DB-MIG-002 remains OPEN; Task 013 / DB-MIG-003 remains PARTIAL.



## 14. Owner-run Migration 12 and full-suite regression evidence â€” 2026-12-01

The owner ran the focused Migration 12 test file and reported **32 passed**. The owner then ran the consolidated regression batch covering Migration 12, Jalali contracts, Task 017 constraints, canonical share history/UI/queries/writer, and canonical Stage 5/6 adapters; the reported result was **137 passed, 0 failed**.

After correcting the remaining test compatibility issues, the owner ran the complete project suite using:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The captured output reports **2,014 passed in 176.38 seconds (2:56), with no failures**. The repository's `pytest.ini` restricts discovery to `src/tests`, avoiding accidental collection from installed packages under the local environment.

The test-only corrections covered:
- Stage 6 test fixtures now construct the current in-memory `ForecastRecord` contract without obsolete `forecast_id` / `forecast_version` constructor arguments; model-version isolation continues to use `model_version`.
- Market query/service tests simulate legacy schemas in disposable test databases when they need to exercise defensive duplicate or incomplete-date handling. The current model/database constraints were not weakened.
- Migration runner tests now expect the current version 12 for an empty database and explicitly assert fail-closed behavior when an incomplete legacy schema lacks Migration 10 prerequisites.

The agent reports that no production code was changed in this correction batch, no tests were executed by the agent, and no migration or database (live, staging, or backup) was run or modified. The owner-run test results are evidence of code/test-suite behavior only; they do not constitute a Migration 12 staging rehearsal or authorize any production migration.

**Status remains unchanged:** Task 011 / DB-MIG-001 **PARTIAL**; Task 012 / DB-MIG-002 **OPEN**; Task 013 / DB-MIG-003 **PARTIAL**. The full test pass does not resolve the historical v9 lineage gap, external-consumer inventory, report disposition, production mapping approvals, or application-shell integration. No task or dashboard percentage is promoted by this test evidence alone.


## Current source reconciliation -> 2026-12-02

This section supersedes earlier migration-count and historical-v9 stop-condition statements above. Source review of src/migrations/runner.py establishes these supported paths:

| Path | Ledger sequence | Required interpretation |
|---|---|---|
| Fresh/clean install | v1 baseline_schema -> v2 mapping_and_derived_schema -> v3 normalized_fact_multi_source_provenance -> v4 one_current_report_version -> v5 market_daily_jalali_components -> v6 fx_rates_jalali_components -> v7 forecast_version_repository -> v8 remove_forecast_output_persistence -> v9 canonical_jalali_excel_writer -> v10 market_fx_approval_scope_schema -> v11 canonical_share_history -> v12 valid_jalali_and_derived_input_guards | v1-v8 prerequisites precede canonical v9. v8 drops forecast output tables; v9 adds canonical inputs. v10 needs canonical v9 and eligible Market/FX schema; v11 adds lifecycle/share history; v12 validates exact Jalali dates and derived-input uniqueness. |
| Supported historical v9 | Existing v1-v8 plus preserved v9 codal_excel_source_metadata -> v10 canonical_jalali_excel_writer_after_legacy_v9 -> v11 market_fx_approval_scope_schema_after_legacy_v9 -> v12 canonical_share_history_after_legacy_v9 -> v13 valid_jalali_and_derived_input_guards_after_legacy_v9 | Do not rewrite v9. Migration 10 requires the completed v9 canonical/Market/FX schema and fails closed when it is incomplete. Every already-applied v10+ name must match this continuation. |

Migration 8 is the only explicitly destructive table drop in this chain (forecast_versions and forecast_input_refs); use the existing preservation gate. Migration 10 rebuilds fx_rates and fx_conversion_rules to adjust rate_type checks, then installs partial unique indexes uq_market_daily_jalali_identity and uq_fx_jalali_identity plus four completeness triggers (INSERT/UPDATE for each table). Migration 11 installs triggers trg_company_use_start_immutable, trg_company_use_start_no_delete, trg_share_observations_no_update, trg_share_observations_no_delete, trg_share_observation_insert_guard, and trg_share_observation_supersedes_guard. Migration 12 on clean installs (v13 on historical lineage) adds uq_derived_input_normalized_source_role and uq_derived_input_derived_source_role; date triggers trg_{market,fx,canonical_period_start,canonical_period_end,share_effective,software_use_start}_jalali_valid_{insert,update}; and trg_canonical_period_date_order_{insert,update}. Names in braces are expanded by runner.py to exact table-specific names.

The owner-recorded historical target state is v13, as captured in Master Packet ?9.59, but no database was opened in this review. This is repository/source reconciliation, not target readiness or migration authorization. The runner does not maintain checksums or a schema fingerprint; matching ledger names alone is insufficient. Preserve existing records, legacy tables, user objects, and all eight non-BANK FZAR/METALS fractional rows. Do not infer BANK facts or rewrite legacy data.

The current runner tests include clean-path max version 12 and failure on an incomplete historical-v9 schema; the repository also has tests for mixed-lineage refusal, migration 12 schema/data guards, date validity, period identity, and source-input uniqueness. Test execution was not performed for this documentation update.

## PROMPT 5 catalog migration — 2026-12-03

The clean lineage now ends at migration 13 (`company_report_template_catalog`); the historical-v9 continuation ends at migration 14 (`company_report_template_catalog_after_legacy_v9`). The new increment preflights legacy `canonical_reports.report_type_id` values and refuses unsupported types without reclassification. It then creates the normalized catalog, seeds only `MONTHLY_ACTIVITY` and `PERIODIC_FINANCIAL`, adds nullable `canonical_report_versions.template_version_id` when absent, and installs guarded type/lifecycle/layout triggers. The migration uses a physical `BEGIN IMMEDIATE` SQLite transaction so a failure rolls back DDL and data changes together. Historical canonical rows remain unbound rather than receiving inferred template identities.

New authored migration tests cover both lineage tails, catalog/FK presence, and unsupported-type preflight rollback. No test, migration, or database was executed by the implementer. Task 013 / DB-MIG-003 remains PARTIAL pending owner-run disposable-database schema and rollback verification.

## 17. Current-source lineage extension and destructive-operation revalidation — 2026-12-13

This addendum supersedes the 2026-12-02 version table above as a statement of current repository source. It does not establish that any installed database has reached these versions.

### 17.1 Current source lineages

| Path | Current source ledger sequence |
|---|---|
| Clean install | v1–v19; final migration: nullable_check_integrity_guards |
| Historical v9 continuation | preserved legacy v9 codal_excel_source_metadata, then v10–v20; final migration: nullable_check_integrity_guards_after_legacy_v9 |

The source delta after the prior v12/v13 plan is:

| Clean | Historical-v9 | Current name / material effect |
|---:|---:|---|
| 13 | 14 | company_report_template_catalog — creates normalized template/catalog tables, seeds the two supported report types, adds template version reference and guards. Preflights unsupported legacy report types. |
| 14 | 15 | template_catalog_guard_hardening — rebuilds version/node/binding and related guards. |
| 15 | 16 | template_catalog_mutation_hardening — adds cross-node span, BODY-range, slot and binding mutation guards. |
| 16 | 17 | canonical_value_conversion_policy — adds nullable per-fact conversion policy and INSERT/UPDATE validation triggers; historical rows remain NULL. |
| 17 | 18 | shared_bank_template_scope — rebuilds company_table_template to support shared BANK/industry scope, temporarily disables FK enforcement, preserves the original FK setting and compares pre-existing versus resulting FK violations. |
| 18 | 19 | forecast_output_persistence_removed_final — checks external FK/view/trigger dependencies and drops forecast_input_refs then forecast_versions. |
| 19 | 20 | nullable_check_integrity_guards — preflights six existing NULL/UNKNOWN violations and installs direct-SQL INSERT/UPDATE guards. |

### 17.2 New stop conditions and review requirements

1. The prior plan's statement that Migration 8 is the only destructive Forecast table drop is no longer current. Migration 18 clean / 19 historical-v9 also drops forecast_input_refs and forecast_versions. The current implementation checks external FK/view/trigger dependencies but does not preflight whether either table contains rows before DROP TABLE. Do not apply this migration to any target until the owner supplies read-only row counts and explicitly approves the disposition of any retained rows. A dependency-free table may still contain business/audit data.
2. Migration 17 clean / 18 historical-v9 rebuilds company_table_template. Its source uses PRAGMA foreign_keys=OFF, BEGIN IMMEDIATE, removes/recreates a root-table-dependent trigger, and compares prior and resulting FK violation sets. This is a specialized rebuild, not a generic safe-rebuild abstraction. Require exact trigger SQL, index, FK and row/key preservation evidence on the target-specific rehearsal.
3. Migrations 13–16 and 19/20 add catalog tables, multiple trigger families, conversion policy and nullable integrity guards. Their existence in source does not establish that the installed main DB or every supported environment has applied them. The F-02 guard behavior in v19/v20 still requires the current owner-run test command and exact lineage ledger verification.
4. Migration 16 leaves existing canonical value_conversion_policy rows NULL intentionally; the canonical reader rejects those rows until explicitly re-ingested. No backfill or inference is authorized by this plan.
5. The owner-run historical-v9 recovery/restoration evidence in Master Packet §9.59 establishes a restored target at v13 on 2026-12-01. The owner-run numeric storage audit in §9.60 is a bounded read-only data profile, not a full current environment inventory. No owner-run evidence was located here proving the restored application DB has applied v14–v20 or that all other environments match the current source.

### 17.3 Required next owner evidence

- For each environment: exact application build/commit, launcher working directory, resolved SQLite path from the application connection, SQLite version/journal mode, PRAGMA database_list, complete schema_migrations version/name ledger, sqlite_master table/index/trigger/view definitions, PRAGMA table_info/foreign_key_list/index_list, integrity_check, foreign_key_check, and non-sensitive row/duplicate/null summaries.
- For Migration 18/19: explicit owner disposition of forecast_versions and forecast_input_refs, including whether either table exists or contains rows on each target; no automatic drop based solely on source migration code.
- For Migration 17/18: target-specific schema/trigger/FK preservation evidence and owner-run regression output for both clean and historical-v9 lineages.
- For Migration 19/20: owner-run full F-02 behavior matrix and exact final ledger/source revision match.

**Status:** Task 011 / DB-MIG-001 remains PARTIAL; Task 012 / DB-MIG-002 remains PARTIAL. The current source chain is now v1–v19 / historical-v9 v10–v20, while the owner-recorded restored target is v13. This discrepancy is a planning/evidence gate, not permission to run migrations. No database, backup, staging or recovery artifact was opened or changed; no migration or test was executed for this addendum.
