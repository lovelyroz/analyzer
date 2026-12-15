# Stage 7 — S3-A / OD-01 Evidence Gate and Execution

Repository: `lovelyroz/analyzer`<br>
Branch: `master`

## Objective

Resolve the S3-A / OD-01 gate using repository evidence and any newly available owner-provided artifacts. Determine whether an approved, source-backed EPS contract now exists and whether S3-A can proceed safely.

This is an evidence-led engineering task. Do not invent financial semantics, infer owner approval, or implement an EPS calculation or selection policy without sufficient evidence.

## 1. Establish the current baseline

Read the three authoritative Stage 7 management files:

- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `stage7/STAGE7_WAVE_REPORT.md`

Inspect the relevant source code, models, migrations, tests, scripts, fixtures, and existing owner-provided evidence. In particular, re-check:

- `src/scripts/seed_data.py`
- `src/models/canonical.py`
- `src/forecast/canonical_adapter.py`
- Canonical report/version/fact selection and ingestion paths
- Relevant EPS, financial-period, comparative, restatement, and point-in-time tests

Do not rely solely on previous reports. Verify current code and artifacts.

## 2. Required OD-01 evidence

Establish whether the following evidence is now available and authoritative:

1. An approved EPS metric mapping, including the distinction between attributable and consolidated profit, and basic versus diluted EPS where applicable.
2. A source-backed canonical EPS fact or representative approved source workbook, with identifiable report/version and publication-time evidence.
3. An approved period-basis contract, including how source YTD and standalone values are distinguished.
4. An approved rule for comparative values, restatements, and historical/as-of selection.
5. A defensible TTM construction contract, if TTM is required. Do not assume that TTM is a stored source-period fact.
6. Evidence that the relevant canonical records and schema are actually installed and populated in the target environment, where that is part of the acceptance requirement.

For each item, identify the exact source, file, record, model, test, or owner decision that supports it. Distinguish implementation capability from approved business semantics.

## 3. Decision gate

Choose exactly one outcome:

**A — READY:** All required semantic and source evidence exists. Specify the exact approved contract and the implementation scope that is now justified.

**B — PARTIALLY READY:** Some evidence exists, but one or more indispensable requirements remain unresolved. Identify the precise missing evidence and explain why it blocks implementation.

**C — DEFER:** No adequate source-backed basis exists to define the EPS contract. Keep S3-A blocked and specify the minimum owner-provided evidence needed to reopen it.

Do not convert missing evidence into assumptions. Do not create synthetic source data and present it as real evidence.

## 4. If and only if READY

If the evidence genuinely satisfies the gate, implement only the justified S3-A scope.

Before changing code, trace:

`OD-01 requirement → source contract → model/schema → ingestion and selection callers → implementation → regression tests → evidence`

Inspect all affected callers and compatibility paths. Preserve existing point-in-time and report-version guarantees. Add regression tests for the approved semantics, including relevant period-basis, comparative, restatement, and as-of behavior.

Do not expand into S3-B or S3-C unless the Wave Plan explicitly permits it and their dependencies are satisfied.

If the gate is not READY, do not implement speculative EPS behavior. Complete the evidence analysis and return a precise blocked decision.

## 5. Tests and verification

Do not run pytest or migrations on the owner's behalf.

If code changes are justified, provide one consolidated owner verification command covering all relevant regression tests. Include any required environment assumptions and the expected acceptance result.

Do not claim tests passed unless the owner has actually supplied the execution result.

## 6. Management-file updates

Use only the three authoritative Stage 7 management files:

- Master Packet
- Wave Execution Plan
- Wave Report

If new evidence or a decision materially changes the status, update all affected files consistently.

The Wave Report must preserve historical wave summaries. Record the S3-A outcome in its active section. Do not reset the active section until the owner verification and wave closure conditions are satisfied.

Do not recreate deleted checklists, work logs, discovery reports, or duplicate management files.

## 7. Closure rules

Do not mark S3-A DONE merely because inspection or documentation is complete.

S3-A can close only when its required acceptance criteria have supporting evidence and any justified implementation has passed owner verification.

If blocked, retain the exact blocker, identify the specific owner evidence/action required, and explain what work remains prohibited until that evidence is supplied.

Do not change Task outcomes or progress percentages without an authoritative denominator and criterion-level evidence.

## 8. Final response

Return a concise, evidence-based report containing:

1. OD-01 decision: READY / PARTIALLY READY / DEFER.
2. Evidence found and exact source locations.
3. Any code and test changes, if justified.
4. Owner verification command, if applicable.
5. Remaining blockers and exact owner action.
6. S3-A and dependent-wave status.
7. Management files changed.

Do not report speculative completion. The code, tests, and source-backed evidence determine the result.
