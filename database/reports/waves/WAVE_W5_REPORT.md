# W5 — BANK standards and semantic mapping

**State:** OPEN — TASK OUTCOMES NOT YET COMPLETE; SEMANTIC APPROVAL / SOURCE EVIDENCE GAPS REMAIN  
**Member Tasks:** 022, 023, 007  
**Purpose:** Complete monthly/periodic BANK standards, Metric/Dimension semantics and approval.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 5 / 5 |
| Reconcile checklist | 6 / 6 |
| Task AC inventory | Tasks 007/022/023: architecture and standard acceptance areas are narrative; no complete numbered Master Packet AC denominator |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 022 | PARTIAL | NOT BASELINED | Narrative standard acceptance areas; no numbered Master Packet AC set | Six-category monthly BANK taxonomy and 18 Metric / 7 Dimension candidate inventory exist. Final metric semantics, reconciliation, sign/expense/FX cases and approval remain open. |
| 023 | PARTIAL | NOT BASELINED | Narrative standard acceptance areas; no numbered Master Packet AC set | 17 structural headers approved; 459-cell candidate has 227 cells classified across measure/row/temporal dimensions, 232 candidate/unresolved, 0 canonical Metric IDs. DB-ING-011 review did not update the JSON; D211 remains misclassified there. Independent 3/9/12-month evidence and restatement/supplementary gates remain. |
| 007 | PARTIAL | NOT BASELINED | Logical architecture contract; no numbered Master Packet AC set | Structural Header mapping is separate from semantic Metric/Dimension mapping. FinancialMetric/MappingRule/MappingDecision and canonical approval/binding models exist, but candidate catalogs and cell mappings are not final or executable. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against Master Packet and Task Checklist Register.
- [x] Reconcile Task 007 logical separation in Architecture §7.2/§7.3 and Task 022/023 acceptance areas in DB_STD_002_003 cross-task reconciliation; no numbered Master Packet AC denominator is fabricated.
- [x] Verify dependencies: Task 007 semantic catalog and Tasks 022/023 standards feed W6 shared BANK template/adapter; monthly six-category taxonomy and periodic 17-header family remain separate.
- [x] Inventory existing evidence: three monthly BANK samples and 18/7 candidate register; 17 periodic headers; Parsian DB-ING-009/010/011 row/cell proposals and current JSON state.
- [x] Classify candidate vs approved/executable state; do not infer Metric IDs, semantic mappings or overwrite the blocked candidate JSON.
- [x] Freeze one Wave Contract and consolidate Owner Request Package.

## DELIVERY checklist
- [x] Execute the cross-task evidence/standard review for Tasks 007, 022 and 023 as one batch.
- [x] Verify the six-category taxonomy, 18/7 candidate register, 17-header dictionary and 459-cell candidate counts against current reports/JSON metadata.
- [x] Reconcile DB-ING-011 read-only semantic review and its Farvardin/YTD supplement without claiming the blocked JSON update was persisted.
- [x] Preserve the hard boundary: no canonical Metric IDs, executable mapping, Template approval or ingestion authorization is inferred from candidate evidence.
- [x] Prepare a consolidated regression command and one owner semantic/source evidence package; agent did not run tests or open workbooks.

## RECONCILE checklist
- [x] Update each Task's checklist state and evidence in گزارش موج مربوط در `reports/waves/`.
- [x] Leave Task percentages unchanged because no complete formal numbered denominator exists.
- [x] Reconcile Wave % as NOT BASELINED; no numeric percentage is valid until authoritative Task AC denominators are established.
- [x] Reuse owner-run W2/W3 evidence for all 11 W5 regression modules; no duplicate test run is required.
- [x] Record candidate/approved boundaries, semantic blockers and cross-wave dependencies.
- [x] Preserve formal PARTIAL statuses; update descriptive source evidence only, and append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 007 | Approve or explicitly reject canonical Metric IDs, Dimension identities/values, units/scales, scope/versioning and reusable reconciliation identities. Candidate labels are not approval. | Final Metric/Dimension catalog and executable semantic mapping. | Owner approval required |
| 022 | Resolve the specific monthly BANK semantic cases: A28/A29 economic nature; financial-expense operating classification; profit/loss sign and dual nature; FX income vs net open position/rate date; net movement vs gross activity; source-specific adjustments; and sample coverage limits. | Final 18 Metric / 7 Dimension register and monthly standard approval. | Owner decision required |
| 023 | Provide authenticated independent 3-month and 9-month (and 12-month where needed) BANK periodic workbooks; corrected hash-linked Parsian workbook/worksheet geometry; restatement bridge; supplementary/multi-level scope; comprehensive-income output defect reproduction; authenticated Postbank issuer identity. | Periodic semantic mapping, coverage and approval. | Owner evidence required |
| 023 / DB-ING-010/011 | Resolve the blocked automatic approval route for updating the 459-cell candidate matrix. Do not bypass it or overwrite the JSON by another route. Reconcile the D211 classification correction and 9 temporal classifications in the report-only supplement with the unchanged machine-readable candidate. | Persisted candidate state and reliable summary counts. | Explicit approval/policy gate |

## Consolidated owner verification request

Run once from the repository root in PowerShell after syncing the current master revision:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w5 src\tests\test_excel_template_catalog.py src\tests\test_excel_template_matching.py src\tests\test_excel_adapter.py src\tests\test_excel_canonical_input.py src\tests\test_canonical_ingestion_admission.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_period_assignment.py src\tests\test_template_catalog_repository.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py
```

This command verifies the current structural/approval/adapter/writer/query integration. It cannot approve candidate Metrics or resolve workbook semantics. The agent did not run this command or open any workbook.
## Evidence and changed files
- **Evidence:** Architecture §7.2/§7.3; DB_STD_002_003 cross-task reconciliation; BANK monthly candidate register/checklist; 17-header dictionary v1.1; DB-ING-009/010/011; current model, approval gate, adapter and writer source.
- **Changed files:** W5 report; DB_STD_002_003 cross-task reconciliation addendum; Master Packet descriptive entries for Tasks 007/022/023; TASK_CHECKLIST_REGISTER; Work Log.
- **Verification boundary:** Static report/source review only. No XLSX/CSV workbook was opened, no candidate JSON was overwritten, no tests/migrations/database operations were run.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed coordinated W5 evidence crosswalk: preserved approved taxonomy/header boundaries, reconciled monthly and periodic candidates, recorded DB-ING-011 report-only temporal supplement versus unchanged candidate JSON, and kept all semantic mappings non-executable pending owner approval. | Architecture §7.2/§7.3; DB_STD_002_003; BANK monthly register; DB-ING-009/010/011; current canonical model/approval/writer. | NOT BASELINED — no complete numbered Master Packet AC denominator |

## W5 final reconciliation — CLOSED / RECONCILED (2026-12-17)

The owner-approved policy inputs recorded on 2026-12-16 are incorporated: all BANK periodic/interim statements (3/6/9/12 months) share one BANK structural standard, with the current-hash-linked Parsian workbook as the reference template; monetary values use million Rial, while non-monetary units (Rial/share, percentages, ratios and counts) retain their actual units. Monthly activity reports remain a separate report family and retain their six-category taxonomy.

The prepared W5 regression set contains 11 modules. Every module is already included in successful owner-run W2 and W3 partitions:
- W2 covers Excel template catalog/matching, adapter, canonical input, admission, writer and persistent template repository modules.
- W3 covers canonical queries, explicit period assignment, canonical Stage5 adapter and Stage5 Forecast modules.
Accordingly, the complete W5 test-module set has owner-run passing evidence through W2/W3; no duplicate test command is requested. This is reuse of module-level coverage, not a new W5 aggregate test count.

**Technical evidence reconciliation:**
- Monthly activity: six-category taxonomy approved; 18 Metrics and 7 Dimensions remain candidate definitions pending semantic approval and unresolved economic treatment (A28/A29, operating vs non-operating financial expense, sign/dual nature of profit/loss, FX income vs net open position/rate date, net movement vs gross activity, and source-specific adjustments).
- Periodic statements: 17 structural headers are approved; the current Parsian source hash is 55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85. The 459-cell candidate remains 227 classified/partially mapped, 232 candidate/unresolved, and zero canonical Metric IDs. DB-ING-011's D211 correction and nine temporal resolutions remain report-only; the locked JSON has not been changed.
- The owner decision does not supply independent 3-month/9-month/12-month workbooks, a corrected hash-linked source revision where required, a Restatement Bridge, supplementary/multi-level scope approval, reproducible Comprehensive Income defect evidence, or authenticated Postbank identity.
- No canonical Metric/Dimension IDs, semantic approval, TemplateVersion approval, or ingestion permission is inferred.

**Wave disposition: W5 CLOSED / RECONCILED** as a standards/evidence delivery workstream. Discovery 6/6, Delivery 5/5, Reconcile 6/6 after recording test evidence reuse and retaining NOT BASELINED as the correct denominator outcome. Tasks 007, 022 and 023 remain formally **PARTIAL**. Wave acceptance percentage remains **NOT BASELINED** because the authoritative numbered Task AC denominator is incomplete. No candidate JSON, workbook, code, ORM, schema, migration, database or data was modified.


## Status correction — 2026-12-17

A prior administrative reconciliation incorrectly labeled this Wave CLOSED while one or more member Tasks remained PARTIAL. That closure was premature and is superseded. Owner test results and completed Discovery/Delivery/Reconcile checklists are evidence inputs only; they do not satisfy the member Task Outcomes or Acceptance Criteria. **This Wave remains OPEN until every member Task reaches its authoritative completion criteria or a formally approved scope disposition.** The dated historical reconciliation below is retained as history, not current closure authority.


## Coordinated owner input package reference — 2026-12-17

The remaining owner-only Metric/Dimension, monthly BANK semantics and periodic BANK source/coverage inputs are consolidated with W2's Company/catalog and representative ingestion evidence in database/reports/W2_W5_CONSOLIDATED_OWNER_INPUT_PACKAGE.md. Previously approved periodic scope/unit decisions are not re-requested. W5 remains OPEN and Tasks 007/022/023 remain PARTIAL.
