# PROJECT-WIDE WAVE PROTOCOL REGISTRATION & NEXT WAVE PROMPT DESIGN

## Mission

Register the following mandatory execution protocol as the governing standard for ALL remaining database project waves, then prepare the next eligible wave's complete execution prompt.

This is a documentation and prompt-architecture task. Do not modify application code, database contents, migrations, or tests in this task. Do not execute pytest.

## Part A — Register the permanent protocol

Inspect the existing project documentation and identify the canonical locations for:
- The project-wide task and wave execution protocol.
- The Master Working Packet.
- The Task Checklist Register.
- The Work Log.
- The current wave reports.

Do not create duplicate or competing protocol documents. Extend the existing canonical document wherever possible.

Register these mandatory rules:

### 1. Wave completion objective
One wave must be designed to reach complete delivery with:
- One comprehensive agent execution prompt.
- One owner-run final verification command.
- At most one corrective agent prompt, only if the owner-run verification reveals actionable failures.

Repeated prompt cycles caused by incomplete planning are unacceptable.

### 2. Pre-execution design gate
Before issuing a wave prompt, the designer must establish:
- Exact wave scope and all included tasks.
- Complete acceptance criteria for every task.
- Dependencies and cross-task interactions.
- Relevant source files, callers, schemas, migrations, tests and documentation.
- Required implementation and test changes.
- All owner-only evidence or actions.
- One consolidated final verification command.
- Explicit, objective exit criteria.

Create a traceability matrix:

`Task / Acceptance Criterion → Source or Contract → Required Change → Test → Evidence → Closure Rule`

Do not launch a wave while this matrix has known omissions.

### 3. Comprehensive agent execution
The first agent prompt must instruct the agent to:
- Inspect the complete relevant implementation and dependencies.
- Resolve all actionable defects within scope.
- Implement required changes rather than merely report them.
- Add or update all necessary tests.
- Run tests only if the agent's environment and permissions allow it.
- Reconcile implementation, tests, contracts and documentation.
- Produce a complete evidence-based delivery report.

The agent must not defer an actionable in-scope issue by merely labeling it PARTIAL or BLOCKED.

### 4. Owner-only dependencies
Identify owner-only actions before execution.

For each such action, provide:
- Exact command or action.
- Required environment and inputs.
- Expected output.
- Acceptance threshold.
- Exact criteria that the agent can verify after receiving the result.

Do not make the owner discover missing requirements through repeated interactions.

### 5. Owner verification
The owner should execute one consolidated final test command for the wave, not multiple fragmented commands discovered after delivery.

Reuse valid existing test evidence when its scope, source version and execution details are demonstrably applicable. Never claim that partial test coverage proves the full wave.

### 6. One corrective cycle
If owner verification fails:
- Map every failure to its acceptance criterion and source.
- Separate implementation defects, test defects, environment failures and owner-only blockers.
- Give the agent one consolidated corrective prompt covering all actionable failures.
- Require a complete re-verification command and updated evidence report.

Do not create a chain of small corrective prompts.

### 7. Closure integrity
A wave may be CLOSED only when all mandatory exit criteria have evidence.

A task may remain PARTIAL or BLOCKED only when:
- The unresolved condition is precisely identified.
- The reason it cannot be resolved by the agent is demonstrated.
- The required owner action is explicit.
- No other actionable in-scope work remains.

Wave closure and task closure must be tracked separately.

### 8. Progress and reporting
Maintain:
- Wave-level progress percentage, with a defined denominator.
- Task-level acceptance checklist.
- Criterion-level evidence and status.
- Explicit owner dependencies.
- A clear distinction between implementation completion, test verification and formal closure.

Never invent a percentage when the denominator is undefined. Mark it NOT BASELINED and resolve the denominator before execution.

## Part B — Apply the protocol to the next wave

Inspect the current repository state and determine the next eligible wave from the authoritative wave plan.

Do not assume that the next wave is ready merely because its report exists.

Prepare its complete execution prompt using the registered protocol. The prompt must contain:
1. Exact scope and exclusions.
2. Complete acceptance criteria and traceability matrix.
3. Exact files and components to inspect or modify, with justified scope.
4. Required implementation outcomes.
5. Required tests and integration coverage.
6. Dependency and regression checks.
7. Owner-only actions, identified in advance.
8. One consolidated owner verification command.
9. Required evidence and report format.
10. Objective closure criteria.

Do not split work into artificial micro-tasks or require unnecessary intermediate approvals.

## Part C — Protect the currently running W2 verification

W2 owner-run tests are currently in progress.

Do not:
- Ask the owner to stop or restart the running tests.
- Change the W2 test command while it is running.
- Claim W2 is closed without its complete verification evidence.
- Modify W2 implementation or test files as part of this protocol-registration task.

You may inspect W2 documentation to identify lessons for the new protocol, but preserve its current status until the owner supplies the test results and all remaining evidence is reconciled.

## Required documentation updates

Update the canonical protocol document and the appropriate project records:
- Master Working Packet.
- Task Checklist Register, only where relevant.
- Work Log.
- Current wave/next wave report, as appropriate.

Record the protocol registration as a project-wide rule, not as a rule limited to one task or wave.

Do not rewrite historical evidence or mark unfinished tasks complete.

## Final response requirements

Return:
1. Exact files changed.
2. The section or identifier where the permanent protocol was registered.
3. The next eligible wave and why it is next.
4. The complete ready-to-run agent prompt for that wave.
5. Owner-only actions and the single final verification command.
6. Any genuinely unresolved design blockers.

Do not claim completion without verifying the updated files.

Do not commit or push changes. Return modified files in their original repository paths for owner review.