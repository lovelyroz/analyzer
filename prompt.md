# Work Package 1 — Final Gap Closure

Continue the existing Canonical Version Lifecycle stabilization work.

The previous implementation and its 66 passing tests are the starting point. Do not restart the package, rewrite completed functionality, or spend time reviewing historical reports.

Your task is to resolve the remaining concrete correctness gaps below, add regression tests, and run the relevant test suites.

## 1. Enforce exactly one supersession root per report

Inspect:

- `src/ingestion/canonical_writer.py`
- `src/forecast/canonical_queries.py`

The current lineage validation detects forks and cycles but does not reject multiple independent roots.

This permits a report to contain disconnected version chains.

Required behavior:

1. A report with no versions may accept its initial root version.
2. Once a report has a version, a new version must identify its valid predecessor.
3. A second independent root must be rejected.
4. Persisted reports containing multiple roots must fail closed in PIT.
5. Existing fork and cycle validation must remain intact.
6. A disconnected chain must not be accepted merely because it has no fork or cycle.
7. Ensure the validation is scoped to the correct report.

Use a stable, specific error code for multiple roots or disconnected lineage.

Add regression tests for:

- Creating a second root through the writer.
- Reading a report with two persisted roots through PIT.
- A valid single-root multi-version chain.
- Existing root, fork, and cycle behavior.

Do not assume that ranking by audited/restated/publication time makes disconnected roots valid.

## 2. Harden correction snapshot identity resolution

Inspect `_validate_correction_snapshot` in `canonical_writer.py`.

The current predecessor fact query uses inner joins to period and dimension-set tables. This can hide corrupted or unresolved predecessor identities.

Required behavior:

1. A predecessor fact with a missing or unresolved period must be rejected.
2. A predecessor fact with a missing or unresolved dimension set must be rejected.
3. An identity from another company must be rejected.
4. No predecessor fact may disappear silently from the validation set.
5. Preserve the existing complete-snapshot rule.
6. Do not automatically copy old facts into the correction.
7. Do not introduce tombstones or fact deletion.

Use outer joins or an equivalent explicit completeness check where appropriate.

Add tests that corrupt the predecessor's period/dimension references in an isolated test database and verify that the correction is rejected without creating a new version.

If existing database constraints make a particular corruption impossible, document that exact limitation and test the nearest supported invalid state instead. Do not weaken production constraints.

## 3. Recheck the complete acceptance criteria

After these changes, perform a focused code-level check of the original package requirements:

- Writer identity and envelope validation.
- Correction snapshot completeness.
- Replay equivalence and conflict handling.
- Supersession lineage integrity.
- Transaction rollback and state consistency.
- PIT cutoff and publication-time behavior.
- Provenance consistency.
- Company/report scope isolation.
- No fallback to facts from older versions.
- No schema or migration changes.

Only report a criterion as PASS when the code and tests provide evidence for it.

Do not introduce speculative requirements or unrelated refactoring.

## 4. Tests

Run:

`python -m pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_queries.py`

Also run additional directly affected tests if necessary.

Do not delete, weaken, or bypass existing tests to obtain a passing result.

## 5. Scope restrictions

- No schema changes.
- No migrations.
- No production database access.
- No real-data changes.
- No tombstone or withdrawal mechanism.
- No unrelated file cleanup.
- Do not modify `temp.md` or `zErrors.md` unless a real active error requires it.
- Do not overwrite unrelated project instructions or historical records.

## 6. Handoff

Leave all code and test changes in the working tree for owner review.

Do not create commits. Do not amend, rebase, or otherwise alter Git history.

Report:

1. Exact implementation changes.
2. Files modified.
3. New regression tests.
4. Actual test commands and results.
5. Any remaining FAIL or BLOCKED acceptance criteria.
6. Current Git working-tree status.

Do not stop after a review report. Implement the fixes and validate them.