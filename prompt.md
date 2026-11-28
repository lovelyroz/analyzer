# DB-IMPL-002 — Final Integration Review and Test Coverage

Repository: `analyzer`

Continue the existing DB-IMPL-002 implementation. This is an execution task, not a general audit. Avoid repeating completed work.

## Verified owner test result

The owner has run:

```powershell
pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
```

Result: **45 passed in 8.86s**.

The previous result of 3 failed / 42 passed is stale and predates the `CanonicalKPIInput` dataclass correction. Do not treat it as the current result.

## Required work

1. Review the complete Stage 5 canonical integration:
   - `canonical_adapter.py`
   - `canonical_queries.py`
   - optional canonical path in `forecast/service.py`
   - compatibility with existing forecast behavior.
   
2. Review Stage 6 canonical integration:
   - Confirm that exactly these five input keys are accepted:
     `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`.
   - Confirm unsupported keys are rejected.
   - Confirm existing KPI formulas and the legacy path remain unchanged.

3. Inspect the existing tests and close genuine coverage gaps:
   - Add a Stage 5 test for cross-fact period mismatch where each individual YTD period is valid, but the selected facts do not share the same Jalali start date.
   - Do not replace this test with an invalid fiscal-start test; they cover different conditions.
   - Review the integration coverage in `test_stage5_forecast.py` and `test_stage2_kpis.py`.
   - Add or correct tests only where a real gap or defect exists.

4. Fix any implementation defects discovered during this review. Do not weaken validation merely to make tests pass.

5. Update:
   - `database/reports/DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md`
   - The DB-IMPL-002 section and progress dashboard in `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, if justified by actual completed work.

## Strict constraints

- Do NOT run tests. The owner runs all tests locally.
- Do NOT modify `WORKFLOW_RULES.md`.
- Do NOT create migrations or modify database schemas or real database contents.
- Do NOT invent production BANK metric mappings or approvals.
- Do NOT introduce other industries into this task.
- Do NOT change KPI formulas.
- Do NOT mix canonical and legacy financial inputs.
- Do NOT introduce inferred metric equivalences, unit conversions, or persisted calculated values.
- Preserve missing versus zero semantics, PIT/version selection, provenance, and Jalali period identity.
- Keep standalone-quarter derivation runtime-only.

## Deliverables

1. Implement the necessary fixes and test additions.
2. Provide a precise list of changed files and explain each substantive change.
3. Identify which DB-IMPL-002 requirements are now fully satisfied and which remain open, with concrete reasons.
4. Provide the exact PowerShell command for the owner to run the relevant test suites.
5. Report test names added or modified, but do not claim tests passed because you must not run them.

Prioritize completing the task in one pass. Do not ask the owner questions about technical decisions; make safe technical decisions within the approved constraints.