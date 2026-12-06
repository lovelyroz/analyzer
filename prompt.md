# TASK 023 — Implement Safe Canonical Forecast Correctness Fixes

## Objective

Implement the source-level correctness fixes identified in Task 021/022 that do not require unresolved BANK business mappings.

The canonical Forecast adapter already exists. Do not recreate it or redesign the architecture.

Preserve:
- BANK-only canonical scope.
- Canonical path as explicit opt-in.
- Existing legacy Forecast path and public API compatibility.
- No canonical-to-legacy dual writes.
- No schema migrations or operational database operations.

## Initial files

1. `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md`
2. `database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`
3. `src/forecast/canonical_queries.py`
4. `src/forecast/canonical_adapter.py`
5. `src/forecast/service.py`
6. `src/forecast/schema.py`
7. `src/forecast/queries.py`
8. `src/models/canonical.py`
9. `src/tests/test_canonical_queries.py`
10. `src/tests/test_canonical_stage5_adapter.py`
11. `src/tests/test_stage5_forecast.py`

Inspect other files only if a concrete dependency requires them. State the exact path and reason before inspecting additional files.

## Work A — Fail-closed canonical version tie

Review the current version-ranking implementation in `canonical_queries.py`.

Implement the approved priority order:
1. Audited over unaudited.
2. Restated over initial within the same audit status.
3. Latest publication datetime.
4. Latest version number, only if this is an approved deterministic priority.

If two or more candidates remain tied on all approved business-priority fields, raise a stable ambiguity error.

Do not use `canonical_report_version_id` or another database surrogate ID to silently resolve a business-level tie.

Add focused tests for:
- A uniquely preferred version.
- An exact unresolved tie.
- A tie that is resolved by a legitimate higher-priority field.
- Preservation of PIT cutoff behavior.

Do not change the existing PIT rule.

## Work B — Preserve canonical value state and origin

The canonical ORM stores both `value_state` and `value_origin`. The current Forecast DTO does not preserve the complete pair.

Update the canonical query DTO and downstream adapter so both fields remain available through the read boundary.

Until an explicit BANK Forecast policy is approved, reject `ZERO_FALLBACK` from numerical Forecast inputs. Do not silently convert it into an ordinary reported zero.

Preserve:
- `REPORTED_VALUE`
- `REPORTED_NULL`
- `ZERO_FALLBACK`

A reported NULL must remain missing and must not be replaced with an older observation.

Do not modify ingestion or Writer behavior.

Add tests proving:
- `REPORTED_VALUE` remains eligible.
- `REPORTED_NULL` remains missing.
- `ZERO_FALLBACK` is rejected from numerical Forecast input.
- `value_origin` is preserved in the DTO and relevant provenance.

Do not invent a business policy that accepts fallback values.

## Work C — Correct canonical-derived provenance labels

In canonical mode, derived Stage 1 references must not be labelled as derived from `normalized_financial_facts`.

Review `_stage1_derived_context` and its callers in `service.py`.

Make the source attribution explicit and mode-aware:
- Legacy mode must retain its existing source label.
- Canonical mode must use a canonical-derived source label.
- Preserve the publication timestamps and source references used to derive the value.

Do not change the calculations themselves.

Add regression tests for both legacy and canonical source attribution.

## Work D — Correct legacy chronological period ordering

In `queries.py`, `load_financial_fact_periods` currently sorts period groups by numeric `period_id`.

Change the ordering so periods are chronologically ordered by `FinancialPeriod.end_date`, with a deterministic secondary key where needed.

Preserve the existing return tuple shape and public function signatures.

Ensure `load_financial_facts` still returns the latest eligible chronological period.

Add adversarial tests where:
- Period IDs do not follow chronological order.
- The latest period has a lower ID than an earlier period.
- Equal period-end dates are handled deterministically.
- PIT filtering remains unchanged.

Do not alter unrelated legacy query semantics.

## Work E — Regression coverage

Add or update focused tests for all four work items.

Tests must verify actual behavior and assertions, not merely function names.

Do not weaken existing assertions or delete existing tests to make the changes pass.

If a requested behavior conflicts with an existing test, report the conflict and explain it. Do not silently rewrite the expected business behavior.

## Explicitly out of scope

Do NOT implement or invent:
- BANK metric identity mappings.
- Unit/currency/scale conversion factors to IRR.
- Dimension aggregation or selection rules.
- EPS attributable-profit equivalence.
- A new canonical target-period contract for weighted shares.
- Production template or approval records.
- Any ORM schema or migration changes.

These remain separate acceptance gates.

## Strict execution restrictions

- Do not run tests, scripts, application commands, linters, or benchmarks.
- Do not access or inspect any operational database.
- Do not run migrations or schema operations.
- Do not perform Git operations.
- Do not modify any task status or dashboard percentage.
- Do not modify `WORKFLOW_RULES.md`, `index.md`, `reply.md`, `zErrors.md`, `temp.md`, `STAGE7_MASTER_WORKING_PACKET.md`, or `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.
- Do not modify the two Task 022 planning/contract documents.
- Do not claim tests pass.

## Deliverables

1. Implement the changes in the smallest justified set of files.
2. Add focused regression tests without executing them.
3. Return only modified/new files, preserving their exact repository-relative paths, in a ZIP archive.
4. Provide a concise report listing:
   - Each changed file and reason.
   - Each new test and the behavior it verifies.
   - Any unresolved issue or conflict.
   - Explicit confirmation that no tests/scripts were run and no database, migration, or Git operation was performed.

Do not modify unrelated files.