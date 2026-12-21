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

