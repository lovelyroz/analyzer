# W3 — Final Close-out Mission
## Objective: Evidence-Based Closure of W3 (Tasks 002, 004, 008, 010)

Repository: `D:\winprojects\analyzer`  
Branch: `master`

You are performing the final W3 reconciliation and closure mission. This is not another general code review and not a new implementation phase unless a concrete, in-scope defect blocks acceptance.

The objective is to bring W3 to a formally defensible CLOSED state by completing all agent-owned work, reconciling owner-provided evidence, resolving documentation inconsistencies, and identifying only genuinely owner-controlled decisions.

Do not declare closure by changing labels alone.

---

## 1. Mandatory operating constraints

1. Preserve all existing owner changes and uncommitted work.
2. Do not reset, checkout over, clean, stash, or overwrite unrelated changes.
3. Do not commit or push. The repository owner controls Git operations.
4. Do not run pytest or any owner-reserved verification command. The owner executes final verification.
5. Do not access or modify operational databases.
6. Do not execute migrations, alter schemas, or change migration history.
7. Do not introduce new provenance, publisher authentication, acquisition-chain, or other requirements that the owner has not approved.
8. Do not infer owner acceptance from code presence, synthetic tests, or documentation.
9. Do not invent test results, source revisions, installed-schema evidence, or AC denominators.
10. Continue all independent work even if one genuinely owner-controlled decision remains unresolved.

## 2. Establish the exact current baseline

Inspect the current repository state and identify:

- Current branch and HEAD SHA.
- Modified and untracked files.
- Current contents of:
  - `reply.md`
  - `database/reports/waves/WAVE_W3_REPORT.md`
  - `database/DB_WORK_LOG.md`
  - `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
  - `database/WAVE_EXECUTION_PLAN_V1.md`
- Current source implementations and relevant tests for Tasks 002, 004, 008 and 010.
- Existing W3 decisions and owner evidence in the Master Packet and historical addenda.

Do not rely exclusively on historical narrative. Inspect current source and current tests.

Preserve unrelated changes, including any pre-existing owner modifications.

## 3. Reconcile the 643-test result

The current `DB_WORK_LOG.md` records that the owner initially reported 640 passed / 3 failed, after which three defects were corrected and the owner subsequently reported 643 passed / 0 failed.

The W3 report currently describes those corrections but still requests rerunning the consolidated command.

Resolve this discrepancy:

1. Inspect the exact owner-provided test transcript, if available.
2. Inspect the three corrections and the current source revision.
3. Determine whether the 643-pass result can be attributed to the current source revision.
4. Record the exact command, result, execution time, and tested revision only where supported by actual evidence.
5. If the transcript or revision attribution is unavailable, state that explicitly. Do not fabricate either.
6. Do not request a duplicate full test run if the existing owner evidence is sufficient and revision attribution can be established.
7. If a final owner run is genuinely necessary, provide one consolidated PowerShell command covering the relevant W3 regression suite.

The result must be consistent across W3 Report, DB Work Log and Master Packet.

## 4. Resolve all agent-owned closure blockers

Inspect the current code and tests for the following areas:

### Task 002 — Report and ReportVersion

Verify:

- Logical Report identity versus published ReportVersion identity.
- Publication timestamp ownership and ordering.
- Correction and supersession semantics.
- Preservation of historical versions.
- Audit and restatement status handling.
- Deterministic quality ranking.
- Fail-closed handling of unknown or ambiguous states.
- No accidental selection of a future publication.

### Task 004 — Point-in-Time selection

Verify:

- Publication cutoff behavior.
- Exact cutoff inclusion and post-cutoff exclusion.
- No future information leakage.
- Ambiguous publication ties.
- Quality ranking and supersession behavior.
- One coherent version per logical Report.
- No cross-version fact mixing.
- Stable and testable error behavior.

### Task 008 — FinancialPeriod and temporal semantics

Verify:

- INSTANT versus DURATION.
- Per-fact period identity.
- Jalali start/end date integrity.
- YTD versus STANDALONE distinction.
- Non-Farvardin fiscal-year start.
- Bank cumulative-period semantics.
- Runtime-only derivation of standalone quarters and TTM.
- No unsupported generalization of BANK rules to other industries.

Do not introduce a schema change merely to make an acceptance test pass.

### Task 010 — IngestionRun and atomicity

Verify:

- Legacy CODAL replay and changed-payload conflict handling.
- Late-arrival behavior.
- Stable tracking identity.
- Explicit per-fact period validation.
- Transaction boundaries and rollback.
- Idempotency and duplicate handling.
- Current Market/FX and canonical XLSX transaction behavior.
- Manual ShareHistory boundary and authenticated attribution.
- Actual CorporateAction writer/caller status.

Do not create a new CorporateAction path if no active implementation exists. Record the verified absence if applicable.

For each area, distinguish:
- Implemented and source-verified.
- Covered by owner-run tests.
- Covered only by unexecuted tests.
- Requires owner evidence.
- Requires explicit owner decision.
- Out of W3 scope.

Fix concrete agent-owned defects that can be resolved without schema changes, migrations, operational database access, or new owner decisions.

## 5. Resolve the canonical UNKNOWN limitation correctly

Canonical audit/restatement fields currently use non-null booleans and cannot represent UNKNOWN.

Do not silently reinterpret UNKNOWN as false.

Do not modify schema or migrations.

Determine whether the existing contract permits a safe fail-closed read/write behavior without a schema change.

If it does, implement and test the bounded behavior.

If it does not, retain the limitation as an explicit owner-controlled schema decision, with:
- Exact affected fields and model.
- Current behavior.
- Risk of treating UNKNOWN as false.
- Minimum required owner decision.
- Whether this blocks W3 wave closure or only formal completion of a member Task.

Do not turn this one schema decision into a reason to leave all unrelated W3 work unclosed.

## 6. Establish formal W3 acceptance baseline

Read the governing Wave Execution Plan and Master Packet.

Do not invent numbered Task ACs.

For each Task 002, 004, 008 and 010:

1. Preserve its authoritative Outcome.
2. Identify whether formal numbered Task-level ACs exist.
3. Map relevant approved design-contract requirements to implementation and evidence.
4. Do not promote design-report recommendations into formal Task ACs without owner authority.
5. Do not replace missing ACs with checklist counts or test counts.
6. If AC authority is missing, record NOT BASELINED and state exactly what owner confirmation is needed.

Create or complete an evidence matrix:

`Task / Contract requirement → Current source → Test → Owner evidence → Remaining gap → Closure disposition`

Separate wave-level closure from member-Task DONE status.

A wave may be CLOSED / RECONCILED while member Tasks remain PARTIAL, provided the wave's authorized work has been completed and all remaining blockers are explicitly dispositioned under the governing plan.

## 7. Owner evidence: minimize the request

Search all existing repository evidence before asking the owner anything.

Do not ask again for evidence already supplied.

Prepare one consolidated owner request containing only evidence that cannot be established from the repository, such as:

- Installed schema/calendar evidence, if still necessary.
- Sanitized real Report/ReportVersion identity evidence.
- Approved multi-period source/revision evidence.
- Any remaining explicit policy decision affecting W3.

For each item explain:
- Why it is necessary.
- Which Task it affects.
- Whether it blocks Wave closure or only Task completion.
- Minimum acceptable evidence.
- Safe redaction requirements.

Do not ask for raw financial data, credentials, personal information, or operational database access.

If owner evidence is not required for a bounded wave close-out, do not manufacture a request.

## 8. Reconcile W3 documentation

Update only the necessary documentation:

1. `database/reports/waves/WAVE_W3_REPORT.md`
2. `database/DB_WORK_LOG.md`
3. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
4. `database/WAVE_EXECUTION_PLAN_V1.md` only if the governing plan's current status snapshot is stale and the evidence supports correction.

The W3 report must include:

- Current source revision and implementation scope.
- Accurate owner-run test evidence and revision attribution.
- Task-by-task acceptance matrix.
- Explicit owner-controlled residuals.
- Formal AC baseline status.
- Final W3 disposition.
- A clear distinction between wave closure and Task completion.

The Work Log must contain one coherent final W3 reconciliation entry. Do not duplicate contradictory status entries.

The Master Packet must not falsely upgrade Task statuses or create unsupported AC counts.

Correct stale W2 dashboard information only if necessary, preserving the already established W2 CLOSED disposition. Do not reopen W2.

Keep `reply.md` empty after its useful evidence has been transferred to the authoritative documents, unless the owner explicitly requests otherwise.

## 9. Closure decision rules

Select exactly one final disposition:

### A. CLOSED / RECONCILED

Use when:
- All agent-owned W3 implementation and documentation work is complete.
- Existing owner-run verification evidence is accurately reconciled.
- All remaining owner-controlled items are documented and do not invalidate the bounded wave closure under the governing plan.
- No unresolved agent-owned blocker remains.

Member Tasks may remain PARTIAL / NOT BASELINED if their independent acceptance criteria or owner evidence are not established.

### B. OPEN — OWNER BLOCKED

Use only when a specific owner-controlled decision or evidence is an actual prerequisite for W3 closure under the governing plan.

Name the exact blocker and explain why it prevents closure. Do not use vague language such as "more evidence needed".

### C. OPEN — IMPLEMENTATION BLOCKED

Use only when a concrete agent-owned defect remains and cannot be fixed within the authorized scope.

Identify the exact source path, contract violation, and smallest remaining implementation action.

Do not select OPEN merely because a Task remains PARTIAL or because the formal AC denominator is unavailable, unless the governing plan explicitly makes that a wave-closure prerequisite.

## 10. Final report to owner

At completion, report:

1. Final W3 disposition and justification.
2. Task 002, 004, 008 and 010 status individually.
3. Exact source and documentation files changed.
4. Owner-run test evidence and whether it is attributable to current HEAD.
5. Remaining owner decisions/evidence, if any.
6. Whether one final owner-run command is still required; if so, provide exactly one consolidated PowerShell command.
7. Git state: branch, HEAD, modified/untracked files.
8. Confirmation that no commit, push, pytest, migration, schema change or operational DB operation was performed.

Do not claim W3 CLOSED unless the evidence and governing rules actually support it.

**Primary objective: finish all agent-owned W3 work and achieve the strongest formally justified W3 closure state in one pass, without reopening settled decisions or inventing acceptance evidence.**