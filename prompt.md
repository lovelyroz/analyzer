# PROMPT S7-IMPLEMENT-056 — Task 056 · S7-T028
## Replace Forecast Persistence Tests with Runtime-Only Regression Coverage

**Repository:** `lovelyroz/analyzer`  
**Local path:** `D:\winprojects\analyzer`  
**Branch:** `master`  
**Task:** `056 · S7-T028`  
**Type:** Implementation + regression-test replacement  
**Priority:** Continue Stage 7 Forecast persistence remediation.

### 1. Verified context

Task 055 has been reported DONE.

The latest owner-reported test result for Task 055 is:

`43 passed in 11.20s`

Task 055 introduced:
- Migration 18 for clean lineage.
- Migration 19 for legacy-v9 lineage.
- Safe removal of `forecast_input_refs` and `forecast_versions`.
- Fail-closed handling of external FK/view/trigger dependencies.

Do not redo Task 055. Inspect its current implementation and tests only as needed to build correct Task 056 coverage.

The architectural decision is that Forecast outputs are runtime objects, not persisted database records. Source/input data and their provenance must remain available and must not be deleted.

### 2. Your implementation objective

Replace obsolete tests that expect Forecast output persistence with meaningful regression tests proving the new architecture.

This is an implementation task. Do not stop after inspection or produce only recommendations.

### 3. Required work

**A. Find obsolete persistence expectations**

Inspect the relevant test files and identify tests that still require:
- `ForecastVersion` persistence;
- `ForecastInputRefModel` persistence;
- Forecast repository save/load behavior;
- database records for generated forecasts or scenarios;
- persistence-specific APIs or assumptions that conflict with the runtime-only architecture.

Search the test suite sufficiently to identify all active conflicting expectations. Do not delete tests indiscriminately.

**B. Replace them with runtime-only tests**

Add or revise tests to prove:

1. Forecast generation returns the expected `CompanyForecastResult` in memory.
2. Runtime conversion to `ForecastRecord`/records preserves the required forecast values and input provenance.
3. Running the Forecast generation path does not insert Forecast output records into the database.
4. No Forecast output persistence tables exist after the relevant final migration.
5. No repository, save API, or hidden persistence side effect is required by the runtime path.
6. Existing source/input records remain present and readable after Forecast generation.
7. Existing input provenance and PIT-related runtime behavior remain covered.
8. Downstream Stage 6, Stage 7 and Stage 9 contracts continue to accept runtime Forecast objects without requiring persisted Forecast IDs or rows.

Use the real service/API paths where existing fixtures and dependencies permit. Do not manufacture an application-level E2E caller and claim that it represents a real production caller.

**C. Migration integration coverage**

Use the migration behavior introduced by Task 055.

Tests must verify that the final schema after the appropriate clean and legacy-v9 migration paths has no:
- `forecast_versions`
- `forecast_input_refs`

Also verify that source/input tables and their sentinel data remain intact and readable.

Do not duplicate all Task 055 migration tests unnecessarily. Add only the integration coverage needed to prove the Task 056 architecture contract.

**D. Preserve meaningful coverage**

- Do not weaken assertions just to make tests pass.
- Do not remove tests without a meaningful replacement.
- Do not remove PIT/provenance tests.
- Do not alter forecast formulas, valuation calculations, business rules, or production behavior unless a specific defect blocks the required contract; if so, explain it and keep the change minimal.
- Avoid broad refactoring and unrelated cleanup.

### 4. Files and scope

Start with the relevant files, including as appropriate:

- `src/tests/test_stage5_forecast.py`
- `src/tests/test_stage6_production_pipeline.py`
- `src/tests/test_stage789_service_interface.py`
- `src/tests/test_stage1_database_integrity.py`
- `src/tests/test_migration_12_constraints.py`
- `src/forecast/schema.py`
- `src/forecast/service.py`
- `src/evaluation/pipeline.py`
- `src/valuation/service.py`
- `src/decision/service.py`
- `src/migrations/runner.py`

Inspect other files only when a concrete dependency or obsolete persistence expectation requires it. Do not assume this list is exhaustive.

### 5. Safety and workflow constraints

- Do not run pytest or any other tests. The owner will run them.
- Do not run the application, ingestion, migrations, scripts, linters, or benchmarks.
- Do not open, inspect, modify, migrate, or otherwise access the operational database.
- Use isolated synthetic/in-memory SQLite fixtures only in the test code.
- Do not create or alter real user data.
- Do not perform Git operations, commit, push, or change branches.
- Do not edit `STAGE7_MASTER_WORKING_PACKET.md`; the owner/assistant will update the authoritative task status after reviewing your result.
- Do not edit `WORKFLOW_RULES.md`, `index.md`, `zErrors.md`, or `temp.md`.
- Do not edit `reply.md` until implementation is complete; then append a concise factual report for this prompt without deleting or rewriting prior reports.
- Do not modify Database Master Packet or DB-DES documents.

### 6. Required deliverables

Make the actual test-code changes and return:

1. Exact list of modified files.
2. For each modified test file, the obsolete persistence assumptions removed and the replacement assertions added.
3. Mapping from each Task 056 acceptance criterion to the exact test function(s).
4. Confirmation that PIT/input provenance coverage remains present, with test names.
5. Confirmation that source/input sentinel data is asserted to remain intact.
6. Exact pytest command(s) for the owner to run.
7. Any acceptance criterion that remains unproven, with a precise explanation.
8. Confirmation that you did not run tests, scripts, migrations, the application, or access the operational database.

### 7. Completion rule

Do not mark Task 056 DONE merely because obsolete tests were removed.

Recommend DONE only if all required runtime-only, no-persistence, final-schema, source-preservation, and PIT/provenance assertions are implemented and traceable.

If a criterion cannot be covered safely or accurately, report it as PARTIAL with the exact gap. Do not invent evidence or claim tests passed.

**Begin implementation now.**