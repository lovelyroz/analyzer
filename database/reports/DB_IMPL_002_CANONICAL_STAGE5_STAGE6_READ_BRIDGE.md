# DB-IMPL-002 - Opt-in Canonical BANK Read Bridge for Stage 5/6

Date: 2026-11-29. Status: PARTIAL. Owner-run focused validation passed (45 tests). No database or migration was used.

## Delivered contract

`src/forecast/canonical_adapter.py` defines the caller-supplied `CanonicalMetricBinding` and Stage 5 adapter. The Stage 5 mapping must explicitly cover the four source keys consumed by the current service: `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, and `TOTAL_EQUITY`. Every binding declares company scope, metric ID, temporal type, exact unit/currency/scale, and dimension selection; the four monetary inputs must share a compatible unit/currency/scale contract, and YTD facts for a common end date must match the approved company fiscal-start month and share the same Jalali start date. The loader checks active company, fiscal-calendar, and selected BANK metric bindings/approvals before reading. Duration inputs must be YTD and explicitly declare `duration_aggregation="ADDITIVE_YTD"`; no metric is guessed from a label or code. The adapter uses runtime-only YTD quarter derivation, preserves exact integer source values, and attaches report-version/publication references, including both cumulative versions behind a derived quarter. Missing/null facts remain missing at their latest Jalali period; an older quarter is not substituted when a newer report explicitly reports NULL.

`generate_forecast(..., canonical_metric_bindings=...)` is the explicit opt-in. Omitting the argument preserves the existing legacy path. Supplying it selects only the canonical reader; invalid/missing mappings or facts raise stable `CanonicalReadError` codes and never trigger legacy fallback. Nonempty `extra_facts` and a `share_count` override are rejected in this mode to prevent mixed financial sources. Stage 5 requires the approved company fiscal calendar and uses its month to validate YTD identities. The Stage 5 ordinal used internally to preserve Jalali sorting is not a database period ID. Stage 5's existing numeric context conversion occurs only after fact metadata matches the explicit contract; the adapter performs no unit, currency, scale, or Jalali-to-Gregorian conversion. The current canonical schema has no share-history bridge, so weighted shares remain missing in canonical mode; EPS from share-based forecast output may consequently remain unavailable. Stage 4 inputs remain a separate caller-provided boundary.

`src/kpi/canonical_adapter.py` defines the opt-in Stage 6 loader and adapter. Its exact Stage 6 input boundary is `frozenset({'nii', 'nim', 'loan_growth', 'deposit_growth', 'npl'})`. Unsupported keys are rejected with `CANONICAL_STAGE6_INPUT_KEY_UNSUPPORTED` before incomplete-map validation; mappings must then contain exactly those five keys. Bindings declare caller-selected metric IDs, temporal metadata, exact unit/currency/scale, dimensions, and Jalali report-end. Duplicate metric-period assignments, invalid binding metadata, output-period mismatches, and cross-company rows are rejected. The adapter reads `PERIODIC_FINANCIAL` only, requires a BANK company, validates each selected duration fact against the approved company fiscal-start month (including Jalali month-end and YTD duration), preserves integer values, canonical period IDs, and report-version references, and marks absent/null inputs missing rather than zero. It introduces no aliases, unit conversions, inferred identities, or calculated metrics. Existing `KPIEngine` formulas are invoked unchanged, and the caller supplies the runtime KPI output period ID and Jalali end explicitly.

Owner-provided `zErrors.md` results were used to correct fixtures, validation expectations, and the Stage 6 key boundary. `load_canonical_financial_facts()` retains its exact report-type filter and existing PIT cutoff/version-quality selection. Neither default Stage 5 nor default Stage 6 behavior was switched.

## Tests and owner validation

Owner ran the following focused command on Windows / Python 3.12.9 / pytest 9.1.1:

```powershell
pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
```

**Result: 45 passed in 8.86s.** All four selected suites passed, including the Stage 5 adapter, Stage 6 adapter, canonical query, and canonical writer tests. This is fresh owner-provided evidence and supersedes the earlier stale `zErrors.md` result (3 failed, 42 passed), which was from before the `CanonicalKPIInput` dataclass correction.

This focused pass does not by itself close DB-IMPL-002. Broader Stage 5 forecast integration and Stage 2 KPI suites have not been demonstrated by this run. Caller-provided production BANK metric bindings and their approvals remain unreviewed; canonical share-count history is also not implemented.

## Remaining gates and non-changes

DB-IMPL-002 remains PARTIAL despite the focused 45/45 pass, pending broader integration validation and review of real caller-provided BANK metric bindings. No production metric mapping is included. Canonical share-count history is not yet available to Stage 5. No schema, migration, data, workflow, or formula changes were made; no change was made to `WORKFLOW_RULES.md` or stored data.
