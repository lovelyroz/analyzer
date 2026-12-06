# Task 028 — G1/G2 Evidence Audit and Implementation Readiness

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Scope: BANK only  
Objective: Determine whether G1 (source unit/currency/scale → IRR) and G2 (BANK metric identity → Stage 5 key) can be resolved from existing authoritative evidence, and identify the exact remaining owner decisions.

## 1. Mandatory rules

- Inspect the current repository files. Do not rely on stale reports or old snapshots.
- Current production code and its tests take precedence over outdated documentation.
- Do not invent conversion factors, metric codes, metric IDs, financial meanings, or approval scopes.
- Do not generalize FX conversion rules to financial statements.
- Distinguish explicit owner-approved decisions from proposed contracts, production evidence, and synthetic test fixtures.
- Do not modify any file, including protected files.
- Do not run tests, scripts, application code, linters, benchmarks, Git commands, database operations, or migrations.
- Do not access the operational database.
- Do not change task statuses or dashboard percentages.
- Return findings directly in your response. Do not write to `reply.md`.

## 2. G1 — Source unit/currency/scale conversion

Inspect at minimum:
- `src/forecast/canonical_adapter.py`
- `src/forecast/canonical_queries.py`
- `src/ingestion/canonical_writer.py`
- `src/models/canonical.py`
- `database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`
- `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md`
- Existing BANK template contracts, extraction standards, and owner decisions.

Search the entire repository for actual evidence of:
- Rial, Toman, IRR, million, billion, unit, share, and other source scales.
- Source unit/currency/scale combinations used in real BANK financial templates.
- Existing approved unit, currency, or scale identities and their approval scopes.
- Any existing exact conversion policy applicable specifically to BANK financial facts.

Produce a table with:
`Metric/Source context | source_unit | source_currency | source_scale | target | exact factor | evidence location | evidence class | approval status`

For every proposed conversion, explicitly establish:
1. Whether the source value is already in Rial or another unit.
2. Whether the scale is explicit and unambiguous.
3. Whether the factor is exact and supported by authoritative evidence.
4. Whether the rule applies to all BANK metrics or only a defined subset.
5. The required order of multiplication, ROUND_HALF_UP, and int64 validation.
6. Whether source decimal provenance remains exact.

Do not reuse the FX Toman-to-Rial factor unless an independent BANK financial-source decision explicitly authorizes it.

## 3. G2 — BANK metric identity to Stage 5 key

Inspect:
- `src/forecast/canonical_adapter.py`
- `src/forecast/service.py`
- `src/forecast/schema.py`
- `src/forecast/queries.py`
- `src/models/normalized.py`
- `src/models/canonical.py`
- Existing Stage 5 metric definitions and tests.
- `DB_DES_010` and all relevant BANK metric/financial statement contracts.

The four current Stage 5 keys are:
- `REVENUE`
- `OPERATING_PROFIT`
- `NET_PROFIT`
- `TOTAL_EQUITY`

For each key, identify authoritative evidence for:
- Exact stable `FinancialMetric.metric_code`.
- Financial definition and inclusion/exclusion rules.
- FLOW versus STOCK and INSTANT versus DURATION.
- YTD/STANDALONE treatment and approved aggregation.
- Statement/report type applicability.
- Dimensions and consolidation scope.
- Whether the mapping is universal across BANK companies or requires narrower scope.
- Required approval identity and scope.

Explicitly determine whether the existing `CanonicalIdentityBinding` approves only external metric identity → internal metric ID, or also authorizes the separate Stage 5 key association. Do not conflate these two approvals.

Produce a table:
`Stage5 key | candidate metric_code | financial meaning | temporal contract | dimensions | report scope | evidence | evidence class | approval status`

Synthetic test fixtures such as `BANK_REV`, `BANK_OP`, `BANK_NET`, and `BANK_EQ` must not be treated as production approvals.

## 4. Code-level gap verification

Verify against the current source:
- Whether G1 currently validates only tuple consistency or actually converts values.
- Whether G2 currently validates only the active approved BANK metric identity or also validates the semantic Stage 5 association.
- Whether any safe, bounded implementation can be completed without owner decisions.
- Whether the current Canonical Forecast path can expose numerically or semantically incorrect values if caller-supplied bindings are wrong.
- What exact fail-closed protection is currently present and what is still missing.

Do not change code.

## 5. Required final report

Return these sections:

A. Executive conclusion: G1 and G2 separately — RESOLVED, PARTIALLY RESOLVED, or OWNER DECISION REQUIRED.

B. Evidence tables with exact repository paths and relevant symbols/sections.

C. Explicit list of decisions already approved by the owner and decisions that are merely proposed or inferred.

D. Exact remaining owner decisions, consolidated into the smallest possible decision sheet. Avoid asking questions whose answers already exist in authoritative evidence.

E. Safe implementation plan divided into:
- Work that can be implemented now without domain assumptions.
- Work that must wait for explicit owner approval.
- Tests required after implementation (describe only; do not run them).

F. Exact files that a future implementation task would need to modify.

Do not claim G1 or G2 closed unless both the domain rule and its implementation/approval evidence are established.