# Stage 7 — Parallel Implementation Batch S7-IMPLEMENT-064
## Objective: Close the remaining independently implementable work in Tasks 029 and 030

Repository: `lovelyroz/analyzer`

You are assigned exclusively to Stage 7. Do not modify Database, ingestion, recovery, or database master-packet files.

This is an implementation assignment, not another architecture-review or status-report exercise.

## 1. Mandatory first step — read current state

Read:
- `reply.md`
- `STAGE7_MASTER_WORKING_PACKET.md`
- The current detailed specifications and implementation files referenced by Tasks 029 and 030.
- Relevant tests and existing contracts before changing code.

Treat source code and tests as the source of truth. Do not rely on stale progress notes.

Identify the exact remaining acceptance criteria for:
- Task 029 — S7-T007
- Task 030 — S7-T008

Do not reopen completed criteria or redo previous work.

## 2. Primary implementation objectives

### A. Task 029 — S7-T007

Implement the remaining independently implementable safeguards around dated parameters and point-in-time integrity.

Prioritize:
1. Runtime validation of `effective_from` and prevention of unauthorized backdating.
2. Immutable model-version identity for material parameter changes.
3. Validation that parameter changes cannot silently rewrite historical valuation inputs.
4. Explicit rejection of incomplete or contradictory temporal metadata.
5. Regression tests proving that historical observations retain their original effective parameter vintage.

Do not fabricate historical vintages, calibration evidence, validation evidence, or Benchmark P/E provenance.

If a criterion requires missing external evidence or an owner-approved data contract, preserve it as BLOCKED with a precise explanation. Do not create synthetic production evidence to force closure.

### B. Task 030 — S7-T008

Implement remaining safe, independently testable portions of the valuation-driver and OA1.5 contract.

Prioritize:
1. Inspect the latest Task 024 / T015 implementation and its actual input contract.
2. Identify the complete historical input set that OA1.5 can legitimately consume.
3. Implement only the missing integration or validation that is supported by existing contracts.
4. Add tests for missing, duplicated, incompatible, and temporally mismatched inputs.
5. Ensure unsupported or incomplete inputs fail closed rather than producing plausible-looking valuation results.

Do not invent sector-specific formulas or driver values. Where an approved formula or evidence is absent, keep that portion explicitly BLOCKED.

Do not bypass the EPS metric-code mapping or temporal-pairing requirements of Tasks 023 and 024.

## 3. Engineering requirements

- Prefer cohesive implementation batches over isolated cosmetic changes.
- Reuse existing architecture and naming conventions.
- Avoid unnecessary refactoring.
- Add focused regression tests for every behavior changed.
- Do not weaken, delete, or bypass existing tests.
- Do not introduce hardcoded production data, fabricated provenance, or fabricated historical observations.
- Do not modify the operational database or run migrations.
- Do not run pytest. The owner will execute tests manually.
- Do not commit, push, or modify Git history.

## 4. Task status and documentation

Update `STAGE7_MASTER_WORKING_PACKET.md` based on actual implementation and test coverage.

For each affected criterion:
- Mark DONE only when implementation and corresponding tests exist.
- Mark PARTIAL when only part of the acceptance criterion is implemented.
- Mark BLOCKED when an external contract, approval, or evidence is missing.
- Update task-level progress percentages using the actual criterion count.
- Reconcile the dashboard and task register so their PARTIAL/BLOCKED counts agree.

Do not inflate progress merely because code was added.

Update `reply.md` with a concise handoff containing:
- Batch ID: `S7-IMPLEMENT-064`
- Files changed
- Implementation completed
- Tests added (not executed)
- Exact pytest commands for owner execution
- Test expectations and any known limitations
- Task 029 / 030 criterion-level status changes
- Remaining blockers and the precise missing dependency

Keep `reply.md` Stage 7-only. Do not add Database findings.

## 5. Scope protection

Do not modify:
- Database Master Packet or Database reports
- `database/` or database-related implementation
- Task 031's DONE status unless new direct evidence proves it incorrect
- Task 023/024 contracts without an explicit dependency-driven need

Do not claim production end-to-end integration unless a real caller and execution path are demonstrated.

## 6. Completion standard

Return modified files in their original repository paths.

The batch is complete only when:
1. At least one genuine implementation or test improvement has been delivered, or every remaining item is shown to be blocked by a specific missing dependency.
2. The Master Packet reflects the actual state.
3. `reply.md` contains a complete, concise handoff.
4. No Database files have been touched.

Do not stop after analysis or a list of recommendations. Implement the safe work in this batch and report exact results.