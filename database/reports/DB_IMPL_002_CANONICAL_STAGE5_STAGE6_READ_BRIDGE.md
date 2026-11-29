# DB-IMPL-002 - Opt-in Canonical BANK Read Bridge for Stage 5/6

Review update: 2026-11-29. Status: PARTIAL. The latest owner run in `zErrors.md` reports **370 passed** across six suites. No database or migration was used.

## Delivered contract

`src/forecast/canonical_adapter.py` defines the caller-supplied `CanonicalMetricBinding` and Stage 5 adapter. The Stage 5 mapping must explicitly cover the four source keys consumed by the current service: `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, and `TOTAL_EQUITY`. Every binding declares company scope, metric ID, temporal type, exact unit/currency/scale, and dimension selection; the four monetary inputs must share a compatible unit/currency/scale contract, and YTD facts for a common end date must match the approved company fiscal-start month and share the same Jalali start date. The loader checks active company, fiscal-calendar, and selected BANK metric bindings/approvals before reading. Duration inputs must be YTD and explicitly declare `duration_aggregation="ADDITIVE_YTD"`; no metric is guessed from a label or code. The adapter uses runtime-only YTD quarter derivation, preserves exact integer source values, and attaches report-version/publication references, including both cumulative versions behind a derived quarter. Missing/null facts remain missing at their latest Jalali period; an older quarter is not substituted when a newer report explicitly reports NULL.

`generate_forecast(..., canonical_metric_bindings=...)` is the explicit opt-in. Omitting the argument preserves the existing legacy path. Supplying it selects only the canonical reader; invalid/missing mappings or facts raise stable `CanonicalReadError` codes and never trigger legacy fallback. Nonempty `extra_facts` and a `share_count` override are rejected in this mode to prevent mixed financial sources. Stage 5 requires the approved company fiscal calendar and uses its month to validate YTD identities. The Stage 5 ordinal used internally to preserve Jalali sorting is not a database period ID. Stage 5's existing numeric context conversion occurs only after fact metadata matches the explicit contract; the adapter performs no unit, currency, scale, or Jalali-to-Gregorian conversion. The current canonical schema has no share-history bridge, so weighted shares remain missing in canonical mode; EPS from share-based forecast output may consequently remain unavailable. Stage 4 inputs remain a separate caller-provided boundary.

`src/kpi/canonical_adapter.py` defines the opt-in Stage 6 loader and adapter. Its exact Stage 6 input boundary is `frozenset({'nii', 'nim', 'loan_growth', 'deposit_growth', 'npl'})`. Unsupported keys are rejected with `CANONICAL_STAGE6_INPUT_KEY_UNSUPPORTED` before incomplete-map validation; mappings must then contain exactly those five keys. Bindings declare caller-selected metric IDs, temporal metadata, exact unit/currency/scale, dimensions, and Jalali report-end. Duplicate metric-period assignments, invalid binding metadata, output-period mismatches, and cross-company rows are rejected. The adapter reads `PERIODIC_FINANCIAL` only, requires a BANK company, validates each selected duration fact against the approved company fiscal-start month (including Jalali month-end and YTD duration), preserves integer values, canonical period IDs, and report-version references, and marks absent/null inputs missing rather than zero. It introduces no aliases, unit conversions, inferred identities, or calculated metrics. Existing `KPIEngine` formulas are invoked unchanged, and the caller supplies the runtime KPI output period ID and Jalali end explicitly.

Owner-provided `zErrors.md` results were used to correct fixtures, validation expectations, and the Stage 6 key boundary. Review of `test_stage5_forecast.py` confirms existing production-path coverage for legacy Stage 5 facts, Stage 4 provenance, share history, and no database writes. Review of `test_stage2_kpis.py` confirms existing KPI formula and quality-propagation coverage; neither suite required changes. `load_canonical_financial_facts()` retains its exact report-type filter and existing PIT cutoff/version-quality selection. Neither default Stage 5 nor default Stage 6 behavior was switched.

## Tests and owner validation

Owner previously ran the following focused command on Windows / Python 3.12.9 / pytest 9.1.1:

```powershell
pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
```

The earlier four-suite owner run reported **45 passed in 8.86s**. The latest owner run in `zErrors.md` ran all six suites and reports **370 passed**. Its output ends with a truncated duration (`in 7.`), so no runtime is recorded here. This latest run includes the corrected cross-fact YTD test and the broader Stage 5 forecast / Stage 2 KPI compatibility suites.

The six-suite owner run verifies the current adapter/query/writer tests and the broader Stage 5 forecast / Stage 2 KPI compatibility suites. DB-IMPL-002 remains PARTIAL pending review of caller-provided production BANK metric bindings/approvals. Canonical share-count history is also not implemented.

Owner rerun command:

```powershell
pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py src/tests/test_stage2_kpis.py
```

## Remaining gates and non-changes

DB-IMPL-002 remains PARTIAL despite the 370/370 owner result, pending review of caller-provided production BANK metric bindings/approvals. The explicit Stage 5/6 read contracts, exact five-key Stage 6 boundary, fail-closed opt-in, PIT/provenance behavior, missing/zero semantics, runtime-only quarter derivation, and unchanged KPI formulas are implemented. No production metric mapping is included. Canonical share-count history is not yet available to Stage 5. No schema, migration, data, workflow, or formula changes were made; `WORKFLOW_RULES.md` and stored data remain untouched.

## Repository caller and production-mapping readiness audit ? 2026-11-29

**Status remains PARTIAL.** Static scan found no in-repository production caller of exported `generate_forecast()` or `calculate_stage6_kpis_from_canonical()`. `src/forecast/__init__.py` exports the Stage 5 function; its service defaults to legacy mode and selects canonical only when a caller supplies `canonical_metric_bindings`. The canonical Stage 6 adapter invokes unchanged `KPIEngine` internally; no UI, CLI, scheduled job, API route or application shell calls the adapter. The public Python API could still have external consumers; this checkout cannot prove otherwise.

| Caller/function | Mode and selection | Mapping supply / workflow status |
|---|---|---|
| External caller -> `src/forecast/service.py::generate_forecast` | Legacy if mapping omitted; canonical if explicit mapping passed. | No production caller or binding supplied in repo. No reachable app workflow found. |
| `generate_forecast` -> `ForecastEngine.generate_forecast` | In-memory calculation after service selects facts and context. | Internal library call; no mode selection inside engine. |
| `src/kpi/canonical_adapter.py::calculate_stage6_kpis_from_canonical` -> `KPIEngine.calculate_all_kpis_for_company` | Canonical adapter performs approvals/PIT read, then invokes existing KPI formulas. | No production caller; no approved bindings. |
| `src/kpi/engine.py::calculate_all_kpis_for_company` / industry KPI methods | Existing caller-fed legacy KPI interface. | Tests and canonical adapter use it; no application shell found. |
| `load_stage5_input`, `load_canonical_financial_facts` | Explicitly called helpers; never self-select canonical mode. | Only internal call from Stage 5 service / Stage 6 adapter. |

### Required mapping readiness

No approved production BANK binding catalog or company-scoped canonical approvals were found in source. BANK catalogue/mapping reports are drafts/proposals; fixtures are synthetic. The prior owner result (370 passed) is regression evidence, not production mapping approval.

| Required key | Evidence and approval state | Exact missing mapping information |
|---|---|---|
| Stage 5 `REVENUE` | Adapter contract/tests only; no production caller. | Approved metric ID and BANK/company/report binding; exact source label, dimensions, unit/currency/scale; YTD identity and explicit additive declaration; fiscal calendar evidence. |
| Stage 5 `OPERATING_PROFIT` | Contract/tests only. | Same explicit metric/source metadata and approvals; no equivalence inferred. |
| Stage 5 `NET_PROFIT` | Contract/tests; service documents attributable-profit ambiguity. | Approved identity plus attributable-profit basis where EPS context requires it, exact dimensions/metadata and approvals. |
| Stage 5 `TOTAL_EQUITY` | Contract/tests only; must be INSTANT. | Approved metric/source identity and exact metadata/dimensions/company/report approvals. |
| Stage 6 `nii` | Exact five-key adapter contract/tests only. | Approved metric ID, explicit Jalali period end, dimensions, temporal semantics and exact unit/currency/scale. |
| Stage 6 `nim` | Contract/tests only; percentage-like input receives no conversion inference. | Approved identity, percentage unit/scale and dimensions, exact period. |
| Stage 6 `loan_growth` | Contract/tests only. | Approved growth definition/identity, unit/scale, dimensions, exact period. |
| Stage 6 `deposit_growth` | Contract/tests only. | Approved growth definition/identity, unit/scale, dimensions, exact period. |
| Stage 6 `npl` | Contract/tests only. | Approved NPL definition/identity and numerator/denominator semantics if relevant, unit/scale, dimensions, exact period. |

All keys also require approved company, report type, metric, unit/currency/scale, period and dimension references. Stage 5 duration inputs require explicit YTD additive evidence; equity is instant. Stage 6 accepts exactly `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`. No alias, unit conversion, dimension mapping, production approval or workflow was invented; missing remains distinct from zero, and formulas/legacy behavior remain unchanged.

**Owner input to close:** provide the evidence-backed approved mapping package for all nine keys (company/source report and header, canonical metric ID, units/currency/scale, dimensions, temporal/period basis, approval references, and fiscal/additivity evidence), and identify the real caller and point of canonical-mode selection. If these do not exist yet, DB-IMPL-002 remains blocked on their creation and approval. No safe integration gap could be closed without them. Agent did not run tests; 370-pass result remains owner-reported. DB-IMPL-002 remains **PARTIAL**.
