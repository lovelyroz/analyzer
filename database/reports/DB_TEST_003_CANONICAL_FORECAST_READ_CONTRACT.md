# Canonical-to-Forecast Read Contract
**Status:** PROPOSED — source-grounded boundary contract; not an implementation approval  
**Date:** 2026-12-06  
**Scope:** BANK financial facts written by the canonical Excel ingestion path and consumed by Forecast.

## 1. Purpose

Define the safe boundary between canonical Excel persistence and the existing Forecast input query path. This contract does not replace the legacy read path, authorize a database migration, or create production metric/unit mappings.

The canonical Writer is already implemented and has owner-run isolated persistence/readback evidence. The remaining issue is downstream consumption: the current Forecast query reads legacy normalized tables, not canonical tables.

## 2. Source facts established by current code

- `src/ingestion/canonical_writer.py` writes `CanonicalReportVersion`, `CanonicalFinancialPeriod`, and `CanonicalFinancialFact`; it does not write legacy `NormalizedFinancialFact` or legacy `FinancialPeriod`.
- `src/forecast/queries.py` reads `NormalizedFinancialFact.value_irr`, joins legacy `FinancialPeriod` and `ReportVersion`, filters publication time at the caller's cutoff, and emits `ForecastInputRef` values tagged `normalized_financial_facts`.
- Canonical facts hold an integer value plus `value_state`, `value_origin`, source unit/currency/scale, scenario, temporal type and duration basis. Canonical periods hold Jalali date components and `INSTANT/DURATION`. Canonical report versions have their own primary-key namespace and publication/audit/restatement metadata.
- The legacy Forecast model expects a Gregorian period end date and a numeric `value_irr`. The two models are not interchangeable by field renaming or ID reuse.
- The shared Jalali module validates Jalali dates and provides calendar conversion utilities. This makes date projection technically possible, but does not by itself define financial-period semantics.

## 3. Architecture decision

1. Keep the current legacy Forecast query path unchanged and operational while canonical integration is developed.
2. Implement a separate canonical read adapter/query module. Do not add dual writes from the canonical Writer into legacy normalized tables.
3. The adapter must produce the existing Forecast input contract only after every required conversion and selection rule is satisfied.
4. Keep canonical source identity explicit in provenance. Never present a canonical report-version ID as a legacy `report_version_id` without a source-qualified identity contract.
5. Fail closed per unsupported fact/period. No silent unit assumptions, dimension aggregation, period inference, zero substitution, or fallback to legacy data inside the canonical adapter.
6. Do not change ORM schema or migrations for this read adapter unless a later, separately justified requirement proves that the existing schema cannot support the contract.

## 4. Required read semantics

### 4.1 Company and scope

- Require the requested company ID to match the canonical report's company.
- BANK is the only active industry scope. Do not generalize the adapter to other industries.
- Only canonical facts with scenario `ACTUAL` are eligible for the actual financial input path. Forecast/plan scenarios are not actuals.
- Never read `derived_financial_facts` or compute financial outputs in this adapter.

### 4.2 Point-in-time availability and version choice

- A canonical report version is eligible only when its publication datetime is at or before the Forecast cutoff, normalized using the existing UTC-aware cutoff convention.
- Apply the established report-version priority among eligible versions: audited before unaudited; within the same audit status, restated before initial; then latest publication datetime. If the final priority fields still tie and no approved deterministic order exists, fail closed rather than choosing by database ID.
- The version's publication datetime and canonical version identity must be carried into provenance.
- A later-published version must never replace an earlier version for a historical cutoff.

### 4.3 Metric identity and units

- Resolve metric identity through the existing approved identity binding; do not match by display name or fuzzy text at read time.
- A fact can be exposed to Forecast only when its metric is explicitly supported by the BANK Forecast metric contract.
- Convert the stored integer to IRR only through an explicit, approved mapping for the exact source unit, currency, and scale combination. Approval of an identity binding alone is not evidence of a conversion factor.
- Reject missing, conflicting, inactive, or unsupported unit/currency/scale mappings. Never assume that an integer is already IRR.
- The target value must preserve the existing Forecast numeric contract without a second rounding step. No binary-float conversion may occur before the approved numeric boundary.
- Preserve exact source decimal provenance independently of the Forecast-facing numeric value.

### 4.4 Period identity and temporal semantics

- Convert valid Jalali start/end components to Gregorian dates using the shared calendar implementation; do not construct Gregorian dates by arithmetic on Jalali components.
- Preserve `INSTANT` versus `DURATION`. For duration facts, preserve `YTD` versus `STANDALONE`; do not infer one from the other.
- A period is eligible only when its complete temporal identity can be represented by the Forecast consumer. A null/unknown duration length, invalid date, unsupported period span, or ambiguous temporal role must fail closed.
- The adapter must not manufacture quarter values from YTD values. Standalone-quarter and TTM derivation remain runtime-only and belong to their separately defined Forecast logic.
- The company's approved fiscal calendar is required wherever fiscal-year alignment is needed. Missing or unapproved calendar information must not be guessed from the report end date.

### 4.5 Dimensions and value states

- Do not aggregate across canonical dimensions. Only dimensionless facts or facts requested with an exact approved dimension selection may be returned.
- Preserve `REPORTED_VALUE`, `REPORTED_NULL`, and `ZERO_FALLBACK` as distinct states.
- Until a Forecast participation rule explicitly accepts `ZERO_FALLBACK`, it must not be exposed as an ordinary reported zero.
- A reported NULL remains missing; it must not become zero.
- Preserve source provenance for every selected fact.

## 5. Forecast-facing interface requirements

The adapter must preserve the behavioral contract currently relied on by Forecast callers:

- One result per requested metric and eligible reporting period after the version-selection rules are applied.
- Period ordering is chronological and deterministic.
- The latest-period convenience query must select the latest eligible reporting period, not merely the most recently inserted row.
- Every returned metric value has a source-qualified provenance reference containing the canonical version identity and publication datetime.
- The interface must not overload a legacy integer primary key with a canonical ID. If the current `ForecastInputRef` shape cannot represent the canonical source identity safely, extend it compatibly with an explicit source namespace rather than reusing an ID from another table.
- Existing legacy callers and tests remain behaviorally unchanged until the canonical path is explicitly enabled.

## 6. Acceptance gates before implementation

The following evidence is required before the adapter can return production BANK values:

1. A complete approved BANK Forecast metric allowlist, including the exact metric identity for every Forecast input.
2. An approved conversion table from each allowed `(source_unit, source_currency, source_scale)` tuple to the Forecast target unit (IRR), including exact factor and rejection rules.
3. An approved dimension-selection policy for each exposed metric; no implicit aggregation.
4. A complete mapping from canonical temporal identities to the period semantics required by each Forecast consumer, including YTD and standalone handling.
5. A decision on whether `ZERO_FALLBACK` participates in Forecast inputs.
6. A caller-level compatibility review of every use of `load_financial_facts` and `load_financial_fact_periods`, including assumptions about period IDs and provenance IDs.
7. Isolated integration tests for PIT cutoffs, audit/restatement priority, exact ties, unit conversion, Jalali conversion, INSTANT/DURATION, YTD/STANDALONE, dimensions, NULL/zero states, and coexistence with legacy reads.

No operational database, migration, or production workbook is required to draft this logical contract. Those remain separate acceptance gates.

## 7. Explicit non-goals

- No copying canonical facts into legacy tables.
- No automatic conversion based solely on a unit label or display name.
- No universal/non-BANK metric mapping.
- No inference of missing fiscal calendars, dimensions, temporal roles, or unit scale.
- No database migration or schema alteration.
- No Forecast algorithm, valuation, or derived-metric changes.

## 8. Current disposition

This document records the safest implementation boundary from the current source. It is a proposed contract, not proof that all mappings have been approved. The legacy Forecast path remains the only currently evidenced read path. Task 019 / DB-TEST-003 remains **PARTIAL** until the acceptance gates above are closed and the canonical adapter is implemented and owner-tested.

## 9. As-built reconciliation — Task 021 (2026-12-06)

This section supersedes the conflicting as-built statements in §8. The current repository already contains an opt-in canonical Forecast path; the adapter is not a future-only component.

Verified current path:
- `src/forecast/service.py::generate_forecast` selects the legacy financial read path when `canonical_metric_bindings` is omitted.
- When canonical bindings are supplied, the service rejects legacy financial overrides and calls `src/forecast/canonical_adapter.py::load_stage5_input`; canonical financial facts are not silently mixed with legacy financial facts.
- `load_stage5_input` validates BANK scope, active approved metric identity bindings, and an approved company fiscal calendar, then reads canonical facts through `src/forecast/canonical_queries.py::load_canonical_financial_facts`.
- Canonical weighted-share calculation remains dependent on a legacy `FinancialPeriod` target-period row, even though the share observations and financial facts are canonical.
- The canonical query applies publication-time PIT filtering and ranks audited/restated quality, publication datetime, version number, and finally canonical surrogate ID.

The following statements in §8 are therefore superseded:
1. “The legacy Forecast path remains the only currently evidenced read path” — inaccurate; an opt-in canonical path exists and is exercised by adapter/service tests.
2. “The adapter must not manufacture quarter values” — too broad for the existing Stage 5 contract. The current implementation intentionally derives runtime-only standalone quarters from contiguous additive YTD facts, and tests assert the differences and both source-version references. This behavior is not persisted. The contract now permits this narrowly for approved `PERIODIC_FINANCIAL` additive YTD chains with supported 3/6/9/12-month spans; it does not approve arbitrary period inference or direct standalone input.
3. “The canonical adapter is not implemented” — superseded by the current source and tests.

Open gaps, not yet production approvals:
- Source unit/currency/scale are checked for exact tuple consistency, but no approved conversion to Forecast IRR is applied; integer values pass through unchanged.
- The DTO carries `value_state` but drops ORM `value_origin`; `ZERO_FALLBACK` is accepted by quarter derivation and can enter numeric Stage 5 inputs. Its participation policy remains unapproved.
- Final version ties are currently broken by `canonical_report_version_id`, while the proposed policy requires fail-closed ambiguity when approved priority fields tie.
- Canonical fact provenance is source-labelled and includes canonical version ID/publication time, but lineage is incomplete; canonical-derived service refs currently inherit the legacy `FACT_SOURCE` label.
- Weighted canonical shares still use legacy `FinancialPeriod` to resolve the forecast target window.
- The legacy financial query orders periods by surrogate `period_id`, not chronological `end_date`; this is a separate legacy-path correctness risk.
- Existing tests do not yet prove the complete real database-query → canonical adapter → Forecast service path in one isolated integration scenario.

The complete gap register, evidence, implementation sequence, and file list are recorded in `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md`.

**Disposition:** keep the canonical path opt-in and the legacy default unchanged. Task 019 / DB-TEST-003 remains **PARTIAL**. No production BANK metric/unit mapping, ZERO_FALLBACK policy, EPS attribution rule, operational database acceptance, or production workbook approval is inferred. No code, ORM, schema, migration, or database was changed; no tests or scripts were run.
## 10. Task 023/024 — implemented Forecast corrections and owner-run verification (2026-12-06)

The current code now addresses four bounded defects identified by the Task 021/022 audit:
1. Canonical report-version ties that remain unresolved after business-priority ranking fail closed instead of using the surrogate canonical version ID.
2. Canonical Forecast input references preserve `value_state` and `value_origin`; `ZERO_FALLBACK` is rejected until its business policy is explicitly approved.
3. Canonical-derived Stage 1 provenance is source-qualified as `derived_from_canonical_financial_facts`; the legacy path retains its legacy label.
4. Legacy financial period groups are ordered by `FinancialPeriod.end_date`, with `period_id` as a deterministic secondary key.

Task 024 updated two stale assertions in `src/tests/test_canonical_stage5_adapter.py` to match the correct canonical-mode provenance label. This was a test-only correction; no production code changed in Task 024.

The owner ran `src/tests/test_canonical_writer.py`, `src/tests/test_canonical_stage5_adapter.py`, and `src/tests/test_stage5_forecast.py` together and reported **345 passed in 9.50s**.

This verifies the targeted regression set only. The adapter remains opt-in and the legacy default remains unchanged. No production BANK metric-key approval or source unit/currency/scale → IRR conversion is established. The canonical weighted-share target window still depends on legacy `FinancialPeriod`; the complete database-query → adapter → service integration test is still outstanding. `ZERO_FALLBACK` remains unsupported and fails closed.

**Disposition:** Task 019 / DB-TEST-003 remains **PARTIAL**. The result does not authorize or imply operational database access, migrations, production workbook approval, or production semantic mapping approval. Task 015 and Task 018 statuses remain unchanged. Dashboard counts and percentages are not changed. The owner ran the tests; neither ChatGPT nor the Agent ran them.
