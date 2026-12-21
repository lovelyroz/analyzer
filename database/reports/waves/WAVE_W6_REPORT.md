# W6 — Shared BANK Template and Excel Adapter

**State:** OPEN — SOURCE AUDIT COMPLETE; DELIVERY BLOCKED BY OWNER TEMPLATE / SEMANTIC EVIDENCE  
**Member Tasks:** 016, 033  
**Purpose:** Complete approved shared Template, semantic/temporal mapping and independent workbook acceptance.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **66.7% — 10 / 15 ACs met** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 0 / 5 |
| Reconcile checklist | 0 / 6 |
| Task AC inventory | Authoritative Master Packet §1.3: Task 016 = 4/7; Task 033 = 6/8. Pooled W6 baseline = 10/15 ACs met (66.7%).

**Calculation rule:** W6 is baselined because both member Task denominators are authoritative in Master Packet §1.3: 7 + 8 = 15 ACs. Current accepted ACs are 4 + 6 = 10; Wave acceptance = 10/15 = 66.7%. The three administrative stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 016 | PARTIAL | 4 / 7 (57.1%) | Master Packet §1.3 | Reader→Matcher→Candidate→Admission; scoped shared-BANK catalog/lifecycle and Writer FK; explicit evidence-backed period groups; owner-run regression evidence. Remaining: owner-approved real shared template, complete semantic/temporal mapping and approval, independent later-period workbook acceptance. Financial-statement CSV is excluded from canonical financial ingestion V1 by delegated decision D2; if an authoritative AC requires it, it remains unaccepted until formal Master Packet reconciliation. |
| 033 | PARTIAL | 6 / 8 (75.0%) | Master Packet §1.3 | 17 tables/15 subtables/94 anchors/60 spans, 17-header crosswalk, shared catalog mapping, merged-range fingerprint matching, exact 60-span DRAFT batch and owner-run tests. Remaining: semantic mapping/approval and independent later-period workbook acceptance. Financial-statement CSV is excluded from canonical financial ingestion V1; this does not close an AC that may explicitly require CSV. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles, formal PARTIAL statuses and the 7/8 AC denominators in Master Packet §1.3.
- [x] Reconcile Task 016's seven criteria and Task 033's eight criteria against DB-ING-003/006 and Master Packet §§9.105, 9.146–9.152.
- [x] Verify W5 semantic mapping is a hard Delivery dependency; W6 structural discovery can proceed, but no semantic mapping or template approval can be inferred.
- [x] Inventory source identity, candidate definition, shared BANK catalog/lifecycle, matcher, extraction spans, writer integration and owner-run test evidence.
- [x] Classify all residuals: owner-approved template, semantic mapping/approval, independent later-period workbook and financial CSV contract.
- [x] Freeze W6 acceptance baseline: 10/15 ACs met = 66.7%; owner request package consolidated.

## DELIVERY checklist
- [ ] Execute the complete frozen Wave Contract as one coordinated batch.
- [x] Verify each finding against current source before changing anything.
- [x] Complete all independently executable in-scope outcomes together; current source already contains the shared BANK catalog/lifecycle, deterministic matcher, period-group adapter and canonical Writer enforcement. No source change was justified without owner-approved source revision and semantic mappings.
- [x] Review current source diff/scope boundaries and regression risks; no implementation diff was warranted.
- [x] Provide the consolidated owner-run regression command below; do not run owner-reserved tests.

## RECONCILE checklist
- [x] Update Task evidence and W4/W6 residual separation in گزارش موج مربوط در `reports/waves/`.
- [x] Preserve Task percentages; no new AC evidence changes the authoritative 4/7 and 6/8 counts.
- [x] Reconcile pooled Wave acceptance: (4 + 6) / (7 + 8) = 10/15 = 66.7%; unchanged.
- [x] Reuse the already recorded owner-run regression evidence (§9.105/§9.146–§9.152); no new test run was supplied or required because source was unchanged.
- [x] Record residual owner decisions, evidence requests and CSV V1 exclusion.
- [x] Formal Task status/AC unchanged because owner approval evidence is absent; DB-WL-113 appended.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 016 / 033 | Confirm the exact owner-approved common BANK workbook/template revision. Current candidate hash is 552667…; other historical annotation artifacts record 95f94… and 69186…. Confirm whether those are superseded revisions or distinct source packages; do not choose by preference. | Real shared Template registration and approval. | Owner decision required |
| 016 / 033 | Approve the exact 17 table bounds, 15 partitions, 94 header anchors, 60 extraction spans and merged-range fingerprint contract for the authenticated source revision. | Production TemplateVersion / Matcher acceptance. | Owner approval required |
| 007 / 022 / 023 → 016 / 033 | Resolve semantic Metric/Dimension, unit, currency, scale, period, duration_basis and reconciliation mapping; DB-ING-010/011 still has zero Metric IDs and the JSON update remains blocked. | Semantic/temporal mapping and canonical ingestion. | W5 owner gate |
| 016 | Financial-statement CSV is excluded from canonical financial ingestion V1. Market/FX CSV remains a separate input domain. If the authoritative Task 016 AC explicitly requires financial CSV, keep that criterion unaccepted/deferred until the Master Packet is explicitly reconciled; do not invent a CSV contract. | Task 016 CSV criterion, if present in its authoritative AC. | Technical scope decision recorded; no AC closed |
| 016 / 033 | Provide an authenticated independent later-period BANK workbook and source/revision metadata for drift and end-to-end adapter→writer acceptance. | Final two criteria across both Tasks. | Owner evidence required |

## Delegated technical decisions (2026-12-13)

See [W6 delegated technical decisions](W6_DELEGATED_TECHNICAL_DECISIONS_2026-12-13.md) for the full decision record. In summary: the current candidate hash is the structural review baseline only (not production approval); financial-statement CSV is out of canonical financial ingestion V1; semantic/temporal mapping remains evidence-driven and fail-closed; approved mappings remain versioned/immutable; protected candidate JSON is not rewritten; and independent later-period workbook evidence remains mandatory. None of these decisions increases accepted ACs.

## Existing owner-run verification evidence

- Task 016: owner-reported focused adapter/catalog tests and full project suite (2287 passed in 51.32s, 2026-12-07; Master Packet §9.105/§9.146). These are fixture regression evidence, not real workbook acceptance.
- Task 033: owner-reported merged-range matcher suite (59 passed, §9.150) and exact 60-span DRAFT batch registration suite (60 passed, §9.152). These use isolated test DB fixtures and do not create an operational DRAFT or approval.
- No rerun is claimed by the agent. New owner output is required only if the current source revision changes or the owner requests re-verification.

## Evidence and changed files
- **Evidence:** Master Packet §1.3 and §§9.105, 9.146–9.152; DB-ING-003/006; DB-ING-004/005/009/010/011; current shared-BANK catalog, matcher, adapter, lifecycle and canonical writer source.
- **Changed files in this documentation batch:** W6 report, delegated decision record, and DB Work Log. No Task Checklist Register, Master Packet, source, workbook, candidate JSON, template catalog, schema, migration or database changed.
- **Verification boundary:** Static document/source review only. No XLSX/CSV workbook was opened by the agent, no tests were run, and no operational database was accessed.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed W6 Discovery and baselined authoritative acceptance: Task 016 4/7, Task 033 6/8, pooled 10/15 = 66.7%. Delivery remains blocked by owner-approved template identity/geometry, W5 semantic approval, CSV scope decision and independent later-period workbook. | Master Packet §1.3; DB-ING-003/006 and current candidate evidence. | 66.7% acceptance; Discovery 6/6; Delivery not started |

| 2026-12-13 | Recorded delegated technical decisions: structural candidate baseline only; financial-statement CSV excluded from canonical financial V1; semantic/temporal mapping remains fail-closed and versioned; protected candidate JSON preserved; independent later-period workbook remains required. W6 progress unchanged. | W6 delegated decision record; architecture and DB-DES/DB-ING evidence listed therein. | 66.7% acceptance; no AC closed |


## W6 coordinated current-source delivery audit — 2026-12-16

A coordinated read-only source audit was completed across the persistent template repository, lifecycle service, Excel adapter, canonical Writer, shared BANK ORM model and existing matcher/adapter/catalog tests.

Verified current implementation:
- TemplateCatalogRepository resolves the BANK INDUSTRY scope by industry and report type and deliberately has no company-scoped fallback; company identity/approval is still checked independently.
- Draft creation is industry-scoped for BANK and rejects non-BANK scope; lifecycle approval binds the industry, report type, template, version and template hash, and checks active industry binding/approval.
- The adapter consumes the persistent approved template, verifies the source workbook hash, supports explicit period-assignment groups against template-owned coordinates, and leaves persistence to the Writer.
- The canonical Writer independently validates BANK company/industry identity, approved shared template/version/hash, template approval reference, metric/dimension bindings and fiscal-period rules before persistence.
- Existing tests cover synthetic matching, fail-closed ambiguity/unapproved templates, persistent catalog/lifecycle, adapter-to-admission and Writer/readback paths. They are fixture evidence, not owner approval of a real workbook/template.

No source defect was established by this pass, so no speculative code change or new test was added. This is a source audit, not a new test run, workbook review or production approval.

**W6 remains 10/15 ACs met = 66.7%; Tasks 016 and 033 remain PARTIAL (4/7 and 6/8).** Delivery is still blocked by owner confirmation of the authenticated common workbook revision and exact geometry, W5 semantic/temporal Metric/Dimension approval, and an independent later-period workbook. Financial-statement CSV remains excluded from canonical financial V1 per the recorded decision; no CSV contract or AC closure is inferred.

The consolidated owner command remains the one above in this report. Re-run only if the relevant source revision changes or the owner requests regression confirmation.