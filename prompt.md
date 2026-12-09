# PROMPT — STAGE 7 CONSOLIDATED IMPLEMENTATION PACKAGE
## S7-PARALLEL-058 — Historical Forward P/E, Complete Input Sets, Market-Date Alerts & Industry P/E Isolation

### 1. Project scope

Work exclusively in the `lovelyroz/analyzer` repository.

This is an implementation task, not a review-only task. Handle the related Stage 7 requirements below as one coherent package. Inspect shared code and contracts once, identify existing coverage, and implement all safely actionable changes together.

**Primary objective:** strengthen the historical Forward P/E and relative valuation path without inventing missing financial inputs, provenance, temporal evidence, completeness rules, or valuation formulas.

### 2. Task coverage

Work across these Stage 7 tasks:

- Task 022 — S7-T013: Same-company historical Forward P/E.
- Task 023 — S7-T014: Historical P/E from raw financial and market data.
- Task 024 — S7-T015: Latest complete input set.
- Task 025 — S7-T016: Market-price observation date alert.
- Task 026 — S7-T017: Remove Industry P/E from the active relative valuation path.
- Task 027 — S7-T018: Reject precomputed P/E without provenance.

Read the current task definitions and acceptance criteria from `STAGE7_MASTER_WORKING_PACKET.md`. Do not reinterpret or weaken them.

### 3. Required inspection

Inspect the relevant implementation and tests, including at least:

- `src/valuation/engine.py`
- `src/valuation/parameters.py`
- Relevant valuation input models, schemas, repositories, and caller paths.
- Relevant tests under `src/tests/`, especially Stage 7 valuation and market-price/date-related tests.
- `STAGE7_MASTER_WORKING_PACKET.md` — read-only.
- `WORKFLOW_RULES.md` — read-only.

Expand the inspection only when a concrete dependency requires it. Do not scan the entire repository without justification.

### 4. Implementation requirements

#### A. Same-company historical Forward P/E — Task 022

1. Ensure historical Forward P/E observations used for relative assessment belong to the same company as the current valuation.
2. Keep current Forward P/E, historical observations, supported historical statistics, and relative assessment logically separate.
3. Do not substitute Industry P/E for the company's historical series.
4. Preserve observation dates and any provenance already supplied by the caller.
5. Do not fabricate missing historical observations, publication dates, availability dates, or provenance.
6. If a supported caller already supplies a same-company historical series, implement or strengthen its validation and use without waiting for unrelated future source integrations.

#### B. Raw-data historical P/E and provenance — Tasks 023 and 027

1. Inspect whether any active path accepts a precomputed numeric P/E series as if it were verified historical input.
2. Where a numeric P/E is accepted without the underlying financial/market observations and required provenance, reject it or fail closed, consistent with existing project error conventions.
3. Do not create a new provenance contract by guessing field names or semantics.
4. Where the existing contracts already expose sufficient raw inputs, calculate the supported P/E at runtime from those inputs.
5. Keep fiscal-period date distinct from publication date, availability date, market observation date, and ingestion date.
6. Do not claim point-in-time validity merely because a market observation date or ingestion timestamp exists.
7. Add negative regression tests for unsupported precomputed P/E inputs, but only where the current contract makes the expected rejection unambiguous.

#### C. Latest complete input set — Task 024

1. Inspect existing input-set selection and completeness logic.
2. Ensure that any implemented selection does not mix companies, fiscal periods, source identities, or forecast versions.
3. Use only completeness criteria already defined by an authoritative contract.
4. If the existing contract supports it, select the latest complete valid set rather than combining partial observations from different sets.
5. If a newer set is incomplete and an older complete set is selected, expose the actual selected data date and the supported alert/missing-input information.
6. If completeness cannot be determined from existing contracts, do not invent a definition. Keep that part blocked and document the exact missing contract.

#### D. Market-price observation date — Task 025

1. Inspect the existing market-price selection and alert implementation before changing anything.
2. Confirm that the active path selects the latest eligible market-price observation on or before the Jalali analysis date, where the current contract supports this.
3. Preserve and report the actual selected observation date.
4. If the selected observation date differs from the analysis date, ensure that the supported alert communicates both dates.
5. If no eligible observation exists, fail closed unless an existing explicit owner-approved rule says otherwise.
6. Do not treat trade date, ingestion date, publication date, and availability date as interchangeable.
7. Avoid duplicating existing correct implementation or tests. Improve only demonstrated gaps.

#### E. Industry P/E isolation — Task 026

1. Ensure Industry Forward P/E and Industry TTM P/E do not influence:
   - cheap/expensive relative assessment;
   - the active Target P/E selection hierarchy.
2. Legacy industry fields may remain available as metadata if required for compatibility, but they must not influence active decisions.
3. Add or strengthen regression tests demonstrating that changes to Industry P/E cannot change the active Target P/E or same-company historical relative assessment.
4. Preserve all valid company-specific valuation behavior.

### 5. Testing requirements

Add or consolidate focused regression tests covering all safely implementable requirements above.

Prefer a coherent test group over multiple tiny, overlapping test additions.

At minimum, cover where the existing contracts permit:

- Cross-company historical-series rejection.
- Separation of current and historical Forward P/E.
- Industry P/E independence from active valuation decisions.
- Precomputed P/E rejection when required raw evidence/provenance is absent.
- Latest eligible market-price observation selection.
- Explicit date-mismatch alert.
- Fail-closed behavior when no eligible market-price observation exists.
- Complete-set selection and no cross-set mixing, but only if completeness is already contractually defined.

Do not weaken, delete, or rewrite existing tests merely to make the new implementation pass.

### 6. Hard boundaries

- Do not run pytest or any tests.
- Do not run scripts, linters, benchmarks, the application, migrations, or database operations.
- Do not modify any database or operational data.
- Do not change unrelated modules or refactor unrelated code.
- Do not invent financial formulas, thresholds, historical observations, provenance, publication/availability timestamps, or completeness rules.
- Do not claim full point-in-time correctness without the necessary evidence and temporal contract.
- Do not update `STAGE7_MASTER_WORKING_PACKET.md`.
- Do not edit `reply.md`; it is the reporting destination only.
- Do not edit `zErrors.md`; historical entries are not a task list.
- Do not commit, push, or perform Git operations.

### 7. Work strategy

1. Inspect the relevant shared code and contracts once.
2. Identify existing implementation and tests before changing anything.
3. Implement all clearly supported improvements across Tasks 022–027 in one coherent pass.
4. Add the corresponding regression tests in the same pass.
5. Keep unsupported requirements explicitly blocked rather than simulating compliance.
6. Review the final diff for accidental scope expansion and compatibility problems.
7. Return the complete modified files using their original repository-relative paths.

### 8. Required report in `reply.md`

Append a report with this exact structure:

**A. Files inspected**
- List each file and whether it was read-only or modified.

**B. Implementation completed**
- Group changes by Tasks 022–027.
- Identify the exact functions/classes changed.
- Explain the behavioral difference, not just the file changes.

**C. Regression tests added or changed**
- List test names and the behavior each verifies.
- State clearly that tests were NOT run.

**D. Existing coverage reused**
- Identify requirements already correctly implemented and explain why no duplicate changes were made.

**E. Remaining blockers**
For every blocked requirement, specify:
- Task number and acceptance criterion.
- Exact missing source, contract, provenance, or owner decision.
- Why implementation without it would require an unsupported assumption.
- What evidence or decision would unblock it.

**F. Task-level completion assessment**
For each of Tasks 022–027, report:
- Implemented acceptance criteria.
- Criteria still blocked.
- Whether the work provides new evidence for changing the Master Packet status.
- Do not declare a task DONE merely because code or tests were added.

**G. Manual test command**
Provide one consolidated pytest command covering the relevant modified and directly dependent test files. Do not execute it.

**H. Final change list**
List every modified file with its repository-relative path. Do not include files that were only inspected.

### 9. Completion standard

The assignment is complete only when all safely actionable implementation and regression-test changes across this package have been made, the final diff is reviewed, and the report is appended to `reply.md`.

A review-only response is not acceptable. Conversely, unsupported provenance or completeness requirements must remain blocked rather than being implemented through invented assumptions.