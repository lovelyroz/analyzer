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
6. `database/reports/DB_DES_002_STAGE5_FINANCIAL_FACT_QUERY_MIGRATION_CONTRACT.md` (if present in the repository's report set) and `database/reports/BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md`: provisional bank report taxonomy and source-header candidates.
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
- No code, schema, migration, or operational database was changed while preparing this draft.
