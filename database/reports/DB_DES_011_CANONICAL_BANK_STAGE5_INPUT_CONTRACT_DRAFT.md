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
