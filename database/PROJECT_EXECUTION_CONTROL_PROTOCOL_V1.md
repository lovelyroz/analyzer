# Project-wide Wave Execution & Control Protocol V1

**Status:** Governing standard — registered 2026-12-14
**Scope:** Mandatory for all remaining Database Configuration project Waves and their official Tasks. The database Wave Plan assigns work only within the Database Configuration Master Packet; other project registers retain their own authorities unless they explicitly adopt this protocol.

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

### PRE-EXECUTION DESIGN GATE — required before any delivery prompt
- Freeze the exact Wave scope and every included official Task; record exclusions.
- Copy each Task Outcome and every existing AC verbatim from the authoritative Master Packet. Identify linked architecture/contract acceptance terms without promoting them to new official ACs.
- Reconcile the complete AC inventory, dependencies and cross-task interactions. Record source files, callers, schemas, migrations, tests, documents and owner-only evidence that bear on each criterion.
- For every AC, complete this traceability row: `Task / Acceptance Criterion → Source or Contract → Required Change → Test → Evidence → Closure Rule`.
- Identify all necessary implementation and test changes, one consolidated final owner-verification command, owner-only actions/inputs and objective exit criteria before the prompt is issued.
- If any AC, dependency, change, test, owner action or denominator remains unknown, mark the Wave **NOT READY / NOT BASELINED** and do not launch Delivery. Resolve the design gap through the authoritative task-design process first; do not invent or weaken ACs.
- A prompt must plan for one complete delivery batch. Repeated prompts caused by omissions in initial planning are not acceptable.

### DELIVERY — frozen contract
- Execute the owner-approved Wave Contract as one coordinated batch.
- The first agent prompt must require full relevant implementation/dependency inspection, resolution of all actionable in-scope defects, necessary test additions/updates, contract/documentation reconciliation and an evidence-based report. The agent runs tests only when environment, permissions and owner policy allow it; owner-reserved tests remain owner-only.
- Do not defer an actionable in-scope defect by merely labeling it PARTIAL or BLOCKED. PARTIAL/BLOCKED is valid only after all agent-actionable work is done and the exact external dependency and owner action are evidenced.
- Verify findings against source before changing anything; record non-reproduced findings with evidence.
- Implement all independently completable in-scope outcomes together; do not split work into administrative micro-prompts.
- Review the complete diff and check for out-of-scope changes.
- Do not alter formal Task status or Master Packet acceptance during Delivery.
- Agent must not run pytest or other owner-reserved tests. Provide exact focused commands; only record actual output supplied by the owner.
- Issue one consolidated owner-run final verification command for the Wave, not fragmented commands discovered after delivery. Reuse prior evidence only when scope, source revision and execution details demonstrably apply.
- If a material architecture conflict, false premise, safety boundary or owner-only decision appears, stop only the affected workstream, document it, and continue independent work where safe.

### RECONCILE — once per Wave
- Update that Wave's report, all affected Task checklist items, progress calculations, evidence and blockers.
- Compare results against each Task's original Outcome/AC.
- Record owner-run test output verbatim enough to identify command, result and date.
- Update the Master Packet's formal status/AC only when evidence supports it and the owner-authorized reconciliation is complete.
- Update the Work Log once with the consolidated result.
- A Wave may be complete while one or more member Tasks remain PARTIAL or BLOCKED.
- If owner verification reports failures, map every failure to its original AC and source; classify it as implementation defect, test defect, environment failure or owner-only blocker. Provide at most one consolidated corrective agent prompt for all actionable failures, followed by one complete re-verification command and updated evidence report. Do not start a corrective cycle until the owner supplies the result.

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
- pre-execution design-gate result and the complete AC-to-source/change/test/evidence/closure traceability matrix;
- prompt version, consolidated Owner Request Package, objective exit criteria and whether the Wave is READY, NOT READY or awaiting owner verification.

Progress/checklists are updated through the Wave Report after each verified increment. A report update without new evidence does not increase progress.

### 7.1 Parallel owner verification

- When a Wave's test suite is long and its modules are independently executable, provide a small number of balanced, non-overlapping owner commands (target: three partitions) so the owner can run them concurrently.
- Every partition must use a distinct `--basetemp` directory and list its exact test modules. The union of partitions must equal the full contracted test set: no omissions or duplicates.
- Before parallelizing, inspect shared fixtures, ports, files, databases, environment variables and other mutable resources. If isolation is not established, keep the affected tests serial or split only the demonstrably independent subsets.
- Report each partition's result separately and reconcile the union against the original full test scope. Parallel execution is a time optimization, not a reduction in coverage or a substitute for owner-only environment evidence.

## 7. Prompt efficiency and batching

- Maximize verified progress per prompt. Related Tasks move together through shared stages.
- Target no more than two implementation prompts per Wave (one complete delivery prompt plus one evidence-based corrective prompt when genuinely required).
- A further prompt is justified only by a material architecture conflict, owner decision, failed verification, or independent delivery dependency—not by administrative decomposition.
- The overall planning target is no more than 25 prompts for the currently proposed 8 execution Waves plus initial reconciliation, unless new owner decisions or real blockers materially change scope.
- Never skip an AC or weaken safety to meet the prompt target.

## 8. Owner Request Package

Consolidate owner-only decisions, sample files, installed-schema evidence, approvals and test outputs into one Wave-level list. For each item state the exact command/action, required environment and inputs, expected output, acceptance threshold and the exact criterion the agent can verify after receipt. State exactly what it blocks. Do not make the owner discover missing requirements through repeated interactions. The ready portion of the Wave proceeds only where independent and safe.

## 9. Safety and execution boundaries

Existing repository/owner constraints remain binding. In particular, no push or merge without separate permission; no migration execution; no operational/persistent/backup/staging/recovery database access or modification; no destructive data operation; no tests reserved to the owner. Do not infer authorization from a Wave Contract.

## 10. Closure

A Wave closes when its contracted work is reconciled, report/checklists/evidence are complete, and all residual Task states are explicitly recorded. Wave closure does not automatically close its member Tasks. Task status changes only in the authoritative Master Packet and only when its original Outcome/AC and verification requirements are met.

## 11. Complete-delivery objective and exit gate
Design each Wave to reach complete delivery with one comprehensive agent prompt, one consolidated owner-run final verification command, and at most one corrective agent prompt only when owner verification reveals actionable failures. Wave closure requires objective exit criteria, evidence for every mandatory AC, reconciled owner output, completed Wave report and checklist, and exact residual owner dependencies. Task closure and Wave closure are tracked separately.

Progress reporting must name its denominator. If the full AC denominator is not established, report **NOT BASELINED** and resolve it before Wave Delivery; never invent a percentage. Keep implementation completion, owner test verification, installed-environment/owner evidence and formal closure as separate states.
