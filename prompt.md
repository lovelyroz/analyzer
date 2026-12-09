# PROMPT S7-REMED-004 — Strengthen Effective-Dated Parameter Registry Regression Tests

## Repository and scope
Repository: `lovelyroz/analyzer`  
Branch: `master`  
Work exclusively within this repository.

## Objective
Strengthen regression coverage for the Stage 7 effective-dated parameter registry, as supporting work for:

- `029 · S7-T007 — D9/PIT and dated parameters`

This is an implementation task focused on tests. Do not perform an audit-only pass.

## Exact permitted files

1. `src/tests/test_stage7_valuation.py` — permitted to modify.
2. `src/valuation/parameters.py` — read-only; inspect the implementation and its existing public contract.
3. `STAGE7_MASTER_WORKING_PACKET.md` — read-only; use it to understand Task 029 and its limitations.
4. `WORKFLOW_RULES.md` — read-only; follow the repository workflow.

Do not inspect additional files unless a specific dependency is essential. If so, explain why in the final report before expanding scope.

## Required implementation

Inspect the existing tests first and identify missing regression coverage for the following behaviors of `resolve_parameter_set_as_of` and the parameter registry:

1. An absent `as_of` instant must fail explicitly; no current-value or Genesis fallback is permitted.
2. An undated Genesis version must never qualify for historical selection.
3. A future-effective version must never be selected for an earlier `as_of`.
4. When multiple non-overlapping dated versions exist, the newest version effective at or before `as_of` must be selected.
5. Two versions with the same effective instant must fail as ambiguous; registry order must not silently determine the result.
6. Equivalent timezone-aware instants must be compared consistently with the existing `normalize_datetime` contract.
7. The registry and its nested parameter values must remain immutable after construction; mutation of caller-owned input objects must not alter registered values.

Add focused tests for missing cases only. Avoid duplicating existing tests or creating redundant parametrizations.

If a test exposes a genuine defect in `parameters.py`, report the exact failing contract and propose the smallest correction. Do not modify production code under this prompt without first documenting why the correction is necessary and confirming that it does not introduce a new financial or temporal policy.

## Strict constraints

- Do not invent effective dates, historical parameter vintages, calibration evidence, or validation evidence.
- Do not assign dates to Genesis records.
- Do not claim that these tests establish historical validity or full PIT.
- Do not change financial formulas, thresholds, parameter values, model versions, or valuation behavior.
- Do not change migrations, database schema, models, application code, or other Stage 7 tasks.
- Do not modify `STAGE7_MASTER_WORKING_PACKET.md`; only the repository owner may update it.
- Do not modify `zErrors.md`, `index.md`, `WORKFLOW_RULES.md`, or any Database-track document.
- Do not run pytest, scripts, migrations, the application, linters, benchmarks, or Git commands. The repository owner runs tests.
- Do not commit, push, or perform Git operations.

## Completion requirements

1. Implement the missing regression tests in the permitted test file.
2. Preserve all existing tests and assertions.
3. Provide the exact pytest command for the owner to run:
   `python -m pytest src/tests/test_stage7_valuation.py -q`
4. Do not claim the tests pass; they have not been executed by you.
5. Append a concise report to `reply.md` containing:
   - Prompt ID: `S7-REMED-004`
   - Related Task: `029 · S7-T007`
   - Exact files inspected and changed
   - New test names and the behavior each covers
   - Any discovered implementation defect, or explicitly state none was found
   - Exact test command for the owner
   - Confirmation that no tests, scripts, migrations, application, lint, benchmark, or Git commands were run
   - Confirmation that no financial values, historical dates, database objects, or Master Packet statuses were changed

Return the modified files in their original repository paths.