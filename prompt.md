# S7-IMPLEMENT-065 — Task 029/030 Closure Engineering & Task 031 Final Audit

**Repository:** `lovelyroz/analyzer`  
**Branch:** `master`  
**Scope:** Stage 7 — Tasks 029, 030, 031  
**Objective:** Complete all legitimately closable acceptance criteria, implement missing safeguards, verify regression coverage, and produce an evidence-based closure disposition.

## 1. Mission and governing rules

Work directly against the current `master` branch. Before modifying anything, inspect the latest versions of:

- `reply.md`
- `STAGE7_MASTER_WORKING_PACKET.md`
- Task definitions and acceptance criteria for Tasks 029, 030, and 031
- Relevant Stage 7 design and implementation specifications
- Current valuation engine, parameter registry, benchmark disclosure, and associated tests
- Upstream dependencies, especially Tasks 023 and 024 and OA1.2, OA1.3, OA1.5

Use the latest owner-verification evidence recorded in the Master Working Packet. In particular, preserve the reported results:

- `test_stage7_valuation.py`: 124 passed
- `test_stage789_service_interface.py`: 4 passed

These are historical owner-run results, not permission to claim that new tests have been executed.

**Non-negotiable rules:**

1. Never fabricate historical observations, publication dates, availability timestamps, source mappings, calibration records, or provenance.
2. Never infer that a value was historically available merely because its effective date is earlier than the current date.
3. Do not silently convert missing evidence into a valid PIT claim.
4. Do not weaken existing validation, tests, or acceptance criteria to obtain a passing result.
5. Do not mark a task or criterion DONE without direct, traceable evidence.
6. Do not implement upstream contracts or decisions that have not been approved.
7. Do not alter unrelated Stage 7 or other-stage work.
8. Keep Task 031 DONE unless the audit discovers a concrete contradiction in its existing evidence.

## 2. Task 029 — S7-T007: Parameter history and effective-time evidence

Current recorded status: PARTIAL, 3/8.

Inspect the complete parameter lifecycle, including:

- `ParameterRecord`
- `ParameterSetVersion`
- Parameter registry and version-key validation
- Effective-date and availability-time semantics
- Historical retrieval and reproducibility
- Calibration/provenance evidence and associated tests

### Required work

A. Determine whether the current implementation can distinguish:

- Parameter effective date
- Parameter record creation/registration time
- Actual availability or publication time
- Evidence supporting historical availability

B. Inspect whether historical parameter retrieval can reproduce the parameter set that was genuinely available at a specified historical decision time.

C. If the existing approved data contract supports these semantics, implement the missing validation and traceability, with regression tests.

D. If the required historical evidence or approved contract does not exist, fail closed for the affected PIT assertion. Document the exact missing evidence and the acceptance criterion it blocks.

E. Do not manufacture historical vintages, calibration records, timestamps, or source evidence.

### Required outcome

Provide a criterion-by-criterion matrix for all 8 acceptance criteria:

- Existing evidence
- Code/test changes
- Verification evidence
- Remaining blocker
- Final disposition

Only close criteria supported by actual implementation and evidence.

## 3. Task 030 — S7-T008: Valuation drivers and benchmark/PIT integrity

Current recorded status: PARTIAL, 6/8.

This task requires particular attention to the existing legacy Historical P/E consumption path.

### A. Trace the complete Historical P/E path

Inspect the actual runtime flow from benchmark input through:

- Input parsing and validation
- Benchmark disclosure
- Historical P/E arrays
- Target P/E selection
- Valuation calculation
- Final output and provenance

Identify every path through which legacy numeric Historical P/E values can affect the active Target P/E or valuation result.

Do not limit the investigation to disclosure metadata or test fixtures.

### B. Resolve unsupported Historical P/E consumption

The latest evidence states that the system can still consume legacy numeric Historical P/E values as an active Target P/E basis even when company/period/source-version/observation-date/publication/availability linkage is not verified.

Determine and implement the safest behavior consistent with approved specifications.

Requirements:

1. Unsupported historical benchmark values must not be represented as PIT-verified.
2. Disclosure metadata alone is not a sufficient safeguard if unsupported values remain active in valuation.
3. Where the approved contract requires provenance that is absent, the affected value must be rejected, excluded, or cause a clear fail-closed outcome, as appropriate to the approved design.
4. Do not invent a replacement benchmark or silently substitute another valuation assumption.
5. Preserve valid, independently supported valuation paths.
6. Add regression tests proving that unsupported legacy numeric Historical P/E cannot silently enter the active valuation basis.
7. Add tests for missing, malformed, and incomplete provenance.
8. Verify that failure behavior is explicit and deterministic.

If a policy decision is not specified in approved documentation, do not invent one. Record the precise unresolved decision and leave the affected criterion open.

### C. Benchmark disclosure coverage

Inspect all three historical/industry P/E arrays and their disclosure behavior.

Verify that:

- Provenance claims reflect actual evidence.
- Missing company or period linkage is visible.
- Missing source version, observation date, publication time, or availability time is visible.
- `point_in_time_claim=false` is retained whenever PIT evidence is insufficient.
- No-target and missing-target cases fail closed as required.
- Disclosure and runtime consumption cannot contradict each other.

### D. Valuation-driver contract

Inspect the current V1 driver path, which currently supports EPS and TARGET_PE.

Determine whether sector-specific valuation drivers have an approved contract.

- Implement only approved driver definitions.
- Do not invent sector-specific formulas or mappings.
- Preserve explicit behavior for unsupported industries or missing drivers.
- Add tests for supported and unsupported driver cases.

### E. Upstream dependencies

Explicitly inspect the dependencies of OA1.2, OA1.3, and OA1.5, including Tasks 023 and 024.

For OA1.5, specifically verify whether the historical EPS source mapping and period basis have been approved and whether market-history observations contain publication/availability timestamps.

Do not create a substitute source mapping or synthetic historical observations.

### Required outcome

Produce an 8-criterion acceptance matrix with:

- Criterion ID and exact requirement
- Relevant implementation path
- Evidence and tests
- Changes made
- Upstream dependency
- Remaining blocker
- Final disposition

## 4. Task 031 — S7-T009: Architecture audit preservation

Current recorded status: DONE.

Perform a focused evidence audit:

- Verify that the existing architecture audit deliverable is present.
- Verify that its conclusions remain consistent with the current implementation.
- Identify any new contradiction introduced by the Task 029/030 work.
- Record any necessary correction to the audit evidence.

Do not reopen or downgrade Task 031 merely because Tasks 029 or 030 remain PARTIAL.

Do not rewrite the architecture audit without a concrete, documented reason.

## 5. Regression and implementation requirements

For every code change:

- Add focused regression coverage.
- Preserve existing public interfaces unless an approved specification requires a change.
- Avoid unrelated refactoring.
- Do not weaken existing assertions.
- Keep error handling explicit and deterministic.
- Ensure unsupported or incomplete evidence cannot be mistaken for validated historical data.
- Inspect the complete call path, not just individual helper functions.

Do not claim that tests passed unless their actual execution output is available.

Provide the exact commands for owner-run verification, including relevant existing suites and any new focused tests.

## 6. Documentation and repository updates

Update:

1. `reply.md` with the complete implementation and audit report.
2. `STAGE7_MASTER_WORKING_PACKET.md` with a dated, traceable implementation addendum.
3. Any implementation notes or test documentation that are directly affected.

The report must distinguish:

- Implemented
- Tested by the agent (only when actually executed)
- Tested by owner (only when owner output is available)
- Not tested
- Blocked by upstream contract
- Blocked by missing real-world evidence

Do not overwrite historical evidence. Append a dated addendum and preserve prior records.

## 7. Task status and dashboard rules

Current recorded dashboard:

- DONE: 36
- PARTIAL: 3
- OPEN: 5
- BLOCKED: 9
- Total: 53
- Completion: approximately 71%

Current task statuses:

- Task 029: PARTIAL, 3/8
- Task 030: PARTIAL, 6/8
- Task 031: DONE

Recalculate dashboard figures only if a task's status is legitimately changed under its full acceptance criteria.

Do not mark Tasks 029 or 030 DONE merely because code changes or tests were added. Do not change Task 031's status without direct contradictory evidence.

For every criterion left open, state the exact missing evidence, upstream approval, or implementation requirement.

## 8. Final response format

When finished, report:

1. Files inspected.
2. Files changed.
3. Runtime paths traced.
4. Implementation changes and rationale.
5. Regression tests added.
6. Tests actually executed and their exact results.
7. Owner-run commands still required.
8. Task 029: final criterion count and status.
9. Task 030: final criterion count and status.
10. Task 031: audit result and status.
11. Updated dashboard, if legitimately changed.
12. Remaining blockers and their upstream dependencies.
13. Git commit SHA(s), if changes were committed.

**Final instruction:** The objective is evidence-based closure, not a cosmetically improved dashboard. A criterion that lacks approved semantics, real provenance, or a reproducible verification path must remain open or blocked, with a precise explanation. Do not report success beyond what the repository and evidence actually establish.