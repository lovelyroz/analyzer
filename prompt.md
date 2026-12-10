# Integrated Completion Batch — DB-ING-006 + DB-ING-003
## Objective: Close Database Master Packet Tasks 033 and 016

You are working exclusively inside the `lovelyroz/analyzer` repository.

Your assignment is to **complete the remaining implementation work for both tasks in one integrated execution batch**, with the explicit objective of closing both tasks in `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.

This is an implementation assignment, not an audit-only assignment.

## 1. Scope and task identity

Work only on these two Database Master Packet tasks:

- **Task033 — DB-ING-006 — Company Table Layout Template**
- **Task016 — DB-ING-003 — Excel Readiness**

Do not confuse these with similarly numbered tasks in the Stage 7 Master Packet.

Before changing anything, read the current versions of:

- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `index.md`
- `WORKFLOW_RULES.md`
- The implementation files and tests directly related to the two tasks.

Inspect additional files only when their relevance to implementation is clear.

## 2. Execution strategy

Treat both tasks as one completion batch with an explicit dependency:

**Phase A — Complete Task033 first**

Finish the remaining work for the shared BANK template:

- Complete the 60 extraction-span definitions in the appropriate structural/template artifacts.
- Complete the semantic mapping and approval workflow.
- Verify the exact structural fingerprint and merged-range matching implementation.
- Connect the approved template to the shared-BANK Catalog and its lifecycle.
- Add or complete regression tests for the actual implementation.
- Verify that the existing bank extraction pattern and its color/coordinate rules remain unchanged.
- Ensure the template is not treated as approved before all approval conditions are genuinely satisfied.

Do not redesign the existing bank pattern, create separate templates for individual banks, or re-audit already-finalized color rules.

**Phase B — Complete Task016 using the completed Task033 output**

Finish the Excel readiness and ingestion path:

- Connect the approved shared-BANK template to the Reader → deterministic matcher → Candidate → Admission workflow.
- Complete semantic and temporal mapping.
- Complete the financial CSV contract where it belongs in the existing architecture.
- Verify period assignment, scope control, provenance, and persistence through the existing Adapter and Writer.
- Complete end-to-end regression coverage for the actual ingestion path.
- Ensure the implementation handles rejection and ambiguity safely rather than silently admitting invalid data.

PDF extraction and raw-file archiving are explicitly out of scope.

## 3. Implementation requirements

Do not stop after discovering gaps or writing recommendations.

For every remaining gap:

1. Identify the responsible implementation layer.
2. Implement the complete solution.
3. Add or update the relevant tests.
4. Update the necessary technical documentation and contracts.
5. Verify consistency across the implementation, tests, and Database Master Packet.

Prefer cohesive changes that eliminate several related gaps together. Avoid micro-tasks, duplicate abstractions, unnecessary refactoring, and changes that do not contribute directly to closing these two tasks.

Preserve existing architectural decisions and database compatibility. Do not introduce a migration unless it is demonstrably necessary. Do not modify operational database files or real user data.

## 4. Strict completion criteria

A task may be marked DONE only when its actual acceptance criteria are satisfied by implementation and verifiable evidence.

For **Task033**, this means the template is structurally complete, its 60 spans and semantic mapping are handled, its approval state is valid, the shared-BANK Catalog integration works, and the required independent-workbook acceptance evidence exists.

For **Task016**, this means the complete Excel readiness and ingestion path works with the approved template, including mapping, temporal assignment, admission, and persistence through the actual Adapter/Writer path, with appropriate regression coverage.

Do not mark a task DONE merely because:
- its documentation was updated;
- tests were added but not verified;
- an implementation exists without end-to-end acceptance;
- a candidate template was incorrectly treated as approved;
- a required independent workbook or owner acceptance is missing.

If a required external input or owner action is genuinely unavailable, complete everything else and identify only that specific blocker. Do not invent evidence or falsely close the task.

## 5. Testing and evidence

Add the necessary tests, including integration-level coverage where appropriate.

Do not spend time repeatedly running the entire test suite. The repository owner will execute tests locally and provide the results.

Return:
- Exact test commands needed for verification.
- Exact expected acceptance evidence.
- Any remaining owner action, if unavoidable.

Do not claim tests passed unless they were actually executed and their results are available.

## 6. Master Packet synchronization

Update `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` only after the implementation and its evidence are consistent.

For both tasks:
- Reconcile the progress percentage with the formal task register.
- Update the completion checklist and evidence references.
- Keep dashboard percentages and task-register percentages consistent.
- Mark DONE only when all completion criteria are satisfied.
- If a genuine external acceptance gate remains, retain PARTIAL and state precisely what is missing.

Do not update unrelated tasks or the Stage 7 Master Packet.

## 7. Final delivery

Return one consolidated completion report containing:

1. Files created, modified, and deleted, with exact repository paths.
2. Implementation completed for Task033.
3. Implementation completed for Task016.
4. Tests added or modified, with exact commands.
5. Any tests actually executed and their real results.
6. Database Master Packet changes and the resulting task statuses and percentages.
7. Any remaining blocker that prevents either task from being closed.
8. A clear statement of whether both tasks are genuinely ready to be marked DONE.

Return all modified files in their original repository paths so they can be reviewed and applied.

**Priority: deliver a complete, coherent implementation that closes both tasks. Do not optimize for producing a long report or a large number of tiny commits.**