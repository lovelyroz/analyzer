# W3 COMPLETE CLOSEOUT MISSION — EXECUTE, IMPLEMENT, TEST, RECONCILE

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Local path: `D:\winprojects\analyzer`

## 1. Primary Objective

Your mission is to complete and close Database Wave W3.

This is an implementation and closeout assignment, NOT a review-only task.

You must:
- Inspect the current repository state and existing W3 implementation.
- Complete every technically actionable item in Tasks 002, 004, 008 and 010.
- Add or repair implementation and regression tests where required.
- Resolve technical ambiguities using the existing architecture and repository evidence.
- Reconcile all authoritative database documents.
- Run the appropriate test suites and record exact results.
- Close W3 if its actual exit criteria are satisfied.

Do not stop after identifying issues. Fix them.

Do not ask the owner to make technical design decisions that are within the engineering responsibility of this assignment.

## 2. Mandatory Working Rules

1. Work directly on `master`. Do not create or switch branches.
2. Do not commit, push, reset, rebase, or rewrite Git history. The owner handles Git operations.
3. Do not change production or operational database contents.
4. Do not execute migrations against the operational database.
5. Do not introduce a schema migration merely to make a test or checklist pass.
6. Do not invent owner evidence, acceptance criteria, approvals, source records, or test results.
7. Do not classify a task as DONE merely because its code exists or tests pass.
8. Prefer completing work using existing code, fixtures, synthetic tests, and read-only inspection.
9. Keep changes within W3 scope. Do not expand into Stage 7.
10. Avoid creating additional documentation files. Update the existing authoritative files only.
11. Do not overwrite unrelated owner changes. Inspect the working tree before editing and preserve all unrelated modifications.
12. Use PowerShell-compatible commands and the repository virtual environment.

## 3. Read These Sources First

Read the current versions of:

- `database/WAVE_EXECUTION_PLAN_V1.md`
- `database/reports/waves/WAVE_W3_REPORT.md`
- `database/reports/waves/TASK_CHECKLIST_REGISTER.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/DB_WORK_LOG.md`
- `12_Database_Architecture_V1.1.md`
- `prompt.md`
- Relevant source files and tests for Tasks 002, 004, 008 and 010.

The latest known owner-reported aggregate was:

`644 passed in 448.15s`

This result is historical owner evidence. Do not attribute it to the current SHA unless independently verified.

The canonical PIT reader now rejects non-boolean audit/restatement flags with `CANONICAL_VERSION_FLAGS_UNKNOWN`, with regression coverage in:

`src/tests/test_canonical_queries.py::test_unknown_canonical_report_version_flags_fail_closed`

Preserve this behavior.

## 4. Task 002 — Report Identity and Period Ownership

Inspect and complete the legacy CODAL ingestion path.

Verify and implement, where needed:

- Stable source/report identity.
- Deterministic replay and duplicate detection.
- Full-payload replay comparison.
- Correct duplicate accounting.
- Fail-closed handling of late-arriving older reports.
- Explicit period assignment and validation for every fact.
- Version and supersession history.
- Correct handling of corrections and repeated imports.
- Transactional consistency and rollback behavior.
- No accidental cross-period or cross-report fact ownership.

Check that the canonical Excel ingestion path remains separate and continues to use the canonical writer.

Create regression tests for every uncovered edge case.

### Fiscal calendar boundary

Fiscal-calendar changes are outside W3 scope.

Do not modify fiscal-calendar policy or introduce calendar mutation workflows.

You may perform read-only inspection of the installed schema/calendar if a safe, explicitly operator-invoked diagnostic already exists.

Do not open or alter operational data to manufacture acceptance evidence.

If approved real multi-period source evidence is absent, identify the exact missing evidence and keep only that acceptance dependency open.

## 5. Task 004 — PIT and ReportVersion Selection

Inspect all legacy and canonical point-in-time selection paths.

Verify:

- Cutoff visibility uses publication datetime, not period end.
- One coherent version is selected per logical report.
- Facts cannot silently fall back across competing versions.
- Ties at the highest business-priority rank fail closed.
- Lower-ranked ties do not incorrectly invalidate a uniquely ranked higher version.
- Unknown audit/restatement flags fail closed.
- Duplicate facts and ambiguous report identities are rejected deterministically.
- Legacy and canonical query behavior is consistent with their respective contracts.

Preserve the current `CANONICAL_VERSION_FLAGS_UNKNOWN` behavior.

Do not interpret UNKNOWN as `False`.

Do not change schema simply to persist UNKNOWN unless a concrete, unavoidable requirement is demonstrated and the owner has explicitly authorized schema changes. No such authorization is currently granted.

Add tests for all uncovered cases, including mixed versions, cutoff boundaries, ranking ties, unknown flags, and cross-report ambiguity.

## 6. Task 008 — FinancialPeriod and Temporal Semantics

Inspect the period model, period assignment, canonical writer, and all relevant consumers.

Verify:

- Jalali year/month/day identity is preserved.
- Each fact references the correct period.
- Fiscal-year start month is respected.
- Temporal basis is explicit and consistent.
- Cumulative and standalone periods are not confused.
- Quarter derivation requires a valid contiguous cumulative chain.
- Invalid period dates cannot silently enter through application paths.
- Existing SQL constraints and triggers are accurately documented.

Determine whether direct-SQL Jalali leap-year/day validation is an actual required contract or merely an application-level validation requirement.

Do not add a migration or change the database schema without explicit authorization.

Use synthetic database tests to establish all technically enforceable behavior.

Do not request or fabricate real issuer/workbook evidence.

Fiscal-calendar changes remain outside W3 scope.

## 7. Task 010 — Ingestion Atomicity and ShareHistory

Inspect all relevant ingestion writers and callers.

Verify:

- Market and FX ingestion atomicity.
- Canonical Excel ingestion atomicity.
- Legacy CODAL replay/correction transaction behavior.
- Failure rollback and retry behavior.
- No partial writes remain after an unsuccessful batch.
- ShareHistory writes are attributable to the authenticated principal.
- ShareHistory transaction ownership is explicit.
- Manual ShareHistory option A remains the accepted boundary.
- No unsupported CorporateAction writer or caller is invented.

Search the entire source tree for active CorporateAction writers and callers. Distinguish active application paths from historical diagnostics, unused code, and tests.

Do not implement a new CorporateAction workflow without an established requirement.

Add tests for transaction rollback, replay, retries, and relevant cross-writer boundaries.

## 8. Cross-Task Integration

After completing individual tasks, inspect the combined lifecycle.

Pay particular attention to:

- CODAL report identity flowing into period ownership and PIT.
- Canonical report versions and financial facts remaining coherent.
- Correction/replay behavior not corrupting earlier report history.
- Market/FX and canonical Excel transaction boundaries.
- ShareHistory ownership and transaction behavior.
- Error handling and stable error codes.
- No hidden fallback to an older or ambiguous report version.

Fix integration defects rather than merely documenting them.

## 9. Acceptance Criteria and Owner Dependencies

The current W3 documents indicate that formal numbered AC baselines are missing or incomplete for some tasks.

Do not invent ACs or claim formal owner approval.

Instead:

1. Extract every existing acceptance requirement from the architecture and linked design documents.
2. Separate:
   - Existing authoritative requirements.
   - Engineering-derived verification cases.
   - Owner-only evidence dependencies.
3. Determine whether any missing AC authority can be resolved from existing approved documentation.
4. Do not promote linked design text into a formally approved Task baseline without authority.
5. Complete all engineering-derived testable requirements regardless of missing owner evidence.

For each remaining owner dependency, state precisely:
- What evidence is missing.
- Why code/tests cannot establish it.
- Which task it blocks.
- The minimum safe evidence needed to resolve it.
- Whether the dependency blocks the entire W3 closure rule.

Do not ask the owner for technical decisions that can be derived from the existing contracts.

## 10. Test Execution

Use the project virtual environment.

Start with focused tests for each changed area, then run the consolidated W3 suite.

Finally run the full project test suite if time and environment permit.

Use commands compatible with PowerShell, for example:

`.\.venv\Scripts\python.exe -m pytest -q ...`

Requirements:

- No unexplained failures.
- No new warnings beyond the repository's accepted warning limit.
- No skipped tests used to conceal unresolved behavior.
- No weakened assertions or deleted tests to obtain green results.
- Record exact command, pass/fail/skip counts, warnings, duration, and tested Git SHA.
- If a test run fails, fix the cause and rerun the affected suite.
- Do not claim a test passed if it was not executed.

## 11. Documentation Reconciliation

Update the existing documents only:

1. `database/reports/waves/WAVE_W3_REPORT.md`
2. `database/reports/waves/TASK_CHECKLIST_REGISTER.md`
3. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
4. `database/WAVE_EXECUTION_PLAN_V1.md`
5. `database/DB_WORK_LOG.md`

Keep them mutually consistent.

Specifically:

- Record the actual implementation and tests.
- Record the latest exact test evidence.
- Record any verified source SHA.
- Remove stale or contradicted claims.
- Keep W2 CLOSED for its defined scope.
- Keep W3 status consistent everywhere.
- Do not invent a `5/6` Wave Plan checklist discrepancy. The current Wave Plan does not publish that per-Wave checklist count; W3 report's administrative reconciliation checklist is 6/6.
- Do not leave contradictory historical claims presented as current facts.
- Keep `reply.md` as the execution handoff/result file; do not use it as the permanent database source of truth.
- Do not create extra reports.

## 12. W3 Closure Decision

At the end, apply the current Wave Execution Plan closure rule.

If all W3 member Task outcomes and authoritative acceptance requirements are genuinely satisfied, mark W3 CLOSED and update every authoritative status location consistently.

If one or more owner-only dependencies remain, do not falsely close W3. However:

- Complete all engineering work that does not depend on those inputs.
- Mark completed engineering scope accurately.
- Identify the exact remaining blockers.
- Make the owner handoff as small and actionable as possible.
- Do not request another broad review or repeat already completed decisions.

## 13. Final Deliverable

Write the complete execution result to `reply.md`.

The report must include:

1. Final W3 disposition: CLOSED or OPEN — OWNER BLOCKED.
2. Task-by-task outcome for 002, 004, 008 and 010.
3. Exact source files changed.
4. Exact tests added/changed.
5. Exact test commands and results.
6. Any unresolved technical issues.
7. Any remaining owner-only evidence dependencies.
8. Exact documentation files updated.
9. Confirmation that no operational database, schema, or migration was changed.
10. Confirmation that no Git commit or push was performed.

Do not stop at a review report. Implement, test, reconcile, and close everything that can be closed safely.

**Success means W3 is genuinely complete, not merely documented as complete.**