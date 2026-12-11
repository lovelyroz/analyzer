# S7-IMPLEMENT-069 — Parameter Registry Hardening and Regression

## Agent

**Ownership:** Stage 7 only. Database work belongs to ChatGPT.

**Required files:**
- `src/valuation/parameters.py`
- `src/tests/test_stage7_valuation.py`
- `reply.md`
- `WORKFLOW_RULES.md` (read-only)

### Task 1 — Verify parameter-registry behavior

Review the actual implementation of:
- `ParameterEffectiveDateEvidenceError`
- `resolve_parameter_set_as_of`
- `ParameterRegistry`
- `ParameterRecord`
- `ParameterSetVersion`

Verify Genesis versus dated-version behavior, immutability, duplicate identity rejection, as-of selection, future-version exclusion, and deterministic fail-closed errors.

Do not assume previous reports accurately describe current code.

### Task 2 — Implement supported fixes and regression tests

Fix concrete defects only where existing contracts provide sufficient authority.

Add focused positive and negative tests. Preserve independent assertions for immutability, duplicate detection, parameter selection, and date boundaries.

Do not weaken, delete, skip, or broadly rewrite tests to obtain a passing result. Do not introduce test-only bypasses of production validation.

### Task 3 — Respect evidence boundaries

Do not invent effective-date evidence schemas, source identifiers, approval workflows, timestamp semantics, or backdating rules.

Do not fabricate historical parameter vintages, calibration records, or validation evidence.

If an issue requires an owner-approved contract or genuine evidence, leave it unresolved and document the exact blocker.

### Task 4 — Update the handoff report

Append a concise `S7-IMPLEMENT-069` section to `reply.md`.

Preserve all historical sections, including the latest S7-IMPLEMENT-068 correction and owner verification.

Report:
- Actual defects found.
- Exact code and test changes.
- Remaining evidence/contract blockers.
- Exact changed-file paths.
- Exact pytest commands for the owner.
- Explicit confirmation that the agent did not run tests.

## Constraints

- Do not inspect or modify Database files or Database tasks.
- Do not modify `STAGE7_MASTER_WORKING_PACKET.md`.
- Do not modify `WORKFLOW_RULES.md`.
- Do not run pytest, migrations, the application, Git commands, or database operations.
- Do not claim Task 029 or Task 030 is DONE.
- No unrelated refactoring.

If no safe implementation change is possible, report why and identify the smallest concrete next action.

## User

1. اجرای بررسی و اصلاح فنی Task 029.
2. افزودن regression tests بدون تضعیف آزمون‌های مستقل.
3. ثبت گزارش کامل در `reply.md`.

**Expected result:** implementation and tests changed only where supported by existing contracts; exact owner test commands supplied; no test execution claimed.