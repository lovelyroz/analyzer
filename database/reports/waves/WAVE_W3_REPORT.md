# W3 — Report/Period/PIT/atomicity

**State:** DELIVERY COMPLETE — OWNER EVIDENCE / VERIFICATION PENDING  
**Member Tasks:** 002, 004, 008, 010  
**Purpose:** Align Report, ReportVersion, FinancialPeriod, Fact-level period, PIT and atomicity contracts with current consumers.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 5 / 5 |
| Reconcile checklist | 4 / 6 |
| Task AC inventory | Tasks 002/004: narrative audit scopes; Task 008: logical acceptance paragraph and open gates; Task 010: 10 contract criteria in DB-DES-005 §11, not a numbered Master Packet AC register |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 002 | PARTIAL | NOT BASELINED | Narrative audit scope; no numbered AC set | Legacy FinancialPeriod/Report still use a single Gregorian period; canonical Excel facts have per-fact Jalali periods. Full consumers, real fiscal calendars and direct-SQL period validation remain open. |
| 004 | PARTIAL | NOT BASELINED | Narrative audit scope; no numbered AC set | Canonical path now has cutoff-first quality ranking and tie rejection; legacy PIT readers and CODAL writer remain non-conformant. Canonical per-Report grouping and UNKNOWN metadata representation need verification. |
| 008 | PARTIAL | NOT BASELINED | DB-DES-003 logical acceptance paragraph; no formal numbered Master Packet denominator | Explicit per-coordinate period assignment and canonical per-fact period persistence exist. Direct-SQL Jalali leap/day constraints, fiscal-calendar evidence, legacy coexistence and consumer parity remain open. |
| 010 | PARTIAL | NOT BASELINED | DB-DES-005 §11 lists 10 contract acceptance requirements; no formal numbered Master Packet AC register | Market/FX and Excel canonical paths now use durable STARTED and whole-batch transactions; legacy CODAL STARTED durability/replay/chronology and Share/CorporateAction audit boundaries remain open. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against the current Master Packet and Task Checklist Register.
- [x] Reconcile available task scopes: DB-AUD-002 and DB-AUD-004 narrative audit entries; DB-DES-003 logical period contract; DB-DES-005 §11 ten contract requirements. No Master Packet numbered AC denominator was invented.
- [x] Verify dependencies and shared source areas: 002/008 share period identity; 004 depends on both report and period semantics; 010 shares ReportVersion/ingestion writer boundaries. Read-only review can be batched; no shared mutable-resource conflict blocks Discovery.
- [x] Map current source, historical reports, owner-run test evidence and owner-only inputs; distinguish canonical Excel path from legacy CODAL/Normalized path.
- [x] Classify current implementation gaps versus historical report statements superseded by current source.
- [x] Freeze the read-only Wave Contract and consolidate the Owner Request Package.

## DELIVERY checklist
- [x] Execute the frozen source crosswalk as one coordinated batch across Tasks 002, 004, 008 and 010.
- [x] Verify each current finding against models, services, queries, adapters, tests and lineage definitions.
- [x] Update the four supporting audit/design/test reports with dated current-source amendments; preserve formal PARTIAL statuses.
- [x] Review the documentation diff and keep legacy schema, migrations, data and owner-only DB evidence out of scope.
- [x] Prepare one consolidated owner-run command; do not run owner-reserved tests.

## RECONCILE checklist
- [x] Update each Task's checklist state and current evidence in TASK_CHECKLIST_REGISTER.md.
- [x] Leave Task percentages unchanged because formal numbered denominators are not established for all members.
- [ ] Recalculate Wave % using the pooled-AC formula after authoritative denominator reconciliation.
- [ ] Record owner-run output and verification date when supplied; command is prepared below.
- [x] Record residual blockers, settled owner decisions and legacy/current path boundaries.
- [x] Preserve all formal PARTIAL statuses; no Master Packet status change is justified, and append one coordinated Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 002 / 008 | Owner-run read-only evidence for legacy and canonical period tables, Company fiscal-calendar rows and relevant counts; approved source/revision evidence for representative multi-period workbook mappings. | Physical period parity, fiscal-calendar validation and direct-SQL acceptance. | Owner evidence required |
| 004 | Sanitized report/version identity inventory with publication time, audit/restatement status, stable source IDs and source fingerprints; no sensitive raw rows required. | Legacy/canonical PIT and replay acceptance. | Owner evidence required |
| 010 | Owner-run focused test output for the command below, plus explicit disposition of whether manual ShareHistory is an IngestionRun unit and any CorporateAction ingestion path. | Atomicity/retry/audit acceptance across all in-scope services. | Owner evidence required |
| 002 / 004 / 010 | No migration, legacy Report period nullability change, CODAL writer rewrite or operational DB access is authorized by this audit Wave. | Any schema/data implementation beyond audit. | Explicit scope boundary |

## Consolidated owner verification request

Run once from the repository root in PowerShell after syncing the current master revision:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py
```

This single command covers explicit period assignment, canonical writer/readback, canonical and legacy PIT/forecast consumers, CODAL replay, Market/FX whole-batch atomicity, and Share-history behavior. It does not replace owner-supplied installed-schema, fiscal-calendar or real report/version evidence. The agent did not run this command.
## Evidence and changed files
- **Evidence:** DB-AUD-002 temporal workbook audit; DB-DES-003 period contract; DB-DES-005 atomicity contract; DB-AUD-003/004 owner decisions and PIT audit; DB_TEST-002 owner-run test history; current period models, assignment adapter, canonical/legacy queries, CODAL/Market/FX/Excel services and focused tests.
- **Changed files:** W3 report; DB_DES_003_REPORT_PERIOD_CONTRACT.md; DB_DES_005_INGESTION_ATOMICITY_CONTRACT.md; DB_AUD_003_004_ENTITY_REPORT_PIT_AUDIT_2026-11-19.md; DB_TEST_002_INGESTION_PIT_TESTS.md; TASK_CHECKLIST_REGISTER.md; Work Log.
- **Verification boundary:** Static source/document review only. No tests, migrations, SQLite/PRAGMA or operational database actions were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed coordinated W3 source crosswalk and current-source amendments: per-Fact Jalali period path, canonical-vs-legacy PIT selection, and Market/FX/Excel-vs-CODAL atomicity boundaries. Formal Task statuses remain PARTIAL. | DB-DES-003/005, DB-AUD-003/004, DB_TEST-002 addenda; current model/service/query/test source. | NOT BASELINED — no complete formal numbered AC denominator for all members |

## Governing prompt protocol registration — 2026-12-14

The permanent project Wave protocol is registered in `database/PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md` and linked from the Master Packet and Wave Plan. W2 owner verification is currently in progress per the active execution instruction; its command, implementation and report state are preserved. W3 is the next Wave in the ordered plan, but its report already records DELIVERY COMPLETE and the consolidated owner command is awaiting owner execution. Therefore no new W3 delivery prompt is eligible: doing so would repeat completed agent work. The W3 report still has no complete authoritative AC denominator for all member Tasks, so acceptance remains NOT BASELINED. After the W2 run completes, the owner may run the existing W3 command; only an owner-reported actionable failure can trigger the single consolidated corrective prompt allowed by the protocol. No W2/W3 test was run in this registration task; no formal Task or Wave status changed.
