# W6 — Shared BANK Template and Excel Adapter

**State:** DISCOVERY COMPLETE — DELIVERY BLOCKED BY OWNER TEMPLATE / SEMANTIC EVIDENCE  
**Member Tasks:** 016, 033  
**Purpose:** Complete approved shared Template, semantic/temporal mapping and independent workbook acceptance.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **66.7% — 10 / 15 ACs met** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 0 / 6 |
| Reconcile checklist | 0 / 5 |
| Task AC inventory | Authoritative Master Packet §1.3: Task 016 = 4/7; Task 033 = 6/8. Pooled W6 baseline = 10/15 ACs met (66.7%).

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 016 | PARTIAL | 4 / 7 (57.1%) | Master Packet §1.3 | Reader→Matcher→Candidate→Admission; scoped shared-BANK catalog/lifecycle and Writer FK; explicit evidence-backed period groups; owner-run regression evidence. Remaining: owner-approved real shared template, complete semantic/temporal mapping plus financial CSV contract, independent later-period workbook acceptance. |
| 033 | PARTIAL | 6 / 8 (75.0%) | Master Packet §1.3 | 17 tables/15 subtables/94 anchors/60 spans, 17-header crosswalk, shared catalog mapping, merged-range fingerprint matching, exact 60-span DRAFT batch and owner-run tests. Remaining: semantic mapping/approval and independent later-period workbook acceptance. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles, formal PARTIAL statuses and the 7/8 AC denominators in Master Packet §1.3.
- [x] Reconcile Task 016's seven criteria and Task 033's eight criteria against DB-ING-003/006 and Master Packet §§9.105, 9.146–9.152.
- [x] Verify W5 semantic mapping is a hard Delivery dependency; W6 structural discovery can proceed, but no semantic mapping or template approval can be inferred.
- [x] Inventory source identity, candidate definition, shared BANK catalog/lifecycle, matcher, extraction spans, writer integration and owner-run test evidence.
- [x] Classify all residuals: owner-approved template, semantic mapping/approval, independent later-period workbook and financial CSV contract.
- [x] Freeze W6 acceptance baseline: 10/15 ACs met = 66.7%; owner request package consolidated.

## DELIVERY checklist
- [ ] Execute the complete frozen Wave Contract as one coordinated batch.
- [ ] Verify each finding against current source before changing anything.
- [ ] Complete all independently executable in-scope outcomes together.
- [ ] Review full diff, scope boundaries and regression risks.
- [ ] Provide exact owner-run test commands; do not run owner-reserved tests.

## RECONCILE checklist
- [ ] Update each Task's checklist state and evidence in TASK_CHECKLIST_REGISTER.md.
- [ ] Update Task % only from complete, authoritative AC denominators and verified evidence.
- [ ] Recalculate Wave % using the documented pooled-AC formula.
- [ ] Record exact owner test command/output and verification date, if supplied.
- [ ] Record residual blockers, owner decisions and out-of-scope backlog.
- [ ] Reconcile formal status/AC in Master Packet only when justified; append one Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 016 / 033 | Confirm the exact owner-approved common BANK workbook/template revision. Current candidate hash is 552667…; other historical annotation artifacts record 95f94… and 69186…. Confirm whether those are superseded revisions or distinct source packages; do not choose by preference. | Real shared Template registration and approval. | Owner decision required |
| 016 / 033 | Approve the exact 17 table bounds, 15 partitions, 94 header anchors, 60 extraction spans and merged-range fingerprint contract for the authenticated source revision. | Production TemplateVersion / Matcher acceptance. | Owner approval required |
| 007 / 022 / 023 → 016 / 033 | Resolve semantic Metric/Dimension, unit, currency, scale, period, duration_basis and reconciliation mapping; DB-ING-010/011 still has zero Metric IDs and the JSON update remains blocked. | Semantic/temporal mapping and canonical ingestion. | W5 owner gate |
| 016 | Decide whether canonical financial CSV input is in scope and, if yes, provide an explicit source row/period/provenance contract. Market OHLC CSV is not a financial CSV contract. | Task 016 CSV criterion. | Owner decision required |
| 016 / 033 | Provide an authenticated independent later-period BANK workbook and source/revision metadata for drift and end-to-end adapter→writer acceptance. | Final two criteria across both Tasks. | Owner evidence required |

## Existing owner-run verification evidence

- Task 016: owner-reported focused adapter/catalog tests and full project suite (2287 passed in 51.32s, 2026-12-07; Master Packet §9.105/§9.146). These are fixture regression evidence, not real workbook acceptance.
- Task 033: owner-reported merged-range matcher suite (59 passed, §9.150) and exact 60-span DRAFT batch registration suite (60 passed, §9.152). These use isolated test DB fixtures and do not create an operational DRAFT or approval.
- No rerun is claimed by the agent. New owner output is required only if the current source revision changes or the owner requests re-verification.

## Evidence and changed files
- **Evidence:** Master Packet §1.3 and §§9.105, 9.146–9.152; DB-ING-003/006; DB-ING-004/005/009/010/011; current shared-BANK catalog, matcher, adapter, lifecycle and canonical writer source.
- **Changed files:** W6 report and Task Checklist Register only; no source, workbook, candidate JSON, template catalog, schema, migration or database changed.
- **Verification boundary:** Static document/source review only. No XLSX/CSV workbook was opened by the agent, no tests were run, and no operational database was accessed.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed W6 Discovery and baselined authoritative acceptance: Task 016 4/7, Task 033 6/8, pooled 10/15 = 66.7%. Delivery remains blocked by owner-approved template identity/geometry, W5 semantic approval, CSV scope decision and independent later-period workbook. | Master Packet §1.3; DB-ING-003/006 and current candidate evidence. | 66.7% acceptance; Discovery 6/6; Delivery not started |
