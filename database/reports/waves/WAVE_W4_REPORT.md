# W4 — Migration and installed-environment evidence

**State:** DELIVERY COMPLETE — OWNER REGRESSION TESTS RECONCILED; INVENTORY / MIGRATION APPROVAL PENDING  
**Member Tasks:** 011, 012, 005  
**Purpose:** Reconcile migration plan/implementation against owner-supplied read-only environment evidence; no agent-run migration.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 5 / 5 |
| Reconcile checklist | 5 / 6 |
| Task AC inventory | Tasks 005/011/012: narrative task scopes and migration plan gates; no complete numbered Master Packet AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 011 | PARTIAL | NOT BASELINED | No numbered Master Packet AC set | Forward-only plan exists and is now reconciled to clean v1–19 / historical-v9 v10–20. Target inventory, exact installed lineage and owner approval remain open; Migration 18/19 forecast table drop lacks a populated-row preflight. |
| 012 | PARTIAL | NOT BASELINED | No numbered Master Packet AC set | Owner recovery/restore and independent audit evidence reaches historical-v9 v13. Current source now continues through v20; owner-run rehearsal/acceptance for v14–v20 is not evidenced. |
| 005 | PARTIAL | NOT BASELINED | No numbered Master Packet AC set | Owner §9.59/§9.60 evidence includes v13 restoration and a bounded numeric-storage audit (505 raw values); full per-environment resolved path, ledger, schema objects and non-sensitive counts remain incomplete. |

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
- [x] Update each Task's checklist state and evidence in TASK_CHECKLIST_REGISTER.md.
- [x] Leave Task percentages unchanged because complete formal AC denominators are not registered.
- [ ] Recalculate Wave % only after authoritative denominator reconciliation.
- [x] Reconcile the complete W4 regression module set against the successful W2 owner partitions (7/7 modules covered; 324 passed / 0 failed overall; 2026-12-15). No duplicate W4 test run is required.
- [x] Record target-inventory, migration18 data-disposition, migration17 rebuild and later-lineage blockers.
- [x] Update Master Packet descriptive source facts and current-state summary while preserving formal PARTIAL statuses; append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 005 | For each environment, provide owner-run read-only evidence from the actual application connection: resolved DB path, build/commit, SQLite version/journal mode, PRAGMA database_list, full schema_migrations ledger, sqlite_master objects, table/column/FK/index inventory, integrity_check/foreign_key_check and non-sensitive counts. | Installed target identity and environment acceptance. | Owner evidence required |
| 011 / Migration 18 clean, 19 historical | Provide row counts and explicit retention/disposition for forecast_versions and forecast_input_refs on each target. Current source checks dependencies but does not check whether the tables contain rows before DROP. | Safe destructive-operation approval. | Owner decision required; no run authorized |
| 011 / Migration 17 clean, 18 historical | Provide target-specific rehearsal evidence for company_table_template rebuild, trigger/index/FK preservation and before/after FK-violation comparison. | Safe SQLite rebuild acceptance. | Owner evidence required |
| 012 | Provide owner-run isolated rehearsal and final ledger/schema evidence for clean v14–v19 and historical-v9 v14–v20, tied to exact source revision. Existing §9.59 proves restoration only through v13. | Full approved migration implementation acceptance. | Owner evidence required |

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
