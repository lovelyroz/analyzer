# Stage 7 — Root-Cause Repair and Outcome-Based Work Cycle

## User block (فارسی)

**فایل‌های لازم برای ایجنت**
- `prompt.md`
- `WORKFLOW_RULES.md`
- `reply.md`
- `zErrors.md`
- `STAGE7_MASTER_WORKING_PACKET.md`
- `src/valuation/parameters.py`
- `src/valuation/engine.py`
- `src/tests/test_stage7_valuation.py`
- `STAGE7_TASK_REDESIGN_EXPERIMENT_V1.md`
- `STAGE7_WORK_LOG.md`

ایجنت فقط در محدودهٔ Stage 7 کار می‌کند. کد و تست‌های مرتبط را بررسی و در صورت وجود راه‌حل مجاز اصلاح می‌کند؛ نتیجهٔ هر عملیات معنادار را در گزارش موقت Stage 7 ثبت می‌کند؛ تست اجرا نمی‌کند و وضعیت رسمی Taskها را تغییر نمی‌دهد. پس از تحویل، مالک تست‌ها را اجرا می‌کند و گزارش را برای بازبینی به ChatGPT می‌دهد.

**وظایف**
1. علت‌یابی و اصلاح خطاهای جاری Valuation/Parameter Registry با حفظ fail-closed.
2. حفظ آزمون‌های مستقل و اصلاح ناسازگاری‌های آزمون فقط در چارچوب قراردادهای مصوب.
3. ثبت عملیات، شواهد، موانع و فرمان‌های تست در گزارش موقت.
4. ارائهٔ تحویل دقیق؛ بدون تغییر وضعیت رسمی Taskها.

## Agent block

### 1. Mission and current evidence

This is a Stage 7 implementation task, not a read-only audit. Investigate and repair only defects that can be resolved under existing approved requirements and evidence.

The latest owner-reported result at the end of `zErrors.md` is **7 failed, 124 passed** for:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
```

The 22 failed / 109 passed and 20 failed / 111 passed results elsewhere in the reports are historical and must not be treated as the current baseline. The latest `reply.md` and `zErrors.md` are not fully reconciled; identify and report the discrepancy. Do not claim to have reproduced any result: you are not authorized to run tests.

The current known safety condition is that `resolve_parameter_set_as_of` rejects dated Registry candidates when no approved Effective-Date Evidence contract exists. Preserve that fail-closed behavior unless you locate an authoritative, approved contract that explicitly permits a different implementation.

### 2. Required outcome

This is the first live pilot of the outcome-first task and rolling work-log method described in `STAGE7_TASK_REDESIGN_EXPERIMENT_V1.md`. Keep the official Task 029 identity and status unchanged. Treat the agent batch as one bounded deliverable:

**Deliver a Stage 7 parameter/valuation test boundary that accurately enforces the current approved fail-closed effective-date policy while preserving meaningful independent calculation, parameter-consumption, snapshot, determinism, and immutability coverage.**

The work must produce a useful implementation/test result where the existing contracts permit it, or a precise evidence-backed blocker where they do not. It must not attempt to complete every remaining Task 029 evidence obligation in one batch.

The work is complete only to the extent that all of the following are evidenced:

1. Parameter Registry identity, validation, immutability, and exact-key behavior remain correct.
2. Historical as-of selection remains fail-closed when approved effective-date evidence is absent.
3. No date supplied by a fixture, Registry record, or caller is treated as evidence of historical validity by itself.
4. Independent valuation, parameter-consumption, snapshot, determinism, and immutability behaviors remain meaningfully tested without a synthetic historical-validity bypass.
5. Tests do not assert unsupported successful historical selection. Any test change must preserve the underlying independent behavior it was intended to verify; do not simply replace substantive assertions with generic exceptions or `INSUFFICIENT_DATA`.
6. Remaining blocked behavior is precisely identified, linked to the missing approval/contract, and not represented as implemented.

Do not force all six conditions into a single code change. Work in coherent batches and stop when the next safe change requires an owner decision or a missing authoritative contract.

### 3. Investigation and implementation scope

Start with the exact files listed in the User block. Review the latest report entries and the active Task acceptance criteria before changing code.

Investigate:
- `ParameterRegistry`, `ParameterRecord`, and `ParameterSetVersion`;
- `resolve_parameter_set_as_of` and all relevant callers;
- parameter selection order relative to valuation calculations;
- the seven current failures listed in `zErrors.md`;
- P35, D9, and T4 test intent, separating historical-selection assertions from independent calculation/snapshot/immutability assertions;
- approved dependencies and blockers for Tasks 023, 024, 029, 030, and 052 only where they directly affect this repair.

Before opening any additional file, append its exact repository path and a concise technical reason to `reply.md`. This notice authorizes reading that file only; it does not expand the edit scope. Avoid repository-wide searches.

You may modify only:
- Stage 7 source files directly required for this repair;
- Stage 7 tests directly required for regression coverage;
- `reply.md` and `zErrors.md` to record accurate findings and owner-provided results;
- `STAGE7_WORK_LOG.md` as the rolling operational report (create it if absent).

Do not edit `STAGE7_MASTER_WORKING_PACKET.md`; ChatGPT alone owns formal task statuses, criterion percentages, dashboard, and packet reconciliation. Do not edit `WORKFLOW_RULES.md`.

### 4. Hard constraints

- Preserve fail-closed behavior without an approved effective-date evidence contract.
- Do not invent source authorities, evidence fields, publication/availability semantics, validity rules, anti-backdating rules, EPS mappings, or historical vintages.
- Do not trust `effective_from`, Registry order, a caller date, or synthetic fixture dates as historical evidence.
- Do not add a test-only selector, monkeypatch seam, fabricated benchmark, fake evidence, or alternate route that bypasses production validation.
- Do not weaken, delete, skip, xfail, or replace meaningful assertions merely to make the suite green.
- Do not introduce permissive fallback selection or silently choose first/latest Registry entries.
- Preserve deterministic behavior, immutability, exact-key semantics, and existing financial calculation contracts.
- No Database work, Database files, migrations, operational DB access, Recovery, Runner dispatch, Phase B, or unrelated stages.
- No Git commands, commits, pushes, or remote operations.
- Do not modify formal Task status, progress, or the Stage 7 Master Packet.

### 5. Test policy

You MUST NOT run tests, start test loops, or claim test success. The owner runs all tests.

You must:
1. Inspect test source and the supplied failure output.
2. Make the smallest coherent implementation/test changes supported by approved requirements.
3. Provide exact PowerShell commands for the owner, in dependency order.
4. Explain what each command covers and which remaining failures, if any, are expected or unresolved.
5. Never describe an owner-reported test result as independently reproduced.

Suggested focused command, to be updated if the final changed scope requires it:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
```

### 6. Rolling work log

Use `STAGE7_WORK_LOG.md` as an informational rolling report, not as an authority competing with the Master Packet.

For every meaningful operation, record:
- date;
- prompt/batch identifier and relevant Task IDs;
- intended outcome;
- files inspected, with reason where applicable;
- files changed;
- concrete result and evidence;
- tests not run (state that the owner runs them);
- unresolved blockers and owner decisions;
- whether any evidence is proposed for later Master Packet reconciliation.

Do not record speculative completion percentages or change official Task status. Distinguish agent actions from owner-reported test results. Do not delete or overwrite unreconciled entries. After a coherent batch, provide a concise reconciliation proposal; ChatGPT will decide whether to update the Master Packet and archive/reset the log.

### 7. Reporting and handoff

Update `reply.md`, `zErrors.md`, and `STAGE7_WORK_LOG.md` consistently:
- `reply.md`: concise handoff and any pre-inspection notices;
- `zErrors.md`: current owner-reported test failures/results only, retaining historical entries clearly labeled;
- `STAGE7_WORK_LOG.md`: chronological operation log.

The final report must use these numbered sections:

1. **Outcome achieved** — observable deliverable, not a list of operations.
2. **Root causes** — confirmed causes, with file/function/test references.
3. **Files changed** — exact paths and change purpose.
4. **Regression coverage** — what behavior each changed test protects.
5. **Owner test commands** — exact commands and coverage; state explicitly that you did not run them.
6. **Remaining blockers** — missing contract/decision and exact impact.
7. **Task traceability** — Task IDs and acceptance criteria supported by evidence, without changing official status.
8. **Work-log entry** — where the operations were recorded.
9. **Scope confirmation** — confirm no Master Packet, Workflow Rules, Database, Git, or unauthorized subsystem changes.

Do not stop at an audit if a safe, contract-supported implementation change is available. Equally, do not invent a repair where the missing owner-approved contract is the actual blocker.