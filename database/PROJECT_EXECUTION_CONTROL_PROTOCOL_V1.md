# Project-wide Wave Execution & Control Protocol V1

**Status:** Draft for owner approval  
**Scope:** All official Tasks managed by project Task registers. The initial wave plan in this repository is specifically for the Database Configuration register; other project registers retain their own authority and are not modified by this plan.

## 1. Authority and source of truth

1. The relevant normative architecture/contract defines the approved technical outcome.
2. The relevant Master Working Packet is the sole authority for each Task's official ID, Outcome, Acceptance Criteria (AC), dependencies, decisions and formal status.
3. Each Wave Report is the operational control record for that Wave: its checklist, verified progress, evidence links, blockers, owner requests and reconciliation history.
4. The Task Checklist Register is an index and working checklist view. It must not silently amend the Master Packet's Outcome, AC or formal status.
5. Work Logs are chronological evidence/history, not an independent status authority.
6. A newer explicit owner decision supersedes older decisions. Completed Tasks and settled decisions are not reopened without owner instruction or reproducible evidence of regression against the original Outcome/AC.

## 2. Unit of execution = Wave

A Wave groups related Tasks that can make coordinated progress through shared project-level stages. Tasks remain individually identifiable and retain their own Outcomes, AC, dependencies and formal statuses.

Wave membership is valid only when:
- there is no unresolved execution or architectural dependency that makes the proposed order unsafe;
- concurrent work does not conflict over mutable resources, migrations, schemas, shared contracts or the same operational boundary;
- the Wave can be delivered and reconciled as one coherent batch;
- blocked owner decisions are separated from independently executable work.

File overlap alone does not prove a conflict; thematic similarity alone does not prove independence. Dependency and shared-resource analysis is mandatory.

## 3. Shared lifecycle for every Wave

### DISCOVERY — read-only
- Read the current Master Packet, normative architecture, existing Task-specific contracts and relevant evidence.
- Verify every proposed Task ID and current status.
- Extract each Task's existing Outcome and AC without strengthening or silently rewriting them.
- Map dependencies, shared mutable resources, constraints, test evidence and owner decisions.
- Classify findings: (a) directly blocks a named existing AC, with exact AC and evidence; or (b) backlog/out-of-scope, recorded without expanding the Wave.
- Deliver one Wave Contract and one consolidated Owner Request Package.
- No implementation changes during Discovery.

### DELIVERY — frozen contract
- Execute the owner-approved Wave Contract as one coordinated batch.
- Verify findings against source before changing anything; record non-reproduced findings with evidence.
- Implement all independently completable in-scope outcomes together; do not split work into administrative micro-prompts.
- Review the complete diff and check for out-of-scope changes.
- Do not alter formal Task status or Master Packet acceptance during Delivery.
- Agent must not run pytest or other owner-reserved tests. Provide exact focused commands; only record actual output supplied by the owner.
- If a material architecture conflict, false premise, safety boundary or owner-only decision appears, stop only the affected workstream, document it, and continue independent work where safe.

### RECONCILE — once per Wave
- Update that Wave's report, all affected Task checklist items, progress calculations, evidence and blockers.
- Compare results against each Task's original Outcome/AC.
- Record owner-run test output verbatim enough to identify command, result and date.
- Update the Master Packet's formal status/AC only when evidence supports it and the owner-authorized reconciliation is complete.
- Update the Work Log once with the consolidated result.
- A Wave may be complete while one or more member Tasks remain PARTIAL or BLOCKED.

## 4. Task checklist rules

For every official Task:
1. Maintain one checklist section keyed by its immutable Task ID.
2. Checklist rows must trace to existing ACs or clearly marked execution/verification gates. Do not turn activities, file edits or prompt steps into new acceptance criteria.
3. No fixed maximum number of ACs. The number and granularity must reflect the Task's actual Outcome.
4. Each AC row records: state (NOT STARTED / IN PROGRESS / MET / BLOCKED / NOT MET), evidence reference, verifier/source, and date.
5. Mark an AC MET only when the required artifact/source review and applicable owner-run verification are evidenced. A code change or test authoring alone is not acceptance.
6. Keep blocked criteria in the denominator. Do not remove, weaken, split or reword an AC to improve progress.
7. A completed Task remains closed unless owner-directed or a defect/regression against its original Outcome/AC is demonstrated.
8. Unknown or unreconciled Task IDs remain explicitly unresolved; never invent a name, Outcome, AC or status.

## 5. Progress calculation

### Task criterion progress
`Task % = 100 × (number of MET acceptance criteria / total in-scope acceptance criteria)`

- Criteria have equal weight unless the authoritative Master Packet explicitly defines another weighting.
- Execution/admin checklist items are reported separately and are not added to the Task AC denominator.
- BLOCKED, IN PROGRESS, NOT MET and NOT STARTED criteria remain in the denominator and do not count as MET.
- A Task with an incomplete or unreconciled AC inventory is marked **NOT BASELINED**, not assigned an invented percentage.
- Task percentage is a progress metric only; it never overrides formal status. A Task can be 100% by draft checklist and still remain PARTIAL until required owner verification/reconciliation is complete.

### Wave progress
`Wave % = 100 × (sum of MET ACs across all baselined member Tasks / sum of all in-scope ACs across those Tasks)`

- All member Tasks must have complete AC baselines before publishing a numeric Wave percentage. Otherwise show **NOT BASELINED** and report the known Task percentages separately.
- Report the stage checklist separately (e.g. Discovery 4/5, Delivery 2/6, Reconcile 0/4); do not blend administrative stage completion into acceptance progress.
- The Wave Report is the sole calculation surface for that Wave. Its Task-level numbers must reconcile with the Task Checklist Register and Master Packet evidence.
- The project-wide percentage must not be calculated by averaging Wave percentages unless a project-level weighting method is explicitly approved.

## 6. Wave Report — mandatory fields

Every Wave has exactly one living report file containing:
- Wave ID, title, owner-approved contract version, date and current Wave state;
- member Task IDs, official status, Task % and AC denominator;
- overall Wave %, calculation date and baseline completeness;
- Discovery / Delivery / Reconcile checklists;
- per-Task AC checklist links and evidence;
- blockers, dependencies, risks and consolidated Owner Request Package;
- exact owner test commands/results and verification boundary;
- changed files and scope-conformance review;
- decision log and append-only reconciliation history.

Progress/checklists are updated through the Wave Report after each verified increment. A report update without new evidence does not increase progress.

## 7. Prompt efficiency and batching

- Maximize verified progress per prompt. Related Tasks move together through shared stages.
- Target no more than two implementation prompts per Wave (one complete delivery prompt plus one evidence-based corrective prompt when genuinely required).
- A further prompt is justified only by a material architecture conflict, owner decision, failed verification, or independent delivery dependency—not by administrative decomposition.
- The overall planning target is no more than 25 prompts for the currently proposed 8 execution Waves plus initial reconciliation, unless new owner decisions or real blockers materially change scope.
- Never skip an AC or weaken safety to meet the prompt target.

## 8. Owner Request Package

Consolidate owner-only decisions, sample files, installed-schema evidence, approvals and test outputs into one Wave-level list. State exactly what is needed and which AC it blocks. The ready portion of the Wave proceeds where independent and safe.

## 9. Safety and execution boundaries

Existing repository/owner constraints remain binding. In particular, no push or merge without separate permission; no migration execution; no operational/persistent/backup/staging/recovery database access or modification; no destructive data operation; no tests reserved to the owner. Do not infer authorization from a Wave Contract.

## 10. Closure

A Wave closes when its contracted work is reconciled, report/checklists/evidence are complete, and all residual Task states are explicitly recorded. Wave closure does not automatically close its member Tasks. Task status changes only in the authoritative Master Packet and only when its original Outcome/AC and verification requirements are met.
