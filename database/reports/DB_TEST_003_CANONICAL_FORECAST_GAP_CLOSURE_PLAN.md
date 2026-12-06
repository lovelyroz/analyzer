# Canonical Forecast Gap-Closure Plan
**Task:** 022 — Canonical Forecast as-built reconciliation and gap closure
**Date:** 2026-12-06
**Status:** PLAN ONLY — no implementation approval
**Scope:** BANK-only canonical inputs to Stage 5 Forecast; legacy compatibility retained.

## 1. Executive disposition

The current repository already contains an opt-in canonical Forecast path. `generate_forecast(..., canonical_metric_bindings=...)` dispatches to `load_stage5_input()`, which reads canonical financial facts and canonical share history. The legacy financial-fact path remains the default when bindings are omitted.

Therefore, the remaining work is not to create a first adapter. It is to validate and close gaps in the existing adapter, its SQL query, provenance, and its caller contract. The earlier statement in the proposed read contract that legacy is the only evidenced read path is superseded by this as-built audit.

The canonical path must remain opt-in. This plan does not approve production BANK metric mappings, unit conversions, dimensions, EPS semantics, or operational database use.

## 2. Verified current architecture

- `src/forecast/service.py::generate_forecast` selects the legacy path when `canonical_metric_bindings is None`; otherwise it rejects legacy financial overrides, calls `load_stage5_input`, and reads canonical weighted shares.
- `src/forecast/canonical_adapter.py::load_stage5_input` requires BANK industry, validates active BANK-scoped metric identity bindings and an approved fiscal calendar, then calls the canonical query.
- `src/forecast/canonical_queries.py::load_canonical_financial_facts` performs publication-time PIT filtering and selects a preferred version per report/fact identity.
- `build_stage5_input` adapts selected canonical facts into the existing Stage 5 in-memory period shape.
- `load_canonical_weighted_shares` still uses a legacy `FinancialPeriod` row as the target-period boundary, then reads canonical share observations.
- The legacy query path remains available and is not mechanically replaced.

## 3. Gap register

### G1 — Canonical unit/currency/scale is not converted to the Forecast target unit
**Evidence:** `CanonicalMetricBinding` supplies an exact source tuple. `validate_stage5_bindings` requires one common tuple across Stage 5 bindings, and `matching_canonical_facts` rejects facts whose tuple differs. `build_stage5_input` passes `value_integer` through unchanged. No approved factor or conversion to IRR is applied.

**Disposition:** BLOCKS production use until the approved BANK source tuple and exact conversion rule are known. Do not add an assumed factor or infer IRR from a label. Keep the current fail-closed exact-tuple check until an approved mapping design exists.

### G2 — Canonical metric identity is approved, but consumer-key semantic equivalence is not self-proving
**Evidence:** the adapter validates that each metric ID exists, is BANK-scoped, has one active canonical identity binding, and resolves its approval. The caller still supplies the association between Stage 5 keys (`REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, `TOTAL_EQUITY`) and metric IDs.

**Disposition:** require an explicit owner-approved BANK mapping artifact or equivalent controlled binding. Approval of a metric identity alone must not be described as proof that the metric has the Stage 5 key's exact business meaning.

### G3 — Value origin is dropped; ZERO_FALLBACK can enter numerical inputs
**Evidence:** the canonical ORM stores `value_origin`; `CanonicalFactAtCutoff` carries `value_state` but not `value_origin`. `derive_standalone_quarters` accepts `ZERO_FALLBACK`, and `build_stage5_input` writes derived integer values into Forecast facts. The final numeric input therefore cannot distinguish an approved fallback from an ordinary reported value.

**Disposition:** BLOCKS production use until the BANK Forecast policy for `ZERO_FALLBACK` is approved. Then carry state and origin through the DTO and provenance, and enforce the approved participation rule before a value enters Stage 5. A reported NULL must remain missing.

### G4 — Final version tie is resolved by canonical database ID
**Evidence:** canonical query ranking includes quality, publication datetime, version number, and `canonical_report_version_id`. The proposed contract says unresolved final ties must fail closed.

**Disposition:** align query behavior with the approved deterministic tie policy. Under the current proposed contract, equal business-priority fields must raise a stable ambiguity error rather than selecting by surrogate ID. Add a database-backed query test for the exact tie.

### G5 — Canonical provenance is source-labelled but incomplete
**Evidence:** canonical refs use `source="canonical_financial_facts"` and carry canonical version IDs and publication time. The query DTO carries source/revision identity and source coordinate, but omits `value_origin` and other source-artifact/approval lineage. Derived Stage 1 refs in `service.py` are constructed using the legacy `FACT_SOURCE` constant, even in canonical mode.

**Disposition:** preserve backward compatibility of `ForecastInputRef`; add optional source-qualified canonical lineage only where needed. Correct derived-ref source attribution so canonical-derived values do not claim legacy normalized provenance. Do not overload an unqualified legacy identifier. Define the minimum lineage needed for runtime audit before expanding the schema.

### G6 — Canonical weighted shares depend on a legacy target period
**Evidence:** `load_canonical_weighted_shares` calls `session.get(FinancialPeriod, forecast_period_id)`, checks its company, and converts its Gregorian dates to Jalali. The financial facts themselves are read from canonical Jalali periods.

**Disposition:** this is a real cross-model dependency, but not automatically a defect. First establish the caller's intended target-period contract and whether `forecast_period_id` is guaranteed to identify the correct legacy company period. A canonical target-period DTO/API may be introduced later without changing the current public API until callers are known.

### G7 — Legacy financial period ordering uses surrogate ID, not chronology
**Evidence:** `load_financial_fact_periods` orders period groups using `sorted(periods)`, where keys are `FinancialPeriod.period_id`. It does not sort by `end_date`. `load_financial_facts` then selects the final item.

**Disposition:** independently test and correct chronological ordering by actual period end with a deterministic secondary key. Preserve the existing tuple/API shape. This is a legacy-path correctness issue and must be handled separately from canonical business mappings.

### G8 — Quarter derivation differs from the earlier proposed contract
**Evidence:** `derive_standalone_quarters` computes runtime-only standalone quarters by differencing contiguous additive YTD facts. `build_stage5_input` intentionally invokes it, and existing tests assert the exact quarter differences and both source-version references.

**Disposition:** do not delete this behavior merely to match the earlier contract text. The existing Stage 5 implementation and tests establish an intentional runtime-only transformation. Revise the contract to permit it only for explicitly approved `PERIODIC_FINANCIAL` additive YTD chains, with complete PIT lineage and supported 3/6/9/12-month periods. Do not persist derived quarter values. Direct standalone input remains unsupported by the current binding contract.

### G9 — Test coverage does not yet prove the full database-query-to-service path
**Evidence:** adapter unit tests exercise DTO/builder behavior; service opt-in tests mock `load_stage5_input` and canonical share loading; canonical query tests focus on pure quarter derivation. These do not jointly prove actual SQL selection, adapter assembly, service dispatch, and final provenance in one isolated database-backed path.

**Disposition:** add isolated integration tests using temporary test databases and synthetic canonical fixtures. No operational database is needed. Tests must not be run by an agent unless separately authorized; owner runs them.

## 4. Implementation order

1. **Contract correction (documentation only):** record the existing opt-in adapter, its actual boundaries, and the gap register. Keep Task 019 PARTIAL.
2. **Tests for deterministic query behavior:** add database-backed tests for PIT, audit/restatement ranking, exact unresolved ties, duplicate identities, and chronological ordering where applicable.
3. **Value-state and provenance correction:** carry `value_origin` and `value_state` end-to-end; implement only the explicitly approved ZERO_FALLBACK policy; correct canonical-derived source attribution.
4. **Approved semantic mapping:** add controlled BANK metric-key and unit-conversion mapping. No production value is eligible before approval.
5. **Target-period boundary:** document current caller guarantees; then decide whether to keep the legacy `FinancialPeriod` target or add a canonical period input while preserving compatibility.
6. **End-to-end isolated integration tests:** prove canonical SQL query → adapter → service, including PIT and provenance, plus regression coverage for the legacy path.
7. **Owner acceptance:** owner runs the exact focused test commands and reports results. No operational DB/migration is implied.

## 5. Files likely to change (subject to evidence during implementation)

- `src/forecast/canonical_queries.py` — version-tie fail-closed behavior; complete value state/origin and lineage DTO; query integration tests.
- `src/forecast/canonical_adapter.py` — state/origin eligibility, approved unit mapping, lineage propagation, and adapter integration.
- `src/forecast/service.py` — correct canonical derived-provenance source and, if approved, target-period boundary.
- `src/forecast/schema.py` — only if optional source-qualified provenance fields are required; preserve positional compatibility by appending defaulted fields.
- `src/forecast/queries.py` — chronological legacy period ordering, isolated from canonical changes.
- `src/tests/test_canonical_queries.py`, `src/tests/test_canonical_stage5_adapter.py`, `src/tests/test_stage5_forecast.py` — targeted regressions.
- A new database-backed canonical Forecast integration test module may be added if existing fixtures cannot cover the complete path cleanly.
- `database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md` and `database/reports/DB_TEST_003_EXCEL_DOWNSTREAM_INTEGRATION.md` — as-built correction and acceptance gates.

No ORM/schema/migration change is currently justified by this gap plan.

## 6. Explicit non-goals and restrictions

- No canonical-to-legacy dual write.
- No change to the legacy default Forecast dispatch.
- No generalization beyond BANK.
- No invented metric identity, dimension, unit, currency, scale, conversion factor, or EPS attribution.
- No production workbook/template approval inferred from synthetic tests.
- No operational database access, database modification, or migration.
- No tests, scripts, app commands, or Git operations are run as part of this plan.
- No task status is closed by this document.

## 7. Task disposition

Task 022 records the as-built architecture and ordered gap-closure plan. Task 019 / DB-TEST-003 remains **PARTIAL**. The presence of the adapter is not equivalent to production approval or full query-to-service test coverage. Task 015 and Task 018 dispositions remain unchanged.
## 8. Task 023/024 implementation and owner-run regression — 2026-12-06

Task 023 implemented the safe, source-grounded corrections in the existing Forecast paths:

- Canonical report-version selection no longer resolves an unresolved business-priority tie using a surrogate canonical version ID; ambiguous ties fail closed.
- Canonical Forecast input references retain both `value_state` and `value_origin`. `ZERO_FALLBACK` is rejected with an explicit unsupported-policy error rather than entering numeric Forecast inputs.
- Canonical-derived Stage 1 provenance is now labelled `derived_from_canonical_financial_facts`; the legacy path retains its legacy provenance label.
- Legacy financial period groups are ordered chronologically by `FinancialPeriod.end_date`, with `period_id` used only as a deterministic secondary key.

Task 024 corrected two stale assertions in `src/tests/test_canonical_stage5_adapter.py` to expect the canonical-derived provenance label. No production code was changed for Task 024.

The owner ran the three focused modules together and reported **345 passed in 9.50s**:
- `src/tests/test_canonical_writer.py`
- `src/tests/test_canonical_stage5_adapter.py`
- `src/tests/test_stage5_forecast.py`

This owner-run result accepts the above targeted regression coverage. It does not close the remaining production mapping and full integration gates. In particular, source unit/currency/scale → IRR conversion is not implemented; production BANK metric-key mappings are not approved; the canonical weighted-share target-period dependency on legacy `FinancialPeriod` remains; and a real isolated database query → adapter → service integration test is still outstanding.

**Disposition:** Task 019 / DB-TEST-003 remains **PARTIAL**. G4 (ambiguous version tie), G5 (canonical state/origin and derived-source labelling), and G7 (legacy chronological period ordering) have code fixes and owner-run focused regression evidence. G3 now fails closed for `ZERO_FALLBACK` and preserves origin/state, but no business policy approving its numeric use exists. G1, G2, G6, and G9 remain open as described above. Task 015 and Task 018 statuses are unchanged. No production BANK mapping, operational database acceptance, migration, or production workbook approval is inferred. No tests were run by ChatGPT or the Agent; the reported run was performed by the owner.
