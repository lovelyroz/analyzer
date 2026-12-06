# Task 027 — Resolve G6: Canonical Weighted-Share Target Period

## Objective

Remove the unsafe dependency of Canonical Forecast weighted-share calculations on a Legacy `FinancialPeriod` row.

Current issue:
`src/forecast/canonical_adapter.py` still obtains the weighted-share target window through a Legacy `FinancialPeriod` identified by `forecast_period_id`.

A valid but mismatched Legacy period can silently produce an incorrect weighted-share window for a Canonical target period.

Implement an explicit Jalali target-period range for Canonical mode.

## Required behavior

1. Canonical mode must receive an explicit target-period start and end in Jalali calendar terms.
2. Validate that both dates are valid and that start is not after end.
3. Use this explicit range for Canonical weighted-share calculations.
4. Do not read `FinancialPeriod` to determine the Canonical target-period window.
5. Do not silently fall back to a Legacy period if Canonical dates are missing or invalid.
6. Preserve existing Canonical PIT rules, share-history selection, provenance, and weighted-share calculation semantics.
7. Preserve the existing Legacy API and default behavior exactly. Do not introduce a breaking change to Legacy callers.
8. Do not modify financial formulas or invent a new share-count policy.
9. Reuse existing Jalali/date utilities where appropriate; avoid duplicate date-conversion implementations.
10. Keep the Canonical path opt-in.

## Required inspection

Inspect the current implementations and callers before editing:

- `src/forecast/canonical_adapter.py`
- `src/forecast/canonical_queries.py`
- `src/forecast/service.py`
- `src/forecast/schema.py`
- `src/forecast/queries.py`
- `src/core/jalali.py`
- `src/tests/test_canonical_stage5_adapter.py`
- `src/tests/test_canonical_share_history.py`
- `src/tests/test_stage5_forecast.py`
- Any additional direct callers found by repository search.

Do not assume old reports describe the current code. Current source and tests are authoritative.

## Required tests to add or update

- Canonical weighted shares use the explicit Jalali target range.
- A mismatched Legacy `FinancialPeriod` cannot affect Canonical weighted shares.
- Missing Canonical target dates fail closed.
- Invalid Jalali dates fail closed.
- Start date after end date fails closed.
- PIT cutoff and share-history provenance remain correct.
- Existing Legacy behavior remains unchanged.
- Existing Canonical callers are updated consistently.

Tests must be added to the appropriate existing test modules.

## Restrictions

- Do not run tests, scripts, application, linters, or benchmarks. The owner runs tests.
- Do not access or modify the operational database.
- Do not create or execute migrations.
- Do not change ORM/schema/database structures unless strictly unavoidable; if unavoidable, stop and explain why before making such a change.
- Do not modify `WORKFLOW_RULES.md`, `index.md`, `reply.md`, `zErrors.md`, `temp.md`, or either master working packet.
- Do not change task statuses.
- Do not perform Git operations.
- Do not change G1/G2 mappings, conversion factors, approvals, or financial metric definitions.
- Do not change the Legacy Forecast path.

## Deliverables

Implement the smallest safe code change and corresponding tests.

Return:
1. Exact list of changed/new files.
2. Concise explanation of the API change for Canonical mode.
3. Explanation of why Legacy behavior is unchanged.
4. Test names added/updated (do not run them).
5. Any remaining limitation or blocker.

Save modified files in the workspace using their original relative paths. Do not write a long report or modify project documentation.