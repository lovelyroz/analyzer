# Fix DB-IMPL-003 Final Test Failures

Review the latest owner test output in `zErrors.md`.

Result: 397 passed, 8 failed out of 405.

## Issue 1 — Timezone dependency

Seven failures are caused by:

`ModuleNotFoundError: No module named 'tzdata'`

The project already declares `tzdata` in `requirements.txt`.

- Verify the dependency declaration and installation assumptions.
- Do not replace `Asia/Tehran` with a fixed UTC offset; historical timezone rules must remain correct.
- Do not weaken or skip timezone tests.
- Keep the explicit, actionable error when timezone data is unavailable.
- Update documentation with the exact installation and test commands using the same Python interpreter.

The owner will install dependencies and rerun tests. Do not run tests yourself.

## Issue 2 — Stage 5 provenance ordering

One independent failure:

`test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts`

Expected final input reference source: `canonical_share_history`.

Actual final input reference source: `derived_from_normalized_financial_facts`.

Inspect `build_financial_context` and the Stage 5 input-reference assembly.

Fix the implementation so canonical share-history provenance is preserved in a stable, explicit position in the final result. Do not remove valid derived provenance and do not weaken the test merely to make it pass.

Add or adjust focused assertions to verify:
- Canonical share provenance is present.
- Derived financial provenance is also preserved.
- Canonical mode never reads legacy share history.
- The resulting ordering follows a documented, deterministic contract.

## Scope

- Do not modify `WORKFLOW_RULES.md`.
- Do not change Stage 5 formulas.
- Do not introduce legacy fallback.
- Do not run tests.
- Do not run migrations against the real database.
- Update `reply.md`, the DB-IMPL-003 report, and Master Packet §9.50.
- Keep DB-IMPL-003 PARTIAL until owner tests pass.
- Report exact files changed and the exact final test command.

Complete the provenance fix in this pass; do not create unnecessary design-only tasks.