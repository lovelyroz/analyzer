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


## Absorbed source reports — BANK semantic mapping foundations

The complete design/decision reports below are consolidated verbatim as W5 evidence. Drafts and proposals remain drafts unless an explicit owner decision and Master Packet acceptance says otherwise; they do not independently authorize production semantic mapping or catalog admission.


---

### Absorbed: DB_DES_011_CANONICAL_BANK_STAGE5_INPUT_CONTRACT_DRAFT.md

# DB-DES-011 — Canonical BANK Stage 5 Input Contract (Technical Draft)

**Status:** TECHNICAL DRAFT — NOT OWNER-APPROVED; NO PRODUCTION MAPPING OR APPROVAL CREATED  
**Date:** 2026-12-06  
**Scope:** BANK only; reconciliation of the locked Stage 5 BANK engine with the opt-in Canonical read adapter.  
**Purpose:** Identify the complete Stage 5 BANK runtime input surface and the evidence required before implementing production bindings.

## 1. Executive finding

The current Canonical Stage 5 adapter is not yet a complete BANK adapter.

- `src/forecast/canonical_adapter.py` requires exactly four generic keys: `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, `TOTAL_EQUITY`.
- `src/forecast/service.py::_to_context` translates those keys to generic revenue/profit/equity context names.
- The BANK branch in `src/forecast/engine.py` consumes a different, specialized context: NII baseline/growth, NII-to-net-profit conversion or forecast net profit, equity, NPL, NIM, loan/deposit growth, and weighted shares.
- Canonical mode rejects `extra_facts` and a caller `share_count` override. Thus the specialized BANK inputs cannot be supplied through the legacy override path.
- The locked `05_Stage5_Forecast_Engine.md` defines the BANK chain as Loans/Deposits → NII/NIM → Net Profit → EPS → ROE, not the generic non-financial Revenue → Operating Margin → Operating Profit chain.

This is a real contract mismatch, not merely a missing approval row for the four generic keys. No production BANK Stage 5 mapping should be enabled until the specialized input contract is complete.

## 2. Evidence inspected

1. `05_Stage5_Forecast_Engine.md`, §11: BANK forecast architecture and allowed context/drivers.
2. `src/forecast/engine.py`, BANK branch: actual context keys read by the engine.
3. `src/forecast/service.py`: canonical-mode guards, four-key canonical adapter call, generic context construction, and prohibition on legacy overrides.
4. `src/forecast/canonical_adapter.py`: exact four-key Stage 5 binding allowlist.
5. `src/scripts/seed_data.py`: generic base metrics and their `value_type` / `flow_or_stock`; seed is not semantic approval.
6. `database/reports/BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md`: provisional bank report taxonomy and source-header candidates.
7. `database/reports/BANK_SAMAN_LOANS_METRIC_CATALOGUE_DRAFT.md` and `database/reports/BANK_SAMAN_DEPOSITS_METRIC_CATALOGUE_DRAFT.md`: source-specific draft loan/deposit metric candidates; both are explicitly drafts, not universal BANK approvals.
8. `src/kpi/canonical_adapter.py`: Stage 6's five-key input boundary is separate and does not supply Stage 5 automatically.

## 3. Engine input inventory and current readiness

| BANK engine context key | Role in BANK forecast | Current canonical supply | Required evidence / unresolved semantics |
|---|---|---|---|
| `base_nii` | Latest NII baseline | **Absent** from the four-key Canonical Stage 5 contract | Exact NII definition; source report/header(s); included/excluded income and expense components; period and dimension selector; actual vs forecast |
| `baseline_nii_growth` | Historical growth baseline for NII | **Absent**; no canonical NII series is loaded | Comparable historical NII observations; standalone/YTD transformation; fiscal alignment; growth method and minimum history |
| `bank_net_profit_nii_conversion` | Converts NII to net profit if direct forecast net profit is absent | **Absent**; not derived in the current Canonical service | Whether this ratio is an approved model relationship; same-period NII and net-profit definitions; sign/zero denominator behavior; consolidated/separate basis |
| `forecast_net_profit` | Optional direct forecast net-profit input | Not supplied by current Canonical actual-fact path | Whether Stage 5 may consume a reported PLAN/FORECAST scenario as an input; scenario approval, horizon and publication cutoff; never substitute actual net profit silently |
| `beginning_equity` | Opening balance for ROE | Potentially derivable from earlier `TOTAL_EQUITY` observations | Exact consolidated/separate basis, dimension selector, instant date convention, nearest prior observation and PIT |
| `forecast_ending_equity` | Ending equity for ROE | Generic Canonical `TOTAL_EQUITY` is mapped to this name | Same equity identity/dimensions as opening balance; forecast-vs-actual role and target-date semantics |
| `npl_ratio` | Credit-quality context | No Stage 5 binding; Stage 6 has an `npl` key | NPL numerator/denominator, classification buckets, gross/net basis, unit/scale, dimensions and period; Stage 6 binding is not Stage 5 approval |
| `nim` | Net interest margin context/driver | No Stage 5 binding; Stage 6 has an `nim` key | Exact numerator, average earning-asset denominator, annualization and period convention; do not infer formula from label |
| `loan_growth` | Loan growth context/driver | No Stage 5 binding; Stage 6 has a `loan_growth` key | Opening/closing balance identities, loan classes, currency/dimensions, period alignment and growth definition |
| `deposit_growth` | Deposit growth context/driver | No Stage 5 binding; Stage 6 has a `deposit_growth` key | Opening/closing deposit balance identities, deposit classes, currency/dimensions, period alignment and growth definition |
| Weighted shares | EPS denominator | Canonical share-observation loader exists, but this is not equivalent to proving all share/corporate-action semantics | Effective-date coverage, PIT recorded-at, corporate actions, split/bonus/capital changes and weighted-average convention |
| Attributable net profit | EPS numerator | Current `NET_PROFIT` is not proof of attributable profit | Separate attributable metric or explicit approved equivalence; minority-interest treatment and consolidated/separate scope |

## 4. Source evidence: candidate only, not approval

### 4.1 Loan-side candidates

The source-specific draft catalogue identifies candidates including:
- `loan_balance` (opening and closing stock observations);
- `loan_disbursement_amount`;
- `loan_collection_amount`;
- `loan_income` (monthly and YTD forms).

The catalogue explicitly leaves unresolved the exact sign convention for collections, the accounting interpretation of some rows, correction lineage, and several dimensions. These candidates may support future loan growth or income analysis only after the relevant definitions and selectors are approved. They do not establish NII.

### 4.2 Deposit-side candidates

The source-specific draft catalogue identifies:
- `deposit_balance`;
- `deposit_receipt_amount`;
- `deposit_settlement_amount`;
- `deposit_interest_expense` (monthly and YTD forms).

The catalogue distinguishes corrected balances/expenses from pre-correction values and warns against double counting summary rows and detail rows. It does not by itself establish which expense components belong in NII or define NIM.

### 4.3 Periodic report candidates

The provisional periodic BANK taxonomy includes loan/deposit balances, income from facilities and deposits, financial costs, and other statement items. It also warns that detailed revenue tables can overlap with statement-level summaries. Therefore a formula such as “all loan income minus all deposit interest expense” must not be encoded from header names alone. Component scope, overlap, and reconciliation must first be approved.

## 5. Important separations

- Stage 6 keys `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl` belong to the Stage 6 KPI adapter contract. Their existence does not authorize Stage 5 bindings.
- Generic `REVENUE` and `OPERATING_PROFIT` are not aliases for NII or NIM.
- `NET_PROFIT` is not automatically attributable profit for EPS.
- `TOTAL_EQUITY` must use the same approved entity and dimension basis for beginning and ending observations.
- A loan/deposit balance is STOCK; disbursement, collection, income and expense are FLOW; NIM/NPL are ratios. They must not share value types, unit policies or temporal semantics by convenience.
- Actual, PLAN and FORECAST facts must remain distinct. The current Canonical Stage 5 reader's actual-fact behavior cannot silently consume a forecast scenario.
- No automatic aggregation across product, currency, borrower, depositor, or other dimensions is permitted.

## 6. Implementation sequence after semantic approval

1. Approve the BANK Stage 5 input dictionary and exact engine-key-to-canonical-metric relationships.
2. Approve each metric's source header/coordinates, company/report scope, accounting definition, entity basis, dimensions/selector, temporal kind and basis, unit/currency/scale, scenario policy, and PIT availability.
3. Approve any derived runtime relationships separately (NII growth, NII-to-net-profit conversion, NIM, loan/deposit growth). Record formula, comparability rules, missing/zero behavior and provenance requirements; do not persist derived analytics.
4. Extend the Canonical Stage 5 adapter with an explicit BANK-specific contract. Keep legacy default unchanged and do not permit generic revenue aliases to masquerade as NII.
5. Extend isolated tests through the real query → adapter → service → BANK engine boundary, including missing inputs, period mismatch, dimensions, scenarios, PIT, and provenance.
6. Obtain owner-run test evidence. Operational Migration/DB acceptance remains a separate authorization gate.

## 7. Current disposition

- G1: implementation and owner-run focused suite verified (419 passed in 22.89s); operational Migration not executed.
- G2: **OPEN**. Current generic four-key mapping does not supply the BANK engine's specialized NII-based input contract; semantic approvals are also absent.
- DB-IMPL-002 and Task 019 remain PARTIAL.
- This document is a technical draft only. It creates no production Metric, binding, approval, workflow, or database record.
- No production mapping, schema, migration, or operational database was changed while preparing this draft.


## 8. Source-to-engine traceability from the inspected BANK samples

This section narrows the source candidates using the actual structural report for the Parsian periodic workbook and the Saman monthly loan/deposit catalogues. It is a source-evidence crosswalk, not a production mapping. The Parsian report is an OOXML audit of one sample workbook; its structural review explicitly warns that report 3 and the corrected workbook package do not have proven byte-identical retained-sheet XML. The Saman catalogues are sample-specific drafts. Do not generalize either sample's coordinates to all banks.

### 8.1 NII / base_nii

| Source candidate | What the source actually says | Potential use | Current disposition |
|---|---|---|---|
| Parsian T01 A13 | «درآمد تسهیلات اعطایی و سپرده‌گذاری و اوراق بدهی» | Reported interest-income-side aggregate | Candidate only; includes debt securities and the source definition of components needs confirmation |
| Parsian T01 A14 | «هزینه سود سپرده‌ها» | Deposit interest-expense component | Candidate only; cannot assume it includes every interest-bearing funding cost |
| Parsian T01 A15 | «خالص درآمد تسهیلات و سپرده‌گذاری» | Closest explicit reported net-interest-like line | Do not alias directly to `base_nii` until owner/accounting definition confirms its scope against the engine's NII concept |
| Parsian T10 A314:A332 | Detail rows under «درآمد تسهیلات اعطایی» | Facility-income detail, potentially a reconciliation component | Not a standalone NII series: excludes deposit interest expense and may overlap the statement summary |
| Saman `loan_income` | Loan-income rows H/J/K/L; corrected YTD and monthly values are distinguished | Loan-income detail for that sample | Does not represent total bank NII; not interchangeable with Parsian summary or total interest income |

**Finding:** A15 is the nearest source-reported net line, but it cannot be equated to engine `base_nii` merely by label. The A13/A14 pair does not prove that A15 equals A13 minus A14 in all cases, nor that the expense side covers all relevant funding costs. T10 and Saman loan-income detail must not be added to A15; they may be component/detail views of overlapping reported income.

### 8.2 Loan balances / loan_growth / credit quality

| Source candidate | Evidence | Potential use | Limitation |
|---|---|---|---|
| Parsian T06 A240:A242 | Government, non-government Rial, and non-government foreign-currency loan/receivable categories | Loan stock with source category and currency classification | Table headings also partition amounts by delinquency status; total cells J:K are outside the approved gray extraction area in the audited sample |
| Parsian T06 A245:A253 | Future interest, other, end-of-period loan balance, collateral, specific-reserve base/rate/amount, general-reserve base/amount | Separate stock/valuation/risk metrics | These are not all loan principal; collateral and reserve bases must not be counted as loan balances |
| Saman `loan_balance` | Opening adjusted balance D and closing balance G in the monthly sample | Candidate opening/closing loan stock | Saman-specific; opening date and sign semantics require the catalogue's unresolved source clarification |
| Saman `loan_disbursement_amount` / `loan_collection_amount` | E and F flows | Activity diagnostics / reconciliation | Not a substitute for observed opening/closing stocks; collection sign and accounting semantics remain open |

**Finding:** The Parsian T06 sample does not yet prove a clean, comparable two-date gross-loan series for growth: the audited gray extraction cells are the four delinquency-status columns at the current date, while the J:K total comparison values are uncolored and excluded under the owner's extraction convention. Saman has a candidate opening/closing pair, but it is a separate sample with unresolved date/sign rules. Do not derive `loan_growth` until a same-entity, same-scope, same-currency, comparable opening/closing balance selector is approved.

The T06 headings «جاری»، «سررسید گذشته»، «معوق»، «مشکوک الوصول» suggest credit-quality buckets, but the exact policy for which buckets form NPL is not approved. The source's reserve ratio (A250) is not NPL ratio. A251/A253 reserve amounts are not NPL numerator. Thus no direct `npl_ratio` mapping is approved.

### 8.3 Deposit balances / deposit_growth / NIM denominator

| Source candidate | Evidence | Potential use | Limitation |
|---|---|---|---|
| Parsian T07 A269:A275 | Short-term, special short-term, long-term, interest-bearing total, non-interest-bearing, Rial total, foreign-currency deposits | Deposit balance by source product and currency classification | Gray extraction values provide one reported date; comparative/summary values outside the table are not approved extraction cells in this sample |
| Parsian T07 D266:E267 (outside T07 bounds) | Average deposit interest rate headers | Context only | Outside the approved T07 table bounds and gray extraction cells; not an approved fact source in this extraction contract |
| Saman `deposit_balance` | Adjusted opening D and closing G in the monthly sample | Candidate opening/closing stock | Saman-specific; current sample catalogue marks some timing/settlement semantics open |
| Saman `deposit_interest_expense` | Corrected YTD J, monthly K, current YTD L | Deposit interest expense | Expense is a flow; it is not average deposit balance and does not supply the NIM denominator |

**Finding:** The Parsian audited T07 gives a single current-date balance set and cannot by itself establish deposit growth or average earning assets. Saman's opening/closing balances could support a sample-specific average-balance candidate after its period semantics and scope are approved, but deposits are not identical to earning assets. Therefore `deposit_growth` and the denominator for `nim` remain unproven.

### 8.4 NIM

No reviewed source provides a fully defined `nim` fact with an approved numerator, average earning-asset denominator, annualization convention, period basis and dimensions. A13/A15 are income aggregates; T06/T07 provide selected loan/deposit stocks; combining them into NIM would require accounting definitions and time-weighted average balances not approved by the current evidence. Do not calculate NIM from a period-end loan or deposit balance.

### 8.5 Net profit, attributable profit, equity and EPS

- Parsian T01 A31/A34 report continuing-operations net profit and total net profit; A40/A41 report EPS in Rial/share. They are not the same value type and must not share monetary scaling.
- The source sample has separate discontinued-operation and continuing-operation rows. A canonical `NET_PROFIT` binding must specify which total and statement scope is intended.
- The current Stage 5 EPS contract requires profit attributable to common shareholders. Neither the generic seeded `NET_PROFIT` name nor the existence of A34 proves attributable profit. A separate attributable metric or an approved equivalence rule is required.
- Equity is available in the statement of financial position (T03) and statement of changes in equity (T04), but opening/closing selection must be aligned to the same entity basis, dimensions and target window. Do not use a generic `TOTAL_EQUITY` observation without an approved selector.

## 9. Revised per-input readiness

| Engine input | Sample evidence status | Adapter action |
|---|---|---|
| `base_nii` | Closest candidate: Parsian A15; semantic scope unresolved | Keep blocked |
| `baseline_nii_growth` | No approved comparable multi-period NII series | Keep blocked |
| `bank_net_profit_nii_conversion` | No approved ratio definition or matched same-period series | Keep blocked |
| `forecast_net_profit` | Parsian source contains explicit estimate/forecast regions, but no Stage 5 scenario-ingestion contract or approval | Keep blocked |
| `beginning_equity` | Candidate historical equity observations exist; same-basis selector not approved | Keep blocked pending selector |
| `forecast_ending_equity` | Generic TOTAL_EQUITY mapping exists but forecast/actual and date semantics are not enough for BANK contract | Keep blocked pending selector |
| `npl_ratio` | Delinquency buckets and reserve fields exist; NPL numerator/denominator rule unresolved | Keep blocked |
| `nim` | No approved numerator/average-earning-assets/annualization contract | Keep blocked |
| `loan_growth` | Saman opening/closing candidate; Parsian current-date-only extraction evidence | Keep blocked pending comparable series |
| `deposit_growth` | Saman opening/closing candidate; Parsian current-date-only extraction evidence | Keep blocked pending comparable series |
| Weighted shares | Separate canonical share-history implementation exists; EPS numerator/attributable basis remains distinct | Keep weighted-share implementation; keep EPS result fail-closed without attributable basis |
| Attributable net profit | No approved metric/equivalence evidence | Keep blocked |

## 10. Concrete next engineering slice

The next safe code slice is **not** to activate NII/NIM/NPL bindings. It is to make the current generic Canonical Stage 5 path impossible to mistake for a complete BANK Stage 5 path:

1. Add a BANK-specific required-input contract at the service/adapter boundary, listing the actual engine inputs and classifying which are source facts versus runtime-derived inputs.
2. Until that contract is implemented, reject Canonical Stage 5 BANK invocation with a stable fail-closed error such as `CANONICAL_BANK_STAGE5_INPUT_CONTRACT_INCOMPLETE`, rather than returning a BANK forecast with generic Revenue facts silently ignored by the BANK branch.
3. Preserve the legacy default path unchanged.
4. Add integration tests proving Canonical BANK cannot pass with only the generic four keys; do not assert that unresolved inputs are zero or invent substitutes.
5. Only after the owner approves the source semantics should the adapter load the corresponding canonical facts and their complete PIT provenance.

This is a proposed code-hardening slice, not yet implemented. It requires no database migration or operational DB access.


## 11. Fail-closed guard implemented — 2026-12-06

The proposed hardening slice in §10 has now been implemented in the runtime boundary:

- `generate_forecast()` places an internal `__canonical_mode` marker in the financial context only when the caller explicitly opts into Canonical reads.
- `ForecastEngine` refuses the BANK branch when that marker is present, raising the stable error `CANONICAL_BANK_STAGE5_INPUT_CONTRACT_INCOMPLETE`.
- The legacy BANK path is unchanged. The Canonical reader, query, PIT filtering, and share-history code remain available for validation and integration coverage; the guard prevents the incomplete generic four-key output from being represented as a valid BANK forecast.
- A focused engine test was added to prove the rejection. Existing service integration coverage still exercises the real Canonical query/adapter/service path with the engine boundary captured; it does not claim the BANK forecast itself is complete.

**Verification state:** code and test changes are committed; owner-run tests are pending. No tests were run by ChatGPT. No database, migration, schema, or operational data was touched. G2 remains OPEN because the specialized metric definitions, source selectors, and approvals are not yet established.


## 10. Stage 6 reuse audit — 2026-12-06

A direct inspection of `src/kpi/canonical_adapter.py` and `src/kpi/engine.py` was performed to determine whether the existing Canonical Stage 6 BANK KPI path can serve as the missing Stage 5 producer.

### 10.1 What Stage 6 actually does

- Its explicit key set is `nii`, `nim`, `loan_growth`, `deposit_growth`, and `npl`.
- It selects one fact per explicitly supplied metric binding and requested period end; it does not build a historical NII series or calculate a comparable NII growth baseline.
- `build_stage6_input()` copies the selected integer fact values into the KPI input dictionary. It does not calculate NIM, loan growth, deposit growth, NPL, or NII from component facts.
- `KPIEngine` passes those five values to the corresponding BANK KPI definitions. The presence of a KPI result therefore does not prove that the underlying metric's accounting definition, period comparability, dimension selector, or source identity is suitable for Stage 5.
- Stage 6's input quality status and provenance remain attached to its own KPI path; this is not a Stage 5 forecast-input contract.

### 10.2 Reuse disposition

| Stage 5 need | Similar Stage 6 key | Can Stage 5 reuse it now? | Missing Stage 5-specific requirement |
|---|---|---|---|
| `base_nii` | `nii` | No direct binding | Approved NII identity, same period/scenario/dimension, and explicit baseline selection |
| `baseline_nii_growth` | None | No | PIT-valid comparable historical NII observations and approved growth calculation |
| `nim` | `nim` | Not yet | Approved numerator, average earning-asset denominator, annualization and temporal basis |
| `loan_growth` | `loan_growth` | Not yet | Approved opening/closing loan stock selector, currency/product scope and comparable dates |
| `deposit_growth` | `deposit_growth` | Not yet | Approved opening/closing deposit stock selector and comparable dates |
| `npl_ratio` | `npl` | Not yet | Approved NPL numerator, denominator, delinquency buckets and gross/net basis |
| `bank_net_profit_nii_conversion` | None | No | Approved matched-period ratio or another explicitly governed net-profit method |
| `forecast_net_profit` | None | No | Approved PLAN/FORECAST scenario contract and publication-time policy |

### 10.3 Critical engine behavior to preserve

The BANK engine currently treats missing `baseline_nii_growth` as zero in its legacy execution path. This legacy behavior must not be copied into a future Canonical adapter as a data default. Canonical mode must distinguish a genuinely reported zero growth from unavailable or insufficient history and fail closed when the required baseline is missing. Likewise, Stage 6 KPI outputs must not be silently reclassified as raw Canonical facts or Stage 5 forecasts.

### 10.4 Result

Stage 6 is a useful source of candidate metric vocabulary and an independent consumer of BANK facts, but it is not a substitute for the missing Stage 5 contract. No Stage 6-to-Stage 5 bridge, alias, derived value, or production approval was added. The existing Stage 5 Canonical fail-closed guard remains necessary.

**Evidence inspected:** `src/kpi/canonical_adapter.py` (Stage 6 key set, binding validation, single-period selection and pass-through), `src/kpi/engine.py` (BANK KPI input dispatch), and `src/forecast/engine.py` (Stage 5 BANK-specific runtime keys and growth fallback). This is a code-level contract audit, not a claim that Stage 6 metric semantics have owner approval.


## 11. Owner verification of the fail-closed guard — 2026-12-06

Owner reported the focused suite after the Canonical BANK fail-closed guard changes: **420 passed in 23.74s**. This supersedes the prior 419-pass result for the current combined suite and confirms the newly added service/engine test coverage is green in the owner's environment. ChatGPT did not run tests.

This verifies the guard and preserves the current G2 disposition: OPEN. The test result does not approve any metric semantics, Stage 6 bridge, or production BANK mapping. No operational Migration was executed.


## 12. EPS attribution and ROE equity-basis audit — 2026-12-06

### 12.1 Engine contract confirmed from implementation

The Stage 5 engine does not treat a generic `NET_PROFIT` metric as sufficient proof for EPS. Its EPS numerator is resolved only when either:
- an explicit `net_profit_attributable` amount is supplied; or
- the caller explicitly declares `net_profit_is_attributable=True`.

Otherwise EPS remains unavailable with `unverified_attributable_profit`. The Canonical Stage 5 metric allowlist currently contains only `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, and `TOTAL_EQUITY`; it has no dedicated `NET_PROFIT_ATTRIBUTABLE` identity and does not establish the equivalence declaration. No such declaration may be inferred from the metric name.

The BANK driver calculates ROE as forecast net profit divided by the arithmetic average of `beginning_equity` and `forecast_ending_equity`. It deliberately does not substitute closing equity for the average. The current Canonical allowlist and fact loader provide reported `TOTAL_EQUITY` facts; they do not, by themselves, produce a forecast closing-equity value or an approved equity roll-forward.

### 12.2 Parsian sample evidence and its limits

The existing `database/reports/parsian_periodic_report_1.md` records these source labels:
- Profit and loss: `A34` net profit, `A31` net profit from continuing operations, `A33` discontinued operations, and `A40/A41` per-share earnings.
- Balance sheet: `A97:A107` equity components, including `A107` total equity.
- Statement of changes in equity: `A153` reported net profit, `A154` other comprehensive income, `A155` comprehensive income, and `A165` ending balance; columns represent distinct equity components and total.

These labels show that the report has total net profit, per-share values, equity components, and an equity roll-forward. The inspected label inventory does not establish a separate non-controlling-interest/minority-interest line or prove that total net profit equals profit attributable to ordinary shareholders. Absence from this sample's extracted label list is not proof that the issuer has no such attribution adjustment. The reported EPS rows are source-reported per-share values, not approval to use total net profit as a forecast EPS numerator.

The balance-sheet total equity is a point-in-time reported stock. The equity statement is a multi-component roll-forward with profit, comprehensive income, dividends, capital changes, treasury shares, reserves and ending balances. Its ending total cannot be replaced by a single net-profit addition to opening equity; doing so would omit other reported movements and could double count profit. The current source evidence also does not provide a governed future closing-equity assumption for the forecast horizon.

### 12.3 Binding disposition

| Stage 5 input | Evidence currently available | Safe disposition |
|---|---|---|
| `NET_PROFIT` | Reported total net profit exists | May remain a reported total-profit fact; cannot alone authorize EPS |
| `net_profit_attributable` | No approved canonical metric/binding or validated equivalence in the inspected evidence | Missing; EPS must remain unavailable |
| Reported EPS | Source has per-share rows | Preserve as a distinct non-monetary source metric if/when its identity and temporal mapping are approved; do not use it as a substitute for forecast EPS |
| `beginning_equity` | Historical point-in-time total-equity facts may support a prior-period opening balance | Requires an explicit prior-date selection rule, PIT lineage and fiscal-period alignment |
| `forecast_ending_equity` | No approved forecast equity roll-forward/assumption contract found | Missing; ROE must remain unavailable |
| `TOTAL_EQUITY` | Balance-sheet stock and equity roll-forward evidence exist | Keep as stock; do not treat equity movements or total rows as independent additive flows |

No alias from `NET_PROFIT` to attributable profit, no implicit `net_profit_is_attributable` declaration, and no forecast-ending-equity derivation were introduced. The existing Canonical BANK Stage 5 fail-closed guard remains necessary. This audit does not approve a new Metric, Dimension, mapping or model formula.


## 13. Equity roll-forward feasibility audit — 2026-12-06

### 13.1 What the inspected source actually provides

The Parsian sample's statement of changes in equity (T04, rows A153:A165) is a **historical reported roll-forward**, with separate equity-component columns (capital, capital increase in progress, share premium, treasury-share premium, legal/other reserves, revaluation surplus, FX translation, retained earnings, treasury shares, total). Its movement rows include:

- net profit (A153), other comprehensive income after tax (A154), and comprehensive income (A155);
- approved dividends (A156);
- capital increase and capital increase in progress (A157:A158);
- treasury-share purchases/sales and related gain/loss (A159:A161);
- transfers between equity components (A162), and reserve allocations (A163:A164);
- reported ending balance (A165).

This is useful evidence for the *categories* a complete equity bridge must consider. It is not a forecast schedule: the values are historical movements for the reported period. The statement's total column also does not authorize treating every component/transfer row as an independent additive movement to total equity. In particular, comprehensive income already contains net profit plus other comprehensive income; a total-equity bridge must not add both comprehensive income and its constituent profit/OCI again. Transfers and reserve allocations between equity components must not be counted as new total equity.

The cash-flow statement includes historical capital receipts and dividends paid, but these are actual cash movements, not future assumptions. The separate management dividend table A404:E405 includes a proposed payout percentage for the current financial year; that is a dividend-policy clue only. It does not forecast the dividend amount, capital actions, OCI, treasury-share transactions, or the other movements needed to determine ending equity. Its sample value cannot be generalized into a zero-dividend assumption.

### 13.2 Why a simple net-profit bridge is invalid

A formula such as **forecast ending equity = beginning equity + forecast net profit** is incomplete. It omits, at minimum, other comprehensive income, distributions, new capital/capital-in-progress, treasury-share transactions and other recognized equity movements. It can also double count if the input profit is combined with a comprehensive-income total. A historical equity statement cannot supply future values for these movements, and the reviewed Stage 5 specification states only that ROE is unavailable when a reliable equity forecast is absent; it does not define a bank-specific roll-forward model or default assumptions.

### 13.3 Safe disposition and next engineering boundary

- Do not derive forecast_ending_equity from TOTAL_EQUITY + forecast_net_profit.
- Do not treat the sample's proposed payout percentage or historical capital/dividend movements as forecast values.
- beginning_equity may be selected only from a PIT-valid historical total-equity fact with the same approved entity/consolidation basis, dimensions and opening-date convention as the forecast.
- Until an approved future equity schedule exists, forecast_ending_equity remains unavailable and ROE remains unavailable. The Canonical BANK Stage 5 fail-closed guard therefore remains in place.
- A future implementation can proceed through either (a) an explicit, governed forecast-ending-equity input, or (b) a fully specified roll-forward with approved forecast assumptions for comprehensive income, dividends, capital movements, treasury shares and other material changes. The contract must define period, entity basis, dimensions, signs, PIT/approval, and prevent double counting of profit within comprehensive income.
- This is a technical recommendation, not an owner approval. No new Metric, mapping, model formula, assumption default, schema, migration or runtime behavior was added.

**Result:** the source provides a historical roll-forward taxonomy, but no approved forecast roll-forward. The next safe Stage 5 work is to formalize the explicit forecast-equity input/assumption contract (including provenance and approval), not to write a speculative calculator.


## 14. Reported-fact versus forecast-assumption boundary — 2026-12-06

A final interface audit inspected `src/forecast/service.py`, `src/forecast/schema.py` and the Stage 5 PIT guards:

- `_to_context()` currently maps the generic reported `TOTAL_EQUITY` fact to the engine key `forecast_ending_equity`. That name is semantically unsafe for a future Canonical BANK contract: a latest published balance-sheet stock is an **actual as-of-date fact**, not a forecast-period ending-equity assumption.
- The explicit Canonical BANK path currently stops at `CANONICAL_BANK_STAGE5_INPUT_CONTRACT_INCOMPLETE` before the BANK chain consumes this generic context. Thus the guard prevents the incomplete path from being represented as a valid BANK forecast. Do not remove the guard while retaining the generic `TOTAL_EQUITY` → `forecast_ending_equity` mapping.
- `ForecastInputRef` carries report-fact provenance (`fact_key`, `report_version_id`, `available_at`, `source`, value state/origin and source references). It has no dedicated assumption identity, approval record, model-assumption version or scenario/forecast-period contract. It must not be stretched to imply those approvals.
- The Stage 5 PIT machinery can exclude a declared input whose `available_at` is after the cutoff, and records guarded inputs with undeclared provenance. That alone does not establish that a forecast assumption was approved or that its horizon/scenario matches the forecast. The Canonical BANK adapter must enforce those semantics at its boundary.

### Required separation for a future implementation

1. Keep `beginning_equity` as a historical Canonical fact, selected by the approved opening-date/entity/dimension rule and carrying report-version publication provenance.
2. Treat `forecast_ending_equity` as a separately governed forecast assumption or as the output of a separately governed equity roll-forward. Never populate it by renaming the latest `TOTAL_EQUITY` actual fact.
3. Give the assumption its own auditable identity and metadata: company/entity basis, consolidation scope, target fiscal period and horizon, scenario, amount/unit, assumption source, approval status/reference, model/assumption version, creation/availability time, and the inputs/derivation lineage if calculated.
4. Enforce publication cutoff and approval before passing the assumption to Stage 5. An unapproved, post-cutoff, wrong-scenario, wrong-period or wrong-entity assumption must remain unavailable; missing must not become zero.
5. Preserve the current Canonical BANK guard until this separation and the BANK-specific engine integration are implemented and owner-tested. Legacy behavior is outside this change and remains untouched.

**Result:** there is currently no governed assumption channel proven by the inspected types. The next code task, once the assumption contract is approved, is a separate forecast-assumption input boundary—not an alias or reuse of the reported `TOTAL_EQUITY` fact. No code, schema, migration, mapping or runtime behavior was changed in this audit.


## 15. Canonical context no longer aliases reported equity as forecast equity — 2026-12-06

The interface audit in §14 identified a concrete semantic leak in src/forecast/service.py: _to_context() mapped TOTAL_EQUITY into forecast_ending_equity for every read mode. Although the Canonical BANK fail-closed guard currently prevents this incomplete path from producing a BANK forecast, retaining the alias in Canonical context would be unsafe as the integration expands.

The mapping is now mode-aware:
- Legacy mode retains the existing TOTAL_EQUITY to forecast_ending_equity behavior unchanged.
- Canonical mode does not promote reported TOTAL_EQUITY into a forecast assumption.
- No new Canonical assumption channel is created. beginning_equity still requires a PIT-valid historical selection rule; forecast closing equity still requires its own approved assumption/roll-forward contract.
- The BANK fail-closed guard remains in place.

A focused regression test was added to assert both Canonical exclusion and Legacy compatibility. ChatGPT did not run tests; owner verification is pending. No Metric mapping, schema, migration, operational DB action or Task status change was made. G2 remains OPEN and Task019 remains PARTIAL.


## 16. Parsian NII source arithmetic reconciliation — 2026-12-07

A focused re-read of the extracted Parsian periodic workbook evidence in `database/reports/parsian_periodic_report_1.md` confirms the following values in the profit-and-loss table (Recovered_Sheet1, A10:E42):

| Source column | A13: interest income aggregate | A14: deposit interest expense | A15: reported net income from facilities/deposit placement |
|---|---:|---:|---:|
| B (period ended 1403/06/31; unaudited) | 147,186,330 | -230,307,149 | -83,120,819 |
| D (restated comparative period ended 1402/12/29; audited) | 229,849,193 | -345,542,486 | -115,693,293 |

The arithmetic reconciles exactly in both columns:

- B: 147,186,330 + (-230,307,149) = -83,120,819.
- D: 229,849,193 + (-345,542,486) = -115,693,293.

The source labels are not identical in scope: A13 is «درآمد تسهیلات اعطایی و سپرده‌گذاری و اوراق بدهی», A14 is «هزینه سود سپرده‌ها», and A15 is «خالص درآمد تسهیلات و سپرده‌گذاری». The exact arithmetic supports A15 as a source-reported net-interest-like aggregate for this Parsian sample and confirms the sign convention used by the reported rows. It does **not** independently establish whether debt-security income is included in the intended engine NII definition, whether all interest-bearing funding costs are represented, or whether the same line/definition is used by other banks or other Parsian report templates.

### Disposition

- Keep A15 as a **Parsian-sample NII candidate**, not a production BANK-wide metric mapping.
- Do not reconstruct NII from A13/A14 when A15 is reported; doing so would create an unnecessary duplicate derivation and risks scope mismatch.
- Do not add detailed facility-income rows (such as T10) to A15; they may overlap with the statement aggregate.
- Preserve source sign and source-unit metadata. Apply the already-approved monetary million-Rial-to-Rial conversion exactly once at canonical persistence; do not apply an additional FX conversion to values already reported as Rial-equivalent.
- Before any production binding, the owner-approved definition must resolve the treatment of debt securities and other funding costs, reporting basis (consolidated/separate), temporal basis (period/YTD), dimensions, and applicability to the exact company/report template.

This evidence narrows the source candidate but does not approve a Metric, binding, formula, or production mapping. The Canonical BANK Stage 5 guard remains in place; G2 remains OPEN and Task019 remains PARTIAL. No code, schema, migration, or operational database was changed in this source audit.


## 17. NII temporal comparability check — 2026-12-07

The two reconciled A15 observations in §16 are **not a valid historical growth pair**:

- Column B is the current period ended 1403/06/31, an interim six-month reporting period in this sample.
- Column D is the restated comparative period ended 1402/12/29, the prior fiscal year-end (a twelve-month annual period).

They differ in duration and end-date convention. Dividing one by the other or passing them as consecutive comparable NII levels would produce a misleading growth rate. The fact that both values are extracted statement amounts and that their row arithmetic reconciles does not make their time bases comparable.

### Required selector for baseline_nii_growth

A future NII history loader must only construct growth observations from a sequence with an approved like-for-like period basis, including:
- same duration (e.g. six months compared with prior-year six months, or twelve months compared with prior-year twelve months);
- same fiscal start/end convention and same company fiscal calendar;
- same NII metric definition, report template, entity/consolidation basis and dimensions;
- consistent YTD-versus-standalone treatment, with any YTD-to-standalone derivation explicitly approved and lineage-preserving;
- each observation selected under the existing point-in-time publication cutoff and report-version ranking rules.

Until such a comparable series exists, base_nii may be investigated as a single source fact under its own period contract, but baseline_nii_growth must remain unavailable. Do not substitute zero, compare interim YTD with annual totals, or use a growth rate inferred from the two columns in §16.

This is a source-period audit only. It creates no production mapping or growth formula. The Canonical BANK Stage 5 guard remains; G2 remains OPEN and Task019 remains PARTIAL. No code, schema, migration, or operational database was changed.


## 18. Same-duration comparative NII column found, but excluded by the extraction contract — 2026-12-07

A deeper inspection of `parsian_periodic_report_2.md` and its normalized structural review (`parsian_periodic_report_3.md`) found a third column in the same income-statement table that was not considered in §17:

- Column B: current six-month period ended 1403/06/31, unaudited.
- Column C: restated comparative six-month period ended 1402/06/31, audited.
- Column D: restated prior fiscal-year period ended 1402/12/29, audited.

For A13/A14/A15, the extracted workbook inventory records:

| Cell | Meaning | Value |
|---|---|---:|
| B13 | Current-period interest income aggregate | 147,186,330 |
| B14 | Current-period deposit interest expense | -230,307,149 |
| B15 | Current-period reported net amount | -83,120,819 |
| C13 | Comparative six-month interest income aggregate | 87,074,365 |
| C14 | Comparative six-month deposit interest expense | -157,273,597 |
| C15 | Comparative six-month reported net amount | -70,199,232 |

Both columns reconcile exactly: B13 + B14 = B15, and C13 + C14 = C15. B and C have matching six-month duration and the same 06/31 reporting end-date convention. D is annual and must not be paired with B for six-month growth.

**Critical extraction restriction:** the source inventory classifies the C10/C11 header and C13:C15 numeric cells as black/uncolored cells, while the established Parsian template contract explicitly classifies black cells as non-extract. The existence of the values in the workbook and their arithmetic reconciliation do not override that extraction rule. Therefore C15 is a *potential comparable source observation*, but it is **not an admissible Canonical input under the currently approved template**.

### Disposition

- Correct §17's earlier statement: a same-duration comparative observation does exist in the workbook; it was overlooked when only B and D were considered.
- Do not ingest C13:C15, do not create a Canonical fact from them, and do not use C15 to calculate Stage5 baseline growth while the black-cell exclusion remains in force.
- Do not change the established extraction color policy implicitly. If the owner later explicitly authorizes a template exception, that exception must be narrowly scoped to the exact company, report type/template, range, and semantic role, with a reviewed source artifact and regression coverage.
- Even if the comparative column becomes admissible, A15 is negative in both periods. A conventional ratio-based percentage-growth calculation is not automatically meaningful for a negative base/value. The engine's intended signed-growth semantics must be specified before producing a growth rate; until then, preserve the two reported levels and leave baseline_nii_growth unavailable.
- The A15 scope caveats from §16 remain: this is a Parsian-sample candidate, not a BANK-wide approved NII definition.

No code, schema, migration, production mapping, or operational database was changed. The Canonical BANK Stage 5 guard remains; G2 remains OPEN and Task019 remains PARTIAL.


## 19. Cross-bank A15 NII candidate audit: Saderat and Postbank — 2026-12-07

A targeted review of the existing workbook-inspection reports found the same or near-identical source line in two additional bank samples. This expands the candidate evidence, but does not approve a production mapping.

### Saderat six-month sample

- `database/reports/saderat_seasonal_report_2.md` identifies the workbook as Bank Saderat Iran based on owner confirmation.
- Its income-statement table is `A3:E48`; the unit note at A9 states that amounts are in million Rial.
- The source labels are A13 «درآمد تسهیلات اعطایی و سپرده‌گذاری و اوراق بدهی», A14 «هزینه سود سپرده‌ها», and A15 «خالص درآمد تسهیلات و سپرده‌گذاری».
- The report confirms B as the current six-month period ended 1403/06/31, C as the restated audited comparative six-month period ended 1402/06/31, and D as the restated audited prior full year ended 1402/12/29.
- The inspection report is a textual-cell inventory; it deliberately omits numeric-only cells and does not provide the fill-color/extraction classification for B15/C15. Therefore it establishes labels and temporal structure, not admissible numeric observations. No arithmetic reconciliation or growth calculation can be made from this report alone.

### Postbank sample

- `database/reports/postbank_periodic_report_1.md` records the same A13/A14/A15 labels and describes the income statement as `A3:E48`, with B:D values, E percentage change, and million-Rial units at A9.
- The report interprets the current flow as nine-month YTD, C as the restated prior-year comparable period, and D as the restated prior full year; it explicitly says no standalone-quarter value is identified.
- The report also flags a source/title discrepancy: the inspected file is named `postbank_periodic.xlsx`, but the workbook title/subject and issuer identity are not verified. The report's textual inventory does not expose numeric-only B15/C15/D15 values or their fill-color/extraction classification.
- Accordingly, neither issuer identity nor the admissibility and value of A15 can be established from this report alone. The prior-year nine-month column is structurally promising for temporal comparison, but it is not an approved input.

### Cross-bank disposition

The repeated A15 label in Parsian, Saderat and the Postbank-named workbook supports treating it as a recurring **candidate source line**. It does not prove identical accounting scope across banks, templates, consolidation bases, or report versions. A13 also explicitly includes debt securities, while A14 is specifically deposit-interest expense; the same scope questions in §16 remain open.

- Do not create or activate a BANK-wide `NII` Metric/binding from this label alone.
- Do not ingest or use Saderat/Postbank comparative values until the exact numeric cells, source workbook, fill-color policy, issuer identity (Postbank), and extraction-template eligibility are verified.
- Do not calculate `baseline_nii_growth` from these reports. Saderat's B/C periods are both six-month; Postbank's current/comparative periods are described as nine-month, but the source observations are not yet proven admissible. Signed-growth semantics for negative NII also remain unresolved under §18.
- The next evidence needed is a cell-level audit of the actual Saderat and Postbank XLSX workbooks (A13:A15 labels, B/C/D values, headers, fill colors, unit, and arithmetic), followed by owner approval of the common NII definition and any bank/template-specific exceptions.

No code, schema, migration, production mapping, operational database, or tests were changed or run in this audit. The Canonical BANK Stage 5 fail-closed guard remains. G2 remains OPEN and Task019 remains PARTIAL.



---

### Absorbed: DB_DES_014_HIERARCHICAL_HEADER_AND_SEMANTIC_COLUMN_MAPPING.md

# DB-DES-014 — Hierarchical Excel Header and Semantic Column Mapping Contract

**Status:** DESIGN PROPOSAL — no ORM, migration, runtime code, database data, or tests changed  
**Date:** 2026-11-18  
**Scope:** Resolve multi-level Excel headers and map physical row/column coordinates to canonical FinancialFacts  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-010, DB-DES-011, DB-DES-013, DB-ING-005, DB-ING-006, and the owner decisions in the Database Configuration Master Working Packet

## 1. Purpose and boundary

This contract defines how a later-period Excel workbook is interpreted after its worksheet, table/sub-table, and extraction coordinates have been resolved by the deterministic matcher.

It separates three independent concerns:

1. **Physical layout:** where a header, row label, column slot, and extractable value are located.
2. **Header interpretation:** the complete ordered meaning of a multi-level column header, including merged-cell propagation and contextual qualifiers.
3. **Semantic mapping:** which canonical FinancialMetric, dimensions, temporal interpretation, unit, and value semantics are represented by a particular row/column intersection.

A physical column slot is not a FinancialMetric. A row label is not necessarily a complete metric identity. A source header string alone is not necessarily unique. The semantic identity of a fact may require the resolved table node, full column-header path, row-label path, and approved report-family rules together.

This proposal extends DB-DES-008's explicit separation between layout and semantic mapping. It does not replace DB-DES-008, DB-DES-009, or DB-DES-011.

## 2. Core model

### 2.1 Header definition

A Header definition is an ordered, versioned description of the column-axis structure for one layout node. It contains:

- ordered header levels, from outer/group level to most specific leaf level;
- the exact source range and source coordinates for each level;
- merged-cell geometry and deterministic propagation rules;
- the resolved ordered header path for each physical column slot;
- approved normalized labels and explicit aliases, where needed;
- any explicitly established unit, currency, scale, basis, temporal, scenario, or presentation qualifier.

Do not flatten the entire Header into one unstructured text string. Preserve its level boundaries and ancestry. A repeated leaf label under two different parent groups is two different header paths.

### 2.2 Header level and path

Each header cell observation belongs to a specific level and source coordinate. The resolved path for a column is an ordered sequence, for example:

`[Group label, Measure label, Temporal label, Unit label]`

The example is illustrative only; actual levels are determined from the approved workbook template. A level may be absent when the source structure genuinely has no such level. Do not invent placeholder labels.

A path is scoped to its Header definition and TemplateVersion. Its identity is not just the concatenated display text.

### 2.3 Column slot

A ColumnSlot remains a physical positional slot owned by an OWN Header definition, as proposed in DB-DES-008. It identifies the source column position and its resolved Header path. A child node using Header inheritance resolves the parent's slots by reference; it does not create duplicate slots.

Column slots may be classified as DATA, LABEL, CONTEXT, or another controlled role. Only approved DATA slots can participate in fact extraction. LABEL and CONTEXT slots provide interpretation context and are not themselves persisted as FinancialFacts.

### 2.4 Row-axis definition

Row labels require a parallel hierarchical interpretation. A row-axis path can include parent headings, section labels, subcategory labels, and a leaf label. The path must preserve order and ancestry, just as the column Header path does.

A row-label path is not automatically a canonical metric. It becomes a semantic mapping input only after the applicable row-axis structure has been deterministically resolved and approved.

### 2.5 Semantic mapping rule

A SemanticMappingRule is a separately versioned, approved rule that binds a complete source context to canonical fact meaning.

Its logical match key may include:

- report type and approved industry/report-family interpretation scope;
- TemplateVersion and layout node (TABLE or SUBTABLE);
- resolved Header definition and exact ordered Header path;
- ColumnSlot identity or an explicitly defined slot group;
- resolved row-axis path / row-label identity;
- approved contextual qualifiers that alter meaning.

Its output declares the canonical interpretation:

- FinancialMetric;
- zero or more approved Dimension values / dimension-set identity;
- temporal kind: INSTANT or DURATION;
- duration basis: STANDALONE or YTD for applicable DURATION facts; not applicable for INSTANT;
- canonical unit, currency, scale, and measurement basis;
- value semantics and source value-state policy;
- any explicit scenario/actual-forecast distinction;
- interpretation rule/version provenance.

The semantic mapping is not embedded in the physical ColumnSlot record. A separate mapping layer allows the same physical layout to be revised without changing metric identity and allows the same metric to appear at different coordinates in different templates.

## 3. Header reconstruction rules

### 3.1 Merged cells

For a merged header cell, the top-left anchor is the source value. Its coverage across the merged range is represented as a structural relationship, not by copying the text into persisted raw-cell records.

When resolving a particular column's Header path, a merged parent label applies to the columns covered by that merge only. It must not propagate beyond the merged range. A non-merged blank cell is not automatically a continuation of the preceding label.

### 3.2 Blank header cells

A blank header position is handled only by an explicit approved structural rule, such as:
- a merged range whose anchor supplies the parent label; or
- an explicitly approved blank level that is semantically non-applicable.

Do not forward-fill arbitrary blanks, borrow a neighboring label, or infer a label from data values. If a required level cannot be resolved uniquely, reject the affected report.

### 3.3 Duplicate labels

Duplicate leaf labels are allowed only when their full ordered paths are distinct and each path has an unambiguous approved semantic mapping.

If two columns have the same complete Header path and the same row context but represent distinct values with no approved differentiating qualifier, the mapping is ambiguous and the report must be rejected. Column position alone is not a semantic disambiguator unless the approved template explicitly defines a positional distinction that remains structurally validated.

### 3.4 Text normalization

Matching uses exact text after a finite, deterministic normalization policy. The policy may normalize presentation-only differences such as:
- Unicode normalization;
- Persian/Arabic character variants explicitly listed in the policy;
- approved whitespace normalization;
- approved punctuation/formatting normalization;
- digit glyph normalization only where digits are not semantically meaningful text.

Normalization must not remove words, merge distinct terms, reorder tokens, translate labels, or infer synonyms.

Semantic aliases are explicit, versioned entries requiring approval. An alias is not a fuzzy match. An unrecognized in-scope label is rejected pending review.

The exact normalization profile and alias catalog are implementation gates; they must be specified and tested before production mapping is enabled.

## 4. Header inheritance across sub-tables

DB-DES-008's OWN / INHERIT binding remains authoritative.

A child may use INHERIT only when the complete resolved column meaning is unchanged, including:
- number and order of columns;
- full Header paths and their level structure;
- unit, currency, scale, and measurement basis;
- temporal interpretation and comparative-period meaning;
- scenario/actual-forecast meaning;
- physical slot roles.

A visual resemblance or matching leaf labels is insufficient.

If any of these meanings differs, the child must use OWN and define a complete local Header and slot set. V1 does not support silent per-column overrides or mixed parent/child partial inheritance.

Header inheritance does not transfer extraction-span ownership. Every extractable coordinate still belongs to exactly one layout node under DB-DES-008 §9.

## 5. Semantic mapping uses both axes

A mapping is resolved at the row/column intersection, not from a column in isolation.

For example, the same column Header path such as `[Current period, Amount]` could contain:
- revenue on one row;
- operating expenses on another row;
- cash balance in a different table.

The Header path may describe temporal or measurement context while the row path identifies the financial concept. Conversely, a row label may identify a product or deposit category while the Header path identifies amount, rate, or period.

Therefore the mapping key must include every axis/context element required to establish meaning. It must not assume that:
- one column equals one metric;
- one row label equals one metric across every table;
- the same visible label has the same meaning in every table;
- the same metric always occupies the same Excel coordinate.

A row/column intersection must resolve to exactly one approved semantic mapping rule. Zero matches or multiple matches are rejection conditions.

## 6. Temporal interpretation

Temporal meaning is part of the semantic mapping output and must comply with DB-DES-011.

### 6.1 Period interval versus value basis

- FinancialPeriod records the actual Jalali interval or instant.
- A duration FinancialFact carries its own `duration_basis`: YTD or STANDALONE.
- INSTANT facts have no duration basis.
- The report publication date, table position, fiscal-quarter label, or a generic word such as "quarterly" does not independently establish YTD/standalone.

### 6.2 Header-driven interpretation

An explicit Header level such as a named comparative period or a clearly stated cumulative interval may establish temporal meaning only after that Header pattern is approved for the applicable report family and template.

The mapping must resolve both:
- the actual Jalali period boundaries; and
- the value basis for the metric.

If the Header identifies a period end but does not establish whether the amount is cumulative or standalone, the mapping is incomplete. Do not infer the basis from the fact that the report is a three-month, six-month, nine-month, or annual publication.

### 6.3 Comparative columns

A table may contain several temporal columns, such as current period, prior comparable period, current fiscal-year cumulative, or prior fiscal-year cumulative. Each column path must be mapped independently to its actual interval and temporal basis.

A label like "previous year" is not enough to create a period without an approved deterministic rule that establishes the exact Jalali dates. Missing or conflicting period boundaries reject the report.

A source-reported standalone amount is stored as STANDALONE. A source-reported cumulative amount is stored as YTD. A standalone quarter calculated by subtracting YTD amounts remains runtime-derived and is not persisted as a source FinancialFact.

## 7. Units, scale, and value semantics

The mapping must explicitly resolve the unit and basis required to interpret a numeric cell. Possible attributes include:
- currency (for monetary values);
- unit of quantity;
- scale (ones, thousands, millions, etc.);
- rate/percentage basis;
- per-unit or per-share denominator;
- stock versus flow semantics;
- actual, forecast, budget, or other scenario when present and approved.

No scale or unit is inferred from magnitude, neighboring values, number formatting alone, or industry convention. Number formats may be supporting structural evidence only when the relevant interpretation is explicitly approved.

A unit or scale change across columns must be represented in the full Header path or an explicit approved mapping rule. If the source does not establish the unit/scale unambiguously, reject rather than store a guessed canonical value.

The numeric persistence boundary remains governed by DB-DES-009 and the owner-approved SQLite INTEGER / Decimal / ROUND_HALF_UP policy. Header mapping does not authorize binary-float arithmetic or additional rounding.

## 8. Versioning and approval

Semantic mapping is immutable after approval. A change to any of the following requires a new mapping version:
- canonical metric or dimension target;
- Header path or approved alias meaning;
- row-axis meaning;
- unit, currency, scale, or measurement basis;
- temporal interpretation;
- scenario or value semantics;
- matching scope or rule precedence.

Each ReportVersion accepted by the new Excel pipeline must reference exactly one approved interpretation-standard version, consistent with DB-DES-009. That interpretation standard must resolve to the applicable semantic mapping version(s) for the report family and TemplateVersion. The exact packaging of those version references is a physical-schema decision for a later design/implementation task; do not create unversioned mutable mappings.

No new semantic mapping becomes active merely because it was observed in a workbook. Unknown or ambiguous in-scope mappings remain pending approval and block ingestion of the entire report.

## 9. Mapping resolution and acceptance algorithm

For each extractable coordinate after DB-DES-013 has produced a complete coordinate map:

1. Resolve its unique owning layout node and ColumnSlot (including valid Header inheritance).
2. Resolve the full ordered Header path for that slot.
3. Resolve the full row-axis path and required contextual labels for the coordinate.
4. Apply only the normalization profile and aliases in the selected approved interpretation version.
5. Find the exact applicable SemanticMappingRule using its complete scope and axis/context key.
6. Validate that exactly one rule matches.
7. Validate the rule's metric, dimensions, temporal kind/basis, period boundaries, unit/scale, scenario, and value-state policy.
8. Construct the canonical fact candidate and provenance references in memory.
9. Validate cross-fact consistency and duplicate identity across the entire report.
10. Admit all canonical facts atomically only after every required in-scope mapping and validation succeeds.

Reject the entire report if:
- any required Header path or row-axis path is unresolved;
- a required in-scope label is unknown or ambiguously normalized;
- no semantic mapping or more than one semantic mapping matches;
- a mapping produces an invalid metric/dimension combination;
- temporal kind, duration basis, or actual Jalali dates are unknown/conflicting;
- unit, currency, scale, or measurement basis is unresolved;
- two source coordinates map to the same canonical fact identity with conflicting values and no approved duplicate/reconciliation rule;
- a required in-scope observation is omitted from the mapping plan.

No partial ingestion, fallback to a nearby mapping, fuzzy matching, or generic OTHER mapping is permitted.

## 10. Scope and non-goals

This is a reusable mapping architecture, not a claim that every industry or report family already has a populated semantic dictionary.

The owner-approved decision to standardize periodic-report Headers using the existing Header dictionary is specifically scoped to banks at this stage. This document does not silently extend that bank-specific policy to other industries. Other industry/report-family mappings must be established under their own approved scope and evidence.

This contract does not:
- assign actual Parsian Header paths or metric mappings;
- approve the 17 Parsian parent bounds or 15 child partitions;
- approve the provisional Header inheritance of all Parsian sub-tables;
- create a complete metric taxonomy for every industry;
- authorize storing raw workbook cells, grids, or derived values;
- define the final SQLAlchemy tables, ORM classes, migrations, or runtime API;
- authorize code, tests, database writes, or production ingestion.

## 11. Evidence required before production mapping

For each company/report-family template:
1. An owner-approved Header range and level inventory.
2. A deterministic merged-cell and blank-header interpretation map.
3. A complete row-axis hierarchy for every in-scope extraction region.
4. Explicit OWN/INHERIT approval for each table/sub-table.
5. An approved mapping inventory covering every in-scope row/column intersection.
6. Explicit temporal, unit, scale, dimension, and value semantics for every mapping.
7. An independent later-period workbook proving Header and row-axis stability or a controlled, explicitly approved template/mapping revision.
8. Negative tests for duplicate paths, unknown labels, ambiguous aliases, missing levels, conflicting units, and YTD/standalone confusion.

For Parsian specifically, the current annotation map and structural reports are candidate evidence only. They do not provide sufficient owner-approved semantic Header paths or a second independent-period workbook. No actual Parsian semantic mapping should be populated from assumptions.

## 12. Status and next gates

DB-DES-014 is a design proposal only. It closes the logical separation between hierarchical Header resolution and semantic mapping at the contract level, but it does not close DB-ING-006 / Task 033.

Next work should be evidence-driven:
1. complete and approve the Header-level and row-axis inventory for one selected template;
2. use an independent workbook from a later period to validate structural and semantic stability;
3. produce a small, explicit mapping inventory for one table as a proof of the contract;
4. only after those gates, design the physical mapping tables and implementation sequence.

No ORM, migration, runtime code, database data, or tests were changed by this document.



---

### Absorbed: DB_DES_017_VERSIONED_SEMANTIC_MAPPING_PHYSICAL_CONTRACT_PROPOSAL.md

# DB-DES-017 — Versioned Semantic Mapping Physical Contract Proposal

**Status:** Physical-design proposal only; NOT owner-approved, NOT implemented, and NOT migration authorization  
**Date:** 2026-12-09  
**Scope:** BANK / PERIODIC_FINANCIAL first implementation slice; reusable core for later industry/report-family extensions  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-011, DB-DES-014, DB-ING-012, DB-ING-013

## 1. Purpose

DB-DES-014 defines the logical rule: a complete source row/column context must resolve to exactly one canonical FinancialMetric, approved Dimensions, temporal interpretation, unit/scale, value semantics and provenance. DB-DES-008 and DB-DES-009 require semantic mapping to remain separate from physical Template layout and require the ReportVersion to identify the exact interpretation standard used.

The current implementation has a persistent shared-BANK Template catalog, canonical Metric rows, generic identity approvals, canonical facts and provenance. It does not yet persist a versioned SemanticMappingRule catalog. This proposal specifies the smallest relational layer that can close that gap without placing semantic meaning in TemplateColumnSlot or hardcoding workbook coordinates.

This document is design only. No ORM, migration, seed data, approval, ingestion or operational database change is authorized.

## 2. Current implementation facts and compatibility constraints

1. `CompanyTableTemplateVersion` and `TemplateLayoutNode` already provide immutable structural version identity and node scope.
2. `TemplateColumnSlot` is physical layout metadata. It must remain free of Metric/Dimension meaning.
3. `FinancialMetric` is the stable Metric catalog. The canonical writer resolves a Metric using an active identity binding and approval scoped to `industry_code`.
4. `CanonicalDimensionMember` persists approved dimension/value identities in a fact's dimension set; the reviewed models do not expose a separately versioned semantic rule catalog.
5. `CanonicalReportVersion` already stores the exact `template_version_id`, template hash and template approval reference, but has no `interpretation_standard_version_id`.
6. `CanonicalFactProvenance` currently has a UNIQUE `fact_id` constraint (one provenance row per fact). DB-DES-009's broader one-to-many provenance proposal is therefore not yet implemented. This proposal does not silently change that cardinality.
7. `CanonicalInputSpec` and `PlannedFact` carry selected Metric, dimensions, temporal values and approval references, but no durable SemanticMappingRule identity. A future adapter integration must preserve that rule identity through Admission and Writer rather than dropping it.

## 3. Proposed relational model

### 3.1 `canonical_interpretation_standard_versions`

One immutable version is the approval bundle selected by a ReportVersion.

| Field | Proposed meaning |
|---|---|
| `interpretation_standard_version_id` | Integer PK |
| `industry_code` | Controlled industry scope; BANK for the first slice |
| `report_type_id` | FK to controlled canonical report type |
| `template_version_id` | FK to exact approved shared TemplateVersion |
| `version_number` / `version_label` | Positive sequence and stable human-readable label |
| `status` | DRAFT / APPROVED / RETIRED |
| `standard_sha256` | Hash of the complete canonical standard payload (rules, paths, dimensions, normalization profile) |
| `approval_ref` | FK to generic canonical approval; required only for APPROVED/RETIRED-after-approval |
| `created_by`, `created_at`, `approved_by`, `approved_at`, `retired_by`, `retired_at` | Lifecycle attribution |

Constraints:
- Unique `(industry_code, report_type_id, template_version_id, version_number)` and unique label within the same scope.
- At most one APPROVED interpretation version for one exact industry/report/template-version scope.
- DRAFT has no approval fields; APPROVED requires active approval reference and attribution; RETIRED preserves prior approval lineage.
- An approved version and every child rule/path are immutable. Any semantic change creates a new version; no in-place edits.
- Approval scope binds industry, report type, template ID, template version label, template hash, interpretation version label and standard hash. The approval must not be a generic approval of only the word “BANK”.

The shared BANK Template remains scoped by `(industry_code='BANK', report_type_id)`. Company identity is not part of this standard scope; the company-specific fiscal calendar and report periods remain selected separately.

### 3.2 `canonical_semantic_mapping_rules`

One row binds one complete source context to one canonical output.

| Field | Proposed meaning |
|---|---|
| `semantic_mapping_rule_id` | Integer PK |
| `interpretation_standard_version_id` | FK to exact interpretation version |
| `layout_node_id` | FK to TABLE/SUBTABLE node in that exact TemplateVersion |
| `source_context_key` | Canonical JSON containing the complete ordered row path, ordered header path, and only explicitly approved contextual qualifiers |
| `source_context_sha256` | SHA-256 of canonical context JSON; deterministic lookup key |
| `column_slot_id` | Optional FK when the approved rule genuinely requires a positional/slot distinction; not a default substitute for semantic paths |
| `metric_external_identity` / `metric_approval_ref` | Approved canonical Metric identity and its approval reference |
| `temporal_type` | INSTANT or DURATION |
| `duration_basis` | NULL for INSTANT; explicit YTD for BANK PERIODIC_FINANCIAL DURATION |
| `source_unit`, `source_currency`, `source_scale` | Explicit source measurement contract |
| `scenario` | ACTUAL / FORECAST / PLAN |
| `aggregation_role` | COMPONENT / SUBTOTAL / TOTAL / RECONCILIATION / MEMO, as supported by the reviewed accounting structure |
| `aggregation_group_code` | Optional stable grouping for non-additive related presentations |
| `value_state_policy` | Explicit source value/blank handling policy |
| `rule_fingerprint` | Hash of the immutable rule payload, including dimension children |

The logical unique key is `(interpretation_standard_version_id, source_context_sha256)`. The canonical JSON is retained, not only its hash, so reviewers can inspect the exact source path and reproduce the lookup. A hash collision or a same-hash/different-payload case is a hard integrity error.

Matching rules:
- Include the TABLE/SUBTABLE node, full ordered row-axis path, full ordered column-header path and every context qualifier required to distinguish meaning.
- Do not use the raw coordinate as the semantic identity by default. A coordinate or ColumnSlot may be included only when the approved Template explicitly defines a positional distinction and the matcher proves that position.
- No fuzzy matching, partial path, neighboring-column fallback, implicit wildcard, or generic OTHER rule.
- Zero matching rules or more than one matching rule rejects the entire report.
- Exact source context must be reconstructed from the approved Template and workbook observations before rule lookup.

### 3.3 `canonical_semantic_mapping_rule_dimensions`

One child row per Dimension required by the rule.

| Field | Proposed meaning |
|---|---|
| `semantic_mapping_rule_dimension_id` | Integer PK |
| `semantic_mapping_rule_id` | FK to rule |
| `dimension_external_identity` / `dimension_approval_ref` | Approved Dimension identity and approval |
| `dimension_value_external_identity` / `dimension_value_approval_ref` | Approved controlled value identity and approval |
| `ordinal` | Deterministic order for canonical serialization |

Constraints:
- Unique `(semantic_mapping_rule_id, dimension_external_identity)`: one value per Dimension per rule.
- The value must be approved under the stated Dimension and applicable scope.
- No raw row label, company name, currency label or arbitrary workbook string may create a Dimension value during ingestion.
- Rule dimensions are sorted deterministically when constructing the canonical DimensionSet.

### 3.4 Row/Header path representation

For the first implementation slice, the ordered paths may be stored as canonical JSON snapshots inside `source_context_key`, with explicit arrays for row-axis and header-axis levels. Each level retains source coordinate, literal text, normalized token, level role and merged-anchor provenance where applicable.

This avoids adding separate path tables before the first implementation proves reuse and query needs. If path reuse, alias governance or independent path lifecycle later requires normalization, dedicated version-scoped path/level tables can be added additively. A JSON path is not permission to discard the exact source evidence or normalize labels heuristically.

## 4. ReportVersion and provenance linkage

1. Add nullable `interpretation_standard_version_id` FK to `canonical_report_versions` for historical compatibility. Existing rows remain NULL; do not guess/backfill.
2. New Excel ReportVersions must provide exactly one APPROVED interpretation version whose industry, report type and TemplateVersion match the ReportVersion's company, report type and exact template FK/hash.
3. Add `semantic_mapping_rule_id` FK to `canonical_fact_provenance`. Every new Excel fact must point to exactly one rule belonging to the interpretation version bound to its ReportVersion.
4. The Adapter/Candidate/Admission/Writer pipeline must carry the exact rule ID and standard version ID end-to-end. The Writer re-resolves the active approval, rule fingerprint, metric binding, dimensions and TemplateVersion; it must not trust caller-supplied labels or an unverified ID.
5. Keep the current one-provenance-row-per-fact uniqueness for the first single-source proof unless a concrete multi-input fact is demonstrated. If multi-input provenance is required, design a separate additive cardinality change with DB-DES-009 reconciliation; do not remove the UNIQUE constraint implicitly.
6. Historical facts with no semantic rule remain readable under their existing provenance contract; they are not retroactively assigned a rule.

## 5. Temporal and value boundary

- The semantic rule supplies expected temporal kind and duration basis; the actual Jalali start/end are still explicit per-coordinate period assignments.
- A rule cannot store a single report-wide period where rows have INSTANT/DURATION exceptions.
- INSTANT requires no duration basis. DURATION requires YTD or STANDALONE; BANK PERIODIC_FINANCIAL accepts only YTD as already enforced by Candidate, Admission and Writer.
- Fiscal-year start comes from the company's persisted fiscal calendar, not from a guessed workbook default.
- Source monetary amounts retain the project-wide million-Rial reporting scale. EPS remains Rial/share; rates and ratios remain non-monetary types. No decimal values are introduced into persisted canonical facts.
- Source denomination (for example, foreign-currency deposits) is a semantic Dimension only when explicitly supported; it must not be confused with the reporting currency of the numeric amount.
- Actual, Forecast and Plan remain distinct scenario values; a textual forecast narrative is not a FinancialFact.
- Aggregation role is not a replacement for Metric/Dimension identity. It is a control that prevents summing a subtotal/total with its components or double-counting summary/detail presentations.

## 6. Lifecycle and approval

- DRAFT standard versions may be edited only before approval.
- Approval is a separate lifecycle action requiring an authorized actor and an active generic CanonicalApproval with exact scope/hash.
- APPROVED versions and their child rules are immutable.
- A semantic correction, changed Metric/Dimension, unit, temporal rule, row/header path, aggregation role or precedence requires a new interpretation-standard version.
- RETIRED versions remain available to validate historical ReportVersions but cannot be selected for new ingestion.
- No auto-approval is permitted because a source workbook was inspected or because a candidate mapping passed tests.
- The UI must not expose “approve” until actor authentication/authorization is established; current repository actor strings alone do not authenticate a person.

## 7. Required atomic validation

Before creating any canonical fact:
1. Resolve the exact APPROVED TemplateVersion and its matching APPROVED interpretation-standard version.
2. Reconstruct the exact complete row/header/context path from observations and the matched layout node.
3. Resolve exactly one SemanticMappingRule by its full context hash and compare the canonical JSON payload.
4. Verify rule, metric, Dimension and Dimension-value approvals and all scopes.
5. Validate metric flow/stock against temporal type; validate duration basis and explicit Jalali period.
6. Validate unit, currency, scale, scenario, value-state and aggregation role.
7. Reject duplicate canonical identities and conflicting summary/detail rules across the entire report.
8. Carry rule identity into provenance and commit all report/facts/provenance atomically under the existing ingestion transaction contract.

Any missing, ambiguous, stale, revoked, cross-scope, conflicting or unapproved mapping rejects the whole report. No partial admission and no guessed mapping.

## 8. Migration sequence proposal (not authorization)

1. **Design/owner review:** approve the logical fields, key semantics, approval scope, lifecycle and provenance linkage.
2. **ORM-only implementation:** add models and constraints plus pure repository/resolver contracts; do not touch operational DB.
3. **Tests:** cover exact-path success, unknown path, duplicate rule, hash/payload mismatch, wrong TemplateVersion, wrong industry/report type, revoked approval, wrong Metric temporal type, dimension mismatch, subtotal/duplicate controls, and historical NULL standard compatibility.
4. **Migration design:** add the three semantic tables and additive ReportVersion/provenance FKs; include SQLite-compatible partial unique indexes and FK checks. No data backfill.
5. **Adapter/Admission/Writer integration:** carry rule and standard IDs and fail closed; retain current explicit period assignment DTO.
6. **Independent later-period Workbook acceptance:** prove structural and semantic stability; if changed, create a reviewed new Template/interpretation version rather than weakening matching.
7. Only after owner approval and migration rehearsal may an operational migration be separately considered.

## 9. Open design decisions

These decisions require owner review before implementation:
1. Is one interpretation-standard version per exact BANK/report-type/TemplateVersion the accepted bundle boundary?
2. Should the canonical path snapshot use canonical JSON plus SHA-256 as proposed, or should normalized row/header path tables be introduced immediately?
3. Is `aggregation_role` plus optional group code sufficient for V1 duplicate/subtotal controls, or is a separate explicit reconciliation-rule child table required?
4. Should provenance remain one-to-one for V1, with multi-input support deferred until a real fact requires it?
5. Should `column_slot_id` be nullable and exceptional, as proposed, or must all mappings use path-only keys?

No decision is assumed. The T07 proof in DB-ING-013 is a test case for this design, not an approved mapping.

## 10. Acceptance and non-goals

This proposal is acceptable as a basis for owner review only when it preserves:
- strict separation of layout and semantic mapping;
- complete ordered row/header path matching;
- exact TemplateVersion and interpretation-version lineage;
- approved Metric/Dimension identities and scoped approval;
- explicit per-coordinate temporal periods;
- source unit/currency/scale and scenario semantics;
- subtotal/duplicate controls;
- immutable versioning and fail-closed atomic ingestion;
- compatibility with historical NULL interpretation-standard references.

It does not approve the Parsian Candidate, assign any production Metric/Dimension IDs, define all BANK Metrics, authorize a migration, or close Task 033. Task 033 remains PARTIAL pending owner-approved semantic mapping and independent later-period Workbook acceptance.

## 11. Reconciliation corrections after cross-document review — 2026-12-09

This section is normative for this proposal and supersedes conflicting statements in §§3–9 above. The earlier draft exposed useful concepts but did not fully reconcile DB-DES-014 and DB-DES-009. Do not implement the earlier conflicting formulations.

### 11.1 Semantic match identity versus physical evidence

The earlier draft placed source coordinates in the canonical JSON path snapshot while also stating that coordinates were not semantic identity. That is ambiguous and can make the same meaning at a different physical location produce a different rule key.

The contract is corrected as follows:

- **Semantic match key:** exact TemplateVersion + layout node + complete resolved ordered HeaderPath identity + complete resolved ordered RowAxisPath identity + only approved semantic qualifiers. A ColumnSlot identity may be added only where DB-DES-014 explicitly permits and the approved template demonstrates that physical position is semantically distinguishing.
- **Path content:** ordered level identities and approved normalized tokens/aliases; no raw cell coordinate participates in the semantic hash.
- **Physical evidence/provenance:** source coordinates, header anchor coordinates, merged-range geometry, observation IDs, literal source text and source worksheet are retained as evidence references separate from the match key. They explain how the paths were resolved; they do not define semantic identity.
- A canonical serialization/hash may be used as a deterministic index over the resolved path identities, but it is derived from those identities and qualifiers. It is not a substitute for the versioned path records or their relational integrity.

This is consistent with DB-DES-014: the Header is a versioned ordered definition, merged-cell propagation is bounded by exact merged geometry, and row-axis hierarchy is resolved separately. Arbitrary blank fill, fuzzy aliases, or coordinate-only matching remain prohibited.

### 11.2 HeaderPath and RowAxisPath are first-class versioned structures

The earlier proposal's JSON-only path storage is not sufficient as the physical model. DB-DES-014 requires level boundaries, ancestry, approved normalization/aliases, and a complete row-axis path. The current ORM has `TemplateHeaderBinding`, `TemplateHeaderCell`, and `TemplateColumnSlot`, but it does not yet persist the complete resolved hierarchical HeaderPath and RowAxisPath contract.

The physical design must therefore include version-scoped relational path structures (or an equivalent normalized structure with enforceable composite FKs), at minimum:

- Header definition bound to one exact TemplateVersion/layout node and OWN/INHERIT rule;
- ordered Header levels with their approved roles and source evidence references;
- resolved HeaderPath per DATA ColumnSlot, preserving level order and parent ancestry;
- RowAxis definition per applicable layout node;
- ordered RowAxisPath levels and approved row-label identities/aliases;
- exact TemplateVersion and node ownership enforced by composite FKs, not application-only checks;
- merged-range anchor/coverage evidence retained separately from normalized path identity.

The exact table names may be finalized during ORM design, but the logical entities and ownership constraints are required. The earlier statement that canonical JSON alone is the V1 path representation is withdrawn. Canonical JSON may remain as a reproducible hash payload/cache, not the authoritative path model.

### 11.3 Rule-to-template ownership and composite integrity

A semantic rule's `layout_node_id` must be proven to belong to the same `template_version_id` as its InterpretationStandardVersion. A simple FK to `template_layout_node.node_id` is insufficient as a cross-version integrity contract.

Likewise:
- a HeaderPath must belong to the exact node/TemplateVersion and resolved ColumnSlot;
- a RowAxisPath must belong to the exact node/TemplateVersion;
- an optional ColumnSlot must belong to that same node and be an approved DATA slot;
- an inherited HeaderPath must resolve through the approved OWN/INHERIT chain without creating duplicate child ownership;
- a Rule must be scoped to the exact interpretation version containing those paths.

Use composite UNIQUE keys and composite FKs where supported by the existing SQLite/SQLAlchemy pattern; where SQLite cannot enforce the full cross-table condition directly, use a narrowly defined trigger plus service validation and adversarial tests. Python-only validation is not sufficient for version ownership.

### 11.4 ReportVersion interpretation bundle and provenance cardinality

DB-DES-009 §22.3 requires a ReportVersion's TemplateVersion and InterpretationStandardVersion to be linked by a composite FK so the selected interpretation bundle is for that exact TemplateVersion. New Excel ReportVersions must have both references; historical legacy rows may remain NULL under an explicit compatibility boundary. The earlier proposal's loose independent FKs are insufficient.

DB-DES-009 §7 and §22.5 define provenance as one row per independent source input, with one-to-many support from a Fact. The current ORM's UNIQUE `fact_id` is a **current implementation gap**, not the target design. The earlier V1 suggestion to preserve one-to-one provenance is withdrawn. Future migration design must remove/replace that uniqueness and implement the approved structural identity + input-role uniqueness contract, while addressing SQLite NULL semantics for optional ColumnSlot. This does not claim that the current Parsian workbook proves a multi-input Fact: direct mapping is the currently evidenced path; multi-input remains an architectural capability that needs a concrete fixture before it is used.

A source cell coordinate is not made a permanent provenance key merely to work around nullable composite uniqueness. If two independent observations can share node/slot/rule/input-role, the model must define a stable source-observation/input identity or a distinct approved role.

### 11.5 Scenario, units, scale and canonical normalization

The earlier proposal's standalone `scenario` output field must not bypass DB-DES-009's rule that scenario and other value-defining distinctions participate in the approved DimensionSet and Fact identity. The Rule resolves the approved scenario Dimension member (when applicable); the resulting fact candidate carries the exact approved Dimension selection.

The Rule/standard must also declare both source and canonical measurement semantics, consistent with DB-DES-009:
- source unit, currency, basis and scale;
- canonical unit, currency and basis;
- exact approved transformation/normalization policy and its approval reference;
- value type and Metric flow/stock compatibility;
- explicit value-state policy.

The project-wide owner decision remains authoritative: monetary report values are standardized to million Rial, including FX-equivalent monetary report amounts; EPS remains a non-monetary per-share measure and must not be scaled as a monetary amount. Do not introduce a second generic monetary scale or infer an FX currency code that the report does not state.

### 11.6 Temporal mapping versus actual PeriodAssignment

The Rule declares expected temporal kind and, for DURATION, the approved duration-basis class. It does not invent the actual Jalali start/end dates. Those remain explicit per-coordinate PeriodAssignment values and must be carried through Candidate/Admission/Writer. The Rule must not encode one fixed report-wide period, and the period assignment's origin/evidence must remain auditable through the ingestion plan.

For BANK PERIODIC_FINANCIAL, the already implemented YTD-only rule remains authoritative. A mapping rule that declares STANDALONE for a DURATION fact in that report family is invalid and must be rejected before Writer.

### 11.7 Aggregation semantics are not enforcement by a label alone

The earlier wording implied that `aggregation_role` alone prevents adding subtotals to components. It does not. The role is descriptive metadata; it cannot by itself enforce downstream query behavior or establish accounting relationships.

For V1:
- preserve the source-reported row role (component/subtotal/total/memo) as an explicit approved semantic attribute;
- separately validate canonical Fact identity conflicts and exact duplicate source mappings during whole-report admission;
- do not calculate or persist derived totals or quarter differences;
- do not sum component and subtotal facts together in any downstream aggregation unless a separately approved aggregation/reconciliation contract explicitly defines the operation;
- before enabling analytics aggregation, define an explicit versioned non-additivity/reconciliation relation (or equivalent consumer-enforced contract) and test subtotal/component adversarial cases.

This is especially important for DB-ING-013 T07: C272 and C274 are reported subtotal/total rows and must not be treated as additional components. The evidence does not establish a grand total across C274 and C275.

### 11.8 Corrected implementation gate

The implementation gate is now:

1. Reconcile the logical path entities and exact TemplateVersion/node/slot ownership with DB-DES-008 and DB-DES-014.
2. Reconcile InterpretationStandardVersion, ReportVersion composite binding, DimensionSet and one-to-many provenance with DB-DES-009.
3. Define the source/canonical unit and basis contract and its approval references.
4. Define the explicit PeriodAssignment evidence/origin path.
5. Define subtotal/non-additivity semantics separately from mere role labels.
6. Only then freeze ORM models and migration DDL.

Until these points are reconciled and owner-approved, no ORM, migration, operational DRAFT, seed, approval or ingestion change is authorized.

### 11.9 Additional current-ORM integrity gaps identified

The following are observed implementation facts and must be represented in the eventual ORM/migration checklist:

- `TemplateLayoutNode` stores `template_version_id`, but its current declared composite identity is `(node_id, worksheet_id)`; add a unique key that permits downstream composite FKs to prove `(node_id, template_version_id)`.
- `TemplateColumnSlot` currently has only a simple FK to `node_id`; its composite ownership under the exact node and TemplateVersion must be enforceable before a SemanticMappingRule may reference it.
- `TemplateColumnSlot.header_path_key` is nullable free text, not an FK to a versioned HeaderPath. It cannot currently prove the complete ordered HeaderPath required by DB-DES-014.
- `TemplateHeaderBinding` and `TemplateHeaderCell` persist OWN/INHERIT and ordered source cells, but no normalized hierarchical Header levels, resolved per-slot HeaderPath, approved aliases/normalization profile, or explicit merged-range-to-level path relationship.
- The reviewed ORM has no RowAxis definition/path tables. Row-axis hierarchy is not currently persistable as a versioned relational identity.
- `CanonicalDimensionMember` stores dimension and value identities as strings plus approval references and a unique member per dimension; the reviewed model does not FK the value identity to a controlled DimensionValue catalog row. The target design must ensure every value belongs to the exact Dimension and that both are approved in the interpretation scope.
- `CanonicalDimensionSet.canonical_key` is unique, but the DB-DES-009 requirement to verify that its member rows exactly reproduce that key must be implemented and tested; uniqueness of the text key alone is insufficient.
- `CanonicalReportVersion` has a nullable `template_version_id` but no interpretation-standard FK or composite bundle constraint. The new-Excel mandatory binding and legacy NULL boundary must be explicit.
- `CanonicalFactProvenance` currently requires a source coordinate and has UNIQUE `fact_id`; both differ from the DB-DES-009 target of structural semantic provenance with one row per independent input and optional diagnostic locator. The migration must not silently preserve the current one-to-one/mandatory-coordinate shape as the new contract.

### 11.10 Scenario identity requires explicit reconciliation

The previous §11.5 wording that scenario must always be a DimensionSet member is too categorical. DB-DES-009 includes a `scenario_code` field in its proposed Fact fields, while a later rule states that scenario and other value-defining distinctions must participate in the DimensionSet. The current implementation has `CanonicalReportVersion.scenario_approval_ref` and `CanonicalFinancialFact.scenario` as separate fields, while Fact uniqueness excludes scenario.

Therefore the final contract must explicitly decide one canonical identity model before ORM work:
- scenario is part of the approved DimensionSet and the separate Fact scenario field is removed/derived; or
- scenario remains an explicit Fact/ReportVersion attribute and is included in the Fact uniqueness key and all relevant scope constraints.

A hybrid in which scenario changes the value but is excluded from canonical Fact identity is invalid. This remains an owner/design decision; no option is assumed by DB-DES-017.



## 12. Relational HeaderPath and RowAxisPath persistence contract — implementation-ready design draft

This section converts §§11.2–11.3 into a concrete relational decomposition for review. It is a design draft, not ORM or migration authorization. It deliberately preserves the existing physical Template catalog and does not place Metric/Dimension meaning in ColumnSlot.

### 12.1 Ownership and version identity prerequisites

Before adding path entities, the Template catalog needs composite identity targets that can be referenced by downstream FKs:

- Add a candidate UNIQUE key on (node_id, template_version_id) to template_layout_node. The existing worksheet FK already proves that the worksheet belongs to the same version, but downstream entities need the direct node/version pair.
- Add a candidate UNIQUE key on (column_slot_id, node_id) to template_column_slot; the node/version pair then proves the slot's version transitively. A direct slot/version key may be added if it materially simplifies SQLite composite FK declarations.
- Add equivalent scoped unique keys for each new path identity, always including template_version_id and owner node_id.
- Every child-level table must carry the parent scope columns needed for a composite FK. A single integer FK to a globally unique surrogate ID is not enough to prove same-version ownership.

These are additive constraints; no existing identifier is reinterpreted.

### 12.2 Header definition and levels

Proposed logical entities:

1. **HeaderDefinition** — one OWN definition per owning node and TemplateVersion; references the existing template_header_binding and records its controlled definition revision / normalization-profile identity. An INHERIT node does not create a duplicate definition.
2. **HeaderLevel** — ordered level rows under one HeaderDefinition, with a controlled level role, required/optional status, and reference to the corresponding HEADER range / level boundary. Unique order is enforced within the definition.
3. **HeaderLabelIdentity** — version-scoped normalized label identity, retaining its canonical token and normalization-profile reference. It is not a free-text fuzzy alias table.
4. **HeaderLabelAlias** — explicit approved alias-to-label relation, unique within the applicable profile/scope; no automatic synonym expansion.
5. **HeaderPath** — a reusable ordered semantic path under one HeaderDefinition. It is not identified by a physical column coordinate. Its unique key is the definition plus a deterministic path fingerprint derived from ordered HeaderLevel + HeaderLabelIdentity members.
6. **HeaderPathLevel** — one row per ordinal in a HeaderPath, FK-linked to the exact HeaderLevel and HeaderLabelIdentity. Enforce unique ordinal and one member for each level in a path.
7. **HeaderPathSlotBinding** — maps a physical DATA ColumnSlot to a HeaderPath for an OWN definition. Multiple slots may reference the same path; this is important because repeated identical headers are not automatically distinct semantics. If two such slots must be distinguished, the approved semantic rule must explicitly use the slot as a qualifier.

Header level observations remain separate from path identity. The existing template_header_cell records may be linked to HeaderLevel through a dedicated observation relation; merged-range anchor and coverage geometry must likewise be retained as structural evidence, not inserted into the HeaderPath fingerprint. A level may reference multiple observed cells where the approved range/merge geometry requires it.

### 12.3 Header inheritance resolution

Keep the existing OWN/INHERIT binding as the authority. For an INHERIT child, resolve the parent's HeaderDefinition and HeaderPath/ColumnSlot bindings by reference; do not copy path levels or create a second semantic HeaderPath owned by the child.

A separate **ResolvedHeaderSlot** relation (or equivalent deterministic view) may record the consumer node, exact TemplateVersion, inherited source node, source ColumnSlot, and HeaderPath. Composite FKs prove that both nodes and the slot belong to the same TemplateVersion. A narrow trigger/service invariant must prove that the source node is the approved source_node_id reached through the existing INHERIT chain and that the slot role is DATA. This relation is a resolution binding, not a new Header definition.

### 12.4 RowAxis definition, labels, and paths

Proposed logical entities:

1. **RowAxisDefinition** — one versioned definition per applicable layout node and TemplateVersion, with explicit row-label range ownership and normalization-profile identity.
2. **RowAxisLevel** — ordered hierarchy levels, including controlled roles such as section, category, subcategory, and leaf where supported by evidence. The role vocabulary must be finite and versioned.
3. **RowLabelIdentity** — normalized, scope-bound label identity; raw workbook text and source coordinates remain evidence, not canonical identity.
4. **RowLabelAlias** — explicit approved alias relation with exact scope and normalization profile.
5. **RowAxisPath** — reusable complete ordered path under one RowAxisDefinition, with a deterministic fingerprint derived from its ordered label identities and level identities.
6. **RowAxisPathLevel** — ordered path members, each FK-linked to the exact RowAxisLevel and RowLabelIdentity. Parent ancestry is represented by ordinal/level membership, not by flattening labels into one string.
7. **RowAxisObservationBinding** — binds an observed source row / row-label evidence record to a resolved RowAxisPath for the exact node/version. It stores physical row coordinates and observation references separately from the path fingerprint. Repeated identical paths at different rows may share one RowAxisPath while retaining separate observation bindings.

No row label is automatically a FinancialMetric. The RowAxisPath is only one input to SemanticMappingRule resolution.

### 12.5 Semantic rule key and relational links

The SemanticMappingRule should reference, rather than duplicate, the normalized path structures:

- interpretation_standard_version_id;
- template_version_id (same exact version as the standard);
- layout_node_id (same version);
- header_path_id (resolved for that node/version, including valid inheritance);
- row_axis_path_id (same node/version);
- an explicit controlled qualifier fingerprint where the approved contract requires additional context;
- the canonical Metric, DimensionSet / Dimension members, temporal expectation, source and canonical measurement contracts, value-state policy, and source aggregation role.

The unique semantic key is the complete scoped tuple plus the canonical qualifier fingerprint—not a raw coordinate and not a concatenated display label. The hash is an index/verification aid; relational path rows remain authoritative. A rule cannot reference a HeaderPath or RowAxisPath from another TemplateVersion, another node, or another InterpretationStandardVersion.

### 12.6 Composite-FK matrix and SQLite enforcement

The ORM/migration design must explicitly provide these ownership checks:

| Child relation | Required parent identity | Required invariant |
|---|---|---|
| HeaderDefinition | node + TemplateVersion | node belongs to exact version; node binding is OWN |
| HeaderLevel | HeaderDefinition + version | level belongs to exact definition; ordinal unique |
| HeaderPath | HeaderDefinition + version | path belongs to exact definition; fingerprint unique within definition |
| HeaderPathLevel | HeaderPath + HeaderLevel + version | level is part of the same definition; one ordered member per level |
| HeaderPathSlotBinding | ColumnSlot + HeaderPath + node/version | slot is DATA and belongs to the definition's owner node/version |
| ResolvedHeaderSlot | consumer node + source node + slot + path + version | source node is the approved INHERIT target; no child duplicate ownership |
| RowAxisDefinition | node + TemplateVersion | exact node/version ownership |
| RowAxisPathLevel | RowAxisPath + RowAxisLevel + version | level belongs to the same definition; ordinal unique |
| RowAxisObservationBinding | row observation + RowAxisPath + node/version | physical observation is inside the owning node's approved row-label range |
| SemanticMappingRule | standard + node + HeaderPath + RowAxisPath + version | every referenced object belongs to the same exact version/scope |

Use composite UNIQUE/FK constraints where SQLite permits. For cross-row invariants SQLite cannot express declaratively (notably OWN/INHERIT chain validation and DATA-role checks), use narrowly scoped triggers plus repository validation and adversarial database tests. Do not rely on ORM relationships or Python-only checks for ownership integrity. Migration design must also verify SQLite foreign_key_check and trigger behavior on the supported SQLite version.

### 12.7 Evidence versus identity

The following remain physical evidence and must not enter semantic path fingerprints: source coordinates, row/column indices, literal cell text as observed, merged-range anchor/coverage coordinates, worksheet observation IDs, and workbook artifact hash. They are attached through evidence/observation relations and ultimately provenance.

The following define path identity: exact TemplateVersion-scoped definition, ordered level identities, approved normalized label identities, and explicit versioned qualifiers. A changed physical location with the same approved meaning can therefore resolve to the same path identity, while a changed level or normalized meaning creates a different path identity/version.

### 12.8 Explicit non-decisions and next design gate

This decomposition does not settle the separate Scenario identity choice in §11.10, does not approve any Header/RowAxis labels for the Parsian workbook, and does not define a production normalization profile or alias vocabulary. Those remain separate review gates. It also does not authorize implementation of Dimension catalogs, provenance migration, ORM changes, migrations, seed data, approvals, or ingestion.

Before ORM design begins, the next review must reconcile this path model with DB-DES-008's Header OWN/INHERIT and ColumnSlot ownership details, then produce one small adversarial relational example proving: (a) same path reused by multiple physical slots, (b) a different parent level produces a different path, (c) an inherited child references rather than duplicates the parent path, and (d) cross-TemplateVersion references are rejected by the database.


### 12.9 Reconciliation with DB-DES-008: direct-parent inheritance and no raw-cell archive

A focused cross-check against DB-DES-008 exposed two constraints that narrow §12:

1. **Inheritance is direct-parent only in V1.** An INHERIT binding must reference the node's direct parent, not an arbitrary ancestor or unrelated node. The ResolvedHeaderSlot relation therefore validates exactly one direct-parent hop and rejects chains that skip a parent. The child references the parent's slots/path definitions and must not copy them.
2. **Do not persist raw workbook cell text as a general evidence archive.** DB-DES-008 prohibits storing the workbook grid, raw cell values, or duplicated header text. For the approved Template contract, persist only the controlled Header/Row label identities and their explicitly approved normalized tokens/aliases, plus the minimum structural locator/evidence references needed to validate the template. Raw observed cell text is transient input to deterministic resolution and is not retained as a separate raw-cell record. Existing TemplateHeaderCell.expected_text is an observed current implementation field and must be reconciled in future ORM design with this no-raw-archive boundary; §12 does not authorize expanding or duplicating it.
3. **Path-level evidence must be structural, not a second copy of source data.** Coordinates, range IDs, merged-range geometry, observation identifiers, and artifact hash may be retained as structural references. Literal workbook values are not. Where exact sample label text is required for template matching, it belongs only in the controlled approved label definition, not in a parallel raw observation table.

These constraints supersede any broader reading of §12.2, §12.4, or §12.7 that could imply arbitrary literal cell text persistence. The rest of the relational ownership and path-identity model remains unchanged.


### 12.10 Consumer-scoped Header resolution for direct-parent INHERIT

Section 12.5 must not be read as requiring the HeaderPath owner node to equal the SemanticMappingRule consumer node. That equality is valid for OWN, but false for a child whose Header binding is INHERIT. DB-DES-008 requires the child to reference the direct parent's Header definition and slots without copying them; DB-DES-014 still requires the semantic rule to be scoped to the actual table/subtable whose row-axis and extracted values are being interpreted.

The relational contract is therefore refined:

1. **OWN resolution:** the consumer node owns its HeaderDefinition, HeaderPath, ColumnSlot, and HeaderPathSlotBinding. Its resolved-header reference points to that same-node binding.
2. **INHERIT resolution:** the consumer child has one `ResolvedHeaderSlot` row for each inherited DATA slot. The row records the consumer node/version, the direct source parent node, the parent's ColumnSlot, and the parent's HeaderPath. It references those parent-owned records; it does not create child copies.
3. **SemanticMappingRule ownership:** a rule is scoped to the consumer `layout_node_id` and references the consumer's resolved-header binding (or an equivalent versioned resolved-slot identity), not a HeaderPath falsely asserted to be owned by the consumer node. Its RowAxisPath is owned by the consumer node. This allows the same parent HeaderPath to participate in distinct child rules with different row-axis meaning.
4. **Direct-parent enforcement:** the source node must equal the consumer node's `parent_node_id`; both nodes and all referenced slots/paths must belong to the same exact TemplateVersion and worksheet. A grandparent, sibling, unrelated node, or cross-version source is rejected.
5. **OWN/INHERIT mode enforcement:** OWN consumers may resolve only their own slots and paths; INHERIT consumers may resolve only the direct parent's slots and paths. A consumer cannot mix local and inherited slots in V1.
6. **No duplicate physical identity:** the resolved binding is a relationship/lookup identity, not a copied ColumnSlot. It must be unique by consumer node + source slot (and exact TemplateVersion), and it must not create a second extraction owner or alter extraction-span ownership.
7. **Rule uniqueness:** the semantic rule's complete key uses the consumer node, resolved Header binding identity, consumer RowAxisPath, InterpretationStandardVersion, and approved qualifiers. The parent HeaderPath identity is included through the resolved binding. Raw coordinates and observed text remain excluded from semantic fingerprints.

### 12.11 Adversarial relational acceptance examples

The future ORM/migration test suite must demonstrate these cases at the database boundary, not only through Python resolver tests:

- **Shared path, different physical slots:** two DATA slots under one OWN definition may bind to the same HeaderPath. They remain the same header meaning; a rule cannot distinguish them by position unless an explicitly approved positional qualifier is part of the rule key.
- **Different parent, different path:** two HeaderPaths with the same leaf label but different ordered parent levels have different path fingerprints and cannot collide.
- **Direct-parent inheritance:** a SUBTABLE consumer resolves the parent's slot/path through ResolvedHeaderSlot; no child-owned duplicate HeaderPath or ColumnSlot is inserted.
- **Wrong ancestor:** a child attempting to resolve from its grandparent rather than its direct parent is rejected.
- **Cross-version reference:** a consumer in TemplateVersion V2 cannot reference a slot, path, definition, or source node from V1, even if their surrogate IDs are otherwise valid.
- **Wrong binding mode:** an OWN node cannot consume a parent's path; an INHERIT node cannot insert local override slots in V1.
- **Wrong node role:** a LABEL/CONTEXT/UNCLASSIFIED slot cannot be resolved as a DATA Header slot for a SemanticMappingRule.
- **Duplicate consumer binding:** the same consumer node/source slot cannot have two competing resolved Header bindings.
- **No raw archive:** persistence contains only controlled label identities/tokens and structural references; it does not retain arbitrary workbook cell text, full grid values, or copied Header text as a parallel evidence archive.

These examples refine the composite-FK matrix in §12.6. Where SQLite cannot express the direct-parent or binding-mode invariant with declarative constraints alone, use a narrowly scoped trigger plus repository validation and adversarial database tests. No trigger, ORM, migration, test, seed, approval, or ingestion change is authorized by this design section.

### 12.12 Corrected Rule foreign-key target

For clarity, the earlier §12.5 phrase "Rule references HeaderPath" is shorthand only and must not be implemented as a direct same-node FK for INHERIT consumers. The preferred relational target is the consumer-scoped `ResolvedHeaderSlot` identity. The rule retains its consumer `layout_node_id`; its resolved Header binding must prove the same consumer node and TemplateVersion, while the binding separately proves the direct-parent source slot/path and same-version ownership. For OWN nodes, the resolved binding may be a direct binding to the node's own slot/path or a uniform ResolvedHeaderSlot row. The final ORM may choose either representation, but the database must preserve the invariants above.

This correction supersedes any literal interpretation of §12.5 or §12.6 that would require an inherited HeaderPath itself to be owned by the child node.

### 12.13 RowAxis observation identity and row-grain cardinality

The reusable `RowAxisPath` and the physical row that resolves to it are different identities. The relational design must make that separation enforceable:

1. **Path reuse:** `RowAxisPath` is unique by its exact RowAxisDefinition plus ordered level/label identities and path fingerprint. It contains no source row number, cell coordinate, workbook hash, or observation ID. Multiple physical rows may resolve to the same path.
2. **One row binding per consumer row in V1:** `RowAxisObservationBinding` identifies the consumer layout node, exact TemplateVersion, physical source row index, and the resolved RowAxisPath. Its candidate uniqueness is `(consumer_node_id, source_row_index)` within that TemplateVersion. This is a row-grain rule, not a semantic path key.
3. **No implicit many-to-many row meaning:** V1 assumes one resolved row-axis path per extracted source row within one consumer node. If a workbook proves that one physical row carries multiple independent row axes or different paths for separate column groups, do not weaken the uniqueness constraint or select one arbitrarily. Record the exact evidence and require a separately approved axis/column-group contract.
4. **Consumer ownership:** the RowAxisDefinition and RowAxisPath belong to the node whose BODY owns the extracted values. A child subtable does not inherit the parent's RowAxisPath by copying or by silently extending its parent path. Parent section context may participate only when the approved row-axis definition explicitly models it as a controlled level and the structural resolver can prove its source relationship. No parent label is forward-filled merely because it is visually above the child.
5. **Physical locator versus extraction ownership:** the observation binding's row index is a locator only. It does not create an extraction span, transfer BODY ownership, or authorize a value outside the consumer node's approved extraction spans. Every extracted cell remains owned by exactly one node under DB-DES-008.
6. **Label evidence boundary:** the persisted binding references controlled RowLabelIdentity/RowAxisPath members and the minimum approved structural evidence references. Arbitrary raw row-label text and a duplicate raw workbook archive are not persisted. Raw observations may be used transiently by the deterministic resolver.
7. **Incomplete or ambiguous row labels:** missing required levels, conflicting labels on the same row, an unapproved label/alias, a row whose structural parent cannot be resolved under an approved rule, or multiple candidate paths must reject the affected report. No nearest-row, previous-row, or visual-proximity fallback is permitted unless an explicit approved structural rule (such as a verified merged range) establishes that relationship.

The candidate composite identity for the observation relation is `(row_axis_observation_binding_id, consumer_node_id, template_version_id)`; candidate alternate uniqueness is `(consumer_node_id, source_row_index, template_version_id)`. The FK to RowAxisPath must prove the same consumer node and TemplateVersion. The exact surrogate-key layout can vary, but these ownership and cardinality invariants cannot.

### 12.14 Required RowAxis adversarial database acceptance cases

The future ORM/migration suite must test the following at the database boundary:

- **Repeated meaning:** two different source rows in the same consumer node resolve to one shared RowAxisPath but retain two distinct observation bindings.
- **Different meaning:** paths with the same leaf label but different ordered parent/category levels have different fingerprints and cannot collide.
- **Duplicate binding:** a second path binding for the same consumer node and source row is rejected in V1.
- **Cross-node/version binding:** an observation in one node or TemplateVersion cannot reference another node/version's RowAxisDefinition or RowAxisPath.
- **Outside BODY:** a row observation outside the consumer node's approved BODY/row-label range is rejected.
- **Extraction separation:** a row observation cannot create or broaden an ExtractionSpan, and an extracted cell remains assigned to exactly one node.
- **Unapproved label:** a RowLabelIdentity or alias not included in the approved interpretation standard cannot be used by a production mapping.
- **No implicit carry-forward:** a blank row label does not inherit the previous row's path unless an explicit, approved structural rule proves the parent/merged relationship.
- **Multiple row axes:** a physical row requiring more than one independent row-axis interpretation is rejected under V1 rather than silently represented by duplicate bindings.

These are acceptance requirements for a future schema and resolver, not claims that the current ORM already enforces them. No ORM, trigger, migration, seed, test, approval, or ingestion change is authorized by this section.


### 11.11 Scenario identity reconciliation recommendation — report-version grain

The current source implementation and the original DB-DES-009 proposal must be reconciled at the correct grain:

- `ReportWriteMetadata` carries exactly one `scenario` and one `scenario_approval_ref` for the entire write.
- `CanonicalReportVersion` stores the scenario approval reference.
- Every `CanonicalFinancialFact` written by that call receives the same `metadata.scenario`.
- The current Fact UNIQUE key is `(report_version_id, period_id, metric_id, dimension_set_id)`; it excludes the separate Fact.scenario column.
- The current report-version identity/replay comparison includes `scenario_approval_ref`, so a different approved scenario is already a different immutable ReportVersion payload/identity, not a second scenario within the same ReportVersion.

**Recommended V1 model, pending owner approval:** Scenario is a ReportVersion-level, value-defining attribute. Keep one controlled scenario identity and its approval on ReportVersion; remove the redundant `CanonicalFinancialFact.scenario` column in the eventual authorized migration. The Fact's scenario is then functionally determined by its ReportVersion, and scenario differences cannot collide within the Fact UNIQUE key because different scenarios require different ReportVersions. This matches the actual writer contract, which accepts only one scenario per report version.

Under this recommendation, Scenario is not duplicated as a DimensionSet member in V1. DB-DES-009 §6.1 and §6.4 statements that require a Scenario dimension are superseded for the single-scenario-per-ReportVersion V1 case. If a future source/report must contain multiple scenarios inside one ReportVersion, that is a different grain: Scenario must then become a mandatory approved DimensionSet member for those facts, the report-level single-scenario assumption must be removed, and the two models must not be mixed.

**Required safeguards if approved:**
1. ReportVersion scenario approval must resolve to exactly one controlled scenario code and be immutable after facts exist.
2. All facts under one ReportVersion inherit that scenario; no independent Fact scenario input is accepted.
3. A ReportVersion cannot be replayed with a different scenario approval.
4. Query APIs expose scenario through ReportVersion (or a validated join), not a duplicated Fact column.
5. Migration must check for any historical ReportVersion whose facts contain more than one scenario or disagree with its scenario approval before dropping/deriving the Fact field. No data rewrite is authorized by this design note.

This is a recommendation, not owner approval. Until explicitly approved, the current schema and writer remain unchanged.

### 11.12 Dimension catalog ownership and canonical-set integrity

DB-DES-009 §5 requires controlled `financial_dimensions` and `financial_dimension_values` catalogs. The reviewed current ORM does not implement those catalog tables: `CanonicalDimensionMember` stores free-standing string IDs and approval refs. The approval references alone do not provide a relational FK proving that a value belongs to the stated dimension.

**Required target relational model:**
- `CanonicalDimension`: stable dimension code, controlled name, scope (industry/report family or global), lifecycle state, and the approval identity for the dimension definition.
- `CanonicalDimensionValue`: stable value code, owning `dimension_id`, controlled label/token, lifecycle state, and approval identity for that exact value.
- A UNIQUE target on `(dimension_id, dimension_value_id)` (or dimension_id + value_code if using surrogate value PK).
- `CanonicalDimensionMember` carries the same `dimension_id` and `dimension_value_id` pair and references that exact composite UNIQUE target by a composite FK. A value from Dimension A can therefore never be attached to Dimension B even if both identifiers independently exist.
- Keep UNIQUE `(dimension_set_id, dimension_id)` so one set has at most one value per dimension.
- CanonicalDimensionSet key is generated only from approved stable codes, sorted deterministically. Persist the canonical representation (or a separately verifiable canonical payload alongside its digest); a hash alone must not be treated as proof of the member rows. On every reuse, recompute the canonical representation from persisted members and compare it to the stored representation/digest.
- The empty set is a shared, explicit canonical set; it is not a NULL dimension_set_id.
- Approval scope must prove that the Dimension and its Value are active and applicable to the exact InterpretationStandardVersion/industry scope. Do not create catalog entries from arbitrary source labels during ingestion.

**Current implementation facts:** `CanonicalDimensionMember` has simple string columns and approval FKs only; `CanonicalDimensionSet.canonical_key` is a unique string currently populated by SHA-256 of JSON `fact.dimensions`; `_get_or_create_dimensions` verifies existing members against the candidate tuple on reuse, but the database itself cannot prove Dimension/Value ownership or that a stored key exactly represents its member rows. These are schema-level gaps, not evidence of corrupt current data.

**Migration acceptance requirements:** test cross-dimension value attachment rejection at the database boundary; duplicate dimension membership rejection; canonical key/member mismatch rejection; deterministic ordering independent of input order; shared empty-set reuse; inactive/out-of-scope approval rejection; and full rollback if any member is invalid. No ORM, migration, seed, catalog population, or operational DB change is authorized by this design section.

### 11.13 Owner decision gate

Before freezing the ORM contract, obtain explicit owner approval for the recommended single-scenario-per-ReportVersion model or an alternative. Separately approve the target controlled Dimension/DimensionValue catalog and composite membership FK. Do not combine these approvals: Scenario grain and Dimension catalog integrity are distinct decisions. No implementation or migration is authorized until both decisions are recorded.


## 13. SemanticMappingRule relational contract — 2026-12-09

This section defines the mapping rule as the controlled bridge between the resolved physical paths in §12 and canonical fact semantics. It remains a design proposal; no ORM, migration, runtime mapping, approval, or ingestion change is authorized.

### 13.1 Rule grain and identity

One rule represents one approved semantic interpretation for a complete source context:

- one exact InterpretationStandardVersion;
- one exact TemplateVersion bound to that standard;
- one consumer layout node;
- one consumer-scoped ResolvedHeaderSlot (OWN or direct-parent INHERIT);
- one RowAxisPath owned by the consumer node;
- zero or more explicitly approved semantic qualifiers;
- one canonical output contract.

The rule is not keyed by source coordinate, worksheet row, literal header/row-label text, or workbook hash. Those are evidence/provenance. The semantic key is the complete relational context plus the controlled qualifier identity.

Candidate uniqueness:
`(interpretation_standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint)`.

The database must also enforce that the standard's TemplateVersion equals the ResolvedHeaderSlot and RowAxisPath TemplateVersion, and that both belong to the same consumer node/version scope. If a rule intentionally applies to a controlled group of row paths or slots, represent that group as its own versioned relational entity; do not use NULL or wildcard values to mean “all”.

### 13.2 Output contract

A rule's output must resolve to exactly one of each applicable controlled semantic object:

| Output | Required target | Invariant |
|---|---|---|
| Metric | approved FinancialMetric identity | Must be active and applicable to the standard's industry/report family |
| Dimension selection | zero or more approved Dimension/DimensionValue pairs | At most one value per Dimension; every value belongs to that Dimension and is approved in scope |
| Temporal kind | INSTANT or DURATION | Must agree with the actual PeriodAssignment kind |
| Duration basis | YTD or STANDALONE for DURATION; absent for INSTANT | Must agree with the approved report-family rule; BANK PERIODIC_FINANCIAL permits YTD only |
| Source measurement | source unit, currency, basis and scale | Must be evidenced or explicitly owner-approved; no currency inference |
| Canonical measurement | canonical unit, currency and basis | Must follow the exact approved conversion/normalization policy |
| Value policy | value type and allowed source value states | Must agree with Metric and approved extraction semantics |
| Source row role | controlled component/subtotal/total/memo role | Descriptive only; cannot alone authorize aggregation |
| Scenario | conditional; see §13.5 | Must use exactly one approved grain model |

The mapping rule may reference an immutable Measurement/NormalizationPolicy record rather than duplicating its fields. In either representation, both source and canonical sides and the exact approval reference must be recoverable. A generic free-text unit/scale field is not an approved semantic identity.

### 13.3 Relational decomposition

Prefer a rule header plus normalized child relations over one large JSON document:

- `SemanticMappingRule`: rule identity, exact standard/template/node/resolved-header/row-axis scope, qualifier fingerprint, active lifecycle state, rule approval reference.
- `SemanticMappingMetricOutput`: one-to-one rule-to-Metric output (or a NOT NULL metric FK on the rule where the chosen composite-FK design remains enforceable).
- `SemanticMappingDimensionOutput`: zero-to-many approved Dimension/DimensionValue pairs; unique per rule + Dimension.
- `SemanticMappingTemporalOutput`: temporal kind and applicable duration-basis policy.
- `SemanticMappingMeasurementOutput`: exact source/canonical unit, currency, basis, scale and conversion-policy reference.
- `SemanticMappingValuePolicy`: allowed source value-state / zero handling policy.
- `SemanticMappingApproval` or equivalent immutable approval binding: proves the rule and every output are approved in the exact standard scope.

The final ORM may consolidate one-to-one output tables if that makes SQLite composite FKs simpler, but it must not collapse the multi-valued Dimension output or versioned path structures into an opaque JSON-only authority.

### 13.4 Database and resolver invariants

1. Every rule references one exact InterpretationStandardVersion and its exact TemplateVersion.
2. The consumer node belongs to that TemplateVersion; its ResolvedHeaderSlot belongs to that consumer and resolves either its own DATA slot (OWN) or its direct parent's DATA slot (INHERIT).
3. The RowAxisPath belongs to that same consumer node and TemplateVersion.
4. A rule cannot resolve to LABEL, CONTEXT, or UNCLASSIFIED slots.
5. A rule's output Metric and all Dimension/Value pairs are active and in the exact interpretation scope.
6. A rule cannot assign more than one value to the same Dimension.
7. The complete qualifier set is normalized, ordered deterministically and included in rule identity only when the qualifier changes meaning. Presentation-only qualifiers must not split canonical Fact identity.
8. The resolver must return exactly one active approved rule for each required source context. Zero matches, multiple matches, expired/revoked approval, or out-of-scope output rejects the report; no best-match, fuzzy fallback, nearest-path or last-write-wins behavior.
9. The resolver produces a typed semantic selection; Admission validates it; Writer revalidates critical scope/approval boundaries. The Writer must not infer missing Metric, Dimension, period, unit or Scenario from coordinates or display text.
10. All report facts are admitted atomically under the existing REPORT_VERSION transaction boundary.

Use composite FKs for exact version/node/path/output ownership. Where SQLite cannot express active-approval scope or direct-parent conditions declaratively, use narrow triggers plus repository validation and adversarial database tests. Application validation alone is insufficient for cross-version and Dimension/Value ownership invariants.

### 13.5 Scenario grain — mutually exclusive alternatives

The current Writer evidence is specific:

- `ReportWriteMetadata` carries one scenario code and one scenario approval reference.
- `resolve_plan_approvals` validates that reference as an active `scenario` approval whose external identity equals the supplied scenario code.
- `CanonicalReportVersion` stores the scenario approval reference.
- Every Fact written under that version receives the same metadata scenario.
- The Fact unique key does not include the separate Fact.scenario column.

Therefore the recommended V1 choice remains **Scenario at ReportVersion grain**:
- resolve the controlled scenario code from the approved scenario reference attached to ReportVersion;
- all facts under that version inherit the same scenario;
- do not add Scenario as a second DimensionSet member in this V1 model;
- remove the redundant Fact.scenario column only in a separately authorized migration after historical consistency audit.

This recommendation supersedes the conflicting generic wording in DB-DES-009 §6.1/§6.4 and the earlier draft wording in §11.5/§11.10 for the present single-scenario-per-ReportVersion contract. It does not rewrite those source documents or waive the owner's decision.

Alternative **Scenario as a DimensionSet member** is valid only if a real supported report can contain multiple scenarios within one ReportVersion. If approved, the model must instead make Scenario a mandatory controlled Dimension for applicable facts, remove the single-scenario metadata assumption, and include the DimensionSet in Fact identity. The two alternatives are mutually exclusive.

Owner approval is still required before implementation. Until then, preserve the current ORM and Writer behavior.

### 13.6 Dimension completeness is not the same as FK integrity

A composite FK can prove that a selected DimensionValue belongs to its Dimension. It cannot prove that every required Dimension was selected.

Required-dimension completeness must be declared by a versioned Metric/Interpretation contract, for example:
- allowed/required Dimension set for a Metric in a given standard scope;
- optional versus mandatory status;
- cardinality and mutually exclusive value rules;
- whether the empty DimensionSet is allowed for that Metric.

Admission/resolver validation must compare the selected members with this contract. If the requirement must be guaranteed against direct database writes too, materialize the required-member rule relationally and enforce it with a deferred validation/trigger strategy compatible with SQLite. Do not claim that UNIQUE or composite FK alone enforces completeness.

### 13.7 Rule resolution and conflict handling

For each owned source cell, the resolver first obtains its consumer node, resolved Header slot, RowAxisPath and any approved qualifiers. It then queries by the full semantic key. A physical source cell may be evidence for exactly one canonical mapping result unless a separately approved multi-input rule explicitly defines its role.

- Same semantic key and same approved output: reuse the same rule.
- Same semantic key with conflicting outputs: reject as a rule/catalog conflict.
- Different semantic key: do not merge merely because the leaf label or Metric happens to match.
- Unmapped source cell: reject the whole report version; do not create a Metric/Dimension or persist a placeholder fact.
- Duplicate source cells mapping to the same Fact identity: apply the explicit source aggregation/reconciliation contract; absent such a contract, reject rather than sum or silently deduplicate.

This preserves the project rule that no derived totals, quarter differences or analysis outputs are persisted as source-reported Facts.

### 13.8 Adversarial acceptance matrix

The eventual ORM/resolver/Writer tests must cover at least:

1. exact one-rule resolution for a valid OWN Header + RowAxis context;
2. exact one-rule resolution through direct-parent INHERIT;
3. rejection of cross-TemplateVersion, cross-standard and cross-consumer path references;
4. rejection of LABEL/CONTEXT/UNCLASSIFIED slot use;
5. rejection of zero-match and multiple-match rule resolution;
6. rejection of revoked, inactive or out-of-scope rule/Metric/Dimension approvals;
7. database rejection of a DimensionValue attached to the wrong Dimension;
8. rejection of duplicate Dimension membership and missing required Dimension selections;
9. deterministic qualifier ordering and no identity split from presentation-only qualifiers;
10. rejection of temporal-kind mismatch, INSTANT with duration basis, and BANK PERIODIC_FINANCIAL STANDALONE;
11. rejection of missing/contradictory source or canonical measurement semantics;
12. rejection of conflicting outputs for one semantic key;
13. no automatic Metric/Dimension creation from unapproved labels;
14. no raw workbook cell text or workbook archive persisted as a side effect;
15. whole-report rollback if any single mapping or output fails.

These are future acceptance criteria, not claims of current enforcement.

### 13.9 Owner decision gates and implementation boundary

Before ORM design is frozen, the owner must separately approve:
- Scenario grain (recommended: ReportVersion);
- controlled Dimension/DimensionValue catalogs and composite membership FK;
- Metric-specific required/optional Dimension completeness contract;
- source/canonical measurement and conversion-policy representation;
- rule lifecycle/revocation behavior and exact interpretation scope.

No code, ORM, migration, trigger, seed, production approval, Candidate approval, or operational ingestion is authorized by this section.



---

### Absorbed: DB_DES_018_SEMANTIC_MAPPING_RELATIONAL_AUDITABLE_EXAMPLE.md

# DB-DES-018 — Auditable Relational Example for Versioned Semantic Mapping

**Status:** DESIGN EXAMPLE — relational proof only; no ORM, migration, trigger, runtime resolver, seed, approval, ingestion, or operational database change is authorized  
**Date:** 2026-12-09  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-014, DB-DES-017 §§11–13

## 1. Purpose and boundary

This document builds the small auditable relational example agreed as the next Database task, before ORM design. It demonstrates one Metric, two Dimensions, several controlled DimensionValues, one SemanticMappingRule, one HeaderPath and one RowAxisPath, then classifies invalid cases by enforcement layer.

The sample is synthetic and BANK-scoped. All codes and labels below are illustrative only. They are not approved Parsian mappings, not production dictionary entries, and not evidence that a real workbook cell has this meaning.

The wording “two Header/RowAxis paths” is interpreted as the two axes needed by one rule: one HeaderPath plus one RowAxisPath. Under DB-DES-017 §13.1, one rule has exactly one consumer-scoped resolved Header context and one RowAxisPath. Two distinct HeaderPaths or two distinct RowAxisPaths are two semantic contexts and require two rules, unless a separately versioned path-group entity is designed and approved. A rule must not use a list or wildcard of unrelated paths.

No coordinate, raw workbook text, row/column number, observation ID, or workbook hash forms semantic identity.

## 2. Synthetic semantic tuple

Illustrative source context:

- HeaderPath: PERIOD_END → BALANCE_AMOUNT (“ending balance amount”).
- RowAxisPath: LIABILITIES → CUSTOMER_DEPOSITS → INVESTMENT_DEPOSITS.
- Metric: BANK_CUSTOMER_DEPOSIT_BALANCE.
- Dimension A: DEPOSIT_TYPE; selected value TERM_INVESTMENT.
- Dimension B: CUSTOMER_SECTOR; selected value PRIVATE_SECTOR.
- Temporal output: INSTANT; duration basis is absent.
- Measurement: source and canonical unit MILLION_RIAL, currency IRR, scale MILLION, basis CURRENCY_AMOUNT; identity conversion only.
- Scenario is omitted. The current V1 recommendation is ReportVersion grain, pending owner approval under DB-DES-017 §13.5.

This tuple is illustrative and does not assert that any real bank report uses these semantics.

## 3. Relational sample

### 3.1 Version and consumer scope

| Relation | Sample row | Purpose |
|---|---|---|
| InterpretationStandardVersion | ISV_BANK_PERIODIC_01; industry BANK; report type PERIODIC_FINANCIAL; template TV_BANK_PERIODIC_01; APPROVED | Immutable interpretation bundle |
| TemplateVersion | TV_BANK_PERIODIC_01 | Exact physical workbook structure |
| LayoutNode | NODE_DEPOSIT_TABLE; template TV_BANK_PERIODIC_01; role TABLE; header mode OWN | Consumer of source values |
| ResolvedHeaderSlot | RHS_DEPOSIT_BALANCE; consumer NODE_DEPOSIT_TABLE; source node NODE_DEPOSIT_TABLE; slot SLOT_BALANCE_AMOUNT; role DATA; path HP_PERIOD_END_BALANCE | Consumer-scoped resolved Header |
| RowAxisDefinition | RAD_DEPOSIT_TABLE; node NODE_DEPOSIT_TABLE; template TV_BANK_PERIODIC_01 | Row hierarchy definition |

This is an OWN example. For INHERIT, the consumer-scoped ResolvedHeaderSlot references the direct parent's source slot/path; it does not copy them. The direct-parent rule and binding mode require database protection plus resolver validation.

### 3.2 HeaderPath

| HeaderPath | Ordinal | HeaderLevel | HeaderLabelIdentity | Controlled token |
|---|---:|---|---|---|
| HP_PERIOD_END_BALANCE | 1 | HL_PERIOD_ROLE | HLI_PERIOD_END | PERIOD_END |
| HP_PERIOD_END_BALANCE | 2 | HL_MEASURE | HLI_BALANCE_AMOUNT | BALANCE_AMOUNT |

The path fingerprint is derived from the exact versioned definition, ordered level identities and approved label identities. It excludes coordinates, merged-range geometry and observed text.

### 3.3 RowAxisPath

| RowAxisPath | Ordinal | RowAxisLevel | RowLabelIdentity | Controlled token |
|---|---:|---|---|---|
| RAP_CUSTOMER_INVESTMENT_DEPOSITS | 1 | RAL_SECTION | RLI_LIABILITIES | LIABILITIES |
| RAP_CUSTOMER_INVESTMENT_DEPOSITS | 2 | RAL_CATEGORY | RLI_CUSTOMER_DEPOSITS | CUSTOMER_DEPOSITS |
| RAP_CUSTOMER_INVESTMENT_DEPOSITS | 3 | RAL_LEAF | RLI_INVESTMENT_DEPOSITS | INVESTMENT_DEPOSITS |

A physical row is linked to this reusable path by a separate RowAxisObservationBinding. Its row index is a locator, not part of the path fingerprint. Repeated physical rows may reuse the same path while retaining separate observation bindings.

### 3.4 One Metric

| metric_id | code | industry/report scope | value kind | lifecycle |
|---|---|---|---|---|
| MET_BANK_DEPOSIT_BALANCE | BANK_CUSTOMER_DEPOSIT_BALANCE | BANK / PERIODIC_FINANCIAL | INTEGER_AMOUNT | ACTIVE |

Metric identity is controlled; it is never created from an observed row label.

### 3.5 Two Dimensions and multiple DimensionValues

**Dimension catalog**

| dimension_id | code | Meaning | Scope |
|---|---|---|---|
| DIM_DEPOSIT_TYPE | DEPOSIT_TYPE | Deposit classification | BANK / PERIODIC_FINANCIAL |
| DIM_CUSTOMER_SECTOR | CUSTOMER_SECTOR | Customer sector | BANK / PERIODIC_FINANCIAL |

**DimensionValue catalog**

| dimension_value_id | dimension_id | code | Lifecycle |
|---|---|---|---|
| DV_DEMAND | DIM_DEPOSIT_TYPE | DEMAND | ACTIVE |
| DV_SAVINGS | DIM_DEPOSIT_TYPE | SAVINGS | ACTIVE |
| DV_TERM_INVESTMENT | DIM_DEPOSIT_TYPE | TERM_INVESTMENT | ACTIVE |
| DV_PUBLIC | DIM_CUSTOMER_SECTOR | PUBLIC_SECTOR | ACTIVE |
| DV_PRIVATE | DIM_CUSTOMER_SECTOR | PRIVATE_SECTOR | ACTIVE |
| DV_OTHER | DIM_CUSTOMER_SECTOR | OTHER_SECTOR | ACTIVE |

The catalog exposes a unique target on (dimension_id, dimension_value_id), or an equivalent pair using a value code. Each DimensionValue carries its owning Dimension. A membership row references that exact pair with a composite FK; two independent simple FKs are insufficient.

### 3.6 Metric-specific Dimension requirement

| metric_id | dimension_id | requirement | cardinality |
|---|---|---|---|
| MET_BANK_DEPOSIT_BALANCE | DIM_DEPOSIT_TYPE | REQUIRED | exactly 1 |
| MET_BANK_DEPOSIT_BALANCE | DIM_CUSTOMER_SECTOR | REQUIRED | exactly 1 |

This is a versioned Metric/Interpretation contract, not a global rule for every Metric. It defines the expected dimension set and cardinality. A composite FK proves ownership of a selected value; it cannot prove that all required Dimensions were selected.

### 3.7 One SemanticMappingRule and normalized outputs

**Rule header**

| Field | Sample value |
|---|---|
| rule_id | SMR_DEPOSIT_BALANCE_PRIVATE_TERM_V1 |
| interpretation_standard_version_id | ISV_BANK_PERIODIC_01 |
| template_version_id | TV_BANK_PERIODIC_01 |
| consumer_node_id | NODE_DEPOSIT_TABLE |
| resolved_header_slot_id | RHS_DEPOSIT_BALANCE |
| row_axis_path_id | RAP_CUSTOMER_INVESTMENT_DEPOSITS |
| qualifier_fingerprint | QF_EMPTY_V1 |
| lifecycle_state | ACTIVE |
| approval_ref | APPROVED_RULE_REF_EXAMPLE |

Candidate unique semantic key:

(interpretation_standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint).

**Normalized outputs**

| Output relation | Sample value |
|---|---|
| SemanticMappingMetricOutput | SMR_DEPOSIT_BALANCE_PRIVATE_TERM_V1 → MET_BANK_DEPOSIT_BALANCE |
| SemanticMappingDimensionOutput | Rule → (DIM_DEPOSIT_TYPE, DV_TERM_INVESTMENT) |
| SemanticMappingDimensionOutput | Rule → (DIM_CUSTOMER_SECTOR, DV_PRIVATE) |
| SemanticMappingTemporalOutput | INSTANT; duration_basis NULL |
| SemanticMappingMeasurementOutput | source and canonical MILLION_RIAL / IRR / MILLION / CURRENCY_AMOUNT; identity policy IDENTITY_MILLION_RIAL_V1 |
| SemanticMappingValuePolicy | INTEGER_AMOUNT; source state PRESENT_NUMBER; genuine zero remains zero; blank-to-zero requires a separate approved fallback rule |
| SemanticMappingApproval | Rule and outputs approved within ISV_BANK_PERIODIC_01 |

The two Dimension outputs are separate child rows, not an opaque JSON authority. Exactly one value is selected for each required Dimension.

## 4. Compact relational DDL sketch

Illustrative SQL-like notation only; this is not executable migration SQL. It shows essential relations and intentionally omits some composite scope columns.

```sql
CREATE TABLE DimensionValue (
    dimension_value_id TEXT PRIMARY KEY,
    dimension_id TEXT NOT NULL,
    value_code TEXT NOT NULL,
    UNIQUE (dimension_id, dimension_value_id),
    UNIQUE (dimension_id, value_code),
    FOREIGN KEY (dimension_id) REFERENCES Dimension(dimension_id)
);

CREATE TABLE SemanticMappingRule (
    rule_id TEXT PRIMARY KEY,
    interpretation_standard_version_id TEXT NOT NULL,
    template_version_id TEXT NOT NULL,
    consumer_node_id TEXT NOT NULL,
    resolved_header_slot_id TEXT NOT NULL,
    row_axis_path_id TEXT NOT NULL,
    qualifier_fingerprint TEXT NOT NULL,
    lifecycle_state TEXT NOT NULL,
    UNIQUE (
      interpretation_standard_version_id,
      consumer_node_id,
      resolved_header_slot_id,
      row_axis_path_id,
      qualifier_fingerprint
    ),
    CHECK (lifecycle_state IN ('DRAFT','ACTIVE','REVOKED','RETIRED'))
);

CREATE TABLE SemanticMappingDimensionOutput (
    rule_id TEXT NOT NULL,
    dimension_id TEXT NOT NULL,
    dimension_value_id TEXT NOT NULL,
    PRIMARY KEY (rule_id, dimension_id),
    FOREIGN KEY (dimension_id, dimension_value_id)
      REFERENCES DimensionValue(dimension_id, dimension_value_id)
);
```

The final schema must carry scope columns needed for composite ownership FKs across StandardVersion, TemplateVersion, consumer node, ResolvedHeaderSlot, RowAxisPath, Metric, Dimension and approvals. The semantic key is enforced by UNIQUE, not merely by a digest. The sketch is not a substitute for the composite-FK matrix.

## 5. Constraint ownership matrix

| Invariant | Database constraint / trigger | Resolver / Admission |
|---|---|---|
| Rule references exact StandardVersion and TemplateVersion | Composite FK + candidate UNIQUE parent key | Confirm selected standard is the ReportVersion's approved standard |
| Consumer node belongs to same TemplateVersion | Composite FK | Confirm actual extraction consumer |
| ResolvedHeaderSlot belongs to consumer and exact version | Composite FK; narrow trigger for OWN/INHERIT mode and direct-parent relation | Resolve exact slot; reject wrong binding mode |
| Header slot is DATA, not LABEL/CONTEXT/UNCLASSIFIED | Trigger where role cannot be expressed by FK; CHECK if role is materialized in constrained binding row | Reject non-DATA slot before rule lookup |
| RowAxisPath belongs to consumer node and exact version | Composite FK | Resolve complete ordered path; reject unapproved labels |
| Ordered path levels belong to definition and are unique | Composite FKs + UNIQUE ordinals | Check required levels and ambiguity |
| One Rule per complete semantic key | UNIQUE over full relational key | Require exactly one active approved match |
| Metric output is singular | One-to-one PK/FK or NOT NULL FK on Rule | Validate Metric applicability and lifecycle |
| DimensionValue belongs to selected Dimension | Composite FK (dimension_id, dimension_value_id) | Validate scope, approval and active state |
| At most one value per Dimension per Rule | PRIMARY KEY/UNIQUE (rule_id, dimension_id) | Reject duplicate/conflicting selections |
| All required Dimensions are selected | Not guaranteed by simple FK/UNIQUE; optional deferred trigger/materialized requirement relation for direct-write guarantee | Compare selected members with versioned Metric requirement |
| Rule and outputs are approved/active/in-scope | FK to immutable approval identity; trigger only for expressible state invariant | Validate status, revocation, scope and lifecycle at resolution and write |
| Temporal kind/basis shape | CHECK: INSTANT ⇒ basis NULL; DURATION ⇒ allowed basis | Compare with PeriodAssignment and report-family policy; BANK periodic requires YTD |
| Measurement completeness | NOT NULL/FK to immutable policy; CHECK local shape | Verify source evidence and exact conversion policy |
| Qualifier identity | UNIQUE canonical qualifier fingerprint | Normalize and sort deterministically; exclude presentation-only qualifiers |
| No duplicate extraction ownership | Existing Template extraction constraints | Ensure mapping does not create or broaden extraction ownership |
| Whole-report atomicity | Transaction/constraints; rollback on FK/trigger failure | Resolve/admit the entire report before commit |

A database constraint proves relational consistency, not every semantic truth. It cannot infer that a row label means a Metric, that a source Header expresses INSTANT, or that a unit is supported by the workbook. Those require approved mapping and resolver validation. Conversely, Python-only validation is insufficient for same-version ownership or Dimension/Value pair integrity.

## 6. Invalid scenarios and rejection layer

| Invalid scenario | Expected enforcement | Why |
|---|---|---|
| Rule references Header binding in TemplateVersion V2 while StandardVersion is bound to V1 | Database composite FK | Cross-version relation must be impossible even under direct SQL |
| Rule references RowAxisPath owned by another consumer | Database composite FK | Consumer ownership is relational integrity |
| INHERIT consumer references grandparent, not direct parent | Trigger + resolver | Parent-chain relation is not a scalar FK |
| OWN consumer references parent-owned slot | Trigger + resolver | Violates binding mode |
| LABEL/CONTEXT slot used as data Header | Trigger + resolver | Structural slot-role invariant |
| CUSTOMER_SECTOR value attached as DEPOSIT_TYPE output | Database composite FK | Wrong Dimension/Value pair |
| Same Rule has two DEPOSIT_TYPE values | Database UNIQUE/PK | At most one value per Dimension |
| Required CUSTOMER_SECTOR output is missing | Resolver/Admission; optional deferred trigger for direct-write guarantee | Completeness depends on versioned Metric requirement |
| No Rule matches required source context | Resolver | Unknown context rejects the report |
| Two active rules match | Resolver; UNIQUE prevents identical keys | Never use best-match or last-write-wins |
| Rule revoked or approval out of scope | Resolver + Writer revalidation | Approval validity is scope/lifecycle-sensitive |
| INSTANT mapping has YTD basis | Database CHECK + Resolver | Invalid temporal shape |
| BANK periodic DURATION uses STANDALONE | Resolver/Admission | Report-family policy; generic CHECK needs scope |
| Source unit unknown or contradicts approved Header semantics | Resolver | Requires source evidence |
| Same semantic key assigned conflicting outputs | UNIQUE + immutable output relations; Resolver detects conflict | Conflicting meaning cannot coexist |
| Unrecognized row/Header label | Resolver | No automatic Metric, Dimension, alias or catch-all |
| Blank row label forward-filled without structural evidence | Resolver | Axis resolution rule, not simple relational fact |
| One source row bound to two independent RowAxis paths in V1 | Unique observation binding + Resolver | V1 permits one path per consumer row |
| Source observations silently summed | Resolver/Admission | Aggregation requires explicit approved multi-input rule |
| One output fails after earlier rows are staged | Transaction rollback + whole-report admission | No partial report acceptance |

## 7. Resolver walk-through

1. Establish the exact ReportVersion, InterpretationStandardVersion and TemplateVersion.
2. Establish the unique consumer node and valid OWN or direct-parent INHERIT ResolvedHeaderSlot.
3. Resolve the complete HeaderPath for that slot.
4. Resolve exactly one RowAxisPath for the consumer row through RowAxisObservationBinding.
5. Normalize only under the approved versioned profile and aliases.
6. Build the exact semantic key: (standard, consumer node, resolved Header slot, RowAxisPath, qualifier fingerprint).
7. Query for exactly one active approved SemanticMappingRule.
8. Load the Metric and compare selected Dimension outputs with the versioned Metric requirement.
9. Validate every DimensionValue belongs to its Dimension, is active, and is approved in scope.
10. Validate actual PeriodAssignment, temporal kind/basis, source measurement evidence, canonical measurement policy and source value-state.
11. Produce a typed semantic selection for Admission; do not write from raw labels or coordinates.
12. Reject the entire report if any required observation has zero/multiple mappings or an invalid output.

Admission validates whole-report identity, duplicates/conflicts and source semantics. Writer revalidates critical scope/approval boundaries and persists the accepted report atomically. Writer must not invent missing meaning.

## 8. Conclusions and remaining gates

### Established at design level
- A Rule is a normalized relational bridge from one complete Header/RowAxis context to one Metric and zero-or-more Dimension/Value outputs.
- Two Dimensions are represented as separate relational child rows; their selected values are tied to their owning Dimensions.
- Dimension membership uniqueness and pair ownership are database-enforceable.
- Required-dimension completeness is a separate versioned contract and resolver responsibility unless an explicit deferred database strategy is added.
- Exact-one mapping, approval lifecycle, source interpretation and temporal/measurement compatibility require Resolver/Admission controls in addition to relational constraints.
- Cross-version and cross-consumer references must be prevented by composite FKs.
- Physical source locators remain evidence, not semantic identity.

### Not established
- No actual Parsian HeaderPath or RowAxisPath is approved here.
- No Metric or Dimension catalog item is approved for production.
- Scenario grain remains a separate owner decision; this example does not settle it.
- Measurement-policy normalization, approval schema and rule revocation behavior remain open.
- Final table consolidation, SQLAlchemy relationships, SQLite trigger syntax and migration order remain future design work.
- This document authorizes no ORM, migration, trigger, seed, catalog population, production approval, test, ingestion or operational DB change.

## 9. Next design step

Review this relational sample against the approved Template/Interpretation ownership contract and resolve the owner gates in DB-DES-017 §13.9. Only then should a separate design task produce the full composite-key/FK dependency graph and SQLite trigger specifications. Do not jump from this example directly to ORM implementation.



---

### Absorbed: DB_DES_019_SEMANTIC_MAPPING_OWNER_DECISION_BRIEF.md

# DB-DES-019 — Semantic Mapping Owner Decision Brief

**Date:** 2026-12-09  
**Status:** V1 technical decisions selected under delegated authority on 2026-12-09; design-only, no implementation authorization.  
**Inputs:** DB-DES-017 §11.11–§11.13 and §13.1–§13.9; DB-DES-018 §§3–9; current src/models/canonical.py and src/ingestion/canonical_writer.py.

## 1. Purpose

DB-DES-018 established an auditable relational example and separated database-enforceable integrity from Resolver/Admission semantics. Its §9 requires the owner gates in DB-DES-017 §13.9 to be resolved before the full composite-key/FK dependency graph and SQLite trigger design are frozen.

This note makes those gates decision-ready. It records current implementation evidence, a recommended V1 direction, consequences of each choice, and the exact scope of approval required. The user delegated technical decisions to the assistant and instructed it to proceed. The recommended V1 defaults below are therefore selected as the project design basis; this does not authorize ORM, migration, trigger, runtime, catalog seeding, or operational database changes.

## 2. Decision register

| ID | Owner decision | Recommended V1 direction | Why this is recommended | What approval would authorize |
|---|---|---|---|---|
| D1 | Scenario grain | One Scenario per ReportVersion; facts inherit it. Do not model Scenario again as a DimensionSet member. | Current ReportWriteMetadata accepts one scenario and approval per version; Writer applies it to every fact in that version. | Freeze the logical grain for future ORM design; any removal of the redundant Fact column still requires a separate migration authorization and historical audit. |
| D2 | Dimension catalogs | Controlled Dimension and DimensionValue catalog tables; each value has one owning Dimension; membership uses a composite FK (dimension_id, dimension_value_id). | Current member rows store independent strings and approval FKs; those FKs do not prove the value belongs to the named Dimension. | Design catalog identity, scope, lifecycle and pair-integrity constraints. No catalog seeding or production values are approved. |
| D3 | Metric dimension completeness | Versioned requirement relation scoped to the applicable InterpretationStandardVersion + Metric; each requirement states REQUIRED/OPTIONAL and cardinality. Resolver/Admission checks exact completeness. | FK/UNIQUE constraints prove selected-member integrity, not that all required Dimensions are present. | Define how required/optional dimensions and cardinality are represented and validated. Direct-SQL completeness trigger remains a separate technical choice. |
| D4 | Measurement and conversion | Reference an immutable, approved measurement/normalization policy that records source and canonical unit, currency, basis, scale and exact conversion identity. No free-text inference. | Existing facts retain source unit/currency/scale and conversion policy code; project policy already standardizes monetary amounts to million Rial, while nonmonetary metrics such as EPS must not be scaled as money. | Freeze policy identity and approval scope for future SemanticMappingRule outputs. Does not authorize new FX inference or changes to existing conversion behavior. |
| D5 | Rule lifecycle and scope | Version-scoped, immutable approved rules; explicit DRAFT → ACTIVE → REVOKED/RETIRED lifecycle; revocation prevents future resolution/writes but never rewrites historical facts. Exact scope is InterpretationStandardVersion + TemplateVersion + consumer + resolved Header slot + RowAxisPath + normalized qualifier identity. | DB-DES-017 defines exact semantic context and fail-closed zero/multiple-match behavior; current CanonicalApproval has active status but no SemanticMappingRule lifecycle model. | Freeze lifecycle semantics, approval scope and future resolver behavior. Revocation audit/history representation still needs schema design. |

## 3. Evidence and current-state boundary

### D1 — Scenario
- Current ORM stores scenario_approval_ref on CanonicalReportVersion and a separate scenario column on CanonicalFinancialFact.
- Current Fact uniqueness is (report_version_id, period_id, metric_id, dimension_set_id) and does not include the separate Fact scenario.
- Current Writer validates one scenario approval in report metadata and writes the same scenario to every Fact under that ReportVersion.
- Therefore ReportVersion grain matches current runtime behavior, but removing the duplicated Fact column is not authorized here.

### D2 — Dimension ownership
- CanonicalDimensionMember stores dimension_id and dimension_value_id as strings with separate approval references.
- It has uniqueness on (dimension_set_id, dimension_id), but no catalog FK proving the selected value belongs to that Dimension.
- The Writer hashes the incoming dimension tuple for canonical_key and checks persisted members on reuse. This is useful application validation, not database proof of canonical-key/member consistency.

### D3 — Completeness
- A composite FK can prove that a chosen value belongs to its Dimension.
- A uniqueness constraint can prevent two values for the same Dimension in one set.
- Neither proves that a Metric requires a Dimension that is absent. The expected set must be versioned and checked as a separate invariant.

### D4 — Measurement
- The current Fact model stores source_unit, source_currency, source_scale and value_conversion_policy.
- The existing project-wide rule remains: monetary report values are normalized to million Rial, including converted FX-equivalent monetary amounts; EPS and other nonmonetary per-share values are not monetary amounts and are not scaled as such.
- The new policy relation must preserve evidence and explicit approval; it must not infer an unstated source currency or introduce a competing monetary normalization convention.

### D5 — Lifecycle
- CanonicalApproval currently has approval_kind, external_identity, scope_json and is_active.
- That is not yet a complete immutable versioned lifecycle for a SemanticMappingRule and its normalized outputs.
- Historical accepted facts must remain reproducible after a rule is revoked; revocation must block future resolution rather than mutate or invalidate already persisted source facts.

## 4. Required adversarial acceptance once decisions are approved

1. Scenario cannot differ between facts under one ReportVersion; replay with a different scenario approval is rejected.
2. A DimensionValue from Dimension A cannot be attached to Dimension B, including by direct SQL.
3. A DimensionSet cannot contain two values for the same Dimension.
4. Missing REQUIRED and present-but-disallowed OPTIONAL dimensions are rejected against the exact versioned Metric requirement.
5. Canonical dimension representation is deterministic regardless of input ordering; persisted members must reconstruct the stored canonical identity.
6. A measurement policy cannot be substituted across incompatible Metric, industry, report family or InterpretationStandardVersion scope.
7. INSTANT has no duration basis; BANK PERIODIC_FINANCIAL DURATION remains YTD-only.
8. Revoked, retired, inactive or out-of-scope rules cannot resolve for new writes.
9. Revoking a rule does not rewrite historical facts or their provenance.
10. Zero or multiple semantic-rule matches reject the whole ReportVersion; no fuzzy fallback or last-write-wins.
11. Any invalid mapping/output causes whole-report rollback.

These are future acceptance requirements, not assertions that current ORM/Writer enforces them all.

## 5. Approval protocol

Decision record: D1–D5 are SELECTED for V1 under delegated technical authority. The selected defaults are exactly those in the recommendation column. Any later change requires a versioned design decision; it must not silently alter existing persisted facts or runtime behavior.

Selection of all five V1 defaults permits the next design task to produce:
- the full relational entity and composite-key/FK dependency graph;
- the SQLite CHECK/UNIQUE/FK/trigger responsibility matrix;
- migration ordering and backward-compatibility requirements;
- resolver/admission/writer boundary contracts and adversarial test specifications.

It does not authorize ORM changes, migration execution, triggers, seeds, production catalog population, Candidate approval, ingestion, or operational database access. Each implementation stage requires its own explicit authorization.

## 6. Status

- DB-DES-019 records the five V1 technical defaults selected under delegated authority; it is not a production approval or implementation authorization.
- No source code, ORM, Migration, Trigger, test, seed, approval, Candidate, or operational database was changed.
- No tests or application commands were run.
- DB-ING-006 / Task 033 remains 6/8 (75%); Database status-weighted progress remains 65%. This design note closes no operational acceptance criterion.
- Stage 7 remains outside this work and is untouched.



## Absorbed source reports — semantic mapping relational contracts

The following complete contracts, ORM audits and migration-planning documents are consolidated verbatim. These documents establish design history and implementation constraints; no forward migration or production semantic admission is authorized solely by their presence. Current owner decisions and Master Packet status remain controlling.


---

### Absorbed: DB_DES_020_SEMANTIC_MAPPING_RELATIONAL_DEPENDENCY_AND_SQLITE_TRIGGER_SPEC.md

# DB-DES-020 — Semantic Mapping Relational Dependency Graph and SQLite Trigger Specification

**Date:** 2026-12-09  
**Status:** V1 logical/physical design proposal — no ORM, migration, trigger, runtime, catalog, approval, or operational database change.  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-014, DB-DES-017 §§11–13, DB-DES-018, DB-DES-019, and current Canonical ORM/Writer inspection.

## 1. V1 technical decisions

The user delegated technical decisions to the project assistant. These defaults are selected as the design basis for the next design stage. This is not authorization to implement them.

| ID | Decision | Selected V1 contract |
|---|---|---|
| D1 Scenario | ReportVersion grain | One approved Scenario per ReportVersion. Every Fact inherits it. Scenario is not a DimensionSet member. Retain current Fact.scenario as a compatibility mirror until a separately authorized migration and historical audit. |
| D2 Dimension catalogs | Controlled normalized catalogs | DimensionValue belongs to exactly one Dimension. Membership uses composite FK (dimension_id, dimension_value_id). Catalog identity and approval scope are controlled; ingestion never creates catalog entries. |
| D3 Dimension completeness | Versioned Metric requirement | Required/optional Dimension membership and cardinality are versioned by InterpretationStandardVersion + Metric. Resolver/Admission enforces completeness. A deferred database guard is specified for direct-write protection where practical. |
| D4 Measurement | Immutable policy identity | Rule references an immutable approved MeasurementPolicy containing source and canonical unit/currency/basis/scale and exact conversion policy. Monetary canonical amounts remain million Rial; EPS/per-share and other non-monetary values are not monetary-scaled. No currency inference. |
| D5 Rule lifecycle | Immutable revisions + append-only lifecycle | Rule scope and semantic outputs are immutable after activation. Lifecycle events are append-only; only ACTIVE rules resolve. REVOKED/RETIRED rules never resolve for new writes and never rewrite historical Facts. A successor is a new rule revision. |

## 2. Grain and identity decisions

### 2.1 Scenario

Scenario is a ReportVersion attribute. ReportVersion.scenario_approval_ref remains authoritative. Fact.scenario is a compatibility mirror only:
- Writer derives it from the ReportVersion approval, never from independent per-Fact input.
- An INSERT/UPDATE guard rejects a Fact whose scenario differs from the external_identity of the ReportVersion's approved scenario record.
- Scenario is not a Dimension and is not part of DimensionSet identity in V1.
- Removing Fact.scenario is deferred to a separately authorized migration after historical consistency audit and caller/test review.

This resolves older generic Scenario-as-Dimension wording for the current single-scenario-per-ReportVersion runtime. If a supported report later proves multiple scenarios within one ReportVersion, that requires a new model version.

### 2.2 DimensionSet

- Every Fact references a non-NULL DimensionSet.
- The empty DimensionSet is a real shared row with a canonical empty identity; it is not NULL.
- A DimensionSet is the deterministic set of unique (Dimension, DimensionValue) pairs.
- At most one value per Dimension per set.
- Member order is canonical and independent of input order.
- Persisted member rows must reconstruct the stored canonical identity/digest; application hashing alone is not database proof.
- Presentation-only qualifiers do not enter DimensionSet identity.

### 2.3 SemanticMappingRule

One Rule revision represents exactly one semantic source context: (InterpretationStandardVersion, TemplateVersion, consumer node, resolved DATA Header slot, RowAxisPath, qualifier fingerprint).

No NULL wildcard, fuzzy path, implicit group, or text-only match. An approved group, if needed later, is a separately versioned relational object with explicit membership.

A new meaning or changed output creates a new immutable Rule revision. At most one ACTIVE revision may exist for a semantic key at a time. Rule outputs are not updated in place.

## 3. Relational dependency graph

### 3.1 Physical template and path ownership

| Parent entity / candidate unique key | Child entity / FK columns | Required proof |
|---|---|---|
| TemplateVersion (template_version_id) | InterpretationStandardVersion.template_version_id | Standard version is bound to one exact template version. |
| TemplateVersion (template_version_id) | TemplateLayoutNode(template_version_id, node_id) | Node belongs to exact template version. Add UNIQUE(template_version_id, node_id) if absent. |
| TemplateLayoutNode (template_version_id, node_id) | ResolvedHeaderSlot(template_version_id, consumer_node_id, slot_id) | Slot binding belongs to exact consumer node/version. |
| TemplateVersion + HeaderDefinition | HeaderPath/HeaderPathLevel | Ordered path belongs to one exact Header definition/version; unique ordinals and path identity. |
| TemplateVersion + consumer node | RowAxisDefinition/RowAxisPath/RowAxisPathLevel | Complete ordered row path belongs to exact consumer node/version; unique ordinals. |
| ResolvedHeaderSlot + HeaderPath | ResolvedHeaderPathBinding | Exact slot resolves to one complete HeaderPath; OWN or direct-parent INHERIT mode is explicit. |
| RowAxisPath + consumer node | RowAxisObservationBinding | One source row observation in a consumer resolves to at most one approved RowAxisPath in V1. Coordinates are evidence, not semantic identity. |

The logical path chains are:

- TemplateVersion → LayoutNode → ResolvedHeaderSlot → HeaderPath
- TemplateVersion → LayoutNode → RowAxisPath → RowAxisObservationBinding

The Header and RowAxis branches converge only at SemanticMappingRule. A child inheriting a parent's Header references the parent's resolved slot; it does not create a duplicate slot.

### 3.2 Interpretation and controlled semantic catalogs

| Parent entity / candidate unique key | Child entity / FK columns | Required proof |
|---|---|---|
| InterpretationStandardVersion (standard_version_id, template_version_id) | SemanticMappingRule.standard_version_id + template_version_id | Rule uses exact standard/template binding. |
| FinancialMetric (metric_id) | SemanticMappingMetricOutput.metric_id | One Metric output per Rule revision; Metric is approved and in scope. |
| Dimension (dimension_id) | DimensionValue.dimension_id | Each controlled value has one owning Dimension. |
| DimensionValue (dimension_id, dimension_value_id) | SemanticMappingDimensionOutput(dimension_id, dimension_value_id) | Composite FK proves selected value belongs to selected Dimension. |
| InterpretationStandardVersion + FinancialMetric | MetricDimensionRequirement | Required/optional dimension contract is versioned for exact interpretation. |
| InterpretationStandardVersion + MeasurementPolicy | SemanticMappingMeasurementOutput.policy_id | Measurement policy is approved in exact scope and immutable. |
| CanonicalApproval (approval_ref, approval_kind, external_identity) | Rule/output approval bindings | Approval kind, identity, and scope match controlled object; active/revocation checks are stateful. |

Recommended catalog keys:
- Dimension: stable dimension_id and immutable code; industry/report-family scope is explicit.
- DimensionValue: UNIQUE(dimension_id, value_code), plus UNIQUE(dimension_id, dimension_value_id) as composite-FK target.
- MetricDimensionRequirement: UNIQUE(standard_version_id, metric_id, dimension_id); fields include requirement_state (REQUIRED/OPTIONAL), min_values, max_values, and allowed/exclusive group where needed.
- MeasurementPolicy: immutable policy_id + policy_version; unique policy identity; explicit source/canonical semantics and approval binding.

Do not create global aliases or values from arbitrary workbook text. Catalog items must be curated and approved before a Rule can reference them.

### 3.3 Semantic rule and output relations

Recommended normalized shape:

1. SemanticMappingRule(rule_id, rule_revision, standard_version_id, template_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint, lifecycle_state, created_at).
2. SemanticMappingMetricOutput(rule_id, metric_id) — exactly one row per Rule.
3. SemanticMappingDimensionOutput(rule_id, dimension_id, dimension_value_id) — zero or more rows; PK(rule_id, dimension_id).
4. SemanticMappingTemporalOutput(rule_id, temporal_kind, duration_basis_policy).
5. SemanticMappingMeasurementOutput(rule_id, measurement_policy_id).
6. SemanticMappingValuePolicy(rule_id, value_type, allowed_source_states, zero_fallback_policy_id).
7. SemanticMappingApproval(rule_id, approval_ref) — exact Rule approval; output objects must independently resolve to approved identities in the same scope.
8. SemanticMappingLifecycleEvent(event_id, rule_id, from_state, to_state, actor, reason_code, occurred_at, approval_ref) — append-only.

Rule composite ownership FKs must prove:
- (standard_version_id, template_version_id) references exact StandardVersion binding.
- (template_version_id, consumer_node_id) references exact LayoutNode.
- (template_version_id, consumer_node_id, resolved_header_slot_id) references consumer-scoped ResolvedHeaderSlot.
- (template_version_id, consumer_node_id, row_axis_path_id) references RowAxisPath owned by that consumer.
- Resolved Header slot's source HeaderPath is in same TemplateVersion and has DATA role.
- Dimension outputs reference composite DimensionValue key.
- Metric, Dimension, MeasurementPolicy and approval outputs are in Rule's exact interpretation scope.

Candidate semantic uniqueness:
(standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint, rule_revision).

A partial unique index should allow at most one ACTIVE revision for the semantic key:
UNIQUE(standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint) WHERE lifecycle_state = 'ACTIVE'.

SQLite partial indexes are supported; confirm exact SQLAlchemy/migration representation during ORM design. If the supported SQLite/migration stack cannot create this index reliably, use a dedicated ActiveRuleKey table with composite PK and FK to the selected Rule revision.

### 3.4 Canonical Fact and provenance links

- ReportVersion → one approved Scenario identity.
- ReportVersion → exact InterpretationStandardVersion and TemplateVersion.
- FinancialFact → ReportVersion, FinancialPeriod, FinancialMetric, DimensionSet.
- FinancialFact → one-or-more provenance rows.
- Provenance → exact SemanticMappingRule revision and exact structural source context.
- Rule revision and source paths must match ReportVersion's standard/template binding.
- Fact identity remains (report_version_id, period_id, metric_id, dimension_set_id); duplicate identity with conflicting payload is a hard report-level conflict.
- Provenance stores structural references and optional short-lived locator only; never raw cell value, raw row text, or workbook archive.

## 4. Composite-key / FK implementation matrix

| Constraint | Candidate DB mechanism | Failure prevented |
|---|---|---|
| Standard ↔ TemplateVersion exact binding | UNIQUE(standard_version_id, template_version_id) + composite FK | Rule or ReportVersion mixing different templates |
| Node ↔ TemplateVersion | UNIQUE(template_version_id, node_id) + composite FK | Cross-version consumer node |
| Header slot ↔ consumer/version | UNIQUE(template_version_id, consumer_node_id, slot_id) + composite FK | Slot from unrelated node/version |
| RowAxisPath ↔ consumer/version | UNIQUE(template_version_id, consumer_node_id, row_axis_path_id) + composite FK | Cross-consumer RowAxisPath |
| DimensionValue ↔ Dimension | UNIQUE(dimension_id, dimension_value_id) + composite FK | Value attached to wrong Dimension |
| Rule ↔ Dimension output | UNIQUE(rule_id, dimension_id) + composite FK | Duplicate Dimension selection |
| Metric requirement ↔ standard/metric/dimension | UNIQUE(standard_version_id, metric_id, dimension_id) + FKs | Requirement leaking between standards |
| Rule ↔ Metric output | UNIQUE(rule_id) + FK; scoped FK where catalog schema supports it | Multiple or out-of-scope Metrics |
| Rule ↔ measurement policy | FK to immutable policy + scoped approval relation | Unapproved or substituted conversion policy |
| ReportVersion ↔ Scenario approval | FK to approval_ref + trigger validating approval_kind/external_identity | Arbitrary or mismatched Scenario |
| Fact ↔ DimensionSet | FK + unique Fact identity | Orphan set / duplicate fact identity |
| Provenance ↔ exact Rule/paths | Composite FKs through ReportVersion standard/template scope | Provenance from another template or interpretation |
| Rule active semantic key | Partial UNIQUE index or ActiveRuleKey table | Two simultaneously active meanings for one context |

Every composite FK needs a matching parent UNIQUE key with identical column order and compatible SQLite affinities/collations. Use NOT NULL on every component of mandatory relationships: SQLite composite FKs with NULL child components do not enforce a match. Do not encode “not applicable” as a partial NULL composite key; use a separate subtype or explicit nullable relationship with a CHECK that makes the complete shape unambiguous.

## 5. SQLite trigger specification

Triggers are narrow integrity backstops. They do not replace typed Resolver/Admission validation. Use BEFORE INSERT/UPDATE triggers for rejection and AFTER triggers only for controlled deferred-set bookkeeping if unavoidable. Raise ABORT with stable domain-specific error identifiers. Exact SQL is deferred until ORM/migration design.

### T01 — Header binding mode and DATA role
Reject a ResolvedHeaderSlot when:
- OWN does not point to a slot owned by the consumer's own Header definition;
- INHERIT does not point to a slot owned by the consumer's direct parent;
- INHERIT points to a grandparent or unrelated node;
- resolved slot is LABEL, CONTEXT or UNCLASSIFIED rather than DATA;
- slot, consumer, HeaderPath or TemplateVersion differ.

Resolver must still verify complete ordered path resolution and approved aliases; trigger checks persisted structural ownership.

### T02 — Rule exact scope
On SemanticMappingRule insert/update, verify that:
- StandardVersion.template_version_id equals Rule.template_version_id;
- consumer node, resolved slot and RowAxisPath share TemplateVersion and consumer scope;
- resolved slot is DATA and has valid OWN/direct-parent INHERIT binding;
- qualifier fingerprint is canonical and non-empty (use a designated empty-set fingerprint when no semantic qualifiers exist);
- lifecycle_state is one of DRAFT, ACTIVE, REVOKED, RETIRED.

Use composite FKs for scalar ownership and this trigger for direct-parent and role predicates.

### T03 — DimensionValue pair integrity
Composite FK is the primary control. Add BEFORE INSERT/UPDATE trigger only as a defensive backstop if SQLite migration compatibility or legacy rows require it. Reject if no DimensionValue exists for exact (dimension_id, dimension_value_id).

### T04 — Metric Dimension requirement integrity
On requirement insert/update:
- ensure Metric and Dimension are valid for InterpretationStandardVersion scope;
- ensure min_values/max_values are valid and min ≤ max;
- REQUIRED means min_values ≥ 1;
- OPTIONAL means min_values = 0;
- V1 supports exactly one selected value per Dimension in a Rule/Fact, so max_values = 1; multi-valued dimensions require a separately designed extension.

On SemanticMappingDimensionOutput insert/update:
- ensure Rule's Metric output and StandardVersion are known;
- ensure selected Dimension is declared in exact Metric requirement contract;
- reject values outside controlled Dimension catalog.

Completeness across all outputs is not reliably enforced by a row-level trigger while child rows are staged. Validate the complete set at transition to ACTIVE and again in Resolver/Admission. For direct SQL protection, ACTIVE transition trigger compares all required Dimension rows against requirement set. Outputs of an ACTIVE Rule are immutable, so no later row can remove or alter a required selection.

### T05 — Rule lifecycle and immutability
- Rule identity/scope and all output rows are immutable once Rule transitions to ACTIVE.
- State changes are only DRAFT → ACTIVE → REVOKED or ACTIVE → RETIRED; optionally DRAFT → RETIRED. No REVOKED → ACTIVE resurrection.
- A replacement meaning is a new revision with a new approval and an ACTIVE-key handoff in one transaction.
- Lifecycle event insert is required for each state transition; events cannot be updated or deleted.
- Only ACTIVE rules resolve. REVOKED/RETIRED are historical records.
- Prevent DELETE of any Rule referenced by provenance; preferably prohibit deletion of all approved Rule revisions.

Activation trigger checks Rule approval is active and exact-scope. Revocation is an explicit event and immediately prevents future resolution. Historical Fact/Provenance references remain valid and queryable.

### T06 — Approval identity and scope
Approval references must match expected approval_kind, external_identity, and exact scope. Since scope_json is not a relational composite key, application validation remains mandatory. Trigger can check stable approval_kind/external_identity and is_active for activation/write operations. Do not rely on parsing arbitrary JSON in SQLite unless deterministic JSON1 capability is guaranteed by supported build and tested. Prefer normalized ApprovalScope rows with composite FKs for critical scope.

### T07 — Scenario consistency
On Fact INSERT/UPDATE:
- join Fact.report_version_id → ReportVersion.scenario_approval_ref → CanonicalApproval;
- require approval_kind = 'scenario', is_active at write time, and external_identity = Fact.scenario;
- Fact.scenario is a mirror only; no independent scenario input is permitted.

If policy later allows historical replay under an approval revoked since publication, separate “approval valid at publication time” from “currently active” using immutable approval events. Do not make old facts disappear merely because current approval state changes.

### T08 — Measurement policy immutability
- MeasurementPolicy semantic fields and approval binding are immutable after approval/activation.
- Updating source/canonical unit, currency, basis, scale, rounding or conversion identity is rejected; create a new policy version instead.
- SemanticMappingMeasurementOutput can reference only an approved policy in exact StandardVersion/industry/report-family scope.
- Do not infer source currency. Monetary canonical unit remains million Rial; EPS/per-share and nonmonetary bases remain distinct.

### T09 — DimensionSet canonical identity
On finalization/use of a DimensionSet:
- recompute canonical ordered member representation from persisted DimensionMember rows using deterministic documented encoding;
- compare with canonical_key or canonical digest;
- reject mismatches.
- Empty set has one canonical representation and is reusable.
- Member rows are immutable once the set is referenced by a Fact.

SQLite core has no general SHA-256 function. Do not pretend a trigger can independently verify a SHA-256 digest unless a deterministic extension is guaranteed in every supported connection. Preferred V1: store canonical normalized representation as stable relational key and verify it in Writer; use trigger to freeze members once referenced. If cryptographic digest remains the key, application verification plus database immutability is the honest boundary, not DB-level cryptographic proof.

### T10 — Fact and provenance scope
Before provenance insert, verify:
- Fact's ReportVersion is bound to same standard/template as Rule;
- Rule's consumer/header/row paths are within that template version;
- Metric and DimensionSet outputs agree with referenced Rule;
- provenance input role is controlled;
- same source observation is not linked twice under conflicting roles unless an approved multi-input Rule explicitly permits it.

Use composite FKs for exact version identity. Trigger performs cross-row comparisons not expressible by those FKs. Admission rejects duplicate Fact identity/payload conflicts before Writer.

### T11 — Whole-report atomicity
No trigger should attempt to commit or partially accept a report. Existing REPORT_VERSION transaction boundary remains authoritative:
- resolve and validate whole report before final commit;
- any FK, CHECK, UNIQUE or trigger failure aborts write transaction;
- rollback removes all rows created by attempted ReportVersion write;
- do not catch row-level failure and continue with later Facts.

## 6. Resolver / Admission / Writer responsibilities

| Layer | Mandatory responsibilities |
|---|---|
| Structural Resolver | Resolve exact consumer node, OWN/direct-parent INHERIT slot, DATA role, complete HeaderPath and exactly one RowAxisPath; deterministic aliases and qualifier normalization; no fuzzy fallback. |
| Semantic Resolver | Match full semantic key; require exactly one ACTIVE approved Rule; validate Metric/Dimension/MeasurementPolicy scope and lifecycle. |
| Admission | Validate required/optional dimensions and cardinality; compare temporal kind with PeriodAssignment; enforce BANK PERIODIC_FINANCIAL YTD-only; validate source/canonical measurement evidence; detect duplicate/conflicting Fact identities; reject unknown labels; stage whole-report typed selections. |
| Writer | Revalidate critical version/approval/scope; derive Scenario from ReportVersion; persist exact Rule revision/provenance; never infer missing Metric, Dimension, period, unit, currency, scale, or Scenario; atomic REPORT_VERSION transaction. |

## 7. Temporal and measurement constraints

- INSTANT requires duration_basis = NULL.
- DURATION requires one approved basis (YTD or STANDALONE) consistent with report-family rules.
- BANK PERIODIC_FINANCIAL DURATION must be YTD; reject STANDALONE before Writer.
- Actual dates and PeriodAssignment evidence remain per-coordinate explicit values; Rule declares expected temporal shape, not report-wide dates.
- Monetary report values normalize to million Rial, including converted FX-equivalent monetary values. Source currency must be explicit/evidenced; do not infer.
- EPS is Rial/share or another explicit per-share basis and is not money; never apply monetary scaling.
- Persist integer values under existing signed 64-bit and approved rounding constraints; no generic decimal persistence.
- Source and canonical measurement semantics and policy approval must be recoverable from Fact/Provenance/Rule references.

## 8. Migration dependency order — design only

When separately authorized, migration sequence should be:

1. Add/complete stable parent candidate keys on TemplateVersion, LayoutNode, HeaderSlot, HeaderPath, RowAxisPath, StandardVersion.
2. Add controlled Dimension and DimensionValue catalogs with scoped approval identity.
3. Add MetricDimensionRequirement and immutable MeasurementPolicy tables.
4. Add normalized SemanticMappingRule header and output relations.
5. Add Rule approval/lifecycle event relations and active-key uniqueness.
6. Add composite FKs after parent unique keys exist; enable and verify SQLite foreign keys on every connection.
7. Add triggers T01–T10 after all referenced tables and indexes exist.
8. Add Resolver/Admission/Writer integration in a separate implementation plan.
9. Backfill/bridge existing canonical dimensions only after read-only data audit and explicit mapping plan; never invent catalog rows from current string values.
10. Add adversarial tests and migration rollback/forward-compatibility tests before any production DB migration.

Do not combine schema introduction, catalog seeding, data backfill, and runtime switch in one unreviewable migration. Use additive, staged migrations and preserve existing data/tables unless a separately approved retirement decision exists.

## 9. Adversarial acceptance suite

Future tests must prove at minimum:
1. Cross-TemplateVersion Standard/Node/Slot/RowAxis references fail at DB boundary.
2. Cross-consumer and grandparent INHERIT fail.
3. LABEL/CONTEXT/UNCLASSIFIED slots cannot be activated as data rules.
4. Wrong DimensionValue/Dimension pair fails under direct SQL.
5. Duplicate Dimension per Rule and per DimensionSet fails.
6. Missing required Dimension and illegal cardinality fail at activation and Admission.
7. Two ACTIVE rules for one semantic key fail; zero/multiple resolver matches reject.
8. Revoked/retired Rule fails for new writes; historical Fact/Provenance remains readable.
9. Active Rule outputs and approved MeasurementPolicy cannot be mutated.
10. Scenario mismatch between ReportVersion approval and Fact mirror fails.
11. INSTANT with duration basis fails; BANK periodic STANDALONE fails.
12. Missing/contradictory measurement semantics fail; monetary million-Rial and non-monetary EPS behavior remains intact.
13. DimensionSet canonical representation is deterministic; mutation after Fact reference fails.
14. Rule and Provenance scope must match ReportVersion standard/template.
15. Same Fact identity + different payload is hard conflict; no last-write-wins.
16. Any invalid mapping causes whole-report rollback.
17. No raw cell text, raw row, or workbook archive is persisted as a side effect.
18. Every FK is actually enforced on each SQLite connection.

These are future acceptance criteria, not claims about current enforcement or passing tests.

## 10. Remaining technical sub-designs before ORM

- Choose partial unique index or dedicated ActiveRuleKey table for active Rule uniqueness.
- Define normalized approval-scope relation replacing critical scope_json checks.
- Define canonical DimensionSet key encoding and whether SHA-256 remains a secondary digest.
- Define deferred validation pattern for required Dimension completeness under SQLite.
- Reconcile exact parent-key column names and current DB-DES-008/014 table definitions.
- Confirm supported SQLite version and JSON1/trigger capabilities.
- Choose source-observation identity (structural row ID or dedicated immutable observation key).

## 11. Boundary and status

- DB-DES-020 is a V1 relational/trigger design specification only.
- Five technical decisions are selected as defaults by delegated authority; no production catalog values are approved.
- No ORM, Migration, Trigger, runtime Resolver, Admission, Writer, test, seed, approval, Candidate or operational DB was changed.
- No tests or application commands were run.
- Task 033 remains 6/8 (75%) and overall weighted Database progress remains 65%; this design does not close the outstanding approved-workbook fingerprint/acceptance criterion.
- Stage 7 remains outside this work and untouched.
- Next Database step: reconcile DB-DES-020 candidate parent keys against exact DB-DES-008/014 model definitions, then produce a table-by-table ORM field/relationship contract. Do not execute migrations.


## 12. Authoritative reconciliation against DB-DES-008 and DB-DES-014

This section qualifies the candidate graph above using the actual logical entities in DB-DES-008/014. Where this section differs from an earlier generic candidate-key row in §§3–4, this section is authoritative for the next ORM design.

### 12.1 Existing DB-DES-008 facts

DB-DES-008 currently proposes these physical structures:
- company_table_template_version has template_version_id as PK.
- template_worksheet has worksheet_id as PK and template_version_id as FK; UNIQUE(template_version_id, sample_ordinal).
- template_layout_node has node_id as PK, worksheet_id as FK, parent_node_id as nullable self-FK, and no direct template_version_id column in its proposed field list.
- template_node_range is keyed by range_id and references node_id.
- template_header_binding is keyed by node_id; it has binding_mode and nullable source_node_id.
- template_column_slot has column_slot_id PK and node_id FK; UNIQUE(node_id, slot_code), UNIQUE(node_id, ordinal), and UNIQUE(node_id, source_column_index).
- template_extraction_span has span_id PK and node_id FK.

Therefore DB-DES-020 must not assume template_version_id is already a column on template_layout_node, template_header_binding, or template_column_slot. TemplateVersion is derivable through node → worksheet → template_version. The direct-parent relationship is represented by parent_node_id and header_binding.source_node_id; V1 requires those to agree for INHERIT.

### 12.2 Minimal parent keys to add for composite ownership

Preserve existing surrogate PKs and add candidate UNIQUE keys / scoped columns only where needed:

1. template_worksheet: UNIQUE(template_version_id, worksheet_id) (worksheet_id remains PK; this is a candidate key for composite FKs).
2. template_layout_node: UNIQUE(worksheet_id, node_id). This enables a child node's parent_node_id to be proven to belong to the same worksheet using a composite self-FK (worksheet_id, parent_node_id) → template_layout_node(worksheet_id, node_id).
3. template_header_binding: add worksheet_id as a scoped FK component, or use a new normalized HeaderBinding relation keyed by (worksheet_id, node_id). Enforce (worksheet_id, node_id) → node and (worksheet_id, source_node_id) → node. CHECK: OWN ⇒ source_node_id IS NULL; INHERIT ⇒ source_node_id IS NOT NULL and source_node_id = parent_node_id. A trigger verifies direct parent and forbids local HEADER ranges/slots for INHERIT.
4. template_column_slot: add worksheet_id as a scoped FK component or use a separate normalized HeaderDefinition/ColumnSlot relation. Enforce (worksheet_id, node_id) → node. Existing UNIQUE(node_id, slot_code/ordinal/source_column_index) remain.
5. template_node_range and template_extraction_span may retain node_id-only FK for simple ownership because node_id is globally unique; if cross-scope composite proofs are required in a uniform graph, add worksheet_id and composite FK after confirming no legacy writer depends on the exact shape.
6. Do not add template_version_id redundantly to every child solely for convenience. Where Rule/ReportVersion needs direct template scope, carry template_version_id plus worksheet_id and use UNIQUE(template_version_id, worksheet_id) and UNIQUE(worksheet_id, node_id) to prove the path, or normalize a reusable scoped-node key.

Any denormalized worksheet_id must be immutable and checked against the referenced node. It is an integrity scope column, not a second source of truth.

### 12.3 HeaderPath gap in DB-DES-008

DB-DES-008's template_column_slot currently has only an optional header_path_key string. It does not define normalized HeaderPath/HeaderPathLevel tables. DB-DES-014 requires a complete ordered, versioned HeaderPath and says the path is not merely concatenated display text.

Therefore add a design entity family before ORM:
- HeaderDefinition (one per OWN node / exact template version);
- HeaderPath (stable path identity under HeaderDefinition);
- HeaderPathLevel (ordered levels with UNIQUE(header_path_id, level_ordinal));
- ColumnSlotHeaderPath (one slot-to-complete-path binding; FK to slot and path in same HeaderDefinition).

The existing header_path_key may remain a stable external/code key but must not be the sole semantic authority. OWN defines the local HeaderDefinition and slots. INHERIT resolves the parent's definition and slots by reference; it does not copy them. A Rule should reference the resolved slot identity and complete HeaderPath identity, with the same inherited parent scope made explicit in a resolved binding.

### 12.4 RowAxis is not yet a persisted DB-DES-008 entity family

DB-DES-008 defines table structure and column Header binding but does not define normalized RowAxisDefinition/RowAxisPath/RowAxisLevel or RowAxisObservationBinding tables. DB-DES-014 requires complete ordered row-label paths and exact row/column intersection mapping.

Therefore RowAxis entities in §§3–4 are new required logical structures, not existing model fields:
- RowAxisDefinition scoped to one exact TemplateVersion and consumer node;
- RowAxisPath under that definition;
- RowAxisPathLevel with unique ordered ordinal and controlled label/alias identity;
- RowAxisObservationBinding from a structural row observation to exactly one RowAxisPath for that consumer/version.

Do not use raw row text, row number, or Excel coordinate as the canonical RowAxisPath identity. Coordinates and observed text remain evidence. Unknown or ambiguous labels reject the report; no forward-fill without explicit structural evidence.

### 12.5 OWN/INHERIT trigger details after reconciliation

The actual DB-DES-008 representation means T01 must validate:
- layout node's parent_node_id and template_header_binding.source_node_id agree for INHERIT;
- both nodes belong to the same worksheet, and that worksheet belongs to the same TemplateVersion;
- INHERIT node has no local HEADER ranges and no duplicate local column slots;
- OWN node has no source_node_id, has at least one HEADER range and has a complete local slot-to-HeaderPath binding;
- Header inheritance does not transfer extraction-span ownership; extraction spans remain owned by their actual node.

The database can enforce same-worksheet parent identity with composite self-FK once UNIQUE(worksheet_id,node_id) exists. Existence of required ranges/slots and absence of conflicting child rows needs activation-time trigger validation and resolver checks.

### 12.6 Corrected next-step boundary

The next design artifact must be a table-by-table field and relationship contract for:
- existing DB-DES-008 entities and the minimum scoped-key additions above;
- new HeaderDefinition/HeaderPath entities required by DB-DES-014;
- new RowAxis entities required by DB-DES-014;
- StandardVersion/TemplateVersion binding;
- controlled Metric/Dimension/Measurement catalogs;
- SemanticMappingRule, normalized outputs, approvals and lifecycle events.

Only after that contract is reconciled should SQLAlchemy ORM design begin. No existing table definition, ORM, migration, trigger, runtime code, catalog or operational DB was changed by this reconciliation.



---

### Absorbed: DB_DES_021_SEMANTIC_MAPPING_TABLE_BY_TABLE_FIELD_AND_RELATIONSHIP_CONTRACT.md

# DB-DES-021 — Semantic Mapping Table-by-Table Field and Relationship Contract

**Date:** 2026-12-09  
**Status:** Logical relational contract; not SQLAlchemy ORM or executable DDL. No code, migration, trigger, seed, approval, or operational DB change.  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-014, DB-DES-017, DB-DES-018, DB-DES-019, DB-DES-020.

## 1. Purpose and boundary

DB-DES-020 selected the V1 semantics and reconciled candidate keys with the actual DB-DES-008 entities. This document converts that graph into a table-by-table contract: fields, candidate keys, foreign keys, immutability, and enforcement owner.

Names are logical names aligned to DB-DES-008 where possible. The final SQLAlchemy naming convention may differ, but the invariants and relationship cardinalities may not. This document does not authorize ORM implementation.

## 2. Existing DB-DES-008 tables — required scoped-key contract

### 2.1 company_table_template_version
- PK: template_version_id.
- Existing identity: template_id + version_number UNIQUE.
- State: immutable after APPROVED; approved version changes require a new version.
- Parent: company_table_template(template_id).
- No semantic mapping FK should target mutable “current version” state.

### 2.2 template_worksheet
- PK: worksheet_id.
- Required fields: template_version_id NOT NULL, sample_ordinal, sample_name, identity_strategy, is_required.
- Candidate keys: UNIQUE(template_version_id, worksheet_id); existing UNIQUE(template_version_id, sample_ordinal); UNIQUE(template_version_id, sample_name) where sample names are required unique.
- FK: template_version_id → company_table_template_version.
- Immutability: worksheet identity and version ownership freeze when its TemplateVersion is APPROVED.

### 2.3 template_layout_node
- PK: node_id.
- Existing fields: worksheet_id, parent_node_id nullable, node_kind, node_code, display_name, order_index, bounds, title_cell_coordinate, structural_fingerprint.
- Candidate key: UNIQUE(worksheet_id, node_id).
- Existing scoped uniqueness: UNIQUE(worksheet_id, node_code), UNIQUE(worksheet_id, order_index).
- FKs: worksheet_id → template_worksheet; composite self-FK (worksheet_id, parent_node_id) → (worksheet_id, node_id).
- Checks: TABLE ⇒ parent_node_id IS NULL; SUBTABLE ⇒ parent_node_id IS NOT NULL; bounds positive/ordered.
- Trigger/domain validation: SUBTABLE parent is TABLE; no SUBTABLE nesting in V1; child bounds contained by parent.
- TemplateVersion is obtained through Worksheet; do not add a second independent source of version truth.

### 2.4 template_node_range
- PK: range_id.
- Fields: node_id, range_role, range_order, header_level nullable, numeric bounds, source_a1_range.
- Candidate key: UNIQUE(node_id, range_role, range_order).
- FK: node_id → template_layout_node.
- Checks: range_role in HEADER/BODY/FOOTER; bounds positive/ordered; HEADER has header_level and non-HEADER does not unless an explicit extension is approved.
- Trigger/domain validation: an INHERIT node has no local HEADER range; OWN node has at least one HEADER range when activated/approved.

### 2.5 template_header_binding
- Logical key: node_id (one binding per layout node).
- Existing fields: binding_mode, source_node_id nullable, definition_version optional.
- Required scoped addition: worksheet_id NOT NULL, with UNIQUE(worksheet_id, node_id) if relation is represented as a composite parent key.
- FKs: (worksheet_id,node_id) → template_layout_node(worksheet_id,node_id); (worksheet_id,source_node_id) → same parent key.
- CHECK: OWN ⇒ source_node_id IS NULL; INHERIT ⇒ source_node_id IS NOT NULL.
- Trigger: INHERIT source_node_id must equal layout_node.parent_node_id; direct parent only. OWN has local HeaderDefinition; INHERIT references parent definition and must not own local slots/ranges.
- Immutability: binding frozen with approved TemplateVersion.

### 2.6 template_column_slot
- PK: column_slot_id.
- Existing fields: node_id, slot_code, ordinal, source_column_index, column_role, header_path_key optional.
- Required scoped addition: worksheet_id NOT NULL, with composite FK (worksheet_id,node_id) → template_layout_node.
- Candidate keys: UNIQUE(node_id,slot_code), UNIQUE(node_id,ordinal), UNIQUE(node_id,source_column_index); optionally UNIQUE(worksheet_id,node_id,column_slot_id) as a composite FK target.
- CHECK: ordinal/source_column_index positive; column_role controlled; DATA/LABEL/CONTEXT distinct.
- Header path is not authoritative in header_path_key; normalized binding defined in §3.
- INHERIT nodes must not duplicate parent slots.

### 2.7 template_extraction_span
- PK: span_id.
- Fields: node_id, source_column_index, start_row, end_row, value_state_policy, span_order.
- FK: node_id → template_layout_node.
- Candidate key: UNIQUE(node_id,source_column_index,start_row,end_row).
- Checks: start_row ≤ end_row; source_column_index positive; approved V1 value_state_policy remains BLANK_GRAY_AS_ZERO where the approved template says so.
- Trigger/domain validation: no overlap within node/column; span lies within BODY; slot resolution is valid. Extraction ownership remains on actual node even when Header is inherited.

## 3. New HeaderPath relational family required by DB-DES-014

### 3.1 HeaderDefinition
- PK: header_definition_id.
- Fields: worksheet_id, owner_node_id, definition_revision, lifecycle_state, created_at, approval_ref.
- Candidate key: UNIQUE(worksheet_id, owner_node_id, definition_revision).
- FK: (worksheet_id,owner_node_id) → template_layout_node.
- Cardinality: one active local definition for an OWN node; INHERIT node has no local definition and resolves the direct parent's definition.
- Immutable after TemplateVersion approval.

### 3.2 HeaderPath
- PK: header_path_id.
- Fields: header_definition_id, path_code, path_fingerprint, level_count.
- Candidate key: UNIQUE(header_definition_id,path_code); optionally UNIQUE(header_definition_id,path_fingerprint).
- FK: header_definition_id → HeaderDefinition.
- A path is a complete ordered path identity, not a concatenated display label.

### 3.3 HeaderPathLevel
- PK: header_path_level_id.
- Fields: header_path_id, level_ordinal, normalized_label_id, source_label_role, optional approved qualifier reference.
- Candidate key: UNIQUE(header_path_id,level_ordinal).
- FK: header_path_id → HeaderPath.
- Ordinal starts at 1 with no gaps; completeness validated when HeaderPath is activated.
- Raw cell text and cell coordinates are not persisted as semantic identity.

### 3.4 ColumnSlotHeaderPath
- PK or candidate key: column_slot_id (one complete HeaderPath per slot in V1).
- Fields: worksheet_id, node_id, column_slot_id, header_path_id.
- FKs: (worksheet_id,node_id,column_slot_id) → template_column_slot; HeaderPath must belong to HeaderDefinition owned by the same OWN node.
- Trigger: slot and path must share exact owner node/worksheet; slot role may be DATA/LABEL/CONTEXT but only DATA can be used by a Rule.
- INHERIT resolves this binding from the parent; no duplicate child binding.

## 4. New RowAxis relational family required by DB-DES-014

### 4.1 RowAxisDefinition
- PK: row_axis_definition_id.
- Fields: worksheet_id, consumer_node_id, definition_revision, lifecycle_state, normalization_profile_id, approval_ref.
- Candidate key: UNIQUE(worksheet_id,consumer_node_id,definition_revision).
- FK: (worksheet_id,consumer_node_id) → template_layout_node.
- One approved active definition per consumer node/version for V1 unless a separately approved axis subtype is introduced.

### 4.2 RowAxisPath
- PK: row_axis_path_id.
- Fields: row_axis_definition_id, path_code, path_fingerprint, level_count.
- Candidate key: UNIQUE(row_axis_definition_id,path_code); optional unique fingerprint.
- FK: row_axis_definition_id → RowAxisDefinition.
- Identity is complete ordered semantics, not row number or raw text.

### 4.3 RowAxisPathLevel
- PK: row_axis_path_level_id.
- Fields: row_axis_path_id, level_ordinal, normalized_label_id, label_role, optional controlled qualifier.
- Candidate key: UNIQUE(row_axis_path_id,level_ordinal).
- FK: row_axis_path_id → RowAxisPath.
- Ordinals contiguous from 1; validate completeness on activation.

### 4.4 RowAxisObservationBinding
- PK: row_axis_observation_binding_id.
- Fields: worksheet_id, consumer_node_id, observation_identity, row_axis_path_id, evidence_locator optional, binding_approval_ref.
- Candidate key: UNIQUE(worksheet_id,consumer_node_id,observation_identity).
- FK: (worksheet_id,consumer_node_id) → template_layout_node; RowAxisPath must belong to the exact RowAxisDefinition for that consumer.
- Exactly one resolved path per source row observation in V1. A row observation identity is a stable structural observation key, not literal label text or a bare worksheet row number.
- Evidence locator is optional and non-authoritative; no raw workbook row payload is stored.

## 5. Interpretation and canonical catalogs

### 5.1 InterpretationStandardVersion
- PK: standard_version_id.
- Fields: standard_id, version_number, template_version_id, industry_code, report_family, lifecycle_state, approval_ref.
- Candidate key: UNIQUE(standard_id,version_number); scoped parent key UNIQUE(standard_version_id,template_version_id).
- FK: template_version_id → company_table_template_version.
- Approved standard version is immutable.

### 5.2 FinancialMetric
- PK: metric_id.
- Fields: metric_code, value_type, canonical measurement family, lifecycle_state, approval identity/scope.
- Candidate key: UNIQUE(metric_code) only if codes are globally unique; otherwise use explicit industry/report scope.
- Metric is controlled; no creation from unrecognized source labels during ingestion.

### 5.3 Dimension
- PK: dimension_id.
- Fields: dimension_code, industry_code, lifecycle_state, approval_ref.
- Candidate key: UNIQUE(industry_code,dimension_code).
- Dimension identity is stable; semantic changes require a new version or new code, not mutation of an approved meaning.

### 5.4 DimensionValue
- PK: dimension_value_id.
- Fields: dimension_id, value_code, lifecycle_state, approval_ref.
- Candidate keys: UNIQUE(dimension_id,value_code), UNIQUE(dimension_id,dimension_value_id).
- FK: dimension_id → Dimension.
- Composite key (dimension_id,dimension_value_id) is mandatory target for all membership relations.

### 5.5 MetricDimensionRequirement
- PK: requirement_id.
- Fields: standard_version_id, metric_id, dimension_id, requirement_state, min_values, max_values, exclusivity_group nullable, approval_ref.
- Candidate key: UNIQUE(standard_version_id,metric_id,dimension_id).
- FKs: standard_version_id → InterpretationStandardVersion; metric_id → FinancialMetric; dimension_id → Dimension.
- V1: max_values = 1; REQUIRED means min_values = 1; OPTIONAL means min_values = 0. More complex multi-valued dimensions are deferred.
- Completeness validated at Rule activation and Admission; trigger protects direct writes where possible.

### 5.6 MeasurementPolicy
- PK: measurement_policy_id.
- Fields: policy_code, policy_version, source_unit, source_currency, source_basis, source_scale, canonical_unit, canonical_currency, canonical_basis, canonical_scale, conversion_kind, rounding_policy, industry/report scope, standard_version_id, lifecycle_state, approval_ref.
- Candidate key: UNIQUE(policy_code,policy_version).
- Policy semantics immutable after approval; changed semantics create a new version.
- Monetary normalization preserves million Rial canonical values; EPS/per-share is a separate nonmonetary basis and is never money-scaled.

## 6. SemanticMappingRule and normalized outputs

### 6.1 SemanticMappingRule
- PK: rule_id; rule_revision positive.
- Fields: standard_version_id, template_version_id, worksheet_id, consumer_node_id, resolved_header_slot_id, header_path_id, row_axis_path_id, qualifier_fingerprint, lifecycle_state, created_at, approval_ref.
- Candidate ownership keys:
  - (standard_version_id,template_version_id) → InterpretationStandardVersion.
  - (template_version_id,worksheet_id) → template_worksheet.
  - (worksheet_id,consumer_node_id) → template_layout_node.
  - (worksheet_id,consumer_node_id,resolved_header_slot_id) → resolved slot binding / template_column_slot with explicit resolved-parent identity for INHERIT.
  - RowAxisPath → RowAxisDefinition scoped to same worksheet/consumer.
  - HeaderPath → HeaderDefinition resolved for the same OWN or inherited source node.
- Semantic key: (standard_version_id,consumer_node_id,resolved_header_slot_id,row_axis_path_id,qualifier_fingerprint).
- Rule revision uniqueness: UNIQUE(semantic key,rule_revision).
- At most one ACTIVE rule per semantic key via partial unique index or ActiveRuleKey relation.
- Rule is immutable after activation.

### 6.2 SemanticMappingMetricOutput
- PK/FK: rule_id (exactly one output).
- Fields: metric_id.
- FK metric_id → FinancialMetric.
- Scope/approval must match Rule's standard_version_id and industry/report family.

### 6.3 SemanticMappingDimensionOutput
- PK: (rule_id,dimension_id).
- Fields: dimension_value_id.
- FK rule_id → SemanticMappingRule.
- Composite FK (dimension_id,dimension_value_id) → DimensionValue.
- At most one value per Dimension per Rule.
- Every selected Dimension must exist in MetricDimensionRequirement for Rule's exact standard/Metric; every REQUIRED requirement must be represented.

### 6.4 SemanticMappingTemporalOutput
- PK/FK: rule_id.
- Fields: temporal_kind, duration_basis_policy.
- CHECK: INSTANT ⇒ duration_basis_policy IS NULL; DURATION ⇒ approved YTD/STANDALONE policy.
- BANK PERIODIC_FINANCIAL YTD-only is checked in Admission/Resolver because it depends on report family.

### 6.5 SemanticMappingMeasurementOutput
- PK/FK: rule_id.
- Fields: measurement_policy_id.
- FK to immutable MeasurementPolicy.
- Policy scope must equal Rule's InterpretationStandardVersion; no generic free-text scale/unit authority.

### 6.6 SemanticMappingValuePolicy
- PK/FK: rule_id.
- Fields: value_type, allowed_source_states, zero_fallback_policy_id.
- Value policy must be compatible with Metric and approved extraction semantics; BLANK_GRAY_AS_ZERO remains template/extraction policy and cannot be generalized to arbitrary blanks.

### 6.7 SemanticMappingApproval and lifecycle events
- SemanticMappingApproval: PK(rule_id,approval_ref), FK to Rule and CanonicalApproval; approval kind/identity/scope exact.
- SemanticMappingLifecycleEvent: append-only event_id PK; rule_id, from_state, to_state, actor, reason_code, occurred_at, approval_ref. UNIQUE(rule_id,to_state,event sequence) as appropriate.
- No update/delete of lifecycle events.
- No resurrection from REVOKED; replacement is a new revision.

## 7. ReportVersion, Fact and provenance alignment

- ReportVersion must bind exactly one InterpretationStandardVersion and the exact TemplateVersion selected for that source revision.
- Scenario remains one approved ReportVersion-level identity. Current Fact.scenario is a compatibility mirror validated against that approval.
- Fact unique identity remains (report_version_id,period_id,metric_id,dimension_set_id).
- Fact references a shared non-NULL DimensionSet; empty set is explicit.
- Provenance references exact Rule revision, source consumer, resolved Header slot/path, RowAxisPath and controlled input role.
- Composite ownership must prove all references share ReportVersion's standard/template.
- Rule revocation does not delete or invalidate historical Fact/Provenance.

## 8. Relationship cardinality summary

| Parent | Child | Cardinality |
|---|---|---|
| TemplateVersion | Worksheet | 1:N |
| Worksheet | LayoutNode | 1:N |
| LayoutNode | Child LayoutNode | 1:N, parent optional for TABLE |
| LayoutNode | HeaderBinding | 1:1 |
| OWN LayoutNode | HeaderDefinition | 1:1 |
| HeaderDefinition | HeaderPath | 1:N |
| HeaderPath | HeaderPathLevel | 1:N ordered |
| ColumnSlot | ColumnSlotHeaderPath | 1:1 |
| Consumer LayoutNode | RowAxisDefinition | 1:1 per approved revision |
| RowAxisDefinition | RowAxisPath | 1:N |
| RowAxisPath | RowAxisPathLevel | 1:N ordered |
| Row observation | RowAxisObservationBinding | 1:1 in V1 |
| InterpretationStandardVersion | SemanticMappingRule | 1:N |
| SemanticMappingRule | MetricOutput | 1:1 |
| SemanticMappingRule | DimensionOutput | 1:N |
| SemanticMappingRule | TemporalOutput | 1:1 |
| SemanticMappingRule | MeasurementOutput | 1:1 |
| SemanticMappingRule | ValuePolicy | 1:1 |
| SemanticMappingRule | LifecycleEvent | 1:N append-only |
| SemanticMappingRule | Provenance | 1:N across accepted facts |

## 9. ORM design acceptance checklist

Before writing SQLAlchemy classes, the ORM design must show:
1. All candidate parent UNIQUE keys exist before dependent composite FKs.
2. Worksheet-derived TemplateVersion scope is explicit and cannot disagree with denormalized worksheet_id.
3. Parent-child LayoutNode same-worksheet integrity is composite-FK enforced.
4. OWN/INHERIT semantics preserve parent reference without copying Header slots.
5. HeaderPath and RowAxis are normalized ordered relations, not JSON-only or text-only.
6. Rule key includes exact StandardVersion, consumer, resolved Header slot, RowAxisPath and qualifier fingerprint.
7. DimensionValue ownership uses a composite FK.
8. Metric required/optional Dimension completeness is versioned and checked.
9. MeasurementPolicy is immutable after approval and scope-bound.
10. Scenario has one authority at ReportVersion; Fact.scenario is a compatibility mirror only.
11. Rule lifecycle supports immutable revision, revocation, and historical provenance.
12. Existing Fact identity, provenance and report transaction atomicity remain intact.
13. No source text, raw cell value, workbook archive or derived analysis output is added to canonical storage.

## 10. Deferred implementation choices

- Exact SQLAlchemy mapping style for composite parent keys and relationship loading.
- Whether HeaderDefinition and RowAxisDefinition use integer surrogate IDs or stable composite natural identities.
- Whether ACTIVE rule uniqueness uses SQLite partial unique index or ActiveRuleKey table.
- Exact normalized approval scope tables.
- Canonical DimensionSet key encoding and trigger-compatible finalization.
- Deferred completeness validation strategy under SQLite.
- Exact immutable source-observation identifier.

## 11. Boundary

This is a logical table-by-table contract only. No ORM classes, migrations, triggers, runtime services, tests, seeds, approvals, catalog rows, Candidate mappings or operational DB changes were made. No tests or application commands were run. Task 033 remains 6/8 (75%) and weighted Database progress remains 65%; no workbook acceptance criterion is closed. Stage 7 remains untouched.



---

### Absorbed: DB_DES_022_ORM_COMPATIBILITY_AUDIT_AGAINST_DB_DES_021.md

# DB-DES-022 — ORM Compatibility Audit Against DB-DES-021

## 1. Purpose and boundary

This document records a read-only comparison of the current SQLAlchemy ORM model files on `master` against the logical table/relationship contract in DB-DES-021.

It identifies:
- structures already present and reusable;
- exact missing fields, keys, relationships, and model families;
- places where the current ORM conflicts with the newer logical contract;
- prerequisites that must be reconciled before a safe staged migration plan can be finalized.

This is an audit only. It does not authorize or perform ORM changes, DDL, migrations, triggers, runtime changes, catalog seeding, approvals, or operational database access.

## 2. Inspected source files

- `src/models/template_catalog.py`
- `src/models/normalized.py`
- `src/models/normalized_provenance.py`
- `src/models/report.py`
- `src/models/canonical.py`
- `src/models/entity.py`
- `src/models/period.py`
- `src/models/audit.py`
- `src/models/forecast.py`
- `src/migrations/runner.py`
- DB-DES-020 and DB-DES-021

The migration runner imports the current ORM models and registers existing tables. The catalog schema is currently created in migration 12 through `_apply_company_report_template_catalog`; its forward guard hardening is in migration 13. No migration was executed during this audit.

## 3. Executive result

The current ORM is a partial predecessor to DB-DES-021, not an implementation of its semantic-mapping contract.

Three classes of delta exist:

1. **Existing template catalog requires scoped-key reconciliation.** The base entities exist, but HeaderBinding and ColumnSlot do not carry the worksheet scope needed by the new composite-FK contract. The current LayoutNode also carries a direct `template_version_id`, which conflicts with the DB-DES-020/021 rule that TemplateVersion ownership is derived through Worksheet.
2. **Most semantic structures are absent.** HeaderPath, RowAxis, InterpretationStandardVersion, Dimension/DimensionValue, MetricDimensionRequirement, MeasurementPolicy, SemanticMappingRule and its normalized output/lifecycle relations have no corresponding ORM tables.
3. **Canonical report/fact/provenance structures are incomplete for the new ownership chain.** CanonicalReportVersion has a nullable TemplateVersion link but no InterpretationStandardVersion link; CanonicalFactProvenance does not identify the exact semantic Rule revision or its resolved structural inputs.

No table should be treated as fully compliant merely because a similarly named legacy table exists.

## 4. Table-by-table delta

### 4.1 Existing template catalog

| DB-DES-021 entity | Current ORM state | Exact delta / finding |
|---|---|---|
| CompanyTableTemplateVersion | Present as `CompanyTableTemplateVersion` | Core identity/version/status/approval fields exist. Audit does not establish that every DB-DES-021 immutability and approval-scope requirement is fully represented in ORM; current enforcement is partly in migration triggers. |
| TemplateWorksheet | Present as `TemplateWorksheet` | Required fields and UNIQUE keys on (template_version_id, sample_ordinal), (template_version_id, sample_name), and (worksheet_id, template_version_id) exist. |
| TemplateLayoutNode | Present as `TemplateLayoutNode` | Has worksheet_id, parent_node_id, bounds and UNIQUE(worksheet_id,node_id). **Conflict:** model also stores template_version_id directly and uses a composite FK (worksheet_id, template_version_id) to Worksheet. DB-DES-020/021 instead make Worksheet the single source of TemplateVersion ownership. This must be reconciled before schema design; do not silently drop or preserve the duplicate. |
| TemplateNodeRange | Present as `TemplateNodeRange` | Node FK, ordering, bounds and source_a1_range exist. Current range_role CHECK permits HEADER/BODY/FOOTER/EXCLUSION/TITLE_SEARCH, while DB-DES-021 lists HEADER/BODY/FOOTER for the core contract. Determine whether EXCLUSION/TITLE_SEARCH are legitimate retained extensions or should be modeled separately; do not narrow existing values without data/compatibility review. |
| TemplateHeaderBinding | Present as `TemplateHeaderBinding` | Has node_id, binding_mode, source_node_id and definition_version. Missing worksheet_id and composite same-worksheet FKs for both node and source node. Existing migration triggers enforce direct-parent inheritance and prevent local header/slot duplication, but they do not replace the missing normalized HeaderDefinition/Path relations. |
| TemplateColumnSlot | Present as `TemplateColumnSlot` | Existing node-scoped keys and header_path_key exist. Missing worksheet_id and composite ownership key (worksheet_id,node_id,column_slot_id). header_path_key is only a legacy optional string, not an authoritative HeaderPath relation. |
| TemplateExtractionSpan | Present as `TemplateExtractionSpan` | Node ownership, uniqueness, bounds and BLANK_GRAY_AS_ZERO policy exist. The DB-DES-021 BODY containment and overlap guarantees are not fully represented by ORM constraints; these require trigger/domain enforcement specified in DB-DES-020. |

Additional existing table:
- `TemplateHeaderCell` stores ordered cell coordinates and expected raw text. It is not equivalent to HeaderDefinition/HeaderPath/HeaderPathLevel: raw text and coordinates are not the normalized semantic identity required by DB-DES-014/021.

### 4.2 HeaderPath family

No current ORM table implements any of the following:

- HeaderDefinition
- HeaderPath
- HeaderPathLevel
- ColumnSlotHeaderPath

Required additions include owner Worksheet/Node scoping, immutable definition revision, complete ordered path levels, normalized-label references, and a one-to-one slot-to-complete-path binding for V1. The current `header_path_key` and `TemplateHeaderCell` are insufficient substitutes.

### 4.3 RowAxis family

No current ORM table implements:

- RowAxisDefinition
- RowAxisPath
- RowAxisPathLevel
- RowAxisObservationBinding

The existing raw fact fields (raw item name, source row/column and source section) are source evidence, not a stable normalized row-axis identity. A RowAxis must not be inferred from literal labels, row numbers, or Excel coordinates.

### 4.4 Interpretation and canonical catalogs

| DB-DES-021 entity | Current ORM state | Exact delta / finding |
|---|---|---|
| InterpretationStandardVersion | Absent | No versioned interpretation standard bound to exact TemplateVersion, industry and report family. |
| FinancialMetric | Partial predecessor exists as `FinancialMetric` in `src/models/normalized.py` | Existing `financial_metrics` has metric_code, value_type, flow/stock, sign and industry fields. Missing the complete controlled lifecycle/approval scope and explicit canonical measurement-family contract. Reconcile reuse versus extension; do not create a duplicate metric table without a key strategy. |
| Dimension | Absent | Current `CanonicalDimensionMember.dimension_id` is free text; no controlled Dimension catalog or industry-scoped identity. |
| DimensionValue | Absent | Current `dimension_value_id` is free text; no parent Dimension FK or UNIQUE(dimension_id, dimension_value_id) target. |
| MetricDimensionRequirement | Absent | No standard-version + Metric + Dimension requirement table or REQUIRED/OPTIONAL cardinality contract. |
| MeasurementPolicy | Absent | Current facts carry source_unit/source_currency/source_scale and a nullable value_conversion_policy string. There is no immutable, versioned policy catalog with source and canonical unit/currency/basis/scale and approval scope. |

Current `CanonicalDimensionSet` and `CanonicalDimensionMember` remain useful legacy structures for grouping dimensions, but they do not provide controlled Dimension/DimensionValue catalogs or the required composite FK from each member to its DimensionValue.

### 4.5 Semantic Mapping Rule and outputs

No current ORM relation implements the DB-DES-021 semantic rule model:

- SemanticMappingRule
- SemanticMappingMetricOutput
- SemanticMappingDimensionOutput
- SemanticMappingTemporalOutput
- SemanticMappingMeasurementOutput
- SemanticMappingValuePolicy
- SemanticMappingApproval
- SemanticMappingLifecycleEvent

Legacy `MappingRule` and `MappingDecision` are not equivalent:
- MappingRule is a generic rule_code/rule_version with an is_active flag; it is not scoped to InterpretationStandardVersion, TemplateVersion, Worksheet, consumer node, resolved header slot/path, RowAxisPath and qualifier fingerprint.
- MappingDecision is a raw-fact review/decision record; it is not an immutable semantic mapping rule revision with normalized metric/dimension/temporal/measurement/value outputs.
- No append-only semantic lifecycle event relation or exact approval-to-rule scope exists.

Do not repurpose these legacy tables in place without an explicit compatibility and historical-data plan.

### 4.6 ReportVersion, Fact and Provenance alignment

| Required contract | Current ORM state | Exact delta / finding |
|---|---|---|
| ReportVersion binds exactly one InterpretationStandardVersion | `CanonicalReportVersion` has no standard_version_id | Add a required, scoped standard-version relation in the target design. |
| ReportVersion binds exact TemplateVersion | `template_version_id` exists but is nullable | DB-DES-021 requires exact binding; nullable legacy state needs explicit transition/backfill policy before NOT NULL can be considered. |
| Scenario authority at ReportVersion | `scenario_approval_ref` exists | Useful approval pointer, but the current model does not itself prove exact company/report/standard scope. |
| Fact scenario compatibility mirror | `CanonicalFinancialFact.scenario` exists | It has a value CHECK but no model-level relationship to the ReportVersion scenario approval; enforcement needs a scoped DB/domain guard. |
| Fact identity and DimensionSet | Fact unique key includes report_version_id, period_id, metric_id, dimension_set_id | Identity shape is present, but DimensionSet members are not backed by controlled Dimension/DimensionValue catalogs. |
| Fact measurement provenance | Fact has source unit/currency/scale and nullable conversion-policy code | No FK to immutable MeasurementPolicy and no canonical measurement output binding. |
| Provenance identifies exact Rule revision and structural inputs | `CanonicalFactProvenance` has source artifact, worksheet, coordinate, source token and approval refs | Missing exact Rule/revision, consumer node, resolved header slot/path, RowAxisPath and controlled input role. The current one-row-per-fact provenance shape may remain only if it can carry all required references for the accepted fact. |

Legacy `Report`/`ReportVersion`, `RawFinancialFact`, `NormalizedFinancialFact`, `DerivedFinancialFact`, and `NormalizedFinancialFactInput` remain separate historical/legacy pipelines. They are not substitutes for the canonical semantic-mapping ownership chain and must not be conflated with it.

## 5. Migration and physical-schema observations (read-only)

- Migration 12 creates the current template catalog tables and seeds the two report types.
- The current catalog migration physically adds `canonical_report_versions.template_version_id` if absent, but does not make it NOT NULL or bind an InterpretationStandardVersion.
- Current migration trigger SQL uses `template_layout_node.template_version_id` directly for parent/version checks and draft-only guards. This is evidence that the duplicated version column is part of the existing physical schema contract, not merely an unused ORM convenience.
- Migration 13 hardens existing template guards; it does not introduce HeaderPath, RowAxis, or semantic mapping tables.
- The migration runner currently imports legacy `MappingRule`, `MappingDecision`, and `FinancialMetric` as part of the existing schema. They must be preserved or migrated deliberately.

This audit did not inspect any live/operational database and did not execute migration code. The observations above are about repository model/migration definitions only.

## 6. Blocking reconciliations before a staged migration plan

1. **TemplateVersion ownership conflict:** resolve DB-DES-020/021's Worksheet-derived ownership against the current direct `TemplateLayoutNode.template_version_id`, its composite FK, and migration 12/13 trigger SQL. The target must have one authoritative source of version identity.
2. **Existing range-role compatibility:** decide whether EXCLUSION/TITLE_SEARCH remain valid extension roles alongside the narrower DB-DES-021 core list.
3. **Metric catalog reuse:** specify how existing `financial_metrics` becomes the controlled FinancialMetric contract without duplicating or silently changing existing metric IDs.
4. **Dimension migration:** define controlled Dimension/DimensionValue identities and how existing free-text CanonicalDimensionMember values are classified; no automatic catalog creation from ingestion.
5. **ReportVersion backfill:** define how existing canonical report versions receive an exact InterpretationStandardVersion and non-null TemplateVersion, or remain explicitly legacy/unmapped.
6. **Provenance bridge:** define how existing canonical provenance rows are treated when no exact Rule revision/RowAxis/HeaderPath references exist. Do not fabricate historical mapping lineage.
7. **Legacy pipeline boundary:** specify whether legacy MappingRule/MappingDecision/NormalizedFinancialFact remain untouched, are read-only, or are retired in a separate future decision.

Until these are reconciled, a migration sequence can only be a dependency sketch, not a safe executable migration plan.

## 7. Recommended next step

Prepare a focused reconciliation decision record for items 1–7 above, prioritizing the TemplateVersion ownership conflict and legacy-to-canonical boundaries. After that decision is recorded, produce a staged forward-migration plan with explicit preflight, backfill classification, compatibility period, trigger ordering, rollback constraints, and acceptance tests. Do not implement ORM or migration code until separately authorized.

## 8. Explicit non-actions

- No SQLAlchemy model or runtime code changed.
- No migration or trigger was created, edited, or executed.
- No database was opened or modified.
- No catalog rows, approvals, seeds, or semantic rules were created.
- No tests or application commands were run.
- Stage 7 was not touched.



---

### Absorbed: DB_DES_023_ORM_RECONCILIATION_DECISIONS_BEFORE_MIGRATION_PLANNING.md

# DB-DES-023 — ORM Reconciliation Decisions Before Migration Planning

## 1. Purpose and authority

This decision record resolves the compatibility questions raised by the read-only ORM audit DB-DES-022. It uses the previously delegated technical-design authority for the V1 logical design.

These are **design decisions only**. They do not authorize ORM implementation, DDL, migrations, trigger changes, runtime changes, data backfills, catalog seeding, approvals, or operational database access.

## 2. Reconciliation decisions

### R1 — TemplateVersion ownership on TemplateLayoutNode

**Decision:** Worksheet remains the authoritative owner of TemplateVersion. Retain the existing template_layout_node.template_version_id as a transitional, constrained scope column for compatibility with the current ORM, physical schema, and migration 12/13 trigger SQL. It is not an independent source of truth.

Required invariants:
- (worksheet_id, template_version_id) must reference the exact pair on template_worksheet.
- Every read/resolution of a node's TemplateVersion must derive from its Worksheet or verify equality with the constrained compatibility column.
- Parent and child nodes must share the same Worksheet; the version equality follows from that Worksheet ownership.
- New semantic relations should scope through (worksheet_id,node_id) and InterpretationStandardVersion's exact TemplateVersion, not treat the duplicated node version column as an independent identity.
- Physical removal of the compatibility column is deferred until a separate migration proves all legacy triggers/callers are migrated and no compatibility need remains.

This reconciles the logical single-source-of-truth rule with the existing deployed schema shape without requiring an unsafe immediate rebuild.

### R2 — TemplateNodeRange extension roles

**Decision:** Preserve existing EXCLUSION and TITLE_SEARCH values as structural extension roles. The core semantic mapping contract uses HEADER/BODY/FOOTER; EXCLUSION and TITLE_SEARCH are not semantic data ranges and cannot independently produce facts.

No existing role values are narrowed or rewritten in place. New resolver rules must explicitly distinguish semantic ranges from structural support ranges.

### R3 — FinancialMetric reuse

**Decision:** Reuse the existing financial_metrics table and stable metric_id values as the V1 FinancialMetric catalog. Extend it additively for lifecycle state, canonical measurement family, and exact approval/scope identity as required.

Do not create a second metric table and do not re-key or silently reinterpret existing metrics. Existing metric rows lacking approved semantic scope remain legacy/unapproved for new SemanticMappingRule activation until explicitly classified.

### R4 — Dimension and DimensionValue migration

**Decision:** Create new controlled Dimension and DimensionValue relations. Keep existing canonical_dimension_members.dimension_id and dimension_value_id strings as legacy evidence until explicitly classified.

Rules:
- No automatic catalog creation from ingestion or from arbitrary legacy strings.
- Only owner-reviewed, evidence-backed mappings may populate the controlled catalogs.
- Existing DimensionSet/Member IDs and Fact references remain stable during transition.
- Unresolved legacy members remain legacy/unmapped and cannot satisfy new MetricDimensionRequirement completeness.
- New semantic mapping writes must use controlled DimensionValue references and the mandatory composite FK.

### R5 — ReportVersion standard/template backfill

**Decision:** Do not invent InterpretationStandardVersion or TemplateVersion assignments for historical CanonicalReportVersion rows.

Transition:
- Add the new standard-version relationship as nullable for physical compatibility.
- Classify rows with missing or ambiguous standard/template identity as LEGACY_UNMAPPED.
- New canonical report-version writes after the semantic-mapping cutover must provide one exact approved InterpretationStandardVersion and its exact TemplateVersion.
- A later NOT NULL constraint is permissible only if a verified preflight proves no retained legacy row needs the compatibility state; otherwise the legacy nullable representation remains explicit and guarded.

The existing nullable template_version_id remains historical compatibility, not permission for new unmapped versions.

### R6 — Historical provenance without semantic rule lineage

**Decision:** Preserve existing CanonicalFactProvenance as source evidence. Do not fabricate Rule revision, HeaderPath, RowAxisPath, consumer node, or resolved slot references for historical facts.

Transition:
- Existing provenance without exact semantic lineage is classified LEGACY_UNMAPPED.
- New facts admitted under the semantic-mapping contract must reference the exact ACTIVE Rule revision and the required resolved structural inputs.
- Revoking a Rule does not delete or rewrite historical facts/provenance.
- Any future historical backfill requires a separate evidence-based mapping exercise and approval; no inferred lineage from raw labels, row numbers, or coordinates.

### R7 — Legacy mapping and normalized pipeline boundary

**Decision:** Keep legacy MappingRule, MappingDecision, NormalizedFinancialFact, and related input tables separate and unchanged during V1 SemanticMapping introduction.

They are not repurposed as SemanticMappingRule or its outputs. Any future retirement or bridge from the legacy normalized pipeline requires a separate impact audit and migration decision. The new semantic mapping chain is additive and owns its own versioned rules, outputs, approvals, and lifecycle events.

## 3. Consequences for staged migration planning

The above decisions permit a staged plan to be drafted with these constraints:

1. Introduce controlled catalogs and semantic relations additively; preserve existing primary keys.
2. Introduce standard-version and provenance links with explicit legacy-unmapped classification; do not fake backfills.
3. Enforce new-write requirements at Resolver/Admission/Writer boundaries before tightening physical nullability.
4. Add composite keys/FKs and SQLite guards only after parent candidate keys and legacy compatibility have been verified.
5. Keep historical migrations immutable; use forward-only migrations.
6. Preserve existing input/source facts and all legacy records.
7. No migration may convert unknown legacy dimension strings or missing semantic lineage into invented approvals.

## 4. Acceptance conditions for the next migration-plan document

The staged migration plan must include:
- migration ordering and dependency graph;
- exact target ORM/DDL deltas per table;
- preflight queries and stop conditions for duplicate/orphan/inconsistent rows;
- legacy-unmapped classification and explicit backfill eligibility;
- transactional SQLite rebuild requirements where ALTER TABLE is insufficient;
- FK/trigger creation order and SQLite foreign-key/connection assumptions;
- Writer/Resolver compatibility window and new-write cutover;
- downgrade limitations and backup/restore strategy;
- acceptance tests for composite ownership, required dimensions, immutable rules, measurement scope, scenario consistency and provenance lineage.

## 5. Explicit non-actions

- No SQLAlchemy ORM or runtime code changed.
- No migration or trigger was created, edited, or executed.
- No database was opened or modified.
- No data was backfilled; no catalog, approval, or semantic rule was seeded.
- No tests or application commands were run.
- Stage 7 was not touched.



---

### Absorbed: DB_DES_024_STAGED_SEMANTIC_MAPPING_FORWARD_MIGRATION_PLAN.md

# DB-DES-024 — Staged Forward Migration Plan for Semantic Mapping V1

**Date:** 2026-12-09  
**Status:** Design-only migration plan. Not executable migration code and not implementation authorization.  
**Depends on:** DB-DES-020, DB-DES-021, DB-DES-022, DB-DES-023; existing migrations in `src/migrations/runner.py`.  
**Scope:** Additive introduction of the V1 semantic-mapping ownership chain while preserving existing canonical and legacy records.

## 1. Purpose and hard boundary

This plan turns the reconciled logical contract into a safe, forward-only sequence. It is intended to guide a later, separately authorized ORM/migration implementation.

It does **not** authorize:
- editing SQLAlchemy models or migration code;
- executing any migration, DDL, trigger, backfill, or database command;
- opening or modifying an operational database;
- creating metric/dimension catalogs, semantic rules, approvals, or seed rows;
- changing Stage 7 or other non-Database work.

No test, application, migration, or database command was run for this document.

## 2. Baseline and migration-lineage controls

The repository migration runner currently defines a clean-install lineage through migration 17 (`shared_bank_template_scope`) and a legacy-v9 recovery lineage through migration 18 (`shared_bank_template_scope_after_legacy_v9`). Migration 9 has two recognized historical meanings. The runner already refuses unknown or mixed post-v9 histories.

Implementation must preserve that fail-closed behavior:
1. Never renumber, rewrite, or repurpose an applied migration.
2. Never infer a database's lineage from its filename, age, or the local user's previously reported migration count.
3. Preflight must read the actual `schema_migrations` rows and validate the exact ordered (version, name) sequence against one recognized lineage.
4. Unknown migration 9, mixed migration names, gaps, unexpected future versions, or an inconsistent schema fingerprint are hard stops. No automatic repair or migration-history rewrite.
5. New semantic-mapping migrations begin after the latest version of the selected recognized lineage. The implementation must explicitly define the version mapping for both clean-install and legacy-v9 paths; do not assume that one numeric version has the same meaning in both histories.
6. Before any later execution, take a verified, restorable backup and record database path, size, SHA-256, SQLite version, migration rows, and schema inventory. These values are evidence, not permission to modify the operational DB.

## 3. Target architecture and compatibility decisions

The target follows DB-DES-021 and the seven decisions in DB-DES-023:

- Worksheet is the authoritative TemplateVersion owner. Existing `template_layout_node.template_version_id` remains a constrained transitional scope column; it is not a second authority.
- Existing `EXCLUSION` and `TITLE_SEARCH` range roles remain structural extensions, not fact-producing semantic ranges.
- Reuse `financial_metrics` and stable `metric_id` values; extend additively. Do not create a parallel metric catalog.
- Introduce controlled Dimension and DimensionValue catalogs. Existing free-text canonical dimension members remain legacy evidence until owner-reviewed.
- Historical CanonicalReportVersion rows without exact standard/template identity remain `LEGACY_UNMAPPED`; do not invent assignments.
- Historical provenance without exact Rule/HeaderPath/RowAxis lineage remains `LEGACY_UNMAPPED`; do not fabricate lineage.
- Legacy MappingRule/MappingDecision and normalized-fact pipelines remain separate and unchanged.

## 4. Proposed migration phases

The phase labels below are logical phases. They may be split into multiple numbered migrations where SQLite rebuilds, trigger dependencies, or lineage-specific numbering require it. Each migration must be atomic and independently recorded only after successful completion.

### Phase 0 — Read-only preflight and schema inventory

No schema change.

Capture and validate:
- exact migration lineage and current version/name pairs;
- SQLite runtime version and compile options relevant to foreign keys;
- `PRAGMA foreign_keys` on every migration connection;
- all table, index, unique constraint, FK, CHECK and trigger definitions for affected tables;
- row counts and NULL counts for relevant columns;
- duplicate candidate-key groups and orphan references;
- current trigger SQL dependencies on `template_layout_node.template_version_id`;
- existing range-role values;
- canonical report versions with missing/ambiguous template identity;
- canonical facts and provenance rows lacking exact semantic lineage;
- legacy dimension strings and current metric IDs/codes.

**Stop conditions:** unknown migration lineage; FK violations; duplicate rows preventing a required candidate key; orphan or cross-worksheet node references; node/worksheet version mismatch; unsupported range-role values; contradictory canonical identity; missing backup/restore proof; or any inventory query whose result is incomplete/ambiguous. A stop produces a diagnostic report only—never an automatic repair.

### Phase 1 — Template ownership and scoped candidate keys

Reconcile the existing template catalog before adding semantic consumers.

1. Verify `template_worksheet(template_version_id, worksheet_id)` candidate key.
2. Verify `template_layout_node(worksheet_id,node_id)` candidate key.
3. Verify parent-child same-worksheet integrity with a composite self-reference on `(worksheet_id,parent_node_id)`.
4. Verify every existing LayoutNode's compatibility `template_version_id` equals its owning Worksheet's `template_version_id`.
5. Add `worksheet_id` scope to TemplateHeaderBinding and TemplateColumnSlot, then establish composite references to the exact LayoutNode.
6. Establish a candidate key for `(worksheet_id,node_id,column_slot_id)` for downstream slot binding.
7. Keep existing node-level unique constraints and range-role extensions unless a verified compatibility analysis proves a safe additive equivalent.

**SQLite rebuild rule:** if adding NOT NULL columns, composite FKs, or candidate keys cannot be achieved safely with supported ALTER TABLE operations, use an explicit create-copy-validate-swap rebuild. Recreate indexes and triggers only after copied rows pass all checks. Do not use `PRAGMA writable_schema`, disable FK enforcement to conceal violations, or drop legacy triggers before replacement guards are installed.

**Acceptance gate:** all nodes resolve their version through Worksheet; compatibility column equality is total; all header bindings and slots resolve to a node in the same worksheet; all parent references stay within one worksheet; old template catalog behavior remains intact.

### Phase 2 — HeaderPath and RowAxis structural identity

Add the normalized structural relations:
- HeaderDefinition, HeaderPath, HeaderPathLevel, ColumnSlotHeaderPath;
- RowAxisDefinition, RowAxisPath, RowAxisPathLevel, RowAxisObservationBinding.

Create parent candidate keys before child FKs. Enforce owner Worksheet/Node scope, contiguous ordered levels on activation, complete path membership, and one complete HeaderPath per DATA slot in V1. INHERIT nodes resolve the direct parent's definition and must not duplicate local header ranges/slots/path bindings. ExtractionSpan remains owned by the actual extraction node.

Do not backfill semantic paths from raw labels, row numbers, Excel coordinates, or legacy `header_path_key`. Those values may remain evidence for a separately reviewed mapping exercise, not authoritative identity.

**Acceptance gate:** no cross-worksheet or cross-node path binding; no incomplete ACTIVE path; no local structural duplication on INHERIT nodes; no path identity derived solely from raw source text/coordinates.

### Phase 3 — Interpretation and controlled catalogs

Add InterpretationStandardVersion, Dimension, DimensionValue, and MetricDimensionRequirement. Extend the existing `financial_metrics` table in place for the approved lifecycle, measurement-family, and scope fields.

Order:
1. Add additive metric columns and supporting candidate keys without changing existing `metric_id` values or meanings.
2. Add Dimension and DimensionValue with `UNIQUE(dimension_id,value_code)` and `UNIQUE(dimension_id,dimension_value_id)`.
3. Add InterpretationStandardVersion with exact TemplateVersion, industry, report-family and lifecycle scope.
4. Add MetricDimensionRequirement with unique (standard_version_id, metric_id, dimension_id), REQUIRED/OPTIONAL and V1 cardinality constraints.
5. Add approval/scope relations and indexes only after their parent candidate keys exist.

No automatic seed from arbitrary source labels or legacy dimension strings. Catalog entries and approvals require owner-reviewed evidence and are outside this plan's execution.

**Acceptance gate:** every controlled DimensionValue belongs to exactly one Dimension; every requirement references an existing standard, metric and dimension; legacy strings remain untouched and cannot satisfy new required-dimension completeness.

### Phase 4 — MeasurementPolicy and semantic Rule graph

Add MeasurementPolicy, SemanticMappingRule, normalized Rule output relations (Metric, Dimension, Temporal, Measurement, ValuePolicy), SemanticMappingApproval, and append-only SemanticMappingLifecycleEvent.

- Rule identity is a stable rule ID plus positive revision; semantic edits create a new revision.
- Only ACTIVE revisions may resolve new input.
- Activation validates exact standard/template/worksheet/consumer-node/header-slot/HeaderPath/RowAxisPath/qualifier scope and all required metric dimensions.
- MeasurementPolicy is immutable after approval and explicitly records source/canonical unit, currency, basis, scale, conversion kind and rounding policy.
- Monetary canonical values remain million Rial; EPS/per-share and other non-monetary values are not money-scaled; no currency inference.
- Lifecycle events are append-only. REVOKED/RETIRED blocks future resolution but never rewrites historical facts.
- SQLite core has no general SHA-256 function. Do not implement a trigger that claims to verify SHA-256 unless a deterministic extension is guaranteed on every connection. Use canonical normalized representation, Writer verification, and immutable referenced members instead.

**Acceptance gate:** cross-scope Rule references fail; incomplete required dimensions cannot activate; non-ACTIVE rules cannot resolve; approved policy/rule/output mutation is rejected; lifecycle history is append-only; monetary and non-monetary policy combinations are enforced.

### Phase 5 — Canonical ReportVersion, Fact and Provenance bridge

Add the exact standard-version link to CanonicalReportVersion as nullable during compatibility transition. Preserve its existing nullable TemplateVersion link for historical rows; enforce exact standard/template pairing for all new writes after cutover.

Extend CanonicalFactProvenance (or a normalized child relation if one-row cardinality cannot represent the full chain) to reference exact Rule revision and the resolved consumer node, Header slot/path, RowAxisPath and controlled input role.

Classify existing rows:
- missing/ambiguous standard or template identity → `LEGACY_UNMAPPED`;
- provenance lacking exact semantic Rule/structural lineage → `LEGACY_UNMAPPED`;
- legacy DimensionSet members without controlled catalog identity → remain legacy/unmapped.

Do not generate fake rules, approvals, dimensions, header paths, row axes, or provenance links. Do not rewrite existing fact IDs, report-version IDs, dimension-set IDs, or source evidence.

**Acceptance gate:** new canonical writes cannot omit exact approved standard/template and active Rule lineage; legacy rows remain readable and explicitly unmapped; Fact scenario inherits ReportVersion authority and the legacy Fact scenario mirror cannot disagree; revocation does not mutate historical records.

### Phase 6 — Resolver/Admission/Writer cutover

Implement only after the preceding schema phases have been separately reviewed and authorized.

- Resolver returns only exact ACTIVE Rule revisions for the selected standard/template/structural inputs.
- Admission validates required dimensions, cardinality, temporal output and MeasurementPolicy.
- Writer persists the complete canonical ownership chain atomically; any failed reference or output rolls back the entire fact/provenance admission.
- Existing ingestion must remain on its current approved path until the new path is fully accepted.
- New-write cutover is explicit and versioned; no silent mixed semantics.
- Keep historical read compatibility for LEGACY_UNMAPPED rows.

**Acceptance gate:** end-to-end tests prove valid new writes, rejected incomplete/ambiguous writes, atomic rollback, exact provenance lineage, legacy read compatibility and scenario consistency.

### Phase 7 — Optional constraint tightening and later cleanup

Only after a measured preflight proves every retained row satisfies the target:
- consider making standard/template links NOT NULL for a clearly delimited new-write table or partition, if SQLite table semantics permit without excluding legitimate legacy rows;
- otherwise retain nullable historical compatibility with guards that require complete identity for new rows;
- consider removing the transitional LayoutNode version column only in a separate migration after all callers and trigger SQL no longer depend on it;
- consider legacy table retirement only after a separate impact audit and explicit decision.

No cleanup is required for V1 cutover. Avoid coupling optional retirement to the initial semantic-mapping rollout.

## 5. SQLite implementation ordering and transaction rules

1. Enable and verify `PRAGMA foreign_keys=ON` on every connection before transaction work; do not assume a prior connection's setting carries over.
2. Create parent tables and candidate UNIQUE indexes before child composite FKs.
3. For cyclic or deferred ownership, prefer an acyclic schema; where unavoidable, document exact deferred-FK behavior and verify it against the supported SQLite runtime.
4. Create tables/indexes first, copy/rebuild data, validate row counts and all constraints, then create/replace triggers in dependency order. Do not leave a window where writes can bypass both old and new guards.
5. Run `PRAGMA foreign_key_check` and `PRAGMA integrity_check` in the migration validation transaction/connection before recording success.
6. A migration version row is inserted only after schema and data validation succeeds. A failed phase must roll back as one unit; if SQLite DDL transaction behavior prevents full rollback for a specific operation, that limitation must be proven and the migration split into restart-safe idempotent steps before implementation.
7. Triggers enforce cross-row invariants that CHECK/FK cannot express, but application Resolver/Admission remains the primary completeness boundary. Triggers must be deterministic and must not depend on optional SQLite extensions.
8. Preserve old trigger behavior until its replacement is installed and validated; avoid trigger drop/recreate gaps.

## 6. Backfill and classification policy

| Existing data | V1 treatment | Prohibited action |
|---|---|---|
| TemplateLayoutNode version scope | Verify equality with Worksheet; retain constrained compatibility column | Treat duplicated value as independent authority |
| Existing range roles | Preserve HEADER/BODY/FOOTER/EXCLUSION/TITLE_SEARCH; classify extension roles as structural | Delete or rewrite EXCLUSION/TITLE_SEARCH |
| Existing FinancialMetric rows | Preserve IDs/codes; classify scope/lifecycle explicitly | Re-key, duplicate, or silently reinterpret |
| CanonicalDimensionMember strings | Preserve as legacy evidence pending owner review | Auto-create Dimension/DimensionValue |
| CanonicalReportVersion missing exact standard/template | LEGACY_UNMAPPED | Invent standard/template assignment |
| CanonicalFactProvenance missing semantic lineage | LEGACY_UNMAPPED | Fabricate Rule, HeaderPath, RowAxisPath or approval |
| Legacy MappingRule/MappingDecision/Normalized facts | Leave separate and unchanged | Rebrand as SemanticMappingRule or merge implicitly |

Classification must be deterministic, auditable, repeatable, and non-destructive. A classification update must not be represented as a semantic approval.

## 7. Rollback, downgrade and recovery

- The migration chain is forward-only. Do not promise automatic downgrade for a phase that adds semantic data or changes table shape.
- Before execution, require a backup whose restore has been verified on a separate copy.
- On failure, stop at the failed phase; do not manually delete migration rows or patch schema objects to force the runner forward.
- If a migration is not safely reversible, recovery is backup restore to a verified point, followed by corrected forward migration on a restored copy.
- Preserve source DB and backup immutably during recovery; record hashes and migration lineage.
- Never run a rebuild against the only operational copy.
- Any rollback strategy involving SQLite table swap must specify how data, indexes, triggers, FK references and migration history are restored as one coherent state.

## 8. Acceptance test matrix for future implementation

The implementation PR must add focused tests for at least:

1. Migration lineage selection: clean install, recognized legacy-v9 recovery, unknown v9, mixed names, gaps and unexpected version all fail/route correctly.
2. Preflight: duplicate candidate keys, orphan rows, node/worksheet version mismatch and cross-worksheet parent references stop before writes.
3. Scoped keys: HeaderBinding, ColumnSlot and parent node cannot reference a different Worksheet.
4. HeaderPath: incomplete/non-contiguous levels, wrong owner, duplicate child inheritance and non-DATA Rule slot are rejected.
5. RowAxis: wrong consumer scope and duplicate observation binding are rejected; raw row number alone cannot establish identity.
6. Catalogs: DimensionValue cannot point to a different Dimension; duplicate scoped code is rejected; no ingestion auto-seed occurs.
7. Metric requirements: REQUIRED dimension missing, OPTIONAL dimension absent, and cardinality violations behave exactly as specified.
8. MeasurementPolicy: monetary/non-monetary scale mismatch, currency inference and mutation after approval are rejected.
9. Rule lifecycle: only ACTIVE resolves; approved Rule/output mutation fails; revocation blocks future use while historical facts remain unchanged.
10. Canonical bridge: new ReportVersion requires exact standard/template; legacy unmapped versions remain readable; new Fact/Provenance requires exact Rule and structural lineage.
11. Scenario: Fact scenario mirror cannot disagree with ReportVersion authority.
12. Atomicity: failure while writing any semantic output or provenance row leaves no partial Fact.
13. SQLite guards: direct SQL writes cannot bypass scoped FK, immutability, or lifecycle guards.
14. Integrity: `foreign_key_check` is empty and `integrity_check` returns `ok` after every migration phase on representative copies.

No test command is included as executed evidence; this is the future acceptance specification.

## 9. Go/no-go gates

A phase may proceed only when:
- prior phase acceptance is signed off;
- the exact migration lineage is recognized;
- preflight has no unresolved stop condition;
- backup/restore proof exists;
- ORM/DDL diff matches the approved logical contract;
- old and new trigger behavior is continuously covered;
- the migration is atomic or restart-safe by design;
- a test database copy passes the phase's acceptance suite.

Any mismatch pauses the rollout. No automatic inference, silent data repair, forced migration-history update, or production cutover is permitted.

## 10. Explicit non-actions and next step

- No ORM model changed.
- No migration or trigger code created, edited, or executed.
- No database was opened or modified.
- No catalog, seed, approval, mapping rule, or backfill was created.
- No tests or application commands were run.
- Stage 7 was not touched.

**Next Database step:** conduct a design-only review of DB-DES-024 for completeness against the actual current ORM/migration definitions, focusing on exact table names, lineage numbering, trigger dependencies and SQLite rebuild feasibility. Only after that review should a separately authorized implementation plan be considered.

## 11. Current-lineage reconciliation — 2026-12-16

The original §2 baseline was accurate when written but is now stale. The current `src/migrations/runner.py` has advanced:

- Clean-install lineage terminal: v19 `nullable_check_integrity_guards`; next physical version is v20.
- Historical-v9 recovery terminal: v20 `nullable_check_integrity_guards_after_legacy_v9`; next physical version is v21.

Therefore the first new logical semantic-mapping migration must be mapped to clean v20 and historical-v9 v21, not clean v18 / historical-v9 v19 as stated in the original §2. Preserve all prior version/name pairs exactly. This does not authorize implementation or execution.

The current source runner also remains short of the proposed Phase-0 guarantees: it does not validate the full recorded history as an exact contiguous prefix and records the migration ledger row in a transaction separate from `migration.apply(engine)`. These must be resolved in the implementation before any migration run.

See `DB_DES_027_CURRENT_SCHEMA_AND_TRIGGER_SOURCE_AUDIT.md` for the complete current lineages, trigger families, ORM inventory and source-level gap analysis. This addendum supersedes only stale version-allocation facts; all safety boundaries and no-operational-DB rules remain unchanged.



## Absorbed source reports — migration readiness and BANK sample reviews

The complete reports below are consolidated verbatim. The BANK sample reviews document observed source layouts and mapping candidates, not owner approval of a final semantic catalog. The second monthly sample review is the more complete follow-up for overlapping observations; the initial and quarterly reviews are retained as distinct provenance.


---

### Absorbed: DB_DES_025_MIGRATION_PLAN_IMPLEMENTATION_READINESS_RECONCILIATION.md

# DB-DES-025 — DB-DES-024 Implementation-Readiness Reconciliation

**Date:** 2026-12-09  
**Status:** Design review only. No ORM, migration, trigger, runtime, test, seed, approval, or database changes.  
**Reviewed against:** current `src/migrations/runner.py`, `src/models/template_catalog.py`, `src/models/canonical.py`, `src/models/normalized.py`, `src/models/normalized_provenance.py`, `src/models/report.py`, and DB-DES-020 through DB-DES-024.

## 1. Executive result

DB-DES-024 is directionally sound but is **not yet implementation-ready**. This review found five concrete clarifications that must be incorporated before an ORM/migration implementation plan can be treated as executable:

1. The migration runner's lineage validation is weaker than the exact-sequence validation claimed by DB-DES-024.
2. The two migration lineages have different version numbers for the same later schema steps; the new migration-number allocation needs an explicit dual-lineage mapping.
3. SQLite migration DDL and the `schema_migrations` history insert are not currently one transaction in the runner.
4. The existing template schema already has some composite keys and same-worksheet constraints, while the proposed new `worksheet_id` scoping requires table rebuilds and trigger dependency handling.
5. Scenario authority and legacy provenance cardinality need more precise bridging than the current plan states.

No code was changed and no commands/tests/migrations were executed.

## 2. Exact repository facts

### 2.1 Migration lineages

Current `src/migrations/runner.py` defines:
- clean-install sequence 1–17, ending in `shared_bank_template_scope`;
- legacy-v9 recovery sequence 10–18, ending in `shared_bank_template_scope_after_legacy_v9`;
- migration 9 has two accepted meanings: `canonical_jalali_excel_writer` and `codal_excel_source_metadata`.

The runner checks the migration-9 name and checks recorded names for versions >=10 against the selected lineage. It does **not** currently compare the entire ordered (version,name) history to an exact expected sequence, nor does it explicitly reject every possible gap below the maximum version. It derives current version using MAX(version). A database with an incomplete earlier sequence can therefore require additional validation beyond the current runner behavior.

DB-DES-024's Phase 0 requirement to validate the exact ordered sequence is a desired stronger preflight, not a description of existing runner enforcement.

**Required correction:** before new migrations are authored, specify and test a lineage validator that checks every recorded version/name pair, expected continuity, baseline special cases (including `legacy_baseline`), and the selected v9 branch. It must reject missing versions, duplicate/impossible histories, unexpected rows, mixed names and future versions before any schema write. Do not silently alter existing runner history.

### 2.2 Migration numbering and transaction boundary

The clean path ends at 17; the legacy-v9 path ends at 18. The next migration cannot be assigned a single shared version number without branch-specific semantics or a deliberate migration-lineage unification design.

The runner calls `migration.apply(engine)` and only afterward inserts that migration's row using a separate `engine.begin()`. The apply function's transaction has already completed before the history row is written. A process interruption between those operations can leave schema changes applied without the corresponding migration row. Some current migration functions are designed to be idempotent or use explicit transactions, but that does not make the schema change and history insert atomic as a pair.

**Required correction:** DB-DES-024 must not imply that the current runner atomically commits each migration and its history row. Before implementation, choose one of:
- a runner redesign that executes schema work and history insertion in a single verified transaction where SQLite and the migration's DDL permit it; or
- a documented restart-safe migration protocol with explicit preflight/reconciliation for the schema-applied/history-missing state.

Do not solve this by manually inserting migration rows after failure. Migration numbering must be defined separately for both accepted lineages or by a reviewed common continuation strategy.

### 2.3 Template catalog keys already present

Current `src/models/template_catalog.py` already defines:
- `TemplateWorksheet`: `UNIQUE(worksheet_id, template_version_id)`, plus unique version/ordinal and version/name.
- `TemplateLayoutNode`: composite FK `(worksheet_id, template_version_id)` to Worksheet; composite same-worksheet parent FK; `UNIQUE(node_id, worksheet_id)`.
- `TemplateHeaderBinding`: node_id PK and single-column FKs for node/source node; no worksheet_id.
- `TemplateColumnSlot`: node_id FK and node-scoped unique keys; no worksheet_id.
- `TemplateHeaderCell`, `TemplateNodeRange`, and `TemplateExtractionSpan`: node-scoped child relations.

Therefore, Phase 1 must distinguish existing constraints from missing constraints. It must not re-add existing candidate keys or parent-scope FKs as though absent.

Adding `worksheet_id` to HeaderBinding and ColumnSlot is not an ordinary nullable-column ALTER: the target composite keys require a backfill from the referenced node and a SQLite table rebuild (or an equivalent normalized scoped relation). The same decision must be made explicitly for HeaderCell, NodeRange and ExtractionSpan if the eventual contract requires worksheet-scoped FKs on those children; DB-DES-024 currently does not settle this consistently.

### 2.4 Existing template triggers are part of the schema contract

Migration 13 creates guards for:
- node parent/same-version and bounds;
- OWN/INHERIT binding rules;
- prohibition of local HEADER ranges/slots on INHERIT nodes;
- draft-only mutation across worksheet/node/range/binding/header-cell/slot/extraction-span;
- template version lifecycle and approval.

Migration 14 rebuilds selected guards and adds parent-bounds, span overlap, BODY containment and slot-resolution checks.

Migration 15 adds cross-node extraction-span overlap and mutation guards for BODY ranges, slots and HeaderBinding.

Migration 17 rebuilds `company_table_template` with foreign keys temporarily disabled, drops/recreates triggers that reference the root table, checks newly introduced FK violations against the prior violation set, then restores the connection's original foreign-key setting.

**Required correction:** any Phase 1 rebuild must inventory and preserve the complete trigger set from migrations 13–17, including trigger SQL that references affected tables/columns. The migration must specify replacement trigger creation order and prove there is no committed state where neither old nor new guards protect writes. Trigger names alone are insufficient; capture SQL definitions and dependent table/column references. The transitional `template_layout_node.template_version_id` is used directly by existing triggers, so it cannot be dropped until all such trigger SQL and callers are replaced.

### 2.5 Canonical scenario authority is not yet represented as a concrete field

Current `CanonicalReportVersion` has `scenario_approval_ref`, but no explicit scenario code/value column and no `standard_version_id`. Current `CanonicalFinancialFact` has `scenario` with ACTUAL/FORECAST/PLAN values. DB-DES-019 selected the design that scenario is an approved attribute of ReportVersion and Fact.scenario is only a compatibility mirror.

The current model therefore does not yet contain the authoritative scenario value that the design decision describes; an approval reference alone does not state the normalized scenario value unless a separately specified, immutable approval payload contract supplies it.

**Required correction:** before Phase 5, specify the authoritative ReportVersion scenario representation (e.g. controlled scenario code plus approval reference, or an exact immutable approval-payload contract), its FK/validation, and how historical rows with no recoverable scenario value are classified. Define how new Facts are checked against it and how the old Fact.scenario mirror is handled. Do not infer scenario from approval_ref text.

### 2.6 Provenance cardinality

Current `CanonicalFactProvenance` has a unique FK on `fact_id`, so it permits exactly one provenance row per canonical fact. DB-DES-024 allows either extending this row or using a normalized child relation if one-row cardinality cannot represent the full semantic chain.

**Required correction:** settle the V1 cardinality before DDL design. If one Fact can have multiple contributing source cells, multiple source spans, or more than one semantic structural reference, introduce a child collection (for example FactProvenanceInput/FactSemanticLineage) with explicit ordering/role and immutable references. Keep the current one-row source identity fields as report-level provenance if they remain useful. Do not overload the single row with a JSON list of IDs that should have relational FKs.

## 3. Corrections required in DB-DES-024

The following statements need to be read as conditional rather than established implementation facts:

| DB-DES-024 area | Reconciliation |
|---|---|
| §2 exact lineage validation | Stronger future requirement; current runner only checks v9 branch and post-v9 names. |
| §2 new migration after latest lineage | Must define separate numbering/continuation for clean 17 and legacy 18. |
| §5 atomic migration/history recording | Not true of current runner; schema apply and history insert are separate transactions. |
| §4 Phase 1 candidate keys | Worksheet and LayoutNode composite keys already exist. Add only missing child scope keys. |
| §4 Phase 1 child scope | Decide whether HeaderCell, NodeRange and ExtractionSpan also need explicit worksheet scope. |
| §4 Phase 1/§5 trigger handling | Must preserve/rebuild all migration 13–17 guards and inspect trigger SQL dependencies. |
| §4 Phase 5 scenario | Add an explicit ReportVersion-level authoritative scenario representation or contract. |
| §4 Phase 5 provenance | Decide one-to-many semantic lineage cardinality before table design. |

## 4. SQLite rebuild feasibility and constraints

The repository demonstrates two relevant patterns:
- `_sqlite_rebuild_rate_type_check` rebuilds selected FX tables, but explicitly refuses if another table references the target table and recreates captured index/trigger SQL.
- `_apply_shared_bank_template_scope` rebuilds the template root with `PRAGMA foreign_keys=OFF`, an explicit `BEGIN IMMEDIATE`, trigger removal/recreation, and a before/after FK violation comparison.

These patterns show that SQLite rebuilds are feasible in this repository, but they are specialized procedures—not a generic safe rebuild utility. The second pattern also illustrates why FK violations must be compared rather than simply requiring a globally empty result when legacy databases may already contain unrelated violations.

For each future rebuild, specify:
1. affected parent/child tables and inbound FKs;
2. all indexes, triggers and views referencing the target;
3. whether foreign_keys must be toggled before the transaction begins;
4. exact create/copy/swap order and reserved temporary names;
5. preservation of PKs, AUTOINCREMENT behavior, defaults, CHECKs, collations and FK actions;
6. before/after FK violation comparison and the policy for pre-existing violations;
7. row-count and key-set equality checks;
8. recreation of every index/trigger/view and post-rebuild schema comparison;
9. transaction failure and restart behavior, including migration-history insertion.

Do not assume `PRAGMA foreign_keys=OFF` can be changed after a transaction has started. The connection-level setting must be configured and verified before BEGIN. Do not use `writable_schema`.

## 5. Updated go/no-go gates

Before any implementation authorization, produce a revised DB-DES-024 or a DB-DES-026 addendum that:
- defines exact dual-lineage continuation and full-history validation;
- resolves schema/history transaction recovery;
- enumerates existing versus missing composite keys accurately;
- identifies every affected child table and every dependent trigger;
- specifies ReportVersion scenario authority;
- settles provenance cardinality;
- gives a per-table SQLite rebuild matrix.

Only then can ORM/migration implementation be estimated. A future implementation still requires separate explicit authorization.

## 6. Explicit non-actions

- No ORM or Python source changed.
- No migration, DDL, trigger, schema, or operational database changed.
- No migration/test/application command was run.
- No tests were executed.
- No data, catalog, seed, approval, semantic rule, or backfill was created.
- Stage 7 was not touched.

**Next step:** resolve the six readiness items above in a focused design addendum. Keep implementation blocked until the addendum and per-table rebuild matrix are reviewed.


---

### Absorbed: DB_DES_026_SEMANTIC_MAPPING_MIGRATION_READINESS_ADDENDUM.md

# DB-DES-026 — Semantic Mapping Migration Readiness Addendum

**Date:** 2026-12-09  
**Status:** Design-only addendum; implementation remains blocked and requires separate explicit authorization.  
**Supersedes:** No prior decision is silently superseded. This addendum resolves the open design questions identified by DB-DES-025 and refines DB-DES-024.  
**Reviewed basis:** DB-DES-019 through DB-DES-025; current `src/migrations/runner.py`; current `src/models/template_catalog.py`, `src/models/canonical.py`, and `src/models/normalized_provenance.py`.

## 1. Decision summary

This addendum selects the following V1 design directions:

1. **Preserve both migration histories; allocate new physical versions per lineage.** Do not renumber or rewrite existing `schema_migrations` rows. Keep a canonical logical migration identity in the migration registry/documentation, while the existing integer `version` remains lineage-specific.
2. **Make schema DDL and migration-history recording one transaction wherever the migration is transaction-compatible.** Refactor the future migration contract to operate on a caller-owned Connection. For SQLite operations requiring connection PRAGMAs before the transaction, configure and verify those settings first, then perform the transactional DDL/data copy and history insert together. Do not silently retry or patch history when the schema/history state diverges.
3. **Rebuild only the tables that need new persisted worksheet scope or composite relationships.** Worksheet and LayoutNode already have the required core candidate keys and same-worksheet constraints. HeaderBinding and ColumnSlot are the confirmed Phase-1 rebuild candidates. Do not add redundant worksheet_id to HeaderCell, NodeRange, or ExtractionSpan in V1; their owning LayoutNode already carries worksheet/version scope.
4. **Treat migrations 13–17 triggers as schema dependencies, not disposable migration details.** Capture their full SQL, dependency columns/tables, and ordering before any rebuild; recreate the complete effective guard set before commit.
5. **Add an explicit controlled `scenario_code` at ReportVersion grain**, alongside `scenario_approval_ref`. Do not derive scenario from approval text. Keep Fact.scenario as a compatibility mirror and validate it against the ReportVersion value for all new writes.
6. **Keep the existing one-row-per-Fact provenance record as the provenance root and add a normalized one-to-many input/lineage child relation.** Never encode relational identities as JSON arrays.

These choices settle design direction only. They do not authorize ORM changes, migration implementation, trigger changes, data backfill, or operational database access.

## 2. Migration lineage and version allocation

### 2.1 Immutable historical lineages

The two currently accepted histories remain distinct:

| Lineage | Existing terminal state | First new physical version | Rule |
|---|---:|---:|---|
| Clean-install lineage | 17 — `shared_bank_template_scope` | 18 | Continue from 17; never insert a synthetic historical v18. |
| Legacy-v9 recovery lineage | 18 — `shared_bank_template_scope_after_legacy_v9` | 19 | Continue from 18; preserve its branch-specific v9 meaning. |

The first new logical migration step may therefore have different physical versions in the two histories. Its stable logical identity must be independent of the integer version, for example `DBSEM_V1_PHASE0_LINEAGE_VALIDATION`. Registry entries must explicitly map each accepted lineage to its physical version and exact migration name. Do not assume that equal integer versions mean equal schema history.

For every subsequent logical phase, allocate the next physical version within each lineage. A migration that has already converged the schema must still preserve the lineage identity in history; convergence is not permission to rewrite old rows or collapse the histories implicitly.

### 2.2 Exact lineage validation

Before any migration writes, the runner must validate the complete ordered history, not only MAX(version) or names at/after v10. The validator must check:

- exact expected `(version, name)` pairs for the selected lineage;
- no missing version, duplicate, unexpected, mixed-branch, or future row;
- the recognized baseline form, including `legacy_baseline` where applicable;
- exactly one permitted v9 identity for the selected branch;
- no ambiguous state that could match more than one lineage.

The lineage decision must be made from the complete recorded history and corroborated by a read-only schema inventory. If history and physical schema disagree, stop before applying any migration. Do not infer lineage from the current maximum version alone.

### 2.3 Registry contract

The future registry should represent at least:

- `logical_migration_id` — stable semantic identity shared across branches;
- `lineage_id` — explicit clean-install or legacy-v9 lineage;
- `physical_version` — integer stored in the current history table;
- `physical_name` — exact name stored in `schema_migrations`;
- `predecessor` and expected predecessor schema fingerprint;
- expected post-migration schema/object fingerprint;
- whether the migration is transaction-compatible or requires a documented special protocol.

A separate migration-registry table is not automatically required for V1. A code-defined immutable registry can supply the mapping, while the existing `schema_migrations` table remains the persisted history. Any future persisted lineage marker requires its own design and migration.

## 3. Crash recovery and transaction boundary

### 3.1 Preferred protocol

The current runner applies a migration and writes its history row in separate transactions. The future contract should instead be:

1. Open one dedicated SQLite Connection.
2. Perform read-only preflight and validate the exact predecessor history/schema.
3. Apply connection-level PRAGMAs before beginning a transaction when required; read them back and verify the requested state.
4. Begin the migration transaction.
5. Execute schema changes, data copy/backfill, index/trigger recreation, and postcondition checks using that same Connection.
6. Insert the exact `schema_migrations` row using that same Connection.
7. Commit once. On any failure, roll back both schema changes and history insertion.
8. Reopen/read the database and verify the exact post-migration schema and history.

The migration callable must accept a caller-owned Connection (or an equivalent transaction context); it must not open nested Engine transactions that commit independently. SQLite DDL transactional behavior must be verified for each operation actually used. No claim of atomicity is permitted merely because a migration function contains a `with engine.begin()` block.

### 3.2 PRAGMA-sensitive rebuilds

For a rebuild requiring `PRAGMA foreign_keys=OFF`, change and verify that setting on the dedicated connection **before** the transaction begins. Then run the rebuild and history insert in the same transaction if the concrete SQLite operation permits it. Restore the connection's original setting after commit/rollback and verify it.

If a particular operation cannot be included in the same transaction, it must be explicitly classified as non-atomic and use a separately designed durable recovery protocol. Do not generalize the atomic protocol to an operation whose SQLite semantics have not been proven.

### 3.3 Schema-applied/history-missing state

This state is a hard stop, not an invitation to rerun blindly.

The recovery procedure must:
- identify the exact intended logical migration and lineage from the complete prior history;
- compare the observed schema to the migration's exact postcondition inventory, including table SQL, columns, constraints, indexes, triggers and relevant data invariants;
- distinguish fully applied, partially applied, and unrelated/manual schema drift;
- refuse automatic history insertion if any expected object or data invariant is absent or ambiguous;
- permit recovery only through a separately reviewed, deterministic reconciliation operation with an auditable record and explicit pre/post checks.

Do not manually insert a `schema_migrations` row, silently mark a migration applied, or rerun a destructive rebuild against an unknown partial state. A partial state must either be safely repaired by a migration-specific recovery routine or remain blocked for explicit intervention.

## 4. Template catalog: authoritative scope and per-table rebuild matrix

### 4.1 Existing constraints retained

The current ORM already defines:
- `TemplateWorksheet`: unique `(worksheet_id, template_version_id)`, plus version-scoped ordinal/name uniqueness.
- `TemplateLayoutNode`: composite FK `(worksheet_id, template_version_id)` to Worksheet; same-worksheet parent FK; unique `(node_id, worksheet_id)`.
- `TemplateHeaderBinding`: `node_id` primary key, but no persisted `worksheet_id`; source-node scope is not fully represented by a worksheet-scoped composite FK.
- `TemplateColumnSlot`: node reference and node-scoped uniqueness, but no persisted `worksheet_id`.
- `TemplateHeaderCell`, `TemplateNodeRange`, and `TemplateExtractionSpan`: children of a scoped LayoutNode.

Do not recreate existing Worksheet/LayoutNode candidate keys or claim they are missing. Keep `TemplateLayoutNode.template_version_id` as a transitional compatibility scope while existing migration 13–17 triggers and callers depend on it. Worksheet remains the semantic owner; physical removal of the compatibility column is deferred.

### 4.2 Table-by-table matrix

| Table | V1 change | SQLite rebuild? | Backfill / integrity rule |
|---|---|---|---|
| `company_table_template_version` | No Phase-1 scope change. Preserve current identity and lifecycle constraints. | No, unless a later approved semantic FK requires a specific table rebuild. | No data rewrite. |
| `template_worksheet` | Retain existing `UNIQUE(worksheet_id, template_version_id)` and version-scoped keys. | No. | Validate every worksheet references exactly one existing TemplateVersion. |
| `template_layout_node` | Retain existing composite Worksheet FK, same-worksheet parent FK and `UNIQUE(node_id, worksheet_id)`; keep `template_version_id` as transitional compatibility scope. | No for this addendum. | Preflight that node.template_version_id equals its Worksheet.template_version_id; mismatch blocks migration. |
| `template_header_binding` | Add `worksheet_id`; enforce composite FK `(worksheet_id,node_id)` to LayoutNode and, for non-NULL source, `(worksheet_id,source_node_id)` to LayoutNode. Preserve one binding per node. | **Yes**, if using the selected materialized worksheet scope. | Backfill worksheet_id by joining node_id to LayoutNode. Reject orphan, missing, or source-node cross-worksheet rows; do not guess. |
| `template_column_slot` | Add `worksheet_id`; enforce composite FK `(worksheet_id,node_id)` to LayoutNode. Preserve current slot identity and node-scoped uniqueness. | **Yes**, if using the selected materialized worksheet scope. | Backfill from LayoutNode; reject orphan nodes and duplicate scoped keys before copy. |
| `template_header_cell` | No redundant worksheet_id. Retain node ownership; resolve version/worksheet through LayoutNode. | No. | Validate every row's node exists. Add a composite FK only if a later requirement cannot be proven through the node FK. |
| `template_node_range` | No redundant worksheet_id. Preserve HEADER/BODY/FOOTER plus legacy EXCLUSION/TITLE_SEARCH semantics. | No. | Validate node ownership and preserve every existing range role/value. |
| `template_extraction_span` | No redundant worksheet_id. Keep span attached to the actual extraction node; do not transfer it through header inheritance. | No. | Validate node ownership, overlap rules, and all current span rows. |
| `canonical_report_versions` | Add controlled `scenario_code`; later add/complete standard-version identity as a separate Phase-5 scope. | Prefer additive nullable column plus FK/check if SQLite supports the exact constraint safely; otherwise rebuild. | Existing rows with no provable scenario become LEGACY_UNMAPPED; never infer from approval_ref. |
| `canonical_financial_facts` | Keep `scenario` as compatibility mirror. Add no duplicate authority. | No for scenario alone. | New writes require exact equality to parent ReportVersion.scenario_code. Historical mismatches remain classified, not silently rewritten. |
| `canonical_fact_provenance` | Keep unique `fact_id` as one root provenance row per Fact. Do not convert this table to multi-row. | No. | Preserve existing source/report-level provenance values exactly. |
| New `canonical_fact_provenance_inputs` | Add one-to-many ordered source/semantic input collection. | New table; no rebuild of existing parent. | Each row references the provenance root and exact source/semantic objects; stable input role and ordinal; no JSON identity arrays. |

### 4.3 HeaderBinding and ColumnSlot rebuild contract

Before either rebuild, inventory:
- inbound and outbound foreign keys;
- all unique indexes and ordinary indexes;
- every trigger and view that references the target or its columns;
- the exact existing CREATE TABLE SQL and every column/default/check/collation/FK action;
- all rows and primary-key values.

For each table, use a reserved temporary name checked for collision; create the target definition with the new scope column and composite constraints; copy rows using a deterministic join to LayoutNode; compare row counts and full primary-key sets; compare all preserved values; validate no missing/duplicate worksheet scope; atomically swap; recreate indexes and complete trigger definitions; then compare the post-rebuild schema and foreign-key violations against the captured pre-state. Preserve AUTOINCREMENT semantics if present. Never use `writable_schema`.

A pre-existing FK violation must not be silently accepted or newly introduced. Compare exact violations before/after and block any new violation. For affected references, require an explicit repair decision rather than broad cleanup.

## 5. Trigger dependency and replacement matrix

The effective guard set created or changed by migrations 13–17 is part of the schema contract.

| Migration group | Guard family to inventory and preserve | Rebuild implication |
|---|---|---|
| 13 | Node parent/same-version and bounds; OWN/INHERIT binding rules; prohibition of local HEADER ranges/slots on INHERIT; draft-only mutation guards across worksheet/node/range/binding/header-cell/slot/span; template lifecycle and approval. | Capture complete trigger SQL and all referenced columns before touching HeaderBinding/ColumnSlot. |
| 14 | Rebuilt/extended parent-bounds and binding guards; span overlap; BODY containment; slot-resolution checks. | Recreate the final post-v14 definitions, not stale v13 versions. |
| 15 | Cross-node extraction-span overlap and mutation guards for BODY ranges, slots and HeaderBinding. | Preserve cross-node lookup semantics and ensure new worksheet scope is used consistently. |
| 16 | Treat every trigger introduced or replaced by the actual migration-16 source as a separate inventory item; DB-DES-025 does not provide enough evidence to assert its exact trigger names or SQL. | Source-level SQL inventory is a mandatory preflight deliverable; do not infer from migration number. |
| 17 | Root `company_table_template` rebuild and dependent trigger drop/recreate protocol; before/after FK violation comparison. | Preserve its connection PRAGMA ordering and trigger replacement behavior; integrate with the new runner transaction contract only after verifying SQLite semantics. |

Before implementation, produce a machine-readable or tabulated trigger manifest with: trigger name, owning table, event/timing, full SQL hash and text location, referenced tables/columns, migration that last defined it, replacement definition, and creation order. Names alone are insufficient.

For the HeaderBinding/ColumnSlot rebuild, the migration must never commit a state in which neither the prior valid guard set nor the new equivalent guard set protects writes. If SQLite requires dropping triggers during the swap, do so inside the same transaction and recreate the complete effective definitions before commit. Validate the trigger inventory after reopen.

OWN/INHERIT acceptance remains:
- INHERIT source node equals parent node and both belong to the same Worksheet/TemplateVersion;
- INHERIT owns no local HEADER ranges or slots;
- OWN has its own valid header definition and complete HeaderPath bindings;
- ExtractionSpan remains on the actual node that owns extraction.

## 6. ReportVersion scenario authority

### 6.1 New authoritative representation

Add `scenario_code` to `CanonicalReportVersion`, constrained to the controlled V1 set currently supported by Facts: `ACTUAL`, `FORECAST`, `PLAN`. The field is the normalized authoritative scenario identity. Retain `scenario_approval_ref` as the approval evidence and validate that the approval kind/scope is valid for the ReportVersion's company/report/template/standard and scenario code.

Do not use the approval reference string, external_identity text, or JSON substring search as the scenario value. The approved payload/identity contract must bind the exact scenario code to the ReportVersion. If the existing approval representation cannot prove that binding, new ReportVersion creation must fail closed until the approval contract is extended.

### 6.2 Fact compatibility mirror

For every new Fact:
- Fact.scenario must equal its parent ReportVersion.scenario_code;
- a different scenario within the same ReportVersion is rejected;
- Fact.scenario remains only a compatibility mirror until a separately authorized cleanup;
- the Writer obtains the scenario from ReportVersion metadata/authority, not from independent per-Fact caller values.

A database trigger should guard direct SQL inserts/updates where feasible; Resolver/Admission/Writer must enforce the same invariant. The trigger must be installed only after the parent field and its allowed values exist.

### 6.3 Historical classification

- If a historical ReportVersion has a scenario approval reference but no separately recoverable, authoritative scenario code, classify it `LEGACY_UNMAPPED`.
- If historical Facts disagree with one another or with any recoverable ReportVersion scenario, classify the affected version/facts for explicit review; do not pick a majority value.
- Do not infer a value from approval_ref text, source filename, report type, or the default Fact value.
- Backfill only when an independent immutable approval payload or other authoritative source proves the exact code. Record the evidence and rule used.

## 7. Provenance cardinality and normalized child relation

### 7.1 Cardinality decision

A canonical Fact may be supported by more than one source observation or semantic input (for example, a value assembled from multiple cells/rows or a semantic output whose lineage includes more than one structural/source reference). Therefore one row in `canonical_fact_provenance` is insufficient as the complete source-to-semantic lineage collection.

Retain the existing one-to-one root:
- one `CanonicalFactProvenance` row per Fact;
- its current source identity, revision, artifact hash, worksheet, coordinate, extraction owner and approval references remain the root/report-level provenance fields;
- do not repurpose its unique fact_id or store lists of relational IDs in JSON.

Add a child relation, provisionally `canonical_fact_provenance_inputs`, with:
- `input_id` primary key;
- `provenance_id` FK to the root provenance row;
- `input_ordinal` positive integer;
- `input_role` controlled role (e.g. DIRECT, COMPONENT, TOTAL, SUBTOTAL, DISCLOSURE, SUPPORTING);
- exact source observation identity (artifact/revision/worksheet/cell or source-observation FK);
- exact TemplateVersion/Worksheet/Node/ExtractionSpan references as applicable;
- exact HeaderDefinition/HeaderPath/ColumnSlot/RowAxisPath references as applicable;
- exact SemanticMappingRule revision and output reference;
- immutable source value/token evidence needed to reproduce the input interpretation;
- unique `(provenance_id,input_ordinal)` and duplicate-input protection.

Use normalized FKs, not JSON arrays, for all relational identities. A field may retain raw source payload/evidence text where it is genuinely opaque source evidence, but not as a substitute for FKs.

### 7.2 Write and completeness boundary

Resolver/Admission builds the complete ordered input set before Writer persistence. Writer writes the root and all child inputs in one report transaction. Missing, duplicate, out-of-scope, or incomplete lineage rejects the entire ReportVersion write.

Because a child collection is naturally inserted after its parent, enforce minimum cardinality at the ReportVersion/fact sealing boundary (or equivalent finalization step), not with an insert-time trigger that would reject the valid intermediate state before children are inserted. Direct-SQL protections should prevent mutation/deletion after the version is sealed. Historical root rows with no child inputs are classified `LEGACY_UNMAPPED`; do not fabricate a one-cell child from the root's representative coordinate.

## 8. Migration acceptance and stop conditions

No implementation may begin until all of the following are available:

1. Exact full-history validator and explicit two-lineage migration registry.
2. Runner transaction design, including a verified policy for PRAGMA-sensitive migrations and schema-applied/history-missing recovery.
3. Actual SQL inventory for every trigger in migrations 13–17, including migration 16.
4. Final table DDL and rebuild scripts for HeaderBinding and ColumnSlot, with all inbound/outbound FKs and object dependencies.
5. Preflight report proving worksheet backfills are total and unambiguous.
6. Exact scenario approval payload/identity contract and legacy classification.
7. Final provenance-input schema, role vocabulary, source identity/FK strategy, and sealed-version completeness rule.
8. Adversarial tests for both migration lineages, interruption/restart, partial schema, FK violations, trigger preservation, scenario mismatch, multiple source inputs, and immutable historical lineage.

For every rebuild, acceptance includes exact row/key equality, preserved data/defaults/constraints/indexes/triggers, no new FK violations, restored PRAGMA state, and exact migration history after reopen.

## 9. Explicit non-actions and status

- This addendum changes no ORM, Python source, migration, trigger, DDL, runtime behavior, seed, approval, catalog, or database.
- No tests, scripts, application commands, migration commands, or operational database access were performed.
- DB-DES-024 remains the staged migration plan, refined by this addendum; no prior migration history is rewritten.
- Implementation remains blocked pending a separate explicit authorization.
- Task 033 remains 6/8 (75%); weighted Database progress remains 65%. This design work closes no operational Workbook acceptance criterion.
- Stage 7 remains outside this work and is assigned to the local agent.
- Next Database step: produce a final implementation-ready technical package from this addendum: exact trigger SQL manifest and source-level schema inventory, then estimate the minimal ORM/migration change set. Do not implement without separate authorization.


## 10. Current-source reconciliation — 2026-12-16

The original §2.1 terminal versions are superseded by the current migration runner:

| Lineage | Current terminal state | First new physical version |
|---|---|---:|
| Clean-install | 19 — `nullable_check_integrity_guards` | 20 |
| Historical-v9 recovery | 20 — `nullable_check_integrity_guards_after_legacy_v9` | 21 |

The stable logical migration identity must still be shared across the two lineages, with exact branch-specific physical version/name mappings. Do not renumber or rewrite any historical migration.

The original §8 trigger-inventory gate must also include the terminal nullable-integrity guard set now present in clean v19 / historical-v9 v20: twelve INSERT/UPDATE triggers covering six nullable-CHECK invariants. The forecast-output-removal migration immediately before it (clean v18 / historical-v9 v19) creates no triggers. The full current source-level trigger families and ORM inventory are recorded in `DB_DES_027_CURRENT_SCHEMA_AND_TRIGGER_SOURCE_AUDIT.md`.

A current source review confirms that the proposed full-history exact-prefix validator and same-transaction DDL/history recording are not yet implemented in `MigrationRunner.upgrade()`. These remain mandatory pre-execution work, not capabilities to assume. The current runner checks the v9 discriminator and present post-v9 names, but does not prove a contiguous full prefix; it applies the migration and records its ledger row separately.

This addendum updates the migration-number and trigger-inventory baseline only. It does not remove the separate implementation authorization gate, and it does not authorize any migration, operational DB access, ORM/code change, trigger edit, seed, approval, or backfill.


## 11. Phase-0 implementation update — exact history prefix validator (2026-12-16)

The full-history exact-prefix validation gate from §§2.2/8 has been implemented in source:

- `MigrationRunner.upgrade()` calls `_validate_migration_history_prefix()` before applying any migration.
- It rejects missing/gapped versions, branch-name mismatches, and a forged `legacy_baseline` marker without the corresponding pre-existing schema.
- The clean and historical-v9 paths are both checked against their exact expected names.

Implementation commits: runner `47d1399638eac78c749703ea6c57958a4f30a054` and `c70c39f93bc97e4f2d73c5f4f9c17ef9ef5d06dd`; regression-test source commits `dc1d75c95a7d9344155187ae478f10c483b1e039` and `96445c6e8446c8b8bc2c26ace34dcdbf410784ea`. Files were fetched again and exact-content verified. Tests have not been run.

This closes the exact-prefix source-code portion of Phase 0 only. The stable logical migration registry, caller-owned connection transaction (DDL + history row), exact full trigger SQL manifest, and remaining preflight items are still open. No migration or operational database was executed or accessed.


## 12. Transaction contract design — source audit (2026-12-16)

The owner reported the exact-prefix regression file at **4 passed in 2.53s**. This is owner-run evidence for that test file only.

A detailed per-migration connection/transaction audit and target contract are now documented in `DB_DES_029_MIGRATION_TRANSACTION_CONTRACT_AND_CONNECTION_AUDIT.md`. It confirms that simply wrapping the existing `migration.apply(engine)` in an outer transaction is unsafe: migration functions currently open independent Engine connections/transactions, bind metadata DDL to Engine, and one rebuild migration directly controls a raw SQLite connection and FK PRAGMA.

The required next refactor is a caller-owned SQLAlchemy Connection contract, with runner-owned commit/rollback and history insertion on that same physical connection. The shared BANK template rebuild requires a dedicated SQLite protocol because `PRAGMA foreign_keys` must be changed outside a transaction; the migration and its history row must still be committed together before restoring the original PRAGMA. Post-commit cleanup failure must be treated as an ambiguous/committed state, never as a successful rollback or safe blind retry.

This is a design/audit deliverable only. Connection-based migration execution, atomic DDL/history recording, logical migration registry, and their adversarial tests remain NOT IMPLEMENTED. No migration or operational database was executed or accessed.

## 13. First connection-transaction implementation slice (2026-12-16)

Clean-lineage physical migrations 1–8 have been converted to connection-native callbacks. The runner now executes each of these callbacks and its exact ledger insert on one checked-out SQLAlchemy Connection and commits once; SQLite uses `BEGIN IMMEDIATE` to make DDL rollbackable under the sqlite3 transaction mode in use.

Regression tests were added for (a) DDL rollback after an injected failure and (b) successful DDL plus ledger commit on the same physical DBAPI connection. Source commits: runner `723416009e66fab9c23081d41b1eb7fe27772fac`; test file `a287b554698331e8e5353831b9a1988f1327b2b5`.

This is only the first slice. Clean migrations 9–19 and Historical-v9 migrations 10–20 remain on the legacy Engine callback path and are not yet atomic with their history rows. The transaction contract is therefore PARTIAL / NOT CLOSED. No tests have yet been reported for this new slice, and no operational database or migration was accessed/executed.



---

### Absorbed: DB-STD-002_BANK_MONTHLY_SAMPLE_REVIEW.md

# DB-STD-002-BANK — بررسی نمونه واقعی گزارش فعالیت ماهانه

> **جایگاه سند:** این فایل بررسی اولیهٔ نمونهٔ `excel/saman.xlsx` است. بررسی تکمیلی و تفصیلی همان Workbook در [DB-STD-002_BANK_MONTHLY_SAMPLE_REVIEW_2.md](DB-STD-002_BANK_MONTHLY_SAMPLE_REVIEW_2.md) ثبت شده است؛ در موضوعات مشترک، گزارش دوم نتیجهٔ تکمیلی و مرجع جدیدتر است. این گزارش اولیه برای حفظ منشأ بررسی و یافته‌های مرحلهٔ اول نگهداری می‌شود و نباید به‌عنوان نسخهٔ نهایی مستقل تلقی شود.

**نوع کار:** گزارش ممیزی؛ بدون تغییر فایل Excel، کد، پایگاه داده، Schema یا Migration.  
**وضعیت Task: PARTIAL**  
**محدوده:** فقط `excel/saman.xlsx` بررسی شد. تستی اجرا نشد.

## ۱. مشخصات فایل و Sheetهای بررسی‌شده

| مشخصه | نتیجه |
|---|---|
| مسیر فایل | `excel/saman.xlsx` |
| اندازه فایل | 18,033 بایت |
| ویژگی عنوان فایل | عنوان ثبت‌شده ندارد |
| Sheet | `Recovered_Sheet1`؛ تنها Sheet فایل و قابل مشاهده |
| محدوده استفاده‌شده | A1:L119، 119 ردیف × 12 ستون |
| سلول‌های ادغام‌شده | A16:F16، A61:F61، A98:A99، B98:F98، G98:H98 |
| سطر/ستون/Sheet مخفی | مشاهده نشد |
| جدول ساخت‌یافته Excel | وجود ندارد؛ جدول‌ها به شکل سلول‌های معمولی‌اند |
| فرمول | مشاهده نشد |

در A3 عنوان `گزارش فعالیت ماهانه` درج شده است. دوره جاری در سربرگ‌های متعدد تا پایان ۱۴۰۵/۰۷/۳۰ است؛ بعضی جدول‌ها مقدار ماهانه مهر و بعضی مانده/جریان تا پایان ماه را دارند. شرکت گزارش‌دهنده از متن همین Workbook به‌طور قطعی قابل تعیین نیست.

## ۲. ساختار کلی گزارش و جدول‌های مستقل

| محدوده | عنوان/سرفصل دقیق | محتوای جدول |
|---|---|---|
| A8:F16 | `درآمدهای عملیاتی محقق شده` | درآمد تجمعی تا ۱۴۰۵/۰۶/۳۱، اصلاح، رقم اصلاح‌شده، درآمد یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰ و جمع تجمعی تا پایان ۱۴۰۵/۰۷/۳۰. یادداشت A16 تصریح می‌کند که همه اقلام درآمد عملیاتی صورت سود و زیان در این جدول نیامده‌اند. |
| A17:L33 | `وضعیت تسهیلات اعطایی` | مانده ابتدای ماه، اصلاح، مانده اصلاح‌شده، تسهیلات اعطایی/وصولی طی دوره، مانده پایان دوره و درآمد تسهیلات در دوره‌های YTD و یک‌ماهه، به تفکیک نوع تسهیلات. |
| A34:F41 | `سپرده گذاری ها` | مانده سپرده‌گذاری نزد بانک‌ها در ۱۴۰۵/۰۶/۳۱، اصلاح، خالص تغییر یک‌ماهه و مانده در ۱۴۰۵/۰۷/۳۰؛ به تفکیک دیداری/مدت‌دار و ریالی/ارزی. |
| A42:F47 | `سرمایه گذاری در اوراق بدهی` | مانده اوراق در تاریخ‌های ابتدا/پایان، اصلاح و خالص تغییر یک‌ماهه؛ اوراق دولتی و سایر اوراق. |
| A48:F54 | `سرمایه گذاری در سهام` | مانده کوتاه‌مدت/بلندمدت، ذخیره کاهش ارزش و تغییر ماهانه. |
| A55:F61 | `هزینه های مرتبط با عملیات` | هزینه سود سپرده‌ها، هزینه‌های مالی، هزینه کارمزد، مقایسه تجمعی، اصلاح و ماهانه. یادداشت A61 می‌گوید همه هزینه‌های عملیاتی صورت سود و زیان در این جدول نیستند. |
| A62:L80 | `وضعیت سپرده ها` | مانده اول دوره، اصلاح، سپرده دریافتی/تسویه‌شده، مانده پایان دوره و هزینه سود سپرده در دوره‌های تجمعی/ماهانه به تفکیک نوع سپرده. |
| A81:F87 | `هزینه های مالی` | ریز هزینه مالی تسهیلات دریافتی و سایر هزینه مالی، با دوره‌های تجمعی، اصلاح و یک‌ماهه. |
| A88:F95 | `سایر درآمد ها و هزینه های غیر عملیاتی` | سود/زیان فروش دارایی، وثیقه، سرمایه‌گذاری و سایر، به‌صورت تجمعی و ماهانه. |
| A96:H113 | `خالص وضعیت باز ارزی` | مبلغ ارزی خالص باز به تفکیک ارز، اصلاحات، تغییر دوره، مانده پایان و تاریخ/نرخ تسعیر. این جدول موقعیت ارزی است؛ جدول معاملات ارزی یا سود و زیان ارزی نیست. |
| A114:A118 | توضیحات و کادرهای شرح | توضیح اصلاحات و توضیح دوره یک‌ماهه/اطلاعات تجمعی؛ متن زمینه‌ای است، نه قلم مالی مستقل. |

درآمد و هزینه به‌صورت یک «جمع دوره گزارش» واحد ارائه نشده‌اند: هر جدول سربرگ زمانی خودش را دارد. نمونه‌های صریح: `B10` از ابتدای سال تا پایان ۱۴۰۵/۰۶/۳۱، `E10` دوره یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰، `F10` جمع از ابتدای سال تا پایان ۱۴۰۵/۰۷/۳۰؛ هزینه‌ها همین الگو را در `B57:F57` و `B83:F83` دارند. بنابراین دوره، نوع مقدار (مانده/جریان)، و اصلاح‌شده‌بودن باید در سطح هر ستون/جدول ثبت شود.

## ۳. جدول کامل اقلام درآمدی

**مرز تصمیم مصوب:** Taxonomy گزارش فعالیت ماهانه دقیقاً شش دستهٔ اصلی هم‌سطح دارد. عنوان‌ها و Metricهای جزئی این گزارش صرفاً شواهد و نامزدهای مفهومی‌اند؛ زیرمجموعه‌های چهار دستهٔ درآمد و هزینه هنوز نهایی یا تصویب نشده‌اند. این گزارش، آن زیرمجموعه‌ها را تصویب نمی‌کند.

«موجود در چارچوب» یعنی ماهیت قلم با شواهد فعلی به یکی از شش دستهٔ اصلی قابل انتساب است؛ این عبارت به معنی تصویب زیرگروه درآمدی یا هزینه‌ای نیست. این Taxonomy فقط برای گزارش فعالیت ماهانه/یک‌ماهه معتبر است و به گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه تعمیم داده نمی‌شود. عناوین دوحالته سود/زیان یا ردیف‌هایی با ماهیت نامشخص در جدول جداگانه نیازمند تصمیم هستند و به‌صورت قطعی درآمد فرض نشده‌اند.

| سلول | عنوان دقیق فارسی در فایل | ماهیت بر اساس شواهد فایل | نگاشت مفهومی پیشنهادی و کفایت (غیرمصوب) |
|---|---|---|---|
| A11 | `درآمد تسهیلات اعطایی` | درآمد تحقق‌یافته؛ سربرگ‌های B:F انواع تجمعی، اصلاح‌شده و ماهانه را جدا می‌کنند. | درآمد تسهیلات اعطایی؛ جای مشخص دارد. جزئیات در A20:A32 و خطر تکرار با جمع آن‌ها وجود دارد. |
| A12 | `درآمد سپرده گذاری` | درآمد از سپرده‌گذاری؛ در این گزارش جزئیات درآمدی به تفکیک محل سپرده ارائه نشده است. | درآمد سرمایه‌گذاری‌ها و اوراق بهادار؛ جای کلی دارد. تفکیک درآمد سپرده‌گذاری از درآمد تسهیلات روشن است. |
| A13 | `درآمد اوراق بدهی` | درآمد از اوراق بدهی. | درآمد سرمایه‌گذاری‌ها و اوراق بهادار؛ جای مشخص دارد. |
| A14 | `درآمد سرمایه گذاری ها` | درآمد سرمایه‌گذاری‌ها. در ستون E10 مقدار ثبت‌شده منفی است؛ عنوان همچنان «درآمد» است و نباید تنها از روی علامت آن را به هزینه تبدیل کرد. | درآمد سرمایه‌گذاری‌ها و اوراق بهادار؛ مورد علامت منفی نیازمند قاعده ثبت/تصمیم مالک است. |
| A15 | `درامد کارمزد` | درآمد کارمزد؛ املای عنوان عین فایل حفظ شده است. نوع خدمت بانکی و تفکیک کارمزد موجود نیست. | درآمد کارمزد خدمات بانکی؛ جای مشخص دارد، اما جزئیات خدمت ارائه نشده است. |
| A20 | `فروش اقساطي` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A21 | `جعاله` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A22 | `مرابحه` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A23 | `اجاره به شرط تمليک` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A24 | `سلف` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A25 | `مضاربه` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A26 | `مشارکت مدني` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A27 | `خريد دين` | ریز درآمد تسهیلات. | درآمد تسهیلات اعطایی؛ مشخص. |
| A28 | `بدهکاران بابت اعتبارات اسنادي پرداخت شده` | در جدول وضعیت تسهیلات و ستون درآمد تسهیلات آمده؛ عنوان قلم به‌تنهایی روشن نمی‌کند مبلغ ماهیت سود، کارمزد، بازیافت طلب یا مورد دیگری دارد. | محل گزارش زیر درآمد تسهیلات است، ولی طبقه‌بندی معنایی نیازمند تصمیم مالک است. |
| A29 | `بدهکاران بابت ضمانت نامه هاي پرداخت شده` | در جدول وضعیت تسهیلات و ستون درآمد تسهیلات آمده؛ ماهیت دقیق از عنوان معلوم نیست. | محل گزارش زیر درآمد تسهیلات است، ولی تعیین درآمد تسهیلات در برابر کارمزد/بازیافت نیازمند تصمیم است. |
| A30 | `تسهيلات ارزي` | ریز تسهیلات ارزی و درآمد مربوط. این عنوان به خودی خود «درآمد عملیات ارزی» نیست. | درآمد تسهیلات اعطایی؛ مشخص، با صفت ارزی. |
| A31 | `تسهيلات قرض الحسنه` | ریز تسهیلات قرض‌الحسنه؛ ستون درآمد تسهیلات دارد، اما مقدار خالی/صفر را از روی عنوان استنباط نمی‌کنیم. | درآمد تسهیلات اعطایی؛ مشخص. |
| A32 | `ساير تسهيلات` | ریز تسهیلات، عنوان کلی. | درآمد تسهیلات اعطایی؛ جای کلی دارد، ترکیب اجزا نامشخص. |
| A33 | `جمع` | جمع ریز درآمدهای تسهیلات در A20:A32، تکرار/جمع سطح بالاتر. | جمع کنترلی است، نه قلم مستقل یا دستهٔ اصلی جدید؛ برای جلوگیری از دوباره‌شماری باید با ریزها یکی از دو سطح انتخاب شود. |

در `A20:L32`، ستون‌های H:L نیز حاوی درآمد تسهیلات برای دوره‌های مختلف‌اند. بنابراین A11 و A33، و نیز ریز درآمد A20:A32، همگی می‌توانند یک عملکرد را در سطح‌های خلاصه/تفصیلی یا دوره‌های هم‌پوشان بازتاب دهند. نباید به‌عنوان رخدادهای مستقل با هم جمع شوند.

**درآمد عملیات ارزی:** قلم مستقلی با عنوان درآمد/سود عملیات ارزی در `excel/saman.xlsx` دیده نشد. بخش A96:H113 فقط «خالص وضعیت باز ارزی» است. از نبودن قلم نمی‌توان صفر بودن درآمد ارزی را نتیجه گرفت.

## ۴. جدول کامل اقلام هزینه‌ای

| سلول | عنوان دقیق فارسی در فایل | ماهیت بر اساس شواهد فایل | نگاشت مفهومی پیشنهادی و کفایت (غیرمصوب) |
|---|---|---|---|
| A58 | `هزینه سود سپرده ها` | هزینه سود سپرده، دارای YTD اصلاح‌شده، مقدار ماهانه و جمع تا پایان ماه. | هزینه سود سپرده‌ها؛ جای مشخص دارد. با ریز A65:A79 و جمع A80 هم‌پوشان است. |
| A59 | `هزینه های مالی` | هزینه مالی؛ در A81:F87 ریز می‌شود. | سایر هزینه‌ها؛ جای کلی دارد، ولی عنوان جزئی و تکرار با جدول ریز باید مدیریت شود. |
| A60 | `هزینه کارمزد` | هزینه کارمزدی تحقق‌یافته. نوع خدمت بانکی تفکیک نشده است. | هزینه کارمزد و خدمات بانکی؛ جای مشخص دارد. |
| A65 | `سپرده هاي قرض الحسنه جاري ريالي` | ردیف نوع سپرده در جدول وضعیت سپرده‌ها؛ ستون‌های H:L هزینه سود سپرده دارند. | هزینه سود سپرده‌ها فقط در صورت وجود ثبت درآمدی/هزینه‌ای در ستون هزینه؛ خود نوع سپرده در بخش مانده‌ها است. |
| A66 | `سپرده هاي قرض الحسنه جاري ارزي` | نوع سپرده و ردیف مانده/گردش؛ H:L نرخ/مبلغ سود دوره‌ای. | همانند بالا؛ نوع سپرده ویژگی/مانده است، هزینه فقط از ستون هزینه مربوط. |
| A67 | `سپرده هاي قرض الحسنه پس انداز ريالي` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A68 | `سپرده هاي قرض الحسنه پس انداز ارزي` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A69 | `سپرده هاي کوتاه مدت` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا؛ با هزینه A58/A80 احتمال دوباره‌شماری دارد. |
| A70 | `سپرده هاي کوتاه مدت ويژه` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A71 | `سپرده هاي بلند مدت يک ساله` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A72 | `سپرده هاي بلند مدت دو ساله` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A73 | `سپرده هاي بلند مدت سه ساله` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A74 | `سپرده هاي بلند مدت چهار ساله` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A75 | `سپرده هاي بلند مدت پنج ساله` | نوع سپرده در جدول وضعیت و هزینه سود. | همانند بالا. |
| A76 | `گواهي سپرده ويژه سرمايه گذاري عام` | نوع/ابزار سپرده‌ای در جدول وضعیت و هزینه سود. | همانند بالا؛ نیازمند تعریف اینکه instrument type صفت است یا قلم مستقل. |
| A77 | `سپرده هاي کوتاه مدت ارزي` | نوع سپرده ارزی در جدول وضعیت و هزینه سود. | همانند بالا؛ ارز صفت سپرده است، نه هزینه ارزی مستقل. |
| A78 | `سپرده هاي بلندمدت ارزي` | نوع سپرده ارزی در جدول وضعیت و هزینه سود. | همانند بالا. |
| A79 | `ساير` | ردیف نوع سپرده در جدول وضعیت؛ ترکیب نامشخص. ستون‌های H:L در جدول هزینه سود مقدار دارند. | هزینه سود سپرده‌ها در محل ستون هزینه؛ ترکیب ردیف نیازمند شرح. |
| A80 | `جمع` | جمع انواع سپرده و سود سپرده؛ با A58 هم‌پوشانی سطحی دارد. | جمع است، نه قلم مستقل برای جمع مجدد. |
| A84 | `هزینه مالی تسهیلات دریافتی از سایر بانک ها و موسسات اعتباری` | هزینه تأمین مالی از بانک‌ها/مؤسسات. | سایر هزینه‌ها؛ جای کلی دارد. |
| A85 | `هزینه مالی تسهیلات دریافتی از بانک مرکزی` | هزینه تأمین مالی از بانک مرکزی. | سایر هزینه‌ها؛ جای کلی دارد. |
| A86 | `سایر هزینه های مالی` | هزینه مالی با عنوان کلی. | سایر هزینه‌ها؛ جای کلی دارد، جزئیات غایب است. |
| A87 | `جمع` | جمع هزینه‌های مالی A84:A86؛ با A59 هم‌پوشان است. | قلم مستقل نیست؛ برای جلوگیری از دوباره‌شماری یکی از سطح ریز/جمع استفاده شود. |

**هزینه ارزی و هزینه‌های مرتبط با سرمایه‌گذاری:** قلم هزینه‌ای مستقلی برای این موضوعات در فایل مشخص نشده است. A96:H113 وضعیت باز ارزی است، نه هزینه ارزی؛ A50:F54 جدول مانده سرمایه‌گذاری است، نه هزینه سرمایه‌گذاری. یادداشت A61 نیز تصریح می‌کند که هزینه‌های جدول A55:F60 همه هزینه‌های عملیاتی صورت سود و زیان را پوشش نمی‌دهند. نبودن این اقلام به معنی صفر بودن آن‌ها نیست.

## ۵. اقلام مانده‌ها و وضعیت‌ها

موارد زیر در دستهٔ اصلی مستقل **مانده‌ها و وضعیت‌ها** قرار می‌گیرند. اصلاحات، ارز، نوع ابزار، نرخ/تاریخ تسعیر و نوع محصول باید به عنوان ویژگی یا تغییر مرتبط نگهداری شوند، نه قلم اقتصادی مستقل.

| سلول/محدوده | عنوان دقیق یا نوع قلم | طبقه‌بندی و شواهد |
|---|---|---|
| A20:A32؛ هدرهای B19:D19 و G19 | انواع تسهیلات و مانده | مانده اول ماه، اصلاح، مانده اول ماه اصلاح‌شده، و مانده پایان دوره. انواع در A20:A32 هستند؛ ستون‌های B:D و G وضعیت/مانده‌اند. |
| A20:A32؛ هدرهای H19:L19 | `درآمد تسهیلات` | درآمد دوره‌ای است و در بخش درآمد آمده؛ مانده محسوب نمی‌شود. |
| A37 | `سپرده هاي ديداري ريالي نزد بانک ها` | مانده سپرده‌گذاری نزد بانک‌ها؛ B/D مانده در ۱۴۰۵/۰۶/۳۱ و F مانده در ۱۴۰۵/۰۷/۳۰. |
| A38 | `سپرده هاي ديداري ارزي نزد بانک ها` | مانده سپرده‌گذاری ارزی نزد بانک‌ها؛ ارز ویژگی سپرده است. |
| A39 | `سپرده هاي مدت دار ريالي نزد بانک ها` | مانده سپرده‌گذاری مدت‌دار نزد بانک‌ها. |
| A40 | `سپرده هاي مدت دار ارزي نزد بانک ها` | مانده سپرده‌گذاری مدت‌دار ارزی نزد بانک‌ها. |
| A41 | `جمع` | جمع سپرده‌گذاری‌ها؛ قلم مستقل نیست. |
| A45 | `اوراق بهادار دولتي` | مانده سرمایه‌گذاری در اوراق بدهی؛ ستون‌های B/D مانده در ۱۴۰۵/۰۶/۳۱ و F مانده در تاریخ ۱۴۰۵/۰۷/۳۰. |
| A46 | `ساير اوراق` | مانده سایر اوراق؛ ترکیب آن از عنوان روشن نیست. |
| A47 | `جمع` | جمع مانده اوراق؛ دوباره با اجزا جمع نشود. |
| A51 | `کوتاه مدت` | مانده سرمایه‌گذاری کوتاه‌مدت در سهام. |
| A52 | `بلندمدت` | مانده سرمایه‌گذاری بلندمدت در سهام. |
| A53 | `ذخيره کاهش ارزش` | ذخیره/کاهنده ارزش سرمایه‌گذاری در جدول وضعیت؛ هزینه تحقق‌یافته نیست. |
| A54 | `جمع` | جمع وضعیت سرمایه‌گذاری؛ قلم مستقل نیست. |
| A65:A79؛ هدر B64:G64 | انواع سپرده مشتریان | B و D مانده ابتدای دوره/اصلاح‌شده، C اصلاح، E سپرده دریافتی طی دوره، F سپرده تسویه‌شده طی دوره، G مانده پایان دوره. انواع سپرده در سلول‌های A65:A79 مشخص‌اند؛ ستون‌های E/F مقادیر گردش‌اند و در بخش حجم عملیات نیز ارجاع می‌شوند. |
| A100:A113؛ هدر B99:F99 | انواع ارز در وضعیت باز ارزی | ردیف ارز به تفکیک مانده ابتدای دوره، اصلاح، مانده اصلاح‌شده، تغییرات طی دوره و مانده تا پایان ۱۴۰۵/۰۷/۳۰. این‌ها وضعیت/موقعیت ارزی‌اند، نه ارزش معاملات ارز. |
| G100:H113؛ هدر G99:H99 | `تاریخ نرخ حواله`، `نرخ-ریال` | مشخصات نرخ تسعیر؛ تاریخ و نرخ ویژگی موقعیت ارزی‌اند، نه درآمد یا حجم معامله. |

### تفکیک اجزای سپرده‌ها و ارزها

نوع سپرده در جدول A62:L80 به تفکیک این ردیف‌ها آمده است: A65 `سپرده هاي قرض الحسنه جاري ريالي`؛ A66 `سپرده هاي قرض الحسنه جاري ارزي`؛ A67 `سپرده هاي قرض الحسنه پس انداز ريالي`؛ A68 `سپرده هاي قرض الحسنه پس انداز ارزي`؛ A69 `سپرده هاي کوتاه مدت`؛ A70 `سپرده هاي کوتاه مدت ويژه`؛ A71 `سپرده هاي بلند مدت يک ساله`؛ A72 `سپرده هاي بلند مدت دو ساله`؛ A73 `سپرده هاي بلند مدت سه ساله`؛ A74 `سپرده هاي بلند مدت چهار ساله`؛ A75 `سپرده هاي بلند مدت پنج ساله`؛ A76 `گواهي سپرده ويژه سرمايه گذاري عام`؛ A77 `سپرده هاي کوتاه مدت ارزي`؛ A78 `سپرده هاي بلندمدت ارزي`؛ A79 `ساير`. این‌ها دسته/ویژگی مانده سپرده‌اند؛ ستون‌های H:L همان جدول، هزینه سود دوره‌ای آن سپرده‌ها را نشان می‌دهند.

ارزهای جدول وضعیت باز، مقادیر بُعدی در ستون A هستند: A100 `درهم`، A101 `دلار استراليا`، A102 `دلار کانادا`، A103 `فرانک`، A104 `يوان`، A105 `يورو`، A106 `پوند`، A107 `روپيه هند`، A108 `ين`، A109 `وون`، A110 `ريال عمان`، A111 `روبل`، A112 `لير ترکيه`، A113 `دلار`. هر ارز قلم درآمد/هزینه مستقل نیست.

## ۶. مقادیر و حجم عملیات

چارچوب این بخش برای گردش‌های دوره‌ای و حجم عملیات قابل استفاده است، اما باید مانده اول/آخر دوره را از جریان‌های طی دوره جدا کرد.

| محدوده سلول | عنوان دقیق ستون/قلم | توضیح |
|---|---|---|
| E19:F19؛ ردیف‌های A20:A32 | `تسهيلات اعطايي طي دوره`، `تسهيلات وصولي طي دوره` | مبلغ اعطای تسهیلات و وصول طی دوره به تفکیک نوع تسهیلات؛ مقدارهای ستون‌ها جریان‌اند، نه مانده. |
| E64:F64؛ ردیف‌های A65:A79 | `سپرده هاي دريافتي طي دوره`، `سپرده هاي تسويه شده طي دوره` | مبالغ دریافتی/تسویه سپرده‌ها طی دوره. هدر D64 نیز `سپرده هاي دريافتي طي دوره- اصلاح شده` است. ستون E/D دو نمایش تعدیل‌شده/گزارش‌شده‌اند؛ دوباره‌شماری محتمل است. |
| E36؛ ردیف‌های A37:A40 | `خالص افزايش(کاهش) سپرده گذاري ها طي دوره ۱ ماهه منتهي ۱۴۰۵/۰۷/۳۰` | تغییر ماهانه مانده سپرده‌گذاری‌های بانک؛ عنوان آن خالص تغییر است، نه مبلغ درآمد. |
| E44؛ ردیف‌های A45:A46 | `خالص افزايش(کاهش) در سرمايه گذاري در اوراق بدهي طي دوره ۱ ماهه منتهي۱۴۰۵/۰۷/۳۰` | تغییر مانده سرمایه‌گذاری در اوراق بدهی طی یک ماه؛ حجم معامله ناخالص نیست. |
| E50؛ ردیف‌های A51:A53 | `افزايش(کاهش) سرمايه گذاري هاطي دوره ۱ ماهه منتهي۱۴۰۵/۰۷/۳۰` | تغییر سرمایه‌گذاری سهام؛ از عنوان، خرید و فروش ناخالص جداشدنی نیست. |
| E99؛ ردیف‌های A100:A113 | `تغییرات طی دوره` | تغییر در وضعیت باز ارزی هر ارز؛ معادل حجم معاملات ارزی نیست و به عنوان موقعیت/تغییر موقعیت نگهداری شود، مگر تعریف مالک آن را گردش معامله بداند. |
| E10، E57، E83، E90 | `... طی دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰` | ستون‌های جریان ماهانه برای درآمد/هزینه‌اند، نه حجم مستقل عملیات. |

تعداد یا حجم خدمات بانکی (مانند تعداد تراکنش/تعداد خدمت) در این Workbook گزارش نشده است. همچنین جدول مستقلی برای حجم معاملات ارزی مشاهده نشد؛ جدول ارز، وضعیت خالص باز را نشان می‌دهد. این نبودن‌ها صفر تلقی نمی‌شوند.

## ۷. اقلام مبهم و نیازمند تصمیم مالک

| سلول | شاهد دقیق | ابهام/تصمیم لازم |
|---|---|---|
| A28 | `بدهکاران بابت اعتبارات اسنادي پرداخت شده` | در جدول درآمد تسهیلات قرار گرفته، اما عنوان روشن نمی‌کند درآمد سودی، کارمزد، بازیافت بدهکار یا مانده دریافتنی است. تعریف قلم/طبقه با مالک لازم است. |
| A29 | `بدهکاران بابت ضمانت نامه هاي پرداخت شده` | همان ابهام A28؛ عنوان به تنهایی ماهیت اقتصادی را تعیین نمی‌کند. |
| A14 و E14 | `درآمد سرمایه گذاری ها` و مقدار منفی در ماه | با اینکه عنوان درآمد است، علامت ماهانه منفی است. بدون قاعده مصوب، آن را به هزینه سرمایه‌گذاری تبدیل نکنید. |
| A91:A93 | عنوان‌های `سود (زيان) ناشي از ...` | صورت سود/زیان عنوان را دوطرفه کرده است؛ سمت درآمد/هزینه و قاعده علامت باید مشخص شود. |
| A94 | `سایر` در جدول سایر درآمدها و هزینه‌های غیرعملیاتی | ماهیت و اقلام ترکیب‌شده از عنوان مشخص نیست؛ تصمیم لازم است. |
| A95 | `جمع` | جمع سود/زیان غیرعملیاتی است؛ با اجزای A91:A94 هم‌پوشانی دارد. |
| A59 و A84:A87 | `هزینه های مالی` و ریز/جمع آن | A59 و A87 ممکن است سطوح تکراری یک هزینه باشند؛ برای ثبت یک سطح مرجع انتخاب شود. |
| A58 و A80 | `هزینه سود سپرده ها` و `جمع` هزینه سود سپرده در جدول وضعیت سپرده‌ها | دو جدول/سطح گزارشی از هزینه سود سپرده؛ با ردیف‌های نوع سپرده A65:A79 نیز هم‌پوشانی دارد. خطر دوباره‌شماری بالاست. |
| A11 و A33 در برابر A20:A32 | جمع درآمد تسهیلات و ریز محصولات/جمع ریز | یک عملکرد در جدول خلاصه و جدول جزئی آمده است؛ جمع خلاصه و جزئیات نباید همزمان جمع شوند. |
| A15 | `درامد کارمزد` | عنوان روشن است، ولی معلوم نیست همه کارمزدهای بانکی را پوشش می‌دهد؛ A16 می‌گوید درآمدهای عملیاتی در جدول کامل نیستند. |
| A16، A61 | یادداشت‌های صریح درباره ناقص‌بودن اقلام درآمد/هزینه عملیاتی | فقدان سرفصل‌های عملیات ارزی یا سرمایه‌گذاری در هزینه‌ها را نمی‌توان معادل صفر یا عدم وقوع گرفت. |
| A96:H113 | `خالص وضعیت باز ارزی` | معلوم نیست چه دامنه‌ای از اقلام بانک در موقعیت باز قرار دارد؛ نرخ تسعیر در G:H ویژگی است. این جدول برای طبقه‌بندی درآمد یا هزینه عملیات ارزی کافی نیست. |
| E36، E44، E50 | خالص تغییر مانده در ماه | خرید/فروش ناخالص را از تغییر خالص نمی‌توان به‌دست آورد؛ محاسبه یا تفکیک فرضی مجاز نیست. |
| C10، C19، I19، C36، C44، C50، C57، C64، I64، C83، C90، C99 | `اصلاحات` | این‌ها مقادیر تعدیلی هستند، نه اقلام اقتصادی مستقل. باید به قلم و دوره مربوط متصل شوند و با مبلغ اصلی دوباره‌شماری نشوند. |
| G99:H99 | `تاریخ نرخ حواله`، `نرخ-ریال` | مشخصات تسعیرند، نه قلم جداگانه برای ثبت درآمد/هزینه یا حجم معامله. |
| A114:A118 | توضیح اصلاحات و یادداشت‌های دوره | متن و توضیح است؛ به ردیف/دوره مربوط پیوند بخورد، نه اینکه داده مالی مستقل تلقی شود. |

## ۸. اقلامی که در چارچوب فعلی جای مشخصی ندارند

- **وضعیت خالص باز ارزی و تغییر آن:** مانده خالص ارزی در A96:H113 زیر «مانده‌ها و وضعیت‌ها» جا می‌گیرد، اما تغییرات E99 حجم معاملات نیست. «حجم معاملات ارزی» در چارچوب مثال زده شده، ولی این نمونه آن را ارائه نمی‌کند. این اقلام نیازمند تعریف رابطه موقعیت با گردش معامله هستند.
- **سود/زیان غیرعملیاتی:** A91:A94 می‌تواند سود یا زیان باشد. چهار دستهٔ اصلی درآمد و هزینه مشخص‌اند، اما زیرمجموعه‌های آن‌ها هنوز نهایی نشده‌اند. شیوه طبقه‌بندی قلم دوحالته و سطح آن (خالص/ناخالص) نیز تعریف نشده است.
- **اقلام ناقص گزارش:** A16 و A61 هشدار می‌دهند که ردیف‌های عملیاتی درآمد/هزینه همه اقلام صورت سود و زیان را شامل نمی‌شوند. گزارش، اقلام غایب را معرفی نمی‌کند؛ نمی‌توان از این نمونه برای نتیجه‌گیری درباره کفایت کامل فهرست درآمد/هزینه استفاده کرد.
- **اصلاحات و متن‌های توضیحی:** ستون‌های اصلاح و کادرهای A114:A118 به‌عنوان قلم مستقل در هیچ‌یک از شش دستهٔ اصلی قرار نمی‌گیرند. آن‌ها باید صفت/توضیح مرتبط با مبلغ یا قلم باشند.
- **جمع‌ها:** A33، A41، A47، A54، A80، A87 و A95 سرفصل جمع‌اند. این‌ها رکورد اقتصادی جداگانه نیستند و اگر هم برای کنترل نگه داشته شوند، با اجزا دوباره جمع نمی‌شوند.

گروه تازه‌ای به چارچوب اضافه نمی‌شود؛ این موارد به‌عنوان نیازمند تعریف/تصمیم گزارش شده‌اند.

## ۹. پیشنهادهای اصلاح و تفسیر چارچوب بر اساس شواهد

1. برای درآمد و هزینه، نوع دوره هر ستون (تجمعی، اصلاح، تجمعی اصلاح‌شده، ماهانه، جمع تا ماه جاری) جداگانه نگهداری شود. مبلغ اصلاح‌شده و مبلغ اولیه یک قلم همزمان رویدادهای مستقل نیستند.
2. جدول تسهیلات به سه نوع داده تفکیک شود: مانده اول/آخر، جریان اعطایی/وصولی، و درآمد تسهیلات. نوع محصول تسهیلات به‌عنوان ویژگی قلم حفظ شود.
3. جدول سپرده‌ها نیز مانده، وجوه دریافتی/تسویه‌شده و هزینه سود سپرده را از هم جدا کند. نرخ/نوع سپرده ویژگی است؛ هزینه ثبت‌شده A58/A80 با جمع و اجزای سپرده دوباره ثبت نشود.
4. سرمایه‌گذاری سپرده‌ای بانک، اوراق بدهی و سهام در جدول‌های A34:A54 مانده/تغییر موقعیت‌اند؛ آن‌ها را با درآمد A12:A14 یا هزینه مرتبط با سرمایه‌گذاری یکی نگیرید.
5. موقعیت باز ارزی A96:H113 را به‌عنوان مانده ارزی ثبت کنید. نرخ و تاریخ نرخ مشخصه‌اند؛ «تغییرات طی دوره» را بدون تعریف مالک معادل حجم معاملات یا سود/زیان ارزی نگیرید.
6. برای A28:A29 و A91:A94 تعریف قلم و قاعده درآمد/هزینه/دوطرفه روشن شود. در مورد سرفصل‌های سود/زیان، سمت طبقه‌بندی فقط با قاعده مصوب تعیین شود.
7. به دلیل یادداشت A16 و A61، یک نمونه یا منبع کامل‌تر برای آزمودن درآمدها/هزینه‌های عملیاتی لازم است؛ این پیشنهاد به معنی تصویب زیرمجموعهٔ جدید برای دسته‌های درآمد یا هزینه نیست.

## ۱۰. جمع‌بندی میزان تطابق با چارچوب شش‌دسته‌ای گزارش فعالیت ماهانه

**وضعیت: PARTIAL — شش دستهٔ اصلی برای گزارش فعالیت ماهانه مشخص شده‌اند، اما نگاشت کامل اقلام این نمونه و قواعد چند قلم هنوز به تصمیم/شواهد تکمیلی نیاز دارد.**

درآمدهای عملیاتیِ مشاهده‌شده، از جمله درآمد تسهیلات، سپرده‌گذاری، اوراق بدهی، سرمایه‌گذاری و کارمزد، در دستهٔ «درآمدهای عملیاتی» قرار می‌گیرند. اقلام سود/زیان غیرعملیاتی باید با توجه به ماهیت هر قلم بین «درآمدهای غیرعملیاتی» و «هزینه‌های غیرعملیاتی» تفکیک شوند؛ عنوان ترکیبی یا علامت عدد به‌تنهایی برای این تفکیک کافی نیست. هزینه‌های مشاهده‌شده نیز باید بین «هزینه‌های عملیاتی» و «هزینه‌های غیرعملیاتی» بر اساس ماهیت واقعی تعیین تکلیف شوند. مانده تسهیلات، سپرده‌گذاری‌ها، اوراق، سهام و وضعیت باز ارزی در «مانده‌ها و وضعیت‌ها» قرار می‌گیرند؛ اعطا/وصول تسهیلات، دریافت/تسویه سپرده و تغییرات عملیاتی در صورت احراز ماهیت مستقل در «مقادیر و حجم عملیات» بررسی می‌شوند. تغییر خالص مانده لزوماً حجم ناخالص معامله نیست.

تطابق کامل نیست: درآمد/هزینه عملیاتی کامل نیستند (A16 و A61)، درآمد/هزینه مستقل عملیات ارزی و هزینه سرمایه‌گذاری در نمونه شناسایی نمی‌شود، عنوان‌های سود/زیان غیرعملیاتی دوطرفه‌اند، و برخی ردیف‌های تسهیلات ماهیت دقیقی از عنوان ندارند. دستهٔ اصلی «مقادیر و حجم عملیات» نیز به‌تنهایی موقعیت خالص ارز، اصلاحات و متن‌های توضیحی را به‌عنوان داده مستقل پوشش نمی‌دهد؛ این موارد باید ویژگی/توضیح یا نیازمند تصمیم باقی بمانند. شواهد این یک فایل برای تغییر استاندارد یا تعمیم به همه گزارش‌های بانکی کافی نیست.

## محدوده دقیق بررسی

فایل: `excel/saman.xlsx`  
Sheet: `Recovered_Sheet1`  
محدوده ساختاری: `A1:L119`  
بخش‌های محتوایی بررسی‌شده: `A3:F16`, `A17:L33`, `A34:F41`, `A42:F47`, `A48:F54`, `A55:F61`, `A62:L80`, `A81:F87`, `A88:F95`, `A96:H113`, `A114:A118`.

فایل Excel اصلی تغییر نکرد.



---

### Absorbed: DB-STD-002_BANK_MONTHLY_SAMPLE_REVIEW_2.md

# DB-STD-002-BANK — بررسی نمونه واقعی گزارش ماهانه بانک

**نوع کار:** گزارش شواهدی؛ بدون تغییر فایل Excel، کد، دیتابیس، Schema، Migration یا مستندات اصلی.  
**وضعیت نهایی:** **PARTIAL**  
**فایل ورودی یگانه:** `excel/saman.xlsx`  
**شمار اقلام در جدول شواهد:** 66 عنوان/قلم ردیفی. جمع‌ها، زیرجمع‌ها، سربرگ‌ها، اصلاحات و یادداشت‌ها به‌عنوان قلم اقتصادی مستقل در این شمار نیامده‌اند.

## ۱. مشخصات فایل بررسی‌شده

| مشخصه | مشاهده |
|---|---|
| فایل | `excel/saman.xlsx`، 18,033 بایت |
| عنوان شرکت در سلول‌ها/ویژگی فایل | نام صریح بانک یا شرکت در محدوده بررسی‌شده مشاهده نشد؛ نام فایل برای تعیین هویت کافی نیست. |
| عنوان فایل در ویژگی‌های Excel | خالی |
| Sheetها | یک Sheet: `Recovered_Sheet1`، قابل مشاهده |
| محدوده استفاده‌شده | A1:L119 (119 ردیف، 12 ستون) |
| محدوده‌های ادغام‌شده | A16:F16، A61:F61، A98:A99، B98:F98، G98:H98 |
| ردیف/ستون/Sheet مخفی | مشاهده نشد |
| Excel Table ساخت‌یافته | وجود ندارد؛ جداول از سلول‌های معمولی تشکیل شده‌اند. |
| فرمول | مشاهده نشد |

## ۲. احراز نوع گزارش و شواهد ماهانه بودن

**احراز:** این Workbook بر اساس عنوان و سرستون‌های خود، گزارش فعالیت ماهانه است؛ شواهد از یک تاریخ منفرد فراتر می‌روند و صریحاً اطلاعات یک‌ماهه و تجمعی را تفکیک می‌کنند.

شواهد مستقیم:

- `A3='گزارش فعالیت ماهانه'`، عنوان دقیق گزارش.
- `E10='درآمد محقق شده طی دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰'` و `F10='جمع درآمد محقق شده از ابتدای سال مالی تا پایان ۱۴۰۵/۰۷/۳۰'`؛ یک‌ماهۀ جاری در کنار YTD آمده است.
- `K19='درآمد تسهیلات اعطايي طي دوره يک ماهه منتهي به ۱۴۰۵/۰۷/۳۰'` و `L19='جمع درآمد تسهيلات اعطايي از ابتداي سال مالي تا پايان ماه جاري'`؛ دوره ماهانه و جمع از ابتدای سال جدا هستند.
- `E57='هزینه محقق شده طی دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰'` و `F57='جمع هزینه محقق شده از ابتدای سال مالی تا پایان ۱۴۰۵/۰۷/۳۰'`.
- `K64='سود سپرده هاي سرمايه گذاري طي دوره يک ماهه منتهي به ۱۴۰۵/۰۷/۳۰'` و `L64='جمع سود سپرده هاي سرمايه گذاري از ابتداي سال مالي تا پايان ماه جاري'`.
- `E90='سود(زیان) محقق شده طی دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰'` و `F90='جمع سود(زیان) محقق شده از ابتدای سال مالی تا پایان ۱۴۰۵/۰۷/۳۰'`.
- `A116='کادر توضیحی مربوط به اطلاعات دوره ۱ ماهه منتهی به ۱۴۰۵/۰۷/۳۰'` و `A118='کادر توضیحی مربوط اطلاعات تجمعی از ابتدای سال تا پایان مورخ ۱۴۰۵/۰۷/۳۰'`.

بنابراین نوع ماهانه صرفاً از وجود تاریخ استنباط نشده؛ عنوان صریح گزارش و عبارت صریح «دوره یک ماهه» در چند جدول مستقل آن را تأیید می‌کنند. تاریخ پایان ماه جاری که صریحاً گزارش شده ۱۴۰۵/۰۷/۳۰ است. تاریخ ۱۴۰۵/۰۶/۳۱ به‌عنوان نقطه مرجع قبلی در چند جدول وجود دارد. بعضی جدول‌ها تاریخ مانده ابتدای ماه را فقط با `مانده اول ماه` می‌نویسند و تاریخ روز آن را نمی‌آورند.

### مشخصات دوره و محدودیت‌ها

| نوع اطلاعات | شواهد سربرگ | نتیجه قابل تأیید |
|---|---|---|
| YTD پیش از اصلاح | `B10='درآمد محقق شده از ابتدای سال مالی تا پایان ۱۴۰۵/۰۶/۳۱'`؛ مشابه در B57، B83، B90 | تجمعی از ابتدای سال مالی تا ۱۴۰۵/۰۶/۳۱؛ تاریخ شروع سال مالی در این فایل تصریح نشده است. |
| اصلاحات | C10، C19، I19، C57، C64، I64، C83، C90 و سربرگ‌های مشابه | مقدار تعدیلی برای قلم/دوره مجاور؛ داده مستقل نیست. |
| YTD اصلاح‌شده | `D10='درآمد محقق شده از ابتدای سال مالی تا پایان ۱۴۰۵/۰۶/۳۱ -اصلاح شده'`؛ مشابه D57 و J19 | همان دوره تجمعی قبل از اصلاح، پس از اصلاح. |
| یک‌ماهۀ جاری | `E10='درآمد محقق شده طی دوره یک ماهه منتهی به ۱۴۰۵/۰۷/۳۰'`؛ مشابه K19، E57، K64، E83، E90 | مدت یک ماه و تاریخ پایان ۱۴۰۵/۰۷/۳۰ صریح است. تاریخ شروع روزانه درج نشده است. |
| جمع تجمعی تا پایان ماه جاری | `F10='جمع درآمد محقق شده از ابتدای سال مالی تا پایان ۱۴۰۵/۰۷/۳۰'`؛ مشابه L19، F57، L64، F83، F90 | تجمعی از ابتدای سال مالی تا پایان ۱۴۰۵/۰۷/۳۰؛ مدت ماهانه نیست. |
| مانده‌ها | B36/F36، B44/F44، B50/F50؛ ردیف 19 و 64 | تاریخ‌های مانده در برخی جداول صریحاً ۱۴۰۵/۰۶/۳۱ و ۱۴۰۵/۰۷/۳۰ هستند؛ برخی فقط اول/پایان ماه نوشته شده‌اند. |
| دوره مقایسه‌ای | — | ستون مستقل سال قبل یا ماه قبل به‌عنوان عملکرد مقایسه‌ای مشاهده نشد. ۱۴۰۵/۰۶/۳۱ در این جداول نقطه مرجع/ابتدای ماه است، نه یک ستون مقایسه‌ای شش‌ماهه. |
| تاریخ انتشار | — | تاریخ انتشار گزارش در این Workbook مشخص نشده؛ آن را با تاریخ پایان دوره یکی نمی‌گیریم. |

## ۳. ساختار Sheetها و جدول‌های Excel

`Recovered_Sheet1` تنها Sheet است و تمام 11 بخش قابل تشخیص زیر را در خود دارد. Sheet دیگری برای تطبیق یا پشتیبان وجود ندارد.

| محدوده | عنوان/سرعنوان | ساختار زمانی و محتوا |
|---|---|---|
| A3:F16 | `گزارش فعالیت ماهانه`؛ `درآمدهای عملیاتی محقق شده` | خلاصه درآمدهای YTD تا ۱۴۰۵/۰۶/۳۱، اصلاح، YTD اصلاح‌شده، ماه جاری و YTD تا پایان ۱۴۰۵/۰۷/۳۰. A16 هشدار می‌دهد تمام اقلام درآمد عملیاتی را پوشش نمی‌دهد. |
| A17:L33 | `وضعیت تسهیلات اعطایی` | برای هر نوع تسهیلات: مانده اول ماه، اصلاح، مانده اصلاح‌شده، اعطا و وصول طی دوره، مانده پایان، درآمد YTD، اصلاح درآمد، YTD اصلاح‌شده، درآمد یک‌ماهه و جمع YTD تا پایان ماه. |
| A34:F41 | `سپرده گذاری ها` | مانده در ۱۴۰۵/۰۶/۳۱، اصلاح، مانده اصلاح‌شده، خالص افزایش/کاهش یک‌ماهه، مانده در ۱۴۰۵/۰۷/۳۰. |
| A42:F47 | `سرمایه گذاری در اوراق بدهی` | مانده اوراق، اصلاح، خالص افزایش/کاهش یک‌ماهه و مانده در ۱۴۰۵/۰۷/۳۰. |
| A48:F54 | `سرمایه گذاری در سهام` | مانده کوتاه/بلندمدت، ذخیره کاهش ارزش، تغییر دوره و مانده پایانی. |
| A55:F61 | `هزینه های مرتبط با عملیات` | خلاصه هزینه سود سپرده، هزینه مالی و هزینه کارمزد؛ همان الگوی YTD، اصلاح، ماهانه و YTD تا پایان ماه. A61 می‌گوید همه اقلام هزینه عملیاتی را در برنمی‌گیرد. |
| A62:L80 | `وضعیت سپرده ها` | انواع سپرده، مانده اول/پایان، دریافت و تسویه طی دوره، و سود/هزینه سپرده در YTD و ماه جاری. |
| A81:F87 | `هزینه های مالی` | تفصیل هزینه مالی تسهیلات دریافتی از بانک‌ها و بانک مرکزی و سایر هزینه‌های مالی. |
| A88:F95 | `سایر درآمد ها و هزینه های غیر عملیاتی` | سود/زیان محقق‌شده تجمعی و ماهانه، به تفکیک فروش دارایی، وثیقه، سرمایه‌گذاری و سایر. |
| A96:H113 | `خالص وضعیت باز ارزی` | مانده خالص باز به تفکیک ارز، اصلاح، تغییر دوره و ستون مبنای تسعیر. |
| A114:A118 | کادرهای توضیح | شرح اصلاحات، توضیح یک‌ماهه و توضیح تجمعی؛ متن توضیحی است. |

واحد در A9، A18، A35، A43، A49، A56، A63، A82، A89 و A97 به‌صورت `کلیه مبالغ به میلیون ریال است` اعلام شده است. برای A98:H113 عنوان B98 `مبلغ ارزی` است و واحد/مقیاس عددیِ مبلغ ارزی جداگانه توضیح داده نشده؛ عنوان ارزی و ردیف ارز را باید با هم نگه داشت. نرخ ریالی G:H ویژگی تسعیر است.

## ۴. جدول کامل شواهد اقلام

در این جدول هر ردیف، یک عنوان ردیفی/موضوع اقتصادی است؛ برای ردیف‌هایی که چند نوع داده درباره یک موضوع دارند، محدوده‌ها و نوع هر داده جداگانه ذکر شده است. عناوین فارسی همان متن سلول هستند. در ستون دوره، `ماهانه` یعنی ستون صریح یک‌ماهه؛ `YTD` یعنی از ابتدای سال مالی تا تاریخ پایان؛ «مانده/جریان» را از هم جدا کرده‌ایم. ستون «نگاشت پیشنهادی/نامزد Metric (غیرمصوب)» در ردیف‌های تک‌ماهیته، نگاشت پیشنهادی به یکی از شش دستهٔ اصلی را نشان می‌دهد؛ در ردیف‌های دارای چند نوع داده، نامزد خانواده مفهومی/Metric یا نگاشت هر محدودهٔ ستونی را ثبت می‌کند. هر عنوانی که عین یکی از شش دستهٔ اصلی نیست صرفاً نامزد مفهومی است و زیرمجموعهٔ مصوب محسوب نمی‌شود. برای موضوعات چندماهیته، هر محدوده/گروه ستون باید جداگانه به یک دستهٔ اصلی نگاشت شود.

| # | Sheet | Cell/Range | عنوان اصلی فارسی | عنوان والد | نوع داده | نگاشت پیشنهادی/نامزد Metric (غیرمصوب) | واحد | دوره | توضیح |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | Recovered_Sheet1 | A11 | `درآمد تسهیلات اعطایی` | درآمدهای عملیاتی محقق شده | درآمد | درآمد تسهیلات اعطایی | میلیون ریال | YTD تا ۱۴۰۵/۰۶/۳۱، اصلاح/اصلاح‌شده، ماهانه تا ۱۴۰۵/۰۷/۳۰ و YTD تا پایان ماه | خلاصه با جزئیات A20:A32 و جمع A33 هم‌پوشان است. |
| 2 | Recovered_Sheet1 | A12 | `درآمد سپرده گذاری` | درآمدهای عملیاتی محقق شده | درآمد | درآمد سرمایه‌گذاری‌ها و اوراق بهادار | میلیون ریال | همان B:F ردیف 10 | درآمد سپرده‌گذاری است، نه مانده خود سپرده‌گذاری A37:A40. |
| 3 | Recovered_Sheet1 | A13 | `درآمد اوراق بدهی` | درآمدهای عملیاتی محقق شده | درآمد | درآمد سرمایه‌گذاری‌ها و اوراق بهادار | میلیون ریال | همان B:F ردیف 10 | جریان درآمدی؛ با مانده اوراق A45:A46 یکی نیست. |
| 4 | Recovered_Sheet1 | A14 | `درآمد سرمایه گذاری ها` | درآمدهای عملیاتی محقق شده | درآمد؛ علامت ماه جاری با عنوان درآمد سازگار نیست | درآمد سرمایه‌گذاری‌ها و اوراق بهادار؛ جهت مقدار E14 نیازمند قاعده | میلیون ریال | همان B:F ردیف 10 | E14 مقدار منفی دارد؛ صرفاً از روی علامت آن را هزینه فرض نمی‌کنیم. |
| 5 | Recovered_Sheet1 | A15 | `درامد کارمزد` | درآمدهای عملیاتی محقق شده | درآمد | درآمد کارمزد خدمات بانکی | میلیون ریال | همان B:F ردیف 10 | املای عنوان عین فایل؛ نوع خدمت در این جدول تفکیک نشده. |
| 6 | Recovered_Sheet1 | A20؛ B20:G20؛ H20:L20 | `فروش اقساطي` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ ستون‌های مانده، اعطا/وصول و درآمد هرکدام به دستهٔ اصلی متناظر خود نگاشت می‌شوند | میلیون ریال | مانده اول/پایان؛ اعطا/وصول طی دوره؛ درآمد YTD، اصلاح‌شده، ماهانه و جمع YTD | موضوع واحد در ستون‌های مختلف ماهیت‌های متفاوت دارد. |
| 7 | Recovered_Sheet1 | A21؛ B21:G21؛ H21:L21 | `جعاله` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | اصلاح و جمع با اقلام درآمدی/مانده‌ای دوباره‌شماری نشود. |
| 8 | Recovered_Sheet1 | A22؛ B22:G22؛ H22:L22 | `مرابحه` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | نوع تسهیلات ویژگی قلم است. |
| 9 | Recovered_Sheet1 | A23؛ B23:G23؛ H23:L23 | `اجاره به شرط تمليک` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | عنوان دقیق عین فایل. |
| 10 | Recovered_Sheet1 | A24؛ B24:G24؛ H24:L24 | `سلف` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | مقادیر صریح سلول‌ها استفاده می‌شود؛ از ساختار، درآمد یا گردش اضافه استنباط نمی‌کنیم. |
| 11 | Recovered_Sheet1 | A25؛ B25:G25؛ H25:L25 | `مضاربه` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | نوع تسهیلات ویژگی قلم است. |
| 12 | Recovered_Sheet1 | A26؛ B26:G26؛ H26:L26 | `مشارکت مدني` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | عنوان دقیق عین فایل. |
| 13 | Recovered_Sheet1 | A27؛ B27:G27؛ H27:L27 | `خريد دين` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | نوع تسهیلات ویژگی قلم است. |
| 14 | Recovered_Sheet1 | A28؛ B28:G28؛ H28:L28 | `بدهکاران بابت اعتبارات اسنادي پرداخت شده` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات؛ ماهیت درآمد نامشخص | نامشخص؛ دسته درآمدی منوط به تعریف مالک | میلیون ریال | درآمد ستونی H:L دارد | از عنوان روشن نیست درآمد سودی، کارمزد یا بازیافت/مانده دریافتنی است. |
| 15 | Recovered_Sheet1 | A29؛ B29:G29؛ H29:L29 | `بدهکاران بابت ضمانت نامه هاي پرداخت شده` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات؛ ماهیت درآمد نامشخص | نامشخص؛ دسته درآمدی منوط به تعریف مالک | میلیون ریال | درآمد ستونی H:L دارد | از عنوان به‌تنهایی ماهیت درآمدی تعیین نمی‌شود. |
| 16 | Recovered_Sheet1 | A30؛ B30:G30؛ H30:L30 | `تسهيلات ارزي` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ ارز ویژگی است | میلیون ریال | مانده/جریان؛ درآمد YTD، ماهانه و تجمعی | درآمد تسهیلات ارزی، معادل درآمد عملیات ارزی نیست. |
| 17 | Recovered_Sheet1 | A31؛ B31:G31؛ H31:L31 | `تسهيلات قرض الحسنه` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی؛ مانده/جریان جدا | میلیون ریال | همان الگوی A20 | نبود مقدار غیرصفر در بخشی از ستون‌ها را به قلم دیگری تعمیم نمی‌دهیم. |
| 18 | Recovered_Sheet1 | A32؛ B32:G32؛ H32:L32 | `ساير تسهيلات` | وضعیت تسهیلات اعطایی | مانده/وضعیت، مقدار و حجم عملیات، درآمد | درآمد تسهیلات اعطایی | میلیون ریال | همان الگوی A20 | ترکیب «سایر» از این فایل مشخص نیست. |
| 19 | Recovered_Sheet1 | A91 | `سود (زيان) ناشي از فروش داراييهای ثابت مشهود و نامشهود` | سایر درآمد ها و هزینه های غیر عملیاتی | نامشخص؛ سود/زیان دوحالته | سایر درآمدها/سایر هزینه‌ها حسب ماهیت؛ تصمیم لازم | میلیون ریال | YTD، اصلاح، ماهانه و تجمعی در B:F ردیف 90 | نتیجه سود یا زیان را از عنوان قطعی نمی‌کنیم. |
| 20 | Recovered_Sheet1 | A92 | `سود( زيان) ناشي از فروش وثايق تمليکي` | سایر درآمد ها و هزینه های غیر عملیاتی | نامشخص؛ سود/زیان دوحالته | سایر درآمدها/سایر هزینه‌ها حسب ماهیت؛ تصمیم لازم | میلیون ریال | همان B:F ردیف 90 | نیازمند قاعده برای سود و زیان است. |
| 21 | Recovered_Sheet1 | A93 | `سود( زيان) ناشي از فروش سرمایه گذاری ها` | سایر درآمد ها و هزینه های غیر عملیاتی | نامشخص؛ سود/زیان دوحالته | درآمد/هزینه مرتبط با سرمایه‌گذاری‌ها یا سایرها؛ تصمیم لازم | میلیون ریال | همان B:F ردیف 90 | ممکن است با درآمد سرمایه‌گذاری A14 هم‌پوشانی داشته باشد. |
| 22 | Recovered_Sheet1 | A94 | `سایر` | سایر درآمد ها و هزینه های غیر عملیاتی | نامشخص | سایر درآمدها/سایر هزینه‌ها؛ شرح اجزا لازم است | میلیون ریال | همان B:F ردیف 90 | عنوان و ماهیت اقلام ترکیبی معلوم نیست. |
| 23 | Recovered_Sheet1 | A58 | `هزینه سود سپرده ها` | هزینه های مرتبط با عملیات | هزینه | هزینه سود سپرده‌ها | میلیون ریال | YTD، اصلاح، YTD اصلاح‌شده، ماهانه و YTD تا پایان ماه در B:F | با A80 و تفصیل A65:A79 هم‌پوشان است. |
| 24 | Recovered_Sheet1 | A59 | `هزینه های مالی` | هزینه های مرتبط با عملیات | هزینه | سایر هزینه‌ها | میلیون ریال | همان B:F ردیف 57 | با تفصیل هزینه مالی A84:A87 هم‌پوشان است. |
| 25 | Recovered_Sheet1 | A60 | `هزینه کارمزد` | هزینه های مرتبط با عملیات | هزینه | هزینه کارمزد و خدمات بانکی | میلیون ریال | همان B:F ردیف 57 | نوع کارمزد/خدمت تفکیک نشده. |
| 26 | Recovered_Sheet1 | A65؛ B65:G65؛ H65:L65 | `سپرده هاي قرض الحسنه جاري ريالي` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | هزینه سود سپرده‌ها فقط در H:L؛ مانده/جریان در B:G | میلیون ریال | مانده اول/پایان، دریافت/تسویه؛ هزینه YTD و ماهانه | نام نوع سپرده ویژگی مانده است؛ هزینه با مبلغ ستون جدا می‌شود. |
| 27 | Recovered_Sheet1 | A66؛ B66:G66؛ H66:L66 | `سپرده هاي قرض الحسنه جاري ارزي` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65؛ ارز ویژگی است | میلیون ریال | همان الگوی A65 | نوع سپرده و ارز با هزینه یکی نیستند. |
| 28 | Recovered_Sheet1 | A67؛ B67:G67؛ H67:L67 | `سپرده هاي قرض الحسنه پس انداز ريالي` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | هزینه سود سپرده‌ها در H:L؛ مانده/جریان در B:G | میلیون ریال | همان الگوی A65 | — |
| 29 | Recovered_Sheet1 | A68؛ B68:G68؛ H68:L68 | `سپرده هاي قرض الحسنه پس انداز ارزي` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65؛ ارز ویژگی است | میلیون ریال | همان الگوی A65 | — |
| 30 | Recovered_Sheet1 | A69؛ B69:G69؛ H69:L69 | `سپرده هاي کوتاه مدت` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | هزینه سود سپرده‌ها در H:L؛ مانده/جریان در B:G | میلیون ریال | همان الگوی A65 | با هزینه خلاصه A58/A80 خطر دوباره‌شماری دارد. |
| 31 | Recovered_Sheet1 | A70؛ B70:G70؛ H70:L70 | `سپرده هاي کوتاه مدت ويژه` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65 | میلیون ریال | همان الگوی A65 | — |
| 32 | Recovered_Sheet1 | A71؛ B71:G71؛ H71:L71 | `سپرده هاي بلند مدت يک ساله` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65 | میلیون ریال | همان الگوی A65 | — |
| 33 | Recovered_Sheet1 | A72؛ B72:G72؛ H72:L72 | `سپرده هاي بلند مدت دو ساله` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65 | میلیون ریال | همان الگوی A65 | — |
| 34 | Recovered_Sheet1 | A73؛ B73:G73؛ H73:L73 | `سپرده هاي بلند مدت سه ساله` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65 | میلیون ریال | همان الگوی A65 | — |
| 35 | Recovered_Sheet1 | A74؛ B74:G74؛ H74:L74 | `سپرده هاي بلند مدت چهار ساله` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65 | میلیون ریال | همان الگوی A65 | — |
| 36 | Recovered_Sheet1 | A75؛ B75:G75؛ H75:L75 | `سپرده هاي بلند مدت پنج ساله` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65 | میلیون ریال | همان الگوی A65 | — |
| 37 | Recovered_Sheet1 | A76؛ B76:G76؛ H76:L76 | `گواهي سپرده ويژه سرمايه گذاري عام` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | وضعیت/نوع ابزار؛ هر هزینه در H:L به هزینه سود سپرده‌ها نگاشت شود | میلیون ریال | همان الگوی A65 | تصمیم لازم است که نام گواهی صرفاً صفت نوع سپرده/ابزار تلقی شود. |
| 38 | Recovered_Sheet1 | A77؛ B77:G77؛ H77:L77 | `سپرده هاي کوتاه مدت ارزي` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | هزینه سود سپرده‌ها در H:L؛ ارز ویژگی است | میلیون ریال | همان الگوی A65 | — |
| 39 | Recovered_Sheet1 | A78؛ B78:G78؛ H78:L78 | `سپرده هاي بلندمدت ارزي` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | همان دسته‌بندی A65؛ ارز ویژگی است | میلیون ریال | همان الگوی A65 | — |
| 40 | Recovered_Sheet1 | A79؛ B79:G79؛ H79:L79 | `ساير` | وضعیت سپرده ها | مانده/وضعیت، مقدار و حجم عملیات، هزینه | وضعیت/هزینه بر اساس ستون؛ ترکیب ردیف نیازمند توضیح | میلیون ریال | همان الگوی A65 | عنوان «سایر» برای ماهیت دقیق کافی نیست. |
| 41 | Recovered_Sheet1 | A84 | `هزینه مالی تسهیلات دریافتی از سایر بانک ها و موسسات اعتباری` | هزینه های مالی | هزینه | سایر هزینه‌ها | میلیون ریال | YTD، اصلاح، YTD اصلاح‌شده، ماهانه، جمع YTD در B:F ردیف 83 | هزینه تأمین مالی؛ جمع A87 با این قلم و ریزها هم‌پوشان است. |
| 42 | Recovered_Sheet1 | A85 | `هزینه مالی تسهیلات دریافتی از بانک مرکزی` | هزینه های مالی | هزینه | سایر هزینه‌ها | میلیون ریال | همان B:F ردیف 83 | هزینه تأمین مالی. |
| 43 | Recovered_Sheet1 | A86 | `سایر هزینه های مالی` | هزینه های مالی | هزینه | سایر هزینه‌ها | میلیون ریال | همان B:F ردیف 83 | ترکیب هزینه‌ها نامشخص است. |
| 44 | Recovered_Sheet1 | A37 | `سپرده هاي ديداري ريالي نزد بانک ها` | سپرده گذاری ها | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها؛ خالص تغییر به مقادیر/حجم عملیات با احتیاط | میلیون ریال | مانده ۱۴۰۵/۰۶/۳۱ و ۱۴۰۵/۰۷/۳۰؛ تغییر یک‌ماهه | سپرده‌گذاری بانک نزد بانک‌هاست؛ با سپرده مشتریان A65:A79 متفاوت است. |
| 45 | Recovered_Sheet1 | A38 | `سپرده هاي ديداري ارزي نزد بانک ها` | سپرده گذاری ها | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها؛ ارز ویژگی است | میلیون ریال | همان تاریخ‌ها و تغییر یک‌ماهه | E38 تغییر خالص است، نه حجم ناخالص معاملات. |
| 46 | Recovered_Sheet1 | A39 | `سپرده هاي مدت دار ريالي نزد بانک ها` | سپرده گذاری ها | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها | میلیون ریال | همان تاریخ‌ها و تغییر یک‌ماهه | — |
| 47 | Recovered_Sheet1 | A40 | `سپرده هاي مدت دار ارزي نزد بانک ها` | سپرده گذاری ها | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها؛ ارز ویژگی است | میلیون ریال | همان تاریخ‌ها و تغییر یک‌ماهه | — |
| 48 | Recovered_Sheet1 | A45 | `اوراق بهادار دولتي` | سرمایه گذاری در اوراق بدهی | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها | میلیون ریال | مانده ۱۴۰۵/۰۶/۳۱ و ۱۴۰۵/۰۷/۳۰؛ خالص تغییر یک‌ماهه | با درآمد اوراق A13 متفاوت است. |
| 49 | Recovered_Sheet1 | A46 | `ساير اوراق` | سرمایه گذاری در اوراق بدهی | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها | میلیون ریال | همان تاریخ‌ها و تغییر یک‌ماهه | نوع اوراق از عنوان مشخص نیست. |
| 50 | Recovered_Sheet1 | A51 | `کوتاه مدت` | سرمایه گذاری در سهام | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها | میلیون ریال | مانده ۱۴۰۵/۰۶/۳۱ و ۱۴۰۵/۰۷/۳۰؛ تغییر یک‌ماهه | نوع/سررسید سرمایه‌گذاری، ویژگی است. |
| 51 | Recovered_Sheet1 | A52 | `بلندمدت` | سرمایه گذاری در سهام | مانده/وضعیت؛ تغییر ماهانه | مانده‌ها و وضعیت‌ها | میلیون ریال | همان تاریخ‌ها و تغییر یک‌ماهه | — |
| 52 | Recovered_Sheet1 | A53 | `ذخيره کاهش ارزش` | سرمایه گذاری در سهام | مانده/وضعیت | مانده‌ها و وضعیت‌ها؛ اثر هزینه‌ای مستقل از این جدول اثبات نشده | میلیون ریال | مانده و تغییر یک‌ماهه در B:F | ذخیره در جدول وضعیت آمده؛ آن را هزینه دوره فرض نمی‌کنیم. |
| 53 | Recovered_Sheet1 | A100 | `درهم` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها؛ درآمد/هزینه عملیات ارزی تعیین نشده | مبلغ ارزی؛ مقیاس جداگانه نامشخص | وضعیت تا ۱۴۰۵/۰۶/۳۱، اصلاح، تغییر و ستون انتهایی با عنوان ۱۴۰۵/۰۷/۳۰ | ارز بُعد/ویژگی است؛ G100 تاریخ نرخ و H100 نرخ ریالی ویژگی‌اند. |
| 54 | Recovered_Sheet1 | A101 | `دلار استراليا` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | نرخ/تاریخ نرخ در G:H ویژگی است. |
| 55 | Recovered_Sheet1 | A102 | `دلار کانادا` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 56 | Recovered_Sheet1 | A103 | `فرانک` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | عنوان فرانک بدون نام کشور/منطقه دیگر است؛ تکمیل نمی‌شود. |
| 57 | Recovered_Sheet1 | A104 | `يوان` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 58 | Recovered_Sheet1 | A105 | `يورو` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 59 | Recovered_Sheet1 | A106 | `پوند` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | عنوان پوند بدون نام کشور/منطقه دیگر است؛ تکمیل نمی‌شود. |
| 60 | Recovered_Sheet1 | A107 | `روپيه هند` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 61 | Recovered_Sheet1 | A108 | `ين` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 62 | Recovered_Sheet1 | A109 | `وون` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 63 | Recovered_Sheet1 | A110 | `ريال عمان` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 64 | Recovered_Sheet1 | A111 | `روبل` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 65 | Recovered_Sheet1 | A112 | `لير ترکيه` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |
| 66 | Recovered_Sheet1 | A113 | `دلار` | خالص وضعیت باز ارزی | مانده/وضعیت ارزی | مانده‌ها و وضعیت‌ها | مبلغ ارزی؛ مقیاس جداگانه نامشخص | همان B:F ردیف 99 | — |

## ۵. جمع‌بندی دسته‌بندی اقلام

**مرز Taxonomy:** شش دستهٔ اصلی گزارش فعالیت ماهانه هم‌سطح‌اند. عنوان‌ها و Metricهای جزئی این گزارش صرفاً شواهد و نامزدهای مفهومی‌اند؛ زیرمجموعه‌های چهار دستهٔ درآمد و هزینه هنوز نهایی یا تصویب نشده‌اند. این گزارش آن زیرمجموعه‌ها را تصویب نمی‌کند و هیچ‌یک از دسته‌های ماهانه به گزارش‌های دوره‌ای تعمیم داده نمی‌شود.

### درآمدهای عملیاتی

اقلام روشن: درآمد تسهیلات اعطایی (A11 و ریزهای A20:A32)، درآمد سپرده‌گذاری (A12)، درآمد اوراق بدهی (A13)، درآمد سرمایه‌گذاری‌ها (A14) و درآمد کارمزد (A15). این‌ها در نمونه با عنوان و زمینهٔ عملیاتی گزارش شده‌اند، اما نام‌گذاری آن‌ها در سطح Metric/خانواده مفهومی همچنان پیش‌نویس است. A14 دارای مقدار ماهانه منفی است و A28:A29 در جدول درآمد آمده‌اند اما ماهیت اقتصادی‌شان فقط از عنوان قابل اثبات نیست. A16 هم تصریح می‌کند فهرست درآمد عملیاتی کامل نیست.

### درآمدهای غیرعملیاتی

در این نمونه، قلمی که بتوان آن را بدون ابهام در این دسته قرار داد احراز نشده است. A91:A94 با عنوان سود/زیان غیرعملیاتی گزارش شده‌اند، اما جهت سود/زیان و قاعدهٔ تفکیک آن‌ها میان درآمدهای غیرعملیاتی و هزینه‌های غیرعملیاتی هنوز به تصمیم مالک نیاز دارد؛ بنابراین فعلاً به هیچ‌یک از این دو دسته منتسب نمی‌شوند.

### هزینه‌های عملیاتی

هزینه سود سپرده‌ها (A58 و ریز A65:A79/H:L) و هزینه کارمزد (A60) در بخش هزینه‌های مرتبط با عملیات گزارش شده‌اند. هزینه مالی (A59 و ریز A84:A86) هزینه است، اما عملیاتی یا غیرعملیاتی بودن آن از شواهد موجود قطعی نیست و تا روشن‌شدن ماهیتش به هیچ‌یک از دو دستهٔ هزینه‌ای منتسب نمی‌شود. هزینه‌های صریح عملیات ارزی و سرمایه‌گذاری در این فایل شناسایی نشدند؛ هشدار A61 نیز ناقص‌بودن اقلام هزینه عملیاتی را اعلام می‌کند.

### هزینه‌های غیرعملیاتی

در این نمونه، هزینهٔ غیرعملیاتی مستقلی که انتساب آن قطعی باشد احراز نشده است. A59/A84:A86 از نظر عملیاتی یا غیرعملیاتی بودن باز هستند و A91:A94 نیز اقلام دوحالتهٔ سود/زیان‌اند؛ هیچ‌کدام بدون قاعده و تصمیم مالک به این دسته منتسب نمی‌شوند.

### مانده‌ها و وضعیت‌ها

مانده تسهیلات (B:D/G در A20:A32)، مانده سپرده‌گذاری بانک نزد بانک‌ها (A37:A40)، اوراق بدهی (A45:A46)، سرمایه‌گذاری سهام (A51:A53)، مانده سپرده‌های مشتریان (B:D/G در A65:A79) و موقعیت باز ارزی (B:D/F در A100:A113) در دستهٔ اصلی «مانده‌ها و وضعیت‌ها» قرار می‌گیرند. تعهدات/اعتبارات اسنادی و ضمانت‌نامه‌ها در این فایل به‌صورت جدول مستقل مانده تعهدات دیده نمی‌شوند؛ A28:A29 عنوان بدهکاران بابت موارد پرداخت‌شده دارند و نباید بدون تعریف به مانده تعهدات تعبیر شوند.

### مقادیر و حجم عملیات

داده‌های صریح شامل مبالغ تسهیلات اعطایی/وصولی (E:F در A20:A32)، سپرده‌های دریافتی/تسویه‌شده (E:F در A65:A79) و تغییرات خالص ماهانه مانده سپرده‌گذاری/اوراق/سهام (E در جدول‌های A36، A44، A50) است. این‌ها جریان‌های مبلغی‌اند، نه تعداد خدمات. تغییر خالص لزوماً حجم ناخالص خرید/فروش یا عملیات را نشان نمی‌دهد. تعداد تراکنش یا حجم خدمت بانکی در فایل مشاهده نشد. وضعیت باز ارزی نیز موقعیت است، نه حجم معاملات ارز.

## ۶. جمع‌ها و خطر دوباره‌شماری

| جمع/محدوده | با چه چیزی هم‌پوشان است | نحوه برخورد پیشنهادی |
|---|---|---|
| A11 در برابر A20:A32 و جمع A33 | درآمد تسهیلات در خلاصه با ریز محصولی و جمع ریز | برای گزارش‌گیری یک سطح را انتخاب کنید؛ جمع را با جزئیات جمع نزنید. |
| A33 | جمع مانده، اعطا، وصول و درآمد ستون‌های ریز تسهیلات | کنترل جمع/نمایش است، قلم اقتصادی مستقل نیست. |
| A58 در برابر A80 و H:L ردیف‌های A65:A79 | خلاصه هزینه سود سپرده در برابر تفصیل به نوع سپرده | یکی از سطح‌ها برای ثبت قلم انتخاب شود؛ جمع و اجزا دوباره‌شماری نشوند. |
| A59 در برابر A87 و A84:A86 | خلاصه هزینه مالی در برابر جزئیات و جمع | ثبت یا جزئیات یا جمع، مطابق قاعده مالک. |
| A60 | قلم خلاصه هزینه کارمزد | یادداشت A61 می‌گوید این خلاصه همه هزینه عملیاتی را پوشش نمی‌دهد؛ نبود جزئیات به معنی کامل بودن نیست. |
| A41، A47، A54 | جمع وضعیت سپرده‌گذاری، اوراق و سهام | جمع‌های کنترلی/نمایشی، نه قلم مستقل در کنار اجزا. |
| A80 | جمع سپرده‌ها، گردش‌ها و هزینه سود در ستون‌های مختلف | هر ستون مستقل معنا دارد؛ A80 را با ریزها دوباره جمع نکنید. |
| A95 | جمع سود/زیان غیرعملیاتی A91:A94 | به دلیل ماهیت دوطرفه اجزا، جهت جمع هم با تعریف حسابداری تعیین شود. |
| C/I ستون‌های `اصلاحات` | تعدیل مبالغ دوره/مانده در ردیف مجاور | ویژگی تعدیل است، نه قلم یا دوره مستقل؛ مقدار اصلی و اصلاح‌شده هم‌زمان جمع نشوند. |

## ۷. تفاوت داده مستقل با ویژگی یا شاخص

- **ویژگی/طبقه‌بند:** نوع تسهیلات (A20:A32)، نوع سپرده (A65:A79)، نوع اوراق (A45:A46)، کوتاه/بلندمدت بودن سرمایه‌گذاری (A51:A52)، ارز (A100:A113).
- **مبلغ و واحد:** مبالغ جداول اصلی به میلیون ریال‌اند؛ این واحد، قلم اقتصادی جداگانه نیست. مبلغ ارزی ستون B در A98:H113 واحد/مقیاس جداگانه توضیح‌داده‌شده ندارد.
- **اصلاح:** ستون‌های C یا I با عنوان `اصلاحات` به قلم/دوره مربوط‌اند و نباید جدا از آن‌ها ثبت شوند.
- **نرخ تسعیر:** `تاریخ نرخ حواله` و `نرخ-ریال` در G99:H99 صفت موقعیت ارزی هستند، نه درآمد ارزی یا حجم معامله.
- **تاریخ و دوره:** تاریخ‌های سربرگ دوره، ویژگی زمانی مقدارند؛ تاریخ انتشار گزارش ذکر نشده است.
- **جمع:** A33، A41، A47، A54، A80، A87 و A95 جمع‌اند و قلم مستقل نیستند.
- **شرح:** A115، A116 و A118 و کادر A114 متن/یادداشت‌اند؛ به قلم، اصلاح یا دوره مرتبط شوند، نه اینکه مبلغ مستقل تلقی شوند.

## ۸. موارد مبهم و نیازمند تصمیم مالک

1. **هویت ناشر:** نام بانک در عنوان/سلول‌های بررسی‌شده نیست. نام `saman` در فایل به‌تنهایی اثبات هویت حقوقی نیست.
2. **A28:A29:** تعیین شود این‌ها درآمد تسهیلات، کارمزد، بازیافت طلب، یا طبقه دیگری هستند؛ جدول آن‌ها را زیر وضعیت تسهیلات و ستون درآمد قرار داده، اما عنوان ماهیت را به‌تنهایی روشن نمی‌کند.
3. **A14:** قاعده نگاشت علامت منفی در مبلغ ماهانه «درآمد سرمایه گذاری ها» مشخص شود؛ گزارش این مبلغ را تغییر یا بازطبقه‌بندی نمی‌کند.
4. **A91:A94:** برای سود/زیان فروش دارایی، وثیقه و سرمایه‌گذاری و عنوان «سایر»، قاعده نگاشت مثبت/منفی بین درآمد و هزینه و مرز با هزینه‌های مرتبط با سرمایه‌گذاری تعیین شود.
5. **پوشش درآمد/هزینه:** A16 و A61 صریحاً ناقص‌بودن خلاصه‌ها را اعلام می‌کنند. برای نتیجه‌گیری درباره کفایت کامل درآمدهای ارزی/سرمایه‌گذاری و هزینه‌های عملیاتی باید منبع/نمونه کامل‌تری بررسی شود؛ این Task اجازه مراجعه به فایل دیگر نمی‌دهد.
6. **گردش خالص در برابر حجم:** مشخص شود آیا خالص تغییرهای E36، E44 و E50 صرفاً تغییر مانده‌اند یا باید به‌عنوان شاخص عملیاتی در مدل ذخیره شوند. این‌ها حجم ناخالص معامله را نشان نمی‌دهند.
7. **مقیاس مبلغ ارزی:** برای B100:B113، مقیاس واحد ارزی در فایل تصریح نشده است؛ فرض مقیاس یا تبدیل انجام نشود.
8. **تعهدات و خدمات:** این Workbook برای اعتبارات اسنادی/ضمانت‌نامه‌ها مانده تعهد جداگانه و برای خدمات بانکی تعداد/حجم تراکنش نشان نمی‌دهد. این موارد را نمی‌توان صفر فرض کرد.

## ۹. ارزیابی پیش‌نویس و پیشنهادهای نگاشت

- **درآمد تسهیلات:** شواهد فراوان و تفصیلی دارد؛ اما A28:A29 و A14 نیازمند قاعده‌اند و جمع/ریزها باید از هم جدا شوند.
- **درآمد کارمزد خدمات بانکی:** A15 وجود این قلم را در نمونه نشان می‌دهد؛ تفکیک انواع خدمت دیده نمی‌شود. زیرمجموعه‌های دستهٔ درآمدهای عملیاتی هنوز نهایی نشده‌اند و کفایت این داده برای تحلیل جزئی خدمات کارت/انتقال/الکترونیکی از این نمونه قابل تأیید نیست.
- **درآمد عملیات ارزی:** قلم درآمدی مشخص در این نمونه دیده نشد؛ موقعیت باز ارزی جانشین درآمد عملیات ارزی نیست. این عدم مشاهده به معنی صفر بودن یا نبودن چنین درآمدی در سایر گزارش‌ها نیست.
- **درآمد سرمایه‌گذاری‌ها و اوراق بهادار:** A13:A14 درآمد را نشان می‌دهد؛ مانده‌های A45:A53 جدا هستند. A91:A93 سود/زیان فروش، نیازمند قاعده برای دوطرفه‌بودن است.
- **سایر درآمدها:** بخش A88:A95 عنوان ترکیبی غیرعملیاتی دارد؛ A94 «سایر» به‌تنهایی برای نگاشت کافی نیست.
- **هزینه سود سپرده‌ها و هزینه کارمزد:** هر دو صریحاً وجود دارند. برای هزینه سود سپرده، خلاصه و تفصیل هم‌پوشان‌اند.
- **هزینه عملیات ارزی و هزینه مرتبط با سرمایه‌گذاری:** قلم مستقل در فایل مشاهده نشد؛ با هشدار ناقص بودن A61، عدم مشاهده را صفر یا عدم وقوع فرض نکنید.
- **سایر هزینه‌ها:** هزینه مالی A59/A84:A86 قابل نگاشت است. جزئیات سایر هزینه‌های عملیاتی در این نمونه کامل نیست.
- **دو دستهٔ مستقل مانده‌ای و مقداری:** مانده‌های تسهیلات/سپرده/سرمایه‌گذاری و موقعیت ارزی در دستهٔ اصلی «مانده‌ها و وضعیت‌ها» قرار می‌گیرند. اعطا/وصول تسهیلات و دریافت/تسویه سپرده در دستهٔ اصلی «مقادیر و حجم عملیات» قرار می‌گیرند؛ تغییرات خالص سرمایه‌گذاری را با حجم ناخالص برابر نگیرید.
- **هیچ دستهٔ اصلی جدیدی پیشنهاد نمی‌شود.** زیرمجموعه‌های چهار دستهٔ درآمد و هزینه همچنان باز و تصویب‌نشده‌اند؛ موارد مبهم باید تا تصمیم مالک با نوع داده «نامشخص» یا صفت مرتبط باقی بمانند.

## ۱۰. ارزیابی نهایی

**وضعیت: PARTIAL.** فایل واقعاً گزارش فعالیت ماهانه است؛ عنوان A3 و سربرگ‌های صریح یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰ این را اثبات می‌کنند. شواهد برای بررسی چند قلم و Metric نامزد در دسته‌های درآمد و هزینه و تفکیک مانده از جریان کافی است. بااین‌حال، خود گزارش می‌گوید همه درآمدهای عملیاتی (A16) و هزینه‌های عملیاتی (A61) را پوشش نمی‌دهد؛ قلم مستقل درآمد/هزینه ارزی مشاهده نشد؛ ماهیت A28:A29 و A91:A94 و قاعده علامت A14 نامشخص است؛ هویت ناشر و تاریخ انتشار نیز در فایل مشخص نیست. بنابراین نمی‌توان پیش‌نویس را برای کل گزارش‌های ماهانه بانک PASS داد.

### فهرست دقیق محدوده بررسی‌شده

فایل ورودی: `excel/saman.xlsx`؛ Sheet: `Recovered_Sheet1`؛ محدوده ساختاری: `A1:L119`.  
محدوده‌های محتوایی: `A3:F16`, `A17:L33`, `A34:F41`, `A42:F47`, `A48:F54`, `A55:F61`, `A62:L80`, `A81:F87`, `A88:F95`, `A96:H113`, `A114:A118`.

فایل Excel اصلی و گزارش قبلی تغییر نکردند.



---

### Absorbed: DB-STD-002_BANK_quarterly_SAMPLE_REVIEW.md

# DB-STD-002-BANK — بررسی نمونه واقعی گزارش بانکداری

**نوع خروجی:** گزارش ممیزی؛ بدون تغییر کد، پایگاه داده، Schema، مستندات اصلی یا فایل Excel.  
**Task status: PARTIAL**  
**دامنه:** فقط فایل `excel/samanBank.xlsx` و تمام Sheetهای داخل آن بررسی شد. هیچ تستی اجرا نشد.

## ۱. مشخصات فایل و Sheetهای بررسی‌شده

| مورد | نتیجه |
|---|---|
| فایل | `excel/samanBank.xlsx` |
| اندازه | 41,393 بایت |
| عنوان در ویژگی فایل | `صورت‌های مالی میاندوره‌ای 6 ماهه منتهی به 1405/06/31` |
| Sheet | `Recovered_Sheet1`؛ تنها Sheet فایل، قابل مشاهده |
| محدوده استفاده‌شده | A1:M489، 489 ردیف و 13 ستون |
| ساختار | 103 محدوده ادغام‌شده؛ فاقد Excel Table ساخت‌یافته |
| سطر/ستون/Sheet مخفی | ندارد |
| فرمول | مشاهده نشد |

نام ناشر در عنوان فایل یا عنوان صفحه به‌طور صریح درج نشده است؛ بنابراین هویت حقوقی ناشر را از نام فایل یا فهرست شرکت‌های فرعی نتیجه نمی‌گیرم. محتوای فایل درباره بانک و عملیات بانکی است.

این فایل **گزارش فعالیت ماهانه نیست**. صفحه‌های آن با عنوان `خلاصه اطلاعات گزارش تفسیری - صفحه 1` در A3، صفحه 2 در A62 و صفحه 3 در A116 مشخص شده‌اند. از ردیف 192 به بعد، صورت سود و زیان، صورت سود و زیان جامع، صورت وضعیت مالی، صورت تغییرات در حقوق مالکانه و صورت جریان‌های نقدی آمده است. ویژگی فایل نیز آن را گزارش میان‌دوره‌ای شش‌ماهه منتهی به ۱۴۰۵/۰۶/۳۱ معرفی می‌کند. در نتیجه این نمونه برای بررسی اقلام و دسته‌بندی بانکی مفید است، اما جایگزین بررسی واقعی یک فرم فعالیت ماهانه نیست.

**مرز دامنهٔ Taxonomy:** این فایل دربارهٔ گزارش مالی میان‌دوره‌ای شش‌ماهه است، نه گزارش فعالیت ماهانه. هیچ‌یک از شش دستهٔ Taxonomy ماهانه در این سند اعمال یا به‌عنوان دسته‌بندی استفاده نمی‌شود. عنوان‌های بخش‌های ۵ و ۶ فقط نقش‌های داده‌ای مشاهده‌شده (مانده/وضعیت، شمارنده، جریان نقدی و مانند آن) را توصیف می‌کنند؛ استاندارد و طبقه‌بندی گزارش‌های دوره‌ای باید مستقل در DB-STD-003 طراحی و تصویب شود. پیشنهادهای موجود در این پرونده صرفاً ورودی بررسی DB-STD-003 هستند و تصمیم مصوب محسوب نمی‌شوند.

## ۲. ساختار گزارش و جدول‌های شناسایی‌شده

| محدوده | عنوان/موضوع دقیق در فایل | نوع اطلاعات |
|---|---|---|
| A3:M58 | `خلاصه اطلاعات گزارش تفسیری - صفحه 1`؛ از جمله `مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول:`، سپرده‌ها و `اقلام زیر خط:` | مانده‌ها، نسبت‌ها، تعهدات، توضیحات و پیش‌بینی |
| A62:M112 | `خلاصه اطلاعات گزارش تفسیری - صفحه 2`؛ نیروی انسانی، حق‌الوکاله، کفایت سرمایه، تسهیلات و سرمایه‌گذاری | تعداد/نسبت، درآمدهای شش‌ماهه و پیش‌بینی |
| A116:M188 | `خلاصه اطلاعات گزارش تفسیری - صفحه 3`؛ شرکت‌های سرمایه‌پذیر، سایر درآمدها و هزینه‌ها، هزینه اداری و مالی، برنامه تقسیم سود | درآمد/هزینه‌های شش‌ماهه، اطلاعات سرمایه‌گذاری و برنامه |
| A192:M242 | `صورت سود و زیان` (عنوان تکراری در A197) | صورت عملکرد جاری و مقایسه‌ای شش‌ماهه |
| A244:M261 | `صورت سود و زیان جامع` (عنوان تکراری در A249) | سود خالص و سایر اقلام سود جامع |
| A263:M314 | `صورت وضعیت مالی` (عنوان تکراری در A268) | دارایی، بدهی و حقوق مالکانه در تاریخ‌های مختلف |
| A316:M371 | `صورت تغییرات در حقوق مالکانه` (عنوان تکراری در A321) | مانده ابتدا/انتها و تغییرات حقوق مالکانه |
| A373:M429 | `صورت جریان های نقدی` (عنوان تکراری در A378) | دریافت‌ها و پرداخت‌های عملیاتی، سرمایه‌گذاری و تأمین مالی |
| A432:M469 | `شرکت های فرعی` | اطلاعات ثبتی/وضعیت شرکت‌ها؛ نه درآمد یا هزینه مستقل بانک |
| A474:M488 | `شرکت های وابسته` | اطلاعات ثبتی/وضعیت شرکت‌ها؛ نه درآمد یا هزینه مستقل بانک |

در یک Sheet چندین جدول مستقل قرار دارد. سربرگ‌ها و ستون‌های تاریخ یکسان نیستند: مثلاً مانده تسهیلات در A11:K27 پنج گروه وضعیت با دو تاریخ دارد؛ سپرده‌ها در A39:F49 دو تاریخ مانده و دو تاریخ نرخ دارند؛ صورت سود و زیان در A199:D233 دوره جاری و مقایسه‌ای را نشان می‌دهد؛ صورت وضعیت مالی در A270:E312 تاریخ‌های دیگری دارد. گروه‌بندی‌های ادغام‌شده در ردیف‌های 12، 39 و 124 نیز باید همراه سلول‌های زیرمجموعه تفسیر شوند.

## ۳. جدول کامل اقلام درآمدی

عنوان‌های فارسی عیناً از سلول‌های فایل آورده شده‌اند. محدوده‌های گزارش تفسیری و صورت‌های مالی در برخی موارد یک قلم را دوباره با جزئیات/جمع یا در صورت جریان نقدی نشان می‌دهند؛ این‌ها نباید بدون کلید و قاعده تطبیق به‌عنوان رویدادهای درآمدی مستقل جمع شوند.

| آدرس | عنوان دقیق در فایل | ماهیت ?? ???? شواهد و زیرگروه پیشنهادی | جایگاه در چارچوب |
|---|---|---|---|
| A87:A99، جمع در A99 | `فروش اقساطی`، `جعاله`، `اجاره به شرط تملیک`، `سلف`، `مضاربه`، `مشارکت مدنی`، `خرید دین`، `بدهکاران بابت اعتبارات اسنادی پرداخت شده`، `بدهکاران بابت ضمانت نامه های پرداخت شده`، `تسهیلات ارزی`، `تسهیلات قرض الحسنه`، `سایر درآمد تسهیلات اعطایی`، `جمع درآمد حاصل از تسهیلات اعطایی` | درآمدهای مرتبط با تسهیلات. زیرگروه: **درآمد تسهیلات اعطایی**. عنوان‌های ردیف 94 و 95 از متن سلول مشخص نمی‌کنند آیا درآمد کارمزدی، سود یا نوع دیگری از درآمدند؛ در این فرم زیر همین جدول درآمد تسهیلات قرار گرفته‌اند، ولی تفکیک ماهوی‌شان به تصمیم/تعریف داده نیاز دارد. | عمدتاً مشخص؛ ردیف‌های 94–95 نیازمند تعریف دقیق‌تر |
| A100، A102 | `جایزه سپرده قانونی`، `جمع سود حاصل از سپرده گذاری ها` | سود/درآمد سپرده‌گذاری. زیرگروه: **درآمد سرمایه‌گذاری‌ها و اوراق بهادار** یا زیرگروه دقیق‌تر «درآمد سپرده‌گذاری» درون درآمدهای سرمایه‌گذاری. A102 جمع ردیف‌های A100 و A101 است و قلم مستقل برای جمع‌زدن دوباره نیست. | نیازمند روشن‌کردن مرز «سپرده‌گذاری» با درآمد تسهیلات |
| A101 | `سود حاصل از سپرده گذاری در بانکها` | درآمد حاصل از سپرده‌گذاری در بانک‌ها. زیرگروه پیشنهادی: **درآمد سرمایه‌گذاری‌ها و اوراق بهادار**، با تفکیک روشن از درآمد تسهیلات. | جای دارد، اما طبقه دقیق در چارچوب فعلی مبهم است |
| A103 | `درآمد اوراق بدهی و سایر درآمدهای ناشی از سپرده گذاری` | دو منشأ در یک عنوان ترکیب شده‌اند: اوراق بدهی و سایر درآمد ناشی از سپرده. نام ستون/شرح به‌تنهایی اجازه تفکیک نمی‌دهد. | درآمد سرمایه‌گذاری‌ها و اوراق بهادار؛ نیازمند تفکیک/تصمیم |
| A104 | `درآمد حاصل ازتسهیلات اعطایی و سپرده‌گذاری‌ها` | عنوان جمعی که هم تسهیلات و هم سپرده‌گذاری را ترکیب می‌کند؛ در صورت عملکرد تجمیعی است. | زیرگروه مستقل نسازد؛ خطر دوباره‌شماری با A99 و A102 |
| A76 | `سهم بانک از درآمدهای مشاع` | سهم بانک از درآمد مشاع. عنوان درآمدی است، اما ارتباط آن با درآمد تسهیلات، سرمایه‌گذاری یا درآمد دیگری در فایل تفکیک نشده است. | درآمد؛ زیرگروه نیازمند تعریف مالک |
| A77 | `سهم سپرده گذاران از درآمدهای مشاع` | سهم تخصیص‌یافته به سپرده‌گذاران؛ می‌تواند هزینه/تخصیص درآمد باشد، ولی از عنوان نمی‌توان آن را با قطعیت هزینه سود سپرده تلقی کرد. | نیازمند تصمیم؛ خطر دوباره‌شماری با A208 |
| A108 | `درآمد حاصل از سرمایه گذاری در سهام` | درآمد سرمایه‌گذاری در سهام. زیرگروه: **درآمد سرمایه‌گذاری‌ها و اوراق بهادار**. | جای مشخص دارد |
| A109 | `سود(زیان) حاصل از فروش سرمایه گذاری` | عنوان دوحالته سود/زیان حاصل از فروش است؛ تبدیل آن به درآمد یا هزینه صرفاً با عنوان ممکن نیست. | نیازمند قاعده سود/زیان یا تصمیم مالک |
| A110 | `سود (زیان) تعدیل ذخیره کاهش ارزش سرمایه گذاریها` | تعدیل ذخیره می‌تواند اثر مثبت یا منفی داشته باشد؛ ماهیت یک‌طرفه ندارد. | نیازمند تصمیم؛ احتمال هم‌پوشانی با درآمد/هزینه سرمایه‌گذاری |
| A111 | `جمع درآمدهای حاصل از سرمایه گذاری` | جمع جدول سرمایه‌گذاری در A108:A110؛ قلم جمع مستقل نیست. | درآمد سرمایه‌گذاری‌ها؛ جمع/کنترل، نه داده مجزای درآمد |
| F126:F134 و I126:I134؛ عنوان ستون‌ها در F125 و I125 | `درآمد سرمایه گذاری - میلیون ریال` | درآمد سرمایه‌گذاری به تفکیک شرکت سرمایه‌پذیر و دوره‌های شش‌ماهه؛ ستون‌های F و I متعلق به دو دوره جدا هستند. هر شرکت/دوره می‌تواند مقدار درآمدی داشته باشد؛ نام شرکت و سال مالی آن صفت/مرجع انتساب‌اند. | درآمد سرمایه‌گذاری‌ها و اوراق بهادار؛ خطر دوباره‌شماری با صورت عملکرد |
| A139، جمع A141 | `ساير درآمد ها`، `جمع سایر درآمدهای عملیاتی` | درآمد عملیاتی دیگر، با جمع در A141. زیرگروه: **سایر درآمدها**. | جای مشخص دارد؛ جمع تکراری محسوب شود |
| A153، جمع A155 | `ساير درآمد ها`، `جمع خالص سایر درآمدها و هزینه ها` | درآمد «سایر» در جدول خالص سایر درآمدها/هزینه‌ها؛ رابطه دقیق آن با A219 و A215 از عنوان به تنهایی معلوم نیست. | **سایر درآمدها** به‌صورت ناخالص قابل ثبت؛ با احتیاط در برابر دوباره‌شماری |
| A202 | `درآمد تسهيلات اعطايي` | سرفصل صورت سود و زیان؛ جمع درآمد تسهیلات، هم‌پوشان با A87:A99/A99 و A104. | درآمد تسهیلات اعطایی؛ سرفصل جمعی، دوباره‌شماری محتمل |
| A203 | `درآمد سپرده گذاری در بانک ها و موسسات اعتباری غیر بانکی` | درآمد سپرده‌گذاری. | درآمد سرمایه‌گذاری‌ها/سپرده‌گذاری؛ هم‌پوشان با A101/A102 و بخشی از A104 |
| A204 | `درآمد سرمایه گذاری در اوراق بدهی` | درآمد اوراق بدهی. | درآمد سرمایه‌گذاری‌ها و اوراق بهادار |
| A205 | `سود(زیان)سرمایه گذاری در سهام و سایر اوراق بهادار` | نتیجه خالص سود یا زیان سرمایه‌گذاری در ابزارهای بهادار؛ دوحالته. | زیرگروه سرمایه‌گذاری در صورت سود؛ نیازمند قاعده برای ثبت زیان |
| A206 | `جایزه سپرده قانونی` | درآمد/جایزه مربوط به سپرده قانونی؛ تکرار همان عنوان A100 در صورت سود و زیان. | جایگاه در درآمدهای سرمایه‌گذاری/سپرده؛ خطر دوباره‌شماری |
| A210 | `درآمد کارمزد` | درآمد کارمزدی. زیرگروه: **درآمد کارمزد خدمات بانکی**. در این نمونه ریز خدمت/نوع کارمزد ارائه نشده است. | جای مشخص دارد؛ زیرگروه پوشش کافی دارد اما داده جزئی وجود ندارد |
| A212 | `سود(زیان)مبادلات و معاملات ارزی` | درآمد/زیان خالص معاملات ارزی؛ عنوان دوحالته است و اجزای ناخالص را جدا نمی‌کند. | **درآمد عملیات ارزی** فقط با قاعده‌ای برای زیان؛ تطبیق هم‌زمان با هزینه ارزی لازم است |
| A215 | `سایر درآمدها و هزینه های عملیاتی` | سرفصل مختلط درآمد و هزینه در یک قلم خالص/ترکیبی؛ تفکیک درآمد از هزینه با این ردیف ممکن نیست. | نیازمند تصمیم/تفکیک؛ «سایر درآمدها» به تنهایی کافی نیست |
| A217 | `سود(زیان) سرمایه گذاری های مرتبط با فعالیت های غیر بانکی` | سود/زیان سرمایه‌گذاری‌های غیربانکی؛ دوحالته و ممکن است با A205 یا A219 هم‌پوشانی داشته باشد. | نیازمند تعریف مرز و قاعده سود/زیان |
| A219 | `سایر درآمدها و هزینه های غیر عملیاتی` | قلم ترکیبی درآمد/هزینه غیرعملیاتی. | نیازمند تفکیک؛ عنوان فعلی در چارچوب درآمد یا هزینه جای قطعی ندارد |
| A253، A259 | `سود(زیان) خالص`، `سود(زیان) جامع سال` | خروجی/جمع صورت‌های مالی، نه درآمد مستقل. | در هیچ زیرگروه درآمدی ثبت نشود |
| A395:A396 | `دریافت هایی نقدی حاصل از سود سهام مرتبط با فعالیت های غیر بانکی`، `دریافت های نقدی حاصل از سود سایر سرمایه گذاری های مرتبط با فعالیت های غیر بانکی` | دریافت نقدی مرتبط با سود سهام/سرمایه‌گذاری؛ این سطرها در صورت جریان نقدی هستند و ممکن است زمان دریافت با زمان شناسایی درآمد متفاوت باشد. | حجم دریافت نقدی/گردش وجه؛ دوباره‌شماری با درآمد شناسایی‌شده محتمل |

## ۴. جدول کامل اقلام هزینه‌ای

| آدرس | عنوان دقیق در فایل | ماهیت و زیرگروه پیشنهادی | جایگاه در چارچوب |
|---|---|---|---|
| A208 | `هزينه سود سپرده‌ها` | هزینه سود سپرده‌ها. | زیرگروه مشخص و کافی |
| A211 | `هزينه کارمزد` | هزینه کارمزد. | **هزینه کارمزد و خدمات بانکی**؛ عنوان مشخص، اما اجزای خدمت غایب‌اند |
| A162:A164، جمع A166 | `هزينه هاي کارکنان`، `هزينه هاي اداري`، `هزينه استهلاک`، `جمع هزینه های اداری و عمومی` | جزئیات هزینه‌های اداری و عمومی، جمع‌شده در A166 و منعکس‌شده در A213. هزینه کارکنان و استهلاک نیز اجزای هزینه اداری‌اند، نه اقلام عملیاتی مستقل برای جمع مجدد. | **سایر هزینه‌ها**؛ چارچوب زیرگروه دقیق برای کارکنان/اداری/استهلاک ندارد |
| A213 | `هزینه های اداری و عمومی` | جمع/سرفصل هزینه‌ای، هم‌پوشان با A162:A166. | سایر هزینه‌ها؛ خطر دوباره‌شماری با جزئیات |
| A214 | `هزینه مطالبات مشکوک الوصول` | هزینه کاهش ارزش/ذخیره مطالبات. در صفحه 1 مانده ذخیره و مبنای آن در A21:A27 گزارش شده که مانده/وضعیت است و با هزینه دوره یکی نیست. | سایر هزینه‌ها؛ تفکیک جریان هزینه از مانده ذخیره ضروری است |
| A173 | `هزینه مالی تسهیلات دریافتی از سایر بانکها و موسسات اعتباری` | هزینه تأمین مالی. | **سایر هزینه‌ها** یا زیرگروه مستقل هزینه تأمین مالی؛ چارچوب فعلی دقیق‌تر مشخص نمی‌کند |
| A174 | `جریمه اضافه برداشت از بانک مرکزی` | هزینه/جریمه بانکی. | سایر هزینه‌ها؛ زیرگروه دقیق روشن نیست |
| A175 | `سایر هزینه های مالی` | هزینه مالی با عنوان کلی. | سایر هزینه‌ها |
| A176 | `جمع هزینه‌های مالی` | جمع A173:A175؛ سرفصل جمعی. | قلم درآمد/هزینه جدید نیست؛ خطر دوباره‌شماری با A218 |
| A218 | `هزینه های مالی` | سرفصل صورت سود و زیان؛ جمع/خلاصه هزینه‌های مالی. | سایر هزینه‌ها یا هزینه تأمین مالی؛ با A173:A176 هم‌پوشان |
| A143، جمع A145 | `ساير هزينه ها`، `جمع سایر هزینه های عملیاتی` | هزینه عملیاتی دیگر و جمع آن. زیرگروه پیشنهادی: **سایر هزینه‌ها**. رابطه با A215 و صورت سود روشن نیست. | جای کلی دارد؛ خطر دوباره‌شماری با ردیف خالص/تجمیعی |
| A215 | `سایر درآمدها و هزینه های عملیاتی` | قلم مختلط، تفکیک هزینه‌اش از درآمد ممکن نیست. | نیازمند تفکیک و تصمیم |
| A219 | `سایر درآمدها و هزینه های غیر عملیاتی` | قلم مختلط. | نیازمند تفکیک و تصمیم |
| A221 | `هزینه مالیات بر درآمد` | هزینه مالیات بر درآمد. | در **سایر هزینه‌ها** جا می‌گیرد، اما زیرگروه مالیات در چارچوب نام‌گذاری نشده |
| A110 | `سود (زیان) تعدیل ذخیره کاهش ارزش سرمایه گذاریها` | اگر زیان باشد اثر هزینه‌ای/کاهنده دارد؛ جهت از عنوان به تنهایی قطعی نیست. | نیازمند قاعده و تصمیم؛ از هزینه سرمایه‌گذاری جداشدنی نیست |
| A212، A205، A109، A217 | عنوان‌های `سود(زیان)` | ممکن است بسته به نتیجه دوره درآمد یا هزینه ایجاد کنند؛ در فایل یک عنوان خالص برای هر دو جهت آمده است. | برای طراحی DB-STD-003، نامزدهای مفهومی هزینه‌های ارزی/سرمایه‌گذاری باید با شواهد و قاعده جداگانه بررسی شوند؛ استخراج قطعی بدون قاعده/مقدار و تعریف ممکن نیست |
| A387، A389، A392، A394، A402، A404، A406، A410، A412:A415 | سطرهای `پرداخت های نقدی...` در A380:A421 | وجه نقد پرداخت‌شده برای دارایی‌ها، تسهیلات، سود سهام، اوراق و اجاره؛ این‌ها جریان نقدی/معاملات‌اند ? الزاماً هزینه شناسایی‌شده در صورت سود و زیان. | این پرداخت‌های نقدی نباید صرفاً به‌عنوان هزینه شناسایی‌شده تلقی شوند؛ شمول و طبقه‌بندی آن‌ها باید در استاندارد مستقل DB-STD-003 تعیین شود |

## ۵. اقلام مانده‌ای و وضعیت‌های گزارش‌شده

این بخش فقط اقلام دارای نقش مانده/وضعیت را توصیف می‌کند؛ این توصیف، انتساب به Taxonomy ماهانه نیست و طبقه‌بندی گزارش‌های دوره‌ای در DB-STD-003 تعیین می‌شود. واحد در سلول A10 و سایر یادداشت‌ها «میلیون ریال» اعلام شده؛ نرخ، درصد، تاریخ و وضعیت را باید به‌عنوان ویژگی قلم نگه داشت، نه موضوع اقتصادی جدا.

| آدرس | عنوان دقیق در فایل | توضیح/پیشنهاد |
|---|---|---|
| A13:A15، جمع A16 | `تسهیلات اعطایی و مطالبات از اشخاص دولتی`؛ `تسهیلات اعطایی و مطالبات از اشخاص غیر دولتی- ریالی`؛ `تسهیلات اعطایی و مطالبات از اشخاص غیر دولتی- ارزی`؛ `جمع` | مانده‌های تسهیلات/مطالبات به تفکیک نوع مشتری و ارز، در وضعیت‌های جاری/سررسیدگذشته/معوق/مشکوک‌الوصول و دو تاریخ B:K. جمع A16 ویژگی جمعی است، نه قلم جدا. |
| A18 | `سود سالهای آتی` | کسر از مانده تسهیلات در همین جدول؛ ماهیت محاسباتی/کاهنده مانده. درآمد دوره مستقل نیست. |
| A19 | `سایر` | ردیف مبهم زیر `کسر می شود:` در A17؛ عنوان به تنهایی ماهیت آن را روشن نمی‌کند. نیازمند تعیین اقلام تشکیل‌دهنده. |
| A20 | `مانده تسهیلات پایان دوره` | مانده تسهیلات؛ مانده است، نه درآمد. |
| A21 | `ارزش وثایق دریافتی` | ارزش وثیقه، ویژگی پشتیبان اعتباری تسهیلات؛ نباید درآمد یا قلم تسهیلات مستقل تلقی شود. |
| A22 | `مانده مبنای محاسبه ذخیره اختصاصی` | مانده پایه محاسبه ذخیره. |
| A23 | `ضریب مبنای احتساب ذخیره اختصاصی (درصد)` | نرخ/ویژگی محاسباتی ذخیره، نه موضوع اقتصادی مستقل. |
| A24 | `ذخیره اختصاصی مطالبات مشکوک الوصول` | مانده ذخیره؛ از هزینه دوره A214 جدا نگه داشته شود. |
| A25 | `مانده مبنای محاسبه ذخیره عمومی` | مانده پایه محاسبه ذخیره. |
| A26 | `ذخیره عمومی مطالبات مشکوک الوصول` | مانده ذخیره؛ با هزینه دوره یکی نیست. |
| A42:A48، جمع A45/A47/A49 | `سپرده های کوتاه مدت`؛ `سپرده های کوتاه مدت ویژه`؛ `سپرده های بلند مدت`؛ `جمع سپرده های هزینه زا`؛ `سپرده های غیر هزینه زا`؛ `جمع سپرده های ریالی`؛ `سپرده های ارزی`؛ `جمع سپرده های دریافتی` | مانده سپرده در B:C به تاریخ‌های ۱۴۰۴/۱۲/۲۹ و ۱۴۰۵/۰۶/۳۱. ستون‌های D:E با عنوان `متوسط نرخ سود مانده سپرده ها` نرخ/ویژگی‌اند. جمع‌ها نباید با اجزای خود دوباره شمرده شوند. |
| A53 | `تعهدات مشتریان بابت اعتبارات اسنادی` | تعهد/مانده زیرخط؛ B:C دو تاریخ. |
| D53 | `تعهدات بانک بابت اعتبارات اسنادی` | تعهد بانک؛ E:F تاریخ‌های مقایسه‌ای. |
| A54 | `تعهدات مشتریان بابت ضمانت نامه های صادره` | تعهد/مانده زیرخط مشتری. |
| D54 | `تعهدات بانک بابت ضمانت نامه های صادره` | تعهد/مانده زیرخط بانک. |
| A55 | `ساير تعهدات مشتريان بانک` | تعهد/مانده زیرخط؛ عنوان کلی. |
| D55 | `سایر تعهدات بانک` | تعهد/مانده زیرخط؛ عنوان کلی. |
| A56، D56 | `وجوه اداره شده و موارد مشابه` | در هر دو سمت جدول درج شده؛ رابطه دقیق دو ستون شرح و تکرار احتمالی باید روشن شود. |
| A71 | `تعداد شعب` | تعداد/وضعیت عملیاتی؛ شمارندهٔ مشاهده‌شده است و طبقه‌بندی آن در گزارش‌های دوره‌ای باید در DB-STD-003 تعیین شود. |
| A72 | `تعداد کارکنان` | تعداد/وضعیت نیروی انسانی؛ شمارندهٔ مشاهده‌شده است و طبقه‌بندی آن در گزارش‌های دوره‌ای باید در DB-STD-003 تعیین شود. |
| A78:A81 | `نرخ حق الوکاله اعلام شده`؛ `مبلغ حق الوکاله اعمال شده`؛ `مابه التفاوت سود قابل پرداخت (مازاد سود پرداختی) به سپرده گذاران`؛ `نسبت کفایت سرمایه` | نرخ و نسبت ویژگی‌اند. مبلغ اعمال‌شده می‌تواند درآمد/کارمزد یا شاخص عملیاتی باشد، اما عنوان و زمینه آن برای تعیین مستقل طبقه کافی نیست. مابه‌التفاوت پرداختی می‌تواند هزینه یا تعدیل باشد. نیازمند تصمیم؛ از درآمد/هزینه دوباره شمرده نشود. |
| A273 | `موجودي نقد` | دارایی/مانده نقدی در تاریخ‌های ستون‌های B:D. |
| A274 | `مطالبات از بانک ها و موسسات اعتباري غیربانکی` | دارایی/مانده مطالبات. |
| A275 | `مطالبات از دولت` | دارایی/مانده مطالبات. |
| A276 | `تسهيلات اعطايي و مطالبات از اشخاص دولتي` | مانده تسهیلات/مطالبات. |
| A277 | `تسهيلات اعطايي و مطالبات از اشخاص غير دولتي` | مانده تسهیلات/مطالبات. |
| A278 | `مطالبات از شرکت‌های فرعی و وابسته` | مانده مطالبات وابسته؛ نام رابطه با طرف معامله صفت است. |
| A279 | `سایر دریافتنی ها` | دارایی/مانده دریافتنی؛ عنوان کلی. |
| A280 | `سرمایه‌گذاری در سهام و ساير اوراق بهادار` | مانده سرمایه‌گذاری. |
| A281 | `دارایی های غیرجاری نگهداری شده برای فروش` | مانده دارایی. |
| A282 | `دارایی‌هاي ثابت مشهود` | مانده دارایی ثابت. |
| A283 | `دارایی‌هاي نا مشهود` | مانده دارایی نامشهود. |
| A284 | `سپرده قانونی` | مانده دارایی/سپرده نزد نهاد ناظر. |
| A285 | `دارایی مالیات انتقالی` | مانده دارایی مالیاتی. |
| A286 | `ساير دارایی‌ها` | دارایی/مانده با عنوان کلی. |
| A287 | `جمع دارایی‌ها` | جمع دارایی‌ها، نه قلم مستقل برای جمع مجدد. |
| A290 | `سپرده‌هاي مشتریان` | بدهی/مانده سپرده‌ها. |
| A291 | `بدهي به بانكها و موسسات اعتباري غیر بانکی` | بدهی/مانده تأمین مالی بین‌بانکی. |
| A292 | `سود سهام پرداختني` | بدهی/مانده پرداختنی؛ از هزینه یا پرداخت نقدی جداست. |
| A293 | `اوراق بدهی و مشارکت` | بدهی/مانده اوراق. |
| A294 | `مالیات پرداختنی` | بدهی/مانده مالیاتی؛ از هزینه مالیات دوره متمایز است. |
| A295 | `ذخایر و سایر پرداختنی ها` | بدهی/مانده ذخایر و پرداختنی‌ها. |
| A296 | `بدهی های مرتبط با دارایی های غیر جاری نگهداری شده برای فروش` | بدهی/مانده. |
| A297 | `بدهی مالیات انتقالی` | بدهی/مانده مالیاتی. |
| A298 | `ذخيره مزاياي پايان خدمت و تعهدات بازنشستگی کارکنان` | مانده تعهدات کارکنان. |
| A299 | `جمع بدهی‌ها` | جمع بدهی‌ها، نه قلم مستقل برای جمع مجدد. |
| A301 | `سرمايه` | مانده حقوق مالکانه. |
| A302 | `افزايش سرمايه در جريان` | مانده حقوق مالکانه. |
| A303 | `صرف سهام` | مانده حقوق مالکانه. |
| A304 | `اندوخته قانوني` | مانده حقوق مالکانه. |
| A305 | `ساير اندوخته‌ها` | مانده حقوق مالکانه. |
| A306 | `مازاد تجديد ارزيابي دارايي‌ها` | مانده حقوق مالکانه؛ تغییرات دوره نیز در جدول تغییرات آمده است. |
| A307 | `تفاوت تسعیر ارز عملیات خارجی` | مانده حقوق مالکانه؛ از اثر دوره‌ای/OCI متمایز است. |
| A308 | `سود (زيان) انباشته` | مانده حقوق مالکانه؛ با سود خالص دوره یکی نیست. |
| A309 | `سهام خزانه` | مانده کاهنده حقوق مالکانه. |
| A310 | `صرف سهام خزانه` | مانده حقوق مالکانه. |
| A311 | `جمع حقوق مالکانه` | جمع، نه قلم مستقل برای جمع دوباره. |
| A312 | `جمع بدهی‌ها و حقوق مالکانه` | جمع ترازنامه، نه قلم مستقل. |
| C126:D134، G126:H134 | `درصد مالکیت`، `بهای تمام شده` | درصد مالکیت ویژگی شرکت سرمایه‌پذیر است؛ بهای تمام‌شده مانده سرمایه‌گذاری است. آدرس هدر C125:D125 و G125:H125. |
| E126:E134 | `سال مالی شرکت سرمایه پذیر` | مشخصه دوره مالی شرکت سرمایه‌پذیر است، نه تاریخ دوره جدول بانک. |
| A273:A287 | `موجودي نقد`؛ `مطالبات از بانک ها و موسسات اعتباري غیربانکی`؛ `مطالبات از دولت`؛ `تسهيلات اعطايي و مطالبات از اشخاص دولتي`؛ `تسهيلات اعطايي و مطالبات از اشخاص غير دولتي`؛ `مطالبات از شرکت‌های فرعی و وابسته`؛ `سایر دریافتنی ها`؛ `سرمایه‌گذاری در سهام و ساير اوراق بهادار`؛ `دارایی های غیرجاری نگهداری شده برای فروش`؛ `دارایی‌هاي ثابت مشهود`؛ `دارایی‌هاي نا مشهود`؛ `سپرده قانونی`؛ `دارایی مالیات انتقالی`؛ `ساير دارایی‌ها`؛ `جمع دارایی‌ها` | اقلام دارایی/مانده در صورت وضعیت مالی؛ ستون B تا D تاریخ‌های A270. `جمع دارایی‌ها` جمع است و باید از اجزا دوباره شمرده نشود. |
| A290:A299 | `سپرده‌هاي مشتریان`؛ `بدهي به بانكها و موسسات اعتباري غیر بانکی`؛ `سود سهام پرداختني`؛ `اوراق بدهی و مشارکت`؛ `مالیات پرداختنی`؛ `ذخایر و سایر پرداختنی ها`؛ `بدهی های مرتبط با دارایی های غیر جاری نگهداری شده برای فروش`؛ `بدهی مالیات انتقالی`؛ `ذخيره مزاياي پايان خدمت و تعهدات بازنشستگی کارکنان`؛ `جمع بدهی‌ها` | بدهی‌ها/مانده‌ها در صورت وضعیت مالی؛ تاریخ‌ها در ردیف 288. سود سهام پرداختنی، بدهی مانده است و با هزینه سود سهام یا پرداخت نقدی A404 یکی نیست. |
| A301:A312 | `سرمايه`؛ `افزايش سرمايه در جريان`؛ `صرف سهام`؛ `اندوخته قانوني`؛ `ساير اندوخته‌ها`؛ `مازاد تجديد ارزيابي دارايي‌ها`؛ `تفاوت تسعیر ارز عملیات خارجی`؛ `سود (زيان) انباشته`؛ `سهام خزانه`؛ `صرف سهام خزانه`؛ `جمع حقوق مالکانه`؛ `جمع بدهی‌ها و حقوق مالکانه` | اقلام حقوق مالکانه/مانده‌ها در صورت وضعیت مالی. بعضی عناوین، مانند تفاوت تسعیر، همچنین در صورت سود جامع/تغییرات حقوق مالکانه حرکت دوره دارند؛ مانده و تغییر دوره را ادغام نکنید. |
| A324:A369 | مانده ابتدا/انتها و رویدادهای تغییر حقوق مالکانه از جمله `مانده در۱۴۰۵/۰۱/۰۱`، `سود (زیان)خالص ‌سال ۱۴۰۵/۰۶/۳۱`، `سود جامع سال ۱۴۰۵/۰۶/۳۱`، `خرید سهام خزانه`، `فروش سهام خزانه`، `سود سهام مصوب`، و مانده‌های ۱۴۰۴ | جدول تغییرات، ترکیبی از مانده آغاز/پایان و گردش/رویداد است. مانده‌های ابتدا/پایان از گردش‌ها و رویدادهای تغییر جدا نگه داشته می‌شوند؛ هیچ‌یک از این اقلام در این سند به دسته‌های Taxonomy ماهانه منتسب نمی‌شوند. نگهداری جزئیات رویداد نیازمند تصمیم دامنه است. |
| A418، A420 | `مانده موجودی نقد در ابتدای سال`؛ `مانده موجودی نقد در پایان سال` | مانده نقد در صورت جریان نقدی، نه درآمد/هزینه و نه حجم خدمت بانکی. تاریخ مبنا/ارتباط آن با دوره باید از ساختار صورت نقد خوانده شود. |

## ۶. مقادیر و شمارنده‌های عملیاتی مشاهده‌شده

این نوع اطلاعات در نمونه محدود است. موارد صریح عبارت‌اند از؛ این توصیف‌ها نقش داده را نشان می‌دهند و انتساب به Taxonomy ماهانه محسوب نمی‌شوند:

| آدرس | عنوان دقیق | توضیح و جایگاه |
|---|---|---|
| A71:B72 | `تعداد شعب`، `تعداد کارکنان` | اعداد تعداد در دو تاریخ تاریخی و یک تاریخ برآوردی (سربرگ B70:D70). آن‌ها ویژگی/شمارنده عملیاتی‌اند، نه درآمد یا هزینه. |
| C13:K27 | تعداد/وضعیت طبقات تسهیلات و مطالبات | عنوان‌های وضعیت در B12:K12: `جاری`، `سررسید گذشته`، `معوق`، `مشکوک الوصول`، `جمع`. مقادیر این جدول مبالغ مانده هستند؛ «تعداد» خدمت یا حجم عملیات نیستند. |
| A383:A421 | دریافت/پرداخت و تغییرات نقدی در صورت جریان‌های نقدی | این سطرها مبالغ گردش وجه نقدند، نه به‌خودی‌خود درآمد/هزینه شناسایی‌شده. جریان نقدی از اقلام تعهدی و مانده‌ها متمایز است؛ شمول و طبقه‌بندی آن باید در استاندارد مستقل DB-STD-003 تعیین شود و به Taxonomy ماهانه ارجاع داده نمی‌شود. جزئیات سطرها در بخش ۷ آمده است. |
| A128:A134، F126:I134 | `درصد مالکیت`، `بهای تمام شده`، `درآمد سرمایه گذاری - میلیون ریال` | درصد مالکیت/بهای تمام‌شده صفات موقعیت سرمایه‌گذاری‌اند، نه حجم عملیات بانکی. درآمد حاصل از سرمایه‌گذاری نیز جریان درآمدی جدا از مانده سرمایه‌گذاری است؛ طبقه‌بندی آن در DB-STD-003 تعیین می‌شود. |

در نمونه **هیچ سرفصل مشخصی با عنوان حجم معاملات ارزی یا تعداد/حجم خدمات بانکی** دیده نشد. نبودن این قلم به معنی مقدار صفر نیست؛ یعنی این نمونه چنین داده مستقلی را نشان نمی‌دهد.

## ۷. موارد مبهم، استثناها و نیازمند تصمیم مالک

| آدرس | عنوان/شاهد دقیق | مسئله تصمیم |
|---|---|---|
| A109، A110، A205، A212، A217 | عناوین شامل `سود(زیان)` یا `سود (زیان)` | یک قلم می‌تواند سود یا زیان باشد. چارچوب درآمد و هزینه هر دو گروه را دارد اما برای اقلام خالص/دوحالته قاعده ثبت، علامت، و ارتباط با سرفصل‌های سود و زیان تعیین نشده است. بدون قاعده موردی آن‌ها را حدسی در یک سمت قرار ندهید. |
| A215، A219 | `سایر درآمدها و هزینه های عملیاتی`؛ `سایر درآمدها و هزینه های غیر عملیاتی` | عنوان به‌صراحت درآمد و هزینه را مخلوط می‌کند. باید اجزا تفکیک شوند یا مالک مشخص کند یک خالص دوطرفه چگونه در مدل منعکس شود. |
| A103 | `درآمد اوراق بدهی و سایر درآمدهای ناشی از سپرده گذاری` | اوراق بدهی و سپرده‌گذاری دو منشأ متفاوت‌اند؛ عنوان یکی را با دیگری ادغام کرده است. |
| A94:A95 | `بدهکاران بابت اعتبارات اسنادی پرداخت شده`؛ `بدهکاران بابت ضمانت نامه های پرداخت شده` در زیر عنوان درآمد تسهیلات | عنوان به تنهایی ماهیت بهره، کارمزد یا بازیافت طلب را روشن نمی‌کند. نیازمند یادداشت/تعریف منبع. |
| A76:A80 | درآمدهای مشاع، سهم سپرده‌گذاران، حق‌الوکاله و مابه‌التفاوت سود قابل پرداخت | `سهم سپرده گذاران از درآمدهای مشاع` (A77) ممکن است هزینه تأمین مالی/سهم تخصیصی باشد؛ A80 صریحاً درباره سود پرداختی است؛ A79 مبلغ حق‌الوکاله اعمال‌شده است. تعیین اینکه کدام درآمد، هزینه، نرخ یا صفت است و جلوگیری از دوباره‌شماری با A208/A210 نیاز به قاعده مالک دارد. |
| A100:A104 در برابر A202:A206 | جزئیات درآمد تسهیلات/سپرده در صفحه 2 و سرفصل‌های صورت سود و زیان | جداول تفصیلی و صورت عملکرد ظاهراً همان اقلام را در دو سطح گزارش می‌کنند. «شرح»، جمع، تاریخ دوره و کد قلم باید برای تطبیق و حذف دوباره‌شماری مشخص شود. |
| A108:A111 و A126:I134 در برابر A205/A217 | درآمد سرمایه‌گذاری/شرکت‌های سرمایه‌پذیر در گزارش تفسیری و سرفصل‌های صورت سود | خطر ثبت دوباره درآمد سرمایه‌گذاری یا درآمد شرکت سرمایه‌پذیر وجود دارد؛ مشخص نیست این دو سطح یکدیگر را پوشش می‌دهند یا اجزای جدا هستند. |
| A139:A146 در برابر A215 و A153:A155 در برابر A219 | جزئیات «سایر» و جمع‌های صورت سود | عناوین/جمع‌ها مشابه‌اند، ولی مرز و رابطه دقیق مشخص نیست. جمع تفصیلی و سرفصل صورت عملکرد نباید هردو به‌عنوان رویداد ثبت شوند. |
| A162:A166 در برابر A213؛ A173:A176 در برابر A218 | هزینه‌های تفصیلی و سرفصل‌های صورت سود | زیرمجموعه و جمع تکرار شده‌اند؛ از هر سطح یکی برای ثبت رویداد/گزارش انتخاب شود. |
| A21:A26 در برابر A214 | ارزش وثیقه، مبنای ذخیره، نرخ ذخیره، مانده ذخیره و هزینه مطالبات مشکوک‌الوصول | مانده، نرخ، وثیقه و هزینه دوره معانی جدا دارند. مدل باید آن‌ها را به قلم/رویداد متناظر متصل کند و به‌عنوان چند هزینه مستقل نشمارد. |
| A56 و D56 | `وجوه اداره شده و موارد مشابه` در هر دو سوی جدول اقلام زیرخط | تکرار عنوان با شرح سمت مشتری/بانک روشن نیست؛ ممکن است دو نما از یک تعهد باشند. تطبیق و جلوگیری از جمع دوباره لازم است. |
| A137:C146، A152:C155 | تاریخ‌های ساده `۱۴۰۵/۰۶/۳۱` و `۱۴۰۴/۰۶/۳۱` | به قرینه عنوان «درآمد/هزینه» و گزارش شش‌ماهه، این‌ها جریان دوره به نظر می‌رسند، اما عبارت صریح «دوره منتهی به» در این سربرگ‌ها نیامده است. این استنباط باید در صورت نیاز به تصمیم مالک/فراداده دوره ارجاع شود. |
| A270:E312 | صورت وضعیت مالی، اما عنوان ستون B `دوره منتهی به ۱۴۰۵/۰۶/۳۱` | عنوان اصطلاحی دوره‌ای با ماهیت مانده صورت وضعیت مالی ناسازگاری دارد؛ نوع Snapshot از عنوان جدول و ماهیت اقلام روشن است، اما بهتر است قالب داده نوع زمان را صریح کند. |
| A373:A421 | جریان نقدی عملیاتی/سرمایه‌گذاری/تأمین مالی | دریافت/پرداخت نقدی با درآمد/هزینه تعهدی یکی نیست. برای مثال اصل تسهیلات دریافتی و بازپرداخت اصل در A405:A408 تأمین مالی است؛ نباید به درآمد تسهیلات یا هزینه سود تسهیلات تبدیل شود. جای داده جریان نقدی در استاندارد مستقل گزارش‌های دوره‌ای هنوز باید در DB-STD-003 تعیین شود؛ چارچوب شش‌دسته‌ای گزارش فعالیت ماهانه به این گزارش تعمیم داده نمی‌شود. |
| A83، A105، A112، A147:A188، A235:A242، A423:A429 | اهداف، توضیحات روش، پیش‌بینی‌ها، دلایل تغییرات و متن آینده‌نگر | متن‌ها/توضیحات به‌خودی‌خود قلم مالی مستقل نیستند. اگر ذخیره شوند باید به قلم، دوره یا گزارش مرجع متصل شوند؛ نحوهٔ نگهداری و طبقه‌بندی آن‌ها در DB-STD-003 تعیین می‌شود و هیچ دستهٔ Taxonomy ماهانه به آن‌ها اعمال نمی‌شود. |
| A432:M488 | فهرست شرکت‌های فرعی و وابسته؛ تاریخ سال مالی/شمولیت/خروج | تاریخ‌ها و وضعیت‌ها مشخصات شرکت سرمایه‌پذیرند، نه دوره یا درآمد بانک. ثبتشان به‌عنوان داده عملیاتی مستقل در این طبقه‌بندی مناسب نیست. |

### سطرهای جریان نقدی که نباید با هزینه/درآمد اشتباه شوند

در `صورت جریان های نقدی`، شرح‌ها و آدرس‌ها عبارت‌اند از:

- A383:A385: `نقد حاصل از عملیات`، `پرداخت‌های نقدی بابت مالیات بر درآمد`، `جريان ‌خالص ‌ورود‌ (خروج) ‌نقد حاصل از فعاليت‌هاي ‌عملياتي`.
- A387:A396: پرداخت/دریافت بابت دارایی ثابت مشهود و نامشهود، سرمایه‌گذاری‌های مرتبط با فعالیت‌های غیر بانکی، دارایی‌های غیرجاری نگهداری‌شده برای فروش، و دریافت سود سهام/سایر سرمایه‌گذاری‌ها.
- A397:A398: `جریان خالص ورود(خروج) نقد حاصل از فعالیت های سرمایه گذاری` و `جریان خالص ورود(خروج) نقد قبل از فعالیت های تامین مالی`؛ سرفصل/جمع‌اند.
- A400:A415: دریافت افزایش سرمایه، فروش سهام خزانه، صرف سهام، تسهیلات، سایر تسهیلات و اوراق؛ پرداخت خرید سهام خزانه، سود سهام، اصل/سود تسهیلات و اوراق، و اقساط/سود اجاره سرمایه‌ای.
- A416:A421: جریان خالص تأمین مالی، خالص تغییر موجودی نقد، مانده نقد ابتدا/پایان، اثر نرخ ارز و معاملات غیرنقدی.

این سطرها عمدتاً جریان وجه نقد یا تغییر وضعیت‌اند. عناوین به‌تنهایی برای ثبتشان به‌عنوان درآمد/هزینه کافی نیستند؛ اصل دریافتی/بازپرداختی، سرمایه‌گذاری/واگذاری و سود شناسایی‌شده باید از هم تفکیک شوند. گزارش تغییرات نرخ در D392 هم محاسبه یا اصلاح نشده است.

برای ردیابی دقیق سطرهای این صورت (همگی از نظر شمول/نقش در DB-STD-003 نیازمند تصمیم‌اند؛ مانده‌های صریح ابتدا/پایان از جریان‌های نقدی تفکیک می‌شوند، اما در این سند هیچ برچسب Taxonomy ماهانه به آن‌ها اختصاص داده نمی‌شود):

| ???? | ????? ???? ?? ???? (??? ??? ???? ???? A) |
|---|---|
| A383 | `نقد حاصل از عملیات ` |
| A384 | `پرداخت‌های نقدی بابت مالیات بر درآمد ` |
| A385 | `جريان ‌خالص ‌ورود‌ (خروج) ‌نقد حاصل از فعاليت‌هاي ‌عملياتي ` |
| A386 | `جریان های نقدی حاصل از فعالیت های سرمایه گذاری ` |
| A387 | `پرداخت های نقدی برای تحصیل دارایی ثابت مشهود ` |
| A388 | `دریافت های نقدی حاصل از فروش دارایی های ثابت مشهود ` |
| A389 | `پرداخت های نقدی برای تحصیل دارایی نا مشهود ` |
| A390 | `دریافت های نقدی حاصل از فروش دارایی های نا مشهود ` |
| A391 | `دریافت های نقدی حاصل از واگذاری سرمایه گذاری های مرتبط با فعالیت های غیر بانکی ` |
| A392 | `پرداخت های نقدی برای تحصیل سرمایه گذاری های مرتبط با فعالیت غیر بانکی ` |
| A393 | `دریافت های نقدی حاصل از فروش دارایی های غیر جاری نگهداری شده برای فروش ` |
| A394 | `پرداخت های نقدی برای تحصیل دارایی های غیر جاری نگهداری شده برای فروش ` |
| A395 | `دریافت هایی نقدی حاصل از سود سهام مرتبط با فعالیت های غیر بانکی ` |
| A396 | `دریافت های نقدی حاصل از سود سایر سرمایه گذاری های مرتبط با فعالیت های غیر بانکی ` |
| A397 | `جریان خالص ورود(خروج) نقد حاصل از فعالیت های سرمایه گذاری ` |
| A398 | `جریان خالص ورود(خروج) نقد قبل از فعالیت های تامین مالی ` |
| A399 | `جریان های نقدی حاصل از فعالیت های تامین مالی ` |
| A400 | `دریافت های نقدی حاصل از افزایش سرمایه ` |
| A401 | `دریافت های نقدی حاصل از فروش سهام خزانه ` |
| A402 | `پرداخت های نقدی برای خرید سهام خزانه ` |
| A403 | `دریافت های نقدی حاصل از صرف سهام ` |
| A404 | `پرداخت های نقدی بابت سود سهام ` |
| A405 | `دریافت های نقدی حاصل از تسهیلات دریافتی از بانک مرکزی و سایر بانکها و موسسات اعتباری غیر بانکی ` |
| A406 | `پرداخت های نقدی بابت اصل تسهیلات دریافتی از بانک مرکزی و سایر بانکها و موسسات اعتباری غیر بانکی ` |
| A407 | `دریافت های نقدی حاصل از سایر تسهیلات دریافتی ` |
| A408 | `پرداخت های نقدی بابت اصل سایر تسهیلات دریافتی ` |
| A409 | `پرداخت های نقدی بابت سود سایر تسهیلات دریافتی ` |
| A410 | `پرداخت های نقدی بابت سود تسهیلات دریافتی از بانک مرکزی و سایر بانکها و موسسات اعتباری غیر بانکی ` |
| A411 | `دریافت های نقدی حاصل از اتشار اوراق بهادار به استثنای سهام ` |
| A412 | `پرداخت های نقدی بابت اصل اوراق بهادار به استثنای سهام ` |
| A413 | `پرداخت های نقدی بابت سود اوراق بهادار به استثنای سهام ` |
| A414 | `پرداخت های نقدی بابت اصل اقساط اجاره سرمایه ای ` |
| A415 | `پرداخت های نقدی بابت سود اجاره سرمایه ای ` |
| A416 | `جریان خالص ورود(خروج) نقد ناشی از فعالیت های تامین مالی ` |
| A417 | `خالص افزایش (کاهش ) در موجودی نقد ` |
| A418 | `مانده موجودی نقد در ابتدای سال ` |
| A419 | `تاثیر تغییرات نرخ ارز موجودی نقد ` |
| A420 | `مانده موجودی نقد در پایان سال ` |
| A421 | `مبادلات غيرنقدي ` |
## ۸. اقلامی که در چارچوب فعلی جای مشخصی ندارند

1. **اقلام مختلط درآمد و هزینه:** A215 و A219، به‌علاوه عناوین خالص سود/زیان A109، A110، A205، A212 و A217. راه‌حل پیشنهادی، افزودن گروه تازه نیست؛ مالک باید تعریف تفکیک/ثبت مثبت و منفی یا سطح تجمیع را تصویب کند.
2. **داده‌های برنامه‌ریزی، توضیحات و دلایل تغییر:** شرح‌های آینده‌نگر در A29:A35، A42:A48 ستون F، A57:A58، A83، A105، A112، A147:A188 و A235:A242. آن‌ها مبلغ درآمد/هزینه بالفعل یا مانده نیستند. اگر نیاز به ذخیره دارند، باید به‌عنوان متن/ویژگی گزارش و مرتبط با قلم ثبت شوند؛ طبقه‌بندی آن‌ها در استاندارد مستقل DB-STD-003 تعیین می‌شود.
3. **جریان‌های دریافت/پرداخت نقدی:** A383:A421. این‌ها گردش مالی نقدی‌اند و لزوماً حجم عملیات خدماتی نیستند؛ جایگاه و شمول آن‌ها باید در DB-STD-003 تعیین شود.
4. **رویدادهای حقوق مالکانه:** تغییر سرمایه، سهام خزانه، تخصیص اندوخته و سود سهام مصوب در A324:A369، اقلام عملکردی عادی نیستند. طبقه‌بندی مانده‌های ابتدا/پایان و رویدادهای تغییر باید در استاندارد مستقل گزارش‌های دوره‌ای تعیین شود.
5. **مشخصات شرکت‌ها و ویژگی‌های اقلام:** درصد مالکیت، سال مالی شرکت سرمایه‌پذیر، نرخ‌ها، درصدها، تاریخ‌ها و توضیحات. این‌ها به خودی خود قلم اقتصادی مستقل نیستند و باید صفت/کلید ارتباطی باقی بمانند.

## ۹. پیشنهادهای مبتنی بر شواهد فایل

از آنجا که این نمونه گزارش مالی دوره‌ای شش‌ماهه است، چارچوب شش‌دسته‌ای گزارش فعالیت ماهانه به آن تعمیم داده نمی‌شود. پیشنهادهای زیر ورودی طراحی استاندارد مستقل DB-STD-003 هستند:

- برای هر ردیف، نقش داده مشخص شود: قلم پایه، جزء، جمع، مانده، جریان دوره، نرخ/درصد، شرح، پیش‌بینی یا داده مقایسه‌ای. سرفصل‌های جمع مانند A99، A102، A104، A111، A141، A145، A166، A176 و سرفصل‌های صورت سود و زیان نباید دوباره با اجزای‌شان جمع شوند.
- در درآمدهای تسهیلات، درآمد کارمزد، عملیات ارزی، درآمد سرمایه‌گذاری، درآمد سپرده‌گذاری و سایر درآمدها کد زیرگروه جداگانه نگه داشته شود. عنوان‌های ترکیبی A103/A104 به اجزای جدا یا وضعیت مبهم نیاز دارند.
- هزینه مالیات، مطالبات مشکوک‌الوصول، هزینه مالی، کارکنان/اداری/استهلاک و هزینه کارمزد در زیرگروه‌های موجود قابل جا دادن‌اند؛ اما اگر تحلیل‌پذیری مورد نیاز است، زیرگروه‌های فرعیِ مصوب/مالک‌تأییدشده تعیین شوند. این گزارش به‌تنهایی تغییری در استاندارد پیشنهاد نمی‌کند.
- برای سرفصل سود/زیان واحد، قاعده علامت و طبقه‌بندی متقارن در درآمد/هزینه لازم است؛ جهت را از عنوان به تنهایی تعیین نکنید.
- مانده‌ها، نرخ‌ها/نسبت‌ها و تغییرات دوره از هم جدا ذخیره شوند. ارزش وثیقه، نرخ سود سپرده، نرخ حق‌الوکاله و درصد مالکیت صفت‌اند؛ مانده سپرده/تسهیلات/ذخیره دارایی یا بدهی است.
- ریز گزارش تفسیری، سرفصل صورت سود و زیان، صورت وضعیت مالی و صورت جریان نقدی به هم متصل شوند تا هم‌پوشانی‌ها مشخص شود. آدرس سلول/ردیف گزارش به‌عنوان منشأ حفظ شود و از ثبت دوباره جمع و اجزای یک قلم جلوگیری شود.
- نمونه ماهانه واقعی دیگری لازم است تا کفایت دسته‌بندی برای گزارش ماهانه آزموده شود. فایل حاضر شش‌ماهه است و شامل صورت‌های مالی میان‌دوره‌ای است؛ نتیجه آن را نباید به همه فرم‌های ماهانه بانک تعمیم داد.

## ۱۰. جمع‌بندی و وضعیت تطابق

**وضعیت نهایی: PARTIAL — استاندارد مستقل گزارش‌های مالی دوره‌ای هنوز طراحی و تصویب نشده است؛ این نمونه صرفاً شواهد و موارد نیازمند تصمیم برای DB-STD-003 را فراهم می‌کند.**

این نمونه شامل درآمدها و هزینه‌ها، مانده‌های ترازنامه‌ای و تعهدات، جریان‌های نقدی، نسبت‌ها، تعداد شعب و کارکنان و رویدادهای حقوق مالکانه است. این فهرست صرفاً توصیف ماهیت اقلام مشاهده‌شده است و هنوز به معنی انتساب آن‌ها به دسته‌های نهایی گزارش‌های دوره‌ای نیست؛ طبقه‌بندی و قواعد هرکدام باید در DB-STD-003 طراحی و تأیید شوند.

تطابق یا عدم تطابق با Taxonomy گزارش فعالیت ماهانه در اینجا معیار نیست، زیرا این نمونه گزارش دوره‌ای شش‌ماهه است. سرفصل‌های خالص یا ترکیبی سود/زیان، جریان‌های نقدی و تغییرات حقوق مالکانه باید در استاندارد مستقل DB-STD-003 تعیین تکلیف شوند؛ از چارچوب ماهانه برای آن‌ها دسته‌بندی یا نتیجه‌گیری نمی‌کنیم.

این نتیجه تأیید نهایی استاندارد یا تصمیم تغییر آن نیست؛ شواهد و نقاط نیازمند تصمیم را برای بازبینی مالک ارائه می‌کند.

## محدوده دقیق بررسی

فایل بررسی‌شده: `excel/samanBank.xlsx`  
Sheet بررسی‌شده: `Recovered_Sheet1`  
محدوده ساختاری خوانده‌شده: `A1:M489`  
محدوده‌های محتوایی مرورشده: `A3:M58`, `A62:M112`, `A116:M188`, `A192:M242`, `A244:M261`, `A263:M314`, `A316:M371`, `A373:M429`, `A432:M469`, `A474:M488`.

فایل Excel اصلی تغییر نکرد.

## ?????: ????? ???? ?????? ???????? ????? ? ?????

??? ????? ????? ???? ?? ??? ???? ?? ???? ???????? ?????/????? ? ??????? ????? ??? ??????. ????????? ? ???????? ???????????? ?? ??????? ?? ? ? ? ????????. ??? ???? ?? ?? ???? ???? ???? A ?????? ??? ???.

### ?????? ????? ??????? ? ???????????? ? `A87:A111`

| ???? | ??? ???? ???? |
|---|---|
| A87 | `فروش اقساطی ` |
| A88 | `جعاله ` |
| A89 | `اجاره به شرط تملیک ` |
| A90 | `سلف ` |
| A91 | `مضاربه ` |
| A92 | `مشارکت مدنی ` |
| A93 | `خرید دین ` |
| A94 | `بدهکاران بابت اعتبارات اسنادی پرداخت شده ` |
| A95 | `بدهکاران بابت ضمانت نامه های پرداخت شده ` |
| A96 | `تسهیلات ارزی ` |
| A97 | `تسهیلات قرض الحسنه ` |
| A98 | `سایر درآمد تسهیلات اعطایی ` |
| A99 | `جمع درآمد حاصل از تسهیلات اعطایی ` |
| A100 | `جایزه سپرده قانونی ` |
| A101 | `سود حاصل از سپرده گذاری در بانکها ` |
| A102 | `جمع سود حاصل از سپرده گذاری ها ` |
| A103 | `درآمد اوراق بدهی و سایر درآمدهای ناشی از سپرده گذاری ` |
| A104 | `درآمد حاصل ازتسهیلات اعطایی و سپرده‌گذاری‌ها ` |
| A105 | `ارائه توضیحات در خصوص نحوه محاسبه متوسط نرخ سود تسهیلات: ` |
| A106 | `خالص سود (زیان) سرمایه گذاری‌ ها` |
| A107 | `شرح` |
| A108 | `درآمد حاصل از سرمایه گذاری در سهام ` |
| A109 | `سود(زیان) حاصل از فروش سرمایه گذاری ` |
| A110 | `سود (زیان) تعدیل ذخیره کاهش ارزش سرمایه گذاریها ` |
| A111 | `جمع درآمدهای حاصل از سرمایه گذاری ` |

### ???? ??????? ? ????????? ?????? ? `A139:A178`

| ???? | ??? ???? ???? |
|---|---|
| A139 | `ساير درآمد ها ` |
| A141 | `جمع سایر درآمدهای عملیاتی ` |
| A142 | `سایر هزینه های عملیاتی: ` |
| A143 | `ساير هزينه ها ` |
| A145 | `جمع سایر هزینه های عملیاتی ` |
| A146 | `جمع سایر درآمدها و هزینه های عملیاتی ` |
| A147 | `برآورد شرکت از تغییرات خالص سایر درآمدها (هزینه ها)ی عملیاتی:` |
| A148 | `دوره ۶ ماهه منتهي به ۱۴۰۵/۱۲/۲۹ ` |
| A150 | `خالص ساير درآمدها و هزینه ها:` |
| A151 | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| A152 | `خالص سایر درآمدها و هزینه ها` |
| A153 | `ساير درآمد ها ` |
| A155 | `جمع خالص سایر درآمدها و هزینه ها ` |
| A156 | `برآورد شرکت از تغییرات خالص ساير درآمدها و هزینه ها :` |
| A157 | `دوره ۶ ماهه منتهي به ۱۴۰۵/۱۲/۲۹ ` |
| A159 | `هزینه های اداری و عمومی:` |
| A160 | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| A161 | `هزینه های اداری و عمومی` |
| A162 | `هزينه هاي کارکنان ` |
| A163 | `هزينه هاي اداري ` |
| A164 | `هزينه استهلاک ` |
| A166 | `جمع هزینه های اداری و عمومی ` |
| A167 | `برآورد شرکت از تغییرات هزینه های اداری و عمومی :` |
| A168 | `دوره ۶ ماهه منتهي به ۱۴۰۵/۱۲/۲۹ ` |
| A170 | `هزینه مالی:` |
| A171 | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| A172 | `هزینه‌های مالی` |
| A173 | `هزینه مالی تسهیلات دریافتی از سایر بانکها و موسسات اعتباری ` |
| A174 | `جریمه اضافه برداشت از بانک مرکزی ` |
| A175 | `سایر هزینه های مالی ` |
| A176 | `جمع هزینه‌های مالی ` |
| A177 | `برآورد شرکت از تغییرات هزینه های مالی :` |
| A178 | `دوره ۶ ماهه منتهي به ۱۴۰۵/۱۲/۲۹ ` |

### ????????? ???? ??? ? ???? ? `A202:A233`

| ???? | ??? ???? ???? |
|---|---|
| A202 | `درآمد تسهيلات اعطايي ` |
| A203 | `درآمد سپرده گذاری در بانک ها و موسسات اعتباری غیر بانکی ` |
| A204 | `درآمد سرمایه گذاری در اوراق بدهی ` |
| A205 | `سود(زیان)سرمایه گذاری در سهام و سایر اوراق بهادار ` |
| A206 | `جایزه سپرده قانونی ` |
| A207 | `درآمد عملیاتی ` |
| A208 | `هزينه سود سپرده‌ها ` |
| A209 | `سود(زیان) ناخالص ` |
| A210 | `درآمد کارمزد ` |
| A211 | `هزينه کارمزد ` |
| A212 | `سود(زیان)مبادلات و معاملات ارزی ` |
| A213 | `هزینه های اداری و عمومی ` |
| A214 | `هزینه مطالبات مشکوک الوصول ` |
| A215 | `سایر درآمدها و هزینه های عملیاتی ` |
| A216 | `سود(زیان) عملیاتی ` |
| A217 | `سود(زیان) سرمایه گذاری های مرتبط با فعالیت های غیر بانکی ` |
| A218 | `هزینه های مالی ` |
| A219 | `سایر درآمدها و هزینه های غیر عملیاتی ` |
| A220 | `سود(زیان)عملیات در حال تداوم قبل از مالیات ` |
| A221 | `هزینه مالیات بر درآمد ` |
| A222 | `سود(زیان)خالص عملیات در حال تداوم ` |
| A223 | `عملیات متوقف شده: ` |
| A224 | `سود(زیان)خالص عملیات متوقف شده ` |
| A225 | `سود(زیان)خالص ` |
| A226 | `سود (زیان) هر سهم (ريال) ` |
| A227 | `عملیاتی (ریال) ` |
| A228 | `غیرعملیاتی(ریال) ` |
| A229 | `ناشی از عملیات در حال تداوم(ریال) ` |
| A230 | `ناشی از عملیات متوقف شده(ریال) ` |
| A231 | `سود(زیان) پایه هر سهم (ریال) ` |
| A232 | `سود (زیان) خالص هر سهم– ریال ` |
| A233 | `سرمایه ` |



## Absorbed source reports — BANK standard and catalog drafts

The complete owner-work checklists, data inventories and Metric catalogue drafts below are consolidated verbatim. Draft status is preserved; no candidate metric, dimension, template or mapping is considered approved merely because it appears in these working documents. The current owner-approved BANK scope and unresolved semantic approval gates remain in the Master Packet and W5 status sections.


---

### Absorbed: BANK_MASTER_STANDARD_WORKING_CHECKLIST.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# Bank Master Standard — Working Checklist

## 1. هدف و جایگاه سند

این سند چک‌لیست اجراییِ طراحی و تأیید **استاندارد مادر داده‌های بانکی** در مخزن `lovelyroz/analyzer` است.

هدف، تعریف یک مدل مفهومی مشترک برای داده‌های بانکی است که بتواند گزارش‌های بانک‌های مختلف را پوشش دهد؛ بدون آنکه ساختار فایل Excel، نام شیت، عنوان ستون یا قالب گزارش یک بانک خاص به‌عنوان قاعده عمومی فرض شود.

این سند با پرونده اختصاصی هر بانک، از جمله `dbReports/BANK_SAMAN_MONTHLY_STANDARD_WORKING_CHECKLIST.md`، ارتباط دارد اما جایگزین آن نیست:

1. **استاندارد مادر گزارش فعالیت ماهانه بانک:** Taxonomy مشترک و محدود از شش برچسب اصلی ماهیت اقتصادی/اطلاعاتی داده؛ این Taxonomy فقط برای گزارش فعالیت ماهانه است و به گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه تعمیم داده نمی‌شود. هدف اصلی، طبقه‌بندی هر داده استخراج‌شده بر اساس ماهیت آن است؛ نه استانداردسازی عنوان ردیف‌ها یا ساخت Header جداگانه برای تک‌تک اقلامی که در گزارش‌ها دیده می‌شوند.
2. **استاندارد اختصاصی هر بانک:** فهرست Headerهای واقعی و قابل‌شناسایی در گزارش‌های همان بانک را ثبت می‌کند و به هر Header دقیقاً یک Label از شش دسته اصلی استاندارد مادر گزارش فعالیت ماهانه اختصاص می‌دهد. نام اصلی Header بدون تغییر حفظ می‌شود. محل Header در Workbook، aliasها و تفاوت‌های ساختاری بانک نیز برای شناسایی و استخراج ثبت می‌شوند. در این لایه، واحد طبقه‌بندی خود Header است؛ نه ایجاد Metric/Header مادر برای هر عنوان منبع و نه طبقه‌بندی جداگانه تک‌تک مقادیر زیر Header.
3. **همگام‌سازی (Sync):** هر استاندارد اختصاصی شرکت به نسخه مشخصی از استاندارد مادر وابسته است. تغییر استاندارد مادر باید از نظر اثر بر نگاشت‌های شرکت‌ها بررسی شود و استانداردهای اختصاصی مرتبط به نسخه جدید Sync شوند؛ موارد نگاشت‌نشده یا ناسازگار باید آشکار و برای تصمیم‌گیری ثبت شوند.
4. **استاندارد اجرایی نسخه‌دار:** پیکربندی قابل اجرا و قابل مدیریت از UI که بر پایه نسخه تأییدشده استاندارد مادر و نگاشت اختصاصی Sync‌شده شرکت ساخته می‌شود.

**این چک‌لیست به‌تنهایی استاندارد نهایی یا مجوز پیاده‌سازی نیست.**

آخرین بازنگری: 2026-11-11 — Taxonomy گزارش فعالیت ماهانه از پنج برچسب/سه گروه به شش دسته اصلی مستقل اصلاح شد؛ دامنه فقط گزارش یک‌ماهه است. نگاشت Headerهای واقعی بانک به یک دسته از شش دسته انجام می‌شود؛ در ابهام باید از مالک سؤال شود.

## 2. قواعد وضعیت و کنترل تغییر

- `[x]` فقط برای کاری است که دامنه آن کامل شده و شواهد کافی دارد.
- `[~]` یعنی بخشی انجام شده، اما بررسی یا تصمیم باقی است.
- `[ ]` یعنی باز و انجام‌نشده.
- `[!]` یعنی مسدود به دلیل ابهام یا پیش‌نیاز حل‌نشده.
- هر پیشنهاد باید از تصمیم مصوب و یافته مبتنی بر نمونه واقعی متمایز باشد.
- هیچ عنوان یا ساختار مشاهده‌شده در یک بانک، بدون شواهد کافی به همه بانک‌ها تعمیم داده نمی‌شود.
- نبود یک قلم در نمونه به معنی نبود آن در همه بانک‌ها نیست.
- عنوان خام ردیف/ستون یا نام Metric تعیین‌کننده طبقه‌بندی اصلی نیست؛ هر داده بر اساس ماهیت اقتصادی/اطلاعاتی خود به یک برچسب اصلی مادر منتسب می‌شود.
- هر داده باید ماهیت، واحد، دوره، سطح تجمیع و ابعاد لازم خود را داشته باشد؛ این مشخصات نباید از روی عنوان فایل یا شباهت واژگانی عنوان منبع حدس زده شوند.
- خلاصه‌ها و جمع‌های کنترلی نباید با جزئیات دوباره‌شماری شوند؛ اما در صورت نیاز برای کنترل و تطبیق حفظ می‌شوند.
- داده مفقود با صفر برابر نیست. علامت مثبت/منفی به‌تنهایی ماهیت درآمد یا هزینه را تعیین نمی‌کند.
- هیچ کد، schema، migration یا داده‌ای تا زمان تأیید مدل مفهومی و قراردادهای لازم تغییر نمی‌کند.
- تست‌ها را مالک پروژه اجرا می‌کند، مگر اینکه صریحاً دستور دیگری بدهد.
- **ثبت و بازبینی تصمیم‌ها:** تصمیم‌های معماری و مفهومی باید با تاریخ، شناسه، دلیل، دامنه اثر و وضعیت در همین سند ثبت شوند. تصمیم قبلی نباید بی‌ردپا پاک یا بازنویسی شود؛ اصلاح آن باید با ثبت تصمیم جدید و ارجاع به تصمیم قبلی انجام شود. تصمیم‌ها تا زمان اصلاح رسمی، مبنای کار هستند.

## 3. دامنه و تصمیم‌های مبنا

### 3.1 دامنه نسخه اول

- [x] صنعت بانکداری به‌عنوان نخستین صنعت پایلوت انتخاب شد.
- [x] بانک سامان به‌عنوان نخستین نمونه واقعی بانک انتخاب و هویت آن توسط مالک تأیید شد.
- [x] دو نوع گزارش صورت مالی در دامنه فعلی ingestion قرار دارند:
  - گزارش فعالیت ماهانه
  - گزارش مالی فصلی/تجمعی
- [x] استاندارد مادر می‌تواند خانواده‌های داده بانکی را در سطح مفهومی جامع‌تر تعریف کند؛ اما این امر دامنه پیاده‌سازی V1 را به انواع گزارش دیگر گسترش نمی‌دهد.
- [x] شرکت‌های تابعه و زیرصنایع در V1 خارج از دامنه‌اند.
- [x] هر شرکت در V1 دقیقاً به یک صنعت تعلق دارد و صنعت باید پیش از ورود داده مشخص باشد.
- [x] **هویت شرکت/بانک، ورودی تأییدشده توسط کاربر است:** چون بسیاری از Workbookهای CODAL نام شرکت را در محتوای فایل ندارند، سیستم نباید هویت را از نام فایل، عنوان شیت یا شباهت قالب حدس بزند. کاربر هنگام ثبت/ورود فایل باید شرکت را مشخص و تأیید کند؛ داده فقط پس از تعیین شرکت و صنعت معتبر آن وارد DB می‌شود. مسئولیت صحت انتخاب شرکت در V1 بر عهده کاربر است. این تصمیم درباره منبع مسئولیت/تأیید هویت است و مانع بررسی راهکارهای کمکیِ تشخیص خودکار در آینده نمی‌شود؛ تشخیص خودکار، اگر اضافه شد، فقط پیشنهاد خواهد بود و جای تأیید کاربر را نمی‌گیرد.

### 3.2 اصول معماری و استخراج

- [x] منبع ورودی هدف برای گزارش‌های CODAL فایل Excel است؛ مسیر PDF موضوع مسیر جدید استخراج نیست.
- [x] استانداردها باید پیکربندی ساخت‌یافته و اجرایی باشند، نه کد Python اختصاصی برای هر بانک.
- [x] AI می‌تواند در طراحی و نگاشت استاندارد از نمونه واقعی کمک کند؛ اجرای استخراج باید deterministic و مبتنی بر استاندارد نسخه‌دار باشد.
- [x] استانداردها باید از UI قابل مدیریت و نسخه‌بندی باشند.
- [x] داده استخراج‌شده باید به نسخه استاندارد استفاده‌شده قابل انتساب باشد.
- [x] فایل اصلی Excel پس از پردازش آرشیو نمی‌شود؛ بنابراین نباید ادعای امکان ممیزی مجدد سلول منبع در آینده مطرح شود، مگر اینکه شواهد منبع جداگانه نگهداری شود.
- [x] قاعده عمومی ردیف‌های بدون برچسب: در محدوده داده‌ای هر جدول، اگر سلول ستون اول ردیف خالی باشد، کل ردیف نادیده گرفته می‌شود؛ وجود عدد یا مقدار در ستون‌های دیگر مجوز استخراج آن ردیف نیست. این قاعده درباره ردیف‌های داده‌ای است، نه سرعنوان‌ها و ردیف‌های ساختاری خارج از محدوده داده.
- [x] مختصات شیت/سلول می‌تواند در تعریف استاندارد استخراج استفاده شود، اما ذخیره دائمی آن برای تک‌تک factها هنوز الزام مصوب نیست.
- [x] مدل داده هدف مشترک و row-oriented است؛ جدول جداگانه برای هر بانک یا شرکت ایجاد نمی‌شود.
- [x] فقط داده‌های ورودی canonical در DB ذخیره می‌شوند؛ خروجی‌های محاسباتی و تحلیلی runtime-only هستند.

### 3.2.1 معماری دو‌لایه استاندارد: برچسب ماهیت در مادر و نگاشت اختصاصی شرکت

**تصمیم جاری Taxonomy گزارش فعالیت ماهانه — BANK-M-027 (2026-11-11)، اصلاح‌کننده BANK-M-024:**

- دامنهٔ این Taxonomy فقط گزارش فعالیت ماهانه/صورت مالی یک‌ماهه است. برای گزارش‌های مالی دوره‌ای ۳، ۶، ۹ و ۱۲ماهه باید استاندارد مستقل DB-STD-003 طراحی شود؛ هیچ‌یک از دسته‌های زیر را نباید بدون تصمیم جداگانه به آن گزارش‌ها تعمیم داد.
- Taxonomy مادر گزارش فعالیت ماهانه دقیقاً شش **دستهٔ اصلی و هم‌سطح** دارد:
  1. درآمدهای عملیاتی
  2. درآمدهای غیرعملیاتی
  3. هزینه‌های عملیاتی
  4. هزینه‌های غیرعملیاتی
  5. مانده‌ها و وضعیت‌ها
  6. مقادیر و حجم عملیات
- «مانده‌ها و وضعیت‌ها» و «مقادیر و حجم عملیات» دو دستهٔ مستقل‌اند؛ دیگر زیرگروه دستهٔ کلی «سایر اقلام عملیاتی و اطلاعاتی» نیستند. چارچوب سه‌بخشی قبلی و Taxonomy پنج‌برچسبی قبلی بانک برای گزارش فعالیت ماهانه با این شش دسته جایگزین شده‌اند.
- این تصمیم فقط شش دستهٔ اصلی را تعیین می‌کند؛ زیرمجموعه‌های احتمالی هر یک از چهار دستهٔ درآمد و هزینه هنوز در این مرحله فهرست یا تصویب نشده‌اند و باید جداگانه بررسی شوند.
- پس از استخراج، هر Header/قلم مستقل گزارش فعالیت ماهانه باید بر اساس ماهیت واقعی خود دقیقاً به یکی از شش دسته منتسب شود. معیار، معنای اقتصادی و نقش داده در فعالیت بانک است؛ نه عنوان خام، نام شیت، نام ستون، شکل ظاهری جدول یا شباهت لفظی با عنوانی دیگر.
- استاندارد اختصاصی هر بانک، Headerهای واقعی گزارش‌های ماهانهٔ آن بانک را همراه با محل/ساختار، عنوان خام و aliasهای لازم ثبت می‌کند و به هر Header دقیقاً یک Label از شش دسته اختصاص می‌دهد. نام Header منبع بدون تغییر باقی می‌ماند؛ Headerهای متفاوت می‌توانند یک Label مشترک بگیرند.
- یک عنوان یا ردیف منبع به‌تنهایی تضمین نمی‌کند که تمام مقادیر آن یک ماهیت دارند؛ اگر چند داده با ماهیت متفاوت در یک محدوده ترکیب شده باشند، باید پیش از انتساب دسته، مرز اقلام روشن شود.
- عملیاتی/غیرعملیاتی بودن درآمد و هزینه، دو دستهٔ مستقل است و باید با توجه به ماهیت و نقش اقتصادی قلم تعیین شود؛ از روی عنوان یا علامت عدد به‌تنهایی حدس زده نمی‌شود. اگر دیکشنری کلیدواژه‌ها و شواهد همان گزارش برای تعیین ماهیت کافی یا بدون ابهام نباشند، طبقه‌بندی متوقف و همان مورد از مالک سؤال می‌شود.
- Metric، Dimension، واحد، دوره، Stock/Flow و سطح تجمیع مشخصات تکمیلی‌اند؛ جایگزین دستهٔ اصلی ماهیت نیستند. نسخهٔ Taxonomy مادر و نسخهٔ نگاشت اختصاصی هر شرکت باید مشخص و قابل ردیابی باشند.

**قاعده اجرایی:** ابتدا Headerهای واقعی گزارش ماهانه را شناسایی و عنوان اصلی آن‌ها را بدون تغییر حفظ کن. سپس هر Header را بر اساس شواهد گزارش و دیکشنری تجمعی دقیقاً به یکی از شش دستهٔ بالا نگاشت کن. اگر ماهیت روشن نیست، طبقه‌بندی همان Header متوقف و موضوع مستقیماً از مالک سؤال می‌شود. پس از تأیید، Label به Header اختصاص و کلیدواژه/عبارت تأییدشده در دیکشنری بخش 5.6 ثبت می‌شود. این قاعده فقط برای گزارش فعالیت ماهانه است.

### 3.3 قواعد عمومی ماهیت داده

- [x] هر قلم در گزارش فعالیت ماهانه باید به یکی از شش دستهٔ اصلی مصوب نگاشت شود: درآمدهای عملیاتی، درآمدهای غیرعملیاتی، هزینه‌های عملیاتی، هزینه‌های غیرعملیاتی، مانده‌ها و وضعیت‌ها، یا مقادیر و حجم عملیات. این قاعده برای گزارش‌های دوره‌ای هنوز مصوب نیست.
- [x] Stock و Flow دو مفهوم متفاوت‌اند و نباید با هم جمع یا جایگزین شوند.
- [x] مقدار ماهانه، مقدار تجمعی از ابتدای سال مالی (YTD) و مقدار پایان دوره معانی متفاوت دارند.
- [x] مقادیر اصلاحی باید به سنجه و نسخه/مبنای مربوط متصل باشند؛ نباید بدون قاعده به‌عنوان جریان مستقل تلقی شوند.
- [x] مقدار خلاصه، جزئیات و جمع کنترلی باید از نظر نقش مشخص باشند تا دوباره‌شماری رخ ندهد.
- [x] واحد و scale هر جدول/سنجه باید با شواهد گزارش تعیین شود؛ تعمیم واحد از یک بخش به بخش دیگر ممنوع است.
- [x] علامت منفی به‌تنهایی مجوز تغییر طبقه‌بندی اقتصادی قلم نیست.
- [x] مقدار خالی، خط تیره، صفر، متن و مقدار غیرقابل‌خواندن باید رفتارهای متمایز داشته باشند.

## 4. روش طراحی استاندارد مادر

استاندارد مادر باید در سطح مفهومی طراحی شود، نه با کپی‌کردن ساختار یک workbook. برای هر خانواده داده، دست‌کم موارد زیر تعیین می‌شود:

1. تعریف مفهومی و مرز شمول/عدم شمول.
2. Metricهای پایه و تعریف دقیق هر Metric.
3. Dimensionهای مجاز و دامنه مقادیر آن‌ها.
4. ماهیت داده: Stock، Flow، درآمد، هزینه، اصلاح، نرخ یا مقدار اطلاعاتی.
5. مبنای زمانی: نقطه‌ای، ماهانه، دوره‌ای، تجمعی/YTD یا سایر موارد مستند.
6. واحد و قواعد scale؛ در صورت وابستگی به نوع قلم، این وابستگی صریح باشد.
7. سطح تفصیل مورد انتظار و رابطه با summary/control total.
8. قواعد علامت و نحوه نمایش سود/زیان یا بدهکار/بستانکار، فقط در صورت وجود مبنای معتبر.
9. تفاوت‌های مجاز بین بانک‌ها و مواردی که نیازمند استاندارد اختصاصی یا بررسی مالک‌اند.
10. شواهد نمونه واقعی و وضعیت تأیید هر تصمیم.

## 5. Taxonomy مصوب خانواده‌های داده بانکی

<escape>**وضعیت:** چارچوب مادر گزارش فعالیت ماهانه در تاریخ 2026-11-11 با شش دستهٔ اصلی هم‌سطح به تأیید مالک رسید. زیرمجموعه‌های چهار دستهٔ درآمد و هزینه هنوز نهایی یا تصویب نشده‌اند؛ این تأیید به معنی تصویب فهرست نهایی Metricها، الزام وجود همه اقلام در تمام بانک‌ها، یا نهایی‌شدن قرارداد استخراج نیست. این Taxonomy فقط برای گزارش فعالیت ماهانه/یک‌ماهه معتبر است و به گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه تعمیم داده نمی‌شود.</escape>

### 5.1 نمونه‌های داده با ماهیت درآمدی — برای انتساب به یکی از دو برچسب درآمد

این بخش فهرست Headerهای مادر نیست. عنوان‌ها و اقلام زیر نمونه‌هایی از داده‌های درآمدی‌اند؛ هر داده پس از استخراج باید بر اساس ماهیت و نقش اقتصادی‌اش دقیقاً به یکی از دو برچسب «درآمدهای عملیاتی» یا «درآمدهای غیرعملیاتی» منتسب شود. چندین عنوان متفاوت می‌توانند یک برچسب مشترک بگیرند و نیازی به Header جداگانه برای هر عنوان نیست. حضور و طبقه‌بندی هر قلم باید با شواهد گزارش واقعی بانک احراز شود:

- درآمد تسهیلات
- درآمد خدمات بانکی و کارمزدها؛ مانند خدمات کارت، انتقال وجه، ضمانت‌نامه و اعتبارات اسنادی
- درآمد عملیات ارزی
- درآمد سرمایه‌گذاری و اوراق بهادار
- سود حاصل از فروش یا واگذاری دارایی
- سایر درآمدها

در سطح استاندارد مادر، «درآمدهای عملیاتی» و «درآمدهای غیرعملیاتی» دو برچسب اصلی مستقل‌اند. اینکه یک قلم درآمدی در کدام‌یک قرار می‌گیرد، با توجه به ماهیت و نقش آن در فعالیت بانک تعیین می‌شود؛ نه صرفاً عنوان منبع. مبلغ، نرخ، تعداد یا حجم خدمت مشخصات/ابعاد مرتبط‌اند و خودشان برچسب ماهیت یا Header مستقل ایجاد نمی‌کنند.

#### 5.1.1 شواهد اولیه از پایلوت بانک سامان — درآمدهای A3:F16

این جدول فقط شواهد اولین پایلوت است و فهرست جامع یا الزام‌آور درآمدهای همه بانک‌ها نیست. خود منبع تصریح می‌کند که سرفصل‌های نمایش‌داده‌شده تمام اقلام درآمد عملیاتی صورت سود و زیان را دربرنمی‌گیرند.

| عنوان خام در نمونه سامان | خانواده مفهومی مادر | Metric کاندید برای استاندارد مادر | وضعیت و ملاحظه |
|---|---|---|---|
| درآمد تسهیلات اعطایی | درآمدها | `loan_income` | با Metric درآمد تسهیلات در بخش تسهیلات هم‌راستا؛ تطبیق معنایی و دوره‌ای باید در قرارداد مادر انجام شود. |
| درآمد سپرده‌گذاری | درآمدها | `bank_deposit_income` | کاندید مستقل؛ وجود و تعریف آن در بانک‌های دیگر باید بررسی شود. |
| درآمد اوراق بدهی | درآمدها | `debt_security_income` | کاندید مستقل؛ Dimension نوع اوراق فقط در صورت گزارش منبع ثبت می‌شود. |
| درآمد سرمایه‌گذاری‌ها | درآمدها | `investment_income` | عنوان منبع گسترده است؛ نباید بدون جزئیات به درآمد سهام یا اوراق خاص تفکیک شود. |
| درآمد کارمزد | درآمدها | `fee_commission_income` | کاندید درآمد کارمزد/خدمات؛ نوع خدمت در صورت وجود گزارش می‌تواند Dimension باشد. |

**مشخصات زمانی و اصلاح در همین نمونه:** B درآمد تجمعی از ابتدای سال مالی تا ۱۴۰۵/۰۶/۳۱، C اصلاحات، D همان درآمد تجمعی اصلاح‌شده، E درآمد یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰، و F درآمد تجمعی تا ۱۴۰۵/۰۷/۳۰ است. مطابق BANK-M-010، D مبنای تجمعی ابتدای دوره است؛ B و C برای ردیابی/کنترل‌اند. E مقدار ماهانه و F مقدار تجمعی پایان دوره است. این مبانی زمانی ویژگی مقدار یک Metric هستند، نه Metricهای جداگانه.

**مقادیر مشاهده‌شده (میلیون ریال، به ترتیب D / E / F):** درآمد تسهیلات ۴۳۲,۸۴۳,۶۰۰ / ۱۰۰,۹۹۶,۱۷۶ / ۵۳۳,۸۳۹,۷۷۶؛ درآمد سپرده‌گذاری ۴۹,۷۸۳,۴۰۶ / ۳,۱۱۹,۸۷۹ / ۵۲,۹۰۳,۲۸۵؛ درآمد اوراق بدهی ۳۱,۴۸۹,۷۵۶ / ۷,۰۵۰,۵۰۵ / ۳۸,۵۴۰,۲۶۱؛ درآمد سرمایه‌گذاری‌ها ۱۶,۴۰۵,۳۰۸ / ۲,۰۳۴,۵۲۴- / ۱۴,۳۷۰,۷۸۴؛ درآمد کارمزد ۳۴,۹۶۶,۲۱۲ / ۱۰,۳۰۵,۹۲۱ / ۴۵,۲۷۲,۱۳۳.

در همه پنج ردیف، D+E=F برقرار است؛ این رابطه کنترل عددی است و جایگزین مقادیر منبع نمی‌شود. مقدار منفی ماهانه در ردیف «درآمد سرمایه‌گذاری‌ها» به‌تنهایی مجوز تغییر ماهیت آن به هزینه یا تغییر علامت نیست؛ مقدار و عنوان منبع حفظ می‌شوند و علت اقتصادی آن بدون شواهد بیشتر باز می‌ماند. جدول در محدوده ارسالی ردیف جمع کل ندارد.

**محدودیت پوشش:** یادداشت منبع A16 می‌گوید سرفصل‌های جدول تمام اقلام درآمد عملیاتی صورت سود و زیان را شامل نمی‌شوند. بنابراین پنج کاندید فوق فهرست نهایی درآمدهای مادر نیستند؛ موارد غایب باید از نمونه‌های بعدی بانک‌ها و بخش‌های دیگر گزارش شناسایی شوند. این شواهد در تصمیم کاری BANK-M-011 ثبت شده‌اند.

### 5.2 نمونه‌های داده با ماهیت هزینه‌ای — برای انتساب به یکی از دو برچسب هزینه

این بخش نیز فهرست Headerهای مادر نیست. عنوان‌ها و اقلام زیر نمونه‌هایی از داده‌های هزینه‌ای‌اند؛ هر داده پس از استخراج باید بر اساس ماهیت و نقش اقتصادی‌اش دقیقاً به یکی از دو برچسب «هزینه‌های عملیاتی» یا «هزینه‌های غیرعملیاتی» منتسب شود. چندین عنوان متفاوت می‌توانند یک برچسب مشترک بگیرند و نیازی به Header جداگانه برای هر عنوان نیست. حضور و طبقه‌بندی هر قلم باید با شواهد گزارش واقعی بانک احراز شود:

- هزینه سود سپرده‌ها
- هزینه خدمات بانکی و کارمزدها
- هزینه تأمین مالی
- هزینه عملیات ارزی
- هزینه مطالبات و کاهش ارزش/ذخایر شناسایی‌شده در سود و زیان
- هزینه‌های اداری و عمومی
- زیان فروش یا واگذاری دارایی
- سایر هزینه‌ها

در سطح استاندارد مادر، «هزینه‌های عملیاتی» و «هزینه‌های غیرعملیاتی» دو برچسب اصلی مستقل‌اند. طبقه‌بندی باید بر اساس ماهیت اقتصادی قلم انجام شود. **مانده ذخیره/ذخایر** با **هزینه دوره مربوط به ذخیره‌گیری یا کاهش ارزش** یکی نیست: اولی در صورت انطباق به دستهٔ اصلی «مانده‌ها و وضعیت‌ها» تعلق می‌گیرد و دومی، پس از تعیین ماهیت اقتصادی، به یکی از دو دستهٔ اصلی هزینه‌ای منتسب می‌شود. علامت منفی به‌تنهایی ماهیت هزینه را اثبات نمی‌کند.

#### 5.2.1 شواهد اولیه از پایلوت بانک سامان — هزینه‌های عملیاتی A55:F61

این جدول شواهد اولیه از یک بانک است؛ سه عنوان مشاهده‌شده کاندیدهای Metric در استاندارد مادر هستند، نه فهرست جامع یا نهایی هزینه‌های بانکی. خود منبع تصریح می‌کند که سرفصل‌های جدول تمام اقلام هزینه‌های عملیاتی صورت سود و زیان را پوشش نمی‌دهند.

| عنوان خام در نمونه سامان | خانواده مفهومی مادر | Metric کاندید برای استاندارد مادر | وضعیت و ملاحظه |
|---|---|---|---|
| هزینه سود سپرده‌ها | هزینه‌ها | `deposit_interest_expense` | هزینه سود/بهره سپرده‌ها؛ باید با هزینه سپرده در بخش سپرده‌ها و هر خلاصه دیگر تطبیق داده شود تا دوباره‌شماری رخ ندهد. |
| هزینه‌های مالی | هزینه‌ها | `financial_expense` | عنوانی گسترده؛ در نمونه A81:F87 نیز با عنوان «هزینه‌های مالی» دیده شده و باید با آن بخش و خلاصه‌های گزارش تطبیق شود. |
| هزینه کارمزد | هزینه‌ها | `fee_commission_expense` | هزینه کارمزد/خدمات؛ نوع خدمت فقط در صورت تفکیک واقعی در منبع می‌تواند Dimension باشد. |

**مشخصات زمانی و اصلاح در همین نمونه:** B هزینه تجمعی از ابتدای سال مالی تا ۱۴۰۵/۰۶/۳۱، C اصلاحات، D همان هزینه تجمعی اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱، E هزینه یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰، و F هزینه تجمعی از ابتدای سال مالی تا ۱۴۰۵/۰۷/۳۰ است. مطابق BANK-M-010، D مقدار canonical تجمعی ابتدای ماه است؛ B و C برای ردیابی/کنترل‌اند و نباید جداگانه با D جمع یا به‌عنوان هزینه مستقل شمرده شوند. E مقدار ماهانه و F مقدار تجمعی پایان ماه است. این مبانی زمانی، مشخصات مقدار یک Metric هستند و Metric جداگانه ایجاد نمی‌کنند.

**مقادیر مشاهده‌شده (میلیون ریال، به ترتیب D / E / F):** هزینه سود سپرده‌ها ۴۱۵,۱۴۱,۵۷۹ / ۸۳,۵۷۴,۳۲۶ / ۴۹۸,۷۱۵,۹۰۵؛ هزینه‌های مالی ۳,۰۰۰,۰۰۰ / ۵۰۰,۰۰۰ / ۳,۵۰۰,۰۰۰؛ هزینه کارمزد ۱۰,۵۰۵,۳۵۲ / ۲,۵۷۷,۲۴۶ / ۱۳,۰۸۲,۵۹۸.

در هر سه ردیف، D+E=F برقرار است؛ این صرفاً کنترل عددی است و مقادیر گزارش‌شده را جایگزین نمی‌کند. جدول ردیف جمع کل مستقلی در محدوده ارسالی ندارد.

**هم‌پوشانی و کنترل دوباره‌شماری:** «هزینه‌های مالی» در A55:F61 با بخش A81:F87 و خلاصه A59/A87 هم‌عنوان و هم‌مقدار گزارش شده است. بنابراین این ظهورهای تکراری نباید به‌عنوان هزینه‌های مستقل با هم جمع شوند؛ نگاشت نهایی باید نقش هر جدول (جزئیات، خلاصه یا تکرار) را روشن کند. «هزینه سود سپرده‌ها» نیز باید با Metric هزینه سود سپرده در بخش تفصیلی سپرده‌ها A62:L80 تطبیق داده شود. تا زمان تعیین قرارداد summary/detail، هر دو منبع شواهد هستند، نه دو مقدار قابل جمع.

**محدودیت پوشش:** یادداشت پایانی جدول تصریح می‌کند که این سرفصل‌ها همه اقلام هزینه‌های عملیاتی صورت سود و زیان را دربرنمی‌گیرند. پس سه Metric بالا فقط کاندیدهای مشاهده‌شده در پایلوت‌اند و نباید فهرست نهایی هزینه‌های مادر تلقی شوند. این شواهد و محدودیت در تصمیم BANK-M-012 ثبت شده‌اند.

#### 5.2.2 شواهد اولیه از پایلوت بانک سامان — وضعیت سپرده‌ها A62:L80

این بخش از گزارش، هم‌زمان چند مفهوم اقتصادی مستقل را نشان می‌دهد. در استاندارد مادر نباید مانده سپرده مشتریان، جریان دریافت و تسویه سپرده و هزینه سود سپرده در یک Metric ادغام شوند.

| مفهوم در گزارش | Metric کاندید استاندارد مادر | ماهیت | مشخصات و ملاحظه |
|---|---|---|---|
| مانده سپرده‌های سرمایه‌گذاری مشتریان | `customer_deposit_balance` | Stock | مانده در تاریخ مشخص؛ از «سپرده‌گذاری‌های خود بانک» در بخش A34:F41 متمایز است. |
| سپرده‌های دریافتی طی دوره | `customer_deposit_inflow` | Flow | جریان ورودی طی بازه گزارش؛ ستون E بر اساس عنوان و مقادیر ارسالی. |
| سپرده‌های تسویه‌شده طی دوره | `customer_deposit_settlement` | Flow | جریان تسویه طی بازه؛ علامت منفی گزارش‌شده حفظ می‌شود و نباید بدون قرارداد علامت به مقدار مثبت تبدیل شود. |
| سود سپرده‌های سرمایه‌گذاری | `deposit_interest_expense` | Flow / Expense | هزینه سود سپرده؛ H/I/J/K/L مبانی زمانی و اصلاح آن را نشان می‌دهند، نه پنج Metric جداگانه. |

**ابعاد کاندید:**
- `deposit_product_type`: نوع محصول/قرارداد سپرده؛ نمونه‌های مشاهده‌شده شامل قرض‌الحسنه جاری، قرض‌الحسنه پس‌انداز، کوتاه‌مدت، کوتاه‌مدت ویژه، بلندمدت یک‌ساله تا پنج‌ساله، گواهی سپرده ویژه سرمایه‌گذاری عام و «سایر» است. اعضای دقیق و هم‌ارزسازی بین بانک‌ها هنوز باید بررسی شوند.
- `currency_class`: ریالی / ارزی، فقط برای ردیف‌هایی که عنوان منبع این تفکیک را صریحاً دارد. از عنوان «ارزی» نمی‌توان نوع ارز یا مقدار اسمی ارز را استنتاج کرد.
- «سایر» باید به‌عنوان عضو تجمیعی منبع حفظ شود؛ اجزای آن حدس زده نمی‌شوند.

**واحد:** منبع اعلام کرده تمام مبالغ این جدول میلیون ریال‌اند. بنابراین مقادیر ارائه‌شده با همین واحد ثبت می‌شوند. وجود عبارت «ارزی» در عنوان برخی انواع سپرده، به‌تنهایی مجوز ساخت مقدار اسمی ارز یا تبدیل واحد نیست؛ منبع حاضر فقط ارقام با واحد اعلام‌شده را ارائه کرده است.

**قرارداد زمانی و اصلاح — مانده و گردش سپرده:**
- B: مانده ابتدای ماه.
- C: اصلاحات مانده ابتدای ماه.
- D: بر اساس تأیید قبلی مالک و سازگاری عددی ردیف‌ها، مانده ابتدای ماه اصلاح‌شده و مقدار canonical.
- E: سپرده‌های دریافتی طی دوره.
- F: سپرده‌های تسویه‌شده طی دوره؛ علامت منفی منبع حفظ می‌شود.
- G: مانده پایان دوره.

قاعده کنترلی مورد انتظار در این نمونه، D + E + F = G است. این رابطه صرفاً کنترل عددی است و نباید جایگزین مقدار گزارش‌شده شود. مقادیر B و C اجزای ردیابی/کنترل‌اند و با D دوباره‌شماری نمی‌شوند.

**توضیح مالک درباره عنوان:** رونویسی اولیه سرستون D به‌صورت «سپرده‌های دریافتی طی دوره ـ اصلاح‌شده» دقیق نبود. مالک توضیح داد عبارت موردنظر از نظر لغوی «سپرده سرمایه‌گذاری دریافتی طی دوره» است و احتمالاً در منبع به‌صورت خلاصه نوشته شده است (BANK-M-015). این توضیح، اصلاح متن رونویسی است؛ نقش عددی D همچنان باید بر اساس مقادیر و روابط ستون‌ها تعیین شود و از عنوان به‌تنهایی استنتاج نمی‌شود. تفسیر D به‌عنوان مانده ابتدای دوره اصلاح‌شده بر مبنای شواهد عددی و تأیید قبلی مقدار اصلاح‌شده باقی می‌ماند.

**قرارداد زمانی و اصلاح — هزینه سود سپرده:**
- H: هزینه سود سپرده تجمعی از ابتدای سال مالی تا پایان ۱۴۰۵/۰۶/۳۱.
- I: اصلاحات همان مقدار تجمعی.
- J: مقدار تجمعی اصلاح‌شده تا پایان ۱۴۰۵/۰۶/۳۱؛ مقدار canonical طبق BANK-M-010.
- K: هزینه سود سپرده طی ماه منتهی به ۱۴۰۵/۰۷/۳۰.
- L: هزینه سود سپرده تجمعی از ابتدای سال مالی تا پایان ۱۴۰۵/۰۷/۳۰.

H و I برای ردیابی/کنترل‌اند و با J دوباره‌شماری نمی‌شوند. J + K = L در ردیف‌های ارائه‌شده برقرار است؛ این رابطه کنترل عددی است و جایگزین مقادیر منبع نمی‌شود. صفرهای صریح گزارش‌شده، صفر واقعی در همین گزارش‌اند و نباید به NULL یا داده مفقود تبدیل شوند.

**تطبیق بین‌بخشی و جلوگیری از دوباره‌شماری:** جمع ردیف‌های هزینه سود سپرده در این جدول، در ستون‌های H/I/J/K/L به‌ترتیب ۳۹۵,۴۲۵,۰۱۶ / ۱۹,۷۱۶,۵۶۳ / ۴۱۵,۱۴۱,۵۷۹ / ۸۳,۵۷۴,۳۲۶ / ۴۹۸,۷۱۵,۹۰۵ میلیون ریال است. این مقادیر با ردیف «هزینه سود سپرده‌ها» در A55:F61 منطبق‌اند (B/C/D/E/F همان مقادیر متناظر را نشان می‌دهند). بنابراین A55:F61 و A62:L80 دو هزینه مستقل نیستند؛ جدول وضعیت سپرده‌ها محل تفکیک هزینه به نوع سپرده است و جدول هزینه‌های عملیاتی، نمای خلاصه/کنترلی آن در این نمونه است. نگاشت نهایی باید از ذخیره یا جمع دوباره این دو ظهور جلوگیری کند.

**محدودیت تعمیم:** این نمونه وجود این Metricها و ابعاد را در بانک سامان نشان می‌دهد؛ هنوز ثابت نمی‌کند همه بانک‌ها همین تفکیک محصول، ارز یا ستون‌بندی را دارند. «سایر» و انواع گزارش‌نشده نباید با حدس شکسته شوند. این شواهد در تصمیم BANK-M-013 ثبت شده‌اند.

### 5.3 دو دستهٔ اصلی مستقل: مانده‌ها و وضعیت‌ها و مقادیر و حجم عملیات

«مانده‌ها و وضعیت‌ها» و «مقادیر و حجم عملیات» هر دو دستهٔ اصلی مستقل و هم‌سطح با چهار دستهٔ درآمد و هزینه‌اند. در Taxonomy جاری هیچ دستهٔ مادر یا برچسب اصلی با عنوان «سایر اقلام عملیاتی و اطلاعاتی» وجود ندارد. هر داده بر اساس ماهیت خود مستقیماً به یکی از شش دستهٔ اصلی منتسب می‌شود؛ عنوان خام منبع همچنان برای شناسایی و ردیابی حفظ می‌شود.

#### 5.3.1 دستهٔ اصلی: مانده‌ها و وضعیت‌ها

نمونه خانواده‌ها و اقلام:

- مانده سپرده‌ها
- مانده تسهیلات و مطالبات
- وضعیت/طبقه‌بندی مطالبات؛ مانند جاری، سررسیدگذشته، معوق، مشکوک‌الوصول و غیرجاری، در صورت گزارش
- مانده سرمایه‌گذاری‌ها و ابزارها؛ از جمله اوراق بدهی و سرمایه‌گذاری‌های سهامی
- مانده دارایی‌ها و بدهی‌های بانکی؛ مانند وجه نقد، مطالبات از بانک‌ها یا بدهی به آن‌ها، در صورت گزارش
- موقعیت ارزی باز و مانده دارایی‌ها/بدهی‌های ارزی به تفکیک ارز
- تعهدات و اقلام خارج از ترازنامه؛ مانند ضمانت‌نامه‌ها و اعتبارات اسنادی، در صورت گزارش
- سرمایه و وضعیت‌ها/نسبت‌های نظارتی گزارش‌شده، در صورت ارتباط با گزارش هدف

##### 5.3.1.1 شواهد اولیه از پایلوت بانک سامان — سپرده‌گذاری نزد بانک‌ها، اوراق بدهی و سهام A34:F54

این جدول‌ها شواهد یک نمونه از بانک سامان‌اند. Metricها و Dimensionهای زیر کاندیدهای استاندارد مادر هستند و تا زمان بررسی بانک‌های دیگر، نباید به‌عنوان ساختار الزامی همه بانک‌ها تلقی شوند.

| بخش منبع | Metric کاندید | Dimension کاندید | ماهیت و نقش مقادیر |
|---|---|---|---|
| A34:F41 سپرده‌گذاری نزد بانک‌ها | `bank_deposit_balance` | `bank_deposit_term_type` (دیداری/مدت‌دار) و `currency_class` (ریالی/ارزی) | Stock؛ D مانده آغاز دوره اصلاح‌شده، E تغییر خالص طی ماه و F مانده پایان دوره |
| A42:F47 سرمایه‌گذاری در اوراق بدهی | `debt_security_investment_balance` | `debt_security_type` (دولتی/سایر) | Stock؛ D مانده آغاز دوره اصلاح‌شده، E تغییر خالص گزارش‌شده و F مانده پایان دوره |
| A48:F54 سرمایه‌گذاری در سهام | `equity_investment_balance` | `equity_investment_horizon` (کوتاه‌مدت/بلندمدت) | Stock؛ D مانده آغاز دوره اصلاح‌شده، E تغییر خالص گزارش‌شده و F مانده پایان دوره |
| A48:F54 ذخیره کاهش ارزش سهام | `equity_investment_impairment_allowance` | فعلاً بدون Dimension مدت سرمایه‌گذاری | کاندید Metric جداگانه؛ ذخیره کاهش ارزش، عضو کوتاه‌مدت/بلندمدت نیست. نمونه حاضر در تمام ستون‌ها صفر است و قاعده مقدار غیرصفر هنوز اعتبارسنجی نشده است. |

**قواعد مشترک مشاهده‌شده:** در این سه جدول B مانده اولیه، C اصلاحات، D مانده آغاز دوره اصلاح‌شده و canonical، E تغییر خالص گزارش‌شده طی دوره و F مانده پایان دوره است. B/C با D دوباره‌شماری نمی‌شوند. رابطه D+E=F در ردیف‌های گزارش‌شده برقرار است و فقط کنترل عددی محسوب می‌شود؛ E را نباید بدون شواهد به خرید، فروش، دریافت یا پرداخت ناخالص تبدیل کرد.

**محدودیت واحد و ارز:** مبالغ این سه جدول میلیون ریال‌اند. در سپرده‌گذاری نزد بانک‌ها، عنوان «ارزی» فقط طبقه‌بندی منبع را نشان می‌دهد و مقادیر گزارش‌شده معادل ریالی‌اند؛ مقدار اسمی ارز خارجی یا ارز مشخص از آن‌ها استنتاج نمی‌شود. این قاعده به سایر جداول ارزی تعمیم داده نمی‌شود.

**نقش در Taxonomy مادر:** مانده سپرده‌گذاری نزد بانک‌ها و مانده سرمایه‌گذاری در اوراق/سهام در دستهٔ اصلی «مانده‌ها و وضعیت‌ها» قرار می‌گیرند، نه در گروه درآمدها. درآمد حاصل از همین سرمایه‌گذاری‌ها Metric درآمدی جداگانه است؛ مانده دارایی و درآمد آن نباید با یکدیگر خلط یا جمع شوند. تغییر خالص E نیز در این نمونه یک مقدار دوره‌ای گزارش‌شده است، نه لزوماً حجم ناخالص عملیات؛ قرارداد عمومی آن هنوز باز است.

**جمع‌ها:** ردیف‌های A41، A47 و A54 جمع کنترلی‌اند و نباید همراه جزئیات دوباره‌شماری شوند. اختلاف احتمالی میان جزئیات و جمع منبع باید آشکار بماند و با تغییر خودکار اعداد پنهان نشود.

**تصمیم کاری BANK-M-016 — 2026-11-10:** شواهد A34:F54 به‌عنوان کاندیدهای Metric/Dimension در دستهٔ اصلی «مانده‌ها و وضعیت‌ها» ثبت شد. تفکیک مانده از درآمد، دو Dimension مستقل سپرده‌گذاری نزد بانک‌ها، نوع اوراق بدهی، افق سرمایه‌گذاری سهام و ذخیره کاهش ارزش به‌عنوان Metric جداگانه ثبت شدند. تفسیر E به‌عنوان تغییر خالص و نه عملیات ناخالص، محدودیت مقادیر ارزی معادل ریالی و نقش جمع‌ها نیز ثبت شد. این تصمیم مبتنی بر پایلوت سامان است، نه تأیید نهایی بین‌بانکی یا مجوز پیاده‌سازی؛ هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

### 5.3.2 دستهٔ اصلی: مقادیر و حجم عملیات

نمونه خانواده‌ها و اقلام:

- مبلغ تسهیلات اعطاشده طی دوره
- مبلغ وصول اصل تسهیلات طی دوره
- جریان ورودی و خروجی سپرده‌ها
- مبلغ خرید و فروش اوراق بهادار و سرمایه‌گذاری‌ها
- حجم معاملات ارزی به تفکیک ارز و نوع عملیات
- تعداد یا حجم خدمات و تراکنش‌های بانکی، در صورت گزارش
- سایر مقادیر و حجم‌های عملیاتی که ماهیت درآمد یا هزینه ندارند

### 5.4 قواعد تکمیلی نرخ‌ها، نسبت‌ها و ویژگی‌های بین‌بُر

نرخ یا نسبت صرفاً به دلیل عددی‌بودن، خانواده مستقل درآمد/هزینه یا دستهٔ اصلی جدید ایجاد نمی‌کند. جایگاه آن باید بر اساس نقش اطلاعاتی و ارتباطش با Metric تعیین شود. نمونه‌ها:

- نرخ سود سپرده، به‌عنوان ویژگی مرتبط با نوع سپرده و قرارداد مربوط
- نرخ سود تسهیلات، به‌عنوان ویژگی مرتبط با نوع تسهیلات
- نرخ ارز، متصل به ارز، تاریخ مرجع و در صورت وجود نوع نرخ
- نسبت کفایت سرمایه و شاخص‌های نظارتی، به‌عنوان شاخص وضعیت گزارش‌شده

اگر نرخ یا نسبت در منبع به‌صورت سنجه‌ای مستقل و معنادار گزارش شود، می‌تواند Metric مستقل داشته باشد؛ این تصمیم باید صریح و مبتنی بر شواهد باشد.

### 5.6 دیکشنری کلیدواژه‌های ماهیت داده

برای کمک به شناسایی و طبقه‌بندی یکنواخت داده‌های گزارش فعالیت ماهانه، یک دیکشنری مرکزی و تجمعی از کلیدواژه‌ها و عبارت‌های رایج نگهداری می‌شود. هر کلیدواژه یا عبارتِ تأییدشده به یکی از شش دستهٔ اصلی ماهانه متصل می‌شود؛ تعریف زیرگروه‌های احتمالی درون دسته‌ها موضوع بررسی‌های بعدی است و فعلاً در این تصمیم تعیین نشده است.

**قواعد استفاده و تکمیل دیکشنری:**

- هنگام بررسی هر قلم استخراج‌شده، عنوان خام و متن/قرائن مرتبط آن با کلیدواژه‌ها و عبارت‌های ثبت‌شده در دیکشنری تطبیق داده می‌شود. دیکشنری ابزار کمک به تشخیص است؛ تطبیق صرفاً لفظی، بدون توجه به مفهوم و بافت گزارش، مجوز طبقه‌بندی قطعی نیست.
- اگر کلیدواژه‌ای در دیکشنری وجود نداشته باشد، یا یک کلیدواژه در بافت گزارش چند تفسیر محتمل داشته باشد، یا شواهد برای انتساب یکتا کافی نباشد، باید همان مورد به‌طور مشخص از کاربر سؤال شود. طبقه‌بندی آن مورد تا دریافت پاسخ متوقف می‌شود؛ هیچ مورد مبهمی نباید بی‌پاسخ یا به‌صورت حدسی به مرحله بعد منتقل شود.
- پس از اعلام ماهیت توسط کاربر، برچسب تأییدشده به داده اعمال می‌شود و کلیدواژه/عبارت جدید، همراه با شکل‌های نوشتاری و مترادف‌های تأییدشده، به دیکشنری افزوده می‌شود تا در گزارش‌های بعدی قابل استفاده باشد.
- کلیدواژه جدید بدون تأیید ماهیت از سوی کاربر به یک برچسب متصل نمی‌شود. اگر کاربر مشخص کند کلیدواژه موجود در این مورد خاص معنای متفاوتی دارد، قاعده دیکشنری باید با ثبت بافت/استثنا اصلاح شود؛ نباید تطبیق قبلی بی‌صدا بازنویسی شود.
- برای هر مدخل، حداقل این اطلاعات نگهداری می‌شود: کلیدواژه/عبارت، شکل‌های نوشتاری یا aliasهای تأییدشده، برچسب اصلی، زیرگروه (در صورت کاربرد)، توضیح یا قید بافتی، و تاریخ/مرجع تأیید کاربر.
- دیکشنری با مشاهده و تأیید موارد جدید به‌تدریج کامل می‌شود. از روی نام‌های مشابه یا برداشت شخصی، کلیدواژه یا برچسب جدید جعل نمی‌شود.

| کلیدواژه/عبارت تأییدشده | شکل‌های نوشتاری و aliasها | برچسب اصلی ماهیت | زیرگروه (در صورت کاربرد) | قید بافتی/توضیح | مرجع تأیید |
|---|---|---|---|---|---|
| *(مدخل‌ها به‌تدریج و فقط پس از تأیید کاربر افزوده می‌شوند.)* | — | — | — | — | — |

### 5.5 اصول مرزبندی و جلوگیری از دوباره‌شماری

- این Taxonomy در سطح مفهومی و برای گزارش فعالیت ماهانهٔ همه بانک‌ها مشترک است؛ نمونه‌ها و جزئیات قابل‌انتظار ممکن است بین بانک‌ها متفاوت باشند. این قاعده به گزارش‌های دوره‌ای تعمیم داده نمی‌شود.
- شش دستهٔ اصلی گزارش فعالیت ماهانه، نام شیت، جدول، ستون Excel یا فهرست Headerهای منبع نیستند؛ هر داده بر اساس ماهیت خودش برچسب می‌گیرد و ساختار فایل نباید به Taxonomy تحمیل شود.
- عنوان خام منبع برای ردیابی و اجرای نگاشت اختصاصی حفظ می‌شود؛ اما تعداد عنوان‌ها یا تفاوت واژگانی آن‌ها باعث افزایش تعداد برچسب‌های مادر نمی‌شود.
- هر داده یک جایگاه canonical دارد. یک موضوع مشابه فقط زمانی در چند گروه ظاهر می‌شود که ماهیت‌های اقتصادی/اطلاعاتی متفاوتی داشته باشد؛ برای مثال درآمد ارزی، هزینه ارزی و حجم عملیات ارزی سه داده با ماهیت متفاوت‌اند.
- برای هر موضوع بانکی، ماهیت‌ها از هم جدا می‌شوند؛ برای نمونه:
  - مانده تسهیلات ← مانده‌ها و وضعیت‌ها
  - مبلغ اعطای تسهیلات ← مقادیر و حجم عملیات
  - درآمد تسهیلات ← درآمدهای عملیاتی
  - هزینه کاهش ارزش/ذخیره‌گیری ← یکی از دو دستهٔ هزینه‌های عملیاتی یا هزینه‌های غیرعملیاتی، پس از تعیین ماهیت و نقش اقتصادی قلم
  - مانده ذخیره ← مانده‌ها و وضعیت‌ها
- مبلغ حاصل از فروش دارایی با سود/زیان شناسایی‌شده از واگذاری یکسان نیست.
- خلاصه‌ها و جمع‌های کنترلی حفظ و برای کنترل/تطبیق استفاده می‌شوند، اما با جزئیات متناظر به‌عنوان داده‌های مستقل قابل‌جمع ثبت نمی‌شوند.
- اگر جزئیات در منبع موجود نباشد، خلاصه می‌تواند با حفظ سطح تجمیع و ماهیت روشن استفاده شود؛ جزئیات گزارش‌نشده نباید استنتاج شوند.
- Dimensionهای محتمل، بسته به شواهد، شامل نوع تسهیلات، نوع سپرده، نوع ابزار، ارز، نوع عملیات، سررسید و طبقه مطالبات هستند. این فهرست به معنی اجباری‌بودن همه ابعاد برای همه Metricها نیست.
- نبود داده، مقدار صفر یا نبود فعالیت را اثبات نمی‌کند.
- اقلام سرمایه‌ای مانند CAPEX نباید بی‌دلیل هزینه جاری تلقی شوند. پرداخت نقدی خرید دارایی، افزایش تعهدی دارایی، مخارج ساخت، تحصیل غیرنقدی و سود/زیان واگذاری مفاهیم متفاوتی‌اند؛ نحوه پوشش آن‌ها نیازمند بررسی گزارش هدف و تصمیم مستقل است.

## 6. طراحی Metric و Dimension

**جایگاه این بخش نسبت به Taxonomy:** طراحی Metric و Dimension لایه توصیف تکمیلی داده‌ها برای تحلیل و کنترل است. این طراحی نباید با شش دستهٔ اصلی ماهیت گزارش فعالیت ماهانه اشتباه شود و برای انتساب هر داده به یکی از آن شش دسته، ساخت یا تعیین Metric/Header مستقل الزامی نیست.

### 6.1 قرارداد Metric

- [x] تعریف معیار تشخیص Metric مستقل در برابر نوع محصول/خدمت که باید Dimension باشد.
- [x] تعریف شناسه پایدار و یکتای Metric مستقل از برچسب فارسی منبع.
- [ ] تعریف نام canonical، شرح، ماهیت اقتصادی و واحد/واحدهای مجاز.
- [ ] تعیین اینکه Metric می‌تواند در چند نوع گزارش ظاهر شود یا فقط در یک نوع.
- [ ] تعیین رابطه Metric با خانواده داده و گروه‌بندی عمومی.
- [ ] تعریف وضعیت‌های فعال، منسوخ و جایگزین‌شده Metric بدون از دست دادن تاریخچه.
- [x] تعیین قاعده حفظ عنوان خام منبع در زمان پردازش، با توجه به عدم آرشیو workbook.

### 6.1.1 اصول مفهومی مصوب Metric

**وضعیت:** اصول پایه در 2026-11-09 با اختیار تصمیم‌گیری فنی واگذارشده از سوی مالک، توسط مسئول طراحی فنی تعیین و در همین سند ثبت شد. این اصول مبنای ادامه طراحی هستند؛ جزئیات مدل و پیاده‌سازی هنوز تصویب نشده‌اند.

1. **Metric (سنجه):** یک مفهوم مستقل و قابل اندازه‌گیری اقتصادی یا عملیاتی است؛ مانند مانده تسهیلات، مبلغ تسهیلات اعطاشده، مبلغ وصول اصل تسهیلات یا درآمد تسهیلات.
2. **Dimension (بُعد):** مشخصه‌ای برای دسته‌بندی، تفکیک یا توصیف مقدار یک Metric است؛ مانند نوع تسهیلات، نوع سپرده، ارز یا نوع ابزار سرمایه‌گذاری. نوع محصول/خدمت معمولاً Dimension است، نه Metric مستقل.
3. **ویژگی‌های مقدار، نه Metric جدید:** دوره زمانی، تاریخ اندازه‌گیری، واحد، مقیاس، وضعیت اصلاح و سطح تجمیع به‌خودی‌خود Metric جدید ایجاد نمی‌کنند؛ این‌ها مشخصات مقدار یا زمینه گزارش آن هستند. برای مثال مقدار ماهانه و مقدار تجمعی YTD از یک Metric می‌توانند دو مقدار با مبنای زمانی متفاوت باشند.
4. **شناسه canonical:** هر Metric باید شناسه پایدار و مستقل از نام فارسی، عنوان ردیف، نام شیت یا اصطلاح اختصاصی یک بانک داشته باشد. تغییر عنوان منبع نباید هویت Metric را تغییر دهد.
5. **حفظ عنوان منبع:** عنوان خام/اصلی قلم در زمان استخراج باید همراه داده یا شواهد ingestion حفظ شود تا نگاشت انجام‌شده قابل بررسی باشد؛ چون فایل Excel آرشیو نمی‌شود، نباید به نگهداری عنوان canonical به‌تنهایی اکتفا کرد.
6. **عدم استنتاج:** اگر منبع یک Dimension یا جزئیات آن را گزارش نکرده، سیستم نباید آن را حدس بزند یا از روی نام Metric بسازد. مقدار تجمیعی باید با همان سطح تجمیع ثبت شود.

### 6.1.2 نمونه کاربرد اصول در گزارش تسهیلات سامان

این موارد نمونه توضیحی برای اعمال اصول بالا هستند و به معنی نهایی‌شدن همه نام‌ها یا شناسه‌های Metric نیستند:

- مانده ابتدای دوره، مانده اصلاح‌شده ابتدای دوره و مانده پایان دوره، از نظر مفهوم یک Metric یعنی «مانده تسهیلات» هستند؛ تاریخ/مبنای اندازه‌گیری و وضعیت اصلاح، مقدارهای آن را از هم متمایز می‌کند.
- مبلغ تسهیلات اعطاشده طی دوره و مبلغ وصول‌شده طی دوره، دو Metric مستقل‌اند؛ چون دو جریان اقتصادی متفاوت را اندازه می‌گیرند.
- درآمد تسهیلات ماهانه و درآمد تسهیلات تجمعی، یک مفهوم Metric دارند اما دوره/مبنای زمانی مقدارشان متفاوت است.
- انواع تسهیلات، مانند فروش اقساطی یا جعاله، اعضای یک Dimension مانند «نوع تسهیلات» هستند، نه Metricهای مستقل.
- یک مقدار ممکن است بیش از یک Dimension داشته باشد، مشروط بر اینکه گزارش واقعاً آن ابعاد را نشان دهد؛ برای نمونه نوع تسهیلات و ارز. وجود چند Dimension برای همه Metricها اجباری نیست.

### 6.2 قرارداد Dimension

- [x] تعریف مفهومی Dimension به‌عنوان مشخصه دسته‌بندی/توصیف Metric و تفکیک آن از خود Metric.
- [ ] شناسایی و تصویب دامنه ابعاد عمومی مانند نوع سپرده، نوع تسهیلات، نوع سرمایه‌گذاری، ارز و نوع عملیات.
- [ ] تعیین دامنه مقادیر و شناسه canonical هر عضو بُعد.
- [ ] تعیین رفتار با عنوان‌های متفاوت اما هم‌معنا بین بانک‌ها.
- [ ] تعیین رفتار با عنوان‌های تجمیعی مانند «سایر» بدون اختراع اجزای تفصیلی.
- [ ] تعیین امکان وجود چند Dimension هم‌زمان برای یک fact، مانند نوع عملیات + ارز + نوع ابزار.
- [ ] تعیین مواردی که بُعد در یک بانک تفصیلی و در بانک دیگر تجمیعی گزارش می‌شود.

### 6.3 قرارداد دوره و مقدار

- [ ] تطبیق خانواده‌های داده با قرارداد دوره مالی موجود در معماری دیتابیس.
- [ ] تفکیک ماه گزارش، فصل گزارش، دوره YTD و دوره مستقل.
- [ ] تعیین قواعد سال مالی غیرتقویمی بانک‌ها بر اساس شواهد شرکت.
- [ ] تعیین Stock date در برابر بازه Flow.
- [ ] تعیین واحد، scale، دقت و قواعد نرمال‌سازی عددی.
- [ ] تعیین رفتار مقدار منفی، صفر، NULL و داده نامعتبر.
- [ ] تعیین اینکه هر سنجه به کدام تاریخ/بازه تعلق دارد؛ عنوان فایل به‌تنهایی کافی نیست.

## 7. قواعد خلاصه، تفصیل، اصلاح و کنترل

- [ ] تعریف تفاوت Summary، Detail، Total و Control Value.
- [ ] تعیین اینکه کدام سطح در ذخیره canonical اولویت دارد؛ با توجه به تصمیم مالک، تفصیل در صورت وجود مبنای اصلی است.
- [ ] تعریف استفاده از خلاصه برای کنترل/تطبیق، بدون ثبت دوباره‌شماری.
- [ ] تعیین رفتار زمانی که فقط خلاصه گزارش شده و تفصیل موجود نیست.
- [ ] تعیین رفتار زمانی که جمع جزئیات با جمع گزارش‌شده تطبیق ندارد.
- [x] قاعده انتخاب مقدار اصلاح‌شده: اگر منبع مقدار اولیه، اصلاح و مقدار اصلاح‌شده را جداگانه نشان دهد، مقدار اصلاح‌شده معیار اصلی canonical است؛ مقدار اولیه و جزء اصلاحی برای ردیابی/کنترل حفظ می‌شوند و با مقدار نهایی دوباره‌شماری نمی‌شوند. برابری مقدار اولیه و اصلاح‌شده معتبر است.
- [ ] تعیین اینکه اصلاح به مقدار پایه، دوره یا نسخه گزارش مربوط است.
- [ ] جلوگیری از جمع‌زدن مقادیر ماهانه و YTD یا مانده‌ها و جریان‌ها.
- [ ] تعیین تلورانس فقط با دلیل مستند؛ اختلاف نباید بی‌صدا اصلاح یا حذف شود.

## 8. تطبیق با گزارش‌های واقعی بانک‌ها

### 8.1 بانک سامان — پایلوت اول

- [x] workbook نمونه ماهانه بانک سامان شناسایی شد: `excel/saman.xlsx`.
- [x] پرونده اختصاصی بانک سامان ایجاد شد: `dbReports/BANK_SAMAN_MONTHLY_STANDARD_WORKING_CHECKLIST.md`.
- [x] گزارش ماهانه سامان شامل بخش‌های درآمد، تسهیلات، سپرده‌ها، سرمایه‌گذاری، هزینه‌ها و وضعیت ارزی است.
- [x] جدول درآمدهای عملیاتی A3:F16 بر اساس رونویسی مالک تحلیل شد؛ پنج Metric کاندید به‌عنوان شواهد پایلوت در بخش 5.1.1 ثبت شدند. هشدار A16 مانع تلقی این پنج قلم به‌عنوان فهرست جامع درآمدهای بانک‌هاست.
- [x] بخش تسهیلات A17:L33 تا سطح سرستون‌ها، واحد، دوره و روابط عددی اولیه بررسی شده است؛ ابهام‌های ماهوی باز هستند.
- [x] بخش هزینه‌های مالی A81:F87، سایر درآمدها و هزینه‌های غیرعملیاتی A88:F95، وضعیت باز ارزی A96:H113 و یادداشت‌های A114:A118 بر پایه رونویسی و توضیح مستقیم مالک بررسی اولیه شدند؛ این علامت به معنی کنترل مستقل مجدد workbook یا تأیید نهایی استاندارد نیست.
- [x] دفتر یکپارچه اولیه Metric/Dimension برای بخش‌های بررسی‌شده ایجاد شد: `dbReports/BANK_SAMAN_MONTHLY_METRIC_DIMENSION_REGISTER_DRAFT.md`؛ این دفتر پیش‌نویس است و Gate C را نمی‌بندد.
- [~] نگاشت اولیه بخش درآمدهای عملیاتی A3:F16 به خانواده درآمدها انجام شد؛ تکمیل نگاشت همه بخش‌های سامان همچنان باز است.
- [ ] نگاشت همه بخش‌های گزارش ماهانه سامان به خانواده‌های استاندارد مادر.
- [ ] تعیین مواردی که در سامان وجود دارند اما در مدل مادر پوشش داده نشده‌اند.
- [ ] تعیین موارد استاندارد مادر که در نمونه سامان وجود ندارند؛ عدم حضور در این نمونه به معنی عدم نیاز عمومی نیست.
- [ ] ثبت تمام تفاوت‌ها، ابهام‌ها و تصمیم‌های مالک در پرونده اختصاصی سامان.
- [ ] تأیید مالک بر نگاشت نهایی سامان به استاندارد مادر.

### 8.2 بانک‌های دیگر

- [ ] انتخاب نمونه واقعی از بانک دوم برای آزمون تعمیم‌پذیری.
- [ ] مقایسه خانواده‌ها، Metricها، Dimensionها، دوره‌ها و واحدها با استاندارد مادر.
- [ ] ثبت تفاوت‌های واقعی بین بانک‌ها و تشخیص تفاوت قالب از تفاوت مفهومی.
- [ ] اصلاح استاندارد مادر فقط بر اساس شواهد و تصمیم مستند.
- [ ] تعیین حداقل تعداد/تنوع نمونه لازم پیش از اعلام پایداری استاندارد مادر.

### 8.2.1 شواهد مقایسه‌ای بانک ملت با پایلوت بانک سامان — گزارش ماهانه ۱۴۰۵/۰۷/۳۰

**منبع:** `dbReports/BANK_webmellat_MONTHLY_STANDARD_WORKING.md`، مبتنی بر `excel/webmellat.xlsx`. گزارش ایجنت یک Sheet قابل مشاهده `Recovered_Sheet1` با محدوده A1:L120 را ثبت کرده است. هویت بانک از نام فایل/درخواست پروژه گرفته شده و در عنوان داخل Workbook مستقلاً احراز نشده است؛ این محدودیت در انتساب منبع حفظ می‌شود.

**یافته‌های مشترک مشاهده‌شده در دو نمونه (کاندید، نه تصویب نهایی):**

| خانواده مفهومی | Metricهای کاندید با شاهد در هر دو بانک | شواهد/ملاحظه |
|---|---|---|
| درآمدها | `loan_income`, `bank_deposit_income`, `debt_security_income`, `investment_income`, `fee_commission_income` | خلاصه درآمدهای عملیاتی و درآمد تسهیلات تفصیلی در هر دو گزارش دیده شده‌اند؛ خلاصه و تفصیل درآمد تسهیلات یک مفهوم‌اند و نباید دوباره‌شماری شوند. پوشش فهرست درآمدهای عملیاتی در هر دو نمونه صریحاً کامل نیست. |
| هزینه‌ها | `deposit_interest_expense`, `financial_expense`, `fee_commission_expense` | هر سه خانواده در هر دو نمونه مشاهده شده‌اند؛ هزینه سود سپرده و هزینه مالی در بخش‌های خلاصه/تفصیلی دیگر نیز تکرار می‌شوند و باید با نقش خلاصه/جزئیات مدیریت شوند. پوشش هزینه‌های عملیاتی کامل نیست. |
| تسهیلات | `loan_balance`, `loan_disbursement_amount`, `loan_collection_amount`, `loan_income` | الگوی مانده آغاز اصلاح‌شده، اعطا، وصول و درآمد YTD/ماهانه در هر دو گزارش مشاهده شده است. علامت منفی وصولی و ماهیت دو ردیف اعتبارات اسنادی/ضمانت‌نامه همچنان نیازمند قرارداد/تأیید است. |
| سپرده مشتریان | `customer_deposit_balance`, `customer_deposit_receipt_amount`, `customer_deposit_settlement_amount`, `deposit_interest_expense` | مانده، دریافت، تسویه و هزینه سود محصولی در هر دو نمونه وجود دارد. عنوان ستون D در گزارش ملت مبهم است و اصلاحات C در نمونه ملت صفرند؛ بنابراین نقش عددی D برای ملت هنوز مستقلاً تأیید نشده و نباید صرفاً از نمونه سامان قطعی فرض شود. |
| مانده‌های سرمایه‌گذاری | `bank_deposit_balance`, `debt_security_investment_balance`, `equity_investment_balance`, `equity_investment_impairment_allowance` | سپرده‌گذاری نزد بانک‌ها، اوراق بدهی، سهام و ذخیره کاهش ارزش در هر دو نمونه مشاهده شده‌اند. تغییر E خالص است، نه لزوماً گردش ناخالص. ملت برای ذخیره کاهش ارزش مقدار غیرصفر منفی 124 میلیون ریال دارد؛ ماهیت علامت و اثر آن در جمع باید جداگانه روشن شود. |
| سود/زیان غیرعملیاتی | `non_operating_profit_loss` | هر دو نمونه اقلام فروش دارایی ثابت، وثایق تملیکی، سرمایه‌گذاری و سایر را نشان می‌دهند. مقدار ماهانه منفی در ملت مشاهده شده؛ sign به‌تنهایی ماهیت درآمد/هزینه را تعیین نمی‌کند. |
| وضعیت باز ارزی | `net_open_fx_position` کاندید | هر دو نمونه جدول وضعیت باز به تفکیک ارز دارند، مالک ملت توضیح داده عنوان B98 خلاصه‌شدهٔ «معادل ریالی مبلغ ارزی» است؛ بنابراین B:F معادل ریالی با واحد میلیون ریال‌اند. نرخ H نباید برای تبدیل مجدد B:F به کار رود. |

**تفاوت‌های Dimension و پوشش:**

- فهرست ارزها در دو بانک یکسان نیست. ملت «ریال عربستان» و «ریال قطر» را در ردیف‌های نام‌دار نشان می‌دهد؛ سامان ارزهای دیگری از جمله دلار استرالیا، دلار کانادا و ریال عمان را گزارش کرده است. این‌ها اعضای مشاهده‌شده یک Dimension کاندیدند، نه Metric جدید و نه فهرست بسته/الزامی.
- ملت در A113:A114 دو ردیف عددی دارند، اما چون سلول ستون اول آن‌ها خالی است، طبق قاعده BANK-M-019 کل این ردیف‌ها نادیده گرفته می‌شوند و هیچ‌یک از مقادیر ستون‌های دیگرشان استخراج نمی‌شود.
- یادداشت A120 ملت می‌گوید حساب‌های محدودشده نزد بانک‌های خارجی به‌دلیل کم‌اهمیت‌بودن جداگانه افشا نشده‌اند. این «عدم افشا به‌علت اهمیت» است، نه مقدار صفر یا نبود قطعی حساب.
- نرخ دلار ثبت‌شده در دو نمونه برای تاریخ ۱۴۰۵/۰۷/۳۰ به‌ترتیب 1,827,232 و 1,827,235 ریال است. اختلاف ۳ ریالی به‌تنهایی خطا یا قرارداد متفاوت را ثابت نمی‌کند؛ نرخ و منبع/زمان نرخ باید در قرارداد عمومی provenance داشته باشد و نباید بین بانک‌ها یکسان فرض شود.
- نرخ ارز در جدول FX، در صورت ثبت، ویژگی نرخ با Dimension ارز و تاریخ مرجع است؛ نباید با مقدار وضعیت ارزی یکی گرفته شود. واحد/مبنای نرخ ملت هنوز نیازمند کنترل است.

**بازبینی کیفیت گزارش ملت و محدودیت تفسیر:**

1. در جدول Metricهای گزارش ملت، ردیف `customer_deposit_balance` ستون D را «آغاز اصلاح‌شده» معرفی می‌کند، اما بخش دوره‌ها همان گزارش به‌درستی می‌گوید C65:C80 همگی صفرند و این نمونه به‌تنهایی عنوان/نقش D را مستقل اثبات نمی‌کند. برای استاندارد مادر، D ملت تا تأیید مالک/تهیه‌کننده **نامشخص/کاندید** باقی می‌ماند؛ BANK-M-010 فقط پس از احراز اینکه ستون واقعاً مقدار اصلاح‌شده همان Metric است اعمال می‌شود.
2. گزارش ملت برای ذخیره کاهش ارزش A53 مقدار -124 میلیون ریال ثبت می‌کند و می‌گوید در جمع A54 منظور شده است. این شاهد وجود مقدار غیرصفر است، اما هنوز برای تعیین قرارداد sign، ماهیت contra-asset و رفتار ذخیره در تجمیع کافی نیست.
3. در FX ملت، مالک عنوان کامل B98 را «معادل ریالی مبلغ ارزی» توضیح داده است؛ بنابراین B:F معادل ریالی با مقیاس میلیون ریال‌اند. نرخ H نباید برای تبدیل مجدد این مقادیر به کار رود.
4. محاسبات تطبیق گزارش‌شده، کنترل‌های عددی روی workbook هستند؛ جایگزین اعداد منبع یا اثبات‌کننده ماهیت حسابداری نیستند.

**نتیجه:** نمونه دوم شواهد قوی‌تری برای مشترک‌بودن خانواده‌های داده و برخی Metricهای کاندید فراهم می‌کند، اما Gate C/D/E و Gate F را نمی‌بندد. این دو نمونه برای ساخت یک فهرست کاندید بین‌بانکی مفیدند؛ تصویب عمومی هنوز به تعریف دقیق Metric/Dimension، قرارداد زمانی/واحد/sign، کنترل مستقل موارد باز و احتمالاً نمونه‌های بیشتر نیاز دارد.

### 8.2.2 شواهد مقایسه‌ای نمونه سوم — گزارش ماهانه منتهی به ۱۴۰۲/۰۱/۳۱

**منبع:** `dbReports/BANK_websader_MONTHLY_STANDARD_WORKING.md`، مبتنی بر `excel/websader.xlsx`. Workbook یک Sheet قابل مشاهده `Recovered_Sheet1` با محدوده A1:J93 دارد و هشت جدول عددی اصلی در آن شناسایی شده است. عنوان A3 «گزارش فعالیت ماهانه» و تاریخ پایان دوره ۱۴۰۲/۰۱/۳۱ است. نام بانک در محتوای Workbook احراز نشده و نام فایل مبنای تعیین هویت نیست. مالک در BANK-M-021 تأیید کرده است که این نمونه متعلق به بانک صادرات است؛ بنابراین هویت آن بر اساس تأیید مالک ثبت می‌شود، نه استنتاج از فایل.

**یافته‌های مشترک سه نمونه (کاندید، نه تصویب نهایی):**

| خانواده مفهومی | Metricهای کاندید با شاهد در هر سه نمونه | شواهد/ملاحظه |
|---|---|---|
| درآمدها | `loan_income`, `bank_deposit_income`, `debt_security_income`, `investment_income`, `fee_commission_income` | پنج عنوان درآمد خلاصه در هر سه نمونه دیده شده‌اند؛ درآمد تسهیلات در جدول تسهیلات نیز تفصیل می‌شود و خلاصه/تفصیل نباید دوباره‌شماری شوند. پوشش درآمد عملیاتی در نمونه سوم نیز صریحاً کامل نیست (A16). |
| هزینه‌ها | `deposit_interest_expense`, `financial_expense`, `fee_commission_expense` | سه عنوان هزینه در هر سه نمونه مشاهده شده‌اند؛ هزینه سود سپرده و هزینه مالی در جداول تفصیلی تکرار می‌شوند و نقش خلاصه/تفصیل باید حفظ شود. پوشش هزینه‌ها در نمونه سوم کامل نیست (A61). |
| تسهیلات | `loan_balance`, `loan_disbursement_amount`, `loan_collection_amount`, `loan_income` | هر سه نمونه ۱۳ عنوان محصولی مشابه و مانده/اعطا/وصول/درآمد را نشان می‌دهند. علامت وصولی منفی است؛ در نمونه سوم A91 تصریح می‌کند بعضی جریان‌ها شامل اصلاح یا تغییر طبقه‌بندی‌اند. |
| سپرده مشتریان | `customer_deposit_balance`, `customer_deposit_receipt_amount`, `customer_deposit_settlement_amount`, `deposit_interest_expense` | مانده، دریافت، تسویه و سود محصولی در هر سه نمونه دیده شده‌اند. نقش ستون D در نمونه سوم به‌دلیل عنوان «دریافتی طی دوره ـ اصلاح‌شده» و صفر بودن C، همچنان باز است؛ نباید از نمونه سامان به آن تعمیم داده شود. |
| مانده‌های سرمایه‌گذاری | `bank_deposit_balance`, `debt_security_investment_balance`, `equity_investment_balance`, `equity_investment_impairment_allowance` | سپرده‌گذاری نزد بانک‌ها، اوراق، سهام و ذخیره کاهش ارزش در هر سه نمونه دیده شده‌اند. تغییرات E خالص‌اند، نه لزوماً گردش ناخالص. در نمونه سوم ذخیره کاهش ارزش صفر صریح است؛ بنابراین رفتار غیرصفر آن از این نمونه آزموده نمی‌شود. |

**یافته‌های خاص نمونه سوم و تفاوت‌ها:**

- دوره گزارش به ۱۴۰۲/۰۱/۳۱ ختم می‌شود، درحالی‌که دو نمونه قبلی به ۱۴۰۵/۰۷/۳۰ ختم می‌شوند. درآمدها و هزینه‌ها در این نمونه فقط ستون ماه جاری و YTD دارند و چون نمونه مربوط به اولین ماه دوره گزارش‌شده است، مقادیر این دو ستون برابرند. این برابری قاعده عمومی نیست و تاریخ انتشار فایل/نسل قالب را نیز اثبات نمی‌کند.
- در جدول‌های مانده، ساختار مانده اولیه، اصلاح، مانده اصلاح‌شده، تغییر خالص و مانده پایان دیده می‌شود. در درآمد/هزینه خلاصه، ستون اصلاح جداگانه وجود ندارد.
- یادداشت A91 می‌گوید بعضی مبالغ تسهیلات اعطایی/وصولی و سپرده دریافتی/تسویه‌شده شامل اصلاحات و تغییر طبقه‌بندی‌اند؛ مقدار اصلاح جداگانه گزارش نشده است. بنابراین این Flowها را نباید بدون قید به‌عنوان گردش ناخالص مستقل تعبیر کرد. این شاهد جدید فعلاً مختص همین نمونه است و قرارداد عمومی هنوز باز می‌ماند.
- یادداشت A93 تصریح می‌کند کارمزد وام قرض‌الحسنه در درآمد کارمزد A15 منظور شده است؛ این یک مرزبندی دامنه‌ای برای جلوگیری از دوباره‌شماری است، نه Metric درآمدی جداگانه.
- A93 همچنین می‌گوید اطلاعات مطالبات از دولت و شعب خارج از کشور در جداول نیامده است؛ این محدودیت افشا/پوشش است، نه صفر.
- جدول سود/زیان غیرعملیاتی و جدول خالص وضعیت باز ارزی در این Workbook مشاهده نشدند. نبود آن‌ها در این نمونه به معنی صفر یا عدم وجود عمومی نیست.
- A11 با جمع درآمد تسهیلات تفصیلی A33 برابر است؛ A58 با سود سپرده تفصیلی A80 و A59 با جمع هزینه مالی A87 تطبیق دارند. جمع‌های A33/A41/A47/A54/A80/A87 کنترل‌اند و با اجزای خود دوباره‌شماری نمی‌شوند.
- BANK-M-019 در این Workbook به‌صورت مورد واقعی آزموده نشد؛ در محدوده داده‌ای جداول، ردیف داده‌ای با سلول ستون اول خالی و سایر مقادیر پر مشاهده نشد. بنابراین این نمونه نه تصمیم را نقض می‌کند و نه آزمون موردی آن محسوب می‌شود.

**ارزیابی همگرایی:** سه نمونه شواهد قوی برای یک هسته مشترک ساختاری و اصطلاحی و شواهد نسبتاً قوی برای خانواده‌های اقتصادی پایه فراهم می‌کنند. بااین‌حال قراردادهای زمانی، ستون‌های اصلاح، معنای برخی جریان‌ها، پوشش FX و سود/زیان غیرعملیاتی یکسان نیستند. از آنجا که تاریخ انتشار/نسل قالب نمونه‌ها معلوم نیست، این سه Workbook برای اثبات روند تاریخی همگرایی «گزارش‌های جدیدتر» کافی نیستند؛ فقط وجود هسته مشترک در سه نمونه را پشتیبانی می‌کنند.

**نتیجه:** این نمونه تعداد شواهد Metricهای کاندید مشترک را برای خانواده‌های جدول بالا به سه می‌رساند، اما Gate C/D/E/F یا تأیید نهایی را نمی‌بندد. هویت بانک با تصمیم BANK-M-021 توسط مالک به‌عنوان بانک صادرات تأیید شده است؛ ابهام D64 و جریان‌های مشمول اصلاح/تغییر طبقه‌بندی همچنان برای قرارداد مادر باز می‌مانند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

### 8.2.3 تأیید هویت نمونه سوم توسط مالک — بانک صادرات

در تاریخ 2026-11-10 مالک پروژه صریحاً تأیید کرد که Workbook با نام `excel/websader.xlsx` متعلق به **بانک صادرات** است. این هویت از محتوای Workbook استخراج نشده؛ منبع آن تأیید مالک است. بنابراین نمونه سوم در مقایسه بین‌بانکی باید از این پس «بانک صادرات» نامیده شود، نه «بانک با هویت نامشخص».

این تأیید، نتیجه تحلیل محتوای فایل یا قراردادهای Metric/Dimension را تغییر نمی‌دهد؛ فقط ابهام هویت بانک را می‌بندد. دوره گزارش همچنان ۱۴۰۲/۰۱/۳۱ است.

### 8.2.4 دفتر یکپارچه Metricهای کاندید سه بانک — 2026-11-10

**هدف و وضعیت:** این دفتر نامزدهای Metric را از سه گزارش ماهانه بانک سامان، بانک ملت و بانک صادرات در یک جدول واحد جمع می‌کند. «مشاهده‌شده در هر سه نمونه» فقط سطح شواهد بین‌بانکی را نشان می‌دهد؛ به معنی تصویب تعریف نهایی، الزام حضور در همه بانک‌ها، بسته‌شدن Gate C/D/E/F یا مجوز پیاده‌سازی نیست. نام‌ها و شناسه‌های زیر شناسه‌های کاندیدند و تا تصویب Gate C قطعی محسوب نمی‌شوند.

**منابع مقایسه:**
- سامان: `dbReports/BANK_SAMAN_MONTHLY_STANDARD_WORKING_CHECKLIST.md` و دفتر پیشنهادی `dbReports/BANK_SAMAN_MONTHLY_METRIC_DIMENSION_REGISTER_DRAFT.md`.
- ملت: `dbReports/BANK_webmellat_MONTHLY_STANDARD_WORKING.md`.
- صادرات: `dbReports/BANK_websader_MONTHLY_STANDARD_WORKING.md`؛ هویت بانک با تأیید مالک ثبت شده است.

#### 8.2.4.1 فهرست Metricهای کاندید مشترک

| خانواده | شناسه کاندید Metric | تعریف مفهومی اولیه (غیرنهایی) | ماهیت | شواهد سامان | شواهد ملت | شواهد صادرات | Dimensionهای کاندید و وضعیت |
|---|---|---|---|---|---|---|---|
| درآمدها | `loan_income` | درآمد شناسایی‌شده از تسهیلات اعطایی؛ خلاصه و تفصیل محصولی یک مفهوم‌اند | Flow / درآمد | A3:F16؛ A17:L33 | A10:F15؛ A17:L33 | A8:C16؛ A17:I33 | `loan_product_type` در جدول تفصیلی؛ هم‌پوشانی خلاصه/تفصیل باید مانع دوباره‌شماری شود |
| درآمدها | `bank_deposit_income` | درآمد حاصل از سپرده‌گذاری/وجوه نزد بانک‌ها؛ نه خود مانده سپرده‌گذاری | Flow / درآمد | A3:F16 | A10:F15 | A8:C16 | Dimension در عنوان خلاصه گزارش نشده |
| درآمدها | `debt_security_income` | درآمد حاصل از اوراق بدهی؛ مستقل از مانده سرمایه‌گذاری در اوراق | Flow / درآمد | A3:F16 | A10:F15 | A8:C16 | نوع اوراق فقط در صورت تفکیک منبع |
| درآمدها | `investment_income` | درآمد سرمایه‌گذاری‌ها با همان دامنه کلی عنوان منبع؛ بدون محدودکردن به سهام یا اوراق خاص | Flow / درآمد | A3:F16 | A10:F15 | A8:C16 | Dimension خاصی از عنوان خلاصه اثبات نشده |
| درآمدها | `fee_commission_income` | درآمد کارمزد و خدمات بانکی در دامنه‌ای که گزارش بانک به این عنوان نسبت می‌دهد | Flow / درآمد | A3:F16 | A10:F15 | A8:C16 | نوع خدمت فقط در صورت تفکیک واقعی منبع؛ در صادرات A93 شمول کارمزد وام قرض‌الحسنه را تصریح می‌کند |
| هزینه‌ها | `deposit_interest_expense` | هزینه سود پرداختی به سپرده‌های مشتریان؛ ظهور خلاصه و تفصیلی آن یک مفهوم اقتصادی است | Flow / هزینه | A55:F61 و A62:L80 | A57:F61 و A62:L80 | A55:C61 و A62:J80 | `customer_deposit_product_type` در جدول تفصیلی؛ خلاصه و تفصیل نباید دو بار ذخیره/جمع شوند |
| هزینه‌ها | `financial_expense` | هزینه‌های مالی گزارش‌شده، با حفظ تفکیک انواعی که منبع ارائه می‌کند | Flow / هزینه | A55:F61 و A81:F87 | A57:F61 و A81:F87 | A55:C61 و A81:C87 | `financial_expense_type`؛ عملیاتی/غیرعملیاتی بودن بعضی اجزا هنوز روشن نیست |
| هزینه‌ها | `fee_commission_expense` | هزینه کارمزد گزارش‌شده؛ دامنه دقیق تابع عنوان و پوشش همان بانک است | Flow / هزینه | A55:F61 | A57:F61 | A55:C61 | Dimension خدمت/نوع هزینه فقط در صورت تفکیک منبع؛ فهرست هزینه‌ها در نمونه صادرات کامل اعلام نشده |
| تسهیلات | `loan_balance` | مانده تسهیلات اعطایی گزارش‌شده در تاریخ‌های آغاز و پایان دوره | Stock | A17:L33 | A17:L33 | A17:I33 | `loan_product_type`؛ معنای مانده و وضعیت اصلاح باید با سرستون همان بانک احراز شود |
| تسهیلات | `loan_disbursement_amount` | مبلغ تسهیلات اعطایی گزارش‌شده طی بازه | Flow / عملیات | A17:L33 | A17:L33 | A17:I33 | `loan_product_type`؛ تعداد قرارداد/تسهیلات از مبلغ استنتاج نمی‌شود |
| تسهیلات | `loan_collection_amount` | مبلغ وصولی تسهیلات گزارش‌شده طی بازه؛ بدون فرض درباره علامت یا اینکه تمام مبلغ صرفاً اصل تسهیلات است | Flow / عملیات | A17:L33 | A17:L33 | A17:I33 | `loan_product_type`؛ مقادیر منفی در نمونه‌ها دیده شده‌اند و قرارداد علامت باز است |
| سپرده مشتریان | `customer_deposit_balance` | مانده سپرده‌های مشتریان در تاریخ‌های آغاز/پایان دوره؛ از سپرده‌گذاری خود بانک نزد بانک‌ها متمایز است | Stock / بدهی | A62:L80 | A62:L80 | A62:J80 | `customer_deposit_product_type`؛ تفسیر ستون D در صادرات به‌علت عنوان منبع و شواهد موجود باز است |
| سپرده مشتریان | `customer_deposit_receipt_amount` | مبلغ سپرده‌های دریافت‌شده طی بازه گزارش | Flow / عملیات | A62:L80؛ در دفتر سامان با نام `customer_deposit_inflow` | A62:L80 | A62:J80 | `customer_deposit_product_type`؛ اصلاح/تغییر طبقه‌بندی ممکن است در مبلغ اثر داشته باشد |
| سپرده مشتریان | `customer_deposit_settlement_amount` | مبلغ سپرده‌های تسویه‌شده طی بازه گزارش | Flow / عملیات | A62:L80؛ در دفتر سامان با نام `customer_deposit_settlement` | A62:L80 | A62:J80 | `customer_deposit_product_type`؛ علامت منبع حفظ شود و قرارداد آن باز است |
| مانده‌ها و وضعیت‌ها | `bank_deposit_balance` | مانده سپرده‌ها و وجوه بانک نزد سایر بانک‌ها؛ دارایی بانک، نه سپرده مشتری | Stock | A34:F41 | A34:F41 | A34:F41 | `bank_deposit_term_type` و `currency_class`؛ «ارزی» در این جدول به‌تنهایی مقدار اسمی ارز را نشان نمی‌دهد |
| مانده‌ها و وضعیت‌ها | `debt_security_investment_balance` | مانده سرمایه‌گذاری بانک در اوراق بدهی | Stock | A42:F47 | A42:F47 | A42:F47 | `debt_security_type`؛ «سایر اوراق» تجمیعی می‌ماند |
| مانده‌ها و وضعیت‌ها | `equity_investment_balance` | مانده سرمایه‌گذاری بانک در سهام، با تفکیک مدت در صورت گزارش | Stock | A48:F54 | A48:F54 | A48:F54 | `equity_investment_horizon`؛ کوتاه‌مدت/بلندمدت فقط Dimension مشاهده‌شده است |
| مانده‌ها و وضعیت‌ها | `equity_investment_impairment_allowance` | مانده ذخیره/کاهنده ارزش سرمایه‌گذاری سهامی؛ نه هزینه دوره به‌صورت پیش‌فرض | Stock / ذخیره | A48:F54؛ مقدار نمونه صفر | A48:F54؛ مقدار غیرصفر منفی `-124` | A48:F54؛ مقدار نمونه صفر | فعلاً بدون Dimension مدت؛ قرارداد علامت، ارائه و تجمیع نیازمند بررسی است |

**نکات نام‌گذاری برای حل پیش از Gate C:**
1. دفتر سامان برای دریافت سپرده از `customer_deposit_inflow` و برای تسویه از `customer_deposit_settlement` استفاده کرده است؛ دو گزارش مقایسه‌ای از `customer_deposit_receipt_amount` و `customer_deposit_settlement_amount` استفاده می‌کنند. این سند نام‌های اخیر را صرفاً به‌عنوان نامزد canonical موقت انتخاب می‌کند؛ نام‌های سامان باید به‌عنوان alias/نام قدیمی ثبت شوند، نه Metricهای جداگانه.
2. برای Dimension نوع سپرده مشتری، نام `deposit_product_type` در دفتر سامان و `customer_deposit_product_type` در گزارش‌های مقایسه‌ای دیده می‌شود. نام دوم در این دفتر نامزد موقت است؛ دامنه و معنای عضوها باید پیش از تصویب یکسان‌سازی شود.
3. نام `loan_collection_amount` به معنی «وصول اصل تسهیلات» نیست مگر آنکه منبع/تعریف حسابداری آن را تأیید کند. تعریف فعلی عمداً خنثی و محدود به مبلغ وصولی گزارش‌شده است.
4. نام `equity_investment_impairment_allowance` به‌عنوان مانده ذخیره حفظ می‌شود؛ مقدار منفی ملت به‌تنهایی قاعده sign یا طبقه‌بندی حسابداری را نهایی نمی‌کند.

#### 8.2.4.2 Dimensionهای کاندید با شواهد سه‌نمونه‌ای

| شناسه کاندید Dimension | مفهوم | شواهد و اعضای مشاهده‌شده | Metricهای مرتبط | محدودیت |
|---|---|---|---|---|
| `loan_product_type` | نوع/محصول تسهیلات | ۱۳ عنوان محصولی مشابه در هر سه نمونه؛ از جمله فروش اقساطی، جعاله، مرابحه، مشارکت، قرض‌الحسنه و سایر | `loan_balance`, `loan_disbursement_amount`, `loan_collection_amount`, `loan_income` | اعضای مبهم/تجمیعی مانند «سایر» و ردیف‌های اعتبارات اسنادی/ضمانت‌نامه بدون استنتاج حفظ شوند |
| `customer_deposit_product_type` | نوع/محصول سپرده مشتری | خانواده عناوین سپرده در هر سه نمونه؛ جاری، پس‌انداز، کوتاه‌مدت، بلندمدت، گواهی سپرده و سایر؛ برخی عنوان‌ها ریالی/ارزی را ترکیب می‌کنند | چهار Metric سپرده مشتری و `deposit_interest_expense` | جداسازی محصول از طبقه ارز هنوز باید طراحی شود؛ عضو «سایر» تفصیل داده نمی‌شود |
| `bank_deposit_term_type` | نوع سپرده بانک نزد بانک‌ها | دیداری / مدت‌دار در هر سه نمونه | `bank_deposit_balance` | سررسید دقیق از این Dimension استنتاج نمی‌شود |
| `currency_class` | طبقه ارز در سپرده‌گذاری بانک نزد بانک‌ها | ریالی / ارزی در هر سه نمونه | `bank_deposit_balance` | طبقه ارزی با ارز مشخص یا مقدار اسمی ارز یکی نیست |
| `debt_security_type` | نوع اوراق بدهی | اوراق بهادار دولتی / سایر اوراق در هر سه نمونه | `debt_security_investment_balance` | عضو «سایر» تجمیعی است |
| `equity_investment_horizon` | افق سرمایه‌گذاری سهامی | کوتاه‌مدت / بلندمدت در هر سه نمونه | `equity_investment_balance` | ردیف ذخیره کاهش ارزش عضو این Dimension نیست |
| `financial_expense_type` | نوع هزینه مالی | هزینه تسهیلات از سایر بانک‌ها/مؤسسات، بانک مرکزی و سایر هزینه‌های مالی در هر سه نمونه | `financial_expense` | عملیاتی/غیرعملیاتی بودن و دامنه «سایر» روشن نیست |

نوع خدمت برای درآمد/هزینه کارمزد، نوع اوراق برای درآمد اوراق، و ارز مشخص برای سپرده‌های صرفاً با برچسب «ارزی» در این جدول به‌عنوان Dimension مشترک تأیید نمی‌شوند؛ فقط در صورت تفکیک صریح منبع قابل ثبت‌اند.

#### 8.2.4.3 قراردادهایی که هنوز مشترک و نهایی نیستند

- **واحد:** در هر سه گزارش نمونه، واحد اعلام‌شده برای مبالغ بخش‌های بررسی‌شده میلیون ریال است؛ این شاهد برای نمونه‌های فعلی است و مجوز تعمیم بی‌قید به همه بانک‌ها/همه جدول‌ها نیست. واحد باید در سطح جدول/Metric و از سرستون یا یادداشت معتبر خوانده شود.
- **Flow و دوره:** درآمد و هزینه معمولاً مقدار ماه جاری و YTD دارند؛ تسهیلات و سپرده مشتری علاوه بر درآمد/هزینه، جریان‌های دوره‌ای دارند. در نمونه صادرات (۱۴۰۲/۰۱/۳۱) ماه جاری و YTD در جدول‌های درآمد/هزینه برابرند چون نمونه در اولین ماه دوره است؛ این برابری قاعده عمومی نیست. دو نمونه دیگر دوره‌های ۱۴۰۵/۰۷/۳۰ را دارند و ستون‌های اصلاح/YTD متفاوتی نشان می‌دهند.
- **Stock و تاریخ اندازه‌گیری:** مانده‌های تسهیلات، سپرده مشتری و سرمایه‌گذاری‌ها در نقاط آغاز/پایان دوره گزارش می‌شوند. وجود ستون «اصلاح‌شده» باید برای همان جدول احراز شود؛ BANK-M-010 فقط وقتی اعمال می‌شود که نقش مقدار اصلاح‌شده واقعاً روشن باشد.
- **اصلاح و طبقه‌بندی Flow:** یادداشت A91 صادرات تصریح می‌کند برخی مبالغ اعطا/وصول تسهیلات و دریافت/تسویه سپرده شامل اصلاحات و تغییر طبقه‌بندی‌اند. این شاهد مانع فرض «گردش ناخالص مستقل و بدون تعدیل» است، اما جزئیات اصلاح در همان گزارش جدا نشده است؛ قرارداد عمومی Flow همچنان باز است.
- **علامت:** مقادیر وصولی تسهیلات و تسویه سپرده در نمونه‌ها منفی دیده می‌شوند. علامت خام باید حفظ شود؛ معنی اقتصادی/قراردادی علامت و نحوه محاسبه مانده از آن هنوز نیازمند تصمیم است.
- **خلاصه/تفصیل:** درآمد تسهیلات در خلاصه و جدول تفصیلی تسهیلات، هزینه سود سپرده در خلاصه و جدول تفصیلی سپرده، و هزینه مالی در خلاصه و جدول جزئیات تکرار می‌شوند. این‌ها یک مفهوم با سطوح ارائه متفاوت‌اند؛ ذخیره/جمع دوباره آن‌ها مجاز نیست. جمع‌های کل نیز نقش کنترل دارند.
- **پوشش ناقص:** یادداشت‌های A16 و A61 در نمونه صادرات ناقص‌بودن فهرست درآمد و هزینه را اعلام می‌کنند. نبود یک ردیف در نمونه، مقدار صفر یا نبود عمومی Metric را ثابت نمی‌کند.
- **مرز درآمد کارمزد و تسهیلات:** A93 صادرات می‌گوید کارمزد وام قرض‌الحسنه در درآمد کارمزد منظور شده است. این یادداشت باید در نگاشت و کنترل دوباره‌شماری لحاظ شود؛ بدون تعریف دامنه، کارمزد را به درآمد تسهیلات اضافه نکنید.
- **ابهام D64 سپرده مشتری صادرات:** سرستون D64 «سپرده‌های دریافتی طی دوره ـ اصلاح‌شده» گزارش شده، درحالی‌که نقش عددی/ساختاری آن در گزارش تحلیلی به‌طور قطعی حل نشده است. از الگوی سامان یا ملت برای پرکردن این ابهام استفاده نکنید؛ نگاشت این ستون تا شواهد معتبر باز می‌ماند.
- **ذخیره کاهش ارزش سهام:** در سامان و صادرات مقدار نمونه صفر و در ملت مقدار غیرصفر منفی `-124` گزارش شده است. وجود Metric کاندید در هر سه نمونه تأیید می‌شود، اما sign، ماهیت contra-asset، اثر در جمع و رابطه آن با هزینه دوره هنوز نهایی نیست.
- **FX و سود/زیان غیرعملیاتی:** این دو خانواده در سامان و ملت مشاهده شده‌اند، اما در Workbook صادرات جدول متناظر دیده نشده است. پس در این مرحله در فهرست Metricهای مشترک هر سه نمونه قرار نمی‌گیرند؛ نبودشان در صادرات به معنی صفر یا نبود این مفاهیم در بانک صادرات یا سایر بانک‌ها نیست. قرارداد عمومی نرخ ارز/واحد/تاریخ مرجع نیز جداگانه باز است.

**نتیجه این مرحله:** سه نمونه برای تدوین یک فهرست اولیه ۱۸تایی از Metricهای کاندید مشترک و هفت Dimension کاندید شواهد فراهم می‌کنند. هنوز باید تعریف اقتصادی دقیق، مرزهای شمول، aliasها، قراردادهای دوره/واحد/sign، وضعیت اصلاح و قواعد summary/detail برای هر Metric تصویب شوند. هیچ‌یک از Gateهای C تا F با این ثبت بسته نمی‌شود و هیچ کد، schema، migration یا داده‌ای تغییر نکرده است.

**تصمیم کاری BANK-M-022 — 2026-11-10:** دفتر یکپارچه کاندیدهای Metric و Dimension بر اساس سه نمونه ماهانه سامان، ملت و صادرات ثبت شد. نام‌های موقت canonical و aliasهای مشاهده‌شده، سطح شواهد سه‌بانکی و ابهام‌های زمانی/اصلاح/sign/واحد/خلاصه-تفصیل مستند شدند. این تصمیم ثبت شواهد و یکسان‌سازی پیشنهادی نام‌هاست، نه تصویب نهایی مدل یا مجوز پیاده‌سازی.


## 9. دروازه‌های تأیید و خروجی‌ها

- [ ] **Gate A — دامنه:** خانواده‌های داده بانکی و حدود دامنه V1 روشن و تأیید شوند.
- [x] **Gate B — Taxonomy گزارش فعالیت ماهانه:** شش دستهٔ اصلی و مرز آن‌ها با تصمیم مالک ثبت شد؛ انتساب هر Header/قلم بر اساس ماهیت است، نه عنوان خام منبع. این Gate دربارهٔ گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه تصمیمی ایجاد نمی‌کند.
- [ ] **Gate C — Metric/Dimension:** فهرست Metricهای پایه و Dimensionهای مشترک با تعریف دقیق تأیید شود.
- [ ] **Gate D — Temporal/Value:** Stock/Flow، دوره، YTD، واحد، scale، علامت و NULL/zero تعیین تکلیف شوند.
- [ ] **Gate E — Reconciliation:** خلاصه، تفصیل، جمع کنترلی و اصلاحات قرارداد روشن داشته باشند.
- [ ] **Gate F — Cross-bank validation:** استاندارد با نمونه سامان و حداقل یک بانک دیگر آزموده شود.
- [ ] **Gate G — Owner approval:** مالک نسخه مفهومی استاندارد مادر را صریحاً تأیید کند.
- [ ] پس از Gate G، نگاشت/استاندارد اختصاصی بانک سامان تکمیل شود.
- [ ] پس از تأیید استاندارد مادر و بانک پایلوت، ساختار استاندارد اجرایی نسخه‌دار طراحی شود.
- [ ] پیش از تأیید موارد فوق، کد، schema، migration یا داده تغییر نکند.



### 5.2.3 شواهد اولیه از پایلوت بانک سامان — وضعیت تسهیلات A17:L33

این بخش شواهد یک نمونه واقعی است و Metricها/Dimensionهای زیر هنوز کاندیدهای استاندارد مادرند؛ تعمیم آن‌ها به همه بانک‌ها منوط به بررسی نمونه‌های دیگر است.

| عنوان خام/مفهوم در نمونه | Metric کاندید مادر | ماهیت | نقش ستون‌ها |
|---|---|---|---|
| مانده تسهیلات اعطایی | `loan_balance` | Stock | B مانده ابتدای ماه قبل از اصلاح؛ C اصلاح؛ D مانده ابتدای ماه اصلاح‌شده؛ G مانده پایان دوره |
| تسهیلات اعطایی طی دوره | `loan_disbursement_amount` | Flow | E جریان اعطای تسهیلات طی دوره |
| تسهیلات وصولی طی دوره | `loan_collection_amount` | Flow | F جریان وصول گزارش‌شده؛ علامت منفی منبع عیناً حفظ می‌شود و معنای قراردادی علامت هنوز باز است |
| درآمد تسهیلات | `loan_income` | Flow؛ ماهانه یا YTD | H درآمد YTD پیش از اصلاح؛ I اصلاح؛ J درآمد YTD اصلاح‌شده؛ K درآمد ماهانه؛ L درآمد YTD پایان ماه |

**قاعده اصلاح:** مطابق BANK-M-010، D معیار canonical مانده ابتدای دوره پس از اصلاح و J معیار canonical درآمد تجمعی ابتدای دوره پس از اصلاح‌اند. B/H و C/I برای ردیابی و کنترل حفظ می‌شوند و نباید همراه D/J به‌عنوان مقادیر اقتصادی مستقل دوباره‌شماری شوند. K مقدار ماهانه و L مقدار تجمعی پایان ماه است؛ این‌ها مبانی زمانی یک Metric هستند، نه Metricهای جداگانه.

**Dimension کاندید:** `loan_product_type` برای انواع صریح تسهیلات مانند فروش اقساطی، جعاله، مرابحه، اجاره به شرط تملیک، سلف، مضاربه، مشارکت مدنی، خرید دین و قرض‌الحسنه. «سایر تسهیلات» فقط عضو تجمیعی است و نباید به اجزای فرضی شکسته شود. «تسهیلات ارزی» فقط عنوان منبع است؛ ارز مشخص یا مقدار اسمی ارز از آن استنتاج نمی‌شود. دو ردیف بدهکاران بابت اعتبارات اسنادی پرداخت‌شده و ضمانت‌نامه‌های پرداخت‌شده تا روشن‌شدن ماهیت اقتصادی، عنوان خام خود را حفظ می‌کنند و نگاشت canonical دقیق آن‌ها باز می‌ماند.

**کنترل هم‌پوشانی بین بخش‌ها:** جمع درآمد تسهیلات در ردیف 33 این جدول (H/J/K/L) با خلاصه درآمد تسهیلات در A3:F16 برابر است: H33=440,458,463 با B ردیف درآمد تسهیلات؛ J33=432,843,600 با D؛ K33=100,996,176 با E؛ و L33=533,839,776 با F. بنابراین این دو بخش دو نمایش تفصیلی و خلاصه از یک مفهوم درآمدی‌اند، نه دو درآمد مستقل قابل جمع. داده تفصیلی نوع تسهیلات برای نگهداری جزئیات مبناست و خلاصه برای کنترل/تطبیق حفظ می‌شود.

**کنترل‌های عددی مشاهده‌شده:** D=B+C، G=D+E+F، J=H+I و L=J+K در ردیف‌های ارسالی برقرارند؛ این روابط فقط کنترل سازگاری عددی‌اند و جایگزین مقادیر منبع یا اثبات‌کننده قاعده حسابداری نیستند. علامت منفی F نباید خودکار مثبت شود و رابطه مانده نیز تا تأیید معنای علامت، صرفاً کنترل عددی باقی می‌ماند. واحد این بخش «میلیون ریال» است و به سایر بخش‌ها تعمیم داده نمی‌شود.

**وضعیت پوشش و جمع:** ردیف 33 جمع کنترل است و نباید با ردیف‌های تفصیلی 20 تا 32 دوباره‌شماری شود. خلاصه A11 نیز با جمع درآمد ردیف 33 برابر است. تصمیم درباره ذخیره جداگانه control observation در DB باز است.

**تصمیم کاری BANK-M-014 — 2026-11-10:** شواهد و نگاشت کاندید A17:L33 به استاندارد مادر افزوده شد؛ چهار Metric پایه، Dimension کاندید نوع تسهیلات، قواعد اصلاح/دوره، ردیف‌های مبهم و تطبیق درآمد تفصیلی با خلاصه ثبت شدند. این تصمیم صرفاً مبتنی بر پایلوت سامان است و تأیید نهایی استاندارد بین‌بانکی یا مجوز پیاده‌سازی نیست. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.




### اصلاح توضیح مالک درباره عنوان ستون D در بخش سپرده‌ها — 2026-11-10

**شناسه:** BANK-M-015  
**موضوع:** تصحیح رونویسی/تعبیر لغوی سرستون D در A62:L80  
**توضیح مالک:** عبارت موردنظر از نظر لغوی «سپرده سرمایه‌گذاری دریافتی طی دوره» است؛ عبارت قبلی «سپرده‌های دریافتی طی دوره ـ اصلاح‌شده» رونویسی/تعبیر نادقیقی بوده و احتمالاً عنوان در منبع به‌شکل خلاصه نوشته شده است.  
**اثر تصمیم:** فقط توضیح متنی سرستون اصلاح شد. این توضیح به‌تنهایی نقش عددی D را اثبات نمی‌کند و هیچ‌یک از Metricها یا نقش‌های زمانی ستون‌ها را خودکار تغییر نمی‌دهد. تفسیر عددی D باید بر اساس شواهد مقادیر، روابط با سایر ستون‌ها و در صورت لزوم تأیید workbook انجام شود. سابقه BANK-M-013 حفظ می‌شود و این یادداشت آن را تکمیل می‌کند.  
**دامنه:** رونویسی سرستون بخش وضعیت سپرده‌های بانک سامان؛ بدون تعمیم به بانک‌های دیگر.  
**وضعیت:** توضیح لغوی مالک ثبت شد؛ تعیین نقش عددی D مستقل از این اصلاح باقی است. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.


## 10. تصمیم‌ها و ابهام‌های نیازمند مالک

| ID | موضوع | وضعیت | تصمیم/شاهد موردنیاز |
|---|---|---|---|
| BANK-M-001 | دامنه و Taxonomy خانواده‌های داده مادر | [x] | ساختار اولیه خانواده‌های داده ثبت شد؛ Taxonomy جاری گزارش فعالیت ماهانه طبق تصمیم BANK-M-027 شش‌دسته‌ای است |
| BANK-M-002 | جایگاه سرمایه، کفایت سرمایه و شاخص‌های نظارتی | [ ] | تعیین اهمیت و ارتباط با دو نوع گزارش V1 |
| BANK-M-003 | Metricهای درآمد/هزینه در برابر Dimensionهای محصول | [x] | اصل تفکیک در تصمیم BANK-M-009 ثبت شد؛ فهرست نهایی Metricها همچنان باز است |
| BANK-M-004 | اقلام سود/زیان با ماهیت دوگانه | [ ] | قاعده حفظ ماهیت و علامت بدون استنتاج از sign |
| BANK-M-005 | خلاصه و جمع‌های کنترلی | [~] | تعیین سطح استخراج/ذخیره و کنترل |
| BANK-M-006 | جزئیات چندارزی و نرخ تبدیل | [ ] | تعیین ابعاد ارز، نرخ و تاریخ مرجع |
| BANK-M-007 | حداقل پوشش بین‌بانکی برای تأیید مادر | [ ] | انتخاب بانک دوم و معیار کفایت شواهد |
| BANK-M-008 | داده‌های بدون آرشیو workbook | [x] | محدودیت ممیزی مجدد سلول منبع پذیرفته شده؛ حداقل provenance باید در قرارداد نهایی تعیین شود |
| BANK-M-009 | اصول پایه Metric/Dimension و قابلیت بازبینی تصمیم | [x] | اصول پایه در بخش 6.1.1 ثبت شد؛ هر اصلاح آینده باید به‌صورت تصمیم جدید و با حفظ سابقه ثبت شود |
| BANK-M-010 | معیار انتخاب مقدار اصلاح‌شده | [x] | مقدار دارای عنوان «اصلاح‌شده» معیار اصلی است؛ مقدار اولیه و اصلاح برای ردیابی/کنترل حفظ می‌شوند و با مقدار نهایی دوباره‌شماری نمی‌شوند |
| BANK-M-011 | تبدیل شواهد پایلوت به کاندیدهای استاندارد مادر — درآمد | [~] | پنج عنوان درآمدی A3:F16 سامان به‌عنوان کاندیدهای Metric در بخش 5.1.1 ثبت شدند؛ این‌ها نمونه‌های مشاهده‌شده‌اند، نه فهرست جامع یا نهایی بانک‌ها. هشدار A16 محدودیت پوشش را تصریح می‌کند. تعمیم فقط با شواهد بانک‌های دیگر مجاز است |
| BANK-M-012 | تبدیل شواهد پایلوت به کاندیدهای استاندارد مادر — هزینه | [~] | سه عنوان هزینه‌ای A55:F61 سامان به‌عنوان کاندیدهای Metric در بخش 5.2.1 ثبت شدند؛ هشدار پایانی جدول ناقص‌بودن پوشش هزینه‌های عملیاتی را تصریح می‌کند. هزینه‌های مالی و هزینه سود سپرده باید با بخش‌های دیگر گزارش تطبیق داده شوند تا دوباره‌شماری رخ ندهد. این موارد کاندیدهای پایلوت‌اند، نه فهرست جامع بانک‌ها. |
| BANK-M-013 | Metricها و Dimensionهای سپرده مشتریان و تطبیق هزینه سود سپرده | [~] | شواهد A62:L80 برای مانده سپرده مشتریان، دریافت و تسویه سپرده و هزینه سود سپرده ثبت شد. هزینه سود سپرده با A55:F61 تطبیق عددی کامل دارد و نباید دوباره‌شماری شود. D بر اساس روابط عددی و تأیید مالک، مانده ابتدای دوره اصلاح‌شده تفسیر می‌شود؛ توضیح لغوی سرستون در BANK-M-015 اصلاح شد. تعمیم Metricها و ابعاد به سایر بانک‌ها نیازمند نمونه‌های بیشتر است. |
| BANK-M-014 | شواهد تسهیلات A17:L33 در استاندارد مادر | [~] | چهار Metric کاندید، Dimension نوع تسهیلات، قواعد اصلاح/دوره و تطبیق درآمد تفصیلی با خلاصه A3:F16 ثبت شد؛ ردیف‌های مبهم و قاعده علامت وصولی بازند. |
| BANK-M-015 | تصحیح توضیح لغوی سرستون D سپرده‌ها | [x] | مالک عنوان موردنظر را «سپرده سرمایه‌گذاری دریافتی طی دوره» توضیح داد؛ متن رونویسی اصلاح شد، بدون اینکه نقش عددی ستون صرفاً از عنوان استنتاج شود. |
| BANK-M-016 | شواهد مانده‌های سرمایه‌گذاری A34:F54 | [~] | کاندیدهای Metric/Dimension سپرده‌گذاری بانکی، اوراق بدهی، سهام و ذخیره کاهش ارزش ثبت شدند؛ تغییر خالص E، محدودیت ارز و جمع‌های کنترلی بازبینی بین‌بانکی می‌خواهند. |
| BANK-M-017 | شواهد مقایسه‌ای نمونه دوم — بانک ملت | [~] | خانواده‌های درآمد، هزینه، تسهیلات، سپرده مشتری، مانده‌های سرمایه‌گذاری، سود/زیان غیرعملیاتی و وضعیت باز ارزی در دو نمونه مشاهده شدند؛ اعضای Dimension ارز متفاوت‌اند. دو ردیف FX بی‌برچسب، نقش D سپرده‌ها و علامت ذخیره کاهش ارزش بازند؛ این تصمیم صرفاً ثبت شواهد بین‌بانکی است، نه تصویب نهایی Metric/Dimension یا مجوز پیاده‌سازی. |
| BANK-M-018 | تفسیر سرستون B98 وضعیت باز ارزی بانک ملت | [x] | مالک تأیید کرد عنوان کامل «معادل ریالی مبلغ ارزی» است و در منبع خلاصه‌نویسی شده؛ پس B:F معادل ریالی با واحد میلیون ریال‌اند و نباید دوباره در نرخ H ضرب شوند. |
| BANK-M-019 | نادیده‌گرفتن ردیف‌های دارای سلول خالی در ستون اول | [x] | در محدوده داده‌ای هر جدول، خالی‌بودن سلول ستون اول به معنی نادیده‌گرفتن کل ردیف است؛ مقادیر سایر ستون‌ها استخراج نمی‌شوند. این قاعده برای ردیف‌های داده‌ای عمومی است و ردیف‌های A113:A114 ملت را نیز از دامنه داده خارج می‌کند. |
| BANK-M-020 | ثبت شواهد نمونه سوم و اعتبارسنجی بین‌بانکی سه‌نمونه‌ای | [~] | پنج خانواده درآمدی، سه خانواده هزینه‌ای، خانواده‌های تسهیلات/سپرده مشتری و مانده‌های سرمایه‌گذاری در سه Workbook مشاهده شده‌اند؛ این افزایش شواهد به معنی تصویب Metric/Dimension یا قرارداد نیست. هویت نمونه سوم طبق BANK-M-021 بانک صادرات است؛ دوره، ستون‌بندی و قید A91 درباره اصلاح/تغییر طبقه‌بندی Flowها با نمونه‌های ۱۴۰۵ تفاوت دارند. ابهام D64 و نبود FX/non-op در این نمونه باز می‌ماند. |
| BANK-M-021 | هویت شرکت در ورود Workbook | [x] | بسیاری از Workbookها نام شرکت را در محتوای خود ندارند؛ هویت شرکت باید هنگام ورود توسط کاربر تعیین و تأیید شود. نام فایل/شیت/قالب مبنای حدس نیست. مسئولیت صحت انتخاب در V1 با کاربر است؛ تشخیص خودکار احتمالی آینده فقط پیشنهاد می‌دهد و جای تأیید را نمی‌گیرد. |
| BANK-M-022 | دفتر یکپارچه Metric/Dimension کاندید سه بانک | [~] | ۱۸ Metric کاندید و ۷ Dimension کاندید با شواهد سامان، ملت و صادرات یکجا ثبت شدند؛ aliasهای نام‌گذاری و ابهام‌های دوره/واحد/sign/اصلاح/خلاصه-تفصیل مستند شدند. این ثبت Gate C تا F را نمی‌بندد. |
| BANK-M-023 | معماری دو‌لایه مادر و استاندارد اختصاصی شرکت | [~] | اصل تفکیک استاندارد مادر از نگاشت اختصاصی شرکت معتبر است؛ برداشت «فهرست Headerهای canonical به‌عنوان محور طبقه‌بندی» اصلاح شد. Taxonomy جاری گزارش فعالیت ماهانه طبق BANK-M-027 شش دستهٔ اصلی دارد. |
| BANK-M-025 | پرسش اجباری در ابهام و دیکشنری تجمعی کلیدواژه‌ها | [x] | اگر دیکشنری و شواهد برای تعیین یکتای ماهیت کافی نباشند، باید از کاربر سؤال شود؛ پس از تأیید، کلیدواژه/عبارت جدید به دیکشنری بخش 5.6 افزوده می‌شود. هیچ مورد مبهمی با حدس یا به‌صورت باز به مرحله بعد نمی‌رود. |
| BANK-M-026 | واحد طبقه‌بندی در استاندارد اختصاصی بانک = Header | [x] | اصل Headerمحور و حفظ نام منبع معتبر است؛ تعداد دسته‌های مادر برای گزارش فعالیت ماهانه طبق تصمیم جدید BANK-M-027 شش مورد است و هر Header به یکی از آن‌ها نگاشت می‌شود. |
| BANK-M-027 | اصلاح Taxonomy ماهانه از پنج برچسب/سه گروه به شش دستهٔ مستقل | [x] | مالک تأیید کرد برای گزارش فعالیت ماهانه شش دستهٔ هم‌سطح به‌کار رود: درآمدهای عملیاتی، درآمدهای غیرعملیاتی، هزینه‌های عملیاتی، هزینه‌های غیرعملیاتی، مانده‌ها و وضعیت‌ها، مقادیر و حجم عملیات. دامنه فقط گزارش یک‌ماهه است؛ گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه استاندارد جداگانه دارند. |

## 11. گزارش پیشرفت

| خروجی | وضعیت | مرجع |
|---|---|---|
| ایجاد چک‌لیست استاندارد مادر بانک | [x] | همین سند |
| ثبت اصول و تصمیم‌های معماری مبنا | [x] | بخش 3 |
| Taxonomy ماهیت داده‌های گزارش فعالیت ماهانه | [x] | بخش 5؛ شش دستهٔ اصلی مستقل، انتساب بر مبنای ماهیت، و غیرالزام‌آور بودن عنوان‌ها/مثال‌های منبع |
| اصول پایه تفکیک Metric و Dimension | [x] | بخش 6.1.1؛ جزئیات قرارداد باز است |
| طراحی نهایی Metric و Dimension | [ ] | بخش 6 |
| قرارداد زمانی، واحد و مقدار بانکی | [ ] | بخش 6.3 |
| قرارداد خلاصه/تفصیل/اصلاح | [ ] | بخش 7 |
| نگاشت اولیه درآمدهای عملیاتی سامان به خانواده مادر | [x] | بخش 5.1.1؛ پنج کاندید بر اساس A3:F16، با محدودیت صریح A16 |
| نگاشت اولیه هزینه‌های عملیاتی سامان به خانواده مادر | [x] | بخش 5.2.1؛ سه کاندید بر اساس A55:F61، با محدودیت صریح یادداشت پایانی و هم‌پوشانی با بخش‌های دیگر |
| نگاشت اولیه وضعیت سپرده‌های مشتریان به خانواده‌های مادر | [~] | بخش 5.2.2؛ چهار Metric و دو Dimension کاندید ثبت شدند؛ تفسیر سرستون D نیازمند تطبیق با workbook اصلی است |
| نگاشت اولیه مانده‌های سرمایه‌گذاری سامان به خانواده مادر | [~] | بخش 5.3.1.1؛ کاندیدهای A34:F54 ثبت شدند؛ تعمیم و قرارداد نهایی تغییر خالص E باز است |
| نگاشت کامل بانک سامان | [~] | بخش 8.1؛ چند بخش اصلی بررسی اولیه شده‌اند، اما فهرست جامع Metric/Dimension، کنترل مستقیم کل workbook و تأیید نهایی باقی است |
| بررسی و مقایسه اولیه نمونه دوم (بانک ملت) | [~] | بخش 8.2.1 و گزارش `dbReports/BANK_webmellat_MONTHLY_STANDARD_WORKING.md`؛ خانواده‌های مشترک ثبت شدند، ابهام‌های مهم بازند |
| بررسی و مقایسه اولیه نمونه سوم (بانک صادرات، `websader.xlsx`) | [x] | بخش‌های 8.2.2–8.2.3 و گزارش `dbReports/BANK_websader_MONTHLY_STANDARD_WORKING.md`؛ هویت بانک با تأیید مالک بسته شده و شواهد مقایسه‌ای سه‌نمونه‌ای ثبت شده‌اند؛ قراردادهای زمانی/Flow همچنان بازند |
| دفتر یکپارچه کاندید Metric/Dimension سه بانک | [~] | بخش 8.2.4؛ ۱۸ Metric و ۷ Dimension کاندید، همراه aliasها و ابهام‌ها؛ هنوز مصوبه نهایی نیست |
| معماری Taxonomy شش‌دسته‌ای گزارش ماهانه + استاندارد اختصاصی بانک مبتنی بر Header | [x] | بخش‌های 1 و 3.2.1؛ شش Label در مادر، شناسایی Headerهای واقعی هر بانک و تخصیص یک Label به هر Header در استاندارد اختصاصی، با حفظ نام منبع و چرخه اثرسنجی/Sync نسخه‌ها |
| اعتبارسنجی کامل بین‌بانکی | [ ] | Gate F؛ پس از رفع ابهام‌های واحد/دوره/sign و بررسی کفایت نمونه‌ها |
| تأیید نهایی مالک | [ ] | Gate G |
| کد/schema/migration/DB تغییر کرد | [ ] | هیچ تغییری مجاز یا انجام نشده است |

## 12. تاریخچه

- **2026-11-09:** چک‌لیست کاری استاندارد مادر بانک ایجاد شد. دامنه، اصول معماری، مسیر طراحی Metric/Dimension، قواعد کنترل و دروازه‌های تأیید ثبت شدند. Taxonomy اولیه در بخش 5 ثبت شد. تفسیر دقیق و برچسب‌محور آن بعداً با تصمیم BANK-M-024 اصلاح و شفاف شد. Gate B طبق تعریف فعلی تکمیل است. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-09 — BANK-M-009:** با توجه به واگذاری تصمیم‌های فنی از سوی مالک، اصول پایه تفکیک Metric از Dimension، مستقل‌بودن شناسه Metric از برچسب منبع، تلقی دوره/تاریخ/واحد/وضعیت اصلاح به‌عنوان مشخصات مقدار، و حفظ عنوان خام منبع ثبت شد. این تصمیم‌ها مبنای ادامه طراحی هستند، نه تأیید نهایی فهرست Metricها یا schema. تصمیم‌ها قابل بازبینی‌اند؛ اصلاح باید با ثبت تصمیم جدید و ارجاع به این شناسه انجام شود. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-09 — BANK-M-010:** با تأیید مالک، در هر ساختار منبعی که مقدار اولیه، اصلاح و مقدار «اصلاح‌شده» را جداگانه نشان می‌دهد، مقدار اصلاح‌شده معیار اصلی canonical برای استخراج و استفاده است. مقدار اولیه و اصلاح به‌عنوان شواهد/اجزای مرتبط برای ردیابی و کنترل حفظ می‌شوند، اما با مقدار اصلاح‌شده دوباره‌شماری یا به‌عنوان مقدار اقتصادی مستقل تحلیل نمی‌شوند. برابر بودن مقدار اصلاح‌شده با مقدار اولیه معتبر است و نباید موجب کنارگذاشتن مقدار اصلاح‌شده شود. این قاعده با شواهد و تصمیم جدید قابل بازبینی است؛ تغییر آینده باید با تصمیم جدید ثبت شود. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-10 — BANK-M-011:** شواهد جدول درآمدهای عملیاتی A3:F16 سامان به استاندارد مادر منتقل شد. پنج Metric کاندید (درآمد تسهیلات، سپرده‌گذاری، اوراق بدهی، سرمایه‌گذاری‌ها و کارمزد) ثبت شدند. این موارد صرفاً کاندیدهای مبتنی بر پایلوت‌اند؛ یادداشت A16 ناقص‌بودن پوشش جدول را تصریح می‌کند. ستون D مقدار تجمعی اصلاح‌شده ابتدای ماه، E مقدار ماهانه و F تجمعی پایان ماه است. مقدار منفی درآمد سرمایه‌گذاری بدون شاهد به هزینه تبدیل نمی‌شود. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-09 (تکمیل بررسی اولیه گزارش ماهانه سامان):** تحلیل بخش‌های A81:F87، A88:F95، A96:H113 و A114:A118 بر اساس داده‌های رونویسی‌شده توسط مالک به پرونده پایلوت اضافه شد. تطبیق عددی A59 با A87، نقش جمع A95، تفسیر ریالی B:F و نرخ H، و یادداشت اسناد تعدیلی ثبت می‌شوند؛ این شواهد هنوز جایگزین کنترل مستقل workbook و تأیید نهایی استاندارد نیستند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-10 — BANK-M-012:** شواهد جدول هزینه‌های عملیاتی A55:F61 سامان به استاندارد مادر منتقل شد. سه Metric کاندید شامل هزینه سود سپرده‌ها، هزینه‌های مالی و هزینه کارمزد ثبت شدند. یادداشت پایانی منبع ناقص‌بودن پوشش هزینه‌های عملیاتی را تصریح می‌کند. ستون D مقدار تجمعی اصلاح‌شده ابتدای ماه، E مقدار ماهانه و F مقدار تجمعی پایان ماه است. هم‌پوشانی «هزینه‌های مالی» با A81:F87/A59/A87 و لزوم تطبیق هزینه سود سپرده با بخش سپرده‌ها برای جلوگیری از دوباره‌شماری ثبت شد. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-10 — BANK-M-014 تا BANK-M-016:** شواهد بخش تسهیلات A17:L33، تصحیح توضیح لغوی سرستون D سپرده‌ها، و شواهد مانده‌های سرمایه‌گذاری A34:F54 در استاندارد مادر ثبت/یکپارچه شدند. این موارد بر پایه پایلوت سامان‌اند؛ Metricها و Dimensionها هنوز کاندیدند و تأیید بین‌بانکی/نهایی نشده‌اند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-10 — BANK-M-013:** شواهد جدول وضعیت سپرده‌های سامان A62:L80 به استاندارد مادر منتقل شد. Metricهای کاندید مانده سپرده مشتریان، دریافت سپرده، تسویه سپرده و هزینه سود سپرده و Dimensionهای کاندید نوع محصول سپرده و طبقه ارز ثبت شدند. هزینه سود سپرده این جدول با ردیف هزینه سود سپرده A55:F61 تطبیق دارد و دو ظهور باید به‌عنوان یک مفهوم اقتصادی با نقش‌های تفصیلی/خلاصه مدیریت شوند، نه دو هزینه مستقل. D با توجه به تأیید قبلی مالک و روابط عددی به‌عنوان مانده ابتدای دوره اصلاح‌شده تفسیر شد، اما رونویسی اولیه سرستون D به‌صورت «سپرده‌های دریافتی طی دوره ـ اصلاح‌شده» نادقیق بود. مالک توضیح داد که عنوان از نظر لغوی باید «سپرده سرمایه‌گذاری دریافتی طی دوره» باشد و احتمالاً در منبع برای اختصار، واژه‌ها جابه‌جا/حذف شده‌اند. این اصلاح، ابهام متن عنوان را برطرف می‌کند اما به‌تنهایی نقش عددی D را تعیین نمی‌کند؛ نقش آن باید با شواهد مقادیر و روابط ستون‌ها مشخص شود. تفسیر D به‌عنوان مانده ابتدای دوره اصلاح‌شده فقط در صورت پشتیبانی شواهد مستقل معتبر است و نباید از عبارت اصلاح‌شده استنتاج شود. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.


- **2026-11-10 — BANK-M-017:** گزارش تحلیلی نمونه ماهانه بانک ملت در `dbReports/BANK_webmellat_MONTHLY_STANDARD_WORKING.md` بررسی و شواهد آن در بخش 8.2.1 استاندارد مادر ثبت شد. خانواده‌های اصلی درآمد، هزینه، تسهیلات، سپرده مشتری، مانده‌های سرمایه‌گذاری، سود/زیان غیرعملیاتی و وضعیت باز ارزی در هر دو نمونه سامان و ملت مشاهده شدند؛ تفاوت اعضای Dimension ارز، دو ردیف FX بی‌برچسب، ابهام واحد FX ملت، اختلاف نرخ دلار، عنوان/نقش ستون D سپرده‌ها و علامت ذخیره کاهش ارزش نیز ثبت شدند. این تصمیم صرفاً شواهد مشترک/متفاوت دو نمونه را ثبت می‌کند؛ Metric/Dimension یا قرارداد اجرایی را نهایی نمی‌کند و Gate F را نمی‌بندد. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-10 — BANK-M-018:** مالک توضیح داد سرستون B98 جدول خالص وضعیت باز ارزی ملت باید «معادل ریالی مبلغ ارزی» خوانده شود و عبارت فایل خلاصه‌نویسی شده است. در نتیجه مقادیر B:F معادل ریالی با واحد میلیون ریال‌اند (با توجه به A97) و نرخ H برای تبدیل دوباره این مقادیر به کار نمی‌رود. ابهام واحد این جدول برای نمونه ملت رفع شد؛ این تصمیم مختص تفسیر نمونه ملت است و به‌تنهایی قرارداد عمومی همه بانک‌ها را تصویب نمی‌کند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-10 — BANK-M-019:** مالک مقرر کرد هر ردیف داده‌ای که سلول ستون اول آن خالی است، به‌طور کامل نادیده گرفته شود؛ حتی اگر ستون‌های دیگر آن ردیف مقدار داشته باشند. این قاعده در محدوده داده‌ای جدول‌ها اعمال می‌شود و شامل ردیف‌های A113:A114 نمونه ملت است؛ بنابراین این دو ردیف نه استخراج می‌شوند و نه نیازمند تعیین هویت ارز هستند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-10 — BANK-M-020:** شواهد نمونه سوم `excel/websader.xlsx` در گزارش `dbReports/BANK_websader_MONTHLY_STANDARD_WORKING.md` ثبت و به بخش 8.2.2 استاندارد مادر منتقل شد. پنج خانواده درآمدی، سه خانواده هزینه‌ای، تسهیلات، سپرده مشتری و مانده‌های سرمایه‌گذاری در هر سه نمونه مشاهده شده‌اند؛ دوره گزارش سوم ۱۴۰۲/۰۱/۳۱ است و ساختار زمانی/اصلاح آن با دو نمونه ۱۴۰۵ تفاوت دارد. یادداشت A91 درباره اصلاح/تغییر طبقه‌بندی بعضی Flowها و A93 درباره شمول کارمزد وام قرض‌الحسنه در درآمد کارمزد ثبت شدند. هویت بانک در زمان این تصمیم هنوز از Workbook احراز نشده بود؛ ابهام D64 و قرارداد Flowها باز ماندند. این تصمیم صرفاً افزایش شواهد بود و Gate C/D/E/F یا تصویب نهایی را نمی‌بست. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-10 — BANK-M-021:** مالک تأیید کرد فایل `excel/websader.xlsx` متعلق به بانک صادرات است. این تأیید، ابهام هویت نمونه سوم را بست؛ نام فایل یا محتوای Workbook مبنای استنتاج هویت نیست. قاعده عمومی نیز ثبت شد که هویت شرکت هنگام ورود فایل باید توسط کاربر تعیین و تأیید شود. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-10 — BANK-M-021:** مالک تأیید کرد فایل `excel/websader.xlsx` متعلق به بانک صادرات است؛ هویت از Workbook قابل استخراج نبود و تأیید مالک منبع تعیین هویت شد. قاعده عمومی ثبت شد که هویت شرکت هنگام ورود فایل باید توسط کاربر انتخاب و تأیید شود؛ نام فایل، شیت یا شباهت قالب نباید مبنای حدس باشد. مسئولیت صحت انتخاب در V1 با کاربر است و هر تشخیص خودکار احتمالی در آینده فقط پیشنهاد کمکی خواهد بود. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-10 — BANK-M-022:** دفتر یکپارچه ۱۸ Metric کاندید و ۷ Dimension کاندید با شواهد سه نمونه ماهانه سامان، ملت و صادرات افزوده شد. نام‌گذاری‌های متعارض به‌صورت alias/نامزد canonical موقت ثبت شدند؛ تفاوت دوره و اصلاحات، A91/A93 صادرات، ابهام D64، sign جریان‌ها، نقش summary/detail و تفاوت پوشش FX/non-operating صریحاً باز نگه داشته شدند. این ثبت، تأیید نهایی Gate C تا F نیست و هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-10 — BANK-M-023 (نسخه اولیه معماری دو‌لایه):** اصل وجود استاندارد مادر مشترک و نگاشت اختصاصی هر شرکت، وابستگی نسخه‌ای و ضرورت Sync همچنان معتبر است. برداشت اولیه از استاندارد مادر به‌صورت فهرست Headerهای canonical به‌عنوان محور طبقه‌بندی، طبق تصمیم اصلاحی BANK-M-024 کنار گذاشته شد؛ محور اصلی استاندارد مادر پنج برچسب ماهیت داده است. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-10 — BANK-M-024 (اصلاح و شفاف‌سازی تصمیم Taxonomy):** مالک تأکید کرد هدف استاندارد مادر، طبقه‌بندی ماهیت داده‌های پراکنده گزارش‌های مالی است، نه استانداردسازی عنوان یا ساخت Header جداگانه برای هر قلم. بنابراین هر داده استخراج‌شده باید بر اساس ماهیت اقتصادی/اطلاعاتی خود به یکی از پنج برچسب اصلی «درآمدهای عملیاتی»، «درآمدهای غیرعملیاتی»، «هزینه‌های عملیاتی»، «هزینه‌های غیرعملیاتی» یا «سایر اقلام عملیاتی و اطلاعاتی» منتسب شود. گروه پنجم دو زیرگروه «مانده‌ها و وضعیت‌ها» و «مقادیر و حجم عملیات» دارد. تعداد و نام عنوان‌های خام گزارش‌ها در تعداد برچسب‌های مادر اثری ندارد؛ چندین عنوان/قلم می‌توانند یک برچسب واحد بگیرند. عنوان خام فقط برای شناسایی، استخراج و ردیابی در نگاشت اختصاصی شرکت حفظ می‌شود. اگر ماهیت یک قلم روشن نباشد، انتساب آن باز می‌ماند و نباید از روی عنوان حدس زده شود. این تصمیم برداشت قبلی از Headerهای canonical به‌عنوان محور طبقه‌بندی را اصلاح می‌کند؛ طراحی Metric/Dimension می‌تواند برای توصیف تکمیلی ادامه یابد اما پیش‌نیاز برچسب‌گذاری نیست. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-10 — BANK-M-025:** مالک تعیین کرد هیچ داده‌ای با ماهیت نامشخص نباید باز یا بلاتکلیف باقی بماند. هرگاه دیکشنری کلیدواژه‌ها و شواهد گزارش برای انتساب یکتای ماهیت کافی نباشد، فرایند همان قلم متوقف و ماهیت آن مستقیماً از کاربر پرسیده می‌شود. پس از پاسخ، برچسب تأییدشده اعمال و کلیدواژه/عبارت جدید و aliasهای تأییدشده به دیکشنری تجمعی استاندارد مادر در بخش 5.6 افزوده می‌شوند. تطبیق لفظی به‌تنهایی کافی نیست و کلیدواژه جدید بدون تأیید کاربر به برچسبی منتسب نمی‌شود. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-10 — BANK-M-026:** مالک تصریح کرد استاندارد اختصاصی هر بانک ساده و Headerمحور است: Headerهای واقعی گزارش‌های آن بانک شناسایی می‌شوند، نام اصلی هر Header بدون تغییر حفظ می‌شود و دقیقاً یک Label از پنج دسته اصلی استاندارد مادر به هر Header اختصاص می‌یابد. بنابراین در استاندارد اختصاصی، واحد طبقه‌بندی خود Header است؛ نه طبقه‌بندی جداگانه هر مقدار استخراج‌شده. اگر ماهیت Header روشن نباشد، باید از کاربر سؤال شود؛ پس از تأیید، Label به Header اختصاص و کلیدواژه/عبارت جدید به دیکشنری تجمعی اضافه می‌شود. این تصمیم از نظر تعداد/نام دسته‌ها با BANK-M-027 اصلاح شد؛ اصل Headerمحور و حفظ نام منبع معتبر باقی می‌ماند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.
- **2026-11-11 — BANK-M-027:** مالک چارچوب گزارش فعالیت ماهانه را از سه گروه اصلی به شش دستهٔ اصلی و هم‌سطح اصلاح کرد: درآمدهای عملیاتی، درآمدهای غیرعملیاتی، هزینه‌های عملیاتی، هزینه‌های غیرعملیاتی، مانده‌ها و وضعیت‌ها، و مقادیر و حجم عملیات. دو دستهٔ آخر دیگر زیرمجموعهٔ «سایر اقلام عملیاتی و اطلاعاتی» نیستند. این تصمیم فقط برای گزارش‌های یک‌ماهه است؛ استاندارد گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه مستقل می‌ماند. این اصلاح، Taxonomy پنج‌برچسبی قبلی BANK-M-024 را برای گزارش فعالیت ماهانه supersede می‌کند؛ اصل نگاشت Header واقعی هر بانک به یک دستهٔ مادر و حفظ نام منبع معتبر باقی می‌ماند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.



---

### Absorbed: BANK_MONTHLY_SAMAN_DATA_INVENTORY_DRAFT.md

# نقشه اقلام اطلاعاتی گزارش فعالیت ماهانه بانک سامان — پیش‌نویس

**وضعیت:** پیش‌نویس بررسی نمونه؛ فاقد تأیید مالک محصول و فاقد اعتبار به‌عنوان استاندارد اجرایی نهایی.  
**مبنای بررسی:** `excel/saman.xlsx` و گزارش بررسی آن `DB-STD-002_BANK_MONTHLY_SAMPLE_REVIEW_2.md`.  
**دامنه این سند:** موجودی اقلام و ابهام‌های گزارش ماهانه نمونه بانک سامان؛ به‌روزرسانی حاضر مستندسازی است و هیچ Excel، کد، دیتابیس یا schema را تغییر نمی‌دهد.

## مشخصات نمونه و محدودیت‌ها

| ویژگی | مشاهده مستقیم |
|---|---|
| عنوان گزارش | سلول A3: «گزارش فعالیت ماهانه» |
| Sheet و محدوده | یک Sheet قابل مشاهده به نام `Recovered_Sheet1`؛ محدوده استفاده‌شده A1:L119 |
| دوره آشکار | در سرستون‌های متعدد، ماه منتهی به ۱۴۰۵/۰۷/۳۰ و دوره تجمعی تا همان تاریخ آمده است. تاریخ انتشار در فایل مشخص نیست. |
| واحد اعلام‌شده | در A9، A18، A35، A43، A49، A56، A63، A82، A89 و A97: «کلیه مبالغ به میلیون ریال است». |
| هشدار خود گزارش | A16 اعلام می‌کند فهرست درآمد عملیاتی کامل نیست؛ A61 نیز می‌گوید فهرست هزینه عملیاتی کامل نیست. |
| هویت ناشر | نام بانک/شخص حقوقی در سلول‌های مشاهده‌شده نیامده است؛ نام فایل به تنهایی هویت را ثابت نمی‌کند. |
| حدود تعمیم | این یک نمونه است. نبودن یک قلم در این Workbook، صفر بودن یا نبودن آن در گزارش‌های دیگر را ثابت نمی‌کند. |

در جدول زیر «ماهیت» و «دسته پیشنهادی» جدا هستند. دسته‌های طبقه‌بندی‌شده فقط از چارچوب شش‌دسته‌ای گزارش فعالیت ماهانه استفاده می‌کنند: درآمدهای عملیاتی، درآمدهای غیرعملیاتی، هزینه‌های عملیاتی، هزینه‌های غیرعملیاتی، «مانده‌ها و وضعیت‌ها» و «مقادیر و حجم عملیات». اگر تعیین دسته یا ماهیت از شواهد فایل ممکن نباشد، «نامشخص/نیازمند تأیید» نوشته می‌شود. این taxonomy فقط برای گزارش فعالیت ماهانه/یک‌ماهه معتبر است و به گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه تعمیم داده نمی‌شود. این سند صرفاً موجودی پیش‌نویس است؛ زیرمجموعه‌های چهار دستهٔ درآمد و هزینه هنوز نهایی یا تصویب نشده‌اند و دسته‌های پیشنهادی در این جدول به معنی تصویب آن زیرمجموعه‌ها نیستند. عنوان‌ها مطابق متن سلول‌اند و فاصله انتهایی سلول برای خوانایی حذف شده است.

**راهنمای بازه‌های دوره‌ای:** در جدول A8:F16، ستون‌های B/C/D/E/F به‌ترتیب YTD تا ۱۴۰۵/۰۶/۳۱، اصلاحات، YTD اصلاح‌شده، یک‌ماه منتهی به ۱۴۰۵/۰۷/۳۰، و تجمعی تا ۱۴۰۵/۰۷/۳۰ هستند. برای A17:L33، بازه‌های مانده/عملیات B:G و درآمد H:L در خود جدول توضیح داده شده‌اند. در A55:F61 و A81:F87 الگوی B:F هزینه YTD پیشین، اصلاح، YTD اصلاح‌شده، ماه جاری و تجمعی جاری است. در A88:F95 نیز B:F الگوی سود/زیان با همان توالی دوره‌ای را دارد. در A96:H113، B:F معادل ریالی وضعیت ارزی (میلیون ریال)، G تاریخ نرخ و H نرخ هر واحد ارز به ریال است. «نامشخص» برای دوره یعنی سرستون، دوره‌ای را روشن نمی‌کند یا سرستون/چیدمان با داده ناسازگاری دارد.

## جدول کامل اقلام ردیفی قابل مشاهده

در این فهرست ۶۶ عنوان ردیفیِ دارای داده/موضوع اقتصادی آمده است؛ ردیف‌های «جمع»، سرستون‌ها، یادداشت‌های متنی و مشخصه‌های نرخ جداگانه پس از جدول شرح داده شده‌اند تا با قلم اقتصادی دوباره‌شماری نشوند.

| # | عنوان دقیق فارسی (سلول) | بخش / محدوده داده | ماهیت و دسته در چارچوب | نوع مقدار؛ واحد | دوره زمانی مقدار | هم‌پوشانی، ابهام و نظر لازم |
|---:|---|---|---|---|---|---|
| 1 | `درآمد تسهیلات اعطایی` (A11) | درآمدهای عملیاتی محقق شده؛ B:F | درآمدهای عملیاتی | مبلغ؛ میلیون ریال | YTD پیشین، اصلاح، YTD اصلاح‌شده، ماه جاری، YTD جاری | خلاصه با درآمد تسهیلات H:L در A20:A32 و جمع A33 هم‌پوشان است؛ سطح ثبت/عرضه را مالک تعیین کند. |
| 2 | `درآمد سپرده گذاری` (A12) | درآمدهای عملیاتی محقق شده؛ B:F | درآمدهای عملیاتی | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف 10 | با مانده سپرده‌گذاری بانک نزد بانک‌ها در A37:A40 یکی نیست؛ تفکیک درآمد از مانده حفظ شود. |
| 3 | `درآمد اوراق بدهی` (A13) | درآمدهای عملیاتی محقق شده؛ B:F | درآمدهای عملیاتی | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف 10 | با مانده اوراق A45:A46 متفاوت است. |
| 4 | `درآمد سرمایه گذاری ها` (A14) | درآمدهای عملیاتی محقق شده؛ B:F | گزارش آن را ذیل درآمد عملیاتی قرار می‌دهد؛ جهت عدد نامشخص | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف 10 | مقدار E14 منفی است؛ علامت به تنهایی ماهیت هزینه/درآمد را تعیین نمی‌کند. قاعده علامت و نگاشت را مالک مشخص کند. |
| 5 | `درامد کارمزد` (A15) | درآمدهای عملیاتی محقق شده؛ B:F | درآمدهای عملیاتی | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف 10 | عنوان عین فایل است؛ خدمت یا کانال کارمزد تفکیک نشده است. |
| 6 | `فروش اقساطي` (A20) | وضعیت تسهیلات اعطایی؛ B:G مانده/جریان، H:L درآمد | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد در ستون‌های جدا | مبلغ؛ میلیون ریال | B:D مانده آغاز و اصلاح؛ E:F اعطا/وصول طی دوره؛ G پایان دوره؛ H:J درآمد YTD/اصلاح؛ K ماه؛ L YTD جاری | طبقه محصول است. جمع با A11 و جمع ریز A33 هم‌پوشان می‌شود؛ مانده، گردش و درآمد را جدا نگه دارید. |
| 7 | `جعاله` (A21) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان؛ هر ستون ماهیت مستقل خود را دارد. |
| 8 | `مرابحه` (A22) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان؛ طبقه محصول، قلم افزوده نیست. |
| 9 | `اجاره به شرط تمليک` (A23) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان. |
| 10 | `سلف` (A24) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان؛ مقدار صفر در برخی خانه‌ها به معنای حذف قلم نیست. |
| 11 | `مضاربه` (A25) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان. |
| 12 | `مشارکت مدني` (A26) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان. |
| 13 | `خريد دين` (A27) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان. |
| 14 | `بدهکاران بابت اعتبارات اسنادي پرداخت شده` (A28) | وضعیت تسهیلات اعطایی؛ B:G و H:L | مانده/گردش در ستون‌های وضعیت؛ ماهیت اقتصادی رقم‌های درآمدی H:L نامشخص | مبلغ؛ میلیون ریال | مانده و عملیات طبق B:G؛ درآمدِ سرستون H:L از YTD تا ماه و YTD جاری | عنوان به تنهایی روشن نمی‌کند درآمد، کارمزد، بازیافت طلب یا طبقه دیگری است. نظر مالک درباره ماهیت و دسته لازم است. |
| 15 | `بدهکاران بابت ضمانت نامه هاي پرداخت شده` (A29) | وضعیت تسهیلات اعطایی؛ B:G و H:L | مانده/گردش در ستون‌های وضعیت؛ ماهیت اقتصادی رقم‌های درآمدی H:L نامشخص | مبلغ؛ میلیون ریال | مانده و عملیات طبق B:G؛ درآمدِ سرستون H:L از YTD تا ماه و YTD جاری | مشابه A28؛ عنوان و جایگاه جدولی به تنهایی طبقه قطعی نمی‌دهد. به‌عنوان مانده تعهد تضمین‌نشده نیز تفسیر نشود. |
| 16 | `تسهيلات ارزي` (A30) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | ارز ویژگی تسهیلات است؛ درآمد تسهیلات ارزی با درآمد عملیات ارزی یکسان نیست. |
| 17 | `تسهيلات قرض الحسنه` (A31) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | با خلاصه A11 و جمع A33 هم‌پوشان؛ خانه‌های صفر، قلم را ناموجود نمی‌کند. |
| 18 | `ساير تسهيلات` (A32) | وضعیت تسهیلات اعطایی؛ B:G و H:L | موضوع تسهیلات؛ مانده/وضعیت، حجم عملیات و درآمد | مبلغ؛ میلیون ریال | همان الگوی A20 | محتوای طبقه «سایر» روشن نیست؛ با خلاصه A11 و جمع A33 هم‌پوشان. |
| 19 | `هزینه سود سپرده ها` (A58) | هزینه‌های مرتبط با عملیات؛ B:F | هزینه‌های عملیاتی طبق عنوان بخش | مبلغ؛ میلیون ریال | YTD پیشین، اصلاح، YTD اصلاح‌شده، ماه جاری، YTD جاری | خلاصه هزینه سود با تفصیل هزینه سپرده در H:L ردیف‌های A65:A79 و جمع A80 هم‌پوشان است. |
| 20 | `هزینه های مالی` (A59) | هزینه‌های مرتبط با عملیات؛ B:F | هزینه مالی؛ عملیاتی/غیرعملیاتی هنوز نامشخص | مبلغ؛ میلیون ریال | YTD پیشین، اصلاح، YTD اصلاح‌شده، ماه جاری، YTD جاری | هر پنج ستون B:F با جمع A87 دقیقاً برابر است؛ A59 خلاصه A84:A86 است و نباید با جزئیات دوباره‌شماری شود. |
| 21 | `هزینه کارمزد` (A60) | هزینه‌های مرتبط با عملیات؛ B:F | هزینه‌های عملیاتی طبق عنوان بخش | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف 57 | دسته یا نوع خدمت کارمزدی تفکیک نشده؛ A61 صریحاً می‌گوید جدول کامل نیست. |
| 22 | `سپرده هاي قرض الحسنه جاري ريالي` (A65) | وضعیت سپرده‌ها؛ B:G مانده/گردش، H:L هزینه سود | مانده سپرده مشتری و عملیات سپرده؛ هزینه سود در ستون‌های مربوط | مبلغ؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده؛ E/F گردش طی دوره؛ G مانده پایان؛ J هزینه سود تجمعی اصلاح‌شده؛ K ماه جاری؛ L تجمعی جاری | طبق توضیح مالک و قاعده BANK-M-010، ستون D در ساختار این گزارش معیار مقدار اصلاح‌شده است؛ برابر بودن D و B در یک ردیف معتبر است. هزینه سود با A58/A80 هم‌پوشان است. |
| 23 | `سپرده هاي قرض الحسنه جاري ارزي` (A66) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ ماهیت هزینه سود در این ردیف، مقدارهای صفر دارد و به‌تنهایی اثبات‌کننده عدم وجود هزینه نیست | مبلغ؛ میلیون ریال طبق A63 | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | برابری مقدار اولیه و اصلاح‌شده در برخی ردیف‌ها معتبر است؛ ارز ویژگی است. سطرهای تفصیلی با جمع A80 و هزینه خلاصه A58 هم‌پوشان‌اند. |
| 24 | `سپرده هاي قرض الحسنه پس انداز ريالي` (A67) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود در H:L | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | هزینه سود با A58/A80 خطر دوباره‌شماری دارد. |
| 25 | `سپرده هاي قرض الحسنه پس انداز ارزي` (A68) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود در H:L | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | ارز ویژگی است؛ با A58/A80 هم‌پوشانی هزینه دارد. |
| 26 | `سپرده هاي کوتاه مدت` (A69) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | با A58/A80 هم‌پوشانی هزینه؛ برابری B و D مجاز است. |
| 27 | `سپرده هاي کوتاه مدت ويژه` (A70) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | با A58/A80 هم‌پوشانی هزینه. |
| 28 | `سپرده هاي بلند مدت يک ساله` (A71) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | سررسید/مدت ویژگی سپرده است؛ هزینه با A58/A80 هم‌پوشان. |
| 29 | `سپرده هاي بلند مدت دو ساله` (A72) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | سررسید ویژگی سپرده است؛ با A58/A80 هم‌پوشانی هزینه. |
| 30 | `سپرده هاي بلند مدت سه ساله` (A73) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | سررسید ویژگی سپرده است؛ با A58/A80 هم‌پوشانی هزینه. |
| 31 | `سپرده هاي بلند مدت چهار ساله` (A74) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | سررسید ویژگی سپرده است؛ با A58/A80 هم‌پوشانی هزینه. |
| 32 | `سپرده هاي بلند مدت پنج ساله` (A75) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | سررسید ویژگی سپرده است؛ با A58/A80 هم‌پوشانی هزینه. |
| 33 | `گواهي سپرده ويژه سرمايه گذاري عام` (A76) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود در ستون‌های مشخص‌شده | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | تمام خانه‌های داده این ردیف صفر هستند؛ صفرهای مشاهده‌شده حفظ شوند و با خالی/نبود قلم یکی نشوند. هم‌پوشانی جمع هزینه محتمل است. |
| 34 | `سپرده هاي کوتاه مدت ارزي` (A77) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | ارز ویژگی است؛ هزینه با A58/A80 هم‌پوشان است. |
| 35 | `سپرده هاي بلندمدت ارزي` (A78) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | ارز ویژگی است؛ خانه‌های صفر را به نبود قلم تعمیم ندهید. |
| 36 | `ساير` (A79) | وضعیت سپرده‌ها؛ B:G و H:L | مانده و عملیات سپرده؛ هزینه سود | مبلغ؛ میلیون ریال | D مقدار اصلاح‌شده مانده آغاز دوره؛ B مقدار اولیه و C اصلاح | ترکیب «سایر» روشن نیست؛ هزینه با A58/A80 هم‌پوشان است. |
| 37 | `هزینه مالی تسهیلات دریافتی از سایر بانک ها و موسسات اعتباری` (A84) | هزینه‌های مالی؛ B:F | هزینه مالی؛ عملیاتی/غیرعملیاتی نامشخص | مبلغ؛ میلیون ریال | YTD پیشین، اصلاح، YTD اصلاح‌شده، ماه جاری، YTD جاری | جزء تفصیلی A59؛ در نمونه هر پنج مقدار صفر است. با A85 و A86 جمع می‌شود؛ A87 جمع کنترل و A59 خلاصه همان اجزاست. |
| 38 | `هزینه مالی تسهیلات دریافتی از بانک مرکزی` (A85) | هزینه‌های مالی؛ B:F | هزینه مالی؛ عملیاتی/غیرعملیاتی نامشخص | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف A84 | جزء تفصیلی A59؛ در نمونه هر پنج مقدار صفر است. A87 جمع کنترل و A59 خلاصه همان اجزاست. |
| 39 | `سایر هزینه های مالی` (A86) | هزینه‌های مالی؛ B:F | هزینه مالی؛ عملیاتی/غیرعملیاتی نامشخص | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف A84 | جزء تفصیلی A59؛ مقادیر D=۳,۰۰۰,۰۰۰، E=۵۰۰,۰۰۰ و F=۳,۵۰۰,۰۰۰؛ A87 جمع کنترل و A59 خلاصه همان اجزاست. |
| 40 | `سود (زيان) ناشي از فروش داراييهای ثابت مشهود و نامشهود` (A91) | سایر درآمدها و هزینه‌های غیرعملیاتی؛ B:F | سود/زیان غیرعملیاتی؛ جهت علامت در داده حفظ می‌شود و به‌تنهایی طبقه درآمد/هزینه را تعیین نمی‌کند | مبلغ؛ میلیون ریال | YTD پیشین، اصلاح، YTD اصلاح‌شده، ماه جاری، YTD جاری | عضو پیشنهادی Dimension نوع قلم برای Metric سود/زیان غیرعملیاتی؛ با A95 هم‌پوشان و جمع A95 کنترل است. |
| 41 | `سود( زيان) ناشي از فروش وثايق تمليکي` (A92) | سایر درآمدها و هزینه‌های غیرعملیاتی؛ B:F | سود/زیان غیرعملیاتی؛ جهت علامت حفظ شود | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف A91 | عضو پیشنهادی Dimension نوع قلم؛ با A95 هم‌پوشان و جمع A95 کنترل است. |
| 42 | `سود( زيان) ناشي از فروش سرمایه گذاری ها` (A93) | سایر درآمدها و هزینه‌های غیرعملیاتی؛ B:F | سود/زیان غیرعملیاتی؛ جهت علامت حفظ شود | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف A91 | عضو پیشنهادی Dimension نوع قلم؛ با A95 هم‌پوشان؛ مرز با درآمد سرمایه‌گذاری A14 نیازمند نگاشت بعدی است. |
| 43 | `سایر` (A94) | سایر درآمدها و هزینه‌های غیرعملیاتی؛ B:F | سود/زیان غیرعملیاتی؛ جزئیات ماهوی «سایر» نامشخص | مبلغ؛ میلیون ریال | همان الگوی B:F ردیف A91 | عضو تجمیعی پیشنهادی Dimension نوع قلم؛ breakdown ندارد؛ با A95 هم‌پوشان و جمع A95 کنترل است. |
| 44 | `سپرده هاي ديداري ريالي نزد بانک ها` (A37) | سپرده‌گذاری‌ها؛ B:F | مانده دارایی/وضعیت؛ تغییر خالص در بخش «مقادیر و حجم عملیات» با احتیاط | مبلغ؛ میلیون ریال | مانده ۱۴۰۵/۰۶/۳۱، اصلاح و اصلاح‌شده؛ تغییر خالص ماه منتهی به ۱۴۰۵/۰۷/۳۰؛ مانده پایان | جزء جمع A41؛ تغییر خالص معادل حجم ناخالص دریافت/پرداخت نیست. |
| 45 | `سپرده هاي ديداري ارزي نزد بانک ها` (A38) | سپرده‌گذاری‌ها؛ B:F | مانده دارایی/وضعیت؛ تغییر خالص ماهانه | مبلغ؛ میلیون ریال | همان الگوی A37 | ارز ویژگی است؛ جزء A41؛ تغییر خالص را با حجم ناخالص مبادله یکی نکنید. |
| 46 | `سپرده هاي مدت دار ريالي نزد بانک ها` (A39) | سپرده‌گذاری‌ها؛ B:F | مانده دارایی/وضعیت؛ تغییر خالص ماهانه | مبلغ؛ میلیون ریال | همان الگوی A37 | جزء A41؛ مدت‌دار ویژگی حساب است. |
| 47 | `سپرده هاي مدت دار ارزي نزد بانک ها` (A40) | سپرده‌گذاری‌ها؛ B:F | مانده دارایی/وضعیت؛ تغییر خالص ماهانه | مبلغ؛ میلیون ریال | همان الگوی A37 | ارز و مدت ویژگی‌اند؛ جزء A41؛ تغییر خالص با گردش ناخالص فرق دارد. |
| 48 | `اوراق بهادار دولتي` (A45) | سرمایه‌گذاری در اوراق بدهی؛ B:F | مانده دارایی/وضعیت؛ تغییر خالص دوره | مبلغ؛ میلیون ریال | مانده ۱۴۰۵/۰۶/۳۱، اصلاح، اصلاح‌شده، خالص تغییر یک‌ماهه، مانده ۱۴۰۵/۰۷/۳۰ | جزء جمع A47؛ با درآمد اوراق A13 متفاوت؛ تغییر خالص حجم خریدوفروش را نشان نمی‌دهد. |
| 49 | `ساير اوراق` (A46) | سرمایه‌گذاری در اوراق بدهی؛ B:F | مانده دارایی/وضعیت؛ تغییر خالص دوره | مبلغ؛ میلیون ریال | همان الگوی A45 | نوع اوراق «سایر» روشن نیست؛ جزء A47؛ تغییر خالص معادل حجم ناخالص نیست. |
| 50 | `کوتاه مدت` (A51) | سرمایه‌گذاری در سهام؛ B:F | مانده دارایی/وضعیت؛ تغییر دوره | مبلغ؛ میلیون ریال | مانده ۱۴۰۵/۰۶/۳۱، اصلاح، اصلاح‌شده، افزایش/کاهش یک‌ماهه، مانده ۱۴۰۵/۰۷/۳۰ | جزء جمع A54؛ نوع مدت/سررسید صفت قلم است؛ با درآمد فروش/سرمایه‌گذاری یکی نیست. |
| 51 | `بلندمدت` (A52) | سرمایه‌گذاری در سهام؛ B:F | مانده دارایی/وضعیت؛ تغییر دوره | مبلغ؛ میلیون ریال | همان الگوی A51 | جزء A54؛ تغییر دوره‌ای را حجم ناخالص معامله فرض نکنید. |
| 52 | `ذخيره کاهش ارزش` (A53) | سرمایه‌گذاری در سهام؛ B:F | قلم ذخیره در جدول وضعیت؛ ماهیت هزینه‌ای آن در اینجا اثبات نشده | مبلغ؛ میلیون ریال | مانده، اصلاح، اصلاح‌شده، تغییر، مانده پایانی طبق سربرگ‌های B:F | جزء جمع A54 است؛ آن را بدون منبع/قاعده مالک به هزینه دوره تبدیل نکنید. |
| 53 | `درهم` (A100) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 54 | `دلار استراليا` (A101) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 55 | `دلار کانادا` (A102) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 56 | `فرانک` (A103) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 57 | `يوان` (A104) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 58 | `يورو` (A105) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 59 | `پوند` (A106) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 60 | `روپيه هند` (A107) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 61 | `ين` (A108) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 62 | `وون` (A109) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 63 | `ريال عمان` (A110) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 64 | `روبل` (A111) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 65 | `لير ترکيه` (A112) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.
| 66 | `دلار` (A113) | خالص وضعیت باز ارزی؛ B:F معادل ریالی، G تاریخ نرخ و H نرخ | مانده/وضعیت ارزی؛ «مانده‌ها و وضعیت‌ها» | معادل ریالی؛ میلیون ریال | D مانده آغاز دوره اصلاح‌شده تا ۱۴۰۵/۰۶/۳۱؛ E تغییر خالص طی دوره؛ F مانده پایان ۱۴۰۵/۰۷/۳۰؛ G تاریخ نرخ ۱۴۰۵/۰۷/۳۰؛ H نرخ هر واحد ارز به ریال | مالک تأیید کرده B:F مقدار ارز خارجی نیست و معادل ریالی است؛ H را نباید در B:F ضرب کرد. عنوان ارز عین منبع حفظ شود.


## نتایج تکمیلی بررسی بر پایه رونویسی مالک (2026-11-09)

این بخش بر اساس متن و اعدادی است که مالک از محدوده‌های A81:F87، A88:F95، A96:H113 و A114:A118 در گفتگو رونویسی کرده است. این داده‌ها شاهد قابل استفاده برای تحلیل هستند، اما نباید به‌عنوان کنترل مستقل سلول‌های workbook یا استخراج ماشینی از فایل معرفی شوند.

### هزینه‌های مالی A81:F87

- A84 «هزینه مالی تسهیلات دریافتی از سایر بانک‌ها و مؤسسات اعتباری»: B:F همگی صفر.
- A85 «هزینه مالی تسهیلات دریافتی از بانک مرکزی»: B:F همگی صفر.
- A86 «سایر هزینه‌های مالی»: B:F برابر ۳,۰۰۰,۰۰۰؛ ۰؛ ۳,۰۰۰,۰۰۰؛ ۵۰۰,۰۰۰؛ ۳,۵۰۰,۰۰۰.
- A87 جمع کنترل A84:A86 است.
- A59 در هر پنج ستون B:F دقیقاً با A87 برابر است: ۳,۰۰۰,۰۰۰؛ ۰؛ ۳,۰۰۰,۰۰۰؛ ۵۰۰,۰۰۰؛ ۳,۵۰۰,۰۰۰. برای این نمونه، A59 خلاصه و A84:A86 تفصیل همان هزینه‌اند؛ هیچ‌یک از سطوح نباید دوباره‌شماری شود.
- طبقه‌بندی عملیاتی/غیرعملیاتی هزینه‌ها از شواهد موجود قطعی نیست.

### سایر درآمدها و هزینه‌های غیرعملیاتی A88:F95

- چهار قلم A91:A94 با عنوان‌های سود/زیان گزارش شده‌اند؛ یک Metric مفهومی سود/زیان غیرعملیاتی با Dimension نوع قلم، نگاشت اولیه مناسب‌تری از ساختن چهار Metric مستقل است.
- مقدارها با علامت منبع حفظ می‌شوند؛ از علامت به‌تنهایی ماهیت اقتصادی استنتاج نمی‌شود.
- A95 جمع کنترلی است؛ جمع D/E/F به‌ترتیب ۲۰,۳۳۱,۵۰۳، ۹,۷۵۸,۸۴۳ و ۳۰,۰۹۰,۳۴۶ است.
- قاعده علامت در یک نمونه دارای مقدار منفی هنوز آزموده نشده و «سایر» A94 فاقد breakdown است.

### خالص وضعیت باز ارزی A96:H113

- B:F معادل ریالی مانده/تغییر وضعیت ارزی و بر حسب میلیون ریال است؛ مقدار اسمی ارز خارجی گزارش نشده است. این تفسیر با توضیح صریح مالک تثبیت شده است، هرچند سرستون B در متن منبع «مبلغ ارزی» دارد؛ متن خام منبع حفظ می‌شود.
- D مانده ابتدای دوره اصلاح‌شده، E تغییر خالص طی دوره و F مانده پایان دوره است؛ D+E=F برای هر ۱۴ ارز برقرار است.
- G تاریخ نرخ حواله و H نرخ هر واحد ارز به ریال است. نرخ H را نباید در B:F ضرب کرد، چون آن مبالغ از قبل معادل ریالی‌اند.
- نام ارزها همان متن منبع باقی می‌ماند؛ نام کوتاه «دلار»، «فرانک» و مانند آن بدون مرجع تکمیل نمی‌شود.

### توضیحات A114:A118

- A115 علت کلی اصلاحات را ثبت اسناد حسابداری تعدیلی اعلام می‌کند.
- A116 و A118 فقط عنوان کادرهای توضیح دوره یک‌ماهه و تجمعی‌اند؛ متن توضیحی دیگری ارائه نشده است. A117 خالی است.
- این یادداشت‌ها Metric یا Dimension جدید ایجاد نمی‌کنند.

### سپرده‌گذاری نزد بانک‌ها A34:F41 (رونویسی مالک، 2026-11-10)

- عنوان: «سپرده‌گذاری‌ها»؛ همه مبالغ میلیون ریال؛ ستون‌ها B مانده در ۱۴۰۵/۰۶/۳۱، C اصلاحات، D مانده همان تاریخ اصلاح‌شده، E خالص افزایش/کاهش طی ماه منتهی به ۱۴۰۵/۰۷/۳۰، F مانده در ۱۴۰۵/۰۷/۳۰.
- دیداری ریالی: B/D=۳۴,۵۷۰,۲۲۸؛ C=۰؛ E=۲۳۶,۴۲۸-؛ F=۳۴,۳۳۳,۸۰۰.
- دیداری ارزی: B/D=۴,۱۸۶,۹۶۸,۵۸۶؛ C=۰؛ E=۴۲۵,۸۲۲,۵۸۹؛ F=۴,۶۱۲,۷۹۱,۱۷۵.
- مدت‌دار ریالی: B/D=۱۱۲,۷۰۰,۰۰۰؛ C=۰؛ E=۵۶,۲۰۰,۰۰۰-؛ F=۵۶,۵۰۰,۰۰۰.
- مدت‌دار ارزی: B/D=۲۵,۰۴۰,۶۰۴؛ C=۰؛ E=۲۲,۸۵۶,۰۸۶-؛ F=۲,۱۸۴,۵۱۸.
- جمع A41: B/D=۴,۳۵۹,۲۷۹,۴۱۸؛ C=۰؛ E=۳۴۶,۵۳۰,۰۷۵؛ F=۴,۷۰۵,۸۰۹,۴۹۳. جمع فقط کنترل ردیف‌های جزئی است.
- برداشت پیشنهادی: یک Metric مانده سپرده با دو Dimension مستقل «دیداری/مدت‌دار» و «ریالی/ارزی». «ارزی» در این جدول معادل ریالی است؛ مقدار اسمی یا ارز مشخص گزارش نشده.

### سرمایه‌گذاری در اوراق بدهی A42:F47 (رونویسی مالک، 2026-11-10)

- عنوان و واحد: سرمایه‌گذاری در اوراق بدهی؛ میلیون ریال. D مانده آغاز دوره اصلاح‌شده، E خالص افزایش/کاهش طی ماه، F مانده پایان دوره.
- اوراق بهادار دولتی: B/D=۲۸۱,۱۹۷,۶۷۵؛ C=۰؛ E=۹۲,۶۹۳,۰۵۴-؛ F=۱۸۸,۵۰۴,۶۲۱.
- سایر اوراق: B/D=۶,۲۸۱,۲۳۶؛ C=۰؛ E=۵,۲۶۵,۰۳۱-؛ F=۱,۰۱۶,۲۰۵.
- جمع A47: B/D=۲۸۷,۴۷۸,۹۱۱؛ C=۰؛ E=۹۷,۹۵۸,۰۸۵-؛ F=۱۸۹,۵۲۰,۸۲۶؛ جمع کنترلی است.
- نگاشت پیشنهادی: Metric مانده سرمایه‌گذاری اوراق بدهی و Dimension نوع اوراق (دولتی/سایر). «سایر» بدون breakdown باقی می‌ماند.

### سرمایه‌گذاری در سهام A48:F54 (رونویسی مالک، 2026-11-10)

- عنوان و واحد: سرمایه‌گذاری در سهام؛ میلیون ریال. D مانده آغاز دوره اصلاح‌شده، E افزایش/کاهش گزارش‌شده، F مانده پایان دوره.
- کوتاه‌مدت: B/D=۴,۹۵۶؛ C=۰؛ E=۰؛ F=۴,۹۵۶.
- بلندمدت: B/D=۶۹,۴۵۳,۴۳۳؛ C=۰؛ E=۲۰۱,۵۵۳-؛ F=۶۹,۲۵۱,۸۸۰.
- ذخیره کاهش ارزش: صفر در B:F؛ این ردیف از نظر مفهومی با نوع کوتاه‌مدت/بلندمدت یکسان نیست و باید جداگانه بررسی/نگاشت شود.
- جمع A54: B/D=۶۹,۴۵۸,۳۸۹؛ C=۰؛ E=۲۰۱,۵۵۳-؛ F=۶۹,۲۵۶,۸۳۶؛ جمع کنترلی است.
- نگاشت پیشنهادی: Metric مانده سرمایه‌گذاری سهام با Dimension کوتاه‌مدت/بلندمدت؛ ذخیره کاهش ارزش به‌عنوان قلم کاهنده ارزش جداگانه. قاعده مقدار غیرصفر هنوز شاهد ندارد.

### قواعد مشترک و کنترل این سه جدول

- در هر سه جدول، D مقدار اصلاح‌شده مانده ابتدای دوره و معیار canonical است؛ B/C برای ردیابی/کنترل‌اند، حتی در مواردی که D=B و C=۰ است.
- D+E=F در ردیف‌های جزئی و جمع‌های ارسالی برقرار است؛ این صرفاً کنترل سازگاری است و مقادیر گزارش‌شده را جایگزین نمی‌کند.
- E تغییر خالص/افزایش‌کاهش گزارش‌شده است و نباید حجم ناخالص معامله یا گردش را از آن استنتاج کرد. تعیین اینکه E در مدل عمومی Metric جریان مستقل است یا ویژگی تغییر مانده، باز می‌ماند.

## ویژگی‌های داده، هم‌پوشانی و دوباره‌شماری

### مشخصه‌هایی که قلم اقتصادی مستقل نیستند

- سرستون‌های دوره و تاریخ‌های دوره، ویژگی زمانی‌اند؛ تاریخ انتشار گزارش ثبت نشده است.
- ستون‌های `اصلاحات` (از جمله C و I در جداول مربوط) تعدیل قلم مجاورند. مقدار اولیه، مقدار اصلاح، و مقدار اصلاح‌شده سه قلم درآمد/هزینه مستقل نیستند.
- نوع تسهیلات، نوع سپرده، نوع اوراق، کوتاه/بلندمدت بودن و نوع ارز، ابعاد طبقه‌بندی‌اند.
- در جدول ارزی، G99 تاریخ نرخ حواله و H99 نرخ به ریال را نشان می‌دهند. مالک توضیح داده H نرخ هر یک واحد ارز به ریال است؛ B:F معادل ریالی (میلیون ریال) هستند، نه مقدار ارز خارجی. بنابراین H مشخصه نرخ است و نباید در B:F ضرب شود.
- جمع‌های A33، A41، A47، A54، A80، A87 و A95 کنترل/جمع اقلام زیرین هستند؛ هم‌زمان با ریزها به‌عنوان قلم جدا جمع نشوند.
- A16، A61، A115، A116 و A118 متن هشدار/شرح دوره‌اند، نه مبلغ. A114 عنوان کادر توضیحات است.

### خطرهای هم‌پوشانی مشخص

| خلاصه یا جمع | اقلام هم‌پوشان | ملاحظه |
|---|---|---|
| درآمد تسهیلات A11 | درآمد H:L در A20:A32 و جمع A33 | برای هر گزارش تحلیلی یکی از سطح خلاصه یا تفصیل انتخاب شود؛ جمع و اجزا با هم جمع نشوند. |
| هزینه سود سپرده A58 | H:L در A65:A79 و جمع A80 | جدول وضعیت سپرده هم مانده/جریان و هم هزینه سود دارد؛ تنها ستون‌های هزینه با خلاصه هم‌پوشان‌اند. |
| هزینه مالی A59 | A84:A86 و جمع A87 | رابطه دامنه خلاصه با اجزا نیازمند تأیید؛ هر دو سطح هم‌زمان جمع نشوند. |
| جمع‌های وضعیت A41/A47/A54 | ردیف‌های جزئی همان بخش | جمع با اجزای خود تکراری است؛ این ردیف‌ها کنترل‌اند و نباید با اجزا دوباره‌شماری شوند. |
| جمع سپرده‌ها A80 | ردیف‌های A65:A79، در هر ستون | مانده، گردش و هزینه ستون‌های جدا هستند؛ جمع هر ستون فقط با اجزای همان ستون تطبیق یابد. |
| جمع سود/زیان A95 | A91:A94 | ماهیت دوطرفه اقلام و قاعده علامت باید پیش از طبقه‌بندی تعیین شود. |
| اصلاح‌های C/I | مقدار قبل و بعد اصلاح در ردیف متناظر | اصلاح یک ویژگی/تغییر نسخه داده است، نه رویداد مستقل قابل جمع با مقدار اصلاح‌شده. |

## ابهام‌ها و تصمیم‌های لازم از مالک محصول

1. **ستون‌های اصلاح‌شده جدول سپرده‌ها:** طبق توضیح و کنترل مالک، D مقدار اصلاح‌شده مانده آغاز دوره و معیار اصلی است؛ B مقدار اولیه و C اصلاح‌اند. در هزینه سود تجمعی نیز J معیار اصلاح‌شده است؛ H مقدار اولیه و I اصلاح است. برابر بودن مقدار اصلاح‌شده و اولیه در یک ردیف معتبر است.
2. **درآمدهای A28 و A29:** توضیح دهد درآمد H:L در این ردیف‌ها سود تسهیلات، کارمزد، بازیافت مطالبات یا تعریف دیگری است و در کدام دسته مصوب ثبت شود.
3. **علامت A14 و اقلام A91:A94:** قواعد علامت و نگاشت مقادیر منفی/سود-زیان به درآمد یا هزینه مشخص شود؛ صرف عنوان یا علامت کافی نیست.
4. **هزینه مالی A59 در برابر A84:A86:** تطبیق عددی هر پنج ستون B:F با A87 و جمع A84:A86 در همین نمونه کامل است؛ رابطه خلاصه/تفصیل برای این نمونه روشن شد. طبقه‌بندی عملیاتی/غیرعملیاتی هزینه مالی همچنان باز است.
5. **مبالغ وضعیت باز ارزی B:F در A100:A113:** مالک تأیید کرد این مقادیر معادل ریالی و بر حسب میلیون ریال‌اند، نه مقدار ارز خارجی. H نرخ هر واحد ارز به ریال است؛ نباید مبالغ B:F دوباره در H ضرب شوند. مقدار اسمی ارز خارجی در این جدول گزارش نشده است.
6. **تغییرات خالص مانده‌ها:** E36، E44 و E50 و نیز ستون E در A34:F54 تغییر خالص/افزایش‌کاهش گزارش‌شده‌اند. مشخص شود این تغییر خالص در مدل عمومی Metric جریان مستقل است یا مشخصه تغییر مانده؛ در هیچ حالت آن را حجم ناخالص معامله تلقی نکنید.
7. **ستون‌های اصلاح‌شده سپرده‌ها:** با توضیح مالک، D معیار مانده آغاز دوره پس از اصلاح است؛ برابری آن با B در بعضی ردیف‌ها معتبر است. در H:L نیز J معیار هزینه سود YTD اصلاح‌شده است؛ مقدارهای اولیه و اصلاحی با مقدار نهایی دوباره‌شماری نمی‌شوند.
8. **تعریف ردیف‌های «سایر»:** A32، A79، A86 و A94 تجمیعی‌اند و زیرمحتوا در نمونه افشا نشده است.
9. **ارزهای نام‌گذاری‌شده به‌صورت کوتاه:** «فرانک»، «پوند»، «دلار»، «ين» و «وون» فاقد کشور/گونه در عنوان‌اند؛ استانداردسازی نام کامل بدون منبع مرجع تأیید نشود.

## این نمونه برای ارزیابی پوشش چه چیزهایی کافی نیست؟

- پوشش کامل درآمدها و هزینه‌های عملیاتی؛ خود A16 و A61 محدود بودن فهرست‌ها را اعلام می‌کنند.
- مقدار اسمی وضعیت/مانده به واحد ارز خارجی در جدول A96:H113؛ این جدول معادل ریالی را گزارش می‌کند و مقدار ارز خارجی را جداگانه نشان نمی‌دهد.
- درآمد و هزینه مستقل عملیات ارزی؛ جدول خالص وضعیت باز ارزی، درآمد/هزینه عملیات ارزی نیست.
- تعداد خدمات، تراکنش‌ها یا مشتریان؛ این نمونه مقادیر پولی نشان می‌دهد و تعداد خدمت مشاهده نشد.
- حجم ناخالص خرید/فروش/دریافت/پرداخت در جداولی که فقط خالص تغییر مانده دارند.
- مانده تعهدات باز اعتبارات اسنادی و ضمانت‌نامه‌ها؛ A28:A29 مربوط به بدهکاران بابت موارد پرداخت‌شده است و برای مانده تعهدات باز کافی نیست.
- تفکیک جزئی درآمد کارمزد بر حسب نوع خدمت، کانال یا محصول.
- هویت قطعی ناشر، تاریخ انتشار و مرجع/منبع نرخ حواله.
- نتیجه‌گیری درباره اقلامی که در یک نمونه نیامده‌اند؛ خالی/عدم مشاهده به معنی صفر یا عدم وجود نیست.

## آنچه مشاهده شد و آنچه برداشت/پیشنهاد است

**مشاهده مستقیم از فایل/موجودی اولیه:** عنوان A3؛ نام و محدوده Sheet؛ سرستون‌ها و عنوان‌های ردیفیِ ثبت‌شده؛ تاریخ‌های دوره؛ واحدهای میلیون ریال در بخش‌های یادشده؛ هشدارهای A16 و A61؛ مقدار منفی E14؛ صفرهای صریح؛ و متن A115 درباره اسناد تعدیلی. **رونویسی مالک در 2026-11-10:** مقادیر و سرستون‌های A34:F54 عیناً از جدول‌های ارسالی مالک ثبت شدند؛ این بخش‌ها کنترل مستقل مجدد سلول‌های workbook محسوب نمی‌شوند. **توضیح تکمیلی مالک در 2026-11-09:** B:F جدول ارزی معادل ریالی‌اند و H نرخ هر واحد ارز به ریال است؛ این تفسیر از توضیح مالک اخذ شده و نباید به‌عنوان مشاهده مستقل از workbook معرفی شود. نبود نام ناشر و تاریخ انتشار نیز در سلول‌های گزارش‌شده ثبت شده است.

**برداشت یا پیشنهاد این پیش‌نویس:** دسته‌بندی درآمد/هزینه/مانده/عملیات با توجه به عنوان بخش و سرستون؛ قاعده انتخاب مقدار اصلاح‌شده بر اساس تأیید مالک در BANK-M-010 و SAM-M-012 تثبیت شده است؛ تفکیک مانده، گردش و درآمد در یک سطر محصول؛ تعیین ریسک‌های دوباره‌شماری میان خلاصه، جزئیات و جمع؛ و پیشنهاد اینکه اصلاحات، نرخ‌ها، تاریخ‌ها و جمع‌ها به‌عنوان ویژگی یا کنترل نگهداری شوند. این موارد تصمیم نهایی کسب‌وکار نیستند و موارد مبهم باید با مالک محصول تعیین تکلیف شوند.



---

### Absorbed: BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md

# DB-DES-002 — بانک: چارچوب اولیهٔ Metric و Dimension برای گزارش مالی دوره‌ای

## وضعیت و دامنه

**وضعیت: PROVISIONAL DESIGN — نیازمند تطبیق نهایی با شواهد workbook و تصمیم‌های تکمیلی**

این سند خروجی تجمیعی گام DB-DES-002 بر پایهٔ گزارش بازرسی‌شدهٔ `database/reports/parsian_periodic_report_1.md` و تصمیم‌های صریح مالک در گفتگوی 2026-11-15 است. فایل XLSX در checkout فعلی وجود ندارد؛ بنابراین این سند صرفاً بر گزارش‌های Markdown و annotation موجود تکیه می‌کند و ادعای بازرسی مستقیم workbook ندارد.

دامنه فقط:
- `industry=BANK`
- `report_type=PERIODIC_FINANCIAL`
- ۱۷ Standard Database Header مصوب در `database/dictionaries/header_dictionary.json` نسخهٔ 1.1

این چارچوب، فهرست نهایی و فعال Metricها یا Mapping Ruleهای اجرایی نیست. موارد زیر کاندیداهای معنایی برای طراحی‌اند؛ تعریف قطعی Metric، Dimension و نگاشت هر ردیف/ستون فقط پس از شواهد کافی از workbook و رفع ابهام انجام می‌شود. هیچ استانداردی برای سایر صنایع یا گزارش فعالیت ماهانه از این سند استنتاج نمی‌شود.

## قواعد مشترک

1. ۱۷ Header هویت ساختاری بخش/جدول‌اند، نه ۱۷ Metric. هر Header می‌تواند چند Metric داشته باشد.
2. Metric بر اساس مفهوم اقتصادی مقدار تعریف می‌شود؛ Source Header، نام ردیف، ستون یا محل سلول به‌تنهایی Metric نیست.
3. نوع مقدار و نقش زمانی باید مستقل تشخیص داده شوند: `ACTUAL`، `FORECAST`، `PLAN`؛ و از نظر ماهیت `STOCK`، `FLOW`، `RATE`، `RATIO`، `QUANTITY/COUNT`. این‌ها ویژگی/Dimension معنایی‌اند، نه لزوماً Metric جدا.
4. هر مقدار عددی پیش‌بینی یا برنامه‌ای که در یکی از ۱۷ Header این استاندارد منتشر شده باشد، ورودی گزارش‌شده و مشمول ذخیره‌سازی است؛ صرف Forecast/Plan بودن دلیل حذف نیست. مقدار باید با وضعیت `FORECAST` یا `PLAN` و دوره/افق مربوط مشخص شود تا با Actual مخلوط نشود.
5. پیش‌بینی/برنامهٔ عددی خارج از ۱۷ Header در دامنهٔ این استاندارد نیست. متن روایی و توضیحی بدون مقدار مالی/عددی، FinancialFact نیست و به‌عنوان FinancialFact ذخیره نمی‌شود.
6. مقدارهای گزارش‌شده با محاسبات تولیدشده توسط برنامه متفاوت‌اند. خروجی محاسبات برنامه همچنان runtime-only است.
7. جمع، زیرجمع، خلاصه، اقلام جزئی و اقلام کنترلی باید با سلسله‌مراتب منبع تفسیر شوند. یک مقدار جمعی و اجزای تشکیل‌دهنده‌اش نباید هم‌زمان به‌عنوان ورودی‌های قابل جمع‌کردن ذخیره/مصرف شوند.
8. واحد، ارز، مبنای اندازه‌گیری، تاریخ/دوره و ماهیت مانده یا جریان برای هر مقدار لازم است. هیچ تبدیل یا هم‌مقیاس‌سازی از روی حدس انجام نمی‌شود.
9. Dimensionهای پیشنهادی زیر صرفاً کاندیدا هستند. فقط Dimensionهایی ذخیره می‌شوند که واقعاً هویت اقتصادی مقدار را تغییر دهند؛ نام جدول/ردیف یا موقعیت workbook به‌خودی‌خود Dimension نیست.
10. این سند هیچ تغییر فیزیکی در Schema، ORM، Migration یا داده را مجاز نمی‌کند.

## گروه‌بندی یکپارچهٔ ۱۷ Header

### گروه A — صورت‌های مالی اصلی (Headerهای ۱ تا ۵)

#### 1. صورت سود و زیان
کاندیداهای Metric: درآمدهای عملیاتی و اجزای آن، هزینه‌های عملیاتی و اجزای آن، درآمد/هزینه‌های غیرعملیاتی، هزینه مالی، هزینه مطالبات مشکوک‌الوصول، استهلاک، سود/زیان قبل از مالیات، مالیات، سود/زیان عملیات در حال تداوم، سود/زیان عملیات متوقف‌شده، سود/زیان خالص، EPS و سرمایه.

Dimensionهای کاندیدا: تداوم/توقف عملیات؛ ماهیت عملیاتی/غیرعملیاتی؛ نوع درآمد/هزینه؛ نوع EPS (پایه/رقیق‌شده فقط اگر منبع واقعاً تفکیک کند)؛ واحد و مبنای هر مقدار.

نکتهٔ ضد دوباره‌شماری: جمع درآمد عملیاتی، سودهای میانی، سود خالص و EPS ممکن است خلاصه یا شاخص مشتق باشند؛ با اجزای تشکیل‌دهنده جمع نمی‌شوند. ردیف‌های EPS ریالی با مبالغ میلیون ریالی یکی نیستند.

#### 2. صورت سود و زیان جامع
کاندیداهای Metric: سود/زیان خالص منتقل‌شده، سایر اقلام سود و زیان جامع، مالیات مرتبط، سود/زیان جامع کل.

Dimension کاندیدا: نوع قلم سود و زیان جامع و وضعیت مالیات آن، در صورت وجود تفکیک واقعی.

نکتهٔ ضد دوباره‌شماری: سود خالص ممکن است عیناً از صورت سود و زیان تکرار شده باشد؛ نباید دوباره به‌عنوان درآمد مستقل جمع شود. سود جامع کل نیز جمع اقلام است.

#### 3. صورت وضعیت مالی
کاندیداهای Metric: دارایی‌ها، بدهی‌ها و حقوق مالکانه و اجزای بااهمیت آن‌ها.

Dimensionهای کاندیدا: طبقهٔ دارایی/بدهی/حقوق مالکانه؛ جاری/غیرجاری؛ نوع قلم؛ تاریخ اندازه‌گیری.

ماهیت: مانده در یک تاریخ مشخص، نه جریان دوره‌ای. جمع کل دارایی‌ها، بدهی‌ها و حقوق مالکانه با اجزای خود جمع‌پذیر نیستند.

#### 4. صورت تغییرات در حقوق مالکانه
کاندیداهای Metric: ماندهٔ افتتاحیه، تغییرات طی دوره، تعدیلات/تجدید ارائه، ماندهٔ اختتامیه برای اجزای حقوق مالکانه.

Dimensionهای کاندیدا: جزء حقوق مالکانه؛ نوع تغییر (افتتاحیه، افزایش، کاهش، تعدیل، اختتامیه)؛ دوره/تاریخ مرتبط.

این جدول یک roll-forward است. مانده‌های افتتاحیه/اختتامیه و تغییرات را نباید مانند چند جریان مستقل با هم جمع کرد. ستون جمع کل ممکن است خلاصهٔ اجزای حقوق مالکانه باشد.

#### 5. صورت جریان‌های نقدی
کاندیداهای Metric: جریان نقد عملیاتی، سرمایه‌گذاری و تأمین مالی؛ دریافت/پرداخت‌های اصلی؛ خالص افزایش/کاهش وجه نقد؛ ماندهٔ اول و پایان دوره؛ اثر تغییرات نرخ ارز بر وجه نقد.

Dimensionهای کاندیدا: فعالیت (عملیاتی/سرمایه‌گذاری/تأمین مالی)، نوع دریافت/پرداخت، نقش در تطبیق (جریان دوره، ماندهٔ ابتدا/انتها، اثر نرخ ارز).

نکتهٔ مهم: اثر نرخ ارز ممکن است برای تطبیق ماندهٔ نقد ابتدا و انتها ضروری باشد، اما نباید بدون مبنای استاندارد به جریان عملیاتی یا سایر فعالیت‌ها نسبت داده شود. جمع‌های بین‌راهی و خالص تغییر وجه نقد با جزئیات تکراری‌اند.

### گروه B — تسهیلات، سپرده و تعهدات (Headerهای ۶ تا ۸)

#### 6. مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک‌الوصول
کاندیداهای Metric: مانده/مبلغ ناخالص تسهیلات یا مطالبات؛ کسورات؛ وثایق؛ مانده خالص؛ پایه محاسبه ذخیره؛ نرخ ذخیره؛ مبلغ ذخیره/ذخیره مطالبات مشکوک‌الوصول.

Dimensionهای کاندیدا: نوع تسهیلات/قرارداد؛ طبقه یا وضعیت مطالبات؛ مشتری/گروه مشتری در صورت وجود؛ ریالی/ارزی؛ نوع مبلغ (ناخالص، کسورات، خالص، پایه ذخیره، نرخ، ذخیره)؛ تاریخ مانده.

نکتهٔ باز: سلسله‌مراتب چندسطحی وضعیت مطالبات، رابطهٔ مانده ناخالص و خالص، و اینکه کدام ستون‌ها پایه/نرخ/ذخیره‌اند باید از workbook و تعاریف منبع تأیید شوند. نرخ و مبلغ ذخیره Metricهای متفاوت‌اند.

#### 7. مانده سپرده‌های دریافتی از مشتریان
کاندیداهای Metric: مانده سپرده، انواع سپرده، جمع مانده سپرده و نرخ‌های مرتبط.

Dimensionهای کاندیدا: نوع سپرده؛ ریالی/ارزی؛ نرخ/نوع نرخ؛ تاریخ مانده؛ Actual/Forecast در صورتی که ستون پیش‌بینی عددی وجود داشته باشد.

نکتهٔ ضد دوباره‌شماری: جمع سپرده‌ها با اجزای سپرده جمع نمی‌شود. مانده (Stock) از نرخ (Rate) جداست. هر Forecast عددی در این Header در دامنهٔ ذخیره است و باید از مانده واقعی تفکیک شود.

#### 8. اقلام زیر خط
کاندیداهای Metric: مبلغ تعهدات/ضمانت‌نامه‌ها و سایر اقلام خارج از ترازنامه که در جدول واقعاً عددگذاری شده‌اند.

Dimensionهای کاندیدا: تعهد بانک در برابر تعهد مشتری؛ نوع تعهد/ضمانت؛ وضعیت یا سررسید اگر صریحاً گزارش شده باشد؛ تاریخ اندازه‌گیری.

نکتهٔ باز: تفکیک تعهدات مشتریان و بانک و معنای ستون‌ها باید از ساختار واقعی جدول تأیید شود. این اقلام نباید بدون مبنای حسابداری به دارایی/بدهی ترازنامه تبدیل شوند.

### گروه C — درآمد، سرمایه‌گذاری و هزینه‌های تکمیلی (Headerهای ۹ تا ۱۵)

#### 9. اطلاعات حق‌الوکاله و کفایت سرمایه
کاندیداهای Metric: سهم بانک از درآمدهای مشاع؛ سهم سپرده‌گذاران؛ نرخ حق‌الوکاله اعلام‌شده؛ مبلغ حق‌الوکاله اعمال‌شده؛ مابه‌التفاوت سود قابل پرداخت؛ نسبت کفایت سرمایه.

Dimensionهای کاندیدا: نوع سهم/درآمد؛ نوع نرخ یا نسبت؛ دورهٔ اعمال/محاسبه؛ واحد و مبنای اندازه‌گیری.

نکته: مبلغ، نرخ و نسبت ماهیت‌های متفاوت دارند. وجود برآورد عددی در این Header مشمول قاعدهٔ Forecast/Plan بالاست.

#### 10. درآمد حاصل از تسهیلات اعطایی و سپرده‌گذاری
کاندیداهای Metric: درآمد انواع تسهیلات؛ درآمد سپرده‌گذاری نزد بانک‌ها؛ جایزه سپرده قانونی؛ درآمد اوراق بدهی و سایر درآمدهای مرتبط؛ متوسط نرخ سود هر طبقه در صورت گزارش.

Dimensionهای کاندیدا: نوع تسهیلات/قرارداد؛ نوع سپرده‌گذاری یا ابزار؛ ریالی/ارزی در صورت تصریح؛ نرخ در برابر مبلغ درآمد؛ دورهٔ جریان.

نکتهٔ ضد دوباره‌شماری: این جدول می‌تواند جزئیات درآمدی باشد که در صورت سود و زیان به‌صورت خلاصه آمده است. هر دو نمایش نباید بدون تعریف کاربرد مستقل، به‌عنوان دو ورودی قابل جمع استفاده شوند. ارتباط دقیق با ردیف‌های صورت سود و زیان نیازمند Mapping Rule و reconciliation است.

#### 11. خالص سود (زیان) سرمایه‌گذاری‌ها
کاندیداهای Metric: درآمد سرمایه‌گذاری؛ سود/زیان فروش سرمایه‌گذاری؛ سود/زیان ناشی از تعدیل ذخیره کاهش ارزش؛ جمع خالص سود/زیان سرمایه‌گذاری.

Dimensionهای کاندیدا: نوع سرمایه‌گذاری؛ نوع رویداد (درآمد، فروش، کاهش ارزش/برگشت ذخیره)؛ دوره؛ Actual/Forecast.

نکتهٔ ضد دوباره‌شماری: جمع کل با جزئیات جمع نمی‌شود. ارتباط این جدول با ردیف سود سرمایه‌گذاری صورت سود و زیان و جدول شرکت‌های سرمایه‌پذیر باید کنترل شود؛ درآمد سرمایه‌گذاری در جدول سرمایه‌پذیر الزاماً هم‌معنای سود فروش/درآمد کل این Header نیست.

#### 12. سایر درآمدها و هزینه‌های عملیاتی
کاندیداهای Metric: سایر درآمد عملیاتی؛ سایر هزینه عملیاتی؛ جمع درآمدها/هزینه‌ها و جمع خالص سایر درآمدها و هزینه‌های عملیاتی.

Dimensionهای کاندیدا: نوع درآمد یا هزینه؛ ماهیت عملیاتی؛ نقش جزئی/جمع؛ دوره و وضعیت Actual/Forecast.

نکتهٔ ضد دوباره‌شماری: درآمد و هزینه جدا هستند؛ جمع خالص با اجزای درآمد و هزینه هم‌زمان ورودی جمع‌پذیر نیست. برآورد عددی آینده در همین Header مشمول ذخیره‌سازی با وضعیت Forecast/Plan است.

#### 13. خالص سایر درآمدها و هزینه‌ها
کاندیداهای Metric: سایر درآمدها؛ سایر هزینه‌ها؛ خالص سایر درآمدها و هزینه‌ها.

Dimensionهای کاندیدا: نوع درآمد/هزینه و دوره.

نکتهٔ باز: هم‌پوشانی معنایی این Header با Header شمارهٔ ۱۲ و با ردیف‌های صورت سود و زیان باید از طریق ساختار جدول و معنای اقتصادی تعیین شود؛ تشابه لفظی کافی نیست. از ثبت دوبارهٔ یک مقدار اقتصادی در دو مسیر جلوگیری شود.

#### 14. هزینه‌های اداری و عمومی
کاندیداهای Metric: هزینه‌های اداری و عمومی و اجزای تفکیک‌شدهٔ آن‌ها، در صورت ارائه.

Dimensionهای کاندیدا: نوع هزینه؛ جزء/جمع؛ دوره؛ Actual/Forecast/Plan.

نکتهٔ ضد دوباره‌شماری: جمع هزینه با اجزای آن تکراری است. برآورد عددی داخل همین Header ذخیره می‌شود و از هزینهٔ تحقق‌یافته جدا می‌ماند.

#### 15. هزینه مالی
کاندیداهای Metric: هزینه تسهیلات دریافتی از بانک‌ها و مؤسسات اعتباری؛ جریمه اضافه‌برداشت؛ سایر هزینه‌های مالی؛ جمع هزینه مالی.

Dimensionهای کاندیدا: نوع هزینه مالی/منشأ تأمین مالی؛ جزء/جمع؛ دوره؛ Actual/Forecast/Plan.

نکتهٔ ضد دوباره‌شماری: جمع هزینه مالی با اجزای آن دوباره‌شماری نشود. ارتباط با ردیف هزینه مالی صورت سود و زیان به‌عنوان نمایش جزئی/خلاصه باید مشخص شود.

### گروه D — تقسیم سود و شرکت‌های سرمایه‌پذیر (Headerهای ۱۶ و ۱۷)

#### 16. برنامه شرکت در خصوص تقسیم سود
کاندیداهای Metric: سود/زیان انباشته پایان سال مالی گذشته؛ سود خالص سال مالی گذشته؛ سود سهام پیشنهادی هیئت‌مدیره؛ سود سهام مصوب مجمع؛ درصد تقسیم سود پیشنهادی برای سال جاری.

Dimensionهای کاندیدا: سال مالی مرجع؛ مرحله/وضعیت تصمیم (پیشنهادی هیئت‌مدیره یا مصوب مجمع)؛ مبلغ در برابر درصد.

نکته: پیشنهاد و مصوبه دو وضعیت متفاوت‌اند و نباید یکی جایگزین دیگری شود. سود انباشته یک مانده است، سود خالص جریان دوره و درصد تقسیم سود نسبت است. متن برنامه بدون مقدار عددی FinancialFact نیست؛ مقادیر عددی گزارش‌شده در این Header ذخیره می‌شوند.

#### 17. وضعیت شرکت‌های سرمایه‌پذیر
کاندیداهای Metric: درصد مالکیت؛ بهای تمام‌شده سرمایه‌گذاری؛ درآمد سرمایه‌گذاری؛ سال مالی شرکت سرمایه‌پذیر به‌عنوان زمینهٔ دوره‌ای/شناسهٔ مرجع، نه مبلغ مالی.

Dimensionهای کاندیدا: شرکت سرمایه‌پذیر؛ دوره/سال مالی شرکت سرمایه‌پذیر؛ نوع مقدار (درصد مالکیت، بهای تمام‌شده، درآمد سرمایه‌گذاری)؛ دوره گزارش بانک؛ در صورت وجود، وضعیت/ماهیت سرمایه‌گذاری.

نکتهٔ باز: نام شرکت سرمایه‌پذیر باید Dimension/شناسهٔ مرجع کنترل‌شده باشد، نه Metric جدید برای هر شرکت. توضیحات و برنامه‌های آتی متنی ذخیره نمی‌شوند؛ مقادیر عددی Forecast/Plan فقط در صورتی که در یکی از ستون‌های عددی همین Header منتشر شده باشند ذخیره می‌شوند. رابطهٔ درآمد سرمایه‌گذاری این جدول با Header شمارهٔ ۱۱ و ردیف‌های صورت سود و زیان باید از نظر مفهوم و دوره کنترل شود.

## موارد باز و معیار بسته‌شدن DB-DES-002

1. تأیید هویت ناشر/شرکت نمونهٔ Parsian از روی خود گزارش Markdown ممکن نیست؛ فایل گزارش فقط شاهد ساختار است. از آن برای انتساب قطعی شرکت یا ticker استفاده نشود.
2. برای جدول تسهیلات و ذخیره، سلسله‌مراتب طبقات، پایه ذخیره، نرخ و مبلغ ذخیره و رابطهٔ ناخالص/خالص باید با workbook واقعی و توضیحات مالک نهایی شود.
3. برای سپرده و اقلام زیر خط، نقش دقیق ستون‌ها، تاریخ مانده، نرخ‌ها و تفکیک تعهد مشتری/بانک نیازمند تأیید است.
4. جدول درآمد تسهیلات/سپرده‌گذاری، سرمایه‌گذاری، سایر درآمد/هزینه‌ها و صورت‌های مالی اصلی نمایش‌های هم‌پوشان دارند؛ نگاشت canonical و قواعد جلوگیری از ثبت دوباره باید برای موارد مشترک تعیین شود.
5. زمان‌مندی هر ستون باید با DB-DES-003 هماهنگ شود؛ مخصوصاً ستون‌های پیش‌بینی با افق‌های متفاوت، دوره‌های YTD، تاریخ‌های مانده و دورهٔ شرکت سرمایه‌پذیر.
6. تعریف Metricها و Dimensionها باید به حدی دقیق شود که کلید یکتایی FinancialFact در DB-DES-001 بدون اتکا به موقعیت سلول قابل اعمال باشد.
7. هیچ‌یک از موارد بالا با حدس بسته نمی‌شود. تا زمان رفع ابهام، ingestion گزارش دارای candidate مبهم طبق admission gate کل گزارش را متوقف/رد می‌کند.

## معیار پذیرش این گام

- گروه‌بندی معنایی اولیهٔ هر ۱۷ Header در چهار گروه موضوعی ثبت شد.
- کاندیداهای Metric و Dimension، نقش‌های زمانی/مقداری، و ریسک‌های double-counting مشخص شدند.
- تصمیم مالک دربارهٔ Forecast/Plan عددی داخل ۱۷ Header ثبت شد.
- این سند چارچوب طراحی موقت است، نه Metric Catalog نهایی یا مجوز اجرای ingestion.
- DB-DES-002 تا زمان رفع موارد باز و تأیید Mapping Ruleهای مبتنی بر workbook همچنان PARTIAL می‌ماند.

## منابع

- `database/reports/parsian_periodic_report_1.md` — گزارش بازرسی ساختار و محتوای گزارش دوره‌ای؛ نه خود workbook و نه اثبات هویت ناشر.
- `database/reports/PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md` و `database/reports/PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md` — شواهد ساختاری/مختصاتی نمونه، هر دو provisional در موارد تصریح‌شده.
- `database/dictionaries/header_dictionary.json` نسخهٔ 1.1 — ۱۷ Standard Database Header برای نمونهٔ گزارش دوره‌ای بانک.
- Architecture، بخش Financial-item identity and mapping contract — DB-DES-002.
- تصمیم مالک در گفتگوی 2026-11-15 دربارهٔ نگهداری Forecast/Plan عددی داخل ۱۷ Header.

## نگاشت ساختاری بانک: عنوان جدول به Standard Header — 2026-12-01

این نگاشت فقط لایهٔ ساختاری `عنوان خام/عنوان بخش → Standard Header` را ثبت می‌کند. شناسه‌های T و مختصات از `database/reports/PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md` و `database/reports/PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md` آمده‌اند؛ اینها candidateهای همان workbook هستند و تأیید Template نهایی یا هویت قطعی ناشر محسوب نمی‌شوند. تطبیق با واژه‌نامه بر اساس برابری مفهومی عنوان بخش انجام شده است؛ هیچ Metric از عنوان جدول استنتاج نمی‌شود.

| Candidate | مختصات عنوان | عنوان مشاهده‌شده در شواهد Parsian | Standard Header مصوب در دیکشنری | مرز ساختاری قابل اتکا |
|---|---|---|---|---|
| T01 | A8 | صورت سود و زیان | صورت سود و زیان | عنوان/هویت روشن؛ محدودهٔ ردیف و ستون بین auditها ناسازگار است. |
| T02 | A58 | صورت سود و زیان جامع | صورت سود و زیان جامع | عنوان روشن؛ خطای خروجی تاریخی مستقل باز است. |
| T03 | A77 | صورت وضعیت مالی | صورت وضعیت مالی | عنوان روشن؛ زیرجدول دارایی/حقوق مالکانه/بدهی در گزارش ساختاری ثبت شده است. |
| T04 | A128 | صورت تغییرات در حقوق مالکانه | صورت تغییرات در حقوق مالکانه | عنوان روشن؛ جدول roll-forward چندستونی است. |
| T05 | A174 | صورت جریان های نقدی | صورت جریان‌های نقدی | variant فاصله‌گذاری موجود در دیکشنری؛ عنوان خام حفظ شود. |
| T06 | A236 | مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول | مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک‌الوصول | variant نشانه‌گذاری مصوب؛ ستون‌های چندسطحی/وضعیت نیازمند تأیید منبع است. |
| T07 | A264 | مانده سپرده های دریافتی از مشتریان | مانده سپرده‌های دریافتی از مشتریان | variant نشانه‌گذاری مصوب. |
| T08 | A277 | اقلام زیر خط | اقلام زیر خط | بخش اصلی کاندید؛ header ثانویهٔ A297:D297 بیرون از محدودهٔ استخراج تأییدشدهٔ قبلی است. |
| T09 | A300 | اطلاعات حق الوکاله و کفایت سرمایه | اطلاعات حق‌الوکاله و کفایت سرمایه | variant فاصله‌گذاری؛ fill سرستون ترکیبی است. |
| T10 | A311 | درآمد حاصل از تسهيلات اعطايي و سپرده گذاري | درآمد حاصل از تسهیلات اعطایی و سپرده‌گذاری | variant فاصله‌گذاری؛ جدول درآمد و نرخ متوسط، Metricهای جداگانه می‌خواهند. |
| T11 | A334 | خالص سود (زیان) سرمایه گذاری ها | خالص سود (زیان) سرمایه‌گذاری‌ها | variant فاصله‌گذاری/نیم‌فاصله؛ عنوان ساختاری روشن. |
| T12 | A351 | وضعیت شرکتهای سرمایه پذیر | وضعیت شرکت‌های سرمایه‌پذیر | عنوان خام بدون فاصله‌گذاری معیار؛ با alias مصوب منطبق است. |
| T13 | A359 | ساير درآمدها و هزینه های عملياتي | سایر درآمدها و هزینه‌های عملیاتی | variant نوشتاری؛ زیربخش درآمد/هزینه با نشانگرهای سبز در شواهد ساختاری آمده است. |
| T14 | A374 | خالص ساير درآمدها و هزینه ها | خالص سایر درآمدها و هزینه‌ها | variant نوشتاری؛ هم‌پوشانی معنایی با T13 و صورت سود و زیان باز می‌ماند. |
| T15 | A384 | هزینه های اداری و عمومی | هزینه‌های اداری و عمومی | variant فاصله‌گذاری. |
| T16 | A393 | هزینه مالی | هزینه مالی | عنوان ساختاری روشن؛ هم‌پوشانی خلاصه/جزئیات باید در لایهٔ معنایی حل شود. |
| T17 | A403 | برنامه شرکت در خصوص تقسیم سود | برنامه شرکت در خصوص تقسیم سود | عنوان ساختاری روشن؛ مقدارها در یک جدول نقش‌های اقتصادی متفاوت دارند. |

### مرز اطمینان و temporal crosswalk

گزارش annotation موجود برای همان Parsian sample سرستون‌ها/سلول‌های خاکستری را در T01–T17 ثبت می‌کند، اما محدوده‌های جدول در artifactهای تاریخی با هم اختلاف دارند (برای نمونه، گسترهٔ T01 و T03 و چند ستون دیگر). بنابراین این crosswalk فقط انتساب عنوان را تثبیت می‌کند؛ محدودهٔ کامل جدول، header/body/footer و استخراج هر سلول تا تطبیق hash-linked workbook باید provisional بماند. به `database/reports/PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md` به‌عنوان تأیید bounds نهایی استناد نشود.

برای آنکه شاهد مکانیِ موجود قابل استفاده بماند، جدول زیر عین مختصات ثبت‌شده در بخش 3 همان annotation map را به‌عنوان **یک نسخهٔ audit candidate** خلاصه می‌کند. این مختصات با برخی bounds گزارش `PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md` سازگار نیست؛ پس به‌عنوان production Template یا extract instruction به کار نرود.

| Candidate | بازهٔ گزارش‌شده در annotation map | headerهای گزارش‌شده | سلول/ردیف‌های خاکستری گزارش‌شده |
|---|---|---|---|
| T01 | 8–57 | A10:E11 | B,D ردیف‌های 13–31، 33–34، 36–42 |
| T02 | 58–76 | A60:E61 | B,D ردیف 62 و 64–68 |
| T03 | 77–127 | A79:E80 | B:C ردیف‌های 82–94، 97–107، 109–119 |
| T04 | 128–173 | A130:L130 | B:L ردیف‌های 153–165 |
| T05 | 174–235 | A176:E177 | B,D ردیف‌های 179–181، 183–190، 192–213 |
| T06 | 236–263 | A238:K239 | C,E,G,I ردیف‌های 240–242، 245–253 |
| T07 | 264–276 | A266:F267 | C ردیف‌های 269–275 |
| T08 | 277–299 | A279:F279؛ header ثانویه A297:D297 | B ردیف‌های 280–283 |
| T09 | 300–310 | A302:D302 | C ردیف‌های 303–308 |
| T10 | 311–333 | A313:G313 | D ردیف‌های 315–332 |
| T11 | 334–350 | A336:D336 | C ردیف‌های 337–339 |
| T12 | 351–358 | A353:K354 | G:I ردیف‌های 355–358 |
| T13 | 359–373 | A361:C361 | C363، C365، C367 |
| T14 | 374–383 | A376:C376 | C377:C378 |
| T15 | 384–392 | A386:C386 | C387 |
| T16 | 393–402 | A395:C395 | C396:C398 |
| T17 | 403–411 | A404:E404 | A405:E405 |

تعارض مختصات به‌ویژه در A1 rangeها، header/data rows و برخی ستون‌های extraction است؛ هر دو artifact دربارهٔ همان sample تاریخی‌اند اما worksheet XML hash مشترک و قابل بازتولید در checkout موجود نیست. تصمیم قطعی دربارهٔ اینکه کدام نسخهٔ coordinate درست است، از متن‌های متعارض به‌تنهایی ممکن نیست.

Temporal interpretation هم در سطح هر مقدار/ستون می‌ماند:

| نقش منبع | نگاشت زمانی مجاز | قاعدهٔ پذیرش |
|---|---|---|
| مانده در تاریخ مشخص، از جمله دارایی/بدهی، مانده تسهیلات/سپرده و مانده آغاز/پایان roll-forward | `INSTANT`; شروع=پایان همان تاریخ؛ بدون `duration_basis` | تاریخ واقعی باید در header/ساختار روشن باشد. |
| جریان دوره‌ای که منبع یا header معتبر آن را تجمعی از ابتدای سال مالی می‌داند | `DURATION`, `YTD` در سطح همان Fact | تقویم شروع سال مالی از منبع معتبر همان شرکت؛ YTD به Stock تعمیم داده نمی‌شود. |
| جریان با دورهٔ مستقل که صریحاً گزارش شده | `DURATION`, `STANDALONE` در سطح همان Fact | فقط وقتی منبع استقلال دوره را اثبات کند؛ از شمارهٔ فصل یا تفاضل نتیجه‌گیری نمی‌شود. |
| ستون مقایسه‌ای | دورهٔ واقعی‌ای که ستون توصیف می‌کند + `COMPARATIVE` context؛ نسخهٔ منتشرکننده همان ReportVersion حاضر | انتشار نسخه زمان PIT دسترسی است؛ مقدار مقایسه‌ای جایگزین یا تکمیل خودکار Primary نمی‌شود. |
| Forecast/Plan عددی داخل یکی از ۱۷ Header | period واقعی/افق ستون به‌همراه value role جدا از Actual | متن آینده‌نگر بدون مقدار عددی FinancialFact نیست؛ دورهٔ مبهم موجب توقف کل گزارش است. |

این جدول در هماهنگی با قرارداد DB-DES-003 و Architecture است: یک ReportVersion می‌تواند هم‌زمان Factهای INSTANT، جریان YTD، comparative و forecast با FinancialPeriodهای متفاوت داشته باشد. یک دورهٔ اصلی Report به همهٔ Facts تحمیل نمی‌شود؛ YTD، comparative، restatement و PIT جایگزین یکدیگر نیستند.

**نتیجهٔ این گام:** mapping عنوان ۱۷ بخش به ۱۷ Standard Header در سطح نمونهٔ ساختاری تکمیل شد؛ mapping ردیف/ستون به Metric/Dimension و تأیید Template تکمیل نشده است. DB-DES-002 و DB-STD-003 همچنان PARTIAL هستند. منبع workbook در checkout حاضر موجود نیست و هیچ فایل Excel یا داده‌ای تغییر نکرد.



---

### Absorbed: BANK_SAMAN_DEPOSITS_METRIC_CATALOGUE_DRAFT.md

# بانک سامان — فهرست اولیه Metricهای بخش سپرده‌ها

**شناسه سند:** BANK-SAMAN-DEPOSITS-METRIC-CATALOGUE-DRAFT  
**تاریخ:** 2026-11-09  
**وضعیت:** پیش‌نویس فنی؛ مبنای ادامه تحلیل است، اما هنوز استاندارد اجرایی یا تأیید نهایی مالک نیست.  
**نمونه مبنا:** `excel/saman.xlsx`، شیت `Recovered_Sheet1`، محدوده اصلی `A62:L80`  
**شواهد موجود:** `dbReports/BANK_MONTHLY_SAMAN_DATA_INVENTORY_DRAFT.md`، به‌ویژه ردیف‌های 19 و 22 تا 36 جدول موجودی و بخش «ویژگی‌های داده، هم‌پوشانی و دوباره‌شماری».

---

## 1. هدف و حدود

هدف، تشخیص Metricهای مستقل بخش سپرده‌ها، تفکیک Dimensionها از Metricها، و مشخص‌کردن نقش ستون‌های مانده، گردش، اصلاح و هزینه سود است.

این تصمیم فقط به جدول سپرده‌های گزارش ماهانه نمونه بانک سامان مربوط است. به سایر بانک‌ها یا گزارش‌های فصلی تعمیم داده نمی‌شود. این سند طراحی نهایی schema دیتابیس یا استاندارد اجرایی استخراج نیست.

## 2. شواهد پایه

- جدول اصلی وضعیت سپرده‌ها در محدوده A62:L80 قرار دارد.
- ردیف‌های A65:A79 شامل ۱۵ عنوان تفصیلی سپرده‌اند؛ ردیف 80 جمع گزارش‌شده است.
- واحد بخش طبق موجودی منبع، میلیون ریال است.
- ستون‌های B:G به مانده و عملیات سپرده مربوط‌اند؛ ستون‌های H:L هزینه سود سپرده را گزارش می‌کنند.
- C ستون اصلاحات مانده است؛ I ستون اصلاحات هزینه سود است.
- در موجودی منبع، E و F به‌ترتیب دریافت و تسویه طی دوره معرفی شده‌اند.
- H:J الگوی هزینه تجمعی/YTD و اصلاح آن را دارند؛ K هزینه ماهانه و L هزینه تجمعی تا پایان ماه جاری است.
- طبق توضیح و کنترل مستقیم مالک، ستون D مقدار اصلاح‌شده و معیار اصلی برای مانده آغاز دوره است. برابری D65:D79 با B65:B79 در برخی/همه ردیف‌ها به معنی بی‌اعتباری D نیست؛ در موارد بدون اصلاح، مقدار اصلاح‌شده می‌تواند با مقدار اولیه برابر باشد.
- جمع ردیف 80 کنترل/جمع ردیف‌های 65 تا 79 است؛ با ریزها نباید دوباره جمع شود.
- خلاصه A58 با ستون‌های هزینه سود H:L در ردیف‌های A65:A79 و جمع A80 هم‌پوشانی دارد.

## 3. Metricهای پیشنهادی

در این مرحله چهار Metric مستقل قابل تشخیص است. این‌ها Metricهای پایه‌اند؛ دوره، زمان اندازه‌گیری، اصلاح و نوع سپرده به‌تنهایی Metric جدید ایجاد نمی‌کنند.

| شناسه پیشنهادی | نام canonical فارسی | تعریف | ماهیت | ستون‌های منبع |
|---|---|---|---|---|
| `deposit_balance` | مانده سپرده‌ها | مبلغ سپرده‌های مشتریان در نقطه زمانی مشخص | Stock | D (مانده آغاز دوره پس از اصلاح) و G (مانده پایان دوره)؛ B مقدار اولیه و C اصلاح آن هستند |
| `deposit_receipt_amount` | مبلغ سپرده‌های دریافتی | مبلغی که گزارش به‌عنوان دریافت سپرده طی دوره نشان می‌دهد | Flow | E |
| `deposit_settlement_amount` | مبلغ سپرده‌های تسویه‌شده | مبلغی که گزارش به‌عنوان تسویه سپرده طی دوره نشان می‌دهد | Flow | F |
| `deposit_interest_expense` | هزینه سود سپرده‌ها | هزینه سود منتسب به سپرده‌ها در بازه گزارش | Flow؛ ماهانه یا YTD | H، J، K، L؛ I نقش اصلاحی دارد |

### 3.1 نکات تفکیک

- مانده سپرده و دریافت/تسویه سپرده مفاهیم متفاوت‌اند؛ حتی اگر از نظر حسابی به هم مرتبط باشند، Metricهای جدا هستند.
- دریافت و تسویه دو جریان مستقل‌اند. علامت خام هر ستون باید حفظ شود؛ از روی مثبت/منفی بودن، جهت اقتصادی دوباره تفسیر نشود.
- هزینه سود سپرده Metric هزینه‌ای مستقل از مانده و گردش سپرده است.
- هزینه سود ماهانه و YTD یک Metric با مبنای زمانی متفاوت‌اند.
- C و I در این مرحله Metric مستقل نیستند؛ تعدیل مقدار پایه متناظرند.
- D مقدار اصلاح‌شده و معیار اصلی مانده آغاز دوره است؛ B مقدار پیش از اصلاح و C جزء اصلاحی مرتبط با آن‌اند. برابر بودن B و D در یک ردیف یعنی در مقدار نهایی تفاوتی ایجاد نشده، نه اینکه D نامعتبر باشد.
- J مقدار اصلاح‌شده هزینه سود تجمعی است و معیار اصلی این مقدار است؛ H مقدار پیش از اصلاح و I جزء اصلاحی آن است.

## 4. نگاشت پیشنهادی ستون‌ها و وضعیت اطمینان

| ستون | برخورد پیشنهادی | تفسیر/نقش | وضعیت |
|---|---|---|---|
| B | `deposit_balance` | مانده آغاز دوره پیش از اصلاح | مقدار اولیه؛ برای ردیابی و کنترل حفظ می‌شود، اما معیار اصلی مقدار نهایی نیست |
| C | مرتبط با `deposit_balance` | اصلاح مانده آغاز دوره | جزء اصلاحی؛ نباید جداگانه با D جمع یا به‌عنوان مانده مستقل تحلیل شود |
| D | `deposit_balance` | مانده آغاز دوره پس از اصلاح | **معیار اصلی و مقدار canonical**؛ حتی اگر در ردیفی با B برابر باشد |
| E | `deposit_receipt_amount` | دریافت سپرده طی دوره | بر اساس موجودی منبع |
| F | `deposit_settlement_amount` | تسویه سپرده طی دوره | بر اساس موجودی منبع؛ قاعده علامت و تعریف دقیق «تسویه» باز است |
| G | `deposit_balance` | مانده سپرده در نقطه پایان دوره | پیشنهادی بر اساس ساختار موجودی؛ تاریخ دقیق نقطه باید با سرستون workbook کنترل شود |
| H | `deposit_interest_expense` | هزینه سود تجمعی پیش از اصلاح | مقدار اولیه؛ برای ردیابی و کنترل حفظ می‌شود، نه معیار اصلی مقدار نهایی |
| I | مرتبط با `deposit_interest_expense` | اصلاح هزینه سود تجمعی | جزء اصلاحی؛ نباید جداگانه با J جمع یا به‌عنوان هزینه مستقل تحلیل شود |
| J | `deposit_interest_expense` | هزینه سود تجمعی پس از اصلاح | **معیار اصلی و مقدار canonical** برای YTD تا تاریخ درج‌شده در سرستون |
| K | `deposit_interest_expense` | هزینه سود طی ماه گزارش | جریان یک‌ماهه |
| L | `deposit_interest_expense` | هزینه سود تجمعی تا پایان ماه جاری | YTD جاری |

**قاعده مقدار اصلاح‌شده:** با توضیح مستقیم مالک، D معیار مانده آغاز دوره پس از اصلاح است. شرکت مقدار پیش از اصلاح را در B نگه می‌دارد، اصلاح را در C نشان می‌دهد و مقدار نهایی اصلاح‌شده را در D درج می‌کند. اگر D با B برابر باشد، معنایش این است که اصلاحی مقدار نهایی را تغییر نداده یا مقدار نهایی برابر مقدار اولیه مانده است؛ این برابری دلیل کنارگذاشتن D نیست. همین الگو برای H/I/J در هزینه سود تجمعی برقرار است: J معیار مقدار اصلاح‌شده است. در هر دو مورد، مقدار اولیه و جزء اصلاحی برای ردیابی/کنترل قابل حفظ‌اند، اما نباید همراه مقدار نهایی به‌عنوان مقادیر مستقل اقتصادی جمع یا تحلیل شوند.

## 5. Dimensionهای پیشنهادی

### 5.1 بُعد اصلی: نوع/محصول سپرده

شناسه پیشنهادی: `deposit_product_type`

ردیف‌های A65:A79 طبقه‌بندی‌های منبع‌اند و باید به‌عنوان اعضای این بُعد حفظ شوند. نمونه عناوین شامل سپرده قرض‌الحسنه جاری، قرض‌الحسنه پس‌انداز، کوتاه‌مدت، کوتاه‌مدت ویژه، بلندمدت با سررسیدهای یک تا پنج سال، گواهی سپرده ویژه سرمایه‌گذاری عام و «سایر» است.

عنوان خام هر ردیف باید حفظ شود. «سایر» A79 یک عضو تجمیعی است و نباید به اجزای فرضی شکسته شود.

### 5.2 ویژگی‌های قابل استخراج از عنوان، با احتیاط

در بعضی عنوان‌ها، ریالی/ارزی بودن یا مدت/سررسید صریحاً ذکر شده است. این اطلاعات می‌توانند در آینده به Dimensionهای مستقل مانند ارز یا سررسید تبدیل شوند؛ اما در این پیش‌نویس، برای جلوگیری از تجزیه نادرست عنوان‌های ترکیبی، فقط به‌عنوان ویژگی‌های صریح عنوان منبع ثبت می‌شوند.

- فقط وقتی عنوان منبع صریحاً «ارزی» یا «ریالی» دارد، همین ویژگی قابل ثبت است.
- فقط وقتی مدت یک‌ساله تا پنج‌ساله صریح است، همان مدت قابل ثبت است.
- برای عنوان‌هایی که ارز یا مدت را مشخص نمی‌کنند، مقدار نباید حدس زده شود.
- نام‌های عمومی «کوتاه‌مدت»، «بلندمدت» و «سایر» نباید به جزئیات اعلام‌نشده گسترش یابند.

## 6. خلاصه‌ها و جمع‌های کنترلی

- A80 جمع گزارش‌شده ردیف‌های تفصیلی A65:A79 است؛ کنترل هر ستون باید با جمع همان ستون از ردیف‌های تفصیلی انجام شود.
- A58 خلاصه هزینه سود سپرده‌هاست و با H:L ردیف‌های A65:A79 و جمع A80 هم‌پوشانی دارد.
- در تحلیل یا مصرف داده، هزینه سود خلاصه A58 و هزینه سود تفصیلی H:L نباید هم‌زمان به‌عنوان دو هزینه مستقل جمع شوند.
- داده تفصیلی سپرده‌ها مبنای اصلی است؛ A58 و A80 برای کنترل و تطبیق حفظ می‌شوند.
- اگر اختلافی میان A58 و جمع هزینه سود تفصیلی وجود داشته باشد، نباید با تغییر خودکار داده‌ها پنهان شود.
- اینکه مقادیر کنترلی در آینده جداگانه ذخیره شوند یا فقط نتیجه اعتبارسنجی نگهداری شود، هنوز تعیین نشده است.

## 7. مرزبندی با سایر بخش‌ها

- A12 «درآمد سپرده‌گذاری» درآمدی است که بانک از سپرده‌گذاری نزد بانک‌ها گزارش می‌کند؛ با هزینه سودی که بانک بابت سپرده‌های دریافتی از مشتریان می‌پردازد یکی نیست.
- سپرده‌های A37:A40 سپرده‌گذاری بانک نزد سایر بانک‌ها و دارایی/مانده بانک هستند؛ با سپرده‌های دریافتی از مشتریان A65:A79 یک موضوع نیستند.
- A84:A86 هزینه‌های مالی تسهیلات دریافتی از بانک‌ها/مؤسسات و سایر هزینه‌های مالی‌اند؛ نباید بدون شواهد در `deposit_interest_expense` ادغام شوند.
- A59 خلاصه «هزینه‌های مالی» است و با A84:A86 هم‌پوشانی احتمالی دارد؛ این رابطه خارج از دامنه تصمیم حاضر است و جداگانه بررسی می‌شود.

## 8. تصمیم ثبت‌شده

**شناسه تصمیم:** SAM-M-011  
**تاریخ:** 2026-11-09  
**وضعیت:** پیش‌نویس فنی مبنای ادامه کار؛ نه تأیید نهایی مالک و نه مجوز پیاده‌سازی.

**تصمیم اولیه SAM-M-011:** چهار Metric پایه `deposit_balance`، `deposit_receipt_amount`، `deposit_settlement_amount` و `deposit_interest_expense` و Dimension نوع/محصول سپرده تعیین شدند. خلاصه A58 و جمع A80 نقش کنترل/تطبیق دارند و با جزئیات دوباره‌شماری نمی‌شوند. بخش مربوط به ستون D در این تصمیم، با تصمیم بعدی SAM-M-012 اصلاح شده است.

**دلایل:** تفکیک Stock از Flow، جداسازی هزینه سود از مانده و گردش سپرده، حفظ جزئیات انواع سپرده، و جلوگیری از دوباره‌شماری خلاصه و اجزا. نگاشت D بر اساس توضیح مستقیم مالک در تصمیم SAM-M-012 تعیین تکلیف شد.

**دامنه اثر:** فقط تحلیل مفهومی جدول سپرده‌های A62:L80 در گزارش ماهانه نمونه بانک سامان و رابطه آن با A58 و A80.

**قابلیت بازبینی:** این تصمیم قابل اصلاح است. اگر کنترل مستقیم workbook یا مدرک معتبر بعدی معنای ستون یا Metricها را تغییر دهد، تصمیم جدید با شناسه جدید ثبت و به SAM-M-011 ارجاع می‌شود؛ سابقه این تصمیم حذف یا بی‌صدا بازنویسی نمی‌شود.

### 8.1 تصمیم تکمیلی مالک — SAM-M-012

**وضعیت:** [x] تأییدشده توسط مالک؛ این تصمیم بخش مربوط به مقدارهای اصلاح‌شده در SAM-M-011 را اصلاح می‌کند.

- در ساختار مقدار اولیه + اصلاحات + مقدار اصلاح‌شده، مقدار اصلاح‌شده معیار اصلی استخراج و استفاده است.
- در جدول سپرده‌ها، D معیار مانده آغاز دوره پس از اصلاح و J معیار هزینه سود تجمعی پس از اصلاح است.
- B و H مقدارهای اولیه و C و I اجزای اصلاحی‌اند؛ برای ردیابی و کنترل حفظ می‌شوند، اما با D و J دوباره‌شماری نمی‌شوند.
- برابر بودن مقدار اصلاح‌شده با مقدار اولیه در یک ردیف معتبر است و نباید باعث کنارگذاشتن ستون اصلاح‌شده شود.
- این قاعده به‌عنوان اصل عمومی استاندارد مادر در BANK-M-010 ثبت شده است.

## 9. موارد باز

1. کنترل مستقیم متن دقیق سرستون‌های B:G و H:L و تاریخ‌های نقطه‌ای/دوره‌ای آن‌ها در workbook.
2. تعیین قاعده علامت و تعریف دقیق «تسویه» در ستون F.
3. تعیین علت، دامنه و دوره اثر اصلاحات C و I؛ این موضوع نباید مانع استفاده از D و J به‌عنوان مقادیر اصلاح‌شده شود.
4. تأیید رابطه هزینه سود خلاصه A58 با جزئیات H:L و جمع A80، فراتر از هم‌پوشانی مفهومی.
5. تعیین اینکه کنترل‌های A58 و A80 فقط در مرحله validation مصرف شوند یا به‌صورت control observation نیز نگهداری شوند.
6. تعیین اینکه ویژگی‌های ریالی/ارزی و مدت/سررسید در مدل عمومی به Dimensionهای مستقل تبدیل شوند یا به‌عنوان ویژگی‌های طبقه محصول باقی بمانند.

## 10. تاریخچه

- **2026-11-09 — SAM-M-011:** چهار Metric پایه برای جدول سپرده‌های سامان و Dimension پیشنهادی نوع/محصول سپرده تدوین شد. در نسخه اولیه، ستون D به‌اشتباه مسدود شد؛ این بخش با تصمیم SAM-M-012 اصلاح شد. نقش اصلاحات، خلاصه A58 و جمع A80 از Metric مستقل تفکیک شد.
- **2026-11-09 — SAM-M-012:** با توضیح مالک، مقدارهای دارای عنوان «اصلاح‌شده» معیار اصلی استخراج و استفاده هستند. در جدول سپرده‌ها D مقدار اصلاح‌شده مانده آغاز دوره و J مقدار اصلاح‌شده هزینه سود تجمعی است؛ B/H مقدار اولیه و C/I اجزای اصلاحی‌اند و با مقدار نهایی دوباره‌شماری نمی‌شوند. برابری مقدار اولیه و اصلاح‌شده در یک ردیف معتبر است. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.



---

### Absorbed: BANK_SAMAN_LOANS_METRIC_CATALOGUE_DRAFT.md

# بانک سامان — فهرست اولیه Metricهای بخش تسهیلات

**شناسه سند:** BANK-SAMAN-LOANS-METRIC-CATALOGUE-DRAFT  
**تاریخ:** 2026-11-09  
**وضعیت:** پیش‌نویس فنی؛ برای ادامه طراحی مبناست، اما هنوز استاندارد اجرایی یا تأیید نهایی مالک نیست.  
**نمونه مبنا:** `excel/saman.xlsx`، شیت `Recovered_Sheet1`، محدوده `A17:L33`  
**شواهد جزئی:** `dbReports/saman_reply_1.md`، به‌ویژه بخش‌های 2 تا 10.

---

## 1. هدف و حدود این تصمیم

این سند نخستین اعمال عملی اصول Metric/Dimension بر یک بخش واقعی از گزارش ماهانه بانک سامان است. هدف، تشخیص سنجه‌های مستقل از ابعاد، مشخص‌کردن نقش ستون‌های زمانی و اصلاحی، و جلوگیری از دوباره‌شماری است.

این تصمیم فقط به بخش تسهیلات نمونه سامان مربوط است. نام‌ها و شناسه‌های پیشنهادی باید در نمونه‌های دیگر بانک‌ها و گزارش‌های دیگر اعتبارسنجی شوند. این سند به‌تنهایی فهرست جامع Metricهای بانکی یا طراحی schema دیتابیس نیست.

## 2. شواهد پایه از workbook

- عنوان بخش: «وضعیت تسهیلات اعطایی» (A17).
- واحد اعلام‌شده برای همه مبالغ این بخش: میلیون ریال (A18).
- ردیف‌های داده: A20:A32؛ ردیف 33 جمع گزارش‌شده است.
- B تا G مربوط به مانده و جریان تسهیلات‌اند.
- H تا L مربوط به درآمد تسهیلات‌اند.
- C و I ستون‌های «اصلاحات» هستند؛ D و J مقادیر اصلاح‌شده را نشان می‌دهند.
- دوره K یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰ است. H و J تا ۱۴۰۵/۰۶/۳۱ و L تا پایان ماه جاری‌اند.
- تاریخ دقیق شروع سال مالی و روز آغاز دوره یک‌ماهه در این بخش تصریح نشده است.
- روابط عددی D=B+C، G=D+E+F، J=H+I و L=J+K در تمام ردیف‌های 20 تا 33 برقرارند؛ این روابط به‌تنهایی قواعد حسابداری را اثبات نمی‌کنند.
- ردیف جمع 33 با جمع ردیف‌های 20 تا 32 تطبیق دارد و درآمد خلاصه A11 نیز با H:L ردیف 33 برابر است.

## 3. فهرست Metricهای پیشنهادی

چهار Metric مستقل برای بخش تسهیلات تشخیص داده می‌شود. شناسه‌ها canonical و مستقل از عنوان فارسی workbook هستند.

| شناسه پیشنهادی | نام canonical فارسی | تعریف | ماهیت | ستون‌های منبع |
|---|---|---|---|---|
| `loan_balance` | مانده تسهیلات | مبلغ مانده تسهیلات در تاریخ/نقطه اندازه‌گیری مشخص | Stock | B، D، G |
| `loan_disbursement_amount` | مبلغ تسهیلات اعطایی | مبلغ تسهیلات اعطاشده طی بازه گزارش | Flow | E |
| `loan_collection_amount` | مبلغ تسهیلات وصولی | مبلغی که گزارش تحت عنوان وصولی تسهیلات طی بازه نشان می‌دهد | Flow | F |
| `loan_income` | درآمد تسهیلات | مبلغ درآمدی که گزارش در جدول تسهیلات به این عنوان گزارش می‌کند | Flow؛ ماهانه یا YTD | H، J، K، L |

### 3.1 دلیل تفکیک

- مانده، اعطا، وصول و درآمد چهار مفهوم اقتصادی/عملیاتی متفاوت‌اند؛ بنابراین Metricهای جداگانه‌اند.
- مانده ابتدا و انتهای دوره، دو مشاهده زمانی از یک Metric هستند؛ Metric جدید ایجاد نمی‌کنند.
- مبلغ اعطا و مبلغ وصول، حتی اگر در یک رابطه محاسباتی مانده حضور داشته باشند، یک Metric نیستند.
- درآمد ماهانه و درآمد تجمعی YTD یک Metric هستند که مبنای زمانی متفاوت دارند.
- «اصلاحات» ستون C یا I، در این مرحله Metric مستقل تلقی نمی‌شود؛ مقدار تعدیل مربوط به Metric پایه است و باید به آن و مقدار/دوره مربوط متصل بماند.

## 4. مشخصات مقدار و نگاشت ستون‌ها

| ستون | Metric | نقش مقدار | مبنای زمانی | وضعیت/قید |
|---|---|---|---|---|
| B | `loan_balance` | مانده ابتدای ماه، پیش از اصلاح | نقطه‌ای در ابتدای دوره | تاریخ دقیق نقطه در منبع نیامده است |
| C | `loan_balance` | مقدار اصلاح مانده ابتدای ماه | تعدیل مقدار پایه | ماهیت حسابداری و علت دقیق اصلاح هنوز قطعی نیست |
| D | `loan_balance` | مانده ابتدای ماه پس از اصلاح | نقطه‌ای در ابتدای دوره | برابر B+C در داده مشاهده‌شده |
| E | `loan_disbursement_amount` | مبلغ اعطای تسهیلات | جریان طی دوره | شروع دقیق بازه از این بخش معلوم نیست |
| F | `loan_collection_amount` | مبلغ وصولی گزارش‌شده | جریان طی دوره | علامت خام حفظ شود؛ قاعده علامت هنوز تأیید نشده است |
| G | `loan_balance` | مانده پایان دوره | نقطه‌ای در ۱۴۰۵/۰۷/۳۰ | برابر D+E+F در داده مشاهده‌شده |
| H | `loan_income` | درآمد تجمعی پیش از اصلاح | YTD تا ۱۴۰۵/۰۶/۳۱ | مبنای سال مالی باید از قرارداد دوره مشخص شود |
| I | `loan_income` | مقدار اصلاح درآمد تجمعی | تعدیل مقدار پایه | علت و دامنه اصلاح هنوز قطعی نیست |
| J | `loan_income` | درآمد تجمعی پس از اصلاح | YTD تا ۱۴۰۵/۰۶/۳۱ | برابر H+I در داده مشاهده‌شده |
| K | `loan_income` | درآمد ماه گزارش | جریان یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰ | مقدار مستقل همان ماه |
| L | `loan_income` | درآمد تجمعی تا پایان ماه جاری | YTD تا ۱۴۰۵/۰۷/۳۰ | برابر J+K در داده مشاهده‌شده |

**قاعده انتخاب مقدار اصلاح‌شده (BANK-M-010):** D معیار اصلی مانده ابتدای دوره پس از اصلاح و J معیار اصلی درآمد تجمعی پس از اصلاح است. B و H مقدارهای پیش از اصلاح و C و I اجزای اصلاحی‌اند؛ برای ردیابی/کنترل حفظ می‌شوند، اما با D و J به‌عنوان مقادیر مستقل قابل‌جمع نیستند. اگر مقدار اصلاح‌شده با مقدار اولیه برابر باشد، مقدار اصلاح‌شده همچنان معیار است. مدل ذخیره‌سازی دقیق رابطه و provenance هنوز تعیین نشده است.

## 5. Dimensionها و طبقه‌بندی ردیف‌ها

### 5.1 بُعد پیشنهادی نوع تسهیلات

برای ردیف‌هایی که عنوانشان صریحاً نوع/محصول تسهیلات را نشان می‌دهد، Dimension پیشنهادی `loan_product_type` است:

- فروش اقساطی — A20
- جعاله — A21
- مرابحه — A22
- اجاره به شرط تملیک — A23
- سلف — A24
- مضاربه — A25
- مشارکت مدنی — A26
- خرید دین — A27
- تسهیلات قرض‌الحسنه — A31

این عناوین Dimension member هستند، نه Metric مستقل.

### 5.2 ردیف‌های نیازمند نگاشت محتاطانه

| ردیف | عنوان منبع | برخورد فعلی | علت |
|---|---|---|---|
| A28 | بدهکاران بابت اعتبارات اسنادی پرداخت‌شده | عنوان خام حفظ؛ نگاشت canonical مسدود | معلوم نیست درآمد مربوط سود، کارمزد، بازیافت طلب یا ماهیت دیگری است |
| A29 | بدهکاران بابت ضمانت‌نامه‌های پرداخت‌شده | عنوان خام حفظ؛ نگاشت canonical مسدود | ماهیت اقتصادی از عنوان به‌تنهایی روشن نیست |
| A30 | تسهیلات ارزی | طبقه منبع حفظ؛ Dimension نهایی تعیین نشود | این عنوان ارزی‌بودن را نشان می‌دهد، نه ارز مشخص؛ نباید دلار/یورو یا Dimension ارز را استنتاج کرد |
| A32 | سایر تسهیلات | عضو تجمیعی «سایر» حفظ شود؛ breakdown ساخته نشود | اجزای تشکیل‌دهنده در این گزارش افشا نشده‌اند |

ردیف‌های A28 و A29 در جدول منبع زیر ستون‌های درآمد تسهیلات قرار دارند و مقادیرشان در جمع درآمد گزارش آمده است. بنابراین برای بازنمایی وفادار به منبع، مقادیر H:L آن‌ها فعلاً زیر Metric گزارش‌شده `loan_income` باقی می‌ماند؛ اما طبقه‌بندی اقتصادی دقیق و Dimension canonical آن‌ها باز است. این تمایز مانع از آن می‌شود که ساختار گزارش را با ماهیت اقتصادی قطعی اشتباه بگیریم.

## 6. جمع‌ها و سطوح خلاصه

- A33 / B33:L33 جمع گزارش‌شده ردیف‌های A20:A32 است؛ نقش آن **کنترل/تطبیق** است، نه یک قلم تفصیلی مستقل که همراه اجزا جمع شود.
- A11:F11 خلاصه درآمد تسهیلات است و با جمع تفصیلی H33:L33 برابر است.
- داده تفصیلی ردیف‌های 20 تا 32 مبنای اصلی Metricهای عملیاتی این بخش است.
- جمع A33 و خلاصه A11 باید دست‌کم هنگام ingestion برای کنترل خوانده شوند؛ اینکه به‌عنوان control observation جداگانه در DB ذخیره شوند یا فقط نتیجه validation نگهداری شود، هنوز تصمیم‌گیری نشده است.
- اختلاف احتمالی جمع جزئیات با جمع گزارش‌شده نباید با تغییر خودکار مقادیر پنهان شود.

## 7. قواعدی که فعلاً نباید قطعی فرض شوند

1. علامت منفی ستون F نباید خودکار به مقدار مثبت تبدیل شود. مقدار خام و علامت آن حفظ می‌شود تا قاعده وصولی روشن شود.
2. رابطه G=D+E+F یک رابطه عددی مشاهده‌شده است؛ تا تأیید معنای حسابداری و علامت F، فقط کنترل سازگاری است.
3. ستون‌های C و I به‌عنوان تعدیل مقادیر پایه شناخته می‌شوند، اما علت، دوره اثر و نحوه ثبت نهایی آن‌ها هنوز باز است.
4. ردیف‌های A28 و A29 نباید بدون شواهد به کارمزد، سود تسهیلات یا بازیافت مطالبات تبدیل شوند.
5. ردیف A30 به معنی وجود اطلاعات تفصیلی به تفکیک ارز نیست.
6. ردیف A32 نباید به اجزای فرضی شکسته شود.
7. واحد «میلیون ریال» فقط برای همین بخش از این workbook مستند است و به سایر بخش‌های گزارش تعمیم داده نمی‌شود.

## 8. تصمیم ثبت‌شده و قابلیت بازبینی

**شناسه تصمیم:** SAM-M-010  
**تاریخ:** 2026-11-09  
**تصمیم‌گیر فنی:** مسئول طراحی فنی، بر اساس اختیار واگذارشده از سوی مالک  
**وضعیت:** پیش‌نویس فنی مبنای ادامه کار؛ نه تأیید نهایی مالک و نه مجوز پیاده‌سازی.

**تصمیم:** برای بخش تسهیلات سامان چهار Metric پایه `loan_balance`، `loan_disbursement_amount`، `loan_collection_amount` و `loan_income` در نظر گرفته می‌شوند. D و J به‌عنوان مقدارهای اصلاح‌شده معیار اصلی‌اند؛ B و H مقدار اولیه و C و I اجزای اصلاحی برای ردیابی/کنترل هستند. دوره و زمان اندازه‌گیری مشخصات مقدارند؛ نوع/محصول تسهیلات Dimension است. ردیف‌های مبهم بدون حدس نگهداری و تا روشن‌شدن ماهیت، از نگاشت canonical قطعی محروم می‌مانند.

**دلایل:** تفکیک مفاهیم اقتصادی مستقل، جلوگیری از تبدیل دوره‌ها و اصلاحات به Metricهای تکراری، حفظ جزئیات منبع، و جلوگیری از استنتاج ماهیت یا Dimension گزارش‌نشده.

**دامنه اثر:** فقط تحلیل مفهومی بخش A17:L33 گزارش ماهانه نمونه بانک سامان.

**قابلیت اصلاح:** این تصمیم قابل بازبینی است. اگر نمونه جدید یا توضیح معتبر، تعریف یا نگاشت را نقض کند، تصمیم جدید با شناسه جدید ثبت و به SAM-M-010 ارجاع داده می‌شود؛ متن و سابقه این تصمیم حذف نمی‌شود.

## 9. موارد باز برای مراحل بعد

- تعیین معنای دقیق و قاعده علامت ستون F.
- تعیین علت، دامنه و نحوه اتصال اصلاحات C و I.
- تعیین ماهیت اقتصادی و نگاشت ردیف‌های A28 و A29.
- تعیین اینکه «تسهیلات ارزی» A30 در مدل عمومی چه Dimension/طبقه‌ای می‌گیرد و آیا گزارش دیگری ارز مشخص را ارائه می‌کند.
- حفظ «سایر تسهیلات» A32 به‌عنوان مقدار تجمیعی تا زمان وجود breakdown معتبر.
- تعیین قرارداد ذخیره/نگهداری control values برای A11 و A33.
- تعیین تاریخ شروع ماه و سال مالی از منبع معتبر یا قرارداد دوره شرکت.

## 10. تاریخچه

- **2026-11-09 — SAM-M-010:** نخستین فهرست چهار Metric پایه بخش تسهیلات سامان و Dimension پیشنهادی نوع تسهیلات تدوین شد. طبق قاعده بعدی BANK-M-010، D و J مقدارهای معیار اصلاح‌شده‌اند و B/H و C/I فقط برای ردیابی/کنترل حفظ می‌شوند. ابهام‌های A28/A29، A30، A32 و علامت وصولی باز نگه داشته شدند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.



## Absorbed source reports — monthly BANK working evidence

The following full working documents are consolidated verbatim. Saman/Parsian and other-bank observations remain source-specific; they must not be generalized to all banks without evidence. Draft Metric/Dimension registrations and working checklists are not production approvals.


---

### Absorbed: BANK_SAMAN_MONTHLY_METRIC_DIMENSION_REGISTER_DRAFT.md

# بانک سامان — دفتر یکپارچه اولیه Metricها و Dimensionهای گزارش ماهانه

**شناسه سند:** BANK-SAMAN-MONTHLY-METRIC-DIMENSION-REGISTER-DRAFT  
**تاریخ تدوین:** 2026-11-09  
**وضعیت:** پیش‌نویس فنی برای یکپارچه‌سازی تحلیل؛ تأیید نهایی مالک یا مجوز پیاده‌سازی نیست.  
**مراجع:** `BANK_SAMAN_MONTHLY_STANDARD_WORKING_CHECKLIST.md`، `BANK_SAMAN_LOANS_METRIC_CATALOGUE_DRAFT.md`، `BANK_SAMAN_DEPOSITS_METRIC_CATALOGUE_DRAFT.md` و `BANK_MONTHLY_SAMAN_DATA_INVENTORY_DRAFT.md`.

## 1. هدف و مرز سند

این دفتر، Metricها و Dimensionهای شناسایی‌شده در بخش‌های تحلیل‌شده گزارش فعالیت ماهانه بانک سامان را در یک محل جمع می‌کند. این سند هنوز فهرست کامل همه Metricهای گزارش یا استاندارد مادر بانک‌ها نیست. دسته‌بندی اصلی مورد استفاده، Taxonomy شش‌دسته‌ای گزارش فعالیت ماهانه است؛ این Taxonomy برای گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه کاربرد مصوب ندارد. زیرمجموعه‌های چهار دستهٔ درآمد و هزینه هنوز نهایی یا تصویب نشده‌اند؛ نام‌های Metric و Dimension این دفتر صرفاً نامزدهای پیش‌نویس‌اند.

- Metric شناسه یک مفهوم اقتصادی/عملیاتی مستقل است.
- Dimension نوع یا طبقه‌ای است که Metric را تفکیک می‌کند.
- دوره، تاریخ اندازه‌گیری، واحد، scale، وضعیت اصلاح و سطح تجمیع مشخصات مقدار هستند و به‌خودی‌خود Metric جدید نیستند.
- عنوان خام منبع باید کنار نگاشت canonical حفظ شود.
- خلاصه‌ها و جمع‌ها با اجزای تفصیلی دوباره‌شماری نمی‌شوند.
- فقط مقادیر ورودی گزارش‌شده برای ذخیره‌سازی آتی مطرح‌اند؛ مقادیر مشتق‌شده مانند معادل‌سازی مجدد ارزی یا محاسبات تحلیلی، داده ورودی مستقل نیستند.

## 2. قاعده مشترک انتخاب مقدار اصلاح‌شده

طبق تصمیم تأییدشده مالک `BANK-M-010`، هرجا منبع مقدار اولیه، اصلاحات و مقدار صریحاً اصلاح‌شده را جدا می‌کند، مقدار اصلاح‌شده معیار canonical است. در این گزارش، برای جدول‌هایی که ساختار مربوط را دارند، ستون D مقدار تجمعی/مانده ابتدای دوره اصلاح‌شده است؛ ستون‌های اولیه و اصلاحات فقط برای ردیابی و کنترل نگهداری می‌شوند و با D دوباره‌شماری نمی‌شوند. ستون‌های دیگر باید بر اساس سرستون خودشان تفسیر شوند؛ قاعده D را نباید به جدول‌هایی با ساختار متفاوت تعمیم داد.

## 3. دفتر Metricهای پیشنهادی در بخش‌های بررسی‌شده

| شناسه پیشنهادی Metric | نام مفهومی | ماهیت | دسته اصلی Taxonomy ماهانه | دوره/مشخصات مقدار | وضعیت و محدوده |
|---|---|---|---|---|---|
| `loan_balance` | مانده تسهیلات | Stock | مانده‌ها و وضعیت‌ها | مانده ابتدای دوره اصلاح‌شده / مانده پایان دوره | پیش‌نویس SAM-M-010؛ A17:L33 |
| `loan_disbursement_amount` | مبلغ تسهیلات اعطایی | Flow | مقادیر و حجم عملیات | طی دوره | پیش‌نویس SAM-M-010؛ A17:L33 |
| `loan_collection_amount` | مبلغ تسهیلات وصولی | Flow | مقادیر و حجم عملیات | طی دوره؛ قاعده علامت هنوز باز | پیش‌نویس SAM-M-010؛ A17:L33 |
| `loan_income` | درآمد تسهیلات | درآمد | درآمدهای عملیاتی | ماهانه و YTD؛ مقدار YTD قبلی اصلاح‌شده | پیش‌نویس SAM-M-010؛ A17:L33 |
| `deposit_balance` | مانده سپرده‌های دریافتی از مشتریان | Stock | مانده‌ها و وضعیت‌ها | مانده آغاز/پایان دوره؛ D مانده آغاز اصلاح‌شده | پیش‌نویس SAM-M-011/012؛ A62:L80 |
| `deposit_receipt_amount` | مبلغ دریافت سپرده | Flow | مقادیر و حجم عملیات | طی دوره | پیش‌نویس SAM-M-011؛ A62:L80 |
| `deposit_settlement_amount` | مبلغ تسویه سپرده | Flow | مقادیر و حجم عملیات | طی دوره؛ قاعده علامت باز | پیش‌نویس SAM-M-011؛ A62:L80 |
| `deposit_interest_expense` | هزینه سود سپرده | هزینه | هزینه‌های عملیاتی | ماهانه و YTD؛ J مقدار YTD اصلاح‌شده | پیش‌نویس SAM-M-011/012؛ A62:L80 |
| `financial_expense` | هزینه مالی | هزینه | هزینه‌های عملیاتی/غیرعملیاتی — انتساب باز | YTD اصلاح‌شده، ماه جاری، YTD جاری | پیش‌نویس SAM-M-013؛ A84:A86 |
| `non_operating_profit_loss` | سود/زیان غیرعملیاتی | سود/زیان با علامت منبع | درآمدهای غیرعملیاتی/هزینه‌های غیرعملیاتی — انتساب نهایی باز و وابسته به ماهیت هر قلم | YTD اصلاح‌شده، ماه جاری، YTD جاری | پیش‌نویس SAM-M-014؛ A91:A94 |
| `net_open_fx_position` | خالص وضعیت باز ارزی، به معادل ریالی | Stock با تغییر خالص طی دوره | مانده‌ها و وضعیت‌ها | D مانده آغاز اصلاح‌شده، E تغییر خالص، F مانده پایان؛ مبالغ B:F میلیون ریال | پیش‌نویس SAM-M-015؛ A96:H113 |
| `bank_deposit_balance` | مانده سپرده نزد بانک‌ها | Stock | مانده‌ها و وضعیت‌ها | D مانده ابتدای دوره اصلاح‌شده، E تغییر خالص گزارش‌شده، F مانده پایان؛ میلیون ریال | پیشنهاد فنی SAM-M-017؛ A34:F41 |
| `debt_security_investment_balance` | مانده سرمایه‌گذاری در اوراق بدهی | Stock | مانده‌ها و وضعیت‌ها | D مانده ابتدای دوره اصلاح‌شده، E تغییر خالص گزارش‌شده، F مانده پایان؛ میلیون ریال | پیشنهاد فنی SAM-M-017؛ A42:F47 |
| `equity_investment_balance` | مانده سرمایه‌گذاری در سهام | Stock | مانده‌ها و وضعیت‌ها | D مانده ابتدای دوره اصلاح‌شده، E تغییر گزارش‌شده، F مانده پایان؛ میلیون ریال | پیشنهاد فنی SAM-M-017؛ A48:F54 |
| `equity_investment_impairment_allowance` | ذخیره کاهش ارزش سرمایه‌گذاری در سهام | Contra-asset / قلم کاهنده ارزش | مانده‌ها و وضعیت‌ها | مقدار گزارش‌شده در ردیف مستقل؛ علامت/نحوه ارائه غیرصفر هنوز بررسی نشده | پیشنهاد فنی SAM-M-017؛ A48:F54؛ در نمونه صفر |

## 4. دفتر Dimensionهای پیشنهادی

| شناسه پیشنهادی Dimension | مفهوم | اعضا/دامنه مشاهده‌شده | اتصال پیشنهادی | محدودیت |
|---|---|---|---|---|
| `loan_product_type` | نوع/محصول تسهیلات | فروش اقساطی، جعاله، مرابحه، اجاره به شرط تملیک، سلف، مضاربه، مشارکت مدنی، خرید دین، تسهیلات ارزی، قرض‌الحسنه، سایر؛ A28/A29 با نگاشت ماهوی مسدود | `loan_balance`, `loan_disbursement_amount`, `loan_collection_amount`, `loan_income` | A28/A29 ماهیت اقتصادی روشن ندارند؛ A32 تجمیعی است. |
| `deposit_product_type` | نوع/محصول سپرده | انواع ردیف‌های A65:A79، از جمله ریالی/ارزی و انواع مدت‌دار | چهار Metric سپرده | «سایر» A79 تجمیعی است؛ ویژگی‌ها فقط در صورت تصریح منبع ثبت شوند. |
| `financial_expense_type` | نوع هزینه مالی | هزینه تسهیلات از سایر بانک‌ها/مؤسسات؛ هزینه تسهیلات از بانک مرکزی؛ سایر هزینه‌های مالی | `financial_expense` | عملیاتی/غیرعملیاتی بودن باز است. |
| `non_operating_item_type` | نوع قلم سود/زیان غیرعملیاتی | فروش دارایی ثابت مشهود/نامشهود؛ فروش وثایق تملیکی؛ فروش سرمایه‌گذاری‌ها؛ سایر | `non_operating_profit_loss` | عنوان «سایر» A94 فاقد breakdown است؛ مرز با درآمد سرمایه‌گذاری A14 باید در مرحله نگاشت کامل بررسی شود. |
| `currency` | نوع ارز | درهم، دلار استرالیا، دلار کانادا، فرانک، یوان، یورو، پوند، روپیه هند، ین، وون، ریال عمان، روبل، لیر ترکیه، دلار | `net_open_fx_position` | عنوان‌های کوتاه عیناً حفظ شوند؛ گونه/کشور از نام ناقص استنتاج نشود. |
| `bank_deposit_term_type` | سررسید/نوع سپرده بانکی | دیداری، مدت‌دار | `bank_deposit_balance` | فقط طبقه‌بندی کوتاه‌مدت/مدت‌دار بودن سپرده در منبع؛ سررسید دقیق گزارش نشده است. |
| `currency_class` | طبقه واحد پول سپرده | ریالی، ارزی | `bank_deposit_balance` | «ارزی» در این جدول ارز مشخصی را نام نمی‌برد؛ مقدار اسمی ارز خارجی نیز گزارش نشده است. |
| `debt_security_type` | نوع اوراق بدهی | اوراق بهادار دولتی، سایر اوراق | `debt_security_investment_balance` | «سایر اوراق» تجمیعی است و breakdown آن در نمونه نیست. |
| `equity_investment_horizon` | افق/طبقه سرمایه‌گذاری سهامی | کوتاه‌مدت، بلندمدت | `equity_investment_balance` | ردیف ذخیره کاهش ارزش عضو این Dimension نیست و جداگانه نگاشت می‌شود. |

## 5. قواعد دوره، واحد و کنترل که در این پایلوت مشاهده شدند

### 5.1 هزینه‌های مالی A81:F87

- A84:A86 اجزای تفصیلی و A87 جمع کنترلی است.
- A59 در هر پنج ستون B:F با A87 برابر است؛ در این نمونه A59 خلاصه همان اجزاست.
- مقادیر ردیف‌های A84:A87 به‌ترتیب:
  - A84: صفر در تمام ستون‌های B:F.
  - A85: صفر در تمام ستون‌های B:F.
  - A86: ۳,۰۰۰,۰۰۰؛ ۰؛ ۳,۰۰۰,۰۰۰؛ ۵۰۰,۰۰۰؛ ۳,۵۰۰,۰۰۰.
  - A87: ۳,۰۰۰,۰۰۰؛ ۰؛ ۳,۰۰۰,۰۰۰؛ ۵۰۰,۰۰۰؛ ۳,۵۰۰,۰۰۰.
- جزئیات مبنای تحلیل‌اند؛ A59 و A87 فقط کنترل/تطبیق‌اند و با جزئیات جمع نمی‌شوند.

### 5.2 سود/زیان غیرعملیاتی A88:F95

- A91:A94 چهار عضو Dimension نوع قلم برای یک Metric مفهومی سود/زیان‌اند؛ چهار Metric مستقل از روی چهار ردیف ساخته نمی‌شود.
- علامت مقدار منبع حفظ می‌شود؛ نمونه فعلی مقادیر مثبت دارد و قاعده برخورد با مقدار منفی باید با شواهد/تصمیم معتبر تکمیل شود.
- A95 جمع کنترلی A91:A94 است. جمع D/E/F برابر ۲۰,۳۳۱,۵۰۳ / ۹,۷۵۸,۸۴۳ / ۳۰,۰۹۰,۳۴۶ است.

### 5.3 وضعیت باز ارزی A96:H113

- مقادیر B:F معادل ریالی وضعیت ارزی و بر حسب میلیون ریال‌اند؛ این تفسیر با توضیح مستقیم مالک تأیید شده است، هرچند عنوان خام ستون B عبارت «مبلغ ارزی» دارد.
- D مانده ابتدای دوره اصلاح‌شده، E تغییر خالص و F مانده پایان دوره است؛ D+E=F برای هر ۱۴ ارز برقرار است.
- G تاریخ نرخ حواله و H نرخ هر یک واحد ارز به ریال است؛ نمونه نرخ دلار ۱,۸۲۷,۲۳۵ ریال به ازای یک دلار در تاریخ ۱۴۰۵/۰۷/۳۰ است.
- مبالغ B:F از قبل معادل ریالی‌اند؛ در H ضرب نمی‌شوند. مقدار اسمی ارز خارجی در این جدول گزارش نشده است.
- جمع کل ارزها در محدوده ارسالی ارائه نشده است؛ جمع‌زدن معادل‌های ریالی نیز بدون تعریف دقیق دامنه خالص وضعیت باز و کنترل‌های مربوط، Metric جدیدی ایجاد نمی‌کند.

### 5.4 سپرده‌گذاری نزد بانک‌ها A34:F41

- Metric پیشنهادی `bank_deposit_balance` با دو Dimension مستقل: `bank_deposit_term_type` (دیداری/مدت‌دار) و `currency_class` (ریالی/ارزی). ترکیب‌ها دقیقاً مطابق چهار ردیف منبع حفظ می‌شوند.
- D مانده آغاز دوره اصلاح‌شده و معیار اصلی است؛ B مقدار اولیه و C اصلاحات برای ردیابی/کنترل‌اند. این قاعده طبق BANK-M-010 اعمال می‌شود، حتی اگر D با B برابر باشد.
- E خالص افزایش/کاهش طی ماه و F مانده پایان دوره است. E حجم ناخالص دریافت/پرداخت یا معامله را نشان نمی‌دهد؛ نگاشت نهایی تغییر خالص به Metric مستقل یا ویژگی دوره‌ای هنوز باز است.
- چهار ردیف تفصیلی: دیداری ریالی (D=۳۴,۵۷۰,۲۲۸؛ E=۲۳۶,۴۲۸-؛ F=۳۴,۳۳۳,۸۰۰)، دیداری ارزی (۴,۱۸۶,۹۶۸,۵۸۶؛ ۴۲۵,۸۲۲,۵۸۹؛ ۴,۶۱۲,۷۹۱,۱۷۵)، مدت‌دار ریالی (۱۱۲,۷۰۰,۰۰۰؛ ۵۶,۲۰۰,۰۰۰-؛ ۵۶,۵۰۰,۰۰۰)، مدت‌دار ارزی (۲۵,۰۴۰,۶۰۴؛ ۲۲,۸۵۶,۰۸۶-؛ ۲,۱۸۴,۵۱۸). همه مبالغ میلیون ریال‌اند.
- ردیف جمع A41 کنترل/تطبیق است، نه سپرده مستقل؛ D/E/F برابر ۴,۳۵۹,۲۷۹,۴۱۸ / ۳۴۶,۵۳۰,۰۷۵ / ۴,۷۰۵,۸۰۹,۴۹۳.
- «ارزی» در این جدول معادل ریالی گزارش‌شده است؛ مقدار اسمی ارز خارجی یا گونه ارز از این جدول قابل استخراج نیست.

### 5.5 سرمایه‌گذاری در اوراق بدهی A42:F47

- Metric پیشنهادی `debt_security_investment_balance` با Dimension `debt_security_type` و اعضای مشاهده‌شده «اوراق بهادار دولتی» و «سایر اوراق» است.
- D مانده آغاز دوره اصلاح‌شده، E خالص افزایش/کاهش طی ماه و F مانده پایان دوره است؛ B/C برای ردیابی/کنترل باقی می‌مانند.
- اوراق بهادار دولتی: D=۲۸۱,۱۹۷,۶۷۵؛ E=۹۲,۶۹۳,۰۵۴-؛ F=۱۸۸,۵۰۴,۶۲۱. سایر اوراق: D=۶,۲۸۱,۲۳۶؛ E=۵,۲۶۵,۰۳۱-؛ F=۱,۰۱۶,۲۰۵. واحد میلیون ریال.
- جمع A47 کنترل است: D/E/F برابر ۲۸۷,۴۷۸,۹۱۱ / ۹۷,۹۵۸,۰۸۵- / ۱۸۹,۵۲۰,۸۲۶. «سایر اوراق» بدون breakdown حفظ می‌شود.

### 5.6 سرمایه‌گذاری در سهام A48:F54

- Metric پیشنهادی `equity_investment_balance` با Dimension `equity_investment_horizon` و اعضای کوتاه‌مدت و بلندمدت است.
- ردیف «ذخیره کاهش ارزش» عضو Dimension مدت سرمایه‌گذاری نیست؛ Metric پیشنهادی مجزای `equity_investment_impairment_allowance` به‌عنوان قلم کاهنده ارزش/Contra-asset دارد. مقدار این ردیف در نمونه در همه ستون‌ها صفر است؛ قاعده نمایش مقدار غیرصفر هنوز بررسی نشده است.
- کوتاه‌مدت: D=۴,۹۵۶؛ E=۰؛ F=۴,۹۵۶. بلندمدت: D=۶۹,۴۵۳,۴۳۳؛ E=۲۰۱,۵۵۳-؛ F=۶۹,۲۵۱,۸۸۰. ذخیره کاهش ارزش: صفر در همه ستون‌ها. واحد میلیون ریال.
- جمع A54 کنترل است: D/E/F برابر ۶۹,۴۵۸,۳۸۹ / ۲۰۱,۵۵۳- / ۶۹,۲۵۶,۸۳۶؛ با ردیف‌های زیرین تطبیق دارد و نباید دوباره‌شماری شود.

- در هر سه جدول، مقادیر D+E=F در ردیف‌های جزئی برقرار است؛ این فقط کنترل سازگاری است و جایگزین مقدار گزارش‌شده نیست.
- تصمیم کاری SAM-M-017: نگاشت Metric/Dimension فوق پیشنهاد فنی و محدود به نمونه بانک سامان است؛ هنوز تأیید نهایی مالک یا مجوز پیاده‌سازی نیست.
- تصمیم کاری SAM-M-018: ستون تغییر E به‌عنوان «تغییر خالص گزارش‌شده» حفظ می‌شود؛ تبدیل آن به حجم ناخالص عملیات یا Metric مستقل بدون شواهد تکمیلی مجاز نیست. وضعیت: باز/نیازمند تعیین تکلیف در مدل عمومی.

### 5.7 یادداشت‌های A114:A118

A115 می‌گوید اصلاحات به دلیل ثبت اسناد حسابداری تعدیلی است. A116 و A118 فقط عنوان کادرهای توضیحی دوره ماهانه و تجمعی‌اند و متن تکمیلی ندارند؛ A117 خالی است. این موارد metadata/یادداشت‌اند، نه Metric یا Dimension.

## 6. موارد باز و محدودیت‌ها

1. این دفتر فقط بخش‌هایی را یکپارچه می‌کند که برای آن‌ها Metric/Dimension یا تحلیل مشخص در دسترس است؛ بخش‌های درآمد و هزینه عملیاتی و سایر قسمت‌های گزارش ماهانه هنوز باید به همین سطح بررسی شوند.
2. قاعده علامت ستون وصولی تسهیلات F و تسویه سپرده F هنوز باز است.
3. ماهیت اقتصادی درآمدهای A28/A29 و محتوای «سایر» در A32 و A79 مشخص نیست.
4. ماهیت عملیاتی/غیرعملیاتی هزینه‌های A84:A86 هنوز تعیین نشده است؛ تطبیق عددی A59 و A87 این طبقه‌بندی را تعیین نمی‌کند.
5. برای A91:A94 نمونه‌ای با مقدار منفی در دست نیست؛ حفظ علامت مصوب پیش‌نویس است، اما طبقه‌بندی حسابداری مثبت/منفی هنوز نیازمند قاعده معتبر است.
6. مقدار اسمی ارز خارجی در A96:H113 گزارش نشده است؛ فقط معادل ریالی و نرخ به ریال در دسترس است.
7. ستون E در A34:F54 تغییر خالص/افزایش‌کاهش گزارش‌شده است و حجم ناخالص عملیات را اثبات نمی‌کند؛ نحوه مدل‌سازی آن باز است.
8. در A48:F54، ردیف ذخیره کاهش ارزش در نمونه صفر است؛ رفتار مقدار غیرصفر هنوز شاهد ندارد.
9. این سند مبتنی بر گزارش نمونه و رونویسی مالک است؛ تاریخ انتشار workbook و آرشیو دائمی فایل اصلی در دسترس این فرایند نیست.

## 7. وضعیت و تاریخچه

- این دفتر پیش‌نویس است و تأیید نهایی Gate C یا Gate G را ایجاد نمی‌کند.
- هیچ schema، migration، کد یا داده‌ای بر اساس این سند تغییر نکرده است.
- هر اصلاح آینده باید با تصمیم جدید، شناسه مستقل و ارجاع به تصمیم قبلی ثبت شود.

**2026-11-09:** دفتر یکپارچه اولیه برای Metricها و Dimensionهای بخش‌های تسهیلات، سپرده‌ها، هزینه‌های مالی، سود/زیان غیرعملیاتی و وضعیت باز ارزی ایجاد شد. داده‌های چهار بخش آخر بر اساس رونویسی و توضیح مالک مستند شدند.

**2026-11-10:** بخش‌های سپرده‌گذاری نزد بانک‌ها، اوراق بدهی و سرمایه‌گذاری در سهام A34:F54 بر اساس رونویسی مالک بررسی و به‌صورت پیشنهاد فنی SAM-M-017 و قاعده باز SAM-M-018 ثبت شدند. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

## 8. بازبینی زمانی/مقداری بین‌بانکی — 2026-12-01

این بخش قرارداد مشترک قابل پشتیبانی از نمونه‌های موجود را از نگاشت‌های اختصاصی سامان جدا می‌کند. این بخش Metricهای کاندید را به Metric مصوب ارتقا نمی‌دهد و هیچ قاعده‌ای را به گزارش دوره‌ای تسری نمی‌دهد.

| شکل مقدار در گزارش ماهانه | قرارداد زمانی/مقداری قابل اعمال از شواهد | مواردی که باز می‌ماند |
|---|---|---|
| مقدار یک‌ماهه با بازه/عنوان صریح ماهانه | `DURATION` و `STANDALONE` در سطح همان Fact؛ دوره از تاریخ شروع/پایان همان ماه | عنوان صرفاً «تا تاریخ» برای اثبات بازه یک‌ماهه کافی نیست. |
| مقدار از ابتدای سال مالی تا تاریخ، با تصریح منبع | `DURATION` و `YTD` در سطح همان Fact؛ از شروع واقعی سال مالی شرکت تا تاریخ پایان | تقویم مالی هر ناشر باید از گزارش/منبع معتبر احراز شود؛ فروردین ۱ پیش‌فرض نیست. |
| مانده در تاریخ، مانده آغاز/پایان یا وضعیت باز | `INSTANT` و بدون duration basis؛ هر تاریخ مشاهده دوره مستقل خودش را دارد | «ابتدای دوره/انتهای دوره» بی‌تاریخ به‌تنهایی تاریخ دقیق نمی‌سازد. |
| تغییر خالص مانده طی ماه | تغییر گزارش‌شده با بازه متناظر ثبت/تفسیر می‌شود؛ معادل خرید، فروش، دریافت، پرداخت یا حجم ناخالص نیست | اینکه در مدل معنایی Metric جریان مستقل باشد یا ویژگی/تغییر مانده، به تعریف canonical نیاز دارد. |
| مقدار اولیه، اصلاح، مقدار اصلاح‌شده | مقدار نهایی صریحاً اصلاح‌شده برای تحلیل اصلی؛ مقدار قبلی/اصلاح provenance و کنترل است | فقط در ساختاری اعمال می‌شود که توالی و مقدار اصلاح‌شدهٔ آن از منبع/تصمیم مالک روشن است. |
| مقدار مقایسه‌ای در workbook ماهانه | دوره‌ای که مقدار واقعاً توصیف می‌کند و context مقایسه‌ای جدا از نسخه منتشرکننده | دوره و نقش نامشخص با ترتیب ستون یا شباهت تاریخ حدس زده نمی‌شود. |

در یک گزارش ماهانه ممکن است چند جدول، چند دوره، مقدار YTD و ماهانه، و مانده‌های نقطه‌ای کنار هم باشند. بنابراین هیچ `FinancialPeriod` و هیچ `duration_basis` سراسری برای کل Report/Workbook تعیین نمی‌شود. قواعد مشترک DB-DES-003 برای هر Fact اجرا می‌شوند، اما خود استاندارد ماهانه فقط مبنای اثبات‌شدهٔ همان ستون/ردیف را می‌پذیرد.

### وضعیت پذیرش دفتر ماهانه پس از تطبیق

- **تکمیل‌شده در سطح استاندارد پایه:** Taxonomy شش‌گانه، جدایی کامل از گزارش دوره‌ای، فهرست ۱۸ Metric و ۷ Dimension کاندید، شواهد سه نمونه، حفظ عنوان خام، هویت صریح ناشر، انتخاب مقدار اصلاح‌شده در ساختار تأییدشده، NULL در برابر صفر، حفظ علامت، منع دوباره‌شماری و توقف/رد کامل در ابهام حل‌نشده.
- **قابل تکمیل از شواهد موجود:** قرارداد temporal نقش‌محور جدول بالا؛ تفکیک Stock/Flow/Rate/Ratio/Quantity فقط وقتی از header/تعریف منبع روشن است؛ تشخیص موارد کنترل/جمع و خلاصه/ریز ثبت‌شده در هر sample review.
- **عمداً کاندید باقی می‌ماند:** نام/هویت نهایی Metricها، Dimensionهایی که عضو canonical یا مقداردهی‌شان هنوز مبهم است، و mappingهای وابسته به بانک/گزارش.
- **مانع نهایی‌سازی:** A28/A29؛ طبقه‌بندی هزینه مالی؛ ردیف‌های سود/زیان و علامت منفی؛ ماهیت دقیق درآمد/هزینه FX در برابر position؛ مدل مفهومی تغییر خالص؛ adjustments پنهان در جریان؛ سایرهای تجمیعی؛ محدودیت پوشش صریح نمونه؛ و نبود تاریخ انتشار/هویت ناشر در برخی workbookهای بررسی‌شده. جزئیات هر مورد و رفتار fail-closed در cross-task reconciliation §5 ثبت شده است.

**وضعیت دفتر:** PARTIAL. این تکمیل، فقط قراردادهای پشتیبانی‌شده و مرز عدم‌قطعیت را روشن می‌کند؛ هیچ Candidate به Approved تغییر نکرده و Gate C–G بسته اعلام نمی‌شود.



---

### Absorbed: BANK_SAMAN_MONTHLY_STANDARD_WORKING_CHECKLIST.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# بانک سامان — چک‌لیست استاندارد گزارش فعالیت ماهانه

**شناسه سند:** BANK-SAMAN-MONTHLY-WORKING-CHECKLIST  
**شرکت:** بانک سامان (هویت شرکت با تأیید صریح مالک پروژه)  
**نوع گزارش:** گزارش فعالیت ماهانه  
**نمونه مبنا:** `excel/saman.xlsx`  
**فهرست موجودی مبنا:** `dbReports/BANK_MONTHLY_SAMAN_DATA_INVENTORY_DRAFT.md`  
**وضعیت سند:** در حال تدوین؛ هنوز استاندارد اجرایی استخراج نیست.  
**آخرین به‌روزرسانی:** 2026-11-09 — تکمیل بررسی اولیه بخش‌های A81:H118 بر پایه رونویسی مالک

---

## 1. هدف و قواعد استفاده از این چک‌لیست

این سند پرونده کاری مستقل بانک سامان است و مانند Master Working Packet، دامنه کار، تصمیم‌های مالک، موارد باز، شواهد و معیارهای تکمیل را نگهداری می‌کند. هدف آن جلوگیری از جاافتادن داده‌ها و تصمیم‌ها هنگام تبدیل نمونه واقعی گزارش به استاندارد استخراج ماهانه بانک سامان است.

### 1.1 قواعد وضعیت

- `[x]` انجام‌شده و دارای شاهد؛
- `[~]` ناقص یا نیازمند بررسی/تأیید؛
- `[ ]` باز و انجام‌نشده؛
- `[!]` مسدود تا دریافت تصمیم یا مدرک بیرونی.

تیک‌زدن یک بررسی به معنی تأیید نهایی مالک یا آماده‌بودن استاندارد اجرایی نیست.

### 1.2 قواعد کیفیت و عدم حدس

- هیچ عنوان، مقدار، واحد، دوره یا معنای ستونی از روی حدس تکمیل نمی‌شود.
- صفر، مقدار خالی، نبودن ردیف و نبودن داده در نمونه، چهار وضعیت قابل‌تمایزند.
- مقدار گزارش‌شده، مقدار اصلاحی و مقدار اصلاح‌شده نباید با هم دوباره‌شماری شوند.
- **قاعده انتخاب مقدار:** هرگاه منبع یک مقدار اولیه، جزء/ستون اصلاحات و مقدار دارای عنوان «اصلاح‌شده» را جداگانه گزارش کند، مقدار اصلاح‌شده معیار اصلی و canonical استخراج/استفاده است. مقدار اولیه و اصلاح برای ردیابی و کنترل حفظ می‌شوند، اما با مقدار اصلاح‌شده به‌عنوان مقادیر مستقل اقتصادی جمع یا تحلیل نمی‌شوند. برابری مقدار اولیه و اصلاح‌شده معتبر است و به معنی بی‌اعتباری ستون اصلاح‌شده نیست.
- داده تفصیلی در صورت وجود، مبنای داده‌ای است؛ خلاصه و جمع‌ها برای کنترل و تطبیق حفظ می‌شوند و به‌عنوان رکورد مستقلِ قابل‌جمع با اجزا دوباره‌شماری نمی‌شوند.
- اگر فقط خلاصه در منبع موجود باشد، نباید آن را به‌جای داده تفصیلی جا زد؛ سطح تجمیع باید مشخص بماند.
- عنوان اصلی منبع و معنای آن باید در مرحله تحلیل حفظ شود؛ یکسان‌سازی واژگان نباید جزئیات معنادار را حذف کند.
- این سند فعلاً درباره طراحی نهایی schema یا جداول دیتابیس تصمیم نمی‌گیرد.
- هیچ کد، schema، migration یا دیتابیسی در این مرحله تغییر نمی‌کند.

---

## 2. تصمیم‌های قطعی و قواعد مورد تأیید مالک

### 2.1 هویت و دامنه

- [x] شرکت نمونه، بانک سامان است؛ هویت آن با تأیید صریح مالک تعیین شده است.
- [x] نوع نمونه، گزارش فعالیت ماهانه است.
- [x] این پرونده فقط استاندارد ماهانه بانک سامان را پوشش می‌دهد؛ استاندارد گزارش‌های فصلی/مالی جداگانه بررسی خواهد شد.
- [x] شرکت‌ها در V1 به یک صنعت تعلق دارند؛ صنعت بانک سامان BANK است.
- [x] فایل Excel مبنای استخراج است؛ این مسیر برای این پرونده بر استخراج PDF تکیه نمی‌کند.

### 2.2 سیاست انتخاب داده

- [x] داده‌های تفصیلی در صورت وجود، برای استخراج و تحلیل استفاده شوند.
- [x] ارقام خلاصه و جمع‌ها حذف یا نادیده گرفته نمی‌شوند؛ برای کنترل، تطبیق و تشخیص اختلاف نگهداری/استفاده می‌شوند.
- [x] خلاصه و جزئیات یک موضوع نباید به‌عنوان دو مقدار مستقلِ قابل‌جمع ثبت یا تحلیل شوند.
- [x] اگر جزئیات در گزارش موجود نباشد، مقدار خلاصه می‌تواند با سطح تجمیع روشن استفاده شود؛ نباید جزئیات از روی آن ساخته شود.
- [x] اختلاف بین خلاصه و جمع جزئیات نباید با تغییر یا دستکاری مقادیر رفع شود؛ اختلاف باید آشکار بماند.
- [x] چارچوب شش‌دسته‌ای گزارش فعالیت ماهانه: درآمدهای عملیاتی، درآمدهای غیرعملیاتی، هزینه‌های عملیاتی، هزینه‌های غیرعملیاتی، مانده‌ها و وضعیت‌ها، و مقادیر و حجم عملیات. هر شش مورد دستهٔ اصلی هم‌سطح‌اند؛ هیچ دستهٔ مادر با عنوان «سایر اقلام» وجود ندارد. زیرمجموعه‌های چهار دستهٔ درآمد و هزینه هنوز نهایی یا تصویب نشده‌اند. این چارچوب فقط برای گزارش فعالیت ماهانه/یک‌ماهه معتبر است و به گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه تعمیم داده نمی‌شود.

### 2.3 سیاست‌های عمومی داده

- [x] NULL با صفر برابر نیست.
- [x] واحد، دوره، ماهیت و سطح تجمیع هر مقدار باید روشن باشد.
- [x] نوع تسهیلات، نوع سپرده، نوع اوراق و نوع ارز اصولاً ابعاد طبقه‌بندی‌اند؛ تبدیل آن‌ها به Metric مستقل فقط در صورت تفاوت معنایی لازم است.
- [x] داده محاسباتی/مشتق‌شده نباید به‌عنوان مقدار گزارش‌شده شرکت جا زده شود.
- [~] سیاست نهایی نگهداری locator سلول/ستون و provenance در پرونده بانک سامان باید با سیاست کلی دیتابیس هماهنگ شود؛ آرشیو دائمی فایل Excel در برنامه نیست.

---

## 3. شناسنامه و پوشش نمونه

- [x] عنوان گزارش در A3: «گزارش فعالیت ماهانه».
- [x] Sheet قابل مشاهده: `Recovered_Sheet1`.
- [x] محدوده استفاده‌شده گزارش: A1:L119.
- [x] دوره آشکار نمونه: ماه منتهی به ۱۴۰۵/۰۷/۳۰ و مقادیر تجمعی تا همان تاریخ.
- [x] تاریخ انتشار در workbook مشاهده نشده است.
- [x] واحد میلیون ریال در چند عنوان/سرستون اعلام شده است.
- [x] خود گزارش در A16 ناقص‌بودن فهرست درآمد عملیاتی و در A61 ناقص‌بودن فهرست هزینه عملیاتی را گوشزد می‌کند.
- [~] نمونه دوم/نسخه دیگر از گزارش ماهانه بانک سامان برای بررسی ثبات قالب دریافت نشده است.
- [~] مشخصات فایل، نسخه workbook، merged cells، hidden rows/columns، فرمول‌ها و cached values باید پیش از نهایی‌کردن extractor دوباره با فایل اصلی کنترل شوند.

---

## 4. چک‌لیست مراحل ساخت استاندارد

### فاز A — تثبیت شواهد منبع

- [x] تعیین هویت شرکت با تأیید مالک.
- [x] تعیین نوع گزارش.
- [x] تهیه inventory اولیه از عنوان‌ها، بخش‌ها، دوره‌ها و ابهام‌ها.
- [x] کنترل دقیق محدوده A17:L33 با workbook اصلی؛ گزارش شواهد سلولی در `dbReports/saman_reply_1.md`.
- [x] ثبت سرستون‌های دقیق، عنوان ردیف‌ها، واحد و دوره در بخش تسهیلات.
- [x] تعیین تعداد سلول‌های غیرخالی، نبود فرمول و نبود سلول ادغام‌شده در A17:L33.
- [x] دریافت و تحلیل رونویسی مالک از A81:F87، A88:F95، A96:H113 و A114:A118؛ این کار کنترل مستقل فایل اصلی یا مختصات سلولی محسوب نمی‌شود.
- [ ] کنترل مجدد همه بخش‌های دیگر با workbook اصلی.
- [ ] ثبت ساختار واقعی sheetها، محدوده‌ها، ردیف/ستون‌های مخفی و سلول‌های ادغام‌شده.
- [ ] تعیین اینکه workbook مقادیر فرمولی دارد یا نه و وضعیت cached result آن‌ها چیست.
- [ ] تعیین تمام واحدها و scaleها برای هر جدول؛ واحد کلی را بدون شاهد به همه جدول‌ها تعمیم نده.
- [ ] بررسی نمونه دیگر از همین شرکت برای تشخیص تغییرات قالب و عناوین.

### فاز B — فهرست جامع Metricها و Dimensionها

- [ ] فهرست همه داده‌های مستقل درآمدی.
- [ ] فهرست همه داده‌های مستقل هزینه‌ای.
- [ ] فهرست همه مانده‌ها و وضعیت‌ها.
- [ ] فهرست همه مقادیر و حجم عملیات که واقعاً در منبع گزارش شده‌اند.
- [ ] تفکیک Metric از Dimension و از مشخصه‌های زمانی/واحدی.
- [ ] تفکیک مانده ابتدا، گردش/جریان دوره و مانده پایان.
- [ ] تفکیک مقدار ماه جاری از مقدار تجمعی سال مالی.
- [ ] تفکیک مقدار اصلی، اصلاح و مقدار اصلاح‌شده.
- [ ] شناسایی ارقام خلاصه و جمع‌های کنترلی و رابطه آن‌ها با جزئیات.
- [ ] تعیین سطح تجمیع هر داده و جلوگیری از دوباره‌شماری.
- [ ] ثبت عنوان منبع و نگاشت canonical بدون از دست‌دادن معنای اصلی.
- [ ] ثبت موارد مبهم به‌صورت OPEN/BLOCKED؛ هیچ نگاشت حدسی انجام نشود.

### فاز C — قرارداد دوره، واحد و مقدار

- [ ] تعریف دقیق ماه گزارش و تاریخ پایان دوره.
- [ ] تعیین تفاوت ماه مستقل و YTD.
- [ ] تعیین مبنای سال مالی بانک سامان از شواهد گزارش.
- [ ] تعیین معنای ستون‌های اصلاح و مقدار اصلاح‌شده.
- [ ] تعیین واحد هر خانواده داده و scale عددی آن.
- [ ] تعیین سیاست اعداد منفی، پرانتز، جداکننده هزارگان و ارقام فارسی/لاتین.
- [ ] تمایز مقدار صفر، سلول خالی، خط تیره، متن، و مقدار غیرقابل‌خواندن.
- [ ] تعیین رفتار داده‌های فاقد واحد یا دوره روشن: توقف/قرنطینه، نه حدس.

### فاز D — هم‌پوشانی و کنترل کیفیت

- [ ] شناسایی همه روابط خلاصه/تفصیل.
- [ ] شناسایی همه جمع‌های کنترلی و اجزای تشکیل‌دهنده.
- [ ] تعریف کنترل تطبیق بدون اصلاح خودکار داده منبع.
- [ ] تعیین تلورانس فقط در صورت وجود توجیه مستند؛ عدم تطبیق نباید پنهان شود.
- [ ] جلوگیری از ثبت دوباره مقدار اصلاحی و اصلاح‌شده به‌عنوان دو جریان مستقل.
- [ ] بررسی ناسازگاری‌های داخلی سرستون و داده.
- [ ] ثبت هشدارهای خود گزارش و تأثیر آن‌ها بر کامل‌بودن داده.

### فاز E — استاندارد اجرایی و آزمون پذیرش

- [ ] تعریف ساختار استاندارد اجراییِ قابل مدیریت از UI، بدون کد اختصاصی برای شرکت.
- [ ] تعیین نسخه‌بندی استاندارد و ارتباط هر داده استخراج‌شده با نسخه استاندارد.
- [ ] تعریف اعتبارسنجی فایل در برابر استاندارد فعال بانک سامان.
- [ ] تعریف رفتار رد/قرنطینه برای فایل ناسازگار یا داده مبهم.
- [ ] طراحی آزمون‌های مثبت برای همه بخش‌ها و همه انواع دوره/واحد.
- [ ] طراحی آزمون‌های منفی برای جابه‌جایی ستون، حذف ردیف، تغییر عنوان و تغییر قالب.
- [ ] آزمون عدم دوباره‌شماری summary/detail و totals.
- [ ] آزمون حفظ صفر در برابر NULL.
- [ ] تأیید نهایی مالک پیش از فعال‌سازی استاندارد.
- [ ] اجرای محلی آزمون‌ها توسط مالک پروژه؛ عامل فقط فرمان و گزارش تغییرات را ارائه کند.

---

## 5. تحلیل تفصیلی بخش تسهیلات — A17:L33

**وضعیت:** تحلیل اولیه انجام شد؛ جزئیات باید با workbook اصلی کنترل شود و نگاشت نهایی هنوز تأیید نشده است.

### 5.1 ساختار مفهومی بخش

در این بخش یک بُعد اصلیِ قابل مشاهده، نوع/محصول تسهیلات است. برای هر نوع تسهیلات، چند سنجه با ماهیت متفاوت گزارش می‌شود. بنابراین «فروش اقساطی»، «جعاله» و «مرابحه» به‌تنهایی Metric نیستند؛ آن‌ها مقادیر بُعد «نوع تسهیلات» هستند.

#### فهرست انواع تسهیلات مشاهده‌شده

| عنوان منبع | سلول عنوان | بُعد پیشنهادی | وضعیت |
|---|---:|---|---|
| فروش اقساطي | A20 | نوع تسهیلات | [~] عنوان و دامنه با فایل اصلی کنترل شود |
| جعاله | A21 | نوع تسهیلات | [~] |
| مرابحه | A22 | نوع تسهیلات | [~] |
| اجاره به شرط تمليک | A23 | نوع تسهیلات | [~] |
| سلف | A24 | نوع تسهیلات | [~] |
| مضاربه | A25 | نوع تسهیلات | [~] |
| مشارکت مدني | A26 | نوع تسهیلات | [~] |
| خريد دين | A27 | نوع تسهیلات | [~] |
| بدهکاران بابت اعتبارات اسنادي پرداخت شده | A28 | نوع/ماهیت نیازمند تعیین تکلیف | [!] ماهیت و طبقه دقیق روشن نیست |
| بدهکاران بابت ضمانت نامه هاي پرداخت شده | A29 | نوع/ماهیت نیازمند تعیین تکلیف | [!] ماهیت و طبقه دقیق روشن نیست |
| تسهيلات ارزي | A30 | نوع تسهیلات؛ ویژگی ارزی در عنوان | [~] رابطه با بُعد ارز بررسی شود |
| تسهيلات قرض الحسنه | A31 | نوع تسهیلات | [~] |
| ساير تسهيلات | A32 | نوع تسهیلات تجمیعی | [~] محتوای اجزای «سایر» معلوم نیست |

### 5.2 خانواده سنجه‌های قابل استخراج از ستون‌ها

**وضعیت شواهد:** سرستون‌های A19:L19، عنوان‌های A17:A18 و A20:A33 مستقیماً از workbook کنترل و عیناً رونویسی شده‌اند. گزارش تفصیلی: `dbReports/saman_reply_1.md`.

| ستون | سرستون دقیق منبع | معنای قابل اتکا | وضعیت |
|---|---|---|---|
| A | شرح | عنوان/نوع تسهیلات | [x] |
| B | مانده اول ماه تسهيلات | مانده ابتدای ماه | [x] |
| C | اصلاحات | اصلاح مانده ابتدای ماه | [~] ماهیت دقیق اصلاح نیازمند تأیید |
| D | مانده اول ماه تسهيلات - اصلاح شده | مانده ابتدای ماه اصلاح‌شده | [x] |
| E | تسهيلات اعطايي طي دوره | مبلغ تسهیلات اعطایی طی دوره | [x] |
| F | تسهيلات وصولي طي دوره | مبلغ تسهیلات وصولی؛ مقادیر مشاهده‌شده منفی یا صفرند | [~] جهت علامت نیازمند تأیید |
| G | مانده تسهيلات اعطايي پايان دوره | مانده پایان دوره | [x] |
| H | درآمد تسهیلات - از ابتدای سال مالی تا پایان ۱۴۰۵/۰۶/۳۱ | درآمد تجمعی تا پایان ماه قبل، پیش از اصلاح | [x] |
| I | اصلاحات | اصلاح درآمد تجمعی | [~] ماهیت دقیق اصلاح نیازمند تأیید |
| J | درآمد تسهيلات - از ابتداي سال مالي تا پايان ۱۴۰۵/۰۶/۳۱- اصلاح شده | درآمد تجمعی تا پایان ماه قبل، پس از اصلاح | [x] |
| K | درآمد تسهيلات اعطايي طي دوره يک ماهه منتهي به ۱۴۰۵/۰۷/۳۰ | درآمد ماه گزارش | [x] |
| L | جمع درآمد تسهيلات اعطايي از ابتداي سال مالي تا پايان ماه جاري | درآمد تجمعی تا پایان ماه جاری | [x] |

A17 عنوان «وضعیت تسهیلات اعطایی» و A18 واحد «کلیه مبالغ به میلیون ریال است» را اعلام می‌کند. دوره K یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰ است؛ H و J تا ۱۴۰۵/۰۶/۳۱ و L تا پایان ماه جاری است. تاریخ دقیق شروع سال مالی و روز آغاز ماه در این جدول تصریح نشده‌اند.

مقادیر عددی این محدوده فرمول Excel نیستند؛ روابط عددی مشاهده‌شده به‌تنهایی تعریف حسابداری یا قواعد کسب‌وکار را اثبات نمی‌کنند.

| خانواده سنجه | مفهوم | ماهیت | گروه چارچوب ماهانه | وضعیت |
|---|---|---|---|---|
| مانده ابتدای دوره | موجودی/مانده تسهیلات در ابتدای بازه | Stock | مانده‌ها و وضعیت‌ها | [~] عنوان دقیق ستون کنترل شود |
| اصلاح مانده ابتدای دوره | تعدیل مانده گزارش‌شده قبلی | Adjustment | ویژگی اصلاحیِ همان سنجه | [~] |
| مانده ابتدای دوره اصلاح‌شده | مانده مبنا پس از اصلاح | Stock (restated) | مانده‌ها و وضعیت‌ها | [~] |
| اعطای تسهیلات طی دوره | مبلغ تسهیلات پرداخت/اعطا شده در بازه | Flow | مقادیر و حجم عملیات | [~] تعریف دقیق ستون کنترل شود |
| وصول تسهیلات طی دوره | مبلغ وصول‌شده در بازه | Flow | مقادیر و حجم عملیات | [~] |
| مانده پایان دوره | موجودی/مانده در پایان بازه | Stock | مانده‌ها و وضعیت‌ها | [~] |
| درآمد تجمعی تا قبل از ماه جاری | درآمد از ابتدای سال مالی تا پایان ماه قبل | YTD flow | درآمدها | [~] |
| اصلاح درآمد تجمعی | تعدیل رقم درآمد قبلی | Adjustment | ویژگی اصلاحیِ همان سنجه | [~] |
| درآمد تجمعی اصلاح‌شده | مقدار YTD پس از اصلاح | YTD flow (restated) | درآمدها | [~] |
| درآمد ماه جاری | درآمد منتسب به ماه گزارش | Monthly flow | درآمدها | [~] |
| درآمد تجمعی تا پایان ماه جاری | مقدار YTD جاری | YTD flow | درآمدها | [~] |

**وضعیت پس از کنترل workbook:** نام‌ها و معنای متنی سرستون‌ها اکنون با گزارش agent تأیید شده‌اند. روابط اصلاحات، جهت علامت وصولی و برخی ماهیت‌های اقتصادی هنوز تصمیم نهایی مالک را لازم دارند؛ بنابراین این جدول هنوز قرارداد اجرایی استخراج نیست.

### 5.3 تفکیک پیشنهادی Metric و Dimension

| Metric مفهومی | Dimension اصلی | سنجه/زمان | نکته |
|---|---|---|---|
| مانده تسهیلات | نوع تسهیلات | ابتدا/پایان دوره | دو زمان مشاهده متفاوت؛ نباید با هم جمع شوند |
| اعطای تسهیلات | نوع تسهیلات | جریان دوره | فقط اگر ستون واقعاً پرداخت/اعطا را نشان دهد |
| وصول تسهیلات | نوع تسهیلات | جریان دوره | از اعطا مستقل است |
| درآمد تسهیلات | نوع تسهیلات | ماهانه و YTD | ماهانه و YTD دو مبنای زمانی متفاوت‌اند |
| اصلاحات مانده/درآمد | سنجه پایه + نوع اصلاح | مقدار اصلاحی | رکورد اقتصادی مستقل نیست؛ باید به مقدار مربوط متصل بماند |

### 5.4 خلاصه و کنترل‌ها

- [x] A11 «درآمد تسهیلات اعطایی» خلاصه‌ای هم‌پوشان با درآمدهای تفصیلی H:L است.
- [x] تطبیق دقیق: B11=H33، C11=I33، D11=J33، E11=K33 و F11=L33؛ مقادیر هر زوج برابرند.
- [x] هر ستون B:L در ردیف ۳۳ از نظر عددی برابر مجموع همان ستون در ردیف‌های ۲۰:۳۲ است.
- [x] ردیف ۳۳ مقدار ثابت دارد و فرمول Excel نیست؛ آن را جمع کنترلی بدانیم، نه فرمول محاسباتی workbook.
- [ ] تعیین شود خلاصه و جمع کنترلی در استاندارد اجرایی به‌صورت control values استخراج شوند یا فقط هنگام ingestion برای validation خوانده شوند؛ در هر حالت نباید با اجزا دوباره‌شماری شوند.
- [ ] تعیین شود در استاندارد اجرایی، خلاصه و جمع به‌عنوان control values جداگانه استخراج می‌شوند یا فقط برای validation زمان ingestion خوانده می‌شوند؛ در هر حالت نباید با اجزا دوباره‌شماری شوند.

### 5.5 ابهام‌ها و موارد باز مخصوص تسهیلات

- [!] ماهیت درآمدهای H:L در A28 و A29 روشن نیست؛ گزارش آن‌ها را در جمع درآمد تسهیلات قرار می‌دهد، اما ماهیت اقتصادی (سود، کارمزد، بازیافت طلب یا مورد دیگر) را تعیین نمی‌کند.
- [~] «تسهیلات ارزی» در این جدول یک ردیف مستقل است؛ تفکیک ارز یا امکان وجود بُعد ارز برای سایر انواع از این بخش قابل اثبات نیست.
- [!] محتوای «سایر تسهیلات» معلوم نیست؛ عنوان تجمیعی حفظ شود و اجزای پنهان فرض نشوند.
- [x] سرستون‌ها و معنای متنی ستون‌های A:L با workbook کنترل شد؛ جزئیات در `saman_reply_1.md`.
- [x] واحد بخش A18، میلیون ریال است؛ هیچ تفکیک مبلغ اسمی به ارز خارجی در این بخش دیده نمی‌شود.
- [~] روابط D=B+C، G=D+E+F، J=H+I و L=J+K در همه ردیف‌های ۲۰:۳۳ عددی برقرارند؛ تأیید آن‌ها به‌عنوان قواعد کسب‌وکار لازم است.
- [~] ستون F با عنوان وصولی است، اما مقادیر مشاهده‌شده منفی یا صفرند؛ قاعده علامت بدون تأیید مالک تثبیت نشود.
- [~] ستون‌های C و I اصلاحات‌اند و D و J مقادیر اصلاح‌شده؛ اتصال حسابداری دقیق اصلاحات هنوز نیازمند تأیید است.
- [x] در محدوده A17:L33 سلول خالی، فرمول یا merged cell وجود ندارد؛ تعداد سلول‌های غیرخالی ۱۸۲ است.
- [ ] بررسی شود آیا ستون/مقدار تعداد قرارداد یا تعداد تسهیلات نیز در نمونه یا نسخه‌های دیگر وجود دارد؛ در این نمونه نباید وجود آن فرض شود.

### 5.7 شواهد تکمیلی حاصل از کنترل workbook (گزارش `saman_reply_1.md`)

- [x] محدوده A17:L33 شامل ۱۸۲ سلول غیرخالی است؛ merged cell، فرمول یا سلول خالی مشاهده نشده است.
- [x] ردیف ۱۹ تنها ردیف سرستون است و سرستون چندسطحی وجود ندارد.
- [x] عنوان بخش A17 «وضعیت تسهیلات اعطایی» و واحد A18 «کلیه مبالغ به میلیون ریال است» است.
- [x] همه ۱۳ ردیف A20:A32 و ردیف جمع A33 رونویسی شده‌اند؛ متن خام منبع دارای فاصله ASCII انتهایی است. حذف فاصله در canonicalization نباید متن خام را از بین ببرد.
- [x] خلاصه A11 با ردیف جمع تفصیلی ۳۳ برای پنج ستون درآمدی برابر است: B11=H33، C11=I33، D11=J33، E11=K33، F11=L33.
- [x] ستون‌های H/J/K/L به‌ترتیب درآمد تجمعی تا پایان ماه قبل، مقدار تجمعی اصلاح‌شده، درآمد ماه جاری و درآمد تجمعی پایان ماه جاری‌اند.
- [~] تاریخ شروع سال مالی و تاریخ دقیق آغاز ماه از این جدول به‌تنهایی مشخص نیست.
- [!] عنوان A28 و A29 برای تعیین ماهیت اقتصادی درآمد کافی نیست.
- [!] «سایر تسهیلات» A32 تجمیعی و فاقد breakdown در این بخش است.

**مرجع شواهد:** `dbReports/saman_reply_1.md`، بخش‌های ۱ تا ۱۰. مقادیر سلولی کامل و قالب‌های عددی در همان گزارش آمده‌اند.

### 5.6 معیار تکمیل تحلیل تسهیلات

این بخش فقط زمانی کامل می‌شود که:
1. تمام سرستون‌ها و مقادیر ستون‌های B:L از workbook اصلی عیناً ثبت و تفسیرشان مستند شده باشد؛
2. تمام ۱۳ عنوان ردیف A20:A32 تعیین تکلیف شده باشند؛
3. هر سنجه به Metric مفهومی و هر نوع محصول به Dimension یا طبقه مستقلِ مستدل نگاشت شده باشد؛
4. واحد، scale و دوره هر سنجه مشخص باشد؛
5. رابطه A11 و A33 با جزئیات روشن و بدون دوباره‌شماری تعریف شده باشد؛
6. ابهام A28/A29 و تسهیلات ارزی تعیین تکلیف شده باشد یا صریحاً BLOCKED باقی بماند؛
7. مالک محصول نگاشت نهایی را تأیید کند.

---

---

## 5.8 تحلیل هزینه‌های مالی — A81:F87

**مبنای شواهد:** متن سرستون‌ها، عنوان ردیف‌ها و مقادیر B:F توسط مالک از workbook رونویسی شده است؛ کنترل مستقل مجدد فایل اصلی در این مرحله انجام نشده است.

- عنوان بخش A81: «هزینه‌های مالی».
- واحد A82: میلیون ریال.
- B: هزینه تجمعی تا پایان ۱۴۰۵/۰۶/۳۱، C: اصلاحات، D: هزینه تجمعی اصلاح‌شده تا همان تاریخ، E: هزینه یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰، F: هزینه تجمعی تا پایان ۱۴۰۵/۰۷/۳۰.
- طبق BANK-M-010، D مقدار canonical اصلاح‌شده است؛ B و C برای ردیابی/کنترل‌اند و با D جمع نمی‌شوند.
- ردیف‌های A84 و A85 هر پنج مقدار صفر صریح دارند؛ صفر به معنی حذف Metric یا نبود ردیف نیست.
- ردیف A86 «سایر هزینه‌های مالی» مقادیر B:F برابر ۳,۰۰۰,۰۰۰؛ ۰؛ ۳,۰۰۰,۰۰۰؛ ۵۰۰,۰۰۰؛ ۳,۵۰۰,۰۰۰ دارد.
- ردیف A87 «جمع» در هر پنج ستون برابر مجموع A84:A86 است و فقط کنترل/جمع است.

| ردیف | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|
| A84 — هزینه مالی تسهیلات دریافتی از سایر بانک‌ها و مؤسسات اعتباری | ۰ | ۰ | ۰ | ۰ | ۰ |
| A85 — هزینه مالی تسهیلات دریافتی از بانک مرکزی | ۰ | ۰ | ۰ | ۰ | ۰ |
| A86 — سایر هزینه‌های مالی | ۳,۰۰۰,۰۰۰ | ۰ | ۳,۰۰۰,۰۰۰ | ۵۰۰,۰۰۰ | ۳,۵۰۰,۰۰۰ |
| A87 — جمع | ۳,۰۰۰,۰۰۰ | ۰ | ۳,۰۰۰,۰۰۰ | ۵۰۰,۰۰۰ | ۳,۵۰۰,۰۰۰ |

**تطبیق خلاصه/تفصیل:** مقادیر A59 در ستون‌های B:F دقیقاً با A87 برابرند: ۳,۰۰۰,۰۰۰؛ ۰؛ ۳,۰۰۰,۰۰۰؛ ۵۰۰,۰۰۰؛ ۳,۵۰۰,۰۰۰. بنابراین در این نمونه، A59 خلاصه همان هزینه‌های تفصیلی A84:A86 است. A59 و A87 و اجزای A84:A86 نباید هم‌زمان به‌عنوان هزینه‌های مستقل جمع شوند. ردیف‌های A84:A86 سطح تفصیلی مبنای تحلیل‌اند؛ A59 و A87 کنترل/تطبیق‌اند.

**نگاشت مفهومی پیشنهادی:** یک Metric به نام `financial_expense` با Dimension پیشنهادی `financial_expense_type` و سه عضو مطابق عناوین A84:A86. عملیاتی/غیرعملیاتی بودن این هزینه‌ها از شواهد فعلی تعیین نشده و باز می‌ماند.

**تصمیم کاری SAM-M-013:** رابطه عددی A59، A87 و اجزای A84:A86 در این نمونه تأیید شد؛ سطح تفصیل مبنای تحلیل و سطوح خلاصه/جمع فقط کنترل‌اند. وضعیت: پیش‌نویس فنی قابل بازبینی، نه تأیید نهایی مالک درباره طبقه‌بندی عملیاتی.

## 5.9 تحلیل سایر درآمدها و هزینه‌های غیرعملیاتی — A88:F95

**مبنای شواهد:** داده‌های این بخش توسط مالک رونویسی شده‌اند؛ کنترل مستقل مجدد workbook در این مرحله انجام نشده است. واحد A89 طبق رونویسی مالک، میلیون ریال است.

- A88 عنوان بخش «سایر درآمدها و هزینه‌های غیرعملیاتی» است.
- B: مقدار تجمعی تا پایان ۱۴۰۵/۰۶/۳۱، C: اصلاحات، D: مقدار تجمعی اصلاح‌شده تا همان تاریخ، E: مقدار یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰، F: مقدار تجمعی تا پایان ۱۴۰۵/۰۷/۳۰.
- D مقدار اصلاح‌شده canonical است؛ B و C اجزای ردیابی/کنترل‌اند.
- عناوین ردیف‌های A91:A94 صراحتاً «سود (زیان)» هستند. علامت مقدار باید حفظ شود؛ از مثبت‌بودن نمونه حاضر یا از علامت به‌تنهایی، قاعده طبقه‌بندی درآمد/هزینه استنتاج نمی‌شود.
- نگاشت مفهومی موقت: یک Metric با شناسه پیشنهادی `non_operating_profit_loss` و Dimension پیشنهادی `non_operating_item_type`؛ اعضای Dimension همان چهار عنوان منبع A91:A94 هستند. «سایر» A94 بدون breakdown باقی می‌ماند.
- A95 جمع کنترلی ردیف‌های A91:A94 است و Metric مستقل نیست.

| ردیف | شرح | D: تجمعی اصلاح‌شده قبلی | E: ماه جاری | F: تجمعی جاری |
|---|---|---:|---:|---:|
| A91 | سود (زیان) ناشی از فروش دارایی‌های ثابت مشهود و نامشهود | ۱,۳۶۰,۷۹۱ | ۰ | ۱,۳۶۰,۷۹۱ |
| A92 | سود (زیان) ناشی از فروش وثایق تملیکی | ۷,۳۳۹,۴۱۶ | ۰ | ۷,۳۳۹,۴۱۶ |
| A93 | سود (زیان) ناشی از فروش سرمایه‌گذاری‌ها | ۵۸۶,۴۰۵ | ۱,۶۴۵,۸۹۷ | ۲,۲۳۲,۳۰۲ |
| A94 | سایر | ۱۱,۰۴۴,۸۹۱ | ۸,۱۱۲,۹۴۶ | ۱۹,۱۵۷,۸۳۷ |
| A95 | جمع | ۲۰,۳۳۱,۵۰۳ | ۹,۷۵۸,۸۴۳ | ۳۰,۰۹۰,۳۴۶ |

جمع D، E و F ردیف‌های A91:A94 به‌ترتیب با A95 برابر است؛ همچنین برای هر چهار قلم D+E=F برقرار است. ردیف A95 فقط کنترل است.

**تصمیم کاری SAM-M-014:** مقادیر سود/زیان با علامت منبع حفظ شوند؛ یک Metric مفهومی و Dimension نوع قلم، نگاشت اولیه است. قاعده حسابداری علامت و طبقه‌بندی سود/زیان در نمونه منفی هنوز آزموده نشده است. وضعیت: پیش‌نویس فنی قابل بازبینی.

## 5.10 تحلیل خالص وضعیت باز ارزی — A96:H113

**مبنای شواهد:** ساختار و مقادیر جدول توسط مالک رونویسی و معنای واحدها نیز مستقیماً توسط مالک توضیح داده شده است؛ کنترل مستقل مجدد workbook در این مرحله انجام نشده است.

- A96 عنوان «خالص وضعیت باز ارزی» و A97 واحد اعلامی «کلیه مبالغ به میلیون ریال است» است.
- A98:A99 سرستون‌های جدول را تشکیل می‌دهند؛ ارز در A و مقادیر پولی در B:F قرار دارند.
- **تفسیر تأییدشده توسط مالک:** تمام مقادیر B:F معادل ریالی وضعیت ارزی‌اند؛ مقدار خود ارز به واحد خارجی در این جدول گزارش نشده است. بنابراین عبارت منبع «مبلغ ارزی» در سرستون B به‌تنهایی نباید باعث تفسیر B:F به‌عنوان تعداد واحد ارز شود.
- B: معادل ریالی مانده ابتدای سال تا ۱۴۰۵/۰۶/۳۱؛ C: اصلاحات؛ D: معادل ریالی مانده ابتدای سال، اصلاح‌شده؛ E: تغییرات ریالی طی دوره؛ F: معادل ریالی مانده تا پایان ۱۴۰۵/۰۷/۳۰.
- D مقدار اصلاح‌شده مبنای مانده ابتدای دوره است؛ B و C برای ردیابی/کنترل‌اند. E تغییر خالص گزارش‌شده است، نه حجم ناخالص معاملات ارزی.
- G تاریخ نرخ حواله و H نرخ هر یک واحد ارز به ریال است. در نمونه ارسالی تاریخ نرخ ۱۴۰۵/۰۷/۳۰ است. برای مثال، نرخ دلار ۱,۸۲۷,۲۳۵ ریال به ازای هر دلار است.
- H نرخ ریال به ازای یک واحد ارز است؛ **نباید B:F را در H ضرب کرد**، زیرا B:F از قبل معادل ریالی‌اند. واحد H (ریال به ازای یک واحد ارز) از مقیاس «میلیون ریال» مبالغ B:F جداست.
- نگاشت مفهومی اولیه: Metric پیشنهادی `net_open_fx_position`، با Dimension نوع ارز. D و F مانده در دو نقطه زمانی و E تغییر خالص طی دوره‌اند؛ این تغییر را به‌عنوان گردش ناخالص خرید/فروش تعبیر نکنید.
- چهارده ارز در ردیف‌های A100:A113 گزارش شده‌اند: درهم، دلار استرالیا، دلار کانادا، فرانک، یوان، یورو، پوند، روپیه هند، ین، وون، ریال عمان، روبل، لیر ترکیه و دلار. عنوان‌های کوتاه مانند «فرانک» و «دلار» عیناً حفظ شوند؛ گونه/کشور از منبع استنتاج نشود.
- رابطه D+E=F برای هر ۱۴ ردیف طبق مقادیر رونویسی‌شده برقرار است؛ جمع کل ارزها در این محدوده ارائه نشده است.

**تصمیم کاری SAM-M-015:** واحد B:F معادل ریالی (میلیون ریال) و H نرخ ریال به ازای یک واحد ارز است؛ تبدیل مجدد B:F با H ممنوع است. این تفسیر واحد با توضیح صریح مالک تأیید شده؛ شناسه Metric و مدل‌سازی نهایی هنوز پیش‌نویس فنی است.

## 5.11 توضیحات و اصلاحات گزارش — A114:A118

- A114 عنوان کادر توضیحات اصلاحات است.
- A115 متن توضیحی: «اصلاحات به دلیل ثبت اسناد حسابداری تعدیلی می باشد».
- A116 عنوان کادر توضیحات مربوط به دوره یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰ است؛ متن توضیحی دیگری در داده ارسالی وجود ندارد.
- A117 خالی است.
- A118 عنوان کادر توضیحات مربوط به اطلاعات تجمعی از ابتدای سال تا پایان ۱۴۰۵/۰۷/۳۰ است؛ متن توضیحی دیگری در داده ارسالی وجود ندارد.
- A115 یک یادداشت عمومی درباره علت ثبت اصلاحات است؛ Metric یا Dimension جدید ایجاد نمی‌کند و به‌تنهایی جزئیات هر اصلاح یا دوره اثر آن را تعیین نمی‌کند.

**تصمیم کاری SAM-M-016:** یادداشت A115 به‌عنوان metadata/توضیح عمومی گزارش نگهداری شود؛ کادرهای خالی داده محسوب نمی‌شوند. وضعیت: پیش‌نویس فنی قابل بازبینی.


## 5.12 تحلیل سپرده‌گذاری نزد بانک‌ها، اوراق بدهی و سرمایه‌گذاری در سهام — A34:F54

### A34:F41 — سپرده‌گذاری نزد بانک‌ها
- واحد همه مبالغ: میلیون ریال.
- چهار ردیف جزئی: سپرده دیداری ریالی، دیداری ارزی، مدت‌دار ریالی و مدت‌دار ارزی.
- نگاشت پیشنهادی: Metric `bank_deposit_balance`؛ دو Dimension مستقل `bank_deposit_term_type` (دیداری/مدت‌دار) و `currency_class` (ریالی/ارزی).
- D مانده آغاز دوره اصلاح‌شده و مقدار canonical است؛ B/C برای ردیابی و کنترل‌اند. E خالص تغییر طی ماه و F مانده پایان دوره است.
- مقادیر D/E/F ردیف‌ها: دیداری ریالی ۳۴,۵۷۰,۲۲۸ / ۲۳۶,۴۲۸- / ۳۴,۳۳۳,۸۰۰؛ دیداری ارزی ۴,۱۸۶,۹۶۸,۵۸۶ / ۴۲۵,۸۲۲,۵۸۹ / ۴,۶۱۲,۷۹۱,۱۷۵؛ مدت‌دار ریالی ۱۱۲,۷۰۰,۰۰۰ / ۵۶,۲۰۰,۰۰۰- / ۵۶,۵۰۰,۰۰۰؛ مدت‌دار ارزی ۲۵,۰۴۰,۶۰۴ / ۲۲,۸۵۶,۰۸۶- / ۲,۱۸۴,۵۱۸.
- جمع A41 کنترل است؛ D/E/F = ۴,۳۵۹,۲۷۹,۴۱۸ / ۳۴۶,۵۳۰,۰۷۵ / ۴,۷۰۵,۸۰۹,۴۹۳. مقدار ارزی در این جدول معادل ریالی است و مقدار اسمی ارز گزارش نشده.

### A42:F47 — سرمایه‌گذاری در اوراق بدهی
- Metric پیشنهادی `debt_security_investment_balance`؛ Dimension `debt_security_type` با اعضای اوراق بهادار دولتی و سایر اوراق.
- D مانده آغاز دوره اصلاح‌شده، E خالص تغییر گزارش‌شده و F مانده پایان دوره است؛ واحد میلیون ریال.
- اوراق دولتی D/E/F = ۲۸۱,۱۹۷,۶۷۵ / ۹۲,۶۹۳,۰۵۴- / ۱۸۸,۵۰۴,۶۲۱؛ سایر اوراق = ۶,۲۸۱,۲۳۶ / ۵,۲۶۵,۰۳۱- / ۱,۰۱۶,۲۰۵.
- جمع A47 کنترل است: ۲۸۷,۴۷۸,۹۱۱ / ۹۷,۹۵۸,۰۸۵- / ۱۸۹,۵۲۰,۸۲۶.

### A48:F54 — سرمایه‌گذاری در سهام
- Metric پیشنهادی `equity_investment_balance`؛ Dimension `equity_investment_horizon` با اعضای کوتاه‌مدت و بلندمدت.
- ردیف ذخیره کاهش ارزش عضو Dimension مدت سرمایه‌گذاری نیست؛ Metric جداگانه پیشنهادی `equity_investment_impairment_allowance` است. مقدار آن در نمونه در تمام ستون‌ها صفر است؛ قاعده مقدار غیرصفر هنوز بررسی نشده.
- کوتاه‌مدت D/E/F = ۴,۹۵۶ / ۰ / ۴,۹۵۶؛ بلندمدت = ۶۹,۴۵۳,۴۳۳ / ۲۰۱,۵۵۳- / ۶۹,۲۵۱,۸۸۰؛ ذخیره کاهش ارزش در تمام ستون‌ها صفر.
- جمع A54 کنترل است: ۶۹,۴۵۸,۳۸۹ / ۲۰۱,۵۵۳- / ۶۹,۲۵۶,۸۳۶.

### قواعد مشترک و تصمیم‌های کاری
- در هر سه جدول D معیار مانده آغاز دوره اصلاح‌شده است؛ B مقدار اولیه و C اصلاحات فقط برای ردیابی/کنترل‌اند. E تغییر خالص گزارش‌شده و F مانده پایان دوره است.
- D+E=F در ردیف‌های گزارش‌شده برقرار است؛ این رابطه فقط کنترل سازگاری است و مقدار منبع را جایگزین نمی‌کند.
- E حجم ناخالص خرید، فروش، دریافت یا پرداخت را نشان نمی‌دهد. نگاشت آن به Metric مستقل یا ویژگی دوره‌ای در مدل عمومی باز است (SAM-M-018).
- پیشنهادهای Metric/Dimension فوق با شناسه SAM-M-017 ثبت می‌شوند؛ پیش‌نویس فنی‌اند و تأیید نهایی یا مجوز پیاده‌سازی نیستند.

## 6. تصمیم‌ها و پرسش‌های باز برای مالک

| ID | موضوع | وضعیت | تصمیم/اقدام لازم |
|---|---|---|---|
| SAM-M-001 | درآمدهای A28/A29 | [!] | ماهیت اقتصادی و نگاشت canonical با مالک تعیین شود |
| SAM-M-002 | تسهیلات ارزی A30 | [~] | ردیف مستقل در این جدول؛ نیاز به تفکیک ارز در سایر بخش‌ها روشن نیست |
| SAM-M-003 | خلاصه A11 و جمع A33 | [x]/[~] | تطبیق عددی اثبات شد؛ نحوه استخراج control values باز است |
| SAM-M-004 | اصلاحات C و I | [~] | روابط عددی روشن؛ تعریف حسابداری و اتصال نیازمند تصمیم است |
| SAM-M-005 | واحد و scale | [x]/[~] | واحد این بخش میلیون ریال؛ تعمیم به سایر بخش‌ها ممنوع تا بررسی مستقل |
| SAM-M-006 | ستون‌های A:L | [x] | سرستون‌ها و مقادیر A17:L33 کنترل و گزارش شده‌اند |
| SAM-M-007 | سایر تسهیلات A32 | [!] | breakdown در این بخش افشا نشده؛ عنوان تجمیعی حفظ شود |
| SAM-M-008 | علامت و تعریف وصولی F | [~] | مقادیر منفی/صفر؛ قاعده علامت نیازمند تأیید |
| SAM-M-009 | شروع سال مالی/ماه | [~] | تاریخ‌های پایان روشن؛ تاریخ شروع در این بخش تصریح نشده است |
| SAM-M-010 | Metricهای بخش تسهیلات | [~] | چهار Metric پایه و Dimension نوع تسهیلات در پیش‌نویس `BANK_SAMAN_LOANS_METRIC_CATALOGUE_DRAFT.md` ثبت شد؛ تأیید نهایی و موارد باز باقی است |
| SAM-M-011 | Metricهای بخش سپرده‌ها | [~] | چهار Metric پایه و Dimension نوع/محصول سپرده در پیش‌نویس ثبت شد؛ بخش مربوط به D با SAM-M-012 اصلاح شد |
| SAM-M-012 | معیار مقدار اصلاح‌شده در جدول سپرده‌ها | [x] | D معیار مانده آغاز دوره پس از اصلاح و J معیار هزینه سود YTD پس از اصلاح است؛ B/H و C/I برای ردیابی/کنترل‌اند |
| SAM-M-013 | تطبیق هزینه مالی A59 با جزئیات A84:A86 و جمع A87 | [~] | هر پنج ستون B:F برابر است؛ A84:A86 تفصیل مبنا و A59/A87 کنترل‌اند؛ ماهیت عملیاتی/غیرعملیاتی باز است |
| SAM-M-014 | سود/زیان غیرعملیاتی A91:A94 | [~] | یک Metric سود/زیان با Dimension نوع قلم پیشنهاد شد؛ علامت حفظ شود؛ قاعده ماهوی نمونه منفی هنوز آزموده نشده است |
| SAM-M-015 | خالص وضعیت باز ارزی A96:H113 | [~] | مالک تأیید کرد B:F معادل ریالی (میلیون ریال) است؛ H نرخ ریال به ازای یک واحد ارز است و نباید در B:F ضرب شود؛ نگاشت Metric/Dimension پیش‌نویس است |
| SAM-M-016 | توضیحات اصلاحات A114:A118 | [~] | A115 علت کلی اصلاحات را اسناد حسابداری تعدیلی می‌داند؛ سایر کادرهای توضیحی خالی/فاقد متن تکمیلی‌اند؛ Metric جدیدی ایجاد نمی‌شود |
| SAM-M-017 | Metric/Dimension سرمایه‌گذاری‌ها A34:F54 | [~] | پیشنهاد: مانده سپرده بانکی با دو Dimension (نوع دیداری/مدت‌دار و طبقه ریالی/ارزی)، مانده اوراق بدهی با نوع اوراق، مانده سهام با کوتاه/بلندمدت و Metric جدا برای ذخیره کاهش ارزش؛ پیش‌نویس فنی و نیازمند بازبینی |
| SAM-M-018 | تفسیر تغییر E در A34:F54 | [~] | E تغییر خالص/افزایش‌کاهش گزارش‌شده است؛ حجم ناخالص عملیات نیست. نحوه نگاشت به Metric مستقل یا مشخصه دوره‌ای در مدل عمومی باز است |

---

## 7. گزارش پیشرفت

| بخش | وضعیت | شاهد/یادداشت |
|---|---|---|
| پرونده اختصاصی بانک سامان ایجاد شد | [x] | همین سند |
| چارچوب و قواعد مالک ثبت شد | [x] | بخش 2 |
| مشخصات نمونه ثبت شد | [x] | بخش 3 |
| چک‌لیست جامع مراحل تعریف شد | [x] | بخش 4 |
| کنترل سلولی و تحلیل مستند بخش تسهیلات انجام شد | [x] | `dbReports/saman_reply_1.md`؛ بخش 5 این چک‌لیست |
| فهرست Metricهای بخش تسهیلات تدوین شد | [x] | `BANK_SAMAN_LOANS_METRIC_CATALOGUE_DRAFT.md`؛ پیش‌نویس فنی SAM-M-010 |
| تحلیل مفهومی اولیه بخش سپرده‌ها انجام شد | [x] | موجودی منبع و `BANK_SAMAN_DEPOSITS_METRIC_CATALOGUE_DRAFT.md`؛ پیش‌نویس فنی SAM-M-011؛ کنترل مستقیم همه سلول‌های workbook هنوز لازم است |
| تحلیل اولیه هزینه‌های مالی، سود/زیان غیرعملیاتی، وضعیت باز ارزی و یادداشت‌ها انجام شد | [x] | بخش‌های 5.8 تا 5.11؛ بر پایه رونویسی و توضیح مالک، نه کنترل مستقل مجدد workbook |
| تحلیل اولیه سپرده‌گذاری نزد بانک‌ها، اوراق بدهی و سرمایه‌گذاری سهام انجام شد | [x] | بخش 5.12؛ A34:F54 بر پایه رونویسی مالک؛ نگاشت‌ها پیش‌نویس فنی‌اند |
| ثبت یکپارچه اولیه Metric/Dimension برای بخش‌های بررسی‌شده | [x] | `BANK_SAMAN_MONTHLY_METRIC_DIMENSION_REGISTER_DRAFT.md`؛ پیش‌نویس فنی و محدود به بخش‌های بررسی‌شده |
| تأیید مالک درباره ابهام‌های ماهوی تسهیلات | [~] | موارد SAM-M-001 تا SAM-M-009 |
| استاندارد ماهانه بانک سامان نهایی شد | [ ] | هنوز انجام نشده |
| استاندارد اجرایی قابل مدیریت از UI آماده شد | [ ] | خارج از مرحله فعلی |
| کد/DB/schema تغییر کرد | [ ] | عمداً هیچ تغییری انجام نشده |

## 8. تغییرات و تاریخچه تصمیم‌ها

- **2026-11-09:** سند اختصاصی بانک سامان ایجاد شد؛ تصمیم‌های قطعی درباره هویت بانک، استفاده از جزئیات، نگهداری خلاصه‌ها برای کنترل و چارچوب دسته‌بندی ثبت شد. چک‌لیست انتهابه‌انتها اضافه شد. تحلیل اولیه بخش تسهیلات A17:L33 طبق گام اجرایی بعدی درج شد. هیچ کد، schema یا داده‌ای تغییر نکرد.

- **2026-11-09 (تکمیل بررسی تسهیلات):** گزارش `dbReports/saman_reply_1.md` دریافت و با چک‌لیست تطبیق داده شد. سرستون‌ها، واحد، دوره، مقادیر و تطبیق summary/detail ثبت شدند؛ ابهام‌های ماهوی و تصمیم‌های نیازمند مالک باز نگه داشته شدند. هیچ کد، schema یا داده‌ای تغییر نکرد.

- **2026-11-09 (SAM-M-010):** فهرست اولیه Metricهای تسهیلات در سند مستقل ثبت شد. این تصمیم پیش‌نویس فنی است و مجوز پیاده‌سازی نیست.

- **2026-11-09 (SAM-M-011):** فهرست اولیه Metricهای سپرده‌ها در سند مستقل ثبت شد. در نسخه اولیه ستون D مسدود ماند؛ این برداشت با توضیح مالک در SAM-M-012 اصلاح شد.

- **2026-11-09 (SAM-M-012):** مالک تصریح کرد در ساختار «مقدار اولیه + اصلاحات + مقدار اصلاح‌شده»، مقدار اصلاح‌شده معیار اصلی است؛ برابر بودن مقدار اصلاح‌شده با مقدار اولیه در بعضی ردیف‌ها این قاعده را تغییر نمی‌دهد. این قاعده برای جدول سپرده‌ها اعمال شد: D مقدار اصلاح‌شده مانده آغاز دوره و J مقدار اصلاح‌شده هزینه سود تجمعی است. B/H و C/I برای ردیابی/کنترل‌اند و نباید با مقدار نهایی دوباره‌شماری شوند. این تصمیم در سطح استاندارد مادر نیز با BANK-M-010 ثبت شد. هیچ کد، schema، migration یا داده‌ای تغییر نکرد.

- **2026-11-09 (SAM-M-013):** بر پایه رونویسی مالک، هر پنج مقدار B:F ردیف خلاصه A59 با جمع A87 برابر است؛ A87 نیز با جمع A84:A86 تطبیق دارد. جزئیات A84:A86 مبنای تحلیل و A59/A87 کنترل هستند. طبقه‌بندی عملیاتی/غیرعملیاتی هزینه‌ها باز ماند.

- **2026-11-09 (SAM-M-014):** برای اقلام A91:A94 یک Metric مفهومی سود/زیان غیرعملیاتی با Dimension نوع قلم پیشنهاد شد؛ مقدار علامت‌دار منبع حفظ می‌شود و A95 فقط کنترل جمع است. این نگاشت پیش‌نویس فنی است؛ قاعده حسابداری علامت در نمونه دارای مقدار منفی هنوز آزموده نشده است.

- **2026-11-09 (SAM-M-015):** مالک تأیید کرد مقادیر B:F در جدول A96:H113 معادل ریالی وضعیت ارزی و بر حسب میلیون ریال‌اند؛ H نرخ هر واحد ارز به ریال است، نه مبلغ ریالی مانده. B:F نباید مجدداً در H ضرب شوند. D مانده ابتدای دوره اصلاح‌شده، E تغییر خالص و F مانده پایان دوره است؛ G تاریخ نرخ و H نرخ‌اند. هیچ مقدار اسمی ارز خارجی در این جدول گزارش نشده است.

- **2026-11-09 (SAM-M-016):** A115 علت کلی اصلاحات را ثبت اسناد حسابداری تعدیلی اعلام می‌کند؛ کادرهای A116 و A118 عنوان محل توضیح دوره‌ای/تجمعی‌اند و متن تکمیلی ندارند؛ A117 خالی است. هیچ Metric یا Dimension جدیدی از این بخش ایجاد نمی‌شود.

- **2026-11-10 (SAM-M-017):** سه جدول A34:F54 بررسی شدند. پیشنهادهای Metric/Dimension برای مانده سپرده نزد بانک‌ها، سرمایه‌گذاری اوراق بدهی، سرمایه‌گذاری سهام و ذخیره کاهش ارزش سهام در دفتر یکپارچه ثبت شدند. این پیشنهادها هنوز تأیید نهایی مالک یا مجوز پیاده‌سازی نیستند.

- **2026-11-10 (SAM-M-018):** تغییر ستون E در سه جدول به‌عنوان تغییر خالص گزارش‌شده حفظ شد؛ آن را حجم ناخالص عملیات تلقی نمی‌کنیم. نحوه مدل‌سازی آن در سطح عمومی باز است.

هیچ کد، schema، migration یا داده‌ای تغییر نکرد.



---

### Absorbed: BANK_webmellat_MONTHLY_STANDARD_WORKING.md

# BANK MELLAT — EXCEL SAMPLE ANALYSIS

**نوع خروجی:** بررسی تحلیلی نمونه؛ پیش‌نویس فنی برای تکمیل استاندارد مادر، نه استاندارد اجرایی نهایی.  
**فایل بررسی‌شده:** `excel/webmellat.xlsx`  
**مبنای مقایسه:** `dbReports/BANK_MASTER_STANDARD_WORKING_CHECKLIST.md` و `dbReports/BANK_SAMAN_MONTHLY_STANDARD_WORKING_CHECKLIST.md`.  
**محدودهٔ تغییر:** فقط همین گزارش جدید ایجاد شده است؛ فایل اکسل، کد، استانداردها، دیتابیس، schema و سایر فایل‌های پروژه تغییر نکرده‌اند. تستی اجرا نشده است.

## ۱. خلاصه اجرایی

Workbook یک Sheet قابل مشاهده دارد و خود فایل در A3 عنوان `گزارش فعالیت ماهانه` و در چند سرستون دورهٔ یک‌ماههٔ منتهی به ۱۴۰۵/۰۷/۳۰ را نشان می‌دهد. واحد اعلامی در سرعنوان‌های بخش‌ها «میلیون ریال» است. فایل یک الگوی چندبخشی مشابه نمونهٔ بررسی‌شدهٔ بانک سامان دارد: درآمد عملیاتی، وضعیت تسهیلات، سپرده‌گذاری بانک، سرمایه‌گذاری اوراق/سهام، هزینه‌های عملیاتی، وضعیت سپرده مشتریان، هزینه مالی، سود/زیان غیرعملیاتی و خالص وضعیت باز ارزی.

شواهد مفهومی مهم:

- هر پنج ردیف درآمد خلاصه A11:F15 با درآمد تفصیلی تسهیلات و جمع A33 تطبیق زمانی/مقداری دارند؛ جمع و جزئیات دو سطح از یک مقدارند، نه مقادیر قابل‌جمع با هم.
- در همهٔ جدول‌های دوره‌ای که مقدار اولیه/اصلاح/اصلاح‌شده دارند، مقدار اصلاح‌شده طبق BANK-M-010 معیار canonical است؛ ستون اولیه و اصلاح برای ردیابی/کنترل حفظ می‌شوند.
- جدول هزینه سود سپرده A58 با هزینه سود تفصیلی در A62:L80 و جدول هزینه مالی A59 با A84:A87 تطبیق کامل دارند.
- فرمول‌های Excel مشاهده نشد؛ روابط زیر با کنترل مقادیر ثابت فایل بررسی شده‌اند و جایگزین اعداد منبع نیستند.
- جدول ارزی ۱۳ ارز نام‌دار و دو ردیف عددی بدون عنوان ارز دارد. مالک توضیح داد که عنوان B98 در اصل باید «معادل ریالی مبلغ ارزی» باشد و در منبع خلاصه‌نویسی شده است. بنابراین B:F مقادیر معادل ریالی‌اند و با توجه به A97، واحد آن‌ها میلیون ریال است؛ این تفسیر اکنون تأیید مستقیم مالک برای نمونه ملت دارد. نرخ H ویژگی نرخ ارز در تاریخ G است و نباید برای تبدیل دوباره B:F در آن ضرب شود.
- A120 می‌گوید ماندهٔ حساب‌های محدودشده نزد بانک‌های خارجی بااهمیت نبوده و از افشای جداگانهٔ آن در گزارش ماهانه صرف‌نظر شده است. این یادداشت شاهد «عدم افشا به‌علت اهمیت» است، نه مقدار صفر.

در چارچوب شش‌دسته‌ای گزارش فعالیت ماهانه، دسته‌های مستقل عبارت‌اند از «درآمدهای عملیاتی»، «درآمدهای غیرعملیاتی»، «هزینه‌های عملیاتی»، «هزینه‌های غیرعملیاتی»، «مانده‌ها و وضعیت‌ها» و «مقادیر و حجم عملیات». هر Header باید بر اساس ماهیت واقعی به یکی از این شش دسته نگاشت شود. نام Metricها و Dimensionهای این گزارش همگی نامزدند و تصویب نهایی نیستند؛ زیرمجموعه‌های چهار دستهٔ درآمد و هزینه نیز هنوز نهایی یا تصویب نشده‌اند. این Taxonomy فقط برای گزارش فعالیت ماهانه است و به گزارش‌های دوره‌ای ۳، ۶، ۹ و ۱۲ماهه تعمیم داده نمی‌شود.

## ۲. مشخصات و ساختار فایل

| ویژگی | مشاهده |
|---|---|
| نام فایل | `excel/webmellat.xlsx` |
| نام بانک در خود Workbook | نام «ملت» در سلول عنوان گزارش دیده نشد؛ شناسایی نمونه به نام فایل و درخواست پروژه متکی است. |
| Sheetها | یک Sheet قابل مشاهده: `Recovered_Sheet1` |
| محدوده استفاده‌شده | `A1:L120` |
| مشخصات فایل | Title و Subject خالی؛ Creator برابر `Papa` است و هویت بانک را اثبات نمی‌کند. |
| سلول‌های ادغام‌شده | `A16:F16`, `A61:F61`, `A98:A99`, `B98:F98`, `G98:H98`؛ هیچ‌کدام به‌تنهایی ساختار معنایی جدید ایجاد نمی‌کنند. |
| ردیف/ستون مخفی | ردیف یا ستون مخفی مشاهده نشد. |
| فرمول و Excel Table | فرمولی مشاهده نشد؛ Excel Table ساخت‌یافته وجود ندارد. داده‌ها در سلول‌های معمولی‌اند. |
| نوع و دوره | A3: `گزارش فعالیت ماهانه`. سرستون‌های چند بخش، یک ماه منتهی به `۱۴۰۵/۰۷/۳۰` و تجمعی از ابتدای سال مالی را تصریح می‌کنند. |
| واحدهای اعلامی | A9، A18، A35، A43، A49، A56، A63، A82، A89 و A97: `کلیه مبالغ به میلیون ریال است`. |
| قالب عددی | مقادیر پولی عموماً عدد صحیح بدون اعشار و با قالب گروه‌بندی هزارگان‌اند. صفرهای عددی صریح از سلول خالی جدا هستند. |
| یادداشت‌های پوشش | A16 ناقص‌بودن فهرست درآمد عملیاتی؛ A61 ناقص‌بودن فهرست هزینه عملیاتی؛ A120 حذف افشای جداگانهٔ حساب‌های محدودشده نزد بانک خارجی به‌دلیل کم‌اهمیت‌بودن را ذکر می‌کند. |

تاریخ انتشار Workbook ذکر نشده است. پایان دوره جاری ۱۴۰۵/۰۷/۳۰ روشن است؛ روز آغاز ماه و روز آغاز سال مالی در این نمونه تصریح نشده‌اند. ستون «تا پایان ۱۴۰۵/۰۶/۳۱» نقطهٔ پایانی دورهٔ تجمعی قبلی است، نه ستون عملکرد سال قبل.

## ۳. فهرست بخش‌ها و جداول شناسایی‌شده

| محدوده | عنوان دقیق بخش / نقش | الگوی اصلی اطلاعات |
|---|---|---|
| A3 | `گزارش فعالیت ماهانه` | عنوان گزارش |
| A8:F16 | `درآمدهای عملیاتی محقق شده` | درآمدهای خلاصه، B:F؛ A16 هشدار ناقص‌بودن پوشش |
| A17:L33 | `وضعیت تسهیلات اعطایی` | مانده و عملیات تسهیلات، به‌علاوه درآمد تفصیلی محصولی |
| A34:F41 | `سپرده گذاری ها` | مانده سپرده‌گذاری بانک نزد بانک‌ها و تغییر خالص |
| A42:F47 | `سرمایه گذاری در اوراق بدهی` | مانده اوراق بدهی و تغییر خالص |
| A48:F54 | `سرمایه گذاری در سهام` | مانده سهام، تغییر و ذخیره کاهش ارزش |
| A55:F61 | `هزینه های مرتبط با عملیات` | هزینه سود سپرده، هزینه مالی و هزینه کارمزد؛ A61 هشدار ناقص‌بودن پوشش |
| A62:L80 | `وضعیت سپرده ها` | مانده، دریافت، تسویه سپرده مشتری و هزینه سود تفصیلی |
| A81:F87 | `هزینه های مالی` | تفصیل هزینه تسهیلات دریافتی و سایر هزینه مالی |
| A88:F95 | `سایر درآمد ها و هزینه های غیر عملیاتی` | سود/زیان محقق‌شده با مقدار ماهانه و تجمعی |
| A96:H114 | `خالص وضعیت باز ارزی` | وضعیت باز به تفکیک ارز؛ دو ردیف دارای مقدار بدون عنوان ارز در 113 و 114 |
| A115:A120 | توضیحات | عنوان کادر اصلاح، عنوان کادر دوره‌ای/تجمعی و یادداشت اهمیت حساب‌های محدود خارجی |

## ۴. طبقه‌بندی مفهومی بر اساس شش دسته استاندارد مادر

| دستهٔ اصلی | شواهد این نمونه | ماهیت و محدودیت |
|---|---|---|
| درآمدهای عملیاتی | A11:A15 درآمدهای عملیاتی خلاصه؛ H:L در A20:A33 درآمد تسهیلات به تفکیک نوع | پنج عنوان درآمد عملیاتی با همان خانواده‌های مفهومیِ دیده‌شده در سامان وجود دارند؛ A16 محدودیت پوشش را یادآوری می‌کند. |
| درآمدهای غیرعملیاتی / هزینه‌های غیرعملیاتی — انتساب باز | A91:A94 سود/زیان غیرعملیاتی | اقلام سود/زیان دوطرفه‌اند؛ هر قلم باید بر اساس ماهیت واقعی به یکی از دو دسته منتسب شود. عنوان ترکیبی یا علامت به‌تنهایی کافی نیست؛ انتساب فعلاً باز است. |
| هزینه‌های عملیاتی | A58 و A60؛ H:L در A65:A80 هزینه سود سپرده به تفکیک محصول | هزینه سود سپرده و کارمزد در این نمونه دیده می‌شوند. A61 محدودیت پوشش را یادآوری می‌کند. |
| هزینه‌های عملیاتی / هزینه‌های غیرعملیاتی — انتساب باز | A59 و A84:A86 فقط به‌عنوان اقلام نیازمند تعیین ماهیت | ماهیت عملیاتی/غیرعملیاتی هزینه مالی از شواهد موجود قطعی نیست؛ این ردیف‌ها فعلاً به یکی از دو دسته هزینه‌ای منتسب نمی‌شوند. |
| مانده‌ها و وضعیت‌ها | B:D/G در A20:A32 مانده تسهیلات؛ A37:A40 سپرده‌گذاری نزد بانک‌ها؛ A45:A46 اوراق؛ A51:A53 سهام/ذخیره؛ B:D/G در A65:A79 سپرده مشتریان؛ موقعیت ارزی A100:A112 | این‌ها درآمد نیستند. مانده ذخیره کاهش ارزش A53 را بدون شواهد سودوزیانی به هزینه دوره تبدیل نکنید. موقعیت ارزی تحت تأثیر ابهام واحد/عنوان است. |
| مقادیر و حجم عملیات | E:F در A20:A32 اعطا/وصول؛ E:F در A65:A79 دریافت/تسویه سپرده؛ E36، E44، E50 تغییر خالص مانده‌های سرمایه‌گذاری؛ E100:E114 تغییر وضعیت ارزی | اعطا/وصول و دریافت/تسویه مبالغ عملیات دوره‌اند. تغییر خالص مانده با حجم ناخالص معامله برابر نیست. تعداد تراکنش/خدمت در فایل دیده نشد. |

چارچوب مادر شش‌دسته‌ای گزارش فعالیت ماهانه، جایگاه دسته‌ها را مشخص می‌کند؛ اما فهرست Metricهای نمونه سامان در سند مادر صرفاً کاندید است. یافته‌های ملت در این گزارش شواهد بین‌بانکی اضافه می‌کنند، نه تصویب خودکار Metric یا الزام همهٔ بانک‌ها.

## ۵. Metricهای احتمالی و مشخصات آن‌ها

نام Metricها به انگلیسی و `snake_case` پیشنهاد اولیه است. دوره‌ها و مقادیر اصلاحی مشخصات یک مقدارند، نه Metricهای مستقل. در موارد نامطمئن برچسب «نامزد نیازمند بررسی» آمده است.

| Metric پیشنهادی | عناوین/محل منبع | ماهیت؛ Stock/Flow | واحد و دوره | Dimensionهای کاندید | وضعیت/ابهام |
|---|---|---|---|---|---|
| `loan_income` | `درآمد تسهیلات اعطایی` A11 و درآمد H:L ردیف‌های A20:A32 | درآمد؛ Flow | میلیون ریال؛ YTD قبلی، اصلاح‌شده، ماه جاری و YTD جاری | `loan_product_type` | مشترک با سامان؛ A28:A29 از نظر ماهیت اقتصادی نیازمند تصمیم‌اند. خلاصه/تفصیل هم‌پوشان‌اند. |
| `bank_deposit_income` | `درآمد سپرده گذاری` A12 | درآمد؛ Flow | میلیون ریال؛ YTD قبلی/اصلاح‌شده، ماه و YTD جاری | در این سطر تفکیک گزارش نشده | مشترک با سامان؛ با مانده سپرده‌گذاری بانک نزد بانک‌ها یکی نیست. |
| `debt_security_income` | `درآمد اوراق بدهی` A13 | درآمد؛ Flow | میلیون ریال؛ همان بازهٔ B:F ردیف 10 | نوع اوراق فقط در صورت گزارش منبع | مشترک با سامان؛ با مانده اوراق A45:A47 ادغام نشود. |
| `investment_income` | `درآمد سرمایه گذاری ها` A14 | درآمد؛ Flow | میلیون ریال؛ همان بازهٔ B:F ردیف 10 | عنوان کلی؛ Dimension خاصی اثبات نشده | مشترک با سامان؛ عنوان دقیق به سهام یا نوع سرمایه‌گذاری خاص محدود نمی‌شود. |
| `fee_commission_income` | `درامد کارمزد` A15 | درآمد؛ Flow | میلیون ریال؛ همان بازهٔ B:F ردیف 10 | نوع خدمت در فایل تفکیک نشده | مشترک با سامان؛ A15 عنوان کلان است و جزئیات کانال/خدمت ندارد. |
| `loan_balance` | `وضعیت تسهیلات اعطایی`؛ B/D/G در ردیف‌های A20:A32 | مانده؛ Stock | میلیون ریال؛ آغاز ماه اصلاح‌شده و پایان دوره | `loan_product_type` | مشترک با سامان؛ B/C ردیابی، D مقدار اصلاح‌شدهٔ canonical بر مبنای BANK-M-010، G پایان. |
| `loan_disbursement_amount` | `تسهيلات اعطايي طي دوره` E20:E32 | عملیات؛ Flow | میلیون ریال؛ طی دوره جاری | `loan_product_type` | مشترک؛ تعداد تسهیلات گزارش نشده است. |
| `loan_collection_amount` | `تسهيلات وصولي طي دوره` F20:F32 | عملیات؛ Flow | میلیون ریال؛ طی دوره جاری | `loan_product_type` | مشترک؛ مقدارها منفی/صفرند. علامت خام حفظ شود؛ قاعده قراردادی علامت هنوز باز است. |
| `deposit_interest_expense` | `هزینه سود سپرده ها` A58 و `سود سپرده هاي سرمايه گذاري` H:L در A65:A79 | هزینه؛ Flow | میلیون ریال؛ YTD قبلی و اصلاح‌شده، ماهانه، YTD جاری | نوع محصول سپرده | مشترک با سامان؛ خلاصه A58 با جزئیات A62:L80/A80 برابر است و دوباره‌شماری نشود. |
| `financial_expense` | `هزینه های مالی` A59 و جزئیات A84:A86 | هزینه؛ Flow | میلیون ریال؛ YTD قبلی و اصلاح‌شده، ماهانه، YTD جاری | `financial_expense_type` | مشترک؛ A59/A87 خلاصه/جمع‌اند. عملیاتی یا غیرعملیاتی بودن جزئیات به‌طور مستقل روشن نیست. |
| `fee_commission_expense` | `هزینه کارمزد` A60 | هزینه؛ Flow | میلیون ریال؛ YTD قبلی و اصلاح‌شده، ماهانه، YTD جاری | نوع هزینه/خدمت فقط اگر منبع تفکیک کند | مشترک؛ منبع اعلام می‌کند فهرست هزینه‌ها کامل نیست. |
| `non_operating_profit_loss` | A91:A94 در بخش `سایر درآمد ها و هزینه های غیر عملیاتی` | سود/زیان؛ Flow، جهت درآمد/هزینه وابسته به تعریف قلم | میلیون ریال؛ YTD قبلی/اصلاح‌شده، ماه جاری و YTD جاری | `non_operating_item_type` | با سامان مشترک؛ در ملت E91 منفی است. مقدار علامت‌دار حفظ شود؛ قاعدهٔ طبقه‌بندی نتیجهٔ منفی باز است. |
| `bank_deposit_balance` | A37:A40، بخش `سپرده گذاری ها` | دارایی/مانده؛ Stock | میلیون ریال؛ ۱۴۰۵/۰۶/۳۱، تغییر ماه، ۱۴۰۵/۰۷/۳۰ | `bank_deposit_term_type` و `currency_class` | مشترک با سامان؛ E تغییر خالص است و گردش ناخالص سپرده‌گذاری نیست. |
| `debt_security_investment_balance` | A45:A46، بخش سرمایه‌گذاری اوراق بدهی | دارایی/مانده؛ Stock | میلیون ریال؛ ابتدا، تغییر خالص ماه و پایان | `debt_security_type` | مشترک؛ جمع A47 کنترلی است. |
| `equity_investment_balance` | A51:A52، بخش سرمایه‌گذاری در سهام | دارایی/مانده؛ Stock | میلیون ریال؛ ابتدا، تغییر، پایان | `equity_investment_horizon` | مشترک؛ A51 صفر و A52 دارای مانده است. |
| `equity_investment_impairment_allowance` | `ذخيره کاهش ارزش` A53 | ذخیره/مانده؛ Stock | میلیون ریال؛ ابتدا، تغییر، پایان | بُعد کوتاه‌مدت/بلندمدت از این ردیف استنتاج نشود | Metric کاندید قبلی که این نمونه مقدار غیرصفرِ منفی `-124` را نشان می‌دهد؛ علامت و نحوهٔ تجمیع ذخیره نیازمند تأیید است. آن را خودکار هزینه دوره ندانید. |
| `customer_deposit_balance` | B/D/G ردیف‌های A65:A79 در `وضعیت سپرده ها` | بدهی/مانده؛ Stock | میلیون ریال طبق A63؛ آغاز اصلاح‌شده و پایان دوره | `customer_deposit_product_type`, طبقه ارز در صورت نیاز | مشترک؛ ستون D سرعنوان منبعی مبهم دارد، اما تصمیم‌های قبلی BANK-M-010/SAM-M-012 از مقدار اصلاح‌شده و روابط برای برداشت D به‌عنوان آغاز اصلاح‌شده پشتیبانی می‌کنند. در ملت همه Cها صفرند؛ تفسیر عددی در همین فایل به‌تنهایی تفکیک‌کننده نیست. |
| `customer_deposit_receipt_amount` | `سپرده هاي دريافتي طي دوره` E65:E79 | عملیات؛ Flow | میلیون ریال؛ دوره جاری | نوع محصول سپرده | مشترک؛ با مانده سپرده یکی نیست. |
| `customer_deposit_settlement_amount` | `سپرده هاي تسويه شده طي دوره` F65:F79 | عملیات؛ Flow | میلیون ریال؛ دوره جاری | نوع محصول سپرده | مشترک؛ مقادیر منفی منبع را حفظ کنید؛ قرارداد علامت لازم است. |
| `net_open_fx_position` | B/D/E/F ردیف‌های A100:A112 | وضعیت ارزی؛ مقدارهای تاریخ‌دار و تغییر | A97 و توضیح مالک درباره B98: معادل ریالی مبلغ ارزی، با واحد میلیون ریال | `currency_type` | ۱۳ ارز نام‌دار؛ ردیف‌های A113:A114 به‌دلیل خالی‌بودن سلول ستون اول طبق BANK-M-019 به‌طور کامل نادیده گرفته می‌شوند. تأیید واحد ریالی مالک در نمونهٔ ملت مختص همین نمونه است. E تغییر را حجم ناخالص معامله فرض نکنید. |
| `foreign_exchange_rate` | `نرخ-ریال` H100:H112؛ `تاریخ نرخ حواله` G100:G114 | نرخ/metadata نرخ؛ برای هر ارز در تاریخ مرجع | عنوان نرخ-ریال؛ نامزد واحد «ریال به‌ازای واحد ارز» با پشتوانهٔ ساختار سامان، اما نرخ‌های ملت نیازمند کنترل‌اند | ارز و تاریخ نرخ | نرخ مستقل از مقدار وضعیت ارزی است؛ به‌دلیل اختلاف‌های نمونه‌ای، نرخ‌ها را بین بانک‌ها یکسان فرض نکنید و B:F را بدون تأیید در H ضرب نکنید. |

## ۶. Dimensionهای احتمالی

| Dimension پیشنهادی | محل و مقادیر مشاهده‌شده در ملت | مقایسه با سامان / محدودیت |
|---|---|---|
| `loan_product_type` | A20:A32: `فروش اقساطي`، `جعاله`، `مرابحه`، `اجاره به شرط تمليک`، `سلف`، `مضاربه`، `مشارکت مدني`، `خريد دين`، `بدهکاران بابت اعتبارات اسنادي پرداخت شده`، `بدهکاران بابت ضمانت نامه هاي پرداخت شده`، `تسهيلات ارزي`، `تسهيلات قرض الحسنه`، `ساير تسهيلات` | همه در نمونهٔ سامان نیز گزارش شده‌اند؛ A28/A29 ماهیت خاص و A32 ترکیب نامعلوم دارد. ارز یا واحد خارجی برای A30 تفکیک نشده است. |
| `customer_deposit_product_type` | A65:A79: سپرده‌های قرض‌الحسنه جاری ریالی/ارزی؛ قرض‌الحسنه پس‌انداز ریالی/ارزی؛ کوتاه‌مدت؛ کوتاه‌مدت ویژه؛ بلندمدت یک تا پنج‌ساله؛ گواهی سپرده ویژه سرمایه‌گذاری عام؛ کوتاه‌مدت ارزی؛ بلندمدت ارزی؛ سایر | ساختار همانند نمونهٔ سامان است. برای Memberهای ارزی، عنوان محصول Dimension ارز را هم درون خود ترکیب کرده؛ نحوهٔ تفکیک دو بعد باید قراردادگذاری شود. |
| `bank_deposit_term_type` | A37:A40 شامل دیداری/مدت‌دار | با سامان مشترک؛ نوع مدت و طبقه ارز از متن منبع گرفته می‌شود. |
| `currency_class` | A37:A40 شامل ریالی/ارزی | با سامان مشترک؛ صرفاً طبقه ارز، نه مبلغ اسمی ارز خارجی. |
| `debt_security_type` | A45:A46: `اوراق بهادار دولتي`، `ساير اوراق` | با سامان مشترک؛ محتوای «سایر» افشا نشده است. |
| `equity_investment_horizon` | A51:A52: `کوتاه مدت`، `بلندمدت` | با سامان مشترک؛ A53 ذخیره است و عضو این Dimension نیست. |
| `financial_expense_type` | A84:A86: هزینه تسهیلات دریافتی از سایر بانک‌ها و مؤسسات اعتباری؛ از بانک مرکزی؛ سایر هزینه‌های مالی | با سامان مشترک؛ ترتیب و مبلغ هر عضو در دو نمونه فرق دارد. |
| `non_operating_item_type` | A91:A94: فروش دارایی ثابت مشهود/نامشهود؛ فروش وثایق تملیکی؛ فروش سرمایه‌گذاری‌ها؛ سایر | با سامان مشترک؛ سود/زیان علامت‌دار است و A94 تفصیل ندارد. |
| `currency_type` | A100:A112: `يورو`، `دلار`، `يوان`، `درهم`، `وون`، `ين`، `لير ترکيه`، `ريال عربستان`، `روبل`، `ريال قطر`، `پوند`، `روپيه هند`، `فرانک` | ۱۱ عضو نام‌دار با سامان مشترک‌اند؛ ملت عضوهای `ريال عربستان` و `ريال قطر` را دارد. سامان به‌جای این‌ها `دلار استراليا`، `دلار کانادا` و `ريال عمان` دارد. دو ردیف دیگر ملت نام ارز ندارند و Dimension ناقص است. |
| `period` / `currency_rate_date` | سرستون‌های دوره در هر جدول؛ G99:G114 تاریخ حواله | تاریخ، دوره و واحد، مشخصهٔ مقدارند؛ خودبه‌خود Metric مستقل نیستند. |

هیچ Dimensionی از عنوان «سایر» یا از دو ردیف بی‌نام FX شکسته یا حدس زده نشده است. اعضای ارز ملت، تفاوت در دامنهٔ مقادیر Dimension هستند، نه Metric اقتصادی جدید.

## ۷. دوره‌ها و معنای ستون‌ها

### جدول‌های درآمد، هزینه و سود/زیان در B:F

در A10:F10، A57:F57، A83:F83 و A90:F90:

| ستون | معنا بر اساس متن سرستون |
|---|---|
| B | مقدار تجمعی از ابتدای سال مالی تا پایان ۱۴۰۵/۰۶/۳۱ |
| C | اصلاحات |
| D | همان مقدار تجمعی تا ۱۴۰۵/۰۶/۳۱، اصلاح‌شده؛ مقدار canonical طبق BANK-M-010 |
| E | مقدار محقق‌شده طی یک ماه منتهی به ۱۴۰۵/۰۷/۳۰ |
| F | جمع تجمعی از ابتدای سال مالی تا پایان ۱۴۰۵/۰۷/۳۰ |

برای A91:A94 متن سرستون از `سود(زیان) محقق شده` استفاده می‌کند، پس ممکن است E مقدار منفی داشته باشد؛ جهت علامت را نگه دارید. تاریخ شروع سال مالی و روز شروع ماه از این سرستون‌ها معلوم نیست.

### جدول تسهیلات A17:L33

| ستون | معنا بر اساس عنوان و کنترل عددی |
|---|---|
| B | مانده اول ماه، پیش از اصلاح |
| C | اصلاح مانده |
| D | مانده اول ماه اصلاح‌شده؛ canonical بر پایه BANK-M-010 |
| E | تسهیلات اعطایی طی دوره |
| F | تسهیلات وصولی طی دوره؛ مقدارها در منبع منفی‌اند، معنای قراردادی علامت باز است |
| G | مانده تسهیلات اعطایی پایان دوره |
| H | درآمد تسهیلات از ابتدای سال مالی تا ۱۴۰۵/۰۶/۳۱ |
| I | اصلاح درآمد تجمعی |
| J | درآمد تجمعی تا ۱۴۰۵/۰۶/۳۱ اصلاح‌شده؛ canonical |
| K | درآمد تسهیلات طی دورهٔ یک‌ماهه منتهی به ۱۴۰۵/۰۷/۳۰ |
| L | جمع درآمد تسهیلات از ابتدای سال مالی تا پایان ماه جاری |

### جدول‌های مانده/جریان A34:F54

B/C/D معادل مانده پیشین/اصلاح/مانده پیشین اصلاح‌شده؛ E تغییر خالص طی یک‌ماه؛ F مانده در تاریخ ۱۴۰۵/۰۷/۳۰. این الگو در سپرده‌گذاری بانک نزد بانک‌ها A36، اوراق بدهی A44 و سهام A50 دیده می‌شود. «افزایش/کاهش» خالص، جریان ناخالص خرید یا فروش را ثابت نمی‌کند.

### وضعیت سپرده‌های مشتری A62:L80

- B مانده اول ماه؛ C اصلاح؛ D سرستون منبع: `سپرده هاي دريافتي طي دوره- اصلاح شده`؛ E دریافت سپرده طی دوره؛ F سپرده تسویه‌شده طی دوره؛ G مانده پایان دوره.
- H سود سپرده تجمعی تا ۱۴۰۵/۰۶/۳۱؛ I اصلاح؛ J سود تجمعی اصلاح‌شده؛ K سود سپردهٔ ماه منتهی به ۱۴۰۵/۰۷/۳۰؛ L سود تجمعی تا پایان ماه جاری.
- بر مبنای تصمیم قبلی BANK-M-010/SAM-M-012 برای مقدار اصلاح‌شده و تطبیق عددی D=B+C و G=D+E+F، برداشت کاری از D مانده آغاز دورهٔ اصلاح‌شده است؛ متن D64 همچنان عیناً حفظ می‌شود. در فایل ملت همهٔ C65:C80 صفرند، پس D=B در این نمونه و شاهد مستقل برای معنای لغوی سرستون فراهم نمی‌کند. این مورد برای نگاشت ملت باید با مالک/تهیه‌کننده تأیید شود.

### جدول وضعیت باز ارزی A96:H114

B و F سرستون‌هایی با متن «ابتدای سال مالی تا پایان ...» دارند؛ D همان مقدار پس از اصلاح و E «تغییرات طی دوره» است. عنوان بخش «خالص وضعیت باز ارزی» و ساختار D/E/F از برداشت مانده در دو تاریخ و تغییر خالص پشتیبانی می‌کند، اما B98 نیز «مبلغ ارزی» می‌گوید و A97 اعلام می‌کند همه مبالغ به میلیون ریال‌اند. مالک توضیح داده عنوان B98 خلاصه‌شدهٔ «معادل ریالی مبلغ ارزی» است؛ بنابراین B:F معادل ریالی با واحد میلیون ریال‌اند. G تاریخ نرخ و H نرخ ریال‌اند؛ H اطلاعات نرخ مرجع است و نباید برای تبدیل دوباره B:F در آن ضرب شود.

## ۸. اصلاحات، جمع‌ها و کنترل‌های عددی

کنترل‌ها فقط برای بررسی سازگاری‌اند؛ عدد فایل با عدد محاسبه‌شده جایگزین نشده است.

| کنترل | نتیجهٔ عددی در این Workbook | شاهد نمونه |
|---|---|---|
| درآمد خلاصه، D+E=F | در ردیف‌های A11:A15 برقرار است | درآمد تسهیلات: D11 1,816,866,984 + E11 311,887,001 = F11 2,128,753,985 میلیون ریال |
| جزئیات تسهیلات / جمع | B:L ردیف A33 با مجموع همان ستون‌های ردیف‌های A20:A32 برابر است | B33 49,514,783,076؛ E33 6,586,648,674؛ F33 -2,802,138,375؛ G33 53,299,293,375؛ H33 1,816,866,984؛ K33 311,887,001؛ L33 2,128,753,985 میلیون ریال |
| رابطهٔ ستون‌های تسهیلات | برای ردیف‌های A20:A33، D=B+C، G=D+E+F، J=H+I و L=J+K برابر است | همهٔ C20:C33 و I20:I33 صفر صریح‌اند؛ برای نمونه G22 = D22 + E22 + F22 |
| خلاصه/تفصیل درآمد تسهیلات | A11:B:F به‌ترتیب با H33، I33، J33، K33، L33 برابر است | مقدارهای 1,816,866,984؛ 0؛ 1,816,866,984؛ 311,887,001؛ 2,128,753,985 میلیون ریال |
| سرمایه‌گذاری نزد بانک‌ها | A41 جمع ردیف‌های A37:A40 است؛ D=B+C و F=D+E در ردیف‌های جزئی سازگارند | A41: D 4,827,547,760؛ E 22,226,299؛ F 4,849,774,059 میلیون ریال |
| اوراق بدهی | A47 جمع ردیف‌های A45:A46 است؛ رابطهٔ مانده/تغییر برقرار است | A47: D 1,087,768,802؛ E 201,496,490؛ F 1,289,265,292 میلیون ریال |
| سهام و ذخیره | A54 جمع A51:A53 است؛ D=B+C و F=D+E | A53 ذخیره کاهش ارزش -124 میلیون ریال؛ A54: D/F 168,675,163 میلیون ریال، E=0 |
| خلاصه هزینه سود سپرده | A58 در B:F با H80:L80 برابر است | A58/A80: D/J 1,289,783,766؛ E/K 201,896,614؛ F/L 1,491,680,380 میلیون ریال |
| هزینه مالی خلاصه/جزئیات | A59=A87 و A87 مجموع A84:A86 در تمام ستون‌های B:F است | A59/A87: D 177,797,191؛ E 33,936,964؛ F 211,734,155 میلیون ریال |
| جمع و روابط سپرده مشتری | A80 مجموع ردیف‌های A65:A79 در B:L است؛ D=B+C، G=D+E+F، J=H+I، L=J+K | A80: D 27,474,521,410؛ E 265,636,716,232؛ F -264,462,742,333؛ G 28,648,495,309؛ J 1,289,783,766؛ K 201,896,614؛ L 1,491,680,380 میلیون ریال |
| سود/زیان غیرعملیاتی | A95 جمع A91:A94 است و D+E=F برای ردیف‌های این بخش برقرار است | A91 مقدار ماه E=-18,276؛ A95: D 8,611,704؛ E 541,476؛ F 9,153,180 میلیون ریال |
| وضعیت ارزی | برای ردیف‌های A100:A112، D=B+C و F=D+E برقرار است | ردیف‌های A113:A114 از کنترل‌ها و استخراج کنار گذاشته می‌شوند؛ سلول ستون اول آن‌ها خالی است. جمع کل ارزها در بخش نیست. |

طبق BANK-M-010، مقدارهای اصلاح‌شده (D/J و ستون‌های مشابه) معیار اصلی‌اند؛ مقدار اولیه و اصلاح جداگانه برای provenance/کنترل حفظ شوند و همراه مقدار اصلاح‌شده دوباره‌شماری نشوند. در نمونهٔ ملت، صفر بودن تمام اصلاحات برخی بخش‌ها مقدار اصلاح‌شده را حذف نمی‌کند.

## ۹. موارد دارای احتمال دوباره‌شماری

| نقاط تکرار | شواهد و خطر | برخورد تحلیلی پیشنهادی |
|---|---|---|
| درآمد تسهیلات A11 در برابر A20:A33 | پنج مقدار زمانی درآمد خلاصه A11 با جمع ردیف 33 برابر است؛ ردیف‌های A20:A32 جزئیات همان درآمدند. | تفصیل و جمع A33 را برای تحلیل نگه دارید؛ A11 برای تطبیق/خلاصه است، نه مقدار مستقل قابل‌جمع. |
| هزینه سود سپرده A58 در برابر H:L در A65:A80 | A58 در هر پنج ستون دوره‌ای با H80:L80 برابر است؛ A80 جمع تفصیل محصولات است. | یکی را canonical نگه دارید و دیگری را کنترل/خلاصه؛ تفصیل نوع سپرده حفظ شود. |
| هزینه مالی A59 در برابر A84:A87 | A59 با جمع A87 در تمام B:F برابر است و A87 نیز جمع A84:A86 است. | A84:A86 تفصیل و A59/A87 خلاصه و کنترل‌اند؛ هم‌زمان جمع نشوند. |
| جمع‌ها A33، A41، A47، A54، A80، A87، A95 | هرکدام با ردیف‌های تفصیلی متناظر برابرند. | جمع‌ها برای کنترل/نمایش نگه‌داری شوند، نه به‌عنوان Metric افزوده در کنار اعضا. |
| مقدار اولیه، اصلاح و اصلاح‌شده | ساختارهای B/C/D و H/I/J مقادیر مرتبط از یک مقدار را نشان می‌دهند. | مقدار اصلاح‌شده canonical طبق BANK-M-010؛ اجزای قبل از اصلاح برای ردیابی‌اند. |
| تغییرات خالص در مانده سرمایه‌گذاری | E36، E44، E50 تغییر خالص است. | آن را هم‌زمان با مانده آغاز/پایان به‌عنوان مبلغ عملیات ناخالص جمع نزنید. |
| A53 ذخیره کاهش ارزش | ذخیره بخشی از جمع مانده سهام A54 است. | ذخیره را با مانده سهام به‌صورت مستقل دوباره جمع نزنید؛ از تبدیل مستقیم آن به هزینه دوره پرهیز کنید. |
| FX: B/D/E/F، نرخ H | مقادیر وضعیت و نرخ تسعیر در یک جدول‌اند، اما واحد B:F در ملت محل ابهام است. | نرخ را Metric وضعیت تلقی نکنید و تبدیل دوباره انجام ندهید تا واحد و رابطه تأیید شود. |

## ۱۰. مقایسه با نمونه بانک سامان

مقایسه بر اساس دو چک‌لیست مجاز انجام شده است. آن اسناد، داده‌های سامان را به‌عنوان شواهد یک پایلوت ثبت می‌کنند؛ بنابراین همسانی یا تفاوت میان این دو فایل، ساختار الزامی همهٔ بانک‌ها را ثابت نمی‌کند.

| مفهوم/بخش | وضعیت مقایسه | شاهد ملت | شاهد سامان در سند مجاز |
|---|---|---|---|
| گزارش ماهانه و دورهٔ ۱۴۰۵/۰۷/۳۰ | مشترک مشاهده‌شده | A3؛ سرستون‌های E10، K19، E57، K64 و E90 | چک‌لیست سامان، دورهٔ پایان ۱۴۰۵/۰۷/۳۰ را در بخش‌های متناظر ثبت می‌کند. |
| درآمد تسهیلات، سپرده‌گذاری، اوراق، سرمایه‌گذاری و کارمزد | مشترک مشاهده‌شده | A11:A15 | `BANK_MASTER_STANDARD_WORKING_CHECKLIST.md` §5.1.1، A3:F16 سامان، پنج Metric کاندید را ثبت کرده است. |
| انواع تسهیلات | مشترک مشاهده‌شده | A20:A32 | چک‌لیست سامان §5.2.3 / A17:L33، همان انواع محصولی را دارد؛ A28/A29، A30 و A32 در هر دو نمونه ابهام خاص دارند. |
| خلاصه و جزئیات درآمد و کنترل جمع | مشترک مشاهده‌شده | A11 برابر درآمد کل A33؛ ردیف 33 برابر جزئیات | چک‌لیست سامان مقایسه A11 با درآمد کل ردیف 33 را ثبت کرده است. اعداد ملت و سامان متفاوت‌اند، ولی رابطهٔ ارائه مشترک است. |
| مانده سپرده مشتری، دریافت/تسویه و هزینه سود | مشترک مشاهده‌شده؛ دوره و قالب مشابه | A62:L80 | چک‌لیست مادر §5.2.2، BANK-M-013، همین مفاهیم/Metricهای کاندید را از سامان ثبت می‌کند. |
| سرستون D سپرده‌ها | اختلاف در نحوهٔ ارائه/ابهام عنوان مشترک | D64 می‌گوید سپرده دریافتی اصلاح‌شده؛ مقدار D با آغاز دوره و روابط سازگار است، ولی تمام Cها صفرند. | در اسناد سامان، BANK-M-015 اصلاح لغوی عنوان را ثبت کرده و BANK-M-010/SAM-M-012 مقدار اصلاح‌شده را canonical می‌داند. برداشت سامان به‌عنوان قرارداد اولیه برای ملت مفید است، اما اعداد ملت به‌تنهایی به‌دلیل اصلاحات صفر، عنوان را رفع ابهام نمی‌کنند. |
| هزینه‌های سود سپرده، مالی و کارمزد | مشترک مشاهده‌شده | A58:A60 و A84:A86 | چک‌لیست مادر §5.2.1 و BANK-M-012 همین سه عنوان را به‌عنوان کاندید سامان ثبت کرده است. |
| سپرده‌گذاری بانک، اوراق بدهی و سهام | مشترک مشاهده‌شده | A34:F54 | چک‌لیست مادر §5.3.1.1 / BANK-M-016 برای سامان همین گروه مانده‌ها و Dimensionها را کاندید کرده است. |
| ذخیره کاهش ارزش سهام | مشترک از نظر مفهوم؛ اختلاف در مقدار نمونه | A53 مقدار -124 میلیون ریال دارد | در نمونه سامان A53 در تمام ستون‌ها صفر بود؛ چک‌لیست آن را Metric کاندید جدا از نوع مدت سرمایه‌گذاری ثبت می‌کند. ملت شاهد تازه‌ای از مقدار غیرصفر/منفی است، اما تعبیر علامت باید تأیید شود. |
| سایر درآمدها و هزینه‌های غیرعملیاتی | مشترک مشاهده‌شده؛ مقدار منفی ماهانه جدید در شواهد | A88:F95؛ E91=-18,276 | چک‌لیست سامان §5.9 همین چهار قلم و Metric/Dimension کاندید سود/زیان را آورده است؛ نمونهٔ سامان برای A91 ماهانه صفر داشت. قاعده علامت همچنان باز است. |
| موقعیت باز و ارزها | اختلاف در نحوهٔ ارائه/Dimension | A100:A112 شامل ۱۳ ارز نام‌دار؛ A113:A114 به‌علت خالی‌بودن ستون اول نادیده گرفته می‌شوند؛ A120 درباره حساب محدود خارجی | چک‌لیست سامان §5.10، ۱۴ ارز نام‌دار در A100:A113 ثبت کرده است؛ آنجا مالک B:F را معادل ریالی (میلیون ریال) تأیید کرد. تصمیم واحد سامان به ملت تعمیم داده نشده است. |
| عضوهای Dimension ارز | نامزد جدید به‌عنوان عضو Dimension، نه Metric | `ريال عربستان` A107 و `ريال قطر` A109 فقط در نمونه ملت آمده‌اند. | فهرست سامان شامل این دو عضو نیست؛ در عوض `دلار استراليا`، `دلار کانادا` و `ريال عمان` را دارد که در ردیف‌های نام‌دار ملت دیده نشدند. |
| نرخ دلار در تاریخ یکسان | اختلاف در مقدار گزارش‌شده؛ نیازمند بررسی | ملت: A101 `دلار`، G101=۱۴۰۵/۰۷/۳۰، H101=1,827,232 ریال | چک‌لیست سامان، نرخ دلار 1,827,235 ریال در همان تاریخ را ثبت می‌کند. اختلاف ۳ ریال به ازای واحد ارز، خطا یا قرارداد متفاوت را به‌تنهایی ثابت نمی‌کند؛ نرخ‌های بانک‌ها را یکی فرض نکنید. |
| حساب‌های محدودشده نزد بانک خارجی | نامزد جدیدِ محدودیت افشا، نه Metric | A120 می‌گوید به‌دلیل اهمیت‌نداشتن، افشای جداگانه در گزارش ماهانه انجام نشده است. | در شواهد مورد استناد سامان چنین توضیح مشخصی ثبت نشده است. از این جمله مقدار صفر یا Metric جداگانه نسازید. |

### خلاصهٔ وضعیت مقایسه

- **مشترک مشاهده‌شده:** خانواده‌های درآمد و هزینهٔ اصلی؛ مانده و عملیات تسهیلات؛ سپرده مشتری و سود سپرده؛ سپرده‌گذاری نزد بانک‌ها؛ اوراق و سهام؛ سود/زیان غیرعملیاتی؛ و موقعیت باز ارزی.
- **اختلاف در نحوهٔ ارائه:** سرستون D سپرده‌ها؛ ترکیب/تعداد ارزهای نام‌دار؛ ردیف‌های بدون نام در FX ملت؛ و واحد مبهم جدول FX ملت در برابر تفسیر تأییدشدهٔ سامان.
- **نامزد جدید:** دو عضو ارزی ریال عربستان و ریال قطر؛ یادداشت A120 فقط یک محدودیت افشا است و Metric جدیدی را ثابت نمی‌کند.
- **نامشخص:** معنای اقتصادی A28/A29؛ ترکیب «سایر»؛ نوع/واحد مقادیر دو ردیف ارزی بی‌نام؛ و اختلاف نرخ ارز بین نمونه‌ها.

## ۱۱. نامزدهای جدید برای استاندارد مادر

در این نمونه **Metric اقتصادی جدیدی که با اطمینان از فهرست فعلی تفکیک شود شناسایی نشد**. نمونهٔ ملت بیشتر شواهد مشترک برای کاندیدهای موجود و تفاوت‌های Dimension/پوشش فراهم می‌کند:

1. دو عضو ارزی جدید در این نمونه: `ريال عربستان` و `ريال قطر`؛ فقط به‌عنوان عضوهای مشاهده‌شدهٔ `currency_type`، نه الزام عمومی.
3. A120 محدودیت افشا درباره حساب‌های محدودشده نزد بانک خارجی را اضافه می‌کند؛ یادداشت زمینه‌ای است، نه مقدار اندازه‌گیری‌شده.
4. مقدار منفی -124 در A53 شواهدی است که ذخیره کاهش ارزش در این نمونه فقط صفر نیست؛ Metric کاندید `equity_investment_impairment_allowance` قبلاً از سامان مطرح شده، پس مفهوم جدید نیست.

## ۱۲. ابهامات و پرسش‌های لازم برای مالک پروژه

1. **جدول FX:** مالک تأیید کرد عنوان کامل B98 «معادل ریالی مبلغ ارزی» است و در فایل خلاصه‌نویسی شده؛ بنابراین B:F معادل ریالی با واحد میلیون ریال‌اند. H نرخ مرجع است و نباید برای تبدیل دوباره B:F در آن ضرب شود.
3. **نرخ‌های ارز:** چرا نرخ دلار در ملت 1,827,232 و در سند سامان برای همان تاریخ 1,827,235 ثبت شده است؟ همچنین تطبیق نرخ با برچسب ارز در خود جدول ملت بازبینی شود؛ تفاوت را خودکار خطا تلقی نکنید.
4. **D64 سپرده‌ها:** آیا مطابق تصمیم سامان، مقدار اصلاح‌شدهٔ مانده آغاز دوره است؟ برای ملت C65:C80 همگی صفرند؛ در نتیجه D=B و رابطهٔ انتهایی با E/F از عنوان نادقیق D به‌تنهایی معنای مستقل نمی‌سازد.
5. **A28/A29 و A32 تسهیلات:** ماهیت درآمد H:L ردیف‌های بابت اعتبارات اسنادی/ضمانت‌نامه و اجزای «سایر تسهیلات» چیست؟ عنوان خام تا پاسخ مالک حفظ شود.
6. **ستون F وصولی:** تأیید شود مقدار منفی در مدل canonical نیز منفی بماند و در رابطهٔ مانده چگونه تفسیر شود؛ فقط کنترل عددی G=D+E+F مشاهده شده است.
7. **A53 ذخیره کاهش ارزش:** علامت منفی -124 و اینکه این مقدار ذخیرهٔ کاهندهٔ مانده است یا با قرارداد دیگری گزارش شده، تأیید شود. بدون شواهد، آن را هزینه دوره تلقی نکنید.
8. **A91 سود/زیان:** علت مقدار ماهانهٔ منفی -18,276 برای فروش دارایی ثابت و قاعدهٔ ثبت سود/زیان در درآمد/هزینه روشن شود؛ اصل علامت منبع حفظ شود.
9. **A120 حساب محدودشده:** آیا محدودیت افشای این حساب‌ها در فرایند استخراج به‌صورت یادداشت provenance ثبت شود؟ از A120 عدد یا مقدار صفر قابل استخراج نیست.
10. **واحدها و دوره‌ها:** آیا تاریخ شروع سال مالی و شروع روزانهٔ ماه برای قرارداد داده لازم است؟ فایل فقط تاریخ‌های پایان را روشن می‌کند.

## ۱۳. فایل و وضعیت کار

این سند، `BANK_webmellat_MONTHLY_STANDARD_WORKING.md`، گزارش تحلیلی درخواستی و پیش‌نویس شواهد بانک ملت است. فقط منبع مجاز Excel و دو چک‌لیست تعیین‌شده برای مقایسه بررسی شدند. هیچ تصمیم نهایی Metric/Dimension یا قرارداد اجرایی تصویب نشده است.


## تصمیم تکمیلی مالک — واحد جدول وضعیت باز ارزی ملت

مالک توضیح داد که عنوان کامل سرستون B98 باید «معادل ریالی مبلغ ارزی» باشد و عبارت موجود در فایل صرفاً خلاصه‌نویسی شده است. بنابراین مقادیر B:F در جدول «خالص وضعیت باز ارزی» معادل ریالی مبالغ ارزی‌اند و با توجه به واحد عمومی A97، مقیاس آن‌ها میلیون ریال است. ستون H نرخ ریال برای ارز مربوط در تاریخ G را نشان می‌دهد و نباید برای تبدیل مجدد مقادیر B:F در آن ضرب شود. این توضیح، ابهام واحد B:F را برای نمونه بانک ملت رفع می‌کند؛ ردیف‌های A113:A114 به‌دلیل خالی‌بودن سلول ستون اول، طبق BANK-M-019 به‌طور کامل نادیده گرفته می‌شوند و از استخراج کنار گذاشته شده‌اند.

**شناسه تصمیم مادر مرتبط:** BANK-M-018.


## تصمیم تکمیلی مالک — نادیده‌گرفتن ردیف با ستون اول خالی

مالک مقرر کرد در محدوده داده‌ای هر جدول، هر ردیفی که سلول ستون اول آن خالی باشد، به‌طور کامل نادیده گرفته شود؛ حتی اگر در ستون‌های دیگر همان ردیف مقدار عددی یا متنی وجود داشته باشد. بنابراین ردیف‌های A113:A114 جدول وضعیت باز ارزی ملت در استخراج و کنترل‌های داده‌ای وارد نمی‌شوند و تعیین هویت ارز یا ماهیت آن‌ها لازم نیست.

**شناسه تصمیم مادر مرتبط:** BANK-M-019.



---

### Absorbed: BANK_websader_MONTHLY_STANDARD_WORKING.md

# THIRD BANK — EXCEL SAMPLE ANALYSIS: `websader.xlsx`

**فایل دقیق بررسی‌شده:** `excel/websader.xlsx`  
**هویت بانک:** بانک صادرات؛ این هویت در خود Workbook یا ویژگی‌های فایل درج نشده و مالک پروژه صریحاً در 2026-11-10 آن را تأیید کرده است. نام فایل به‌تنهایی مبنای تعیین هویت نبوده است.  
**نوع گزارش و دوره:** A3 عنوان `گزارش فعالیت ماهانه` دارد؛ سرستون‌ها دورهٔ منتهی به `۱۴۰۲/۰۱/۳۱` را مشخص می‌کنند.  
**جایگاه سند:** گزارش تحلیلی کاری برای شواهد استاندارد مادر است، نه استاندارد اجراییِ مصوب. در این بررسی هیچ کد، schema، migration، پایگاه داده یا فایل ورودی Excel تغییر نکرده است؛ تستی اجرا نشده است.

## ۱. خلاصه اجرایی

نمونهٔ جدید چند بخش محوری و بسیاری از عنوان‌های فارسیِ دو نمونهٔ سامان و ملت را تکرار می‌کند: درآمدهای عملیاتی، تسهیلات، سپرده‌گذاری نزد بانک‌ها، اوراق بدهی، سهام، هزینه‌های عملیاتی، وضعیت سپرده مشتری و هزینه مالی. هشت جدول عددی در Sheet شناسایی شد. گزارش در A3 ماهانه معرفی شده و دوره به ۱۴۰۲/۰۱/۳۱ ختم می‌شود؛ تاریخ انتشار و نام بانک در Workbook ثبت نشده‌اند.

مهم‌ترین نتایج:

- ساختار و اصطلاحات بسیاری از جداول با سامان و ملت مشترک است، اما قرارداد زمانی و اصلاحات یکسان نیست. در جدول‌های درآمد و هزینه این نمونه فقط دو ستون «ماه جاری» و «تجمعی تا پایان ماه جاری» وجود دارد. آن دو در این دوره برابرند؛ این مشاهده به‌تنهایی قاعده‌ای برای ماه‌های دیگر نمی‌سازد.
- جدول تسهیلات همان ۱۳ عنوان محصولی را دارد، ولی درآمد تسهیلات فقط دو مقدار «یک‌ماهه» و «تجمعی» دارد. خلاصهٔ درآمد تسهیلات با جمع ردیف‌های تفصیلی برابر است.
- A91 صریحاً می‌گوید بعضی مبالغ تسهیلات اعطایی/وصولی و سپرده‌های دریافتی/تسویه‌شده شامل اصلاحات و تغییر طبقه‌بندی هستند. این قید، سنجه‌های Flow را از جریان خالصِ صرفاً تراکنشی متمایز می‌کند و باید در نگاشت لحاظ شود.
- A93 می‌گوید کارمزد وام قرض‌الحسنه در درآمد کارمزد منظور شده است. درآمد کارمزد و درآمد تسهیلات را بدون تعریف دامنه جدا نگه دارید تا این جزء دوباره‌شماری نشود.
- این Workbook جدول «سود/زیان غیرعملیاتی» و جدول «خالص وضعیت باز ارزی» ندارد. نبود این جداول در یک نمونه، صفر بودن یا عدم وجود آن مفاهیم در بانک را ثابت نمی‌کند.
- A93 می‌گوید اطلاعات مطالبات از دولت و شعب خارج از کشور در جداول نیست. این محدودیت افشا است، نه مقدار صفر.
- دورهٔ این نمونه ۱۴۰۲/۰۱/۳۱ است، درحالی‌که دو نمونهٔ قبلی تا ۱۴۰۵/۰۷/۳۰ گزارش دارند. این اختلافِ دوره ثابت نمی‌کند Workbook در نسل یا تاریخ خاصی از قالب منتشر شده باشد؛ تاریخ انتشار موجود نیست.

## ۲. هویت و بررسی فنی Workbook

| ویژگی | یافتهٔ مستقیم |
|---|---|
| فایل | `excel/websader.xlsx`، ۱۵٬۳۶۰ بایت |
| هویت بانک | در عنوان‌ها، سلول‌ها و ویژگی‌های قابل مشاهده نام بانک درج نشده؛ creator برابر `Papa` و title/subject خالی است. هویت نیازمند تأیید مالک است. |
| Sheet | یک Sheet قابل مشاهده: `Recovered_Sheet1` |
| محدوده | `A1:J93` |
| عنوان و تاریخ گزارش | A3: `گزارش فعالیت ماهانه`؛ تاریخ پایان گزارش در سرستون‌های بخش‌ها `۱۴۰۲/۰۱/۳۱` است. |
| ویژگی فایل | تاریخ ساخت/ویرایش metadata برابر 2026-11-10 است؛ این metadata تاریخ انتشار گزارش یا دورهٔ مالی را اثبات نمی‌کند. |
| Merge | `A16:F16` و `A61:F61` |
| ردیف/ستون مخفی | ردیف یا ستون مخفی مشاهده نشد. |
| فرمول، جدول ساخت‌یافته، نمودار و تصویر | فرمولی، Excel Table، نمودار یا تصویر تعبیه‌شده مشاهده نشد. |
| مقدار ذخیره‌شده | مقادیر عددی به‌صورت عدد صحیح‌اند؛ مقدار cache برای فرمول مطرح نیست چون فرمولی وجود ندارد. |
| قالب عددی | قالب‌های عددی `[$-3000401]#,##0` و `[$-3000401]0` دیده شدند؛ اعشار نمایشی ندارند. |
| رقم‌ها | تاریخ‌ها و عدد «۱ ماهه» در رشته‌های فارسی با رقم فارسی ثبت شده‌اند؛ مبالغ در سلول‌ها عدد هستند، نه رشته‌ای از ارقام فارسی/لاتین. |
| قاعدهٔ ردیف بی‌برچسب | طبق BANK-M-019، ردیف داده‌ای با خانهٔ ستون اول خالی باید کلاً نادیده گرفته شود. در محدودهٔ داده‌ای جداول این نمونه ردیفی با A خالی و مقادیر داده‌ای در ستون‌های دیگر شناسایی نشد. |

واحد اعلام‌شده در A9، A18، A35، A43، A49، A56، A63 و A82 «کلیه مبالغ به میلیون ریال است». A89 بخش موقعیت ارزی نیست؛ از این Workbook نرخ ارز یا مبلغ ارزی جداگانه استخراج نمی‌شود. تاریخ شروع دقیق سال مالی و روز اول دوره صریحاً اعلام نشده‌اند.

## ۳. موجودی کامل بخش‌ها و جداول

| محدوده | عنوان دقیق بخش | سرستون/ساختار | اقلام ردیفی و نوع اصلی | یادداشت |
|---|---|---|---|---|
| A8:C16 | `درآمدهای عملیاتی محقق شده` | A10:C10؛ مبلغ ماه جاری و جمع تجمعی تا ۱۴۰۲/۰۱/۳۱ | A11:A15، درآمدهای خلاصه | A16 صریحاً می‌گوید فهرست کامل درآمد عملیاتی نیست. |
| A17:I33 | `وضعیت تسهیلات اعطایی` | A19:I19؛ مانده/گردش در B:G، درآمد ماه و تجمعی در H:I | ۱۳ نوع تسهیلات A20:A32 و جمع A33 | جمع درآمد جزئی با A11 تطبیق می‌شود. |
| A34:F41 | `سپرده گذاری ها` | A36:F36؛ مانده ۱۴۰۱/۱۲/۲۹، اصلاح، اصلاح‌شده، خالص تغییر ماه و مانده ۱۴۰۲/۰۱/۳۱ | چهار نوع سپرده بانکی A37:A40 و جمع A41 | مانده دارایی بانک نزد بانک‌هاست؛ با سپرده‌های مشتری A65:A79 متفاوت است. |
| A42:F47 | `سرمایه گذاری در اوراق بدهی` | A44:F44؛ مانده، اصلاح، اصلاح‌شده، تغییر خالص و مانده پایان | A45:A46 و جمع A47 | سرمایه‌گذاری/مانده؛ درآمد اوراق A13 قلم جداست. |
| A48:F54 | `سرمایه گذاری در سهام` | A50:F50؛ مانده، اصلاح، اصلاح‌شده، تغییر و مانده پایان | A51:A53 و جمع A54 | ذخیره کاهش ارزش در ردیف جدا آمده؛ در این نمونه مقادیرش صفرند. |
| A55:C61 | `هزینه های مرتبط با عملیات` | A57:C57؛ هزینه ماهانه و تجمعی تا ۱۴۰۲/۰۱/۳۱ | سه عنوان هزینه A58:A60 | دو ستون دوره‌ای برابرند؛ A61 هشدار ناقص‌بودن پوشش هزینه‌هاست. |
| A62:J80 | `وضعیت سپرده ها` | A64:J64؛ مانده/دریافت/تسویه در B:G، سود سپرده در H:J | ۱۵ نوع سپرده A65:A79 و جمع A80 | عنوان D64 «سپرده دریافتی طی دوره ـ اصلاح‌شده» است؛ نقش عددی آن نیازمند نگاشت مستقل است. |
| A81:C87 | `هزینه های مالی` | A83:C83؛ هزینه ماه جاری و تجمعی | A84:A86 و جمع A87 | جزئیات آن با خلاصه A59 برابر است. |
| A88:A93 | کادرهای توضیح و یادداشت | بدون جدول عددی | توضیح اصلاحات، کادرهای دوره‌ای/تجمعی و محدودیت پوشش | A91 درباره اصلاح/تغییر طبقه‌بندی Flowها؛ A93 درباره اقلام افشانشده و کارمزد قرض‌الحسنه است. |

### سرستون‌های دقیق جدول‌های عددی

متن زیر از سلول‌های سرستون خوانده شده است؛ شکست سطرهای بصری در Excel به‌صورت یک رشته نوشته شده است.

- **A10:C10 درآمد:** A=`شرح`؛ B=`درآمد محقق شده طی دوره یک ماهه منتهی به ۱۴۰۲/۰۱/۳۱`؛ C=`جمع درآمد محقق شده از ابتدای سال مالی تا پایان ۱۴۰۲/۰۱/۳۱`.
- **A19:I19 تسهیلات:** A=`شرح`؛ B=`مانده اول ماه تسهيلات`؛ C=`اصلاحات`؛ D=`مانده اول ماه تسهيلات - اصلاح شده`؛ E=`تسهيلات اعطايي طي دوره`؛ F=`تسهيلات وصولي طي دوره`؛ G=`مانده تسهيلات اعطايي پايان دوره`؛ H=`درآمد تسهيلات اعطايي طي دوره يک ماهه منتهي به ۱۴۰۲/۰۱/۳۱`؛ I=`جمع درآمد تسهيلات اعطايي از ابتداي سال مالي تا پايان ماه جاري`.
- **A36:F36 سپرده‌گذاری نزد بانک‌ها:** A=`شرح`؛ B=`مانده سپرده در ۱۴۰۱/۱۲/۲۹`؛ C=`اصلاحات`؛ D=`مانده سپرده در ۱۴۰۱/۱۲/۲۹ -اصلاح شده`؛ E=`خالص افزايش(کاهش) سپرده گذاري ها طي دوره ۱ ماهه منتهي ۱۴۰۲/۰۱/۳۱`؛ F=`مانده سپرده در تاريخ ۱۴۰۲/۰۱/۳۱`.
- **A44:F44 اوراق بدهی:** A=`شرح`؛ B=`مانده سرمايه گذاري دراوراق بدهي در ۱۴۰۱/۱۲/۲۹`؛ C=`اصلاحات`؛ D=`مانده سرمايه گذاري در اوراق بدهي در ۱۴۰۱/۱۲/۲۹ -اصلاح شده`؛ E=`خالص افزايش(کاهش) در سرمايه گذاري در اوراق بدهي طي دوره ۱ ماهه منتهي۱۴۰۲/۰۱/۳۱`؛ F=`مانده سرمايه گذاري در اوراق بدهي در تاريخ ۱۴۰۲/۰۱/۳۱`.
- **A50:F50 سهام:** A=`شرح`؛ B=`مانده سرمايه گذاري ها در ۱۴۰۱/۱۲/۲۹`؛ C=`اصلاحات`؛ D=`مانده سرمايه گذاري ها در ۱۴۰۱/۱۲/۲۹ -اصلاح شده`؛ E=`افزايش(کاهش) سرمايه گذاري هاطي دوره ۱ ماهه منتهي۱۴۰۲/۰۱/۳۱`؛ F=`مانده سرمايه ها گذاري در تاريخ ۱۴۰۲/۰۱/۳۱`.
- **A57:C57 هزینه‌های مرتبط با عملیات:** A=`شرح`؛ B=`هزینه محقق شده طی دوره یک ماهه منتهی به ۱۴۰۲/۰۱/۳۱`؛ C=`جمع هزینه محقق شده از ابتدای سال مالی تا پایان ۱۴۰۲/۰۱/۳۱`.
- **A64:J64 سپرده‌های مشتریان:** A=`شرح`؛ B=`مانده اول ماه سپرده هاي سرمايه گذاري`؛ C=`اصلاحات`؛ D=`سپرده هاي دريافتي طي دوره- اصلاح شده`؛ E=`سپرده هاي دريافتي طي دوره`؛ F=`سپرده هاي تسويه شده طي دوره`؛ G=`مانده سپرده هاي سرمايه گذاري پايان دوره`؛ H=`سود سپرده هاي سرمايه گذاري -از ابتداي سال تا پايان ۱۴۰۱/۱۲/۲۹`؛ I=`سود سپرده هاي سرمايه گذاري طي دوره يک ماهه منتهي به ۱۴۰۲/۰۱/۳۱`؛ J=`جمع سود سپرده هاي سرمايه گذاري از ابتداي سال مالي تا پايان ماه جاري`.
- **A83:C83 هزینه‌های مالی:** همان سه سرستون A=`شرح`؛ B=`هزینه محقق شده طی دوره یک ماهه منتهی به ۱۴۰۲/۰۱/۳۱`؛ C=`جمع هزینه محقق شده از ابتدای سال مالی تا پایان ۱۴۰۲/۰۱/۳۱`.

در این Workbook جدول مستقلی با عنوان/محتوای خالص وضعیت باز ارزی یا سود/زیان غیرعملیاتی مشاهده نشد. بخش‌های دیگر را به‌جای آن‌ها تفسیر نمی‌کنیم.

### عناوین دقیق ردیف‌ها

**درآمد عملیاتی، A11:A15:** `درآمد تسهیلات اعطایی`؛ `درآمد سپرده گذاری`؛ `درآمد اوراق بدهی`؛ `درآمد سرمایه گذاری ها`؛ `درامد کارمزد`.

**تسهیلات، A20:A32:** `فروش اقساطي`؛ `جعاله`؛ `مرابحه`؛ `اجاره به شرط تمليک`؛ `سلف`؛ `مضاربه`؛ `مشارکت مدني`؛ `خريد دين`؛ `بدهکاران بابت اعتبارات اسنادي پرداخت شده`؛ `بدهکاران بابت ضمانت نامه هاي پرداخت شده`؛ `تسهيلات ارزي`؛ `تسهيلات قرض الحسنه`؛ `ساير تسهيلات`.

**سپرده‌گذاری بانک، A37:A40:** `سپرده هاي ديداري ريالي نزد بانک ها`؛ `سپرده هاي ديداري ارزي نزد بانک ها`؛ `سپرده هاي مدت دار ريالي نزد بانک ها`؛ `سپرده هاي مدت دار ارزي نزد بانک ها`.

**اوراق بدهی، A45:A46:** `اوراق بهادار دولتي`؛ `ساير اوراق`.

**سهام، A51:A53:** `کوتاه مدت`؛ `بلندمدت`؛ `ذخيره کاهش ارزش`.

**هزینه خلاصه، A58:A60:** `هزینه سود سپرده ها`؛ `هزینه های مالی`؛ `هزینه کارمزد`.

**سپرده مشتری، A65:A79:** `سپرده هاي قرض الحسنه جاري ريالي`؛ `سپرده هاي قرض الحسنه جاري ارزي`؛ `سپرده هاي قرض الحسنه پس انداز ريالي`؛ `سپرده هاي قرض الحسنه پس انداز ارزي`؛ `سپرده هاي کوتاه مدت`؛ `سپرده هاي کوتاه مدت ويژه`؛ `سپرده هاي بلند مدت يک ساله`؛ `سپرده هاي بلند مدت دو ساله`؛ `سپرده هاي بلند مدت سه ساله`؛ `سپرده هاي بلند مدت چهار ساله`؛ `سپرده هاي بلند مدت پنج ساله`؛ `گواهي سپرده ويژه سرمايه گذاري عام`؛ `سپرده هاي کوتاه مدت ارزي`؛ `سپرده هاي بلندمدت ارزي`؛ `ساير`.

**هزینه مالی، A84:A86:** `هزینه مالی تسهیلات دریافتی از سایر بانک ها و موسسات اعتباری`؛ `هزینه مالی تسهیلات دریافتی از بانک مرکزی`؛ `سایر هزینه های مالی`.

عنوان‌های جمع A33، A41، A47، A54، A80 و A87 جمع کنترلی همان بخش‌اند، نه ردیف‌های جزئی اقتصادی.

## ۴. نگاشت شواهد به شش دستهٔ اصلی Taxonomy ماهانه

**مرز تصمیم:** شش دستهٔ اصلی ماهانه هم‌سطح و مصوب‌اند؛ زیرمجموعه‌های چهار دستهٔ درآمد و هزینه هنوز نهایی یا تصویب نشده‌اند. موارد ریز زیر صرفاً شواهد و نامزدهای مفهومی‌اند و این گزارش هیچ زیرمجموعه‌ای را تصویب نمی‌کند.

| دستهٔ اصلی ماهانه | اقلام مشاهده‌شده | استدلال و مرز طبقه‌بندی |
|---|---|---|
| درآمدهای عملیاتی | A11:A15؛ درآمد تسهیلات تفصیلی H20:I32 | عنوان A8 درآمد عملیاتی را صریح می‌کند. A93 می‌گوید کارمزد وام قرض‌الحسنه در A15 منظور شده؛ پس جزء مستقلی برای آن در کنار A15 نسازید. |
| درآمدهای غیرعملیاتی | انتساب قطعی در این نمونه احراز نشده؛ A91:A95 سود/زیان غیرعملیاتی را نشان می‌دهد | عنوان سود/زیان به‌تنهایی جهت درآمد یا هزینه را تعیین نمی‌کند؛ تا تعیین قاعده و تأیید مالک، A91:A95 به هیچ‌یک از دو دستهٔ غیرعملیاتی منتسب نمی‌شود. |
| هزینه‌های عملیاتی | A58 و A60؛ سود سپرده H:J در A65:A79 | عنوان A55 هزینه‌های مرتبط با عملیات را مشخص می‌کند. A61 ناقص‌بودن فهرست هزینه‌ها را اعلام می‌کند. |
| هزینه‌های غیرعملیاتی | انتساب قطعی در این نمونه احراز نشده؛ A59 و A84:A86 نیازمند تعیین ماهیت‌اند | A59/A84:A86 هزینه مالی‌اند، اما عملیاتی یا غیرعملیاتی بودن آن‌ها از شواهد موجود روشن نیست؛ تا تعیین ماهیت، در هیچ‌یک از دو دستهٔ هزینه‌ای قرار نمی‌گیرند. |
| مانده‌ها و وضعیت‌ها | مانده تسهیلات B/D/G؛ سپرده‌گذاری بانک A37:A40؛ اوراق A45:A46؛ سهام/ذخیره A51:A53؛ سپرده مشتری B/D/G | این اقلام مانده/وضعیت‌اند، نه درآمد یا گردش. ذخیره کاهش ارزش A53 در این جدول صفر است و آن را هزینه دوره تلقی نمی‌کنیم. |
| مقادیر و حجم عملیات | اعطای/وصول تسهیلات E/F؛ دریافت/تسویه سپرده E/F؛ تغییر خالص سرمایه‌گذاری E36/E44/E50 | این‌ها مقدارهای دوره‌ای‌اند، اما A91 می‌گوید بعضی از گردش‌های تسهیلات و سپرده شامل اصلاحات/تغییر طبقه‌بندی‌اند؛ پس Flow لزوماً برابر گردش ناخالص یا خالص عملیات مستقل نیست. تغییر خالص مانده سرمایه‌گذاری نیز با خریدوفروش ناخالص برابر نیست. |

این گزارش فعالیت ماهانه با شش دستهٔ اصلی بالا بررسی می‌شود. نام Metricها و Dimensionهای این گزارش همچنان نامزدند؛ زیرمجموعه‌های درآمد و هزینه هنوز مصوب نیستند. این Taxonomy به گزارش‌های دوره‌ای تعمیم داده نمی‌شود.

## ۵. نامزدهای Metric و Dimension

این‌ها نگاشت‌های پیشنهادی‌اند و مصوبهٔ نهایی نیستند. شناسه‌های موجود در استاندارد مادر فقط وقتی پیشنهاد شده‌اند که ماهیت اقتصادی پشتوانه داشته باشد.

| نامزد Metric | عناوین و محدوده | ماهیت و دوره | واحد/Dimension | اطمینان و ابهام |
|---|---|---|---|---|
| `loan_income` | `درآمد تسهیلات اعطایی` A11 و H20:I32 | درآمد؛ Flow ماهانه/YTD | میلیون ریال؛ `loan_product_type` | مشابه سامان/ملت؛ خلاصه با جمع تفصیل برابر است. |
| `bank_deposit_income` | `درآمد سپرده گذاری` A12 | درآمد؛ Flow ماهانه/YTD | میلیون ریال | مشابه دو بانک قبلی؛ سطح خدمت/نوع سپرده مشخص نشده است. |
| `debt_security_income` | `درآمد اوراق بدهی` A13 | درآمد؛ Flow ماهانه/YTD | میلیون ریال | مشابه دو بانک قبلی؛ نوع اوراق در این سطر تفکیک نشده است. |
| `investment_income` | `درآمد سرمایه گذاری ها` A14 | درآمد؛ Flow ماهانه/YTD | میلیون ریال | مشابه دو بانک قبلی؛ عنوان کلی است، به سهم/اوراق خاص خرد نشود. |
| `fee_commission_income` | `درامد کارمزد` A15 | درآمد؛ Flow ماهانه/YTD | میلیون ریال؛ Dimension خدمت فقط با تفکیک منبع | مشابه دو بانک قبلی. A93 مشخص می‌کند کارمزد وام قرض‌الحسنه داخل همین درآمد است. |
| `loan_balance` | مانده ابتدای دوره B/D و پایان دوره G در A20:A32 | Stock در نقاط زمانی | میلیون ریال؛ `loan_product_type` | مشابه دو بانک قبلی؛ D همان مانده اصلاح‌شدهٔ عنوان‌دار است و طبق BANK-M-010 canonical خواهد بود. |
| `loan_disbursement_amount` | `تسهيلات اعطايي طي دوره` E20:E32 | Flow طی یک ماه | میلیون ریال؛ `loan_product_type` | مشابه؛ A91 هشدار می‌دهد برخی مقدارها ممکن است اصلاح/تغییر طبقه‌بندی دربر داشته باشند. |
| `loan_collection_amount` | `تسهيلات وصولي طي دوره` F20:F32 | Flow طی یک ماه | میلیون ریال؛ `loan_product_type` | مشابه؛ مقدارها منفی/صفرند. علامت خام حفظ شود و تفسیر قراردادی آن نیازمند تصمیم است. |
| `deposit_interest_expense` | A58 و `سود سپرده هاي سرمايه گذاري` I65:J79 | هزینه؛ Flow ماهانه/YTD | میلیون ریال؛ نوع محصول سپرده | مشابه؛ A58 با جمع هزینه تفصیلی A80 برابر است. |
| `financial_expense` | A59 و A84:A86 | هزینه؛ Flow ماهانه/YTD | میلیون ریال؛ `financial_expense_type` | مشابه؛ A59/A87 خلاصه/کنترل‌اند. عملیاتی‌بودن اقتصادی اقلام جزئی باز است. |
| `fee_commission_expense` | `هزینه کارمزد` A60 | هزینه؛ Flow ماهانه/YTD | میلیون ریال | مشابه؛ A61 پوشش کامل را رد می‌کند. |
| `customer_deposit_balance` | B/D/G در A65:A79 | Stock؛ ابتدای/پایان دوره | میلیون ریال؛ `customer_deposit_product_type` | مشابه؛ نقش D با عنوان منبع و شواهد ساختاری سنجیده شود، نه صرفاً بر اساس شماره ستون یا تصمیم خاص یک بانک. |
| `customer_deposit_receipt_amount` | `سپرده هاي دريافتي طي دوره` E65:E79 | Flow طی یک ماه | میلیون ریال؛ نوع محصول سپرده | مشابه؛ A91 می‌گوید برخی مقادیر شامل اصلاح/تغییر طبقه‌بندی‌اند. |
| `customer_deposit_settlement_amount` | `سپرده هاي تسويه شده طي دوره` F65:F79 | Flow طی یک ماه | میلیون ریال؛ نوع محصول سپرده | مشابه؛ مقدارهای منفی منبع را بدون قاعدهٔ تأییدشده تغییر ندهید؛ A91 قید اصلاح/طبقه‌بندی دارد. |
| `bank_deposit_balance` | A37:A40، B/D/F | Stock؛ ابتدا/پایان با تغییر میان‌دوره‌ای | میلیون ریال؛ نوع مدت و طبقه ریالی/ارزی | مفهوم مشابه دو بانک قبلی. E تغییر خالص است، نه حجم ناخالص. |
| `debt_security_investment_balance` | A45:A46، B/D/F | Stock؛ ابتدا/پایان و تغییر خالص | میلیون ریال؛ `debt_security_type` | مشابه دو بانک قبلی. |
| `equity_investment_balance` | `کوتاه مدت` و `بلندمدت` A51:A52 | Stock؛ ابتدا/پایان | میلیون ریال؛ افق کوتاه/بلندمدت | مشابه دو بانک قبلی. |
| `equity_investment_impairment_allowance` | `ذخيره کاهش ارزش` A53 | قلم ذخیره/مانده، نه هزینه دوره | میلیون ریال؛ بُعد مدت از این ردیف نتیجه نمی‌شود | عنوان در هر سه نمونه دیده شده؛ مقدار این نمونه صفر است، پس تعبیر غیرصفر/علامت هنوز با این Workbook آزموده نمی‌شود. |
| `non_operating_profit_loss` | جدول جداگانه‌ای مشاهده نشد | — | — | `NOT OBSERVED`؛ مقدار صفر تلقی نشود. |
| `net_open_fx_position` / `foreign_exchange_rate` | جدول خالص وضعیت ارزی یا نرخ ارز مشاهده نشد | — | — | `NOT OBSERVED`؛ طبقه ریالی/ارزی سپرده‌ها جایگزین موقعیت باز ارزی نیست. |

### Dimensionهای کاندید

| Dimension | مقادیر/محل مشاهده | نکته |
|---|---|---|
| `loan_product_type` | A20:A32، ۱۳ عنوان عین فهرست بخش ۳ | با سامان و ملت مشترک مشاهده شده؛ `ساير تسهيلات` تجمیعی می‌ماند. |
| `customer_deposit_product_type` | A65:A79، ۱۵ عنوان عین فهرست بخش ۳ | با دو نمونهٔ قبلی مشترک؛ برخی عناوین Dimension نوع ارز را در همان برچسب محصول ترکیب می‌کنند. |
| `bank_deposit_term_type` | `ديداري` / `مدت دار` در A37:A40 | Dimension کاندید نوع/مدت سپرده بانک است. |
| `currency_class` | `ريالي` / `ارزي` در A37:A40 و انواع سپرده مشتری | فقط بُعد طبقه‌بندی است؛ فایل مبلغ اسمی ارز جداگانه ندارد. |
| `debt_security_type` | `اوراق بهادار دولتي` / `ساير اوراق` A45:A46 | «سایر» تفصیل ندارد. |
| `equity_investment_horizon` | `کوتاه مدت` / `بلندمدت` A51:A52 | ذخیره A53 عضو این Dimension نیست. |
| `financial_expense_type` | A84:A86: سایر بانک‌ها/مؤسسات اعتباری، بانک مرکزی، سایر هزینه‌های مالی | نوع هزینه، نه Metric جداگانه برای هر بانک تأمین‌کننده. |
| `period` و `correction_status` | سرستون‌های هر جدول | مشخصهٔ مقدارند، نه Metric اقتصادی جدید. در برخی جداول این نمونه هیچ ستون اصلاح درآمدی وجود ندارد. |

## ۶. دوره، واحد، اصلاح و علامت

| جدول | معنای ستون‌ها و دوره |
|---|---|
| درآمد عملیاتی A10:C15 | B درآمد طی دوره یک‌ماهه منتهی به ۱۴۰۲/۰۱/۳۱؛ C جمع درآمد از ابتدای سال مالی تا همان تاریخ. B و C در هر پنج ردیف برابرند. |
| تسهیلات A19:I33 | B مانده اول ماه؛ C اصلاح؛ D مانده اول ماه اصلاح‌شده؛ E تسهیلات اعطایی طی دوره؛ F وصولی طی دوره؛ G مانده پایان دوره؛ H درآمد یک‌ماهه منتهی به ۱۴۰۲/۰۱/۳۱؛ I درآمد تجمعی از ابتدای سال مالی تا پایان ماه جاری. |
| سپرده‌گذاری/اوراق/سهام A36:F54 | B مانده ۱۴۰۱/۱۲/۲۹؛ C اصلاح؛ D مانده ۱۴۰۱/۱۲/۲۹ اصلاح‌شده؛ E تغییر خالص/افزایش‌کاهش یک‌ماهه؛ F مانده ۱۴۰۲/۰۱/۳۱. |
| هزینه عملیاتی A57:C60 | B هزینه یک‌ماهه منتهی به ۱۴۰۲/۰۱/۳۱؛ C هزینه تجمعی از ابتدای سال مالی تا همان تاریخ. هر سه مقدار B/C برابرند. |
| سپرده مشتری A64:J80 | B مانده اول ماه؛ C اصلاح؛ D سرستون `سپرده هاي دريافتي طي دوره- اصلاح شده`؛ E دریافت سپرده؛ F تسویه سپرده؛ G مانده پایان دوره؛ H سود تجمعی تا ۱۴۰۱/۱۲/۲۹؛ I سود طی یک‌ماه منتهی به ۱۴۰۲/۰۱/۳۱؛ J سود تجمعی تا پایان ماه جاری. |
| هزینه مالی A83:C87 | B هزینه ماه جاری؛ C هزینه تجمعی تا همان تاریخ؛ برابر بودن آن‌ها در این گزارش با دورهٔ اولین ماه سازگار است. |

واحد مبالغِ جداول بالاست «میلیون ریال». عنوان دورهٔ «ابتدای سال مالی تا پایان ۱۴۰۲/۰۱/۳۱» و برابری مقادیر ماه/تجمعی نشان می‌دهد گزارش در اولین ماه نمایش‌داده‌شدهٔ سال قرار دارد؛ اما روز دقیق شروع ماه و تاریخ آغاز سال مالی در سلول‌ها تصریح نشده‌اند. دورهٔ مقایسه‌ای سال قبل یا چندماههٔ قبلی گزارش نشده است.

**اصلاحات و مقدار canonical:** در جاهایی که جداول مانده، B/C/D به‌ترتیب مانده، اصلاح و مقدار اصلاح‌شده را با عنوان صریح نشان می‌دهند، BANK-M-010، D را معیار اصلی می‌داند؛ B و C فقط برای ردگیری/کنترل‌اند. در این نمونه C20:C33، C37:C41، C45:C47، C51:C54، C65:C80 و C84:C87 صفر عددی‌اند. این صفرها دادهٔ صریح‌اند، نه خانهٔ خالی. درآمدها و هزینه‌های خلاصه ستون تعدیل جداگانه ندارند.

**قید اصلاح جریان‌ها:** متن A91 می‌گوید «مبالغ مندرج در ستون هاي تسهيلات اعطايي و وصولي طي دوره و هم چنين ستون هاي سپرده هاي دريافتي و تسويه شده طي دوره در برخي موارد شامل اصلاحات و تغيير طبقه بندي مي باشد.» بنابراین E/F تسهیلات و E/F سپرده‌های مشتری می‌توانند اصلاح/تغییر طبقه‌بندی را در خود داشته باشند؛ Workbook مقدار آن جزء را جدا نمی‌کند. این موضوع برای تعبیر مقدار به‌عنوان جریان ناخالص اصلی `OPEN` باقی می‌ماند.

**علامت:** F20:F33 و F65:F80 عمدتاً منفی‌اند، با عنوان‌های «وصولی» و «تسویه‌شده». مقدار منفی احتمالاً در کنترل مانده نقش کاهنده دارد، اما قاعدهٔ قراردادی علامت از عنوان به‌تنهایی ثابت نیست؛ مقدار منبع را عیناً حفظ کنید. مقدار منفی A91 وجود ندارد چون A91 متن توضیحی است. در جداول سود/زیان غیرعملیاتی، اصلاً بخش داده‌ای مشاهده نشد.

## ۷. جمع‌ها و کنترل‌های عددی

معادلات زیر برای کنترل محاسبه شدند؛ هیچ مقدار گزارش‌شده‌ای تغییر یا جایگزین نشده است.

| کنترل | نتیجه و شاهد |
|---|---|
| درآمد ماهانه و تجمعی | B11:B15 با C11:C15 برابرند؛ در این دوره، B11= C11 = 42,393,532 میلیون ریال. برابری با تک‌ماه بودن دوره سازگار است، نه اثبات یک قاعدهٔ همیشگی. |
| درآمد خلاصه/تفصیل | B11 = H33 = 42,393,532 و C11 = I33 = 42,393,532 میلیون ریال. جمع درآمد A33 از جزئیات H20:H32 / I20:I32 به‌دست می‌آید؛ A11 خلاصه است و نباید جداگانه به آن افزوده شود. |
| مانده تسهیلات | برای A20:A33، D=B+C و G=D+E+F دقیقاً برقرار است. نمونه: D20=420,462,006+0؛ G20=420,462,006+15,644,680−16,360,880=419,745,806 میلیون ریال. این رابطه کنترل عددی است، نه تأیید مستقل تعریف حسابداری. |
| جمع تسهیلات | ردیف A33 برابر مجموع A20:A32 در B:I است. A33: B 4,262,876,766؛ C 0؛ D 4,262,876,766؛ E 232,261,277؛ F -243,972,951؛ G 4,251,165,092؛ H/I هرکدام 42,393,532 میلیون ریال. |
| درآمد تجمعی در تسهیلات | H20:H33 = I20:I33 در همهٔ ردیف‌ها؛ این با گزارش اولین ماه سازگار است. H/I دو زمان‌بندی یک Metric درآمد هستند، نه دو درآمد مستقل. |
| سپرده‌گذاری نزد بانک‌ها | A41 جمع A37:A40 است؛ D=B+C و F=D+E در ردیف‌های جزئی برقرار است. A41: D 191,922,054؛ E 184,769,438؛ F 376,691,492 میلیون ریال. |
| اوراق بدهی | A47 جمع A45:A46 است و F=D+E برقرار است. A47: D 105,600,228؛ E 4,842,292؛ F 110,442,520 میلیون ریال. |
| سهام | A54 جمع A51:A53 است؛ تغییر E=0 و F=D. A53 ذخیره کاهش ارزش در همهٔ ستون‌ها صفر صریح است. A54: D/F 206,248,828 میلیون ریال. |
| هزینه سود سپرده | B58=C58=30,042,349 و I80=J80=30,042,349 میلیون ریال؛ بنابراین خلاصه A58 با تفصیل هزینه A80 تطبیق دارد. |
| مانده و سود سپرده مشتری | برای A65:A80، D=B+C، G=D+E+F و J=H+I برقرار است؛ ردیف A80 جمع A65:A79 در همهٔ ستون‌هاست. H80=0، I80=J80=30,042,349 میلیون ریال. |
| هزینه مالی | A59=B/C=847,758؛ A87=B/C=847,758 و جمع A84:A86 نیز با A87 برابر است. این سطوح خلاصه/تفصیل‌اند، نه هزینه‌های مستقل. |

### مقادیر خلاصهٔ اصلی، طبق واحد منبع

| عنوان | ماه جاری | تجمعی تا ۱۴۰۲/۰۱/۳۱ | سلول‌ها |
|---|---:|---:|---|
| درآمد تسهیلات اعطایی | 42,393,532 | 42,393,532 | B11/C11 |
| درآمد سپرده‌گذاری | 332,038 | 332,038 | B12/C12 |
| درآمد اوراق بدهی | 0 | 0 | B13/C13 |
| درآمد سرمایه‌گذاری‌ها | 0 | 0 | B14/C14 |
| درآمد کارمزد | 2,163,555 | 2,163,555 | B15/C15 |
| هزینه سود سپرده‌ها | 30,042,349 | 30,042,349 | B58/C58 |
| هزینه‌های مالی | 847,758 | 847,758 | B59/C59 |
| هزینه کارمزد | 928,707 | 928,707 | B60/C60 |

صفرهای B13:C14، A53 و سایر سلول‌هایی که عدد 0 دارند، صفرهای عددی منبع‌اند. خانه‌های خالیِ ساختاری (برای مثال بعضی ردیف‌های کادر توضیحات) مقدار صفر نیستند. خط‌تیره‌ای به‌عنوان مقدار در محدودهٔ داده‌های این هشت جدول مشاهده نشد.

## ۸. دوباره‌شماری و نقش خلاصه/تفصیل

- **درآمد تسهیلات:** A11 با H33/I33 و جمع جزئیات A20:A32 برابر است. فقط سطح تفصیل به‌عنوان دادهٔ محصولی ذخیره/تحلیل شود؛ خلاصه A11 و جمع A33 برای تطبیق بمانند.
- **هزینه سود سپرده:** A58 با I80/J80 برابر است؛ اقلام تفصیلی A65:A79 هزینه را به نوع سپرده می‌شکنند. A58/A80 و اجزا با هم جمع نشوند.
- **هزینه مالی:** A59 با جمع A87 و اجزای A84:A86 برابر است؛ A59/A87 کنترل/خلاصه هستند.
- **جمع‌های سایر جدول‌ها:** A41، A47، A54 نیز جمع ردیف‌های جزئی خود هستند.
- **درآمد کارمزد قرض‌الحسنه:** A93 آن را در A15 می‌گنجاند؛ ردیف درآمدی مستقلی برای این نوع کارمزد در جدول تسهیلات گزارش نشده است. افزودن مبلغ تخمینی یا جمع دو بار مجاز نیست.
- **اصلاحات:** در جدول‌هایی که D مقدار اصلاح‌شده است، B/C را با D جمع نکنید. در جریان‌های یادشده در A91، اجزای اصلاح/تغییر طبقه‌بندی جدا ارائه نشده‌اند؛ با مقدار اصلی دیگری جمع یا دوباره اصلاح نشوند.

## ۹. مقایسهٔ ساختاری با سامان و ملت

ارزیابی‌ها بر شواهد ثبت‌شده در دو سند مرجع و Workbook جدید تکیه دارند. «NOT OBSERVED» فقط یعنی در این فایل حاضر دیده نشد.

| حوزه | سامان | ملت | `websader.xlsx` | ارزیابی |
|---|---|---|---|---|
| بخش‌های گزارش | درآمد، تسهیلات، سرمایه‌گذاری‌ها، هزینه، سپرده مشتری، هزینه مالی، غیرعملیاتی و FX | هستهٔ مشابه و همان بخش‌های غیرعملیاتی/FX | بیشتر بخش‌های مشترک؛ non-op و FX table مشاهده نشد | `SIMILAR — likely related, but equivalence not fully established`؛ هسته ساختاری نزدیک است، پوشش کامل یکسان نیست. |
| خانواده‌های درآمد | پنج عنوان خلاصه در A11:A15 | همان پنج عنوان | همان پنج عنوان در A11:A15 | `COMMON — same economic meaning supported by evidence` برای خانواده‌های عنوان‌دار؛ دامنه/واحد زمانی در قرارداد مستقل بماند. |
| خانواده‌های هزینه | سود سپرده، هزینه مالی، کارمزد | همان سه خانواده | همان سه خانواده در A58:A60 و هزینه مالی تفصیلی | `COMMON — same economic meaning supported by evidence`؛ A61 در این نمونه نیز ناقص‌بودن هزینه‌ها را اعلام می‌کند. |
| اطلاعات تسهیلات | ۱۳ نوع ردیف؛ مانده، اعطا، وصول، درآمد | همان ۱۳ نوع و ستون‌های بیشتر درآمدی | همان ۱۳ نوع؛ H ماهانه و I تجمعی؛ A91 قید اصلاح/طبقه‌بندی برای جریان‌ها | `COMMON — same economic meaning supported by evidence` برای خانواده‌ها؛ قرارداد Flow به دلیل یادداشت A91 متفاوت/نیازمند بررسی است. |
| سپرده مشتری | مانده، دریافت، تسویه و سود تفصیلی | همان | همان ۱۵ نوع ردیفی؛ H/I/J سود | `COMMON — same economic meaning supported by evidence`؛ ساختار دورهٔ سود متفاوت و A91 قید گردش دارد. |
| سپرده‌گذاری/سرمایه‌گذاری بانک | سپرده بانکی، اوراق، سهام و ذخیره | همان | همان عناوین و Dimensionهای اصلی | `COMMON — same economic meaning supported by evidence`؛ تغییر خالص با گردش ناخالص یکی نیست. |
| اوراق بدهی | اوراق دولتی/سایر | همان | همان دو عنوان | `COMMON — same economic meaning supported by evidence`؛ «سایر» تفصیل نشده است. |
| سهام | کوتاه‌مدت/بلندمدت/ذخیره کاهش ارزش | همان | همان سه ردیف؛ همگی مقادیر غیرذخیره positive; reserve zero | `COMMON — same economic meaning supported by evidence` برای عنوان/ساختار؛ رفتار غیرصفر ذخیره در این نمونه آزموده نشده است. |
| موقعیت ارزی | جدول FX با ۱۴ ارز نام‌دار | جدول FX با ۱۳ ارز نام‌دار و تأیید مالک برای واحد ریالی | جدول موقعیت FX غایب؛ فقط سپرده‌های «ارزی» طبقه‌بندی شده‌اند | `NOT OBSERVED`؛ طبقه سپرده ارزی جایگزین net open FX نیست. |
| سود/زیان غیرعملیاتی | بخش سود/زیان | بخش سود/زیان | جدول مربوطه غایب | `NOT OBSERVED`. |
| ساختار دوره | دوره منتهی به ۱۴۰۵/۰۷/۳۰؛ ماهانه و YTD قبلی/اصلاح‌شده/فعلی | همان تاریخ پایان؛ درآمد/هزینه با ستون‌های بیشتر | منتهی به ۱۴۰۲/۰۱/۳۱؛ درآمد/هزینه فقط ماه و YTD | `DIFFERENT — same-looking labels or structures have different meanings` برای قرارداد زمانی؛ مفهوم ماه/YTD مشترک است، اما تعداد/نقش ستون‌ها برابر نیست. |
| ساختار اصلاح | اصلاح‌های جداگانه در چند جدول درآمد/هزینه/مانده | اصلاح‌های جداگانه در چند جدول | جدول‌های خلاصهٔ درآمد/هزینه اصلاح مستقل ندارند؛ ستون‌های مانده اصلاح دارند؛ A91 می‌گوید بعضی Flowها اصلاح/طبقه‌بندی را در خود دارند | `DIFFERENT — same-looking labels or structures have different meanings`؛ BANK-M-010 فقط جایی اعمال شود که مقدار «اصلاح‌شده» صریح وجود دارد. |
| واحد و مقیاس | واحد بخش‌ها بررسی/ثبت شده؛ FX طبق توضیح مالک معادل ریالی | واحد عمومی میلیون ریال؛ واحد FX با تصمیم BANK-M-018 معادل ریالی شد | واحد اعلام‌شده برای هشت جدول میلیون ریال؛ جدول FX وجود ندارد | `COMMON — same economic meaning supported by evidence` برای جداول مبلغی مشاهده‌شده؛ شامل FX نمی‌شود. |
| جمع/خلاصه/تفصیل | تطبیق درآمد تسهیلات، هزینه سود سپرده و هزینه مالی ثبت شده | همین روابط تأیید عددی شده | A11 با درآمد تفصیلی؛ A58 با هزینه سود A80؛ A59 با A87 برابر | `COMMON — same economic meaning supported by evidence`؛ نقش control را حفظ کنید و دوباره‌شماری نکنید. |

## ۱۰. ارزیابی همگرایی قالب گزارش

| سطح | ارزیابی | شواهد/حدود |
|---|---|---|
| شباهت ساختاری | قوی در بخش‌های اصلی | ترتیب و نام بسیاری از بخش‌ها/جدول‌ها و محدوده‌های ردیفی با نمونه‌های قبلی هم‌راستاست؛ اما بخش FX و non-op در این فایل حاضر نیستند. |
| شباهت اصطلاحی | قوی | بیشتر عنوان‌های درآمد، نوع تسهیلات، محصولات سپرده، سپرده‌گذاری، اوراق، سهام و هزینه در سه نمونه هم‌نام یا بسیار نزدیک‌اند. |
| شباهت معنایی | متوسط/قوی برای مفاهیم پایه، نه همهٔ جزئیات | تراز مانده/جریان، درآمد و هزینه با شواهد عنوان و تطبیق‌ها پشتیبانی می‌شوند. اما A91 اصلاح/تغییرطبقه‌بندی در Flow را گوشزد می‌کند، و A93 رابطهٔ کارمزد قرض‌الحسنه با درآمد کارمزد را مشخص می‌کند. |
| شباهت قراردادی | محدود | واحد بسیاری از مبالغ یکسان است، اما تاریخ دوره، آرایش ماه/YTD و وجود ستون اصلاح در جداول متفاوت است. دو جدول FX/non-op نیز در این Workbook نیستند. |

سه نمونه پشتوانه‌ای برای وجود یک هستهٔ گزارش‌دهی مشترک‌اند، اما **همگرایی کاملِ استاندارد قراردادی را ثابت نمی‌کنند**. چون نمونهٔ جدید دوره‌ای در ۱۴۰۲ دارد و دو نمونهٔ دیگر دورهٔ ۱۴۰۵، درحالی‌که تاریخ انتشار قالب‌ها معلوم نیست، نمی‌توان از این داده‌ها نتیجه گرفت گزارش‌های «جدیدتر» به‌سوی قالب واحد حرکت کرده‌اند یا این Workbook متعلق به نسل قدیمی‌تر است.

## ۱۱. یافته‌های جدید و وضعیت Metricها در سه بانک

### نامزدهایی که اکنون در سه نمونه شاهد دارند

با تکیه بر کاندیدهای فعلی در Master و دو چک‌لیست قبلی، این مفاهیم در نمونه‌های سامان، ملت و `websader.xlsx` مشاهده شده‌اند؛ این سه‌بانکی بودن شاهد است، نه تصویب نهایی:

- درآمدهای `loan_income`، `bank_deposit_income`، `debt_security_income`، `investment_income` و `fee_commission_income`.
- هزینه‌های `deposit_interest_expense`، `financial_expense` و `fee_commission_expense`.
- مانده، اعطا، وصول و درآمد تسهیلات؛ Dimension نوع تسهیلات.
- مانده، دریافت و تسویه سپرده مشتری و هزینه سود سپرده؛ Dimension نوع/محصول سپرده.
- مانده سپرده بانک نزد بانک‌ها، اوراق بدهی و سهام؛ Dimension نوع/مدت مشاهده‌شده.
- ردیف ذخیره کاهش ارزش سهام در هر سه نمونه وجود دارد؛ فقط ملت در نمونهٔ ثبت‌شده مقدار غیرصفر منفی داشت، پس ماهیت مقدار غیرصفر هنوز نیازمند قاعده است.

### نامزدهایی که شواهدشان هنوز از یک یا دو نمونه است

- `non_operating_profit_loss` و Dimension نوع قلم: در سامان و ملت جدول داشتند؛ در این Workbook **NOT OBSERVED**.
- `net_open_fx_position`، `foreign_exchange_rate` و Dimension نوع ارز برای موقعیت باز: در سامان و ملت جدول داشتند؛ در این Workbook **NOT OBSERVED**.
- درآمد/هزینهٔ مستقل عملیات ارزی، مطالبات از دولت، و مطالبات/اطلاعات شعب خارج از کشور: در نمونهٔ سوم جدول داده‌ای دیده نشد. A93 نبود اطلاعات مطالبات دولت و شعب خارجی را صریحاً اعلام می‌کند؛ این **دلیل عدم پوشش این فایل** است، نه دلیل عدم وجود Metric در بانک.

### یافته‌های جدید این نمونه

1. یادداشت A91 برای اولین بار در این مجموعهٔ سه نمونه، صریح می‌گوید بعضی جریان‌های تسهیلات و سپرده اصلاح/تغییر طبقه‌بندی را شامل می‌شوند. این نامزد یک قید/ویژگی کیفیت و تفسیر Flow است؛ فعلاً Metric جدیدی پیشنهاد نمی‌شود.
2. A93 می‌گوید کارمزد وام قرض‌الحسنه در `درامد کارمزد` ثبت شده است. این شاهد جدیدِ دامنه/مرز طبقه‌بندی است، نه قلم درآمد جداگانه.
3. یادداشت A93 مطالبات از دولت و شعب خارج کشور را در جداول موجود نمی‌داند. این محدودیت منبع باید به‌عنوان پوشش ناقص ثبت شود.
4. Metric اقتصادی جدیدی که مستقل از کاندیدهای جاری باشد با شواهد کافی شناسایی نشد.

## ۱۲. پیشنهادهای محدود برای تغییرات آتی Master Standard

هیچ تغییری در Master اعمال نشده است. پیشنهادها فقط برای بازبینی مالک‌اند:

| بخش Master | پیشنهاد | شاهد این Workbook | نسبت با تصمیم موجود | تعمیم‌پذیری / نیاز مالک |
|---|---|---|---|---|
| §5.1 درآمدها | شواهد سوم را برای پنج Metric درآمدی ثبت کنید و صریحاً قید بزنید کارمزد قرض‌الحسنه در کارمزد گزارش می‌شود. | A11:A15 و A93 | تأییدکنندهٔ کاندیدهای BANK-M-011؛ مرز کارمزد با درآمد تسهیلات را روشن‌تر می‌کند. | پنج خانواده اکنون در سه نمونه مشاهده شده؛ تعریف canonical و سطح ذخیره هنوز مالک می‌خواهد. |
| §5.2 هزینه‌ها | شواهد سوم برای سه هزینهٔ خلاصه و تطبیق سود سپرده/هزینه مالی اضافه شود. | A58:A60، A84:A87، A80 | تقویت BANK-M-012 و اصل جلوگیری از دوباره‌شماری. | در سه نمونه دیده شده؛ پوشش کامل نیست و A61 این را می‌گوید. |
| §5.3.2 Flow | قید «اصلاح یا تغییر طبقه‌بندی می‌تواند در ستون جریان درج شود» را به فهرست کنترل منبع/کیفیت Flow اضافه کنید. | یادداشت دقیق A91 درباره E/F تسهیلات و سپرده | با اصل تفکیک Flow و اصلاح سازگار است، اما صورت جدیدی از گزارش‌دهی است؛ BANK-M-010 به‌تنهایی برای آن کافی نیست چون جزء اصلاح جدا نشده است. | فعلاً فقط یک نمونه؛ تعمیم قرارداد canonical نیازمند تأیید مالک و نمونهٔ بیشتر است. |
| §5.5 هم‌پوشانی | رابطهٔ درآمد کارمزد قرض‌الحسنه با درآمد کارمزد را در مثال مرزبندی نگه دارید. | A93 و A15 | تقویت اصل عدم دوباره‌شماری و استفاده از یادداشت منبع برای تعریف دامنه. | به‌عنوان یک مورد این بانک قطعی؛ عمومیت قرارداد در بانک‌های دیگر باز است. |
| §6 و §7 قرارداد زمانی | مدل داده باید اجازه دهد درآمد/هزینه فقط دو مقدار ماهانه و YTD داشته باشند و ستون اصلاحی/مقدار قبلی در بعضی جدول‌ها غایب باشد. | A10:C15، A57:C60، A19:I19، A64:J64 | با BANK-M-009/010 سازگار؛ نشان می‌دهد ستون‌بندی و اصلاح قابل تعمیم از یک نمونه نیست. | اصل انعطاف عمومی است؛ نگاشت هر جدول به مالک وابسته است. |
| §3.2 قاعده ردیف بی‌برچسب و BANK-M-019 | قاعده در سه‌بانکی بررسی بعدی حفظ شود؛ این فایل مورد نمونه‌ای با ستون اول خالی در داده ندارد. | محدوده‌های داده A11:C15، A20:I33، A37:F40، A45:F46، A51:F53، A58:C60، A65:J79 و A84:C86 | با تصمیم موجود تضادی مشاهده نشد؛ آزمون واقعی این نمونه برای ردیف خالی رخ نداده است. | قاعدهٔ عمومی قبلاً مصوب است؛ شواهد این بانک آن را نه تأییدِ موردی می‌کند و نه نقض. |
| §8 شواهد بین‌بانکی | تعداد نمونه‌ها را به سه برسانید و وضعیت کاندیدها را از «دو بانک» به «سه بانک» ارتقا دهید، بدون تغییر به «مصوب». | بخش‌های جدول ۳ و کنترل‌های بخش ۷ این گزارش | سازگار با BANK-M-017؛ Gate اعتبارسنجی و تأیید نهایی هنوز باز است. | فقط برای مفاهیم واقعاً مشاهده‌شده در هر سه نمونه. |

## ۱۳. ابهام‌ها، محدودیت‌ها و اعتماد

| موضوع | وضعیت | دلیل/نیاز بعدی |
|---|---|---|
| هویت بانک | CONFIRMED BY OWNER | مالک در 2026-11-10 تأیید کرد فایل متعلق به بانک صادرات است؛ این هویت داخل Workbook درج نشده و از نام فایل استنتاج نشده است. |
| واحد/معنای D64 سپرده‌ها | OPEN — semantic equivalence not established | عنوان D64 «سپرده دریافتی طی دوره ـ اصلاح‌شده» است؛ رابطهٔ عددی با B/G با مانده آغاز اصلاح‌شده سازگار است، اما C همه صفر است. تصمیم Saman-specific را خودکار به این نمونه تعمیم نمی‌دهیم. |
| جریان‌های تسهیلات و سپرده | OPEN — semantic equivalence not established | یادداشت A91 می‌گوید برخی مبالغ اصلاح/تغییر طبقه‌بندی را دربر می‌گیرند؛ مقدار اصلاحی جدا یا معیار جداگانه مشخص نیست. |
| علامت وصول/تسویه | OPEN | مقدارهای منفی و تراز عددی مشاهده می‌شود، اما قاعدهٔ علامت قراردادی از عنوان تنها به دست نمی‌آید. |
| درآمد قرض‌الحسنه | برداشت مستقیم از یادداشت، دامنه جزئی | A93 فقط می‌گوید کارمزد وام قرض‌الحسنه در درآمد کارمزد لحاظ شده؛ تفکیک مبلغ یا همهٔ اجزای درآمد قرض‌الحسنه ارائه نشده است. |
| درآمد/هزینه‌های اعلام‌نشده | محدودیت صریح | A16 و A61 ناقص‌بودن پوشش را می‌گویند؛ A93 مطالبات دولت/شعب خارجی را در جداول نمی‌بیند. عدم مشاهده صفر نیست. |
| FX و سود/زیان غیرعملیاتی | NOT OBSERVED | جدول مستقل در Workbook حاضر نیست؛ وجود/عدم وجود در بانک استنتاج نمی‌شود. |
| دوره و تاریخ انتشار | دورهٔ پایان معلوم، شروع/انتشار نامعلوم | تاریخ پایان `۱۴۰۲/۰۱/۳۱` در سرستون‌هاست؛ روز آغاز دقیق ماه/سال مالی و تاریخ انتشار درج نشده است. |
| همگرایی قالب | اعتماد متوسط برای هسته، پایین برای قرارداد کامل | عنوان‌ها و جداول پایه مشترک‌اند؛ دوره‌ها/اصلاحات/یادداشت‌ها و پوشش جدول‌ها تفاوت دارند. سه نمونه برای اثبات روند زمانی کافی نیستند. |

**مشاهدات مستقیم:** عنوان‌ها و متن‌های سلولی، نام Sheet، ابعاد و ویژگی‌های فنی، تاریخ‌های سرستون، واحدهای اعلامی، مقدارها و صفرهای عددی، یادداشت‌های A91 و A93، و تطبیق‌های محاسبه‌شده با اعداد منبع.

**برداشت/پیشنهاد:** نام Metricها، هم‌ارزی اقتصادی بین بانک‌ها، تفسیر D64، ماهیت Flowهای اصلاح‌شده، قاعدهٔ علامت و هر پیشنهاد برای تغییر Master. این موارد نهایی نیستند و در جدول بالا با وضعیت باز مشخص شده‌اند.

**محدودیت ابزار:** Workbook با `openpyxl` مستقیماً خوانده شد و ویژگی‌های شیت/سلول قابل دسترس بودند؛ محتوای نمایشی UI اکسل جداگانه بازبینی بصری نشد. برای مقدارهای عددی، مقدارهای ذخیره‌شده و قالب‌های عددی ثبت شدند؛ فرمولی برای مقایسهٔ مقدار cache وجود نداشت.



---

### Absorbed: DB_STD_002_003_CROSS_TASK_RECONCILIATION_2026-11-19.md

# DB-STD-002 / DB-STD-003 — Cross-Task Reconciliation

**Date:** 2026-11-19  
**Purpose:** Consolidate existing evidence and separate completed sub-deliverables from genuine blockers. This document does not approve unresolved financial semantics or authorize implementation.

## 1. Executive result

| Task | Evidence/design already complete | Genuine remaining gate | Status |
|---|---|---|---|
| DB-STD-002 — Monthly activity reports | Six-category parent taxonomy approved; three bank workbooks reviewed; 18 candidate Metrics and 7 candidate Dimensions inventoried; owner-confirmed rules for issuer selection, blank-label rows, restatement selection, ambiguity questions and non-double-counting recorded | Final canonical Metric/Dimension and temporal/value contracts; several semantic owner decisions; complete coverage validation; explicit owner approval | PARTIAL |
| DB-STD-003 — Periodic financial reports | Independent report family defined; 17-entry bank periodic Header dictionary v1.1 exists; two bank samples compared; 16 initial Headers found in both and 17th added by decision; owner clarified period columns and extraction-scope principle | Restatement basis/bridge; supplementary and multi-level table scope; comprehensive-income output defect; representative validation of 3/6/9/12-month reports; issuer identity for the purported third sample | PARTIAL |

The completed work below must not be re-run as if it were absent. The tasks remain PARTIAL because their remaining gates are substantive, not merely because their reports are unfinished.

## 2. DB-STD-002 — monthly activity reports

### 2.1 Completed and evidenced

1. The parent taxonomy is exactly six peer categories, approved by the owner on 2026-11-11:
   - operating income;
   - non-operating income;
   - operating expenses;
   - non-operating expenses;
   - balances and positions;
   - operational amounts and volumes.
2. The taxonomy applies only to monthly activity reports; it must not be reused for periodic 3/6/9/12-month financial statements.
3. The monthly workbooks of Saman, Mellat and Saderat have been reviewed. Saderat issuer identity was explicitly confirmed by the owner; issuer identity must be selected/confirmed by the user on ingestion, not guessed from filename or workbook layout.
4. The consolidated candidate register contains 18 candidate Metrics and 7 candidate Dimensions. These remain candidates, not approved canonical definitions.
5. The following rules are already established and should not be reopened without new evidence:
   - a data row whose first/label cell is blank is ignored as a whole;
   - restated/final values are the primary analysis values; earlier/original and adjustment values are retained as related evidence and not double-counted;
   - an ambiguous Header or economic meaning stops processing for a specific clarification; unresolved ambiguity rejects the whole report;
   - totals and detailed rows are not both counted as independent economic inputs;
   - missing disclosure is not zero;
   - sign alone does not determine income versus expense;
   - source Header text is preserved; company-specific Header mapping is distinct from the six-category parent taxonomy.
6. Cross-bank observations support these candidate families across all three samples: loan income, deposit income, debt-security income, investment income, fee/commission income, deposit-interest expense, financial expense, fee/commission expense, loan balances/flows, customer-deposit balances/flows, and bank investment balances. Three-sample occurrence is evidence, not final semantic approval.

### 2.2 Remaining blockers — no guessing

| Blocker | Why it remains open | Safe current treatment |
|---|---|---|
| Non-operating profit/loss rows and dual-nature items | Positive/negative values and combined profit/loss labels do not define canonical category by themselves | Preserve source meaning; do not assign income/expense category until semantic rule is approved |
| Loan/guarantee receivable rows | Labels such as borrowers for paid letters of credit/guarantees do not uniquely establish income, receivable, recovery or fee nature | Keep unresolved source-specific mapping; block canonical admission |
| Financial expense classification | Observed in multiple tables but operating/non-operating classification is not yet evidenced uniformly | Do not force into either expense category |
| FX and multi-currency | FX open position is observed, but currency amount scale, FX income/expense and rate-date semantics are not complete | Preserve position/FX attributes separately; no inferred transaction volume or conversion |
| Net change versus gross activity | Net movement in investment balances is not gross purchase/sale volume | Store only the evidenced concept; do not derive gross flows |
| Restatement/reclassification embedded in flows | Saderat note indicates some flows include adjustment/reclassification without a separately identifiable adjustment column | Keep source-specific quality/interpretation flag; do not generalize from one sample |
| Coverage completeness | Saman explicitly warns that operating income/expense summaries are incomplete; absence in a sample is not evidence of zero or non-existence | Mark coverage limitations; do not treat unobserved categories as zero |
| Final canonical register and approval | Current 18 Metrics / 7 Dimensions are candidates, and Gates C–G are not approved | Do not mark parent standard complete or authorize implementation |

### 2.3 Decision

DB-STD-002's parent taxonomy and cross-bank evidence collection are complete sub-deliverables. The full monthly banking standard cannot be marked DONE until Metric/Dimension, temporal/value, reconciliation, cross-bank validation and owner-approval gates are completed. Other industries require their own real samples; the bank standard must not be silently generalized to all industries.

## 3. DB-STD-003 — periodic financial reports

### 3.1 Completed and evidenced

1. Periodic financial reports are a separate report family from monthly activity reports. It covers 3-, 6-, 9- and 12-month fiscal periods; 12 months is the annual report.
2. “Cumulative/YTD” describes the temporal basis of flow values, not a separate report type. It does not apply to point-in-time balance-sheet facts.
3. The bank periodic Header dictionary exists at `database/dictionaries/header_dictionary.json`, version 1.1, with 17 Standard Headers and source Header variants.
4. The two compared samples are:
   - Saderat six-month report ending 1403/06/31, with issuer identity confirmed by the owner;
   - Parsian periodic workbook evidence recorded in `parsian_periodic_report_1.md` and follow-up reports.
5. All 16 initial Standard Headers were observed in both samples; the 17th was added by a later owner decision. Two punctuation-only source variants were reconciled under their existing Standard Headers. The phrase “توضیحات در خصوص تغییرات بااهمیت” in the second sample is not a principal Header and was not added.
6. The fiscal year in the validated sample runs 1403/01/01 through the end of Esfand.
7. The owner-confirmed Parsian column meanings are:
   - B: current six-month period ending 1403/06/31, unaudited;
   - C: comparative six-month period ending 1402/06/31, audited and restated;
   - D: prior full fiscal year ending 1402/12/29, audited and restated.
8. The approved scope rule is inverse: each extractable section must map to one of the 17 Standard Headers. Non-matching sections identified in the two samples are out of extraction scope; a page-level summary heading does not remove an otherwise matching standard section. Remaining in-scope Headers use the canonical database contract; no extra analytical taxonomy is created.
9. The user has confirmed that the dictionary file's current version is the working baseline. This is a design artifact, not proof that a software standard is activated.

### 3.2 Additional sample identity control

`postbank_periodic_report_1.md` is titled as a Postbank quarterly workbook inspection, but its own ambiguity register says the issuer/ticker must be confirmed because the filing title says Parsian while the filename says Postbank. It is not an admissible third-bank validation sample until issuer identity is established from an authoritative filing cover or exchange record. Do not count it as Postbank or Parsian evidence by filename.

Reports 1–3 for Parsian are audits/analyses of the same workbook, not three independent reporting-period samples. They cannot establish layout drift across different periods.

### 3.3 Remaining blockers — no guessing

| Blocker | Why it remains open | Safe current treatment |
|---|---|---|
| Restatement/reclassification basis | Comparative values are labelled restated, but the source evidence does not provide the reason or adjustment bridge | Keep audited/restated status separate from the numeric fact; do not invent restatement cause or bridge |
| Supplementary tables and multi-level structures | The 17-Header dictionary establishes principal sections, but some nested/supplementary tables need explicit in-scope/out-of-scope decisions and parent-child interpretation | Extract only when the table's meaning and relationship to a Standard Header are unambiguous |
| Comprehensive-income statement output defect | Existing review records a system/output error for this statement; the source-level mapping alone cannot establish whether the defect is in extraction, transformation or display | Keep this path blocked pending reproduction and root-cause evidence; do not mask it by excluding the statement |
| 3/6/9/12-month generalization | Current validated samples are six-month reports; a quarterly/three-month sample and a nine-month sample are needed to validate duration rules and year-end behavior | Do not infer standalone-quarter values or generalize all duration semantics from six-month samples |
| Third-sample identity | Postbank-named report conflicts with the issuer name in the filing evidence | Do not count it until issuer is confirmed |
| Temporal type per table | Flow, stock, ratio, quantity and narrative data coexist in a workbook; “period ended” alone is insufficient to classify every value | Assign duration/instant basis per fact/table only from its own header and row semantics |

### 3.4 Decision

The 17-Header dictionary and two-sample comparison are completed sub-deliverables. DB-STD-003 remains PARTIAL until the restatement basis, supplementary structures, comprehensive-income defect and representative 3/6/9/12-month validation are resolved. The dictionary is not an implementation-ready ingestion profile.

## 4. Work sequencing to prevent loops

1. Do not repeat the completed taxonomy, three-bank inventory, 17-Header dictionary creation, or two-sample comparison.
2. Resolve DB-STD-002 semantic blockers as a grouped decision set, then freeze the banking candidate register and complete the temporal/value and reconciliation gates.
3. For DB-STD-003, first establish an authenticated three-month and nine-month sample with verified issuer identity; then handle restatement and supplementary tables against the same standard.
4. Reproduce and isolate the comprehensive-income output defect separately; do not let a display/output issue silently change extraction scope.
5. Only after these gates are complete should either task be marked DONE. No code, ORM, schema, migration, database or tests were changed/run for this reconciliation.

## 5. Coordinated BANK-only progress — 2026-12-01

This dated update advances the existing work from the repository evidence. It does not erase the 2026-11-19 assessment or promote provisional mappings into approved catalogs.

### 5.1 Task 022 / DB-STD-002 — monthly standard

| Acceptance area | Disposition from current evidence | Remaining gate |
|---|---|---|
| Scope and parent taxonomy | **Satisfied:** BANK monthly activity only; the six owner-approved peer categories are fixed. | None for the taxonomy itself. |
| Sample evidence | **Satisfied as collection:** Saman, Mellat and Saderat review artifacts are present; their three-bank recurrence supports candidate families but does not prove complete coverage. | No additional review of the same samples is needed. A claim of exhaustive industry coverage still needs representative coverage evidence. |
| Candidate inventory | **Satisfied as a draft:** the integrated register has 18 candidate Metrics and 7 candidate Dimensions. The Saman register records source coordinates and explicit unresolved semantic issues. | Final approval must wait for unresolved definitions and reconciliation rules; do not relabel candidates as approved. |
| Temporal roles | **Resolved where source labels support it:** reported monthly columns are `DURATION/STANDALONE`; explicitly cumulative columns are `DURATION/YTD`; dated balances/opening/closing positions are `INSTANT` with no duration basis. Each cell/column keeps its own period and role. Net changes remain source-reported changes, not gross transactions. | Rows with date-only headers and ambiguous duration, embedded adjustments/reclassifications, and ambiguous movement semantics stay unresolved. |
| Value and reconciliation | **Resolved as safeguards:** missing is NULL/unknown rather than zero; explicit zero remains zero; source sign is preserved and does not assign income/expense; adjusted/restated final value is primary when explicitly identified; original and adjustment remain provenance; totals and detail are not both counted. | No general sign convention, cross-bank metric identity, or complete summary/detail reconciliation is evidenced for every candidate. |
| Ambiguity/admission | **Satisfied as policy:** clarification is required for material ambiguity; if unresolved, reject the whole report. | None for the policy; actual ambiguous mappings remain blocked until evidence/decision resolves them. |
| Final standard/approval | **Not satisfied.** | Resolve the remaining specific cases below and obtain approval of the final bank register/standard. |

The actionable unresolved cases are: (a) economic meaning and classification of paid letter-of-credit/guarantee receivables; (b) operating versus non-operating classification of financial expense where source evidence does not settle it; (c) sign and dual-nature treatment of profit/loss rows, including the negative investment-income observation; (d) FX income/expense versus the separately reported net open position and its rate-date semantics; (e) how net balance movement is represented without implying gross activity; (f) source-specific adjustments embedded in flows; and (g) coverage limits explicitly noted in the Saman sample. These are not requests to repeat recorded owner decisions.

### 5.2 Task 023 / DB-STD-003 — periodic standard

| Acceptance area | Disposition from current evidence | Remaining gate |
|---|---|---|
| Family boundary and dictionary | **Satisfied:** independent BANK periodic family; the current JSON dictionary has 17 approved Standard Headers and is authoritative. No monthly six-category taxonomy is applied. | None for the family boundary or the approved header names. |
| Extraction scope | **Satisfied as a rule:** inverse scope; only semantically matching approved headers are in scope. Unmatched narrative is excluded. Ambiguity stops the report; unresolved means whole-report rejection. | Per-report matching still requires authenticated structure and unambiguous semantics. |
| Sample comparisons | **Satisfied as existing evidence:** the Saderat and Parsian six-month sample reviews and follow-up structural evidence exist. The three Parsian report artifacts describe the same workbook. The Postbank-named artifact is identity-conflicted. | They do not provide independent three- and nine-month-period validation. |
| Structural header mapping | **Advanced to an evidence-backed candidate crosswalk:** Parsian title anchors identify candidate T01–T17 sections; see `BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md` §5. | The title-to-Standard-Header mapping is structurally supported, but exact table/body/column geometry conflicts across historical audit artifacts and remains provisional pending source-workbook confirmation. |
| Semantic Metric mapping | **Not satisfied as final mapping:** the 17 headers remain structural identities; proposal candidates do not become Metrics by title. | Resolve row/column semantics and cross-presentation overlap from an authenticated workbook; no metric inference from section title. |
| Temporal contract | **Satisfied logically:** YTD applies to supported duration flows; INSTANT balances have no duration basis; comparative values belong to the publishing version and their own actual period; PIT begins at publication; source standalone quarters may be stored only when explicitly reported, while derived quarters and TTM are runtime-only. | Validate 3-, 9- and 12-month layouts and resolve date-only/forecast columns with representative source evidence. |
| Versioning/restatement | **Rules satisfied; sample bridge open:** preserve all versions and apply approved PIT and ranking rules. | The restatement reason/adjustment bridge is not evidenced. |
| Supplementary/output acceptance | **Not satisfied:** multi-level supplementary structures and the comprehensive-income output defect remain open. | Resolve parent/child inclusion/reconciliation; reproduce and isolate the output defect. |

### 5.3 Task 007 / DB-DES-002 — Metric identity and mapping

The logical separation is established in Architecture §DB-DES-002: Raw Header → approved Standard Header is structural; Standard Header → Metric/Dimension is semantic and context-aware. The 17 periodic headers are not metrics, and the monthly taxonomy is not applied to periodic reports. Candidate periodic Metric/Dimension groupings and monthly candidate registers are documented. Exact row/column semantic rules, approved metric identities and reusable reconciliation identities are not complete. **Status: PARTIAL.**

### 5.4 Task 008 / DB-DES-003 — Report/Period and multi-period contract

The logical contract and Architecture are aligned: a report has primary filing metadata, while each fact links to its own actual Jalali FinancialPeriod; INSTANT/DURATION and fact-level duration basis are independent; comparative period/context, audit/restatement status, publication availability and PIT are preserved. The same workbook may contain different temporal roles and periods across tables and columns. Physical constraints, financial-calendar operations, consumer/caller reconciliation and executable acceptance remain outside this documentation-only completion. **Status: PARTIAL.**

### 5.5 External evidence genuinely required

1. An authenticated BANK periodic workbook from a three-month period and one from a nine-month period; a twelve-month source is also needed to validate year-end boundary behavior if not already supplied by the current verified sample evidence.
2. The corrected Parsian workbook (or a hash-linked worksheet extract) to reconcile conflicting recorded table bounds and confirm the candidate title anchors/column structure. The workbook is not present in this repository checkout.
3. Source disclosure or an owner decision establishing the restatement/reclassification reason and bridge for the comparative values.
4. Source-complete evidence or a scoped owner decision for the open monthly semantic cases listed in §5.1; specifically the ambiguous items cannot be closed by reusing taxonomy approval.
5. Reproduction evidence for the comprehensive-income output defect, identifying whether it occurs in extraction, transformation or presentation.

No test, migration, database operation, workbook modification, code change or schema change was performed in this update.

## 6. Current candidate-state reconciliation — 2026-12-13

This update incorporates DB-ING-009/010/011 and the current canonical approval/writer boundary. It does not convert candidate classifications into approved Metric IDs or executable mappings.

### 6.1 DB-STD-002 monthly BANK

- The six-category parent taxonomy remains owner-approved for monthly activity reports only. It is not reused for periodic 3/6/9/12-month reports.
- The integrated monthly register still contains 18 candidate Metrics and 7 candidate Dimensions. It remains a draft, not an approved canonical catalog.
- The unresolved cases in §5.1 remain open: A28/A29 economic nature; operating/non-operating financial expense; sign/dual-nature profit/loss; FX income versus net open position and rate-date semantics; net movement versus gross activity; source-specific adjustments; and sample coverage limits.
- No additional review of the same Saman/Mellat/Saderat source samples is required. New evidence must resolve a specific semantic gate or expand representative coverage with authenticated source identity.

### 6.2 DB-STD-003 periodic BANK

- The approved 17-entry header_dictionary.json remains a structural Raw Header → Standard Header dictionary. The 17 titles are not Metrics, and the monthly taxonomy is not applied.
- DB-ING-009 provides an evidence-linked row-semantic proposal for the current hash-identified Parsian workbook. DB-ING-010 remains a 459-cell candidate: 227 cells classified across measure/row/temporal dimensions, 232 candidate/unresolved, and zero canonical Metric IDs.
- DB-ING-011 reviewed the 232 candidate records and supports additional semantic/temporal interpretation. Its 2026-12-07 supplement uses the owner-approved Parsian Farvardin fiscal start and BANK periodic YTD rule to resolve the nine date-only T13–T16 temporal cases in the report text. This is report-only evidence; the machine-readable DB-ING-010 JSON remains unchanged because the automatic approval review blocked overwriting it.
- D211 remains incorrectly classified as RATE_OR_RATIO in the unchanged JSON; DB-ING-011 identifies it as AMOUNT / million Rial, alongside B211. The separate D211 correction and the nine temporal updates must not be described as persisted in the candidate matrix.
- The report-level review does not assign Metric IDs, approve a template/version, or authorize ingestion. The independent 3/9/12-month sample gaps, corrected Parsian geometry/hash, restatement bridge, supplementary/multi-level scope, comprehensive-income output defect and Postbank identity conflict remain open.

### 6.3 DB-DES-002 Metric identity and mapping

- Architecture §7.2/§7.3 preserves the structural versus semantic boundary: Raw Header → approved Standard Header is structural; Standard Header/context → Metric/Dimension is semantic.
- Current models provide FinancialMetric, MappingRule/MappingDecision, CanonicalDimensionSet/Member, CanonicalIdentityBinding and scoped CanonicalApproval. The Excel adapter requires caller-supplied CanonicalInputSpec selections; the writer validates each metric/dimension identity against an active binding and scoped approval. This is a fail-closed execution boundary, not evidence that the candidate BANK mappings are approved.
- Exact metric identities, dimension identities/values, reusable cross-presentation reconciliation and executable cell mappings remain incomplete. Task 007 stays PARTIAL.

**Status unchanged:** Tasks 007, 022 and 023 remain PARTIAL. No candidate JSON, workbook, code, ORM, schema, migration, database or data was changed by this update. No tests or workbook inspection were performed.


## Absorbed source reports — owner inputs and cross-wave decisions

The following owner-decision reconciliation, consolidated owner-input package and source-workbook/owner-reply materials are consolidated verbatim. Owner-provided observations and decisions retain their original scope; no unstated approval is inferred from a sample file or draft package.


---

### Absorbed: DB_W5_OWNER_DECISION_RECONCILIATION_2026-12-16.md

# W5 Owner Decision Reconciliation — 2026-12-16

**Status:** Owner policy inputs recorded; W5 acceptance remains NOT BASELINED and Tasks 007/022/023 remain PARTIAL.  
**Authority:** Owner statements in the 2026-12-16 conversation, reconciled against the current Master Working Packet and the existing Parsian evidence chain.  
**Scope:** BANK periodic financial statements and the monetary-unit convention. This record does not approve semantic Metric/Dimension identities or authorize ingestion.

## 1. Owner decisions recorded

The owner explicitly confirmed:

1. BANK periodic / interim financial statements (the 3-, 6-, 9- and 12-month family) follow one shared standard across banks. The fully analyzed Parsian workbook is the reference template for this shared structure; bank identity alone does not create a separate template.
2. The monetary reporting unit used in bank reports is **million Rial**.
3. Remaining technical implementation, source reconciliation, code, tests and documentation are delegated to the engineering workstream. Questions are to be raised only where a genuine owner-level economic or policy decision is missing.

These statements are recorded as owner-provided scope and unit policy. They do not imply approval of every row-level economic identity or of the candidate's production lifecycle state.

## 2. Authoritative current Parsian structural evidence

The current structural evidence chain is tied to:

- Workbook: `excel/parsian_periodic.xlsx`
- SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- Worksheet: `Recovered_Sheet1`
- Used range: `A1:L411`
- Structural inventory: 17 table nodes, 15 subtable partitions, 94 non-empty header anchors, 60 exact extraction spans, and 459 owned extraction cells.
- Machine-readable structural candidate: `database/reports/parsian_bank_periodic_template_definition_candidate.json`
- Primary current-source evidence: DB-ING-005, DB-ING-006 and DB-ING-007; semantic/temporal evidence: DB-ING-009 through DB-ING-013.

The existing Markdown reports are the primary review artifacts. The XLSX is retained as the fingerprinted source and is not to be re-audited from scratch absent a specific contradiction or a new source revision.

### Provenance boundary

The older `parsian_periodic_report_1.md`, `parsian_periodic_report_2.md`, `parsian_periodic_report_3.md`, annotation draft and structural review are historical audit evidence. Reports 2/3 identify an earlier workbook package hash (`69186f...`); the annotation draft records an intermediate corrected package hash (`95f94e...`). Those are not the current `552667...` package fingerprint. Do not silently attribute every historical OOXML/color/border finding to the current package. Current exact extraction and structural candidate claims must be grounded in DB-ING-005/006/007 and their current-hash-linked JSON artifacts. Historical reports remain useful for explaining prior review decisions and known exclusions.

The three Parsian report files are successive audits/reviews of the same sample workbook, not three independent reporting-period workbooks. They do not satisfy independent-period acceptance.

## 3. Unit policy and exceptions

For BANK periodic reports:

- Monetary amount and balance facts use `million_Rial`.
- This includes foreign-currency-denominated balances when the source reports their value under the workbook's Rial monetary convention; preserve denomination/currency as a separate semantic attribute where evidenced.
- Non-monetary measures retain their actual unit and must not be coerced to million Rial. Existing source examples include EPS in Rial/share, percentage/rate fields, ratios, ownership percentages, capital-adequacy measures and counts/quantities.
- A source unit note and row/field semantics remain authoritative for classifying a particular value as amount, rate, ratio, per-share amount, quantity or other measure.
- The owner decision resolves the BANK monetary scale convention; it does not turn every numeric cell into an amount or approve a canonical Metric.

## 4. Input-family boundary

The shared-template decision applies to `BANK / PERIODIC_FINANCIAL` (interim and annual periodic financial statements). It does not merge that family with one-month bank activity reports. The six-category taxonomy for monthly activity remains a separate standard and must not be applied to 3/6/9/12-month periodic statements.

## 5. Effect on open Tasks and implementation

### Task 007 — DB-DES-002

Resolved by this owner input:
- BANK monetary unit/scale convention: million Rial.
- Shared periodic BANK structural scope: one common reference template rather than a separate template per bank.

Still open:
- Final canonical Metric identities and stable IDs.
- Dimension definitions and controlled values, including economic meaning and aggregation behavior.
- Versioned, scoped SemanticMappingRule/Approval records and complete row/column mappings.
- Reconciliation rules preventing summary/detail, repeated profit, subtotal and component double counting.

The 17 Standard Headers remain structural table identities, not 17 Metrics. The current 459-cell candidate still assigns zero canonical Metric IDs.

### Task 023 — DB-STD-003

Resolved by this owner input:
- One shared BANK periodic standard is intended across banks.
- Million Rial is the monetary reporting unit.

Still open:
- Independent 3-, 9- and 12-month source workbooks or equivalent independently authenticated examples where required by the formal acceptance criteria.
- A later-period workbook accepted end-to-end through the actual Adapter and canonical Writer.
- Any outstanding source-specific restatement bridge, supplementary/multi-level, comprehensive-income defect and institution-identity evidence.
- Final semantic mapping/approval. The three historical Parsian audit reports are not independent samples.

### Task 022 — DB-STD-002

No change is made to the monthly bank activity standard by this decision record. Its economic classification rules and unresolved monthly-specific approvals must be assessed against monthly-activity evidence, not inferred from the periodic Parsian template.

### Tasks 016 and 033 — DB-ING-003 / DB-ING-006

The owner decision establishes the intended shared BANK periodic scope, but it does not itself:
- create or approve a persistent Catalog TemplateVersion;
- create a Catalog Approval;
- convert the 459-cell candidate into executable semantic mappings;
- establish a later-period Adapter→Admission→Writer readback;
- authorize any operational database or migration action.

The current candidate remains `CANDIDATE_ONLY_NOT_APPROVED`. Tasks 016 and 033 remain PARTIAL at the existing formally recorded 4/7 and 6/8 criteria respectively.

## 6. Locked semantic matrix and no-bypass rule

The DB-ING-010 machine-readable 459-cell matrix remains the existing candidate snapshot. DB-ING-011 records a subsequent read-only review of the remaining cells and identifies the D211 misclassification; DB-ING-012 adds a period crosswalk. The report states that an automatic approval review blocked overwriting the candidate JSON. Therefore:

- Do not overwrite or replace the locked matrix through an alternate file, renamed artifact, or bypass.
- Do not report the DB-ING-011 review classifications as persisted in the matrix.
- D211 remains a known candidate-matrix defect until a policy-compliant update route is available.
- No canonical Metric IDs, Dimension approvals, or executable mappings are fabricated by this owner-decision record.

This is an explicit preservation of the approval boundary, not a technical claim that the semantic review is complete.

## 7. Next engineering actions

1. Reconcile all current-hash-linked Markdown/JSON artifacts against the shared-template and million-Rial decisions without rewriting the locked semantic matrix.
2. Inspect and document the existing Template Catalog, matcher, period assignment, Admission and Writer contracts against the shared BANK scope; reuse implemented behavior rather than duplicating it.
3. Build a deterministic, evidence-linked semantic gap register that separates: (a) already evidenced measure/unit/row/temporal facts, (b) canonical Metric/Dimension identity requiring approval, and (c) genuinely missing source evidence.
4. Implement only technical behavior that is fully determined by the approved contracts. Do not invent financial identities or period values.
5. Keep independent-workbook acceptance and persistent owner approval as explicit exit gates. Obtain owner-run test results for any changed code; no tests are claimed by this record.

## 8. Non-actions

No workbook was modified. No candidate JSON was overwritten. No Metric/Dimension catalog or approval was created. No ORM, schema, migration, operational database, ingestion or application runtime was changed or executed. No tests were run as part of this reconciliation.


## 9. Current source-code audit — shared BANK scope

The owner-confirmed shared-template policy is already represented by the current implementation; a parallel catalog or per-bank template path is not needed.

- `src/models/template_catalog.py` permits an industry-scoped template root with `scope_type='INDUSTRY'`, `industry_code='BANK'`, and a controlled report type; company-scoped legacy rows remain a distinct compatibility scope.
- `src/ingestion/excel/template_repository.py` resolves the incoming company's industry, then selects the industry-scoped BANK root. `create_draft()` creates/reuses an industry root with `company_id=None`; it does not create one root per bank.
- `src/ingestion/excel/template_catalog.py`'s in-memory resolver receives the requesting company identity, but the persistent repository materializes the same industry-owned template version for each eligible BANK company.
- `src/ingestion/canonical_writer.py` independently validates that the approved template root is industry-scoped and BANK-compatible while preserving the actual company identity on the report/facts.
- `src/tests/test_template_catalog_repository.py::test_all_bank_companies_resolve_the_same_industry_template_version` directly exercises two BANK company identities resolving to the same industry-owned version.
- Existing owner-run evidence recorded in DB-ING-003 §“Owner-run BANK shared-template regression acceptance” reports 21 repository tests, 27 adapter/matcher/integration tests and 46 catalog/input/DTO tests passing (94 focused tests total; all included in the separately reported 2,287-test full suite). This is historical owner evidence, not a test run performed for this reconciliation.

**Audit result:** the code architecture already matches the shared BANK scope decision. No code change is justified merely to make the template common across banks. The remaining production gate is to register and approve the exact current-hash-linked Parsian definition in the persistent Catalog under the BANK industry scope, then prove a genuinely independent workbook through Adapter → Admission → Writer and readback. The candidate JSON is not an approval record.



---

### Absorbed: W2_W5_CONSOLIDATED_OWNER_INPUT_PACKAGE.md

# W2 + W5 — Consolidated owner input package

**Date:** 2026-12-17  
**Waves:** W2 (Tasks 001, 003, 027) and W5 (Tasks 007, 022, 023)  
**Status:** Evidence/decision request only. W2 and W5 remain OPEN; all member Tasks remain PARTIAL.

## Purpose

This package consolidates the remaining owner-only inputs for the coordinated W2/W5 workstream. It avoids repeating already supplied decisions and regression results. Responses and artifacts may be supplied incrementally; incomplete evidence does not imply acceptance.

## Decisions already recorded — do not re-answer

- Company V1 fixed identity fields are company_id, company_name, ticker and industry_id; codal_symbol and fiscal_year_end are retained V1 extras. national_id, status, is_active and created_at are outside the target V1 field set. No physical removal is authorized without consumer/data inventory and a separate migration plan.
- Industry V1 has the seven approved codes BANK, INVESTMENT, PETROCHEMICAL, METALS, CEMENT, FOOD and PHARMACEUTICAL. Industry has no active/status field; seed definitions must be versioned, idempotent and immutable once used.
- Company ticker is globally unique. Migration 9 already creates uq_company_ticker and the partial uq_company_codal_symbol index with duplicate preflight. ORM metadata parity has now been corrected in src/models/entity.py; its new assertion is pending owner test verification.
- BANK periodic/interim statements at 3/6/9/12 months share one structural standard, using the current-hash-linked Parsian workbook as reference. Monetary values are standardized to million Rial; non-monetary units retain their actual units.
- Monthly BANK activity reports remain a separate report family with their approved six-category taxonomy.
- No canonical Metric/Dimension identity, semantic mapping, TemplateVersion approval or ingestion authorization is inferred from candidate material.

## A. Task 003 — Company/Industry catalog and legacy-field evidence

Provide a sanitized, read-only snapshot; do not upload operational database files or sensitive rows.

1. Confirm the seven catalog code/name pairs and the actual count of Industry rows by code, including any unrecognized code.
2. Provide counts only for Company rows with blank/NULL ticker and, if available, duplicate ticker values. Also provide whether the expected unique indexes uq_company_ticker and uq_company_codal_symbol exist on the inspected target.
3. For the legacy fields national_id, status, is_active and created_at, provide row-population counts and identify known readers/writers or API/DTO consumers. For industries.parent_industry_id, provide populated-row count and known consumers.
4. Identify whether the seed script is used only for development/bootstrap or also in deployed environments, and whether any existing catalog name/code drift has been observed.

No row-level personal/company-sensitive values are requested. The installed-schema inventory already supplied under W4 must not be repeated unless the application target scope changes.

**Read-only collection helper now available:** after syncing `master`, run this from the same PowerShell working directory used to launch the application:
```powershell
.\\.venv\\Scripts\\python.exe src\\scripts\\inspect_company_industry_state.py
```
It opens the already-existing configured SQLite file with `mode=ro` and `PRAGMA query_only=ON`, then prints only the approved Industry catalog names and aggregate counts: rows by code/name, unexpected codes, blank/null ticker rows, duplicate ticker/CODAL-symbol groups, legacy-field non-NULL counts, hierarchy population and the two expected index definitions. It does not print company names, ticker values, national IDs or row-level data, and it does not create an output file. Paste the terminal JSON output; separately confirm whether the seed script is used only for development/bootstrap or also in deployed environments. The helper's regression tests have been added but still require owner execution.

## B. Task 027 — Representative Excel/CSV ingestion evidence

Provide one sanitized representative BANK source for the actual supported ingestion path (monthly or periodic), with:

- source identity and revision identity;
- SHA-256 of the exact sanitized file;
- publication datetime and report family;
- expected fiscal/temporal period group(s);
- workbook and worksheet names plus redacted header/row-label geometry;
- the owner-run ingestion result or failure output from the supported entrypoint, including the resulting audit/run identity and high-level admission/readback outcome.

The file may use pseudonymous issuer identity and redacted financial values, but must preserve workbook structure, headers, merged cells, row/column positions, formulas/types and period layout relevant to extraction. The Parsian reference-template workbook is not, by itself, evidence of a real report-ingestion run.

## C. Task 007 — Canonical Metric/Dimension approval

For each candidate to be promoted, provide an explicit approve/reject decision for:

- stable Metric identity/code and display name;
- Dimension identity and allowed values;
- unit and scale (including monetary vs per-share, percentage, ratio and count);
- sign convention and economic nature;
- applicable BANK report family, statement/category and temporal scope;
- version/effective-date policy and reusable reconciliation identity.

Candidate labels and proposed mappings are not canonical IDs. No IDs or executable mappings will be generated from implicit approval.

## D. Task 022 — Monthly BANK semantic decisions

Resolve these cases explicitly, or mark each unresolved (which keeps the affected mapping non-executable):

1. A28/A29: economic nature and whether either is a subtotal, flow, stock or memorandum item.
2. Financial expense: operating vs non-operating classification and any bank-specific treatment.
3. Profit/loss: natural sign convention and whether the same Metric supports dual positive/negative economic meaning.
4. FX: distinguish realized/unrealized FX income from net open position and rate-date/measurement basis.
5. Net movement vs gross activity: confirm which source lines are net changes and which are gross flows/turnover.
6. Source-specific adjustments: identify whether each adjustment is a separate Metric, a Dimension/qualifier, or excluded from canonical mapping.

The existing six-category taxonomy remains unchanged unless an explicit new decision is recorded.

## E. Task 023 — Periodic BANK source and coverage evidence

Provide, where available:

1. Independent authenticated 3-month and 9-month periodic workbooks; 12-month evidence where needed to establish annual coverage. Include exact file SHA-256, issuer identity, publication datetime, report revision/restatement state and redacted worksheet geometry.
2. A corrected Parsian source revision only if the current reference file is superseded or its worksheet geometry is wrong; include the new hash and a concise change description.
3. Restatement Bridge evidence linking initial and amended/restated statements without exposing sensitive row values.
4. An explicit scope decision for supplementary statements and multi-level/nested subtables.
5. A reproducible example of the Comprehensive Income extraction/output defect, with sheet/cell coordinates and expected vs actual structural result.
6. Authenticated Postbank issuer identity/source evidence before any issuer-specific mapping is approved.

The D211 correction and nine temporal resolutions remain report-only until the approved candidate-update route is explicitly authorized. Do not edit the locked machine-readable candidate JSON or bypass its approval gate.

## F. Acceptance-baseline authority (optional governance input)

The current Task records for 001/003/007/022/023 do not provide a complete numbered acceptance denominator. If a formal percentage is required, provide the authoritative numbered AC source or approve a narrowly scoped clarification for the relevant Task. Until then, keep Task/Wave acceptance NOT BASELINED rather than inventing a denominator.

## Verification and safety boundary

- Existing owner-run evidence remains historical evidence for the exact modules/revisions recorded in the W2/W3/W4 reports. Do not rerun overlapping W5 modules solely to create a duplicate W5 total.
- The newly added Company symbol metadata parity assertion is in src/tests/test_stage1_database_architecture.py, already part of W2 Part 1. Owner verification is pending after Sync. The coordinated W2 regression partitions should be run once after the current source batch is ready; no isolated preliminary run is requested.
- No operational database access, backup/restore, migration, SQL/data mutation, workbook mutation or candidate JSON update is authorized by this package.



---

### Absorbed: postbank_periodic_report_1.md

# Postbank Quarterly Workbook Inspection — DB-STD-003

> **Source/title discrepancy:** The required title says Parsian, while the inspected file is `postbank_periodic.xlsx`; workbook title and subject metadata are blank. The title is retained as required. Findings describe this Postbank-named file; issuer identity needs confirmation.

## 1. Executive summary

The workbook contains one worksheet with primary financial statements and three pages of management interpretive disclosures. Income, comprehensive income and cash-flow statements compare current period ending at the date in B10/B60/B176 with restated prior-year comparable period and restated prior full year (headers C10:D10, C60:D60, C176:D176). Supplemental headers explicitly identify current nine-month values (C302, D313, C336). The best-supported interpretation is current nine-month YTD, prior-year nine-month YTD, and prior full year. No actual standalone-quarter value column is identified. The balance sheet presents point-in-time balances at the dates in B79:D79. Supplementary tables mix balances, flows, forecasts, rates, counts, ratios and narrative.

## 2. Workbook inventory

| File/format | Worksheet order and state | Used range | Structure |
|---|---|---|---|
| `postbank_periodic.xlsx` / XLSX | 1. `Recovered_Sheet1` — visible | `A1:L416` (416 x 12) | 158 merged ranges; no formulas, named ranges, hidden rows/columns, charts or images; no freeze panes. |

Workbook title and subject are blank; creator is Papa; created/modified properties are 2026-11-12. The sheet contains one report package. The recovered sheet name suggests a recovery/export, but completeness cannot be established from this file alone. The 158 merged ranges chiefly affect layout; they are not individually listed.

## 3. Report identity and period evidence

| Topic | Evidence and conclusion |
|---|---|
| Issuer/ticker | Filename says Postbank. Investee names at A361 and A363 refer to Postbank-related entities, but do not prove reporting-issuer identity. No verified issuer/ticker appears in metadata. Confirm against filing cover/exchange record. |
| Report type | Quarterly Financial Report sample per task; content is an interim nine-month package with management forecasts. No explicit report-type field found. |
| Current reporting date | Persian/Jalali date is preserved in B10, B60, B79 and B176. |
| Current flow duration | Nine months is explicit in C302, D313 and C336; core flow headers omit duration. Aligned supplemental labels support nine-month YTD, but no standalone-quarter figures are shown. |
| Flow comparatives | C10:D10, C60:D60 and C176:D176 label restated prior comparative and prior full-year periods. Supplemental evidence identifies the prior comparable as nine months. |
| Balance comparatives | C79:D79 show restated prior year-end and prior-year opening dates; both are point-in-time values. |
| Fiscal basis | Equity rows A131 and A151 show opening and closing dates for the represented year. This supports the source's year-start/year-end labels only; do not convert to Gregorian or generalize. |
| Restatement | Restated wording occurs in comparative headers and equity rows A134/A151. Reasons and adjustment bridges are absent. |

## 4. Financial statement and major-table inventory

| Worksheet range | Table | Structure, data and temporal/unit evidence |
|---|---|---|
| A3:E48, title A8 | Income statement | Row labels A; B:D values; E change percentage; data rows 12-42; explanation headings 44, 46, 48. Million rials at A9; current nine-month package, prior nine months, prior full year; statuses row 11. Net income row 34; EPS in rial/share row 41; capital row 42. |
| A53:E68, title A58 | Comprehensive income | Components rows 62-67; total row 68; same periods/status pattern; million rials at A59. Net income row 62 ties to income statement row 34; annual comprehensive total differs due to OCI. |
| A72:E119, title A77 | Statement of financial position | Assets/liabilities/equity rows 81-119; point-in-time dates B:D; million rials at A78; status row 80. Assets total row 94; equity row 107; liabilities subtotals 116/118; balancing total 119. |
| A123:L165, title A128 | Changes in equity | Components B:K and total L; rows 131-165; million rials at A129. Opening, restated opening, movements, prior close and current-period close; column headers row 130. |
| A169:E225, title A174 | Cash flows | Rows 178-213; values B:D, change E; explanatory headings 221/223/225; million rials at A175. Same flow-period/status pattern. Opening/change/FX/closing cash rows 209-212; 'year' wording is imprecise for nine-month columns. |
| A230:K285 | Management disclosures, page 1 | Summary/limitation (A230/A235); loan balances/reserves (A236:A254); rate/policy estimates (A255:A262); deposits (A264:A276); off-balance items (A277:A283); material-change note (A284:A285). Monetary tables specify million rials; balances and forward-looking narrative coexist. |
| A289:F341 | Management disclosures, page 2 | Summary/limitation (A289/A294); employee/branch counts (A295:A299); fee/capital adequacy (A300:A308); strategy (A309:A310); lending/deposit income and rates (A311:A333); investment profit/loss (A334:A341). Mixed annual, nine-month, forecast, ratio and count fields. |
| A345:L416 | Management disclosures, page 3 | Summary/limitation (A345/A350); investees (A351:A363); operating income/expenses (A364:A377); net other income/expenses (A378:A388); admin expenses (A389:A397); finance costs (A398:A407); dividend plan (A408:A410); other plans (A411:A413); explanations (A414:A416). Mixed monetary, percentage, date, narrative and forecast fields. |

Key relationships: net income B34:D34 repeats in comprehensive-income row 62; assets total row 94 equals liabilities/equity row 119; ending equity L165 ties to balance-sheet B107. Current cash reconciles: B210 (opening 39,678,831) + B209 (change 12,262,969) + B211 (FX 0) = B212 (closing 51,941,800), which ties to balance-sheet cash. Cash labels say beginning/end of year even in nine-month columns.

## 5. Complete source Header/text inventory

The source has many multi-level headers, labels and narrative cells. This appendix indexes every nonempty textual cell (486 total) with exact worksheet address and original text, grouped by row. It includes row/column headers, subheaders, units, titles, footnotes and narrative; numeric-only cells are not headers. Role follows section 4 context. Persian wording, spelling and digits are copied directly from the workbook. Merged blank cells are omitted.


**`Recovered_Sheet1`, row 3:**
- `A3` — صورت سود و زیان

**`Recovered_Sheet1`, row 8:**
- `A8` — صورت سود و زیان

**`Recovered_Sheet1`, row 9:**
- `A9` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 10:**
- `A10` — شرح
- `B10` — دوره منتهي به ۱۴۰۱/۰۹/۳۰
- `C10` — تجدید ارائه شده ۱۴۰۰/۰۹/۳۰
- `D10` — تجدید ارائه شده ۱۴۰۰/۱۲/۲۹
- `E10` — درصد تغییرات

**`Recovered_Sheet1`, row 11:**
- `B11` — حسابرسی نشده
- `C11` — حسابرسی نشده
- `D11` — حسابرسی شده

**`Recovered_Sheet1`, row 12:**
- `A12` — عملیات در حال تداوم: 

**`Recovered_Sheet1`, row 13:**
- `A13` — درآمد تسهيلات اعطايي و سپرده گذاری و اوراق بدهی 

**`Recovered_Sheet1`, row 14:**
- `A14` — هزينه سود سپرده‌ها 

**`Recovered_Sheet1`, row 15:**
- `A15` — خالص درآمد تسهیلات و سپرده گذاری 

**`Recovered_Sheet1`, row 16:**
- `A16` — درآمد کارمزد 

**`Recovered_Sheet1`, row 17:**
- `A17` — هزينه کارمزد 

**`Recovered_Sheet1`, row 18:**
- `A18` — خالص درآمد کارمزد 

**`Recovered_Sheet1`, row 19:**
- `A19` — خالص سود (زیان) سرمایه گذاری‌ها 

**`Recovered_Sheet1`, row 20:**
- `A20` — خالص سود (زيان) مبادلات و معاملات ارزي 

**`Recovered_Sheet1`, row 21:**
- `A21` — ساير درآمدها و هزینه های عملياتي 

**`Recovered_Sheet1`, row 22:**
- `A22` — جمع درآمدهاي عملياتي 

**`Recovered_Sheet1`, row 23:**
- `A23` — خالص ساير درآمدها و هزینه‌ها 

**`Recovered_Sheet1`, row 24:**
- `A24` — هزينه‌هاي اداري و عمومي 

**`Recovered_Sheet1`, row 25:**
- `A25` — هزينه مطالبات مشکوک الوصول 

**`Recovered_Sheet1`, row 26:**
- `A26` — هزينه‌هاي مالي 

**`Recovered_Sheet1`, row 27:**
- `A27` — هزينه استهلاک 

**`Recovered_Sheet1`, row 28:**
- `A28` — سود(زیان) عملیات در حال تداوم قبل از مالیات 

**`Recovered_Sheet1`, row 29:**
- `A29` — ماليات بر درآمد سال جاری 

**`Recovered_Sheet1`, row 30:**
- `A30` — ماليات بر درآمد سال های قبل 

**`Recovered_Sheet1`, row 31:**
- `A31` — سود (زيان) خالص عملیات در حال تداوم 

**`Recovered_Sheet1`, row 32:**
- `A32` — عملیات متوقف شده: 

**`Recovered_Sheet1`, row 33:**
- `A33` — سود(زیان) خالص عملیات متوقف شده 

**`Recovered_Sheet1`, row 34:**
- `A34` — سود(زیان) خالص 

**`Recovered_Sheet1`, row 35:**
- `A35` — سود (زیان)پایه هر سهم (ريال) 

**`Recovered_Sheet1`, row 36:**
- `A36` — عملياتي (ريال) 

**`Recovered_Sheet1`, row 37:**
- `A37` — غيرعملياتي(ريال) 

**`Recovered_Sheet1`, row 38:**
- `A38` — ناشی از عملیات در حال تداوم(ریال) 

**`Recovered_Sheet1`, row 39:**
- `A39` — ناشي از عمليات متوقف شده(ريال) 

**`Recovered_Sheet1`, row 40:**
- `A40` — سود(زیان) پایه هر سهم (ریال) 

**`Recovered_Sheet1`, row 41:**
- `A41` — سود (زیان) خالص هر سهم– ریال 

**`Recovered_Sheet1`, row 42:**
- `A42` — سرمایه 

**`Recovered_Sheet1`, row 44:**
- `A44` — دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۱/۰۹/۳۰ 

**`Recovered_Sheet1`, row 46:**
- `A46` — دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۰/۰۹/۳۰ 

**`Recovered_Sheet1`, row 48:**
- `A48` — دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 53:**
- `A53` — صورت سود و زیان جامع

**`Recovered_Sheet1`, row 58:**
- `A58` — صورت سود و زیان جامع

**`Recovered_Sheet1`, row 59:**
- `A59` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 60:**
- `A60` — شرح
- `B60` — دوره منتهي به ۱۴۰۱/۰۹/۳۰
- `C60` — تجدید ارائه شده ۱۴۰۰/۰۹/۳۰
- `D60` — تجدید ارائه شده ۱۴۰۰/۱۲/۲۹
- `E60` — درصد تغییر

**`Recovered_Sheet1`, row 61:**
- `B61` — حسابرسی نشده
- `C61` — حسابرسی نشده
- `D61` — حسابرسی شده

**`Recovered_Sheet1`, row 62:**
- `A62` — سود(زیان) خالص 

**`Recovered_Sheet1`, row 63:**
- `A63` — سایر اقلام سود و زیان جامع: 

**`Recovered_Sheet1`, row 64:**
- `A64` — مازاد تجديد ارزيابي دارايي‌ها 

**`Recovered_Sheet1`, row 65:**
- `A65` — تفاوت تسعیر ارز عملیات خارجی 

**`Recovered_Sheet1`, row 66:**
- `A66` — مالیات مربوط به سایر اقلام سود و زیان جامع 

**`Recovered_Sheet1`, row 67:**
- `A67` — سایر اقلام سود و زیان جامع سال پس از کسر مالیات 

**`Recovered_Sheet1`, row 68:**
- `A68` — سود(زيان) جامع سال 

**`Recovered_Sheet1`, row 72:**
- `A72` — صورت وضعیت مالی

**`Recovered_Sheet1`, row 77:**
- `A77` — صورت وضعیت مالی

**`Recovered_Sheet1`, row 78:**
- `A78` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 79:**
- `A79` — شرح
- `B79` — دوره منتهي به ۱۴۰۱/۰۹/۳۰
- `C79` — تجدید ارائه شده ۱۴۰۰/۱۲/۲۹
- `D79` — تجدید ارائه شده ۱۴۰۰/۰۱/۰۱
- `E79` — درصد تغییرات

**`Recovered_Sheet1`, row 80:**
- `B80` — حسابرسی نشده
- `C80` — حسابرسی شده
- `D80` — حسابرسی نشده

**`Recovered_Sheet1`, row 81:**
- `A81` — دارایی ها 

**`Recovered_Sheet1`, row 82:**
- `A82` — موجودي نقد 

**`Recovered_Sheet1`, row 83:**
- `A83` — مطالبات از بانک ها و ساير موسسات اعتباري 

**`Recovered_Sheet1`, row 84:**
- `A84` — مطالبات از دولت 

**`Recovered_Sheet1`, row 85:**
- `A85` — تسهيلات اعطايي و مطالبات از اشخاص دولتي 

**`Recovered_Sheet1`, row 86:**
- `A86` — تسهيلات اعطايي و مطالبات از اشخاص غير دولتي 

**`Recovered_Sheet1`, row 87:**
- `A87` — سرمایه‌گذاری در سهام و ساير اوراق بهادار 

**`Recovered_Sheet1`, row 88:**
- `A88` — مطالبات از شرکت‌های فرعی و وابسته 

**`Recovered_Sheet1`, row 89:**
- `A89` — ساير حسابهاي دريافتني 

**`Recovered_Sheet1`, row 90:**
- `A90` — دارایی‌هاي ثابت مشهود 

**`Recovered_Sheet1`, row 91:**
- `A91` — دارایی‌هاي نا مشهود 

**`Recovered_Sheet1`, row 92:**
- `A92` — سپرده قانونی 

**`Recovered_Sheet1`, row 93:**
- `A93` — ساير دارایی‌ها 

**`Recovered_Sheet1`, row 94:**
- `A94` — جمع دارایی‌ها 

**`Recovered_Sheet1`, row 95:**
- `A95` — حقوق مالکانه و بدهی‌ها 
- `B95` — دوره منتهی به ۱۴۰۱/۰۹/۳۰ 
- `C95` — تجدید ارائه شده ۱۴۰۰/۱۲/۲۹ 
- `D95` — تجدید ارائه شده۱۴۰۰/۰۱/۰۱ 
- `E95` — درصد تغییرات 

**`Recovered_Sheet1`, row 96:**
- `A96` — حقوق مالکانه 

**`Recovered_Sheet1`, row 97:**
- `A97` — سرمايه 

**`Recovered_Sheet1`, row 98:**
- `A98` — افزايش سرمايه در جريان 

**`Recovered_Sheet1`, row 99:**
- `A99` — صرف سهام 

**`Recovered_Sheet1`, row 100:**
- `A100` — اندوخته صرف سهام 

**`Recovered_Sheet1`, row 101:**
- `A101` — اندوخته قانوني 

**`Recovered_Sheet1`, row 102:**
- `A102` — ساير اندوخته‌ها 

**`Recovered_Sheet1`, row 103:**
- `A103` — مازاد تجديد ارزيابي دارايي‌ها 

**`Recovered_Sheet1`, row 104:**
- `A104` — تفاوت تسعیر ارز 

**`Recovered_Sheet1`, row 105:**
- `A105` — سود (زيان) انباشته 

**`Recovered_Sheet1`, row 106:**
- `A106` — سهام خزانه 

**`Recovered_Sheet1`, row 107:**
- `A107` — جمع حقوق مالکانه 

**`Recovered_Sheet1`, row 108:**
- `A108` — بدهی‌ها 

**`Recovered_Sheet1`, row 109:**
- `A109` — بدهي به بانكها و ساير موسسات اعتباري 

**`Recovered_Sheet1`, row 110:**
- `A110` — سپرده‌هاي مشتریان 

**`Recovered_Sheet1`, row 111:**
- `A111` — سود سهام پرداختني 

**`Recovered_Sheet1`, row 112:**
- `A112` — اوراق بدهی 

**`Recovered_Sheet1`, row 113:**
- `A113` — ذخيره ماليات عملکرد 

**`Recovered_Sheet1`, row 114:**
- `A114` — ذخاير و ساير بدهی‌ها 

**`Recovered_Sheet1`, row 115:**
- `A115` — ذخيره مزاياي پايان خدمت و تعهدات بازنشستگی کارکنان 

**`Recovered_Sheet1`, row 116:**
- `A116` — جمع بدهی های قبل از حقوق صاحبان سپرده های سرمایه گذاری 

**`Recovered_Sheet1`, row 117:**
- `A117` — حقوق صاحبان سپرده‌های سرمایه‌گذاری 

**`Recovered_Sheet1`, row 118:**
- `A118` — جمع بدهی‌ها 

**`Recovered_Sheet1`, row 119:**
- `A119` — جمع بدهی‌ها و حقوق مالکانه 

**`Recovered_Sheet1`, row 123:**
- `A123` — صورت تغییرات در حقوق مالکانه

**`Recovered_Sheet1`, row 128:**
- `A128` — صورت تغییرات در حقوق مالکانه

**`Recovered_Sheet1`, row 129:**
- `A129` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 130:**
- `A130` — شرح
- `B130` — سرمایه
- `C130` — افزایش سرمایه در جریان
- `D130` — صرف سهام
- `E130` — صرف سهام خزانه
- `F130` — اندوخته قانونی
- `G130` — سایر اندوخته‌ها
- `H130` — مازاد تجدید ارزیابی دارایی‌ها
- `I130` — تفاوت تسعیر ارز عملیات خارجی
- `J130` — سود انباشته
- `K130` — سهام خزانه
- `L130` — جمع کل

**`Recovered_Sheet1`, row 131:**
- `A131` — مانده در ۱۴۰۰/۰۱/۰۱ 

**`Recovered_Sheet1`, row 132:**
- `A132` — اصلاح اشتباهات 

**`Recovered_Sheet1`, row 133:**
- `A133` — تغییر در رویه‌های حسابداری 

**`Recovered_Sheet1`, row 134:**
- `A134` — مانده تجدید ارائه شده در ۱۴۰۰/۰۱/۰۱ 

**`Recovered_Sheet1`, row 135:**
- `A135` — تغییرات حقوق مالکانه در سال ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 136:**
- `A136` — سود(زيان) خالص گزارش شده در صورت‌هاي مالي سال ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 137:**
- `A137` — اصلاح اشتباهات 

**`Recovered_Sheet1`, row 138:**
- `A138` — تغییر در رویه‌های حسابداری 

**`Recovered_Sheet1`, row 139:**
- `A139` — سود خالص تجدید ارائه شده سال ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 140:**
- `A140` — سایر اقلام سود و زیان جامع پس از کسر مالیات 

**`Recovered_Sheet1`, row 141:**
- `A141` — سود(زيان) جامع سال ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 142:**
- `A142` — سود سهام مصوب 

**`Recovered_Sheet1`, row 143:**
- `A143` — افزایش سرمایه 

**`Recovered_Sheet1`, row 144:**
- `A144` — افزایش سرمایه در جریان 

**`Recovered_Sheet1`, row 145:**
- `A145` — خرید سهام خزانه 

**`Recovered_Sheet1`, row 146:**
- `A146` — فروش سهام خزانه 

**`Recovered_Sheet1`, row 147:**
- `A147` — سود (زیان) حاصل از فروش سهام خزانه 

**`Recovered_Sheet1`, row 148:**
- `A148` — انتقال از سایر اقلام حقوق مالکانه به سود و زیان انباشته 

**`Recovered_Sheet1`, row 149:**
- `A149` — تخصیص به اندوخته قانونی 

**`Recovered_Sheet1`, row 150:**
- `A150` — تخصیص به سایر اندوخته‌ها 

**`Recovered_Sheet1`, row 151:**
- `A151` — مانده تجدید ارائه شده در ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 152:**
- `A152` — تغییرات حقوق مالکانه در سال ۱۴۰۱/۰۹/۳۰ 

**`Recovered_Sheet1`, row 153:**
- `A153` — سود خالص ۱۴۰۱/۰۹/۳۰ 

**`Recovered_Sheet1`, row 154:**
- `A154` — سایر اقلام سود و زیان جامع پس از کسر مالیات 

**`Recovered_Sheet1`, row 155:**
- `A155` — سود(زيان) جامع در ۱۴۰۱/۰۹/۳۰ 

**`Recovered_Sheet1`, row 156:**
- `A156` — سود(زيان) سهام مصوب 

**`Recovered_Sheet1`, row 157:**
- `A157` — افزایش سرمایه 

**`Recovered_Sheet1`, row 158:**
- `A158` — افزایش سرمایه در جریان 

**`Recovered_Sheet1`, row 159:**
- `A159` — خرید سهام خزانه 

**`Recovered_Sheet1`, row 160:**
- `A160` — فروش سهام خزانه 

**`Recovered_Sheet1`, row 161:**
- `A161` — سود (زیان) حاصل از فروش سهام خزانه 

**`Recovered_Sheet1`, row 162:**
- `A162` — انتقال از سایر اقلام حقوق مالکانه به سود و زیان انباشته 

**`Recovered_Sheet1`, row 163:**
- `A163` — تخصیص به اندوخته قانونی 

**`Recovered_Sheet1`, row 164:**
- `A164` — تخصیص به سایر اندوخته‌ها 

**`Recovered_Sheet1`, row 165:**
- `A165` — مانده در ۱۴۰۱/۰۹/۳۰ 

**`Recovered_Sheet1`, row 169:**
- `A169` — صورت جریان های نقدی

**`Recovered_Sheet1`, row 174:**
- `A174` — صورت جریان های نقدی

**`Recovered_Sheet1`, row 175:**
- `A175` — کلیه مبالغ به میلیون ریال است

**`Recovered_Sheet1`, row 176:**
- `A176` — شرح
- `B176` — دوره منتهي به ۱۴۰۱/۰۹/۳۰
- `C176` — تجدید ارائه شده۱۴۰۰/۰۹/۳۰
- `D176` — تجدید ارائه شده۱۴۰۰/۱۲/۲۹
- `E176` — درصد تغییر

**`Recovered_Sheet1`, row 177:**
- `B177` — حسابرسی نشده
- `C177` — حسابرسی نشده
- `D177` — حسابرسی شده

**`Recovered_Sheet1`, row 178:**
- `A178` — جریان­های نقدی حاصل از فعاليت‌هاي عملياتي: 

**`Recovered_Sheet1`, row 179:**
- `A179` — نقد حاصل از عملیات 

**`Recovered_Sheet1`, row 180:**
- `A180` — پرداخت‌های نقدی بابت مالیات بر درآمد 
- `E180` — -Infinity 

**`Recovered_Sheet1`, row 181:**
- `A181` — جريان ‌خالص ‌ورود‌ (خروج) ‌نقد حاصل از فعاليت‌هاي ‌عملياتي 

**`Recovered_Sheet1`, row 182:**
- `A182` — فعاليت‌هاي سرمایه‌گذاری 

**`Recovered_Sheet1`, row 183:**
- `A183` — وجوه پرداختي بابت تحصیل دارایی‌هاي ثابت مشهود 

**`Recovered_Sheet1`, row 184:**
- `A184` — وجوه دریافتی بابت فروش دارایی‌هاي ثابت مشهود 

**`Recovered_Sheet1`, row 185:**
- `A185` — وجوه پرداختي بابت تحصیل دارایی‌هاي نامشهود 
- `E185` — -Infinity 

**`Recovered_Sheet1`, row 186:**
- `A186` — وجوه دریافتی بابت فروش دارایی‌هاي نامشهود 

**`Recovered_Sheet1`, row 187:**
- `A187` — وجوه پرداختي بابت تحصیل املاک و مستغلات غیر عملیاتی 

**`Recovered_Sheet1`, row 188:**
- `A188` — وجوه دریافتی بابت فروش املاک و مستغلات غیر عملیاتی 

**`Recovered_Sheet1`, row 189:**
- `A189` — جريان خالص ورود (خروج) وجه نقد ناشی از فعاليت‌هاي سرمایه‌گذاری 

**`Recovered_Sheet1`, row 190:**
- `A190` — جريان خالص ورود (خروج) وجه نقد قبل از فعالیت‌های تامین مالی 

**`Recovered_Sheet1`, row 191:**
- `A191` — فعاليت‌هاي تأمين مالي 

**`Recovered_Sheet1`, row 192:**
- `A192` — دریافت‌های نقدی حاصل از افزايش سرمايه 

**`Recovered_Sheet1`, row 193:**
- `A193` — دریافت‌های نقدی حاصل از صرف سهام 

**`Recovered_Sheet1`, row 194:**
- `A194` — دریافت‌های نقدی حاصل از فروش سهام خزانه 

**`Recovered_Sheet1`, row 195:**
- `A195` — پرداخت‌های نقدی برای خرید سهام خزانه 

**`Recovered_Sheet1`, row 196:**
- `A196` — دریافت‌های نقدی حاصل از تسهيلات 

**`Recovered_Sheet1`, row 197:**
- `A197` — پرداخت‌های نقدی بابت اصل تسهيلات 

**`Recovered_Sheet1`, row 198:**
- `A198` — پرداخت‌های نقدی بابت سود تسهيلات 

**`Recovered_Sheet1`, row 199:**
- `A199` — دریافت‌های نقدی حاصل از انتشار اوراق مشارکت 

**`Recovered_Sheet1`, row 200:**
- `A200` — پرداخت‌های نقدی بابت اصل اوراق مشارکت 

**`Recovered_Sheet1`, row 201:**
- `A201` — پرداخت‌های نقدی بابت سود اوراق مشارکت 

**`Recovered_Sheet1`, row 202:**
- `A202` — دریافت‌های نقدی حاصل از انتشار اوراق خرید دین 

**`Recovered_Sheet1`, row 203:**
- `A203` — پرداخت‌های نقدی بابت اصل اوراق خرید دین 

**`Recovered_Sheet1`, row 204:**
- `A204` — پرداخت‌های نقدی بابت سود اوراق خرید دین 

**`Recovered_Sheet1`, row 205:**
- `A205` — پرداخت‌های نقدی بابت اصل اقساط اجاره سرمایه‌ای 

**`Recovered_Sheet1`, row 206:**
- `A206` — پرداخت‌های نقدی بابت سود اجاره سرمایه‌ای 

**`Recovered_Sheet1`, row 207:**
- `A207` — پرداخت‌های نقدی بابت سود سهام 

**`Recovered_Sheet1`, row 208:**
- `A208` — جريان خالص ورود (خروج) نقد حاصل از فعاليت‌هاي تامين مالي 

**`Recovered_Sheet1`, row 209:**
- `A209` — خالص افزايش (کاهش) در موجودی نقد 

**`Recovered_Sheet1`, row 210:**
- `A210` — مانده موجودی نقد در ابتدای سال 

**`Recovered_Sheet1`, row 211:**
- `A211` — تاثير تغييرات نرخ ارز 

**`Recovered_Sheet1`, row 212:**
- `A212` — مانده موجودی نقد در پايان سال 

**`Recovered_Sheet1`, row 213:**
- `A213` — معاملات غيرنقدي 

**`Recovered_Sheet1`, row 221:**
- `A221` — دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۱/۰۹/۳۰ 

**`Recovered_Sheet1`, row 223:**
- `A223` — دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۰/۰۹/۳۰ 

**`Recovered_Sheet1`, row 225:**
- `A225` — دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 230:**
- `A230` — خلاصه اطلاعات گزارش تفسیری - صفحه 1

**`Recovered_Sheet1`, row 235:**
- `A235` — اطلاعات این فرم گزیده ای از اطلاعات گزارش تفسیری مدیریت می باشد که هیئت مدیره شرکت مطابق با مفاد دستورالعمل اجرایی افشای اطلاعات شرکتهای ثبت شده نزد سازمان موظف به ارائه آن در پیوست این اطلاعیه می باشد و این اطلاعات جایگزین گزارش مذکور نیست. 

**`Recovered_Sheet1`, row 236:**
- `A236` — مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول:

**`Recovered_Sheet1`, row 237:**
- `A237` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 238:**
- `A238` — شرح
- `B238` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `C238` — در تاریخ ۱۴۰۱/۰۹/۳۰
- `D238` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `E238` — در تاریخ ۱۴۰۱/۰۹/۳۰
- `F238` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `G238` — در تاریخ ۱۴۰۱/۰۹/۳۰
- `H238` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `I238` — در تاریخ ۱۴۰۱/۰۹/۳۰
- `J238` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `K238` — در تاریخ ۱۴۰۱/۰۹/۳۰

**`Recovered_Sheet1`, row 239:**
- `B239` — جاری
- `D239` — سررسید گذشته
- `F239` — معوق
- `H239` — مشکوک الوصول
- `J239` — جمع

**`Recovered_Sheet1`, row 240:**
- `A240` — تسهیلات اعطایی و مطالبات از اشخاص دولتی 

**`Recovered_Sheet1`, row 241:**
- `A241` — تسهیلات اعطایی و مطالبات از اشخاص غیر دولتی- ریالی 

**`Recovered_Sheet1`, row 242:**
- `A242` — تسهیلات اعطایی و مطالبات از اشخاص غیر دولتی- ارزی 

**`Recovered_Sheet1`, row 243:**
- `A243` — جمع 

**`Recovered_Sheet1`, row 244:**
- `A244` — کسر می شود: 

**`Recovered_Sheet1`, row 245:**
- `A245` — سود سالهای آتی 

**`Recovered_Sheet1`, row 246:**
- `A246` — سایر 

**`Recovered_Sheet1`, row 247:**
- `A247` — مانده تسهیلات پایان دوره 

**`Recovered_Sheet1`, row 248:**
- `A248` — ارزش وثایق دریافتی 

**`Recovered_Sheet1`, row 249:**
- `A249` — مانده مبنای محاسبه ذخیره اختصاصی 

**`Recovered_Sheet1`, row 250:**
- `A250` — ضریب مبنای احتساب ذخیره اختصاصی (درصد) 

**`Recovered_Sheet1`, row 251:**
- `A251` — ذخیره اختصاصی مطالبات مشکوک الوصول 

**`Recovered_Sheet1`, row 252:**
- `A252` — مانده مبنای محاسبه ذخیره عمومی 

**`Recovered_Sheet1`, row 253:**
- `A253` — ذخیره عمومی مطالبات مشکوک الوصول 

**`Recovered_Sheet1`, row 254:**
- `A254` — جمع 

**`Recovered_Sheet1`, row 255:**
- `A255` — برآورد شرکت از تغییرات در نرخ سود تسهیلات اعطایی :

**`Recovered_Sheet1`, row 256:**
- `A256` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `C256` — نرخ سود تسهیلات اعطایی همواره وفق بخشنامه های ابلاغی بانک مرکزی صورت می پذیرد. 

**`Recovered_Sheet1`, row 257:**
- `A257` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `C257` — نرخ سود تسهیلات اعطایی همواره وفق بخشنامه های ابلاغی بانک مرکزی صورت می پذیرد. 

**`Recovered_Sheet1`, row 258:**
- `A258` — برآورد شرکت از تغییرات در مانده تسهیلات :

**`Recovered_Sheet1`, row 259:**
- `A259` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `C259` — سیاست های بانک در تخصیص منابع در چارچوب ایجاد پرتفوی اعتباری بهینه و همسو با سیاست های کلان اقتصادی کشور می باشد که در این راستا تخصیص منابع به بخشهای صنعتی ، تولیدی، کشاورزی ،بازرگانی و خدمات در جهت تامین مالی پروژه ها و سرمایه در گردش متقاضیان تسهیلات صورت می پذیرد. 

**`Recovered_Sheet1`, row 260:**
- `A260` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `C260` — سیاست های بانک در تخصیص منابع در چارچوب ایجاد پرتفوی اعتباری بهینه و همسو با سیاست های کلان اقتصادی کشور می باشد که در این راستا تخصیص منابع به بخشهای صنعتی ، تولیدی، کشاورزی ،بازرگانی و خدمات در جهت تامین مالی پروژه ها و سرمایه در گردش متقاضیان تسهیلات صورت می پذیرد. 

**`Recovered_Sheet1`, row 261:**
- `A261` — برآورد شرکت از تغییرات در مانده ذخایر مطالبات مشکوک الوصول :

**`Recovered_Sheet1`, row 262:**
- `A262` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `C262` — بر اساس سیاست ها و خط مشی های اعتباری تدوین شده و با توجه به اعتبار سنجی انجام شده درخصوص مشتریان اعتباری و همچنین تضامین و وثایق دریافتی از مشتریان کاهش ریسک اعتباری مشتریان و متعاقباً کاهش هزینه مطالبات مشکوک الوصول از سیاست های بانک می باشد. 

**`Recovered_Sheet1`, row 263:**
- `A263` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `C263` — بر اساس سیاست ها و خط مشی های اعتباری تدوین شده و با توجه به اعتبار سنجی انجام شده درخصوص مشتریان اعتباری و همچنین تضامین و وثایق دریافتی از مشتریان کاهش ریسک اعتباری مشتریان و متعاقباً کاهش هزینه مطالبات مشکوک الوصول از سیاست های بانک می باشد. 

**`Recovered_Sheet1`, row 264:**
- `A264` — مانده سپرده های دریافتی از مشتریان :

**`Recovered_Sheet1`, row 265:**
- `A265` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 266:**
- `A266` — شرح
- `B266` — مانده سپرده ها
- `D266` — متوسط نرخ سود مانده سپرده ها
- `F266` — برآورد مدیریت از تغییر در نرخ سود سپرده ها و تغییر در مانده سپرده های دریافتی از مشتریان

**`Recovered_Sheet1`, row 267:**
- `B267` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `C267` — در تاریخ ۱۴۰۱/۰۹/۳۰
- `D267` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `E267` — در تاریخ ۱۴۰۱/۰۹/۳۰

**`Recovered_Sheet1`, row 268:**
- `A268` — سپرده های ریالی: 

**`Recovered_Sheet1`, row 269:**
- `A269` — سپرده های کوتاه مدت 

**`Recovered_Sheet1`, row 270:**
- `A270` — سپرده های کوتاه مدت ویژه 

**`Recovered_Sheet1`, row 271:**
- `A271` — سپرده های بلند مدت 

**`Recovered_Sheet1`, row 272:**
- `A272` — جمع سپرده های هزینه زا 

**`Recovered_Sheet1`, row 273:**
- `A273` — سپرده های غیر هزینه زا 

**`Recovered_Sheet1`, row 274:**
- `A274` — جمع سپرده های ریالی 

**`Recovered_Sheet1`, row 275:**
- `A275` — سپرده های ارزی 

**`Recovered_Sheet1`, row 276:**
- `A276` — جمع سپرده های دریافتی 

**`Recovered_Sheet1`, row 277:**
- `A277` — اقلام زیر خط:

**`Recovered_Sheet1`, row 278:**
- `A278` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 279:**
- `A279` — شرح
- `B279` — ۱۴۰۱/۰۹/۳۰
- `C279` — ۱۴۰۰/۱۲/۲۹
- `D279` — شرح
- `E279` — ۱۴۰۱/۰۹/۳۰
- `F279` — ۱۴۰۰/۱۲/۲۹

**`Recovered_Sheet1`, row 280:**
- `A280` — تعهدات مشتریان بابت اعتبارات اسنادی 
- `D280` — تعهدات بانک بابت اعتبارات اسنادی 

**`Recovered_Sheet1`, row 281:**
- `A281` — تعهدات مشتریان بابت ضمانت نامه های صادره 
- `D281` — تعهدات بانک بابت ضمانت نامه های صادره 

**`Recovered_Sheet1`, row 282:**
- `A282` — ساير تعهدات مشتريان بانک 
- `D282` — سایر تعهدات بانک 

**`Recovered_Sheet1`, row 283:**
- `A283` — وجوه اداره شده و موارد مشابه 
- `D283` — وجوه اداره شده و موارد مشابه 

**`Recovered_Sheet1`, row 284:**
- `A284` — توضیحات در خصوص تغییرات بااهمیت: 

**`Recovered_Sheet1`, row 285:**
- `A285` — «جملات آینده‌نگر نشان‌دهنده انتظارات، باورها یا پیش‌بینی‌های جاری از رویدادها و عملکرد مالی است. این جملات در معرض ریسک‌ها، عدم‌قطعیت‌ها و مفروضات غیرقطعی قرار دارند. بنابراین نتایج واقعی ممکن است متفاوت از نتایج مورد انتظار باشند.» 

**`Recovered_Sheet1`, row 289:**
- `A289` — خلاصه اطلاعات گزارش تفسیری - صفحه 2

**`Recovered_Sheet1`, row 294:**
- `A294` — اطلاعات این فرم گزیده ای از اطلاعات گزارش تفسیری مدیریت می باشد که هیئت مدیره شرکت مطابق با مفاد دستورالعمل اجرایی افشای اطلاعات شرکتهای ثبت شده نزد سازمان موظف به ارائه آن در پیوست این اطلاعیه می باشد و این اطلاعات جایگزین گزارش مذکور نیست. 

**`Recovered_Sheet1`, row 295:**
- `A295` — وضعیت کارکنان:

**`Recovered_Sheet1`, row 296:**
- `A296` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 297:**
- `A297` — شرح
- `B297` — در تاریخ ۱۴۰۰/۱۲/۲۹
- `C297` — در تاریخ ۱۴۰۱/۰۹/۳۰
- `D297` — برآورد در تاریخ ۱۴۰۱/۱۲/۲۹
- `E297` — برآورد در تاریخ ۱۴۰۲/۰۳/۳۱

**`Recovered_Sheet1`, row 298:**
- `A298` — تعداد شعب 

**`Recovered_Sheet1`, row 299:**
- `A299` — تعداد کارکنان 

**`Recovered_Sheet1`, row 300:**
- `A300` — اطلاعات حق الوکاله و کفایت سرمایه

**`Recovered_Sheet1`, row 301:**
- `A301` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 302:**
- `A302` — شرح
- `B302` — سال مالی منتهی به۱۴۰۰/۱۲/۲۹
- `C302` — دوره ۹ ماهه منتهی به ۱۴۰۱/۰۹/۳۰
- `D302` — برآورد تغییر روند در دوره ۳ ماهه منتهی به ۱۴۰۱/۱۲/۲۹
- `F302` — برآورد تغییر روند در دوره ۳ ماهه منتهی به ۱۴۰۲/۰۳/۳۱

**`Recovered_Sheet1`, row 303:**
- `A303` — سهم بانک از درآمدهای مشاع 

**`Recovered_Sheet1`, row 304:**
- `A304` — سهم سپرده گذاران از درآمدهای مشاع 

**`Recovered_Sheet1`, row 305:**
- `A305` — نرخ حق الوکاله اعلام شده 
- `F305` — نرخ حق الوکاله بانک معادل ۳% تصویب و از طریق روزنامه های کثیرالانتشار اعلام گردیده است. 

**`Recovered_Sheet1`, row 306:**
- `A306` — مبلغ حق الوکاله اعمال شده 

**`Recovered_Sheet1`, row 307:**
- `A307` — مابه التفاوت سود قابل پرداخت (مازاد سود پرداختی) به سپرده گذاران 

**`Recovered_Sheet1`, row 308:**
- `A308` — نسبت کفایت سرمایه 

**`Recovered_Sheet1`, row 309:**
- `A309` — اهداف و راهبردهای آتی مدیریت در خصوص فعالیت شرکت:

**`Recovered_Sheet1`, row 310:**
- `A310` — اهداف و راهبردهای آتی مدیریت در خصوص فعالیت شرکت: 
- `B310` — مدیریت و توسعه منابع انسانی،ارتقاء بهره وری، رضایت مشتری،توسعه خدمات خرده بانکداری،توسعه بانکداری الکترونیک،کمک به کاهش مسافرتهای شهری و روستایی و هزینه های مربوط وانضباط مالی و مدیریت نقدینگی 

**`Recovered_Sheet1`, row 311:**
- `A311` — درآمد حاصل از تسهيلات اعطايي و سپرده گذاري

**`Recovered_Sheet1`, row 312:**
- `A312` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 313:**
- `A313` — شرح
- `B313` — سال مالی منتهی به ۱۴۰۰/۱۲/۲۹
- `C313` — متوسط نرخ سود سال مالی منتهی به ۱۴۰۰/۱۲/۲۹ (درصد)
- `D313` — دوره ۹ ماهه منتهی به ۱۴۰۱/۰۹/۳۰
- `E313` — متوسط نرخ سود دوره ۹ ماهه منتهی به ۱۴۰۱/۰۹/۳۰ (درصد)
- `F313` — برآورد تغییر روند در دوره ۳ ماهه منتهی به ۱۴۰۱/۱۲/۲۹
- `H313` — برآورد تغییر روند در دوره ۳ ماهه منتهی به ۱۴۰۲/۰۳/۳۱

**`Recovered_Sheet1`, row 314:**
- `A314` — درآمد تسهیلات اعطایی: 

**`Recovered_Sheet1`, row 315:**
- `A315` — فروش اقساطی 

**`Recovered_Sheet1`, row 316:**
- `A316` — جعاله 

**`Recovered_Sheet1`, row 317:**
- `A317` — اجاره به شرط تملیک 

**`Recovered_Sheet1`, row 318:**
- `A318` — سلف 

**`Recovered_Sheet1`, row 319:**
- `A319` — مضاربه 

**`Recovered_Sheet1`, row 320:**
- `A320` — مشارکت مدنی 

**`Recovered_Sheet1`, row 321:**
- `A321` — خرید دین 

**`Recovered_Sheet1`, row 322:**
- `A322` — بدهکاران بابت اعتبارات اسنادی پرداخت شده 

**`Recovered_Sheet1`, row 323:**
- `A323` — بدهکاران بابت ضمانت نامه های پرداخت شده 

**`Recovered_Sheet1`, row 324:**
- `A324` — تسهیلات ارزی 

**`Recovered_Sheet1`, row 325:**
- `A325` — تسهیلات قرض الحسنه 

**`Recovered_Sheet1`, row 326:**
- `A326` — سایر درآمد تسهیلات اعطایی 

**`Recovered_Sheet1`, row 327:**
- `A327` — جمع درآمد حاصل از تسهیلات اعطایی 

**`Recovered_Sheet1`, row 328:**
- `A328` — جایزه سپرده قانونی 

**`Recovered_Sheet1`, row 329:**
- `A329` — سود حاصل از سپرده گذاری در بانکها 

**`Recovered_Sheet1`, row 330:**
- `A330` — جمع سود حاصل از سپرده گذاری ها 

**`Recovered_Sheet1`, row 331:**
- `A331` — درآمد اوراق بدهی و سایر درآمدهای ناشی از سپرده گذاری 

**`Recovered_Sheet1`, row 332:**
- `A332` — درآمد حاصل ازتسهیلات اعطایی و سپرده‌گذاری‌ها 

**`Recovered_Sheet1`, row 333:**
- `A333` — ارائه توضیحات در خصوص نحوه محاسبه متوسط نرخ سود تسهیلات: 
- `C333` — متوسط نرخ سود تسهیلات بر اساس ضوابط ابلاغی بانک مرکزی جمهوری اسلامی ایران و نرخ ابلاغی شورای پول و اعتبار محاسبه شده است. 

**`Recovered_Sheet1`, row 334:**
- `A334` — خالص سود (زیان) سرمایه گذاری‌ ها

**`Recovered_Sheet1`, row 335:**
- `A335` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 336:**
- `A336` — شرح
- `B336` — سال مالی منتهی به۱۴۰۰/۱۲/۲۹
- `C336` — دوره ۹ ماهه منتهی به ۱۴۰۱/۰۹/۳۰
- `D336` — برآورد تغییر روند در دوره ۳ ماهه منتهی به ۱۴۰۱/۱۲/۲۹
- `F336` — برآورد تغییر روند در دوره ۳ ماهه منتهی به ۱۴۰۲/۰۳/۳۱

**`Recovered_Sheet1`, row 337:**
- `A337` — درآمد حاصل از سرمایه گذاری در سهام 

**`Recovered_Sheet1`, row 338:**
- `A338` — سود(زیان) حاصل از فروش سرمایه گذاری 

**`Recovered_Sheet1`, row 339:**
- `A339` — سود (زیان) تعدیل ذخیره کاهش ارزش سرمایه گذاریها 

**`Recovered_Sheet1`, row 340:**
- `A340` — جمع درآمدهای حاصل از سرمایه گذاری 

**`Recovered_Sheet1`, row 341:**
- `A341` — «جملات آینده‌نگر نشان‌دهنده انتظارات، باورها یا پیش‌بینی‌های جاری از رویدادها و عملکرد مالی است. این جملات در معرض ریسک‌ها، عدم‌قطعیت‌ها و مفروضات غیرقطعی قرار دارند. بنابراین نتایج واقعی ممکن است متفاوت از نتایج مورد انتظار باشند.» 

**`Recovered_Sheet1`, row 345:**
- `A345` — خلاصه اطلاعات گزارش تفسیری - صفحه 3

**`Recovered_Sheet1`, row 350:**
- `A350` — اطلاعات اين فرم گزيده اي از اطلاعات گزارش تفسيري مديريت مي باشد که هيئت مديره شرکت مطابق با مفاد دستورالعمل اجرايي افشاي اطلاعات شرکتهاي ثبت شده نزد سازمان موظف به ارائه آن در پيوست اين اطلاعيه مي باشد و اين اطلاعات جايگزين گزارش مذکور نيست. 

**`Recovered_Sheet1`, row 351:**
- `A351` — وضعیت شرکتهای سرمایه پذیر:

**`Recovered_Sheet1`, row 352:**
- `A352` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 353:**
- `A353` — نام شرکت
- `C353` — سال مالي منتهي به ۱۴۰۰/۱۲/۲۹
- `G353` — دوره ۹ ماهه منتهي به ۱۴۰۱/۰۹/۳۰
- `J353` — تشريح آخرين وضعيت و برنامه هاي آتي شرکت در شرکت سرمايه پذير

**`Recovered_Sheet1`, row 354:**
- `C354` — درصد مالکيت
- `D354` — بهاي تمام شده
- `E354` — سال مالي شرکت سرمايه پذير
- `F354` — درآمد سرمايه گذاري
- `G354` — درصد مالکيت
- `H354` — بهاي تمام شده
- `I354` — درآمد سرمايه گذاري

**`Recovered_Sheet1`, row 355:**
- `A355` — بيمه تجارت نو 
- `E355` — ۱۴۰۰/۱۲/۲۹ 
- `J355` — در راستای اجرای قانون رفع موانع تولید رقابت پذیر و ارتقای مالی کشور فروش سهام مزبور در حال پیگیری می باشد. 

**`Recovered_Sheet1`, row 356:**
- `A356` — شبکه الکترونيکي پرداخت کارت شاپرک 
- `E356` — ۱۴۰۰/۰۹/۳۰ 
- `J356` — تکلیفی می باشد. 

**`Recovered_Sheet1`, row 357:**
- `A357` — ساماندهي مطالبات معوق 
- `E357` — ۱۴۰۰/۱۲/۲۹ 
- `J357` — تکلیفی می باشد. 

**`Recovered_Sheet1`, row 358:**
- `A358` — سامانه هاي کاربردي کلان همگام 
- `E358` — ۱۴۰۰/۰۹/۳۰ 

**`Recovered_Sheet1`, row 359:**
- `A359` — صرافي فراز اعتماد 
- `E359` — ۱۴۰۰/۱۲/۲۹ 

**`Recovered_Sheet1`, row 360:**
- `A360` — بورس اوراق بهادار تهران 
- `E360` — ۱۴۰۰/۱۲/۲۹ 
- `J360` — در راستای اجرای قانون رفع موانع تولید رقابت پذیر و ارتقای نظام مالی کشور فروش سهام مزبور در حال پیگیری می باشد. 

**`Recovered_Sheet1`, row 361:**
- `A361` — اختصاصي بازارگرداني پست بانك ايران 
- `E361` — ۱۴۰۰/۰۸/۳۰ 
- `J361` — بر اساس دستورالعمل پذیرش بانک ملزم به داشتن بازارگردان می باشد. 

**`Recovered_Sheet1`, row 362:**
- `A362` — مديريت بازار متشکل معاملات ارز ايران 
- `E362` — ۱۴۰۰/۱۲/۲۹ 
- `J362` — تکلیفی می باشد. 

**`Recovered_Sheet1`, row 363:**
- `A363` — توسعه پست بانك 
- `E363` — ۱۴۰۰/۰۹/۳۰ 
- `J363` — فروخته شد. 

**`Recovered_Sheet1`, row 364:**
- `A364` — ساير درآمدها و هزینه های عملياتي:

**`Recovered_Sheet1`, row 365:**
- `A365` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 366:**
- `A366` — شرح
- `B366` — ۱۴۰۰/۱۲/۲۹
- `C366` — ۱۴۰۱/۰۹/۳۰

**`Recovered_Sheet1`, row 367:**
- `A367` — ساير درآمدهاي عملياتي: 

**`Recovered_Sheet1`, row 368:**
- `A368` — ساير درآمدهاي عملياتي 

**`Recovered_Sheet1`, row 370:**
- `A370` — جمع ساير درآمدهاي عملياتي 

**`Recovered_Sheet1`, row 371:**
- `A371` — ساير هزينه هاي عملياتي: 

**`Recovered_Sheet1`, row 373:**
- `A373` — جمع ساير هزينه هاي عملياتي 

**`Recovered_Sheet1`, row 374:**
- `A374` — جمع ساير درآمدها و هزينه هاي عملياتي 

**`Recovered_Sheet1`, row 375:**
- `A375` — برآورد شرکت از تغییرات خالص سایر درآمدها (هزینه ها)ی عملیاتی:

**`Recovered_Sheet1`, row 376:**
- `A376` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `C376` — مطابق نه ماهه اول سالجاری برآورد می شود. 

**`Recovered_Sheet1`, row 377:**
- `A377` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `C377` — مطابق رویه سالجاری پیش بینی می شود. 

**`Recovered_Sheet1`, row 378:**
- `A378` — خالص ساير درآمدها و هزینه ها:

**`Recovered_Sheet1`, row 379:**
- `A379` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 380:**
- `A380` — خالص ساير درآمدها و هزينه ها
- `B380` — ۱۴۰۰/۱۲/۲۹
- `C380` — ۱۴۰۱/۰۹/۳۰

**`Recovered_Sheet1`, row 381:**
- `A381` — سود حاصل از فروش داراييهاي ثابت و نامشهود 

**`Recovered_Sheet1`, row 382:**
- `A382` — درآمد حاصل از فروش اموال تمليکي 

**`Recovered_Sheet1`, row 383:**
- `A383` — ساير 

**`Recovered_Sheet1`, row 385:**
- `A385` — جمع خالص ساير درآمدها و هزينه ها 

**`Recovered_Sheet1`, row 386:**
- `A386` — برآورد شرکت از تغییرات خالص ساير درآمدها و هزینه ها :

**`Recovered_Sheet1`, row 387:**
- `A387` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `C387` — مطابق نه ماهه اول سالجاری برآورد می شود. 

**`Recovered_Sheet1`, row 388:**
- `A388` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `C388` — مطابق رویه سالجاری پیش بینی می شود. 

**`Recovered_Sheet1`, row 389:**
- `A389` — هزینه های اداری و عمومی:

**`Recovered_Sheet1`, row 390:**
- `A390` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 391:**
- `A391` — هزينه هاي اداري و عمومي
- `B391` — ۱۴۰۰/۱۲/۲۹
- `C391` — ۱۴۰۱/۰۹/۳۰

**`Recovered_Sheet1`, row 392:**
- `A392` — هزينه هاي اداري و عمومي 

**`Recovered_Sheet1`, row 394:**
- `A394` — جمع هزينه هاي اداري و عمومي 

**`Recovered_Sheet1`, row 395:**
- `A395` — برآورد شرکت از تغییرات هزینه های اداری و عمومی :

**`Recovered_Sheet1`, row 396:**
- `A396` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `C396` — مطابق نه ماهه اول سالجاری برآورد می شود. 

**`Recovered_Sheet1`, row 397:**
- `A397` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `C397` — مطابق عملکرد سالجاری پیش بینی می شود. 

**`Recovered_Sheet1`, row 398:**
- `A398` — هزینه مالی:

**`Recovered_Sheet1`, row 399:**
- `A399` — کلیه مبالغ درج شده به میلیون ریال می باشد

**`Recovered_Sheet1`, row 400:**
- `A400` — هزينه‌هاي مالي
- `B400` — ۱۴۰۰/۱۲/۲۹
- `C400` — ۱۴۰۱/۰۹/۳۰

**`Recovered_Sheet1`, row 401:**
- `A401` — هزينه مالي تسهيلات دريافتي از ساير بانکها و موسسات اعتباري 

**`Recovered_Sheet1`, row 402:**
- `A402` — جريمه اضافه برداشت از بانک مرکزي 

**`Recovered_Sheet1`, row 403:**
- `A403` — ساير هزينه هاي مالي 

**`Recovered_Sheet1`, row 404:**
- `A404` — جمع هزينه‌هاي مالي 

**`Recovered_Sheet1`, row 405:**
- `A405` — برآورد شرکت از تغییرات هزینه های مالی :

**`Recovered_Sheet1`, row 406:**
- `A406` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `C406` — مطابق نه ماهه اول سالجاری برآورد می شود. 

**`Recovered_Sheet1`, row 407:**
- `A407` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `C407` — مطابق عملکرد سالجاری پیش بینی می شود. 

**`Recovered_Sheet1`, row 408:**
- `A408` — برنامه شرکت در خصوص تقسیم سود

**`Recovered_Sheet1`, row 409:**
- `A409` — مبلغ سود (زيان) انباشته پايان سال مالي گذشته
- `B409` — سود سهام پيشنهادي هيئت مديره در سال مالي گذشته
- `C409` — مبلغ سود (زيان) خالص سال مالي گذشته
- `D409` — سود سهام مصوب مجمع سال مالي گذشته
- `E409` — پيشنهاد هيئت مديره درخصوص درصد تقسيم سود سال مالي جاري

**`Recovered_Sheet1`, row 411:**
- `A411` — سایر برنامه های با اهمیت شرکت

**`Recovered_Sheet1`, row 412:**
- `A412` — دوره ۳ ماهه منتهي به ۱۴۰۱/۱۲/۲۹ 
- `B412` — رعایت دستورالعملها و بخشنامه های ابلاغی از سوی بانک مرکزی و سازمان بورس اوراق بهادار و پیگیری مستمر وصول مطالبات مشکوک الوصول بانک 

**`Recovered_Sheet1`, row 413:**
- `A413` — دوره ۳ ماهه منتهي به ۱۴۰۲/۰۳/۳۱ 
- `B413` — رعایت دستورالعملها و بخشنامه های ابلاغی از سوی بانک مرکزی و سازمان بورس اوراق بهادار و پیگیری مستمر وصول مطالبات مشکوک الوصول بانک همانند رویه جاری 

**`Recovered_Sheet1`, row 414:**
- `A414` — سایر توضیحات با اهمیت

**`Recovered_Sheet1`, row 415:**
- `A415` — هرگونه تغییر در دستورالعمل ها و بخشنامه های ابلاغی از سوی بانک مرکزی بر سود و زیان دوره های آتی بانک اثرگذار خواهدبود. 

**`Recovered_Sheet1`, row 416:**
- `A416` — «جملات آينده‌نگر نشان‌دهنده انتظارات، باورها يا پيش‌بيني‌هاي جاري از رويدادها و عملکرد مالي است. اين جملات در معرض ريسک‌ها، عدم‌قطعيت‌ها و مفروضات غيرقطعي قرار دارند. بنابراين نتايج واقعي ممکن است متفاوت از نتايج مورد انتظار باشند.» 

## 6. Temporal classification matrix

| Source header/location | Column/group | Classification | Evidence and limits |
|---|---|---|---|
| B10, B60, B176: current-period-end headers | B | Current flow; nine-month cumulative is best supported | Supplemental explicit nine-month headers C302, D313, C336; core duration omitted. Do not calculate standalone quarter. |
| C10, C60, C176: restated prior-date headers | C | Restated prior-period comparative flow; prior nine months supported | Same-date supplemental nine-month evidence; adjustment details absent. |
| D10, D60, D176: restated year-end headers | D | Restated prior full-year flow | Equity schedule supports year-end interpretation; audited status at rows 11/61/177. |
| B79:D79 date headers | B/C/D | Current balance / prior year-end balance / prior opening balance | Point-in-time statement; C and D are marked restated. |
| Equity labels A131/A134/A151/A152/A165 | B:L | Opening; restated opening; prior close; current movements; closing balance | Row labels distinguish stocks and movements. |
| Cash labels A209:A212 | B:D | Change during period; opening stock; FX effect; closing stock | B/C nine-month, D annual. 'Year' wording conflicts with B/C durations. |
| Loan headers B238:K254 | Paired groups | Point-in-time balances by credit status | Multi-level dates/status headers at rows 238-239; verify merged grouping before mapping. |
| Three-month forecast labels, e.g. A256/A259/A262/A377/A388/A397/A407/A413 | Adjacent cells | Forecast horizon, mainly narrative | Future periods are forecasts, not actual quarter results. |
| Deposits A266:E276 | B:C / D:E | Dated balances / associated average rates | Dates row 267; estimate narrative in F. |
| Off-balance A279:F283 | B:C and E:F | Dated item values; meaning depends on row | Two side-by-side description groups. |
| Staff A297:E299 | B:C / D:E | Dated counts / forecast counts | Quantity values despite broad unit note A296. |
| Fee/capital adequacy A302:F308 | B/C / D/F | Annual and nine-month measures / forecast trends | Metric nature varies by row; headers B302/C302/D302/F302. |
| Lending/deposit income A313:H332 | B / D / F,H | Prior annual / current nine-month / forecast quarters | D313 explicitly nine months; E is average rate. |
| Investments A336:F340 | B/C / D,F | Prior annual / current nine-month / forecast quarters | Period headers at row 336. |
| Date-only sections A366:C377, A380:C388, A391:C397, A400:C407 | B:C | Prior/current date; flow duration unclear | Date alone does not establish duration. |
| Dividend plan A409:E410 | A:E | Mixed retained-earnings stock, proposed/approved dividends, prior net income and proposed payout ratio | Different natures and statuses in one table. |

No actual standalone-quarter result column was identified. Current date-only flow schedules do not disclose duration and need clarification. Keep forecast quarters distinct from actuals.

## 7. Financial nature, hierarchy and double-counting

- **Flows:** revenue, expenses, net profit, OCI, cash movements, investment income and dividend activity where described as period amounts (A12:A42, A62:A68, A178:A209).
- **Stocks:** assets, liabilities, equity, loans/reserves, deposits, opening and closing cash (A81:A119, A131:L165, A240:A254, A268:A276, A210:A212).
- **Ratios/derived measures:** change percentages, EPS (A41), average rates (A313:E332), capital adequacy (A308), ownership (A353:I363) and payout percentage (E409). Do not assign monetary units.
- **Quantities:** employee/branch counts (A297:A299); the broad unit note at A296 does not make them monetary.
- **Descriptive disclosures:** strategy, credit policy, estimates, material-change explanations and forward-looking disclaimers (A235, A255:A262, A309:A310, A341, A350, A413, A416).
- Totals are nested: assets row 94 and liabilities/equity row 119; net income repeats in comprehensive income; loan total row 254 aggregates statuses. Do not add totals to child rows.
- Supplementary values repeat statement concepts: lending income row 332 corresponds to statement income; net income repeats in comprehensive income/dividend schedule. Treat as cross-presentations unless proven otherwise. Investee detail may overlap investment-income totals; no reconciliation is supplied.
- Comparative figures are marked restated, but no bridge is provided. No formulas exist to validate subtotal or percentage logic. Literal `-Infinity` may occur in zero-denominator change cells; preserve and flag the source representation.

## 8. Ambiguities requiring clarification

1. Confirm issuer/ticker from filing cover or exchange record; required title says Parsian, filename says Postbank, and investee names do not establish issuer.
2. Confirm core current flow duration; supplemental headers support nine months, but core headers state only period end. No standalone-quarter values found.
3. Confirm current-period duration in date-only sections A366:C377, A380:C388, A391:C397 and A400:C407.
4. Obtain restatement/reclassification basis and adjustment bridge for comparative values marked restated.
5. Confirm merged date/status grouping and reserve definitions in loan schedule A238:K254.
6. Clarify broad unit labels where monetary, count, rate, ratio and narrative fields coexist.
7. Clarify representation of literal zero-denominator changes such as `-Infinity`.
8. Confirm recovered sheet completeness and obtain source notes for issuer identity, accounting policies and restatement explanations.

## 9. Recommended next inspection step

Compare this worksheet with the original exchange filing/PDF or authenticated export to verify issuer, duration, restatement notes and merged headers. Review it with the other quarterly sample before proposing DB-STD-003 rules. Do not infer standalone-quarter amounts or declare the standard complete from this workbook alone.




---

### Absorbed: saderat_seasonal_report_2.md

# Saderat Fiscal-Year Periodic Financial Report Workbook Inspection — DB-STD-003

## 1. Executive summary

The current `excel/saderat_seasonal.xlsx` is an interim financial-report workbook whose filename suggests Saderat. The workbook itself does not identify the company by name; its metadata identifies a six-month report ending ۱۴۰۳/۰۶/۳۱; `Recovered_Sheet1!A262` begins the customer-deposit schedule, not a company identity field. No company name or ticker was found in the workbook content. The current-period columns are marked unaudited in the main income and cash-flow statements (`B11`, `B175`); comparative columns are marked audited. The sheet contains five main statement areas and extensive supplemental management schedules and narrative disclosures.

Flow statements show a current six-month period ending ۱۴۰۳/۰۶/۳۱, a confirmed corresponding six-month comparative ending ۱۴۰۲/۰۶/۳۱, and a confirmed prior full-year comparison ending ۱۴۰۲/۱۲/۲۹. The owner confirmed these column interpretations. The balance sheet uses point-in-time dates. The comprehensive-income area contains an application error message at A58 and lacks extractable statement values. No standalone-quarter amounts are calculated. No DB-STD-003 standard is finalized here.

## Terminology alignment with DB-STD-003

This workbook is assessed under **Fiscal-Year Periodic Financial Reports** (Persian: «گزارش‌های مالی دوره‌ای سال مالی (تجمعی)»). It is a six-month interim report ending ۱۴۰۳/۰۶/۳۱. The reporting family covers fiscal-year checkpoints such as 3, 6, 9, and 12 months; the 12-month member is the annual report, not an interim report.

“Cumulative/YTD” describes the temporal basis of applicable flow values, not every value in the workbook. Balance-sheet figures remain point-in-time balances at their stated dates. The periodic-report family classification therefore does not determine the temporal meaning of every table column.

## 2. Workbook inventory

| Property | Evidence |
|---|---|
| File and format | `excel/saderat_seasonal.xlsx`, XLSX, 35,157 bytes. |
| Worksheets | One worksheet in order: `Recovered_Sheet1`, visible. |
| Used range | `A1:L410`, 410 rows by 12 columns, with merged display regions and blank spacing. |
| Workbook metadata | Title exactly: `صورت‌های مالی میاندوره‌ای 6 ماهه منتهی به 1403/06/31`; creator `Papa`; subject empty; created/modified `2026-11-11 08:32:04`. File timestamps do not establish publication date. |
| Structural features | 99 merged ranges; no formulas, defined names, charts, images, comments, hidden rows, or hidden columns detected. |
| Workbook contents | One filing workbook with statements and supplementary management-report tables/disclosures; not separate files or report types. |

## 3. Identity and period evidence

- Company identity: the owner confirmed that the workbook belongs to Bank Saderat Iran. The name and ticker are not stated inside the workbook; company identity is supplied by the user's selection/ingestion context, not inferred from an in-workbook name.
- Current report: metadata title says six-month interim period. Current endpoint ۱۴۰۳/۰۶/۳۱ appears in `B10`, `B77`, and `B174`.
- Audit/restatement status in the main flow statements: B is unaudited and current; C and D are audited and marked restated. Other schedules may use different statuses; preserve their exact headers.
- Fiscal year: the owner confirmed the company's fiscal year begins on ۱۴۰۳/۰۱/۰۱ and ends at the end of Esfand; the prior fiscal year ended on ۱۴۰۲/۱۲/۲۹. The report's exact Jalali dates remain authoritative for each period.
- Comparative dates: flow headers `C10`/`C174` end ۱۴۰۲/۰۶/۳۱; D headers `D10`/`D174` end ۱۴۰۲/۱۲/۲۹. Balance sheet dates are in `B77:D77`: current date, restated year-end, and restated opening date. All dates are retained as presented.
- No ticker or publication date appears in the inspected workbook metadata or visible sheet.

## 4. Financial statements and major tables

| Worksheet range | Table / evidence | Structure, unit and data character |
|---|---|---|
| `A3:E48` | Income statement (`A3`, `A8`) | Headers `A10:E11`; rows 12:42; explanatory blocks at 44, 46, 48. Million rials (`A9`); EPS rows use rials. Flows, subtotals, EPS/derived values, capital. |
| `A53:E69` | Comprehensive income title at `A53` | `A58` contains an application error message; unit note A60 and other-info labels A64:A65 appear, but no usable numeric statement is exposed. Do not treat as zero. |
| `A70:E117` | Financial position (`A70`, `A75`) | Headers 77:78; balance lines 79:117; million rials (`A76`); point-in-time balances and percentage-change column. |
| `A121:L163` | Changes in equity (`A121`, `A126`) | Unit A127; component headers A128:L128; dated opening/restatement/prior-year/current movement rows 129:163; million rials. |
| `A167:E233` | Cash flows (`A167`, `A172`) | Headers 174:175; cash-flow rows 176:211; explanatory blocks from 219 onward. Million rials (`A173`); current/comparative period flows and percentage change. |
| `A228:K252` | Management summary and loans/allowance schedule | Intro/limitation at A228/A233; schedule title A234, unit A235, headers A236:A237; credit-quality categories and allowance calculations through row 252. Amounts million rials; rates are percentages. |
| `A253:I260` | Management estimates | Loan-rate, loan-balance, doubtful-receivable reserve estimates; forecast period/narrative at rows 254, 257, 260. Descriptive outlook, not realized amounts. |
| `A262:F274` | Customer-deposit status | Unit A263; multi-level headers 264:265; deposit categories and totals 266:274. D/E average rates; F forecast narrative. Balances dated ۱۴۰۲/۱۲/۲۹ and ۱۴۰۳/۰۶/۳۱. |
| `A275:F281` | Off-balance-sheet items | Unit A276; paired customer/bank obligations and managed funds by dates in row 277. Descriptive categories with monetary point-in-time values. |
| `A282:I283` | Significant changes / forward-looking caveat | Heading A282 and cautionary text A283. Narrative. |
| `A287:K292` | Management interpretive-report summary, page 2 | Page heading A287; limitation text A292. |
| `A293:D297` | Branch and employee status | Headers A295:D295; counts, historical/current/forecast dates; quantities, not money. |
| `A298:D306` | Agency fee and capital adequacy | Headers row 300; income/fee amounts, rates, capital-adequacy ratio and forecast narratives. Mixed measures. |
| `A307:F331` | Strategy and facility/deposit income | Headers row 311; annual and six-month income by product, average rates, forecast text; explanation A331. Money in million rials; rates in percent. |
| `A332:D339` | Investment profit/loss | Header row 334; investment income, sale gain/loss, impairment adjustment, total and outlook. |
| `A343:J356` | Investee companies | Headers rows 351:352; ownership, cost, investee fiscal-year end, income and outlook narrative. Mixed stocks, flows, ratios and descriptive data. |
| `A357:C372` | Other operating income/expenses | Date headers row 359; detailed income/costs, totals and estimate at 371:372. |
| `A374:C381` | Net other income/expenses | Header row 376; comparison, total and forecast text. |
| `A383:C390` | Administrative/general expense | Header row 385; expense/total and outlook. |
| `A392:C400` | Financial expense | Header row 394; expense categories/total and outlook. |
| `A402:E404` | Profit distribution plan | Header row 403; prior-year retained earnings, dividends and net profit, proposed current distribution percentage. |
| `A405:B406` | Other significant plans | Forecast period and narrative plan. |
| `A408:I410` | Other significant explanations | Narrative and forward-looking caution text. |

## 5. Complete source Header inventory

Appendix A inventories every nonempty string-valued cell in the sheet, with source address and a readable contextual classification. It includes exact Persian wording for headers, row labels, units, titles and narrative/descriptive cells; numeric cells are not included. This broad inventory avoids silently omitting candidate headers in the supplemental pages. Text in merged cells is recorded at its stored anchor cell.

## 6. Temporal classification matrix

| Source header / address | Classification | Evidence and status |
|---|---|---|
| `B10` and `B174`, ending ۱۴۰۳/۰۶/۳۱ | Current six-month flow | Six-month metadata title and current equity movement schedule. Current columns are marked unaudited in rows 11 and 175. |
| `C10` and `C174`, ending ۱۴۰۲/۰۶/۳۱ | Corresponding six-month comparative flow | Confirmed by owner; marked audited and restated. |
| `D10` and `D174`, ending ۱۴۰۲/۱۲/۲۹ | Prior full-year flow | Confirmed by owner; marked audited and restated. |
| `B77:D77` | Point-in-time balances | Explicit current, restated year-end, and restated opening dates. |
| `E10`, `E77`, `E174` | Percentage change / derived measure | Main statement E values generally match B-versus-C percentage changes; not monetary. |
| `A129`, `A132`; `A149`; `A150:A163` | Equity opening stock, restatement, movements, current closing stock | Dates and movement labels are row-based; the fiscal-year convention was confirmed by the owner. |
| `B208:D210` | Opening cash, net cash change, closing cash | Each column reconciles arithmetically; cross-check details below. |
| Schedules with headers such as row 264, 277, 295, 300, 311, 334, 351, 359, 376, 385, 394 and 403 | Mixed: historical annual, current six-month, dated balance, forecast, rate, count, or narrative | Interpret each header independently; Appendix A preserves exact wording. Do not apply a single temporal meaning to all columns. |

Cash reconciliation: B opening 810,361,408 plus change -37,741,397 equals closing 772,620,011; these match balance-sheet C80 and B80 respectively. C opening 348,012,225 plus change -20,215,766 equals 327,796,459; opening matches balance D80. D opening 348,012,225 plus change 462,349,183 equals closing 810,361,408; these match balance D80 and C80. This supports D as a full prior-year flow; C as a corresponding six-month period remains inferred because its closing balance is not a separate financial-position column.

Every numeric E percentage in the core statements was checked against rounded `(B-C)/abs(C)*100` for nonzero C; populated values match. Examples: income row 13 gives 56%; balance row 80 gives -5%; cash row 207 gives -87%. Some E cells are blank when C is zero. In other supplemental tables, percentage columns may instead be rates or ownership shares, as their exact headers specify.

No standalone-quarter value is calculated. The main statements provide six-month values and comparisons, not a separately labeled three-month column.

## 7. Financial nature and row hierarchy

- Income statement rows 13:34 contain revenue, expense, operating/nonoperating result, taxes and net results; rows 36:41 present overlapping per-share measures; row 42 is capital. Treat intermediate sums and final results as totals, not additional components.
- Financial position rows 80:117 contain point-in-time assets, equity and liabilities. Totals aggregate component rows.
- Equity schedule columns B:K are equity components; L is total. Opening, corrections, prior-year/current movements and closing balances form a roll-forward. Do not double count total L or movement rows as independent income.
- Cash-flow rows 177:210 contain operating, investing and financing flows plus cash reconciliation. Subtotals A179, A187:A188, A206:A207 aggregate lower-level flows.
- The income summary row 13 is supported by detailed facility/deposit/debt-security income at rows 309:330; row 19 investment result has further details at 332:338 and investee data at 349:356. These may overlap and need reconciliation before aggregation.
- Customer-deposit totals at rows 270, 272, 274 aggregate categories. Rates and balances are separate measures.
- Credit-risk schedule rows 238:252 contains exposure by status, collateral, reserve bases, rates and specific/general allowances. These are related but distinct measures; rates are not amounts.
- Supplemental schedules include nonfinancial counts (branches/workers), ratios, forecasts and narrative disclosures. Do not convert narrative forecasts into numeric metrics.
- The comprehensive-income system error at A58 is a technical limitation, not a zero or an absent economic item.

## 8. Remaining ambiguities requiring clarification

The owner has confirmed the company identity (Bank Saderat Iran), fiscal-year start (۱۴۰۳/۰۱/۰۱; year-end at the end of Esfand), and the temporal meaning of columns B, C, and D in the main flow statements. These items are resolved and are not open questions.

3. Recover the comprehensive-income table from the original filing or source export; A58 currently shows a system error.
4. Explain why comparative amounts are marked restated and provide the absent explanation text in the merged reason-for-change blocks.
5. Confirm forecast-period semantics: estimates include six-month periods ending . Preserve those source dates; do not infer whether they indicate a second-half forecast or a full-year horizon.
6. Confirm intended parent-child mapping for multi-tier loan/allowance, deposit, investee, and off-balance-sheet tables.
7. Keep money, EPS, rates, ratios, counts and narrative as separate measurement types; units are not uniform across all schedules.
8. Confirm whether management interpretive-report summaries are in scope for DB-STD-003 as supplementary disclosures within the same report.

## 9. Recommended next inspection step

Compare this workbook with the original published filing/export, especially the comprehensive-income error area, the reason/support for the restated comparative columns, and multi-tier supplementary tables. The owner confirmations for fiscal-year start and the meanings of columns B/C/D are complete; use them as fixed sample facts when drafting the temporal mapping. This is evidence for review and does not declare DB-STD-003 complete.

## Appendix A. Complete source string-cell inventory


**Inventory count: 447 populated text cells.** All stored textual content is listed, including exact Persian labels, explanatory narratives, and forecast language; numeric cells are excluded. This is intentionally broader than labels alone.
| Cell | Contextual classification | Exact source text |
|---|---|---|
| `A3` | Statement or table title | `صورت سود و زیان` |
| `A8` | Statement or table title | `صورت سود و زیان` |
| `A9` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A10` | Column header or subheader | `شرح` |
| `B10` | Column header or subheader | `دوره منتهي به ۱۴۰۳/۰۶/۳۱` |
| `C10` | Column header or subheader | `تجدید ارائه شده ۱۴۰۲/۰۶/۳۱` |
| `D10` | Column header or subheader | `تجدید ارائه شده ۱۴۰۲/۱۲/۲۹` |
| `E10` | Column header or subheader | `درصد تغييرات` |
| `B11` | Column header or subheader | `حسابرسی نشده` |
| `C11` | Column header or subheader | `حسابرسی شده` |
| `D11` | Column header or subheader | `حسابرسی شده` |
| `A12` | Row label or section heading | `عملیات در حال تداوم: ` |
| `A13` | Row label or section heading | `درآمد تسهيلات اعطايي و سپرده گذاری و اوراق بدهی ` |
| `A14` | Row label or section heading | `هزينه سود سپرده‌ها ` |
| `A15` | Row label or section heading | `خالص درآمد تسهیلات و سپرده گذاری ` |
| `A16` | Row label or section heading | `درآمد کارمزد ` |
| `A17` | Row label or section heading | `هزينه کارمزد ` |
| `A18` | Row label or section heading | `خالص درآمد کارمزد ` |
| `A19` | Row label or section heading | `خالص سود (زیان) سرمایه گذاری‌ها ` |
| `A20` | Row label or section heading | `خالص سود (زيان) مبادلات و معاملات ارزي ` |
| `A21` | Row label or section heading | `ساير درآمدها و هزینه های عملياتي ` |
| `A22` | Row label or section heading | `جمع درآمدهاي عملياتي ` |
| `A23` | Row label or section heading | `خالص ساير درآمدها و هزینه‌ها ` |
| `A24` | Row label or section heading | `هزينه‌هاي اداري و عمومي ` |
| `A25` | Row label or section heading | `هزينه مطالبات مشکوک الوصول ` |
| `A26` | Row label or section heading | `هزينه‌هاي مالي ` |
| `A27` | Row label or section heading | `هزينه استهلاک ` |
| `A28` | Row label or section heading | `سود(زیان) عملیات در حال تداوم قبل از مالیات ` |
| `A29` | Row label or section heading | `ماليات بر درآمد سال جاری ` |
| `A30` | Row label or section heading | `ماليات بر درآمد سال های قبل ` |
| `A31` | Row label or section heading | `سود (زيان) خالص عملیات در حال تداوم ` |
| `A32` | Row label or section heading | `عملیات متوقف شده: ` |
| `A33` | Row label or section heading | `سود(زیان) خالص عملیات متوقف شده ` |
| `A34` | Row label or section heading | `سود(زیان) خالص ` |
| `A35` | Row label or section heading | `سود (زیان)پایه هر سهم (ريال) ` |
| `A36` | Row label or section heading | `عملياتي (ريال) ` |
| `A37` | Row label or section heading | `غيرعملياتي(ريال) ` |
| `A38` | Row label or section heading | `ناشی از عملیات در حال تداوم(ریال) ` |
| `A39` | Row label or section heading | `ناشي از عمليات متوقف شده(ريال) ` |
| `A40` | Row label or section heading | `سود(زیان) پایه هر سهم (ریال) ` |
| `A41` | Row label or section heading | `سود (زیان) خالص هر سهم– ریال ` |
| `A42` | Row label or section heading | `سرمایه ` |
| `A44` | Row label or section heading | `دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۳/۰۶/۳۱ ` |
| `A46` | Row label or section heading | `دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۲/۰۶/۳۱ ` |
| `A48` | Row label or section heading | `دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۲/۱۲/۲۹ ` |
| `A53` | Statement or table title | `صورت سود و زیان جامع` |
| `A58` | Row label or section heading | `عملیات با اشکال مواجه گردید. لطفا مدیر سیستم را در جریان قرار دهید` |
| `A60` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A64` | Row label or section heading | `سایر اطلاعات:` |
| `A65` | Row label or section heading | `lblCoverText` |
| `A70` | Statement or table title | `صورت وضعیت مالی` |
| `A75` | Statement or table title | `صورت وضعیت مالی` |
| `A76` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A77` | Column header or subheader | `شرح` |
| `B77` | Column header or subheader | `دوره منتهي به ۱۴۰۳/۰۶/۳۱` |
| `C77` | Column header or subheader | `تجدید ارائه شده ۱۴۰۲/۱۲/۲۹` |
| `D77` | Column header or subheader | `تجدید ارائه شده ۱۴۰۲/۰۱/۰۱` |
| `E77` | Column header or subheader | `درصد تغييرات` |
| `B78` | Column header or subheader | `حسابرسی نشده` |
| `C78` | Column header or subheader | `حسابرسی شده` |
| `D78` | Column header or subheader | `حسابرسی نشده` |
| `A79` | Row label or section heading | `دارایی ها ` |
| `A80` | Row label or section heading | `موجودي نقد ` |
| `A81` | Row label or section heading | `مطالبات از بانک ها و ساير موسسات اعتباري ` |
| `A82` | Row label or section heading | `مطالبات از دولت ` |
| `A83` | Row label or section heading | `تسهيلات اعطايي و مطالبات از اشخاص دولتي ` |
| `A84` | Row label or section heading | `تسهيلات اعطايي و مطالبات از اشخاص غير دولتي ` |
| `A85` | Row label or section heading | `سرمایه‌گذاری در سهام و ساير اوراق بهادار ` |
| `A86` | Row label or section heading | `مطالبات از شرکت‌های فرعی و وابسته ` |
| `A87` | Row label or section heading | `ساير حسابهاي دريافتني ` |
| `A88` | Row label or section heading | `دارایی‌هاي ثابت مشهود ` |
| `A89` | Row label or section heading | `دارایی‌هاي نا مشهود ` |
| `A90` | Row label or section heading | `سپرده قانونی ` |
| `A91` | Row label or section heading | `ساير دارایی‌ها ` |
| `A92` | Row label or section heading | `جمع دارایی‌ها ` |
| `A93` | Column header or subheader | `حقوق مالکانه و بدهی‌ها ` |
| `B93` | Column header or subheader | `دوره منتهی به ۱۴۰۳/۰۶/۳۱ ` |
| `C93` | Column header or subheader | `تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ ` |
| `D93` | Column header or subheader | `تجدید ارائه شده۱۴۰۲/۰۱/۰۱ ` |
| `E93` | Column header or subheader | `درصد تغييرات ` |
| `A94` | Row label or section heading | `حقوق مالکانه ` |
| `A95` | Row label or section heading | `سرمايه ` |
| `A96` | Row label or section heading | `افزايش سرمايه در جريان ` |
| `A97` | Row label or section heading | `صرف سهام ` |
| `A98` | Row label or section heading | `اندوخته صرف سهام ` |
| `A99` | Row label or section heading | `اندوخته قانوني ` |
| `A100` | Row label or section heading | `ساير اندوخته‌ها ` |
| `A101` | Row label or section heading | `مازاد تجديد ارزيابي دارايي‌ها ` |
| `A102` | Row label or section heading | `تفاوت تسعیر ارز ` |
| `A103` | Row label or section heading | `سود (زيان) انباشته ` |
| `A104` | Row label or section heading | `سهام خزانه ` |
| `A105` | Row label or section heading | `جمع حقوق مالکانه ` |
| `A106` | Row label or section heading | `بدهی‌ها ` |
| `A107` | Row label or section heading | `بدهي به بانكها و ساير موسسات اعتباري ` |
| `A108` | Row label or section heading | `سپرده‌هاي مشتریان ` |
| `A109` | Row label or section heading | `سود سهام پرداختني ` |
| `A110` | Row label or section heading | `اوراق بدهی ` |
| `A111` | Row label or section heading | `ذخيره ماليات عملکرد ` |
| `A112` | Row label or section heading | `ذخاير و ساير بدهی‌ها ` |
| `A113` | Row label or section heading | `ذخيره مزاياي پايان خدمت و تعهدات بازنشستگی کارکنان ` |
| `A114` | Row label or section heading | `جمع بدهی های قبل از حقوق صاحبان سپرده های سرمایه گذاری ` |
| `A115` | Row label or section heading | `حقوق صاحبان سپرده‌های سرمایه‌گذاری ` |
| `A116` | Row label or section heading | `جمع بدهی‌ها ` |
| `A117` | Row label or section heading | `جمع بدهی‌ها و حقوق مالکانه ` |
| `A121` | Statement or table title | `صورت تغییرات در حقوق مالکانه` |
| `A126` | Statement or table title | `صورت تغییرات در حقوق مالکانه` |
| `A127` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A128` | Column header or subheader | `شرح` |
| `B128` | Column header or subheader | `سرمایه` |
| `C128` | Column header or subheader | `افزایش سرمایه در جریان` |
| `D128` | Column header or subheader | `صرف سهام` |
| `E128` | Column header or subheader | `صرف سهام خزانه` |
| `F128` | Column header or subheader | `اندوخته قانونی` |
| `G128` | Column header or subheader | `سایر اندوخته‌ها` |
| `H128` | Column header or subheader | `مازاد تجدید ارزیابی دارایی‌ها` |
| `I128` | Column header or subheader | `تفاوت تسعیر ارز عملیات خارجی` |
| `J128` | Column header or subheader | `سود انباشته` |
| `K128` | Column header or subheader | `سهام خزانه` |
| `L128` | Column header or subheader | `جمع کل` |
| `A129` | Row label or section heading | `مانده در ۱۴۰۲/۰۱/۰۱ ` |
| `A130` | Row label or section heading | `اصلاح اشتباهات ` |
| `A131` | Row label or section heading | `تغییر در رویه‌های حسابداری ` |
| `A132` | Row label or section heading | `مانده تجدید ارائه شده در ۱۴۰۲/۰۱/۰۱ ` |
| `A133` | Row label or section heading | `تغییرات حقوق مالکانه در سال ۱۴۰۲/۱۲/۲۹ ` |
| `A134` | Row label or section heading | `سود(زيان) خالص گزارش شده در صورت‌هاي مالي سال ۱۴۰۲/۱۲/۲۹ ` |
| `A135` | Row label or section heading | `اصلاح اشتباهات ` |
| `A136` | Row label or section heading | `تغییر در رویه‌های حسابداری ` |
| `A137` | Row label or section heading | `سود خالص تجدید ارائه شده سال ۱۴۰۲/۱۲/۲۹ ` |
| `A138` | Row label or section heading | `سایر اقلام سود و زیان جامع پس از کسر مالیات ` |
| `A139` | Row label or section heading | `سود(زيان) جامع سال ۱۴۰۲/۱۲/۲۹ ` |
| `A140` | Row label or section heading | `سود سهام مصوب ` |
| `A141` | Row label or section heading | `افزایش سرمایه ` |
| `A142` | Row label or section heading | `افزایش سرمایه در جریان ` |
| `A143` | Row label or section heading | `خرید سهام خزانه ` |
| `A144` | Row label or section heading | `فروش سهام خزانه ` |
| `A145` | Row label or section heading | `سود (زیان) حاصل از فروش سهام خزانه ` |
| `A146` | Row label or section heading | `انتقال از سایر اقلام حقوق مالکانه به سود و زیان انباشته ` |
| `A147` | Row label or section heading | `تخصیص به اندوخته قانونی ` |
| `A148` | Row label or section heading | `تخصیص به سایر اندوخته‌ها ` |
| `A149` | Row label or section heading | `مانده تجدید ارائه شده در ۱۴۰۲/۱۲/۲۹ ` |
| `A150` | Row label or section heading | `تغییرات حقوق مالکانه در سال ۱۴۰۳/۰۶/۳۱ ` |
| `A151` | Row label or section heading | `سود خالص ۱۴۰۳/۰۶/۳۱ ` |
| `A152` | Row label or section heading | `سایر اقلام سود و زیان جامع پس از کسر مالیات ` |
| `A153` | Row label or section heading | `سود(زيان) جامع در ۱۴۰۳/۰۶/۳۱ ` |
| `A154` | Row label or section heading | `سود(زيان) سهام مصوب ` |
| `A155` | Row label or section heading | `افزایش سرمایه ` |
| `A156` | Row label or section heading | `افزایش سرمایه در جریان ` |
| `A157` | Row label or section heading | `خرید سهام خزانه ` |
| `A158` | Row label or section heading | `فروش سهام خزانه ` |
| `A159` | Row label or section heading | `سود (زیان) حاصل از فروش سهام خزانه ` |
| `A160` | Row label or section heading | `انتقال از سایر اقلام حقوق مالکانه به سود و زیان انباشته ` |
| `A161` | Row label or section heading | `تخصیص به اندوخته قانونی ` |
| `A162` | Row label or section heading | `تخصیص به سایر اندوخته‌ها ` |
| `A163` | Row label or section heading | `مانده در ۱۴۰۳/۰۶/۳۱ ` |
| `A167` | Statement or table title | `صورت جریان های نقدی` |
| `A172` | Statement or table title | `صورت جریان های نقدی` |
| `A173` | Unit note | `کلیه مبالغ به میلیون ریال است` |
| `A174` | Column header or subheader | `شرح` |
| `B174` | Column header or subheader | `دوره منتهي به ۱۴۰۳/۰۶/۳۱` |
| `C174` | Column header or subheader | `تجدید ارائه شده۱۴۰۲/۰۶/۳۱` |
| `D174` | Column header or subheader | `تجدید ارائه شده۱۴۰۲/۱۲/۲۹` |
| `E174` | Column header or subheader | `درصد تغییر` |
| `B175` | Column header or subheader | `حسابرسی نشده` |
| `C175` | Column header or subheader | `حسابرسی شده` |
| `D175` | Column header or subheader | `حسابرسی شده` |
| `A176` | Row label or section heading | `جریان­های نقدی حاصل از فعاليت‌هاي عملياتي: ` |
| `A177` | Row label or section heading | `نقد حاصل از عملیات ` |
| `A178` | Row label or section heading | `پرداخت‌های نقدی بابت مالیات بر درآمد ` |
| `A179` | Row label or section heading | `جريان ‌خالص ‌ورود‌ (خروج) ‌نقد حاصل از فعاليت‌هاي ‌عملياتي ` |
| `A180` | Row label or section heading | `فعاليت‌هاي سرمایه‌گذاری ` |
| `A181` | Row label or section heading | `وجوه پرداختي بابت تحصیل دارایی‌هاي ثابت مشهود ` |
| `A182` | Row label or section heading | `وجوه دریافتی بابت فروش دارایی‌هاي ثابت مشهود ` |
| `A183` | Row label or section heading | `وجوه پرداختي بابت تحصیل دارایی‌هاي نامشهود ` |
| `A184` | Row label or section heading | `وجوه دریافتی بابت فروش دارایی‌هاي نامشهود ` |
| `A185` | Row label or section heading | `وجوه پرداختي بابت تحصیل املاک و مستغلات غیر عملیاتی ` |
| `A186` | Row label or section heading | `وجوه دریافتی بابت فروش املاک و مستغلات غیر عملیاتی ` |
| `A187` | Row label or section heading | `جريان خالص ورود (خروج) وجه نقد ناشی از فعاليت‌هاي سرمایه‌گذاری ` |
| `A188` | Row label or section heading | `جريان خالص ورود (خروج) وجه نقد قبل از فعالیت‌های تامین مالی ` |
| `A189` | Row label or section heading | `فعاليت‌هاي تأمين مالي ` |
| `A190` | Row label or section heading | `دریافت‌های نقدی حاصل از افزايش سرمايه ` |
| `A191` | Row label or section heading | `دریافت‌های نقدی حاصل از صرف سهام ` |
| `A192` | Row label or section heading | `دریافت‌های نقدی حاصل از فروش سهام خزانه ` |
| `A193` | Row label or section heading | `پرداخت‌های نقدی برای خرید سهام خزانه ` |
| `A194` | Row label or section heading | `دریافت‌های نقدی حاصل از تسهيلات ` |
| `A195` | Row label or section heading | `پرداخت‌های نقدی بابت اصل تسهيلات ` |
| `A196` | Row label or section heading | `پرداخت‌های نقدی بابت سود تسهيلات ` |
| `A197` | Row label or section heading | `دریافت‌های نقدی حاصل از انتشار اوراق مشارکت ` |
| `A198` | Row label or section heading | `پرداخت‌های نقدی بابت اصل اوراق مشارکت ` |
| `A199` | Row label or section heading | `پرداخت‌های نقدی بابت سود اوراق مشارکت ` |
| `A200` | Row label or section heading | `دریافت‌های نقدی حاصل از انتشار اوراق خرید دین ` |
| `A201` | Row label or section heading | `پرداخت‌های نقدی بابت اصل اوراق خرید دین ` |
| `A202` | Row label or section heading | `پرداخت‌های نقدی بابت سود اوراق خرید دین ` |
| `A203` | Row label or section heading | `پرداخت‌های نقدی بابت اصل اقساط اجاره سرمایه‌ای ` |
| `A204` | Row label or section heading | `پرداخت‌های نقدی بابت سود اجاره سرمایه‌ای ` |
| `A205` | Row label or section heading | `پرداخت‌های نقدی بابت سود سهام ` |
| `A206` | Row label or section heading | `جريان خالص ورود (خروج) نقد حاصل از فعاليت‌هاي تامين مالي ` |
| `A207` | Row label or section heading | `خالص افزايش (کاهش) در موجودی نقد ` |
| `A208` | Row label or section heading | `مانده موجودی نقد در ابتدای سال ` |
| `A209` | Row label or section heading | `تاثير تغييرات نرخ ارز ` |
| `A210` | Row label or section heading | `مانده موجودی نقد در پايان سال ` |
| `A211` | Row label or section heading | `معاملات غيرنقدي ` |
| `A219` | Row label or section heading | `دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۳/۰۶/۳۱ ` |
| `A221` | Row label or section heading | `دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۲/۰۶/۳۱ ` |
| `A223` | Row label or section heading | `دلایل تغییرات اطلاعات واقعی دوره منتهی به ۱۴۰۲/۱۲/۲۹ ` |
| `A228` | Statement or table title | `خلاصه اطلاعات گزارش تفسیری - صفحه 1` |
| `A233` | Row label or section heading | `اطلاعات این فرم گزیده ای از اطلاعات گزارش تفسیری مدیریت می باشد که هیئت مدیره شرکت مطابق با مفاد دستورالعمل اجرایی افشای اطلاعات شرکتهای ثبت شده نزد سازمان موظف به ارائه آن در پیوست این اطلاعیه می باشد و این اطلاعات جایگزین گزارش مذکور نیست. ` |
| `A234` | Statement or table title | `مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول:` |
| `A235` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A236` | Column header or subheader | `شرح` |
| `B236` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `C236` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `D236` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `E236` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `F236` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `G236` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `H236` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `I236` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `J236` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `K236` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `B237` | Column header or subheader | `جاری` |
| `D237` | Column header or subheader | `سررسید گذشته` |
| `F237` | Column header or subheader | `معوق` |
| `H237` | Column header or subheader | `مشکوک الوصول` |
| `J237` | Column header or subheader | `جمع` |
| `A238` | Row label or section heading | `تسهیلات اعطایی و مطالبات از اشخاص دولتی ` |
| `A239` | Row label or section heading | `تسهیلات اعطایی و مطالبات از اشخاص غیر دولتی- ریالی ` |
| `A240` | Row label or section heading | `تسهیلات اعطایی و مطالبات از اشخاص غیر دولتی- ارزی ` |
| `A241` | Row label or section heading | `جمع ` |
| `A242` | Row label or section heading | `کسر می شود: ` |
| `A243` | Row label or section heading | `سود سالهای آتی ` |
| `A244` | Row label or section heading | `سایر ` |
| `A245` | Row label or section heading | `مانده تسهیلات پایان دوره ` |
| `A246` | Row label or section heading | `ارزش وثایق دریافتی ` |
| `A247` | Row label or section heading | `مانده مبنای محاسبه ذخیره اختصاصی ` |
| `A248` | Row label or section heading | `ضریب مبنای احتساب ذخیره اختصاصی (درصد) ` |
| `A249` | Row label or section heading | `ذخیره اختصاصی مطالبات مشکوک الوصول ` |
| `A250` | Row label or section heading | `مانده مبنای محاسبه ذخیره عمومی ` |
| `A251` | Row label or section heading | `ذخیره عمومی مطالبات مشکوک الوصول ` |
| `A252` | Row label or section heading | `جمع ` |
| `A253` | Row label or section heading | `برآورد شرکت از تغییرات در نرخ سود تسهیلات اعطایی :` |
| `A254` | Row label or section heading | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `C254` | Descriptive, forecast, or explanatory text | `تغییر نرخ سود تسهیلات بر اساس مصوبات شورای پول و اعتبار و بخشنامه های بانک مرکزی ج.ا.ا صورت می پذیرد. ` |
| `A256` | Row label or section heading | `برآورد شرکت از تغییرات در مانده تسهیلات :` |
| `A257` | Row label or section heading | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `C257` | Descriptive, forecast, or explanatory text | `از آنجا که عزم مدیریت بانک بر دست یابی به سود عملیاتی و سود خالص می باشد، در نتیجه افزایش پرداخت تسهیلات و بهبود پرتفوی تسهیلاتی در دستور کار قرار دارد. آمار تسهیلات پرداختی نیز موید این رویکرد می باشد. ` |
| `A259` | Row label or section heading | `برآورد شرکت از تغییرات در مانده ذخایر مطالبات مشکوک الوصول :` |
| `A260` | Row label or section heading | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `C260` | Descriptive, forecast, or explanatory text | `هدف مدیریت بانک در این خصوص کاهش مطالبات غیر جاری می باشد ` |
| `A262` | Row label or section heading | `مانده سپرده های دریافتی از مشتریان :` |
| `A263` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A264` | Column header or subheader | `شرح` |
| `B264` | Column header or subheader | `مانده سپرده ها` |
| `D264` | Column header or subheader | `متوسط نرخ سود مانده سپرده ها` |
| `F264` | Column header or subheader | `برآورد مدیریت از تغییر در نرخ سود سپرده ها و تغییر در مانده سپرده های دریافتی از مشتریان` |
| `B265` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `C265` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `D265` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `E265` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `A266` | Row label or section heading | `سپرده های ریالی: ` |
| `A267` | Row label or section heading | `سپرده های کوتاه مدت ` |
| `F267` | Descriptive, forecast, or explanatory text | `تغییر نرخ سپرده ها تابع سیاست های بانک مرکزی می باشد ` |
| `A268` | Row label or section heading | `سپرده های کوتاه مدت ویژه ` |
| `F268` | Descriptive, forecast, or explanatory text | `تغییر نرخ سپرده ها تابع سیاست های بانک مرکزی می باشد ` |
| `A269` | Row label or section heading | `سپرده های بلند مدت ` |
| `F269` | Descriptive, forecast, or explanatory text | `تغییر نرخ سپرده ها تابع سیاست های بانک مرکزی می باشد ` |
| `A270` | Row label or section heading | `جمع سپرده های هزینه زا ` |
| `A271` | Row label or section heading | `سپرده های غیر هزینه زا ` |
| `A272` | Row label or section heading | `جمع سپرده های ریالی ` |
| `A273` | Row label or section heading | `سپرده های ارزی ` |
| `F273` | Descriptive, forecast, or explanatory text | `تغییر نرخ سپرده ها تابع سیاست های بانک مرکزی می باشد ` |
| `A274` | Row label or section heading | `جمع سپرده های دریافتی ` |
| `A275` | Row label or section heading | `اقلام زیر خط:` |
| `A276` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A277` | Column header or subheader | `شرح` |
| `B277` | Column header or subheader | `۱۴۰۳/۰۶/۳۱` |
| `C277` | Column header or subheader | `۱۴۰۲/۱۲/۲۹` |
| `D277` | Column header or subheader | `شرح` |
| `E277` | Column header or subheader | `۱۴۰۳/۰۶/۳۱` |
| `F277` | Column header or subheader | `۱۴۰۲/۱۲/۲۹` |
| `A278` | Row label or section heading | `تعهدات مشتریان بابت اعتبارات اسنادی ` |
| `D278` | Descriptive, forecast, or explanatory text | `تعهدات بانک بابت اعتبارات اسنادی ` |
| `A279` | Row label or section heading | `تعهدات مشتریان بابت ضمانت نامه های صادره ` |
| `D279` | Descriptive, forecast, or explanatory text | `تعهدات بانک بابت ضمانت نامه های صادره ` |
| `A280` | Row label or section heading | `ساير تعهدات مشتريان بانک ` |
| `D280` | Descriptive, forecast, or explanatory text | `سایر تعهدات بانک ` |
| `A281` | Row label or section heading | `وجوه اداره شده و موارد مشابه ` |
| `D281` | Descriptive, forecast, or explanatory text | `وجوه اداره شده و موارد مشابه ` |
| `A282` | Row label or section heading | `توضیحات در خصوص تغییرات بااهمیت: ` |
| `A283` | Row label or section heading | `«جملات آینده‌نگر نشان‌دهنده انتظارات، باورها یا پیش‌بینی‌های جاری از رویدادها و عملکرد مالی است. این جملات در معرض ریسک‌ها، عدم‌قطعیت‌ها و مفروضات غیرقطعی قرار دارند. بنابراین نتایج واقعی ممکن است متفاوت از نتایج مورد انتظار باشند.» ` |
| `A287` | Statement or table title | `خلاصه اطلاعات گزارش تفسیری - صفحه 2` |
| `A292` | Row label or section heading | `اطلاعات این فرم گزیده ای از اطلاعات گزارش تفسیری مدیریت می باشد که هیئت مدیره شرکت مطابق با مفاد دستورالعمل اجرایی افشای اطلاعات شرکتهای ثبت شده نزد سازمان موظف به ارائه آن در پیوست این اطلاعیه می باشد و این اطلاعات جایگزین گزارش مذکور نیست. ` |
| `A293` | Row label or section heading | `وضعیت کارکنان:` |
| `A294` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A295` | Column header or subheader | `شرح` |
| `B295` | Column header or subheader | `در تاریخ ۱۴۰۲/۱۲/۲۹` |
| `C295` | Column header or subheader | `در تاریخ ۱۴۰۳/۰۶/۳۱` |
| `D295` | Column header or subheader | `برآورد در تاریخ ۱۴۰۳/۱۲/۳۰` |
| `A296` | Row label or section heading | `تعداد شعب ` |
| `A297` | Row label or section heading | `تعداد کارکنان ` |
| `A298` | Row label or section heading | `اطلاعات حق الوکاله و کفایت سرمایه` |
| `A299` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A300` | Column header or subheader | `شرح` |
| `B300` | Column header or subheader | `سال مالی منتهی به۱۴۰۲/۱۲/۲۹` |
| `C300` | Column header or subheader | `دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱` |
| `D300` | Column header or subheader | `برآورد تغییر روند در دوره ۶ ماهه منتهی به ۱۴۰۳/۱۲/۳۰` |
| `A301` | Row label or section heading | `سهم بانک از درآمدهای مشاع ` |
| `D301` | Descriptive, forecast, or explanatory text | `مابه التفاوت سود قابل پرداخت به سپرده گذاران بر اساس بخشنامه بانک مرکزی محاسبه می گردد ` |
| `A302` | Row label or section heading | `سهم سپرده گذاران از درآمدهای مشاع ` |
| `D302` | Descriptive, forecast, or explanatory text | `مابه التفاوت سود قابل پرداخت به سپرده گذاران بر اساس بخشنامه بانک مرکزی محاسبه می گردد ` |
| `A303` | Row label or section heading | `نرخ حق الوکاله اعلام شده ` |
| `A304` | Row label or section heading | `مبلغ حق الوکاله اعمال شده ` |
| `A305` | Row label or section heading | `مابه التفاوت سود قابل پرداخت (مازاد سود پرداختی) به سپرده گذاران ` |
| `D305` | Descriptive, forecast, or explanatory text | `مابه التفاوت سود قابل پرداخت به سپرده گذاران بر اساس بخشنامه بانک مرکزی محاسبه می گردد ` |
| `A306` | Row label or section heading | `نسبت کفایت سرمایه ` |
| `D306` | Descriptive, forecast, or explanatory text | `در صورت تحقق هدف ترسیمی در خصوص کسب سود، انتظار می رود این نسبت بهبود یابد ` |
| `A307` | Row label or section heading | `اهداف و راهبردهای آتی مدیریت در خصوص فعالیت شرکت:` |
| `A308` | Row label or section heading | `اهداف و راهبردهای آتی مدیریت در خصوص فعالیت شرکت: ` |
| `A309` | Row label or section heading | `درآمد حاصل از تسهيلات اعطايي و سپرده گذاري` |
| `A310` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A311` | Column header or subheader | `شرح` |
| `B311` | Column header or subheader | `سال مالی منتهی به ۱۴۰۲/۱۲/۲۹` |
| `C311` | Column header or subheader | `متوسط نرخ سود سال مالی منتهی به ۱۴۰۲/۱۲/۲۹ (درصد)` |
| `D311` | Column header or subheader | `دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱` |
| `E311` | Column header or subheader | `متوسط نرخ سود دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱ (درصد)` |
| `F311` | Column header or subheader | `برآورد تغییر روند در دوره ۶ ماهه منتهی به ۱۴۰۳/۱۲/۳۰` |
| `A312` | Row label or section heading | `درآمد تسهیلات اعطایی: ` |
| `A313` | Row label or section heading | `فروش اقساطی ` |
| `A314` | Row label or section heading | `جعاله ` |
| `A315` | Row label or section heading | `اجاره به شرط تملیک ` |
| `A316` | Row label or section heading | `سلف ` |
| `A317` | Row label or section heading | `مضاربه ` |
| `A318` | Row label or section heading | `مشارکت مدنی ` |
| `A319` | Row label or section heading | `خرید دین ` |
| `A320` | Row label or section heading | `بدهکاران بابت اعتبارات اسنادی پرداخت شده ` |
| `A321` | Row label or section heading | `بدهکاران بابت ضمانت نامه های پرداخت شده ` |
| `A322` | Row label or section heading | `تسهیلات ارزی ` |
| `A323` | Row label or section heading | `تسهیلات قرض الحسنه ` |
| `A324` | Row label or section heading | `سایر درآمد تسهیلات اعطایی ` |
| `A325` | Row label or section heading | `جمع درآمد حاصل از تسهیلات اعطایی ` |
| `A326` | Row label or section heading | `جایزه سپرده قانونی ` |
| `A327` | Row label or section heading | `سود حاصل از سپرده گذاری در بانکها ` |
| `A328` | Row label or section heading | `جمع سود حاصل از سپرده گذاری ها ` |
| `A329` | Row label or section heading | `درآمد اوراق بدهی و سایر درآمدهای ناشی از سپرده گذاری ` |
| `A330` | Row label or section heading | `درآمد حاصل ازتسهیلات اعطایی و سپرده‌گذاری‌ها ` |
| `A331` | Row label or section heading | `ارائه توضیحات در خصوص نحوه محاسبه متوسط نرخ سود تسهیلات: ` |
| `C331` | Descriptive, forecast, or explanatory text | `براساس میانگین هفتگی تسهیلات و سود دریافتی نرخ بازده تسهیلات محاسبه گردیده است ` |
| `A332` | Row label or section heading | `خالص سود (زیان) سرمایه گذاری‌ ها` |
| `A333` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A334` | Column header or subheader | `شرح` |
| `B334` | Column header or subheader | `سال مالی منتهی به۱۴۰۲/۱۲/۲۹` |
| `C334` | Column header or subheader | `دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱` |
| `D334` | Column header or subheader | `برآورد تغییر روند در دوره ۶ ماهه منتهی به ۱۴۰۳/۱۲/۳۰` |
| `A335` | Row label or section heading | `درآمد حاصل از سرمایه گذاری در سهام ` |
| `D335` | Descriptive, forecast, or explanatory text | `واگذاری شرکت ها در دستور کار قرار دارد. ` |
| `A336` | Row label or section heading | `سود(زیان) حاصل از فروش سرمایه گذاری ` |
| `D336` | Descriptive, forecast, or explanatory text | `واگذاری شرکت ها در دستور کار قرار دارد. ` |
| `A337` | Row label or section heading | `سود (زیان) تعدیل ذخیره کاهش ارزش سرمایه گذاریها ` |
| `A338` | Row label or section heading | `جمع درآمدهای حاصل از سرمایه گذاری ` |
| `A339` | Row label or section heading | `«جملات آینده‌نگر نشان‌دهنده انتظارات، باورها یا پیش‌بینی‌های جاری از رویدادها و عملکرد مالی است. این جملات در معرض ریسک‌ها، عدم‌قطعیت‌ها و مفروضات غیرقطعی قرار دارند. بنابراین نتایج واقعی ممکن است متفاوت از نتایج مورد انتظار باشند.» ` |
| `A343` | Statement or table title | `خلاصه اطلاعات گزارش تفسیری - صفحه 3` |
| `A348` | Row label or section heading | `اطلاعات اين فرم گزيده اي از اطلاعات گزارش تفسيري مديريت مي باشد که هيئت مديره شرکت مطابق با مفاد دستورالعمل اجرايي افشاي اطلاعات شرکتهاي ثبت شده نزد سازمان موظف به ارائه آن در پيوست اين اطلاعيه مي باشد و اين اطلاعات جايگزين گزارش مذکور نيست. ` |
| `A349` | Row label or section heading | `وضعیت شرکتهای سرمایه پذیر:` |
| `A350` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A351` | Column header or subheader | `نام شرکت` |
| `C351` | Column header or subheader | `سال مالي منتهي به ۱۴۰۲/۱۲/۲۹` |
| `G351` | Column header or subheader | `دوره ۶ ماهه منتهي به ۱۴۰۳/۰۶/۳۱` |
| `J351` | Column header or subheader | `تشريح آخرين وضعيت و برنامه هاي آتي شرکت در شرکت سرمايه پذير` |
| `C352` | Column header or subheader | `درصد مالکيت` |
| `D352` | Column header or subheader | `بهاي تمام شده` |
| `E352` | Column header or subheader | `سال مالي شرکت سرمايه پذير` |
| `F352` | Column header or subheader | `درآمد سرمايه گذاري` |
| `G352` | Column header or subheader | `درصد مالکيت` |
| `H352` | Column header or subheader | `بهاي تمام شده` |
| `I352` | Column header or subheader | `درآمد سرمايه گذاري` |
| `A353` | Row label or section heading | `هلدينگ غدير ` |
| `E353` | Descriptive, forecast, or explanatory text | `۱۴۰۳/۱۲/۳۰ ` |
| `J353` | Descriptive, forecast, or explanatory text | `واگذاری سرمایه گذاری ها در دستور کار قرار دارد. ` |
| `A354` | Row label or section heading | `فولاد مبارکه اصفهان ` |
| `E354` | Descriptive, forecast, or explanatory text | `۱۴۰۳/۱۲/۳۰ ` |
| `J354` | Descriptive, forecast, or explanatory text | `واگذاری سرمایه گذاری ها در دستور کار قرار دارد. ` |
| `A355` | Row label or section heading | `سرمايه گذاري گروه مالي سپهر صادرات ` |
| `E355` | Descriptive, forecast, or explanatory text | `۱۴۰۳/۱۲/۳۰ ` |
| `J355` | Descriptive, forecast, or explanatory text | `واگذاری سرمایه گذاری ها در دستور کار قرار دارد. ` |
| `A356` | Row label or section heading | `ساير شرکتهاي خارج از بورس ` |
| `E356` | Descriptive, forecast, or explanatory text | `۱۴۰۳/۱۲/۳۰ ` |
| `J356` | Descriptive, forecast, or explanatory text | `واگذاری سرمایه گذاری ها در دستور کار قرار دارد. ` |
| `A357` | Row label or section heading | `ساير درآمدها و هزینه های عملياتي:` |
| `A358` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A359` | Column header or subheader | `شرح` |
| `B359` | Column header or subheader | `۱۴۰۲/۱۲/۲۹` |
| `C359` | Column header or subheader | `۱۴۰۳/۰۶/۳۱` |
| `A360` | Row label or section heading | `ساير درآمدهاي عملياتي: ` |
| `A361` | Row label or section heading | `وجه التزام دريافتي از محل ساير مطالبات ` |
| `A362` | Row label or section heading | `درآمد شعب خارج از کشور ` |
| `A363` | Row label or section heading | `ساير ` |
| `A365` | Row label or section heading | `جمع ساير درآمدهاي عملياتي ` |
| `A366` | Row label or section heading | `ساير هزينه هاي عملياتي: ` |
| `A367` | Row label or section heading | `ساير هزينه ها ` |
| `A369` | Row label or section heading | `جمع ساير هزينه هاي عملياتي ` |
| `A370` | Row label or section heading | `جمع ساير درآمدها و هزينه هاي عملياتي ` |
| `A371` | Row label or section heading | `برآورد شرکت از تغییرات خالص سایر درآمدها (هزینه ها)ی عملیاتی:` |
| `A372` | Row label or section heading | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `C372` | Descriptive, forecast, or explanatory text | `بهبود درآمد مورد انتظار است ` |
| `A374` | Row label or section heading | `خالص ساير درآمدها و هزینه ها:` |
| `A375` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A376` | Column header or subheader | `خالص ساير درآمدها و هزينه ها` |
| `B376` | Column header or subheader | `۱۴۰۲/۱۲/۲۹` |
| `C376` | Column header or subheader | `۱۴۰۳/۰۶/۳۱` |
| `A377` | Row label or section heading | `ساير درامدها و هزينه ها ` |
| `A379` | Row label or section heading | `جمع خالص ساير درآمدها و هزينه ها ` |
| `A380` | Row label or section heading | `برآورد شرکت از تغییرات خالص ساير درآمدها و هزینه ها :` |
| `A381` | Row label or section heading | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `C381` | Descriptive, forecast, or explanatory text | `بهبود درآمد مورد انتظار است ` |
| `A383` | Row label or section heading | `هزینه های اداری و عمومی:` |
| `A384` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A385` | Column header or subheader | `هزينه هاي اداري و عمومي` |
| `B385` | Column header or subheader | `۱۴۰۲/۱۲/۲۹` |
| `C385` | Column header or subheader | `۱۴۰۳/۰۶/۳۱` |
| `A386` | Row label or section heading | `هزينه هاي اداري و عمومي ` |
| `A388` | Row label or section heading | `جمع هزينه هاي اداري و عمومي ` |
| `A389` | Row label or section heading | `برآورد شرکت از تغییرات هزینه های اداری و عمومی :` |
| `A390` | Row label or section heading | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `C390` | Descriptive, forecast, or explanatory text | `مدیریت هزینه ها در این بخش مورد توجه و تاکید می باشد. ` |
| `A392` | Row label or section heading | `هزینه مالی:` |
| `A393` | Unit note | `کلیه مبالغ درج شده به میلیون ریال می باشد` |
| `A394` | Column header or subheader | `هزينه‌هاي مالي` |
| `B394` | Column header or subheader | `۱۴۰۲/۱۲/۲۹` |
| `C394` | Column header or subheader | `۱۴۰۳/۰۶/۳۱` |
| `A395` | Row label or section heading | `هزينه مالي تسهيلات دريافتي از ساير بانکها و موسسات اعتباري ` |
| `A396` | Row label or section heading | `جريمه اضافه برداشت از بانک مرکزي ` |
| `A397` | Row label or section heading | `ساير هزينه هاي مالي ` |
| `A398` | Row label or section heading | `جمع هزينه‌هاي مالي ` |
| `A399` | Row label or section heading | `برآورد شرکت از تغییرات هزینه های مالی :` |
| `A400` | Row label or section heading | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `C400` | Descriptive, forecast, or explanatory text | `با توجه به شرایط موجود کنترل هزینه ها بیش از پیش مورد انتظار است. ` |
| `A402` | Row label or section heading | `برنامه شرکت در خصوص تقسیم سود` |
| `A403` | Column header or subheader | `مبلغ سود (زيان) انباشته پايان سال مالي گذشته` |
| `B403` | Column header or subheader | `سود سهام پيشنهادي هيئت مديره در سال مالي گذشته` |
| `C403` | Column header or subheader | `مبلغ سود (زيان) خالص سال مالي گذشته` |
| `D403` | Column header or subheader | `سود سهام مصوب مجمع سال مالي گذشته` |
| `E403` | Column header or subheader | `پيشنهاد هيئت مديره درخصوص درصد تقسيم سود سال مالي جاري` |
| `A405` | Row label or section heading | `سایر برنامه های با اهمیت شرکت` |
| `A406` | Column header or subheader | `دوره ۶ ماهه منتهي به ۱۴۰۳/۱۲/۳۰ ` |
| `B406` | Column header or subheader | `افزایش سهم بازار، بهبود ترکیب منابع سپرده ای، افزایش سهم بازار منابع ارزان قیمت، کاهش بهای تمام شده پول، کاهش مطالبات غیر جاری، افزایش عملیات بانکداری الکترونیک. ` |
| `A408` | Row label or section heading | `سایر توضیحات با اهمیت` |
| `A409` | Row label or section heading | `افزایش سهم بازار، بهبود ترکیب منابع سپرده ای، افزایش سهم بازار منابع ارزان قیمت، کاهش بهای تمام شده پول، کاهش مطالبات غیر جاری، افزایش عملیات بانکداری الکترونیک. ` |
| `A410` | Row label or section heading | `«جملات آينده‌نگر نشان‌دهنده انتظارات، باورها يا پيش‌بيني‌هاي جاري از رويدادها و عملکرد مالي است. اين جملات در معرض ريسک‌ها، عدم‌قطعيت‌ها و مفروضات غيرقطعي قرار دارند. بنابراين نتايج واقعي ممکن است متفاوت از نتايج مورد انتظار باشند.» ` |



---

### Absorbed: saman_reply_1.md

## ۱. خلاصه

بخش تسهیلات در فایل `excel/saman.xlsx`، Sheet `Recovered_Sheet1`، در محدودهٔ A17:L33 قرار دارد. عنوان بخش در A17 است؛ هیچ سلول ادغام‌شده‌ای داخل این محدوده نیست. محدودهٔ ادغام‌شدهٔ A16:F16 بلافاصله بالای آن قرار دارد و جزو جدول تسهیلات نیست.

در A17:L33 تعداد **۱۸۲ سلول غیرخالی** وجود دارد. سلول‌های عددی مقدار صحیح ذخیره می‌کنند؛ فرمولی در این محدوده نیست. مقادیر جمع ردیف ۳۳ با جمع ردیف‌های ۲۰ تا ۳۲ در هر ستون برابرند. درآمد خلاصهٔ A11 نیز برای هر پنج دوره با درآمد کل ردیف ۳۳ تطبیق دارد. این تطبیق‌ها رابطهٔ عددی و کنترل جمع را نشان می‌دهند، اما به‌تنهایی تعریف حسابداری اقلام را اثبات نمی‌کنند.

## ۲. نقشهٔ دقیق سرستون‌ها

ردیف ۱۹ تنها ردیف سرستون است؛ سرستون چندسطحی یا ادغام‌شده در این بخش وجود ندارد.

| سلول | متن دقیق |
|---|---|
| A19 | `شرح` |
| B19 | `مانده اول ماه تسهيلات` |
| C19 | `اصلاحات` |
| D19 | `مانده اول ماه تسهيلات - اصلاح شده` |
| E19 | `تسهيلات اعطايي طي دوره` |
| F19 | `تسهيلات وصولي طي دوره` |
| G19 | `مانده تسهيلات اعطايي پايان دوره` |
| H19 | `درآمد تسهیلات - از ابتدای سال مالی تا پایان ۱۴۰۵/۰۶/۳۱` |
| I19 | `اصلاحات` |
| J19 | `درآمد تسهيلات - از ابتداي سال مالي تا پايان ۱۴۰۵/۰۶/۳۱- اصلاح شده` |
| K19 | `درآمد تسهيلات اعطايي طي دوره يک ماهه منتهي به ۱۴۰۵/۰۷/۳۰` |
| L19 | `جمع درآمد تسهيلات اعطايي از ابتداي سال مالي تا پايان ماه جاري` |

## ۳. نقشهٔ عنوان‌ها

A17 شامل عنوان بخش `وضعیت تسهیلات اعطایی` است. A18 واحد را چنین اعلام می‌کند: `کلیه مبالغ به میلیون ریال است`.

| سلول | متن دقیق |
|---|---|
| A20 | `فروش اقساطي ` |
| A21 | `جعاله ` |
| A22 | `مرابحه ` |
| A23 | `اجاره به شرط تمليک ` |
| A24 | `سلف ` |
| A25 | `مضاربه ` |
| A26 | `مشارکت مدني ` |
| A27 | `خريد دين ` |
| A28 | `بدهکاران بابت اعتبارات اسنادي پرداخت شده ` |
| A29 | `بدهکاران بابت ضمانت نامه هاي پرداخت شده ` |
| A30 | `تسهيلات ارزي ` |
| A31 | `تسهيلات قرض الحسنه ` |
| A32 | `ساير تسهيلات ` |
| A33 | `جمع ` |

عنوان‌های A20:A33 در منبع با یک فاصلهٔ ASCII در انتها ذخیره شده‌اند؛ فاصله را در نقل بالا حفظ کرده‌ام.

## ۴. شواهد سلولی A17:L33

در ماتریس زیر هر عدد زیر ستون خودش قرار دارد؛ مثلاً مقدار ستون C در ردیف ۲۰، مقدار C20 است. همهٔ مقادیر ذخیره‌شده با مقدار قابل‌خواندن در حالت `data_only` برابرند؛ هیچ‌کدام فرمول نیستند. مقدارها را بدون جداکنندهٔ هزارگان نشان داده‌ام.

| ردیف | B | C | D | E | F | G | H | I | J | K | L |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 141946426 | 261 | 141946687 | 5638161 | -4774412 | 142810436 | 12849403 | 292 | 12849695 | 2405975 | 15255670 |
| 21 | 531782776 | 10 | 531782786 | 112079610 | -99468974 | 544393422 | 44913846 | 10 | 44913856 | 10064631 | 54978487 |
| 22 | 3077041938 | -1106218 | 3075935720 | 500712057 | -211656911 | 3364990866 | 312563996 | -1299171 | 311264825 | 74779458 | 386044283 |
| 23 | 3278750 | 432 | 3279182 | 279013 | -142300 | 3415895 | 614467 | 437 | 614904 | 114829 | 729733 |
| 24 | 49912 | 0 | 49912 | 0 | 0 | 49912 | 0 | 0 | 0 | 0 | 0 |
| 25 | 4171165 | -62058 | 4109107 | 3384 | -14503 | 4097988 | 365368 | -61976 | 303392 | 11647 | 315039 |
| 26 | 421567448 | -1047684 | 420519764 | 199310065 | -192818008 | 427011821 | 42364425 | -880558 | 41483867 | 7210555 | 48694422 |
| 27 | 193673065 | -5373121 | 188299944 | 41345586 | -45553285 | 184092245 | 16118971 | -5373121 | 10745850 | 2978266 | 13724116 |
| 28 | 1506167 | 0 | 1506167 | 54813 | -171001 | 1389979 | 1232259 | -776 | 1231483 | 1241030 | 2472513 |
| 29 | 4933825 | 0 | 4933825 | 12474677 | -1317927 | 16090575 | 1005976 | 0 | 1005976 | 11489 | 1017465 |
| 30 | 133807424 | 0 | 133807424 | 10778375 | -226494 | 144359305 | 8429752 | 0 | 8429752 | 2178296 | 10608048 |
| 31 | 105114556 | 0 | 105114556 | 9679436 | -582978 | 114211014 | 0 | 0 | 0 | 0 | 0 |
| 32 | 17117802 | 0 | 17117802 | 65297715 | -40876481 | 41539036 | 0 | 0 | 0 | 0 | 0 |
| 33 | 4635991254 | -7588378 | 4628402876 | 957652892 | -597603274 | 4988452494 | 440458463 | -7614863 | 432843600 | 100996176 | 533839776 |

قالب سلول‌های عددی عموماً `[$-3000401]#,##0` است: عدد صحیح بدون رقم اعشار و با جداکنندهٔ گروهی در نمایش Excel. قالب `[$-3000401]0` در این سلول‌ها به‌کار رفته است: C20, C21, C23, C24, C28:C32, E24, F24, H24, H31:H32, I20:I21, I23:I24, I28:I32, J24, J31:J32, K24, K31:K32, L24, L31:L32. سایر خانه‌های عددی B20:L33 قالب گروه‌بندی‌شده دارند. خانه‌های متنی A17:A33 قالب `General` دارند؛ متن سرستون‌ها در A19:L19 نیز `General` است.

## ۵. تفسیر ستون‌ها بر پایهٔ متن و اعداد

| ستون | تفسیر محتمل | شواهد | اطمینان و محدودیت |
|---|---|---|---|
| B | مانده آغاز ماه | عنوان B19: `مانده اول ماه تسهيلات` | صریح؛ تاریخ روز آغاز ماه در این سرستون نیامده است. |
| C | اصلاح مانده آغاز ماه | عنوان C19: `اصلاحات`؛ D20 = B20 + C20 و همین رابطه در ردیف‌های ۲۰ تا ۳۳ برقرار است | الگوی عددی پشتیبان است؛ شرح A115 در بخش دیگری از فایل اصلاحات را ناشی از اسناد حسابداری تعدیلی می‌داند. |
| D | مانده آغاز ماه پس از اصلاح | عنوان D19 | صریح؛ مقادیر با B+C سازگارند. |
| E | مبلغ تسهیلات اعطایی طی دوره | عنوان E19 | صریحاً مبلغ است؛ واحد میلیون ریال. |
| F | مبلغ تسهیلات وصولی طی دوره | عنوان F19 | عنوان صریح است. مقادیر مشاهده‌شده منفی یا صفرند؛ احتمالاً جهت علامت برای کسر از مانده به‌کار رفته، اما قاعدهٔ علامت در خود سرستون توضیح داده نشده است. |
| G | مانده تسهیلات در پایان دوره | عنوان G19 | صریح؛ در همهٔ ردیف‌ها مقدار G با D+E+F برابر است. این رابطهٔ عددی، تعریف کامل فرایند حسابداری را ثابت نمی‌کند. |
| H | درآمد تجمعی از ابتدای سال مالی تا ۱۴۰۵/۰۶/۳۱، پیش از اصلاح | عنوان H19 | دوره و ماهیت درآمد از سرستون مشخص است؛ تاریخ شروع سال مالی مشخص نشده است. |
| I | اصلاح درآمد تجمعی قبلی | عنوان I19 و رابطهٔ J=H+I در ردیف‌های ۲۰ تا ۳۳ | «اصلاحات» عنوانی کلی است؛ رابطهٔ عددی با J سازگار است. |
| J | درآمد تجمعی تا ۱۴۰۵/۰۶/۳۱ پس از اصلاح | عنوان J19 | صریح. |
| K | درآمد طی دورهٔ یک‌ماههٔ منتهی به ۱۴۰۵/۰۷/۳۰ | عنوان K19 | صریحاً یک‌ماهه؛ روز آغاز دوره درج نشده است. |
| L | درآمد تجمعی از ابتدای سال مالی تا پایان ماه جاری | عنوان L19 | صریحاً تجمعی تا پایان ماه جاری؛ با J+K برابر است. تاریخ پایان ۱۴۰۵/۰۷/۳۰ در K19 و خلاصهٔ F11 روشن است. |

## ۶. واحد و دوره

واحد بخش طبق A18، **میلیون ریال** است؛ پس اعداد این جدول بر مبنای میلیون ریال گزارش شده‌اند. A30 فقط عنوان `تسهيلات ارزي` دارد و هیچ ارز یا مبلغ اسمی به تفکیک ارز در A17:L33 نشان داده نشده است. بنابراین واحدهای عددی این سطر هم طبق واحد بخش میلیون ریال‌اند؛ مبلغ ارزی به واحد پول خارجی در این قسمت جداگانه ارائه نشده است.

K19 دورهٔ یک‌ماههٔ منتهی به ۱۴۰۵/۰۷/۳۰ را مشخص می‌کند. H19 و J19 دورهٔ تجمعی تا ۱۴۰۵/۰۶/۳۱ را مشخص می‌کنند. L19 و F11 تجمعی تا پایان ماه جاری را می‌رسانند و F11 تاریخ ۱۴۰۵/۰۷/۳۰ را صریح می‌آورد. تاریخ دقیق شروع سال مالی و روز شروع ماه در جدول تصریح نشده‌اند؛ این موارد **نامشخص** می‌مانند.

## ۷. رابطهٔ خلاصه، جزئیات و جمع

A11 درآمد تسهیلات در جدول خلاصه است. تطبیق ستون‌به‌ستون چنین است:

| خلاصه | جمع بخش تسهیلات | مقدار هر دو سلول |
|---|---|---:|
| B11 | H33 | 440458463 |
| C11 | I33 | -7614863 |
| D11 | J33 | 432843600 |
| E11 | K33 | 100996176 |
| F11 | L33 | 533839776 |

همچنین مقدار هر ستون B:L در ردیف ۳۳ دقیقاً برابر مجموع همان ستون در ردیف‌های ۲۰:۳۲ است. پس A11 و درآمد تفصیلی H:L از نظر مقادیر و دوره‌ها با هم سازگارند؛ نباید هر دو سطح را با هم جمع زد. ردیف ۳۳ از نظر عددی جمع کنترلی ردیف‌های جزئی است. سلول‌های ردیف ۳۳ مقدار ثابت دارند و فرمول Excel نیستند؛ بنابراین «جمع کنترل‌شده از نظر مقدار» دقیق‌تر از «فرمول جمع» است.

## ۸. ابهام‌ها و استثناها

- **ردیف‌های ۲۸–۲۹:** عنوان‌ها می‌گویند «بدهکاران بابت» اعتبارات اسنادی و ضمانت‌نامه‌های پرداخت‌شده. جدول آن‌ها را در وضعیت تسهیلات می‌آورد و H:L زیر سرستون درآمد تسهیلات قرار دارند؛ اعداد H:L نیز در جمع درآمد A11/H33 وارد شده‌اند. با این شواهد، گزارش آن‌ها را به‌عنوان درآمد تسهیلات ثبت کرده، اما ماهیت اقتصادی‌شان (سود، کارمزد، بازیافت طلب یا مورد دیگر) از عنوان ردیف به‌تنهایی روشن نیست و باید از مالک پرسیده شود.
- **ردیف ۳۰:** ارز به‌صورت ردیف مستقل `تسهيلات ارزي` آمده؛ تفکیک بر اساس دلار، یورو یا ارز دیگر در این بخش وجود ندارد.
- **ردیف ۳۲:** ترکیب `ساير تسهيلات` افشا نشده است.
- **منفی‌ها و صفرها:** مقادیر منفی در C، F و I دیده می‌شوند. صفرهای A24 و بخش‌هایی از ردیف‌های ۳۱–۳۲ مقدار عددی صریح‌اند؛ هیچ خانهٔ خالی در A17:L33 وجود ندارد. علامت منفی را بدون قاعدهٔ مالک به ماهیت جدید تبدیل نکنید.
- **اصلاحات:** C و I ستون‌های اصلاح‌اند؛ مقادیر اصلاح‌شده در D و J آمده‌اند. مقدار اصلاح را دوباره به مقدار اصلاح‌شده اضافه نکنید.
- **روابط حسابی مشاهده‌شده:** در تمام ردیف‌های ۲۰:۳۳، D=B+C، G=D+E+F، J=H+I و L=J+K از نظر عددی برقرارند. در F مقادیر منفی یا صفرند. این‌ها روابط عددی تکرارشونده‌اند؛ برای نهایی‌کردن معنای «وصولی» و جهت علامت، تأیید مالک لازم است.
- در محدودهٔ A17:L33 سلول فرمول‌دار یا سلول خالی مشاهده نشد.

## ۹. پیشنهاد Metric و Dimension

| عنصر | پیشنهاد | دلیل |
|---|---|---|
| A20:A32، انواع تسهیلات | Dimension / بُعد | عنوان‌های طبقه‌بندی محصول یا نوع تسهیلات‌اند؛ به‌تنهایی مقدار کمی نیستند. |
| B:G، مانده و اعطا/وصول | Metric / سنجه‌های مبلغی | مانده‌های آغاز/پایان و مبالغ عملیات؛ همگی میلیون ریال. بهتر است سنجه‌های مانده و جریان جدا بمانند. |
| H:L، درآمد تسهیلات | Metric / سنجه‌های مبلغی | درآمد در دوره‌های YTD قبلی، اصلاح‌شده، ماهانه و YTD جاری. |
| C و I، اصلاحات | ویژگی/نسخهٔ تعدیل یا سنجهٔ تعدیل‌شده | ستون تعدیل به قلم متناظر تعلق دارد؛ به‌عنوان درآمد/عملیات مستقل مدل نشود. |
| A17 و A19:L19 | عنوان و metadata | نام بخش و تعریف ستون‌ها، نه Metric یا Dimension اقتصادی. |
| A18 | metadata واحد | واحد اندازه‌گیری کل بخش است. |
| A33 و B33:L33 | Metric جمع کنترلی | برای تطبیق و نمایش جمع؛ با سنجه‌های ردیف‌های جزئی هم‌زمان جمع نشود. |
| A11:F11 | Metric خلاصه | سطح خلاصهٔ درآمد تسهیلات؛ با H:L در ریزهای جدول هم‌پوشان است. |
| A28:A29، A32 | Dimension با تعریف ناقص | عنوان‌ها زیرنوع/موضوع را مشخص می‌کنند، اما ماهیت اقتصادی یا ترکیب کامل برای نگاشت مطمئن کافی نیست. |

## ۱۰. تصمیم‌های لازم از مالک پروژه

1. ماهیت درآمدهای H:L در ردیف‌های ۲۸–۲۹ و نگاشت آن‌ها به دستهٔ مصوب.
2. تعریف دقیق علامت ستون F برای مبالغ وصولی و تأیید روابط D=B+C، G=D+E+F، J=H+I و L=J+K به‌عنوان قواعد کسب‌وکار.
3. اینکه محصول/سنجهٔ خلاصه A11 یا جزئیات H:L در مصرف‌های بعدی مرجع باشد؛ جمع هم‌زمان هر دو سطح دوباره‌شماری ایجاد می‌کند.
4. آیا برای A30 (تسهیلات ارزی) تفکیک ارز در منبع دیگری وجود دارد و آیا برای A32 (سایر تسهیلات) تعریف اجزا لازم است.
5. تاریخ دقیق شروع سال مالی و شروع دورهٔ یک‌ماهه، اگر استاندارد استخراج به این دقت نیاز دارد؛ در این Workbook فقط تاریخ پایان ماه و پایان YTD قبلی صریح است.


## Absorbed source reports — DB-DES-028 semantic mapping and template-binding design

The complete design-only documents below are preserved verbatim. The scoped rebuild design and implementation estimate are not implementation authorization; no catalog admission, migration or production semantic approval follows from these documents. Current status remains governed by the Master Packet and W5.


---

### Historical source: DB_DES_028_SEMANTIC_MAPPING_IMPLEMENTATION_CHANGESET_ESTIMATE.md

# DB-DES-028 — Semantic Mapping V1 Implementation Change-Set Estimate

**Date:** 2026-12-16  
**Status:** Technical estimate based on DB-DES-021/024/026 and DB-DES-027; no implementation or migration authorization is exercised by this estimate.  
**Scope:** BANK / PERIODIC_FINANCIAL semantic mapping V1, reusing the existing shared BANK Template Catalog and canonical Fact store.

## 1. Recommendation

Implement the semantic mapping layer additively in the staged order already defined by DB-DES-024, refined by DB-DES-026 and the current-source audit DB-DES-027. Do not put semantic meaning into `TemplateColumnSlot`, do not create a parallel FinancialMetric catalog, and do not seed or approve production values from the Parsian candidate JSON.

The current shared BANK structural catalog is reusable. The implementation gap is the separate, immutable, versioned interpretation standard and its normalized rule graph, followed by Resolver/Admission/Writer integration.

The first new logical migration must be allocated as clean v20 / historical-v9 v21. The exact branch-specific registry and full-history validator are prerequisites, not optional cleanup.

## 2. New relational objects

The DB-DES-021 contract implies 22 new tables/relations in the first complete V1 design:

| Family | New relations | Count |
|---|---|---:|
| HeaderPath | HeaderDefinition, HeaderPath, HeaderPathLevel, ColumnSlotHeaderPath | 4 |
| RowAxis | RowAxisDefinition, RowAxisPath, RowAxisPathLevel, RowAxisObservationBinding | 4 |
| Interpretation and catalogs | InterpretationStandardVersion, Dimension, DimensionValue, MetricDimensionRequirement, MeasurementPolicy | 5 |
| Semantic rule graph | SemanticMappingRule, SemanticMappingMetricOutput, SemanticMappingDimensionOutput, SemanticMappingTemporalOutput, SemanticMappingMeasurementOutput, SemanticMappingValuePolicy, SemanticMappingApproval, SemanticMappingLifecycleEvent | 8 |
| Canonical provenance inputs | CanonicalFactProvenanceInput (one-to-many child of the existing provenance root) | 1 |
| **Total** |  | **22** |

`FinancialMetric` remains the existing catalog and is extended only if the approved contract proves an additive field is required. The current one-row-per-Fact `canonical_fact_provenance` root remains intact; the new child stores multiple normalized source/semantic inputs.

## 3. Existing-table changes

| Existing table | Planned V1 change | Treatment |
|---|---|---|
| `template_header_binding` | Materialize `worksheet_id`; add same-worksheet composite FKs for node and optional source node. | SQLite rebuild, with exact backfill from LayoutNode. |
| `template_column_slot` | Materialize `worksheet_id`; add same-worksheet composite FK to LayoutNode. | SQLite rebuild, with exact backfill from LayoutNode. |
| `template_worksheet`, `template_layout_node` | Retain existing scoped candidate keys and parent constraints. | No rebuild in Phase 1. |
| `template_header_cell`, `template_node_range`, `template_extraction_span` | Keep node-owned; do not add redundant worksheet scope. | No rebuild. |
| `canonical_report_versions` | Add controlled `scenario_code` and exact `interpretation_standard_version_id` binding (phase-specific). | Additive nullable/compatibility path or rebuild only if exact FK contract requires it; classify historical rows LEGACY_UNMAPPED. |
| `canonical_financial_facts` | Keep `scenario` as a compatibility mirror; enforce equality with ReportVersion authority for new writes. Add durable semantic-rule identity only as specified by final provenance contract. | Preserve existing fact identity and all historical values. |
| `canonical_fact_provenance` | Preserve UNIQUE `fact_id` root and existing fields. | No cardinality rewrite. |
| `canonical_dimension_members` | New controlled catalogs and composite DimensionValue ownership are introduced alongside legacy string identities; no automatic rewrite of historical values. | Legacy rows remain legacy/unmapped until explicitly classified. |

## 4. Source-file change estimate

### 4.1 ORM and migration foundation

- New `src/models/semantic_mapping.py`: the 21 semantic/structural/catalog relations excluding the provenance-input child, with explicit composite keys/FKs, lifecycle and immutable-version contracts.
- Extend `src/models/template_catalog.py`: worksheet-scoped ownership on HeaderBinding and ColumnSlot; preserve existing node ownership and legacy compatibility.
- Extend `src/models/canonical.py`: ReportVersion standard/scenario authority, provenance-input root/child linkage as specified, and any required durable rule FK without changing existing Fact uniqueness.
- Extend model registration/bootstrap imports (likely `src/models/__init__.py` and `src/migrations/runner.py`) so metadata and migration preflight see every new table.
- Extend `src/migrations/runner.py`: logical migration registry; exact contiguous-prefix validation for both histories; connection-owned transaction contract; phased SQLite rebuild/additive migrations; trigger preservation and post-migration schema verification.
- Keep existing migrations immutable. New logical steps map to clean v20+ and historical-v9 v21+.

### 4.2 Runtime pipeline

- New `src/ingestion/excel/semantic_resolver.py`: exact-one resolution over InterpretationStandardVersion, consumer-scoped HeaderPath, RowAxisPath, qualifier fingerprint, approved Rule, Metric/Dimension requirements and MeasurementPolicy.
- Extend Excel adapter output/DTOs to carry immutable rule identity and selected semantic outputs; raw labels/coordinates remain evidence, never runtime identity.
- Extend `src/ingestion/canonical_admission.py`: whole-report validation for missing/ambiguous rules, required/optional Dimensions, temporal kind/basis, source/canonical measurement, blank/zero state, duplicate/conflict and cross-table reconciliation policy.
- Extend `src/ingestion/canonical_writer.py`: revalidate approvals and standard/template scope in the write transaction; persist exact Rule revision and normalized provenance inputs atomically with Fact/ReportVersion.
- Do not add a coordinate-specific bypass for T17 or D211. Encode their approved row/header paths and measurement/temporal semantics in the versioned standard.

### 4.3 Test source estimate

Add focused tests for:
- ORM metadata, composite ownership FKs, uniqueness, lifecycle immutability and direct-SQL SQLite guards;
- HeaderPath and RowAxis exact ordered path resolution, direct-parent INHERIT, no duplicate inherited slots;
- exact-one Rule resolution and zero/multiple match rejection;
- DimensionValue ownership and Metric required/optional completeness;
- MeasurementPolicy monetary million-Rial versus EPS/per-share/percent/count and no FX inference;
- YTD-only BANK PERIODIC_FINANCIAL, INSTANT without duration basis, and T17 mixed temporal/value roles;
- D211 monetary FX effect, not exchange rate;
- cross-table SAME_FACT / SUMMARY_DETAIL / RECONCILIATION / RELATED_BUT_DISTINCT non-additive controls;
- provenance root plus multiple ordered inputs and whole-report rollback;
- both migration lineages, exact-prefix validation, interrupted DDL/history state, HeaderBinding/ColumnSlot rebuild preservation, and all final triggers.

Tests are to be added to source only; owner runs them locally. No tests are claimed by this estimate.

## 5. Migration sequence and gates

| Phase | Logical scope | Mandatory exit evidence |
|---|---|---|
| 0 | Read-only lineage/schema/trigger preflight; exact migration registry and transaction contract. | Both exact current lineages recognized; no gaps/mixed history; trigger manifest and preflight inventories complete. |
| 1 | HeaderBinding and ColumnSlot scoped-key rebuilds. | Exact row/key/value preservation; total worksheet backfill; all FKs/indexes/triggers preserved; FK/integrity checks clean on disposable candidates. |
| 2 | HeaderPath and RowAxis relations. | Complete ordered paths, direct-parent inheritance and observation binding; no raw workbook text/coordinate as semantic identity. |
| 3 | InterpretationStandardVersion, Dimension/DimensionValue, MetricDimensionRequirement, MeasurementPolicy. | Versioned scope, approval, ownership and measurement contracts enforced; no catalog seeding from candidate-only data. |
| 4 | SemanticMappingRule and normalized outputs/approval/lifecycle graph. | Immutable approved rules, exact semantic key, required Dimension completeness, exact-one active rule. |
| 5 | ReportVersion/Fact/provenance alignment. | Exact standard/template binding, Scenario authority, one provenance root plus ordered normalized input children; legacy rows classified without fabricated lineage. |
| 6 | Resolver → Adapter → Admission → Writer cutover. | Whole-report fail-closed behavior and independent real workbook acceptance/readback. |
| 7 | Optional tightening/cleanup. | Only after production history and callers are audited; separately approved. |

Do not collapse these phases into one broad migration. Each SQLite rebuild must preserve all existing rows and schema objects, run only against disposable candidates during rehearsal, and have a lineage-specific forward migration.

## 6. Parsian candidate integration boundary

The current 459-cell JSON remains `PROPOSAL_NOT_APPROVED_NOT_EXECUTABLE`. DB-ING-011's 232-cell review plus the D211 correction and the DB-ING-012 temporal crosswalk are evidence reports, not a persisted updated matrix. The current JSON still records 227 partially classified and 232 candidate/unclassified cells; it still has the erroneous D211 measure classification. Do not overwrite it or publish a renamed 459-cell matrix as a workaround for the prior approval block.

The current evidence can support a later draft interpretation standard after a policy-compliant approval path exists:
- 17 structural tables, 15 partitions, 60 exact spans and 459 owned cells;
- 89 blanks preserved;
- million Rial for monetary amounts; non-monetary units retained;
- T17 horizontal field/value layout;
- per-cell period assignments from DB-ING-012 and owner-approved YTD rule;
- known SAME_FACT / SUMMARY_DETAIL / RECONCILIATION relations from DB-ING-011.

It does not approve any canonical Metric/Dimension code, rule, standard version, template lifecycle transition or production ingestion.

## 7. Estimate limits and no-actions

This is a dependency and file-change estimate, not a schedule or percentage-complete claim. Exact migration count depends on SQLite rebuild splitting and the final DDL/trigger dependency graph.

No source code, ORM, migration, trigger, catalog, approval, workbook, database or runtime was changed. No tests or scripts were run. No operational database was opened or modified. No Task status or acceptance percentage was changed.



---

### Historical source: DB_DES_028_TEMPLATE_BINDING_AND_COLUMN_SLOT_SCOPED_REBUILD_DESIGN.md

# DB-DES-028 — TemplateHeaderBinding and TemplateColumnSlot Scoped Rebuild Design

**Status:** Design-only; implementation not authorized  
**Date:** 2026-12-09  
**Sources:** `src/models/template_catalog.py` blob `4b4dad9da98c772ee8f483c8565fbd326ef64c06`; `src/migrations/runner.py` blob `d131ab913d2e88dfed4eae95479ed54715d0c9d2`; DB-DES-021, DB-DES-022, DB-DES-026, DB-DES-027.

## 1. Decision and scope

This document defines the smallest defensible ORM/schema delta for adding explicit worksheet ownership to `TemplateHeaderBinding` and `TemplateColumnSlot`, plus a SQLite forward-rebuild design that preserves the current template-catalog invariants.

In scope:
- Add `worksheet_id` to both tables and enforce exact same-worksheet ownership with composite foreign keys.
- Preserve existing node-scoped uniqueness and all existing semantic behavior.
- Add the candidate keys needed by the composite relationships.
- Preserve/reinstall every trigger attached to or dependent on these tables.
- Define deterministic backfill, preflight, rebuild, verification and recovery requirements.

Out of scope:
- Rebuilding `TemplateLayoutNode`, `TemplateNodeRange`, `TemplateHeaderCell` or `TemplateExtractionSpan`.
- Implementing HeaderDefinition/HeaderPath/RowAxis or semantic mapping tables.
- Changing extraction rules, OWN/INHERIT behavior, approved template data, or the shared BANK template catalog.
- Any actual ORM edit, migration, DDL, test, seed, approval or database operation.

## 2. Current ORM facts confirmed from source

### 2.1 TemplateLayoutNode

Current model already contains:
- `worksheet_id` and `template_version_id`;
- composite FK `(worksheet_id,template_version_id)` → `template_worksheet(worksheet_id,template_version_id)`;
- same-worksheet parent FK `(parent_node_id,worksheet_id)` → `template_layout_node(node_id,worksheet_id)`;
- candidate key `UNIQUE(node_id,worksheet_id)`.

It does **not** currently declare the reversed candidate key `UNIQUE(worksheet_id,node_id)`. The target DB-DES-021 composite FK notation uses that order. To avoid rebuilding LayoutNode, the forward change should add a non-destructive unique index/constraint on `(worksheet_id,node_id)`; do not remove or rewrite its existing unique key.

### 2.2 TemplateHeaderBinding

Current columns:
- `node_id` — primary key and single-column FK to LayoutNode.node_id;
- `binding_mode`, `source_node_id` — single-column FK to LayoutNode.node_id;
- `definition_version`.

Current checks enforce OWN ⇒ NULL source, INHERIT ⇒ non-NULL source, and positive optional definition_version. There is no `worksheet_id` and no same-worksheet composite FK for either owner or source node.

### 2.3 TemplateColumnSlot

Current columns:
- `column_slot_id` — integer primary key;
- `node_id` — single-column FK to LayoutNode.node_id;
- `slot_code`, `ordinal`, `source_column_index`, `column_role`, legacy optional `header_path_key`.

Current unique keys are node-scoped: (node_id,slot_code), (node_id,ordinal), (node_id,source_column_index). There is no `worksheet_id`, composite owner FK, or exact composite candidate key for the future ColumnSlotHeaderPath relation.

## 3. Target ORM contract

### 3.1 TemplateHeaderBinding

Retain:
- `node_id` as the primary key;
- `binding_mode`, `source_node_id`, `definition_version`;
- all current CHECK semantics.

Add:
- `worksheet_id INTEGER NOT NULL`;
- candidate key `UNIQUE(worksheet_id,node_id)`;
- composite FK `(worksheet_id,node_id)` → `template_layout_node(worksheet_id,node_id)`;
- composite FK `(worksheet_id,source_node_id)` → `template_layout_node(worksheet_id,node_id)`.

The second composite FK naturally permits OWN rows with NULL source_node_id under SQLite composite-FK NULL semantics; INHERIT rows must have a non-NULL source due to the existing CHECK. The existing direct-parent trigger remains required: same-worksheet membership alone does not prove that source_node_id equals the child's actual parent_node_id.

Replace the redundant single-column node/source FKs with the composite FKs in the target ORM declaration rather than keeping duplicate FK paths, provided the migration preserves equivalent RESTRICT behavior. Do not change the PK or binding-mode vocabulary.

### 3.2 TemplateColumnSlot

Retain:
- `column_slot_id` primary key;
- all current slot attributes and checks;
- all existing node-scoped unique constraints;
- `header_path_key` as legacy compatibility evidence only, not authoritative HeaderPath identity.

Add:
- `worksheet_id INTEGER NOT NULL`;
- composite FK `(worksheet_id,node_id)` → `template_layout_node(worksheet_id,node_id)`;
- candidate key `UNIQUE(worksheet_id,node_id,column_slot_id)` for the future ColumnSlotHeaderPath composite FK.

Replace the single-column node FK with the composite owner FK in the target ORM declaration, retaining ON DELETE RESTRICT semantics. Do not change slot_code, ordinal, source-column uniqueness, or role semantics.

### 3.3 TemplateLayoutNode candidate key

Add a second candidate key `UNIQUE(worksheet_id,node_id)` (or an equivalent unique index with the same ordered columns). The existing `UNIQUE(node_id,worksheet_id)` is not the declared parent key order in DB-DES-021. Keep the existing key to avoid an unrelated compatibility change. This addition is index-only and does not require rebuilding LayoutNode.

### 3.4 Explicitly unchanged tables

- TemplateWorksheet remains the authoritative TemplateVersion owner.
- TemplateLayoutNode retains its existing `template_version_id` transitional constrained-scope column and its current composite FK; no duplicate ownership redesign is part of this task.
- TemplateNodeRange, TemplateHeaderCell and TemplateExtractionSpan do not gain worksheet_id. Their node ownership remains authoritative through LayoutNode.
- Preserve EXCLUSION and TITLE_SEARCH range roles.
- No semantic meaning is inferred from `header_path_key`, raw header text, cell coordinates, or row numbers.

## 4. Deterministic data backfill and preflight

The new worksheet_id is derivable only from the owning LayoutNode. It must never be guessed from version, workbook, or adjacent records.

Required read-only preflight checks before rebuild:

1. Both target tables and `template_layout_node` exist with the expected columns.
2. Every HeaderBinding.node_id joins exactly one LayoutNode.
3. Every non-NULL HeaderBinding.source_node_id joins exactly one LayoutNode.
4. For every INHERIT binding:
   - owner node is SUBTABLE;
   - source node is its direct parent;
   - source node is TABLE;
   - owner and source share worksheet_id and template_version_id.
5. For every OWN binding, source_node_id is NULL.
6. Every ColumnSlot.node_id joins exactly one LayoutNode.
7. No existing duplicate would violate the target candidate keys.
8. Every existing ExtractionSpan still resolves a slot according to the current OWN/INHERIT rules; record counts and exact key sets before the rebuild.
9. Record all current indexes, table SQL, trigger SQL, foreign-key definitions and PRAGMA foreign_keys state.
10. Capture the complete pre-existing `PRAGMA foreign_key_check` result set; unrelated historic violations are baseline evidence and must not be silently “fixed” by this migration.

Backfill expressions:
- HeaderBinding.worksheet_id = LayoutNode.worksheet_id joined on HeaderBinding.node_id.
- ColumnSlot.worksheet_id = LayoutNode.worksheet_id joined on ColumnSlot.node_id.

The preflight must fail closed if any join is missing/ambiguous, any INHERIT source is not the direct parent, or a target uniqueness conflict exists. Do not populate a fabricated worksheet_id or quarantine invalid rows.

## 5. SQLite rebuild order and object dependency manifest

Both target tables require rebuilds to add a NOT NULL column and composite constraints. A table-rebuild utility must be designed and separately reviewed; do not assume the existing specialized helpers are generic.

### 5.1 Trigger inventory attached to the rebuilt tables

**On `template_header_binding`:**
- `trg_template_header_binding_insert`
- `trg_template_header_binding_update`
- `trg_template_header_binding_update_guard`
- `trg_template_header_binding_delete_guard`
- `trg_template_header_binding_draft_only_insert`
- `trg_template_header_binding_draft_only_update`
- `trg_template_header_binding_draft_only_delete`

**On `template_column_slot`:**
- `trg_template_column_slot_no_local_inherited_insert`
- `trg_template_column_slot_no_local_inherited_update`
- `trg_template_slot_span_update_guard`
- `trg_template_slot_span_delete_guard`
- `trg_template_column_slot_draft_only_insert`
- `trg_template_column_slot_draft_only_update`
- `trg_template_column_slot_draft_only_delete`

### 5.2 Triggers on other tables that depend on the rebuilt tables

These must also be dropped before a rebuild if SQLite could otherwise retain a trigger body referencing a temporarily absent/replaced table, then recreated from the exact final source definitions:

- `trg_template_node_range_no_local_inherited_insert`
- `trg_template_node_range_no_local_inherited_update`
- `trg_template_span_slot_insert`
- `trg_template_span_slot_update`

The first pair reads HeaderBinding. The span-slot pair reads both HeaderBinding and ColumnSlot. Preserve their existing error codes and semantic predicates.

### 5.3 Dependency edges

- HeaderBinding → LayoutNode (owner and source node).
- ColumnSlot → LayoutNode (owner node).
- HeaderBinding → NodeRange (OWN/INHERIT local-header prohibition is checked by trigger).
- HeaderBinding → ColumnSlot (INHERIT cannot own local slots; span resolution uses local or parent slots).
- ExtractionSpan → HeaderBinding and ColumnSlot (slot resolution and mutation protection).
- NodeRange → HeaderBinding (no local HEADER range on an INHERIT node).
- Draft-only triggers → LayoutNode → TemplateVersion lifecycle state.

The existing span-overlap, span-body, cross-node overlap, body-range mutation, parent-bound and TemplateVersion immutability guards do not directly depend on the added worksheet_id column. They must nevertheless be included in the full before/after trigger inventory and shown unchanged after migration.

## 6. Required forward-rebuild sequence

1. Select the exact migration lineage and physical migration number/name. Clean-install continues after v17; legacy-v9 continues after v18. Never identify the operation by integer alone.
2. Acquire exclusive write intent and run the complete preflight before changing schema.
3. Save exact source SQL for both target tables, all indexes and all triggers, including dependent triggers listed above.
4. Record FK enforcement state. Disable `PRAGMA foreign_keys` outside any active transaction on the same raw connection; verify the setting actually changed before beginning the rebuild transaction.
5. Begin one explicit `BEGIN IMMEDIATE` transaction.
6. Drop the attached and cross-table dependent triggers listed in §5. Do not drop unrelated template/version/approval guards.
7. Create replacement HeaderBinding and ColumnSlot tables with final columns, checks, composite FKs, candidate keys and original PK/unique semantics.
8. Copy rows using the deterministic LayoutNode worksheet_id join. Verify copied row counts and exact original PK/key sets before swapping.
9. Swap replacement tables into the original names. Preserve AUTOINCREMENT behavior where applicable, declared types, NOT NULL/default behavior, CHECK constraints, FK actions, collations and all existing node-scoped unique keys.
10. Create the LayoutNode ordered candidate unique index and all target indexes.
11. Recreate all dropped triggers using the final authoritative SQL. Reissue triggers only after every referenced table/column/index exists.
12. Verify exact table SQL/columns/FKs/indexes, trigger SQL/name set, row counts and PK/key equality; verify every INHERIT binding and every persisted ExtractionSpan resolves as before.
13. Run `PRAGMA foreign_key_check` and require that the post-rebuild violation set is exactly equal to the captured baseline set; no new violation is permitted.
14. Commit schema, copied data, indexes, triggers, postconditions and migration-history identity atomically where SQLite transaction behavior permits.
15. Restore the original FK setting after transaction completion, verify it, close/reopen a connection, and repeat read-only schema/history/FK checks.

If the current runner cannot atomically record migration history with schema changes, this migration must not bypass the DB-DES-026 runner-recovery gate. A schema-applied/history-missing state is a hard stop; never blindly rerun or manually insert a history row.

## 7. Trigger SQL compatibility requirements

The existing trigger predicates use node IDs and joins to LayoutNode. They must retain their current semantic checks:
- INHERIT source is the direct parent TABLE of a SUBTABLE;
- INHERIT nodes cannot own local HEADER ranges or local ColumnSlots;
- spans must resolve a slot on the owner node for OWN, or on the parent source node for INHERIT;
- existing spans prevent destructive slot/binding changes unless a valid replacement slot remains;
- template layout rows remain mutable only while the owning TemplateVersion is DRAFT.

The new composite FKs provide database-level same-worksheet referential integrity. The existing direct-parent and slot-resolution triggers remain necessary; they are not replaced by the FKs. A follow-up trigger hardening may add explicit worksheet equality predicates for defense in depth, but must be treated as a deliberate trigger revision with lineage-specific replacement semantics, not an incidental text edit during table rebuild.

## 8. Acceptance matrix for a future implementation

| Area | Required evidence |
|---|---|
| Lineage | Exact clean/legacy migration name and full ordered history validation. |
| Preflight | Zero ambiguous/missing joins; exact baseline FK violations captured; no target uniqueness conflicts. |
| Backfill | Every new worksheet_id equals the owning LayoutNode.worksheet_id. |
| HeaderBinding FKs | Owner and non-NULL source node are constrained to the same worksheet; INHERIT remains direct-parent only. |
| ColumnSlot FK | Slot owner node is constrained to the declared worksheet. |
| Candidate keys | Exact ordered unique keys exist for LayoutNode, HeaderBinding and ColumnSlot. |
| Data preservation | Exact row count, PK set, prior node-scoped unique-key values and all non-added field values preserved. |
| Trigger preservation | All attached/dependent trigger names and final SQL preserved or explicitly versioned; no accidental loss. |
| Extraction behavior | Every prior span still resolves; overlapping/body/slot/mutation protections remain active. |
| SQLite integrity | No new FK violations; FK PRAGMA restored; successful close/reopen validation. |
| Recovery | Injected interruption cases have deterministic fail-closed behavior; no blind replay after schema/history divergence. |
| Scope | No change to LayoutNode ownership, NodeRange roles, HeaderCell evidence, ExtractionSpan owner, BANK catalog or historical facts. |

## 9. Implementation blockers and non-actions

- Need a read-only preflight against each real database lineage before selecting a copy/swap strategy. This source audit cannot assert current row counts, uniqueness or trigger presence.
- Need a generic/reusable SQLite rebuild primitive or a narrowly specified helper with explicit inbound-FK and trigger handling. Existing specialized rebuild functions are not proven safe for these targets.
- Need runner-level migration-history atomicity/recovery resolution from DB-DES-026.
- This document does not authorize ORM, migration, trigger, runtime, data, test or operational database changes.
- No tests, scripts, migrations, application commands or operational database access were performed.
- Stage 7 remains untouched.
- Task 033 remains 6/8 (75%); weighted Database progress remains 65%.

## 10. Source references

- `src/models/template_catalog.py`: TemplateWorksheet, TemplateLayoutNode, TemplateNodeRange, TemplateHeaderBinding, TemplateHeaderCell, TemplateColumnSlot, TemplateExtractionSpan.
- `src/migrations/runner.py`: `_apply_company_report_template_catalog` (403–572), `_apply_template_catalog_guard_hardening` (573–670), `_apply_template_catalog_mutation_hardening` (671–758), `_migration_list` (1102–1124), `_legacy_v9_recovery_migration_list` (1125–1140).
- DB-DES-021 §§2.5–2.7, 3.1–3.4.
- DB-DES-022 §§4.1–4.2.
- DB-DES-026 §§4–8.
- DB-DES-027 §§3–6.

