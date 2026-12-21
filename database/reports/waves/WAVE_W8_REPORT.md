# W8 — Canonical end-to-end and exit assessment

**State:** OPEN — DELIVERY CHECKLIST COMPLETE; FINAL EXIT / OWNER EVIDENCE PENDING  
**Member Tasks:** 026, 019, 020, 036  
**Purpose:** Prove canonical ingestion, downstream semantic preservation and final Database Configuration exit criteria.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 7 / 7 |
| Delivery checklist | 6 / 6 |
| Reconcile checklist | 4 / 6 |
| Task AC inventory | Tasks 019/020/026/036: Task 019 has an 8-gap subscore, Task 020 has 10 DB_EXIT_001 criteria, Task 026 has logical acceptance clauses, Task 036 has the DB-IMPL-001 implementation contract; no shared formal numbered Task AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 026 | PARTIAL | NOT BASELINED | DB-DES-006 logical acceptance clauses; no numbered Master Packet AC set | Generic canonical Excel writer and DB→query→adapter→Forecast test exist; legacy CODAL caller still writes RawFinancialFact and is not proven wired to canonical Writer. Production workbook/Metric/Dimension/Template approvals remain open. |
| 019 | PARTIAL | NOT BASELINED | DB-TEST-003 tracked gap register: 8 items, not Task ACs | G1 code/test closed (owner 420-pass guard/conversion regression); G6 closed (owner 366-pass canonical share/Stage5 integration); G2 fail-closed guard tested but semantic BANK Stage5 mapping/approval remains open. 7/8 (87.5%) is only the code/test gap subscore. Migration 16/17 are not applied to installed DBs. |
| 020 | PARTIAL | NOT BASELINED | 10 exit criteria in DB_EXIT_001; Master Packet §6 separately lists 7 high-level project exit conditions | Assessment is complete, but all ten global exit criteria remain PARTIAL; final Database Configuration exit is not met. |
| 036 | PARTIAL | NOT BASELINED | DB-IMPL-001 implementation scope in Master Packet §9.45–§9.49 and `DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md`; no numbered AC denominator | Canonical Jalali schema, atomic Excel Writer, replay/conflict and PIT query are implemented; historical Migration9 lineage, installed-target reconciliation, production workbook/Template/Metric approvals and real caller acceptance remain open. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against Master Packet and Task Checklist Register.
- [x] Reconcile Task 019's 8 tracked Canonical Forecast gaps separately from formal Task ACs; G1 code/test and G6 are closed, G2 remains semantically open.
- [x] Reconcile Task 020's ten global exit criteria; the assessment is complete but all ten criteria remain PARTIAL.
- [x] Reconcile Task 026 logical pipeline contract with current canonical Excel writer and legacy CODAL service; distinguish generic Excel path from CODAL-specific caller wiring.
- [x] Reconcile Task 036 / DB-IMPL-001 canonical database and Excel Writer implementation, including historical Migration9 and production approval gates.
- [x] Map upstream dependencies W0–W7: inventory, migration/installed schema, period/PIT, semantic catalog, Template approval and Feed provenance all gate final exit.
- [x] Freeze W8 Wave Contract and consolidated final Owner Request Package.

## DELIVERY checklist
- [x] Reconcile current Canonical Forecast G1/G2/G6 implementation and owner-run test evidence.
- [x] Crosswalk Task 036's canonical ORM, additive migration9 source, atomic Writer, replay/conflict behavior and PIT query against its existing implementation report.
- [x] Update DB_TEST_003 gap-closure summary to distinguish 7/8 code/test gap subscore from Task 019 status and installed DB acceptance.
- [x] Update DB_DES_006 to record the canonical Excel writer while retaining CODAL-specific integration gaps.
- [x] Refresh DB_EXIT_001 and Master Packet current-source descriptions; preserve Task 019/020/026 PARTIAL statuses and global exit criteria.
- [x] Prepare one consolidated owner verification package; do not run tests, migrations or database operations.

## RECONCILE checklist
- [x] Update each Task's checklist state and evidence in گزارش موج مربوط در `reports/waves/`.
- [x] Leave Task percentages unchanged; no complete formal numbered AC denominator exists for all three members.
- [ ] Recalculate Wave % only if/when authoritative Task AC denominators are reconciled.
- [ ] Record new owner-run output and verification date when supplied; existing 366/419/420 results are bounded to named modules.
- [x] Record all upstream owner gates and ten global exit criteria as still PARTIAL.
- [x] Update Master Packet current-source facts without changing formal statuses/dashboard; append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| W0 | CLOSED: all 38 Task identities are reconciled (12 DONE / 26 PARTIAL / 0 OPEN); Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 are registered and assigned to W8/W7. | No remaining W0 inventory blocker. | CLOSED |
| W4 | Provide full read-only inventory per installed environment and explicit data disposition for forecast_versions/forecast_input_refs before Migration 18/19; target-specific Migration 17/18 rebuild evidence. | Physical schema/migration acceptance. | Owner evidence/decision pending |
| W5/W6 | Approve BANK Metric/Dimension semantics, common Template revision/geometry, independent later-period workbook and CSV scope; do not infer candidate approvals. | Canonical production ingestion and downstream integration. | Owner approval pending |
| W7 | Provide authenticated FREE_MARKET source, EXCHANGE_CENTER provenance/timestamps, MarketDaily revision/availability and Share/CorporateAction input contract; resolve generic FX V1 rate-type boundary. | Non-financial Feed acceptance. | Owner evidence/decision pending |
| 019 | Approve full BANK Stage5 input contract for NII/NIM/loan/deposit/NPL/attributable profit/equity and explicit mappings/approvals; retain fail-closed guard until then. | G2 and Canonical BANK Forecast. | Owner approval pending |
| 019/012 | Migration16 clean / 17 historical-v9 and all later source migrations need controlled owner deployment/reconciliation; no installed DB version is inferred from source. | Installed DB conversion-policy acceptance. | Owner deployment gate |
| 036 / DB-IMPL-001 | Reconcile the historical `codal_excel_source_metadata` Migration9 conflict against each installed target, obtain read-only schema/ledger evidence, and obtain approved production workbook/Template/Metric/temporal bindings. No migration or legacy data rewrite is authorized by this Wave. | Canonical Writer production acceptance and installed schema lineage. | Owner evidence/approval pending |
| 020 | Reassess all ten global exit criteria only after upstream evidence and owner-run integrated verification are complete. | Final exit. | Not met |

## Consolidated owner verification request

After syncing the current `master`, run once from the repository root in PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w8 src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_canonical_stage5_adapter.py src\tests\test_canonical_stage6_adapter.py src\tests\test_canonical_share_history.py src\tests\test_stage5_forecast.py src\tests\test_stage2_kpis.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_adapter.py src\tests\test_excel_template_matching.py src\tests\test_excel_source_reader.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_schema_integrity_parity.py src\tests\test_excel_template_catalog.py src\tests\test_canonical_ingestion_admission.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py
```

This single consolidated command covers canonical Writer/PIT/Stage5/Stage6/share, Excel adapter and template integration, migration lineage/integrity, and Market/FX/Share regressions. It is fixture regression only: it cannot approve production mappings/templates, prove a real workbook or establish any installed DB's migration lineage. Separate owner-run read-only inventory and owner decisions remain mandatory. The agent did not run this command.

## Evidence and changed files
- **Evidence:** Master Packet §§9.83–9.96; DB_TEST_003 gap plan and DB_DES_011 BANK Stage5 draft; DB_DES_006; DB_IMPL_001 canonical Writer report; DB_EXIT_001; W0–W7 reports and current source/owner-run evidence.
- **Changed files:** W8 report; DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md; DB_DES_006_CODAL_CANONICAL_INGESTION_PIPELINE.md; DB_EXIT_001_FINAL_ASSESSMENT.md; Master Packet Task026/Task019/Task020 descriptions; TASK_CHECKLIST_REGISTER; Work Log.
- **Verification boundary:** Static source/document reconciliation only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database actions were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed W8 Discovery and current-source crosswalk for Tasks 026/019/020. Reconciled canonical Excel writer and opt-in Stage5/6 bridges, corrected stale report statements, recorded 420/366 owner test evidence as fixture-only, reassessed all ten exit criteria as PARTIAL, and consolidated W5/W6/migration/caller/legacy owner gates. Documentation/source crosswalk Delivery was completed; production semantic/template approvals and installed-target evidence remain absent. | Current source and tests; DB_TEST_003, DB_DES_006, DB_IMPL_002, DB_EXIT_001; W4/W5/W6/W7 reports; Master Packet. | NOT BASELINED — compatible authoritative AC denominator unavailable |
| 2026-12-13 | Completed W8 current-source reconciliation: G1 code/test and G6 closed; G2 semantic BANK Stage5 mapping remains open behind fail-closed guard; tracked gap subscore updated to 7/8 code/test only. Canonical Excel writer is present but CODAL-specific caller integration remains unproven. All ten global exit criteria remain PARTIAL. | Master Packet §§9.89–9.96; DB_TEST_003/DB_DES_006/DB_EXIT_001 addenda. | NOT BASELINED — no formal numbered Task AC denominator |
| 2026-12-13 | Registered Task 036 / DB-IMPL-001 as the previously unnumbered canonical database and Excel Writer implementation already recorded in Master Packet §§9.45–9.49. Added it to W8 because the canonical Writer, downstream bridge and final exit are one shared acceptance domain. Preserved PARTIAL status and existing dashboard counts. | Master Packet §§9.45–9.49; DB_IMPL_001 report; W0 reconciliation; TASK_CHECKLIST_REGISTER. | NOT BASELINED — no numbered Task AC denominator |
