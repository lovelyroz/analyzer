# Database Configuration — Wave Execution Plan V1

**Authority:** The Master Working Packet remains the sole formal authority for Task IDs, Outcomes, Acceptance Criteria, dependencies and formal statuses. This file assigns existing Database Configuration Tasks to execution/control Waves; it does not create or redefine Tasks.

**Task inventory baseline (current 2026-12-21):** Master Packet contains **41 Tasks: 14 DONE / 26 PARTIAL / 1 OPEN** (status-weighted progress 65.85%). The original W0–W8 allocation below covers **38 Tasks**: 12 DONE carry-forwards under W0 and 26 PARTIAL execution members across W1–W8. Tasks 039–041 are separately registered workstreams and are deliberately outside W0–W8 allocation: Task 039 DONE (8/8), Task 040 DONE (4/4), Task 041 OPEN (7/8 AC). Thus the 41-Task dashboard must not be confused with the 38-Task Wave allocation. Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 remain part of the original 38-Task allocation; DB-DES-036/037 are design-document identifiers, not task identities.

## Final Wave allocation

| Wave | Title | Task IDs | Count | Purpose |
|---|---|---|---:|---|
| W0 | Inventory & baseline reconciliation | 006, 014, 015, 018, 024, 028, 029, 030, 031, 032, 034, 038 (DONE carry-forward) | 12 carry-forwards | Preserve the 12 DONE carry-forwards; W0 inventory is CLOSED after Task 036/037 registration; do not reopen any DONE Task. |
| W1 | Integrity parity & model tests | 013, 017 | 2 | Database integrity parity and model/migration verification. |
| W2 | Schema/entity audit & CODAL readiness | 001, 003, 027 | 3 | Schema, Entity/Industry and CODAL readiness evidence. |
| W3 | Report/Period/PIT/atomicity | 002, 004, 008, 010 | 4 | Report identity, period semantics, PIT and ingestion atomicity. |
| W4 | Migration & environment | 005, 011, 012 | 3 | Existing environment evidence and approved migration scope. |
| W5 | BANK standards & semantic mapping | 007, 022, 023 | 3 | BANK reporting standards and metric/mapping semantics. |
| W6 | Shared BANK Template & Excel Adapter | 016, 033 | 2 | Shared Template, adapter readiness and workbook acceptance. |
| W7 | Market/FX/Share standards & ingestion | 009, 021, 025, 035, 037 | 5 | Market/FX/Share contracts, input standards, atomic ingestion and canonical share-count history. |
| W8 | Canonical end-to-end & exit | 019, 020, 026, 036 | 4 | Canonical database/Excel Writer implementation, integration/downstream verification and final exit assessment. |

## Current Wave status snapshot — 2026-12-23

| Wave | Current disposition | Acceptance progress |
|---|---|---|
| W0 | CLOSED — inventory/control baseline | Not applicable; no AC percentage |
| W1 | CLOSED — Tasks 013 and 017 are DONE under Master Packet §9.257 | NOT BASELINED; Task 017 has no numbered AC denominator |
| W2 | CLOSED for its defined scope under Master Packet §9.357; formal member Task labels remain PARTIAL where separate AC denominators are unavailable | NOT BASELINED |
| W3 | OPEN — Tasks 002, 004, 008 and 010 remain PARTIAL; the CODAL replay metadata gap is fixed, while owner evidence and formal Task AC authority remain unresolved | NOT BASELINED |
| W4 | OPEN — migration and installed-environment acceptance remains incomplete | NOT BASELINED |
| W5 | OPEN — BANK semantic/source acceptance remains incomplete | NOT BASELINED |
| W6 | Delivery blocked by owner evidence; Tasks 016/033 remain PARTIAL | 10/15 AC = 66.7% |
| W7 | OPEN — owner evidence/verification remains pending | NOT BASELINED |
| W8 | OPEN — final exit and upstream owner evidence remain pending | NOT BASELINED |

Tasks 039–041 are tracked separately from W0–W8; their statuses are reported in the 41-Task dashboard and Master Packet, not added to a Wave denominator.

## Assignment invariants

1. The W0–W8 allocation covers 38 Tasks: 12 DONE carry-forwards and 26 PARTIAL Tasks. The project dashboard is now 41 Tasks because separately tracked Tasks 039–041 add two DONE and one OPEN; do not merge those populations or alter the original Wave denominators. Task 036/DB-IMPL-001 and Task 037/DB-IMPL-003 are included in the original 38.
2. The 12 DONE Tasks are recorded under W0 for inventory coverage only. Their formal status remains DONE; they are not execution work and are not reopened absent owner instruction or proven regression against original Outcome/AC.
3. Task 035 / DB-ING-008 is confirmed PARTIAL in Master Packet §9.33 and assigned to W7 for delivery. W0 verifies its formal title/status and known residual boundaries only.
4. Task 036 and Task 037 are no longer unresolved. Task 036 maps to DB-IMPL-001 (Master Packet §9.45–§9.49; canonical database/Excel Writer) and Task 037 maps to DB-IMPL-003 (§9.50; canonical share-count history). Their existing implementation reports provide the task scopes and evidence. DB-DES-036/037 remain design-document IDs and are not used as task definitions.
5. W1–W8 membership does not imply that all Tasks are ready. Each Wave must complete Discovery and freeze its contract before Delivery.
6. Dependency order and shared mutable resource conflicts must be verified in each Wave Discovery. If evidence shows an unsafe dependency, adjust sequencing/membership through documented reconciliation without changing Task Outcomes/ACs.
7. Wave progress remains NOT BASELINED until every active member Task's complete authoritative AC inventory is reconciled. W0 uses a coverage checklist, not a fabricated AC percentage.
8. Task status and Wave completion are independent. BLOCKED/PARTIAL criteria remain visible and in progress denominators.
9. This plan assigns the original 38-Task W0–W8 population. The current Master Packet dashboard has 41 Tasks because Tasks 039–041 are separate workstreams and are not members of W0–W8. Other project task registers retain their own authorities and require a separate wave plan.

## Execution order

Default order: W0 → W1 → W2 → W3 → W4 → W5 → W6 → W7 → W8. A later Wave may begin Discovery or collect owner inputs earlier only when its dependencies permit; Delivery may be parallelized only after explicit shared-resource/dependency review.

**Mandatory delivery gate:** Each Wave must satisfy the current governing [Project Execution Control Protocol](بخش کنترل اجرای Wave در همین Wave Plan) before a delivery prompt is issued. The existing assignment/order does not itself establish eligibility. A complete AC traceability matrix, consolidated owner request, one final owner-run command and objective exit criteria are required; otherwise the Wave remains NOT READY / NOT BASELINED.

## Prompt-efficiency target

The planning target remains no more than 25 prompts for the initial reconciliation and eight execution Waves. This is an efficiency target, never a reason to omit an AC, owner decision, verification or safety boundary.

## Wave reports

- [W0 Report](reports/waves/WAVE_W0_REPORT.md)
- [W1 Report](reports/waves/WAVE_W1_REPORT.md)
- [W2 Report](reports/waves/WAVE_W2_REPORT.md)
- [W3 Report](reports/waves/WAVE_W3_REPORT.md)
- [W4 Report](reports/waves/WAVE_W4_REPORT.md)
- [W5 Report](reports/waves/WAVE_W5_REPORT.md)
- [W6 Report](reports/waves/WAVE_W6_REPORT.md)
- [W7 Report](reports/waves/WAVE_W7_REPORT.md)
- [W8 Report](reports/waves/WAVE_W8_REPORT.md)



## 5. ساختار مستندات و گزارش‌های موج

**ساختار الزامی:** در ریشهٔ `database/` فقط سه سند کنترلی وجود دارد: Master Working Packet، همین Wave Execution Plan و `DB_WORK_LOG.md`. گزارش هر موج فقط در `reports/waves/WAVE_W*_REPORT.md` نگهداری می‌شود؛ هر موج دقیقاً یک گزارش زنده دارد. فایل‌های Current State، Task Checklist Register، README، Protocol و Task Prompt مستقل ایجاد یا نگهداری نمی‌شوند؛ محتوای معتبرشان در سه سند اصلی یا گزارش موج مربوط ادغام می‌شود.

- مرجع معماری مصوب: `../12_Database_Architecture_V1.1.md`.
- مرجع وضعیت رسمی Taskها: Master Working Packet.
- مرجع تخصیص و قواعد اجرا: همین فایل.
- مرجع شواهد و چک‌لیست عملیاتی هر موج: همان Wave Report.
- مرجع تاریخچهٔ اقدامات: `DB_WORK_LOG.md`.
- فهرست موج‌ها: W0 تا W8؛ هرکدام یک فایل گزارش متناظر دارند. Tasks 039–041 مستقل از مخرج W0–W8 هستند.

### Progress and closure rules

- Task % = MET authoritative ACs / total authoritative ACs. Wave % = pooled MET ACs / pooled authoritative ACs across member Tasks.
- اگر مخرج کامل و رسمی موجود نیست، **NOT BASELINED** ثبت شود؛ درصد حدس زده نشود.
- Discovery, Delivery و Reconcile checklists جدا از درصد پذیرش‌اند و آن را افزایش نمی‌دهند.
- BLOCKED criteria در مخرج باقی می‌مانند.
- هر Wave Report تاریخچهٔ reconciliation همان موج را نگه می‌دارد؛ آخرین وضعیت تأییدشده وضعیت جاری است.
- Wave closure به‌تنهایی Task را DONE نمی‌کند؛ وضعیت رسمی فقط در Master Packet تغییر می‌کند.

### Consolidated governing protocol (absorbed from PROJECT_EXECUTION_CONTROL_PROTOCOL_V1)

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


### Wave report index (absorbed from فهرست موج‌ها در همین Wave Plan)

# Wave Reports — Database Configuration

Each Wave has one living report file. The report is the operational source for that Wave's progress percentage, stage checklists, Task checklist state, evidence and blockers. Formal Task status/AC authority remains the Master Packet.

## Approved allocation

See [Database Configuration Wave Execution Plan V1](../../WAVE_EXECUTION_PLAN_V1.md) for the W0–W8 allocation. Tasks 039–041 were added later as separate synthetic/CI/G2 workstreams and are not included in the W0–W8 percentage denominator.

## Allocation note

W0 reconciled the original W0–W8 allocation, including Task 036 / DB-IMPL-001 (W8) and Task 037 / DB-IMPL-003 (W7). The current formal project register has since grown to 41 Tasks through separately tracked Tasks 039–041. Those later Tasks must not be silently folded into the original Wave denominator. DB-DES-036/037 remain design-document IDs, not task identities.

## Current execution status (2026-12-21)

آخرین داشبورد Master Packet: **14 DONE / 26 PARTIAL / 1 OPEN از 41 Task**؛ امتیاز وضعیت‌وزنی 65.85%. این عدد به Waveها قابل تعمیم نیست.

| Wave | وضعیت پذیرش | توضیح |
|---|---|---|
| W0 | CLOSED | موج inventory/control؛ درصد پذیرش ندارد. |
| W1 | CLOSED / NOT BASELINED | هر دو Task عضو (013 و 017) طبق Master Packet §9.257 DONE و Outcomeهای موج met هستند؛ درصد پذیرش به‌دلیل نبود مخرج شماره‌گذاری‌شدهٔ Task 017 همچنان NOT BASELINED است. |
| W2 | OPEN / NOT BASELINED | تحویل گزارش شده؛ شواهد محیط/کاتالوگ و پذیرش مالک باقی است. |
| W3 | OPEN / NOT BASELINED | نتایج تست مالک ثبت شده‌اند؛ baseline رسمی و شواهد/تصمیم‌های پذیرش باقی است. |
| W4 | OPEN / NOT BASELINED | شواهد فنی موجود است؛ inventory محیط و گیت‌های migration مالک باقی است. |
| W5 | OPEN / NOT BASELINED | استانداردها و mapping بررسی شده‌اند؛ تأیید معنایی و شواهد مستقل باقی است. |
| W6 | OPEN · 10/15 AC (66.7%) | تنها Wave با denominator رسمی کامل در آخرین داشبورد؛ Discovery 6/6، Delivery 0/5، Reconcile 0/6. |
| W7 | OPEN / NOT BASELINED | source/feed provenance، Share/CorporateAction و نصب/تأیید مالک باقی است. |
| W8 | OPEN / NOT BASELINED | canonical integration و گیت‌های نصب، mapping/approval و خروج نهایی باقی است. |

Taskهای 039–041 جداگانه ثبت شده‌اند: Task 039 DONE در محدودهٔ synthetic schema inventory، Task 040 DONE در محدودهٔ test/fixture/CI reconciliation و Task 041 OPEN · 7/8 AC در محدودهٔ synthetic Market/FX Jalali query harness. این Taskها در درصد W0–W8 ادغام نمی‌شوند.

A Wave is not complete merely because its administrative checklist or regression run is complete. It remains open while any member Task is PARTIAL/OPEN or any authoritative Outcome/AC is unmet. NOT BASELINED means no complete authoritative denominator is available; it does not mean zero progress or failure.
## Reports
- [W0 — inventory and baseline reconciliation](WAVE_W0_REPORT.md)
- [W1 — integrity parity and model/migration tests](WAVE_W1_REPORT.md)
- [W2 — schema/entity inventory and CODAL readiness](WAVE_W2_REPORT.md)
- [W3 — Report/Period/PIT/atomicity](WAVE_W3_REPORT.md)
- [W4 — migration and installed-environment evidence](WAVE_W4_REPORT.md)
- [W5 — BANK standards and semantic mapping](WAVE_W5_REPORT.md)
- [W6 — shared BANK Template and Excel Adapter](WAVE_W6_REPORT.md)
- [W7 — Market/FX/Share standards](WAVE_W7_REPORT.md)
- [W8 — canonical end-to-end and exit assessment](WAVE_W8_REPORT.md)

## Progress rules
- Task % = MET ACs / total authoritative ACs × 100.
- Wave % = pooled MET ACs / pooled authoritative ACs across all member Tasks × 100.
- A Wave is **NOT BASELINED** until every member Task's current AC inventory is reconciled. Do not publish a guessed numeric percentage.
- Discovery, Delivery and Reconcile checklists are reported separately and do not inflate AC progress.
- BLOCKED criteria remain in the denominator.
- Report updates require new evidence; administrative edits alone do not increase progress.
- Each report carries a dated reconciliation history. The latest verified state is the current state; prior entries remain as history.

## Authority
The Task Checklist Register is [گزارش موج مربوط در `reports/waves/`](../../گزارش موج مربوط در `reports/waves/`). Wave Reports are the operational evidence source used to reconcile that checklist. The formal Task/AC/status authority is [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](../../DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md). The global execution rules are [بخش کنترل اجرای Wave در همین Wave Plan](../../بخش کنترل اجرای Wave در همین Wave Plan).


### Former documentation hub rules (absorbed from database/README.md)

# Database Documentation Hub

این پوشه اسناد قرارداد، وضعیت، شواهد و ابزارهای مرتبط با دیتابیس پروژه را نگهداری می‌کند.

## از کجا شروع کنم؟

1. **[وضعیت فعلی پروژه](Master Packet §1.1)** — خلاصهٔ مدیریتی: چه چیزی انجام شده، چه چیزی باقی است و قدم بعدی چیست.
2. **[Database Architecture](../12_Database_Architecture_V1.1.md)** — قراردادها و تصمیم‌های معماری مصوب.
3. **[Master Working Packet](DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md)** — تنها مرجع رسمی شناسه، دامنه، معیار پذیرش و وضعیت Taskها.
4. **[Task Checklist Register](گزارش موج مربوط در `reports/waves/`)** — چک‌لیست اجرایی Taskها؛ بدون اختیار تغییر وضعیت رسمی.
5. **[Wave Execution Plan](WAVE_EXECUTION_PLAN_V1.md)** — تخصیص و ترتیب Waveها.
6. **[Wave Reports](فهرست موج‌ها در همین Wave Plan)** — شواهد و تاریخچهٔ اجرای هر Wave.
7. **[DB Work Log](`DB_WORK_LOG.md` در ریشهٔ `database/`)** — تاریخچهٔ عملیات؛ نه مرجع وضعیت یا پذیرش.

## منابع ساختاری و کمکی
- [Header Dictionary](dictionaries/header_dictionary.json) — دیکشنری ساختاری Headerهای استاندارد.
- `prompts/` — promptهای اجرایی موجود.
- `review/` — یادداشت‌ها و شواهد بازبینی.
- `archive/` — اسناد تاریخی و superseded.

## گزارش‌ها و شواهد
پوشهٔ [reports/](reports/) شامل اسناد تخصصی DB-AUD، DB-DES، DB-ING، DB-MIG، DB-IMPL، DB-TEST و DB-EXIT و نیز شواهد نمونه است. این اسناد قرارداد یا وضعیت رسمی Task را به‌تنهایی تغییر نمی‌دهند.

گزارش‌های کلیدی اخیر:
- [ORM ↔ Migration Parity Matrix — Task 001](reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md)
- [Test Coverage & Integrity Risk Matrix — Task 001](reports/DB_AUD_001_TEST_COVERAGE_RISK_MATRIX_V1.md)
- [Task 001 Closure Decision](reports/DB_AUD_001_FINAL_CONSOLIDATION_AND_CLOSURE_DECISION_V1.md)
- [Excel/CSV-only CODAL retirement decision](reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md)
- [BANK periodic template evidence](reports/DB_ING_006_PARSIAN_BANK_PERIODIC_TEMPLATE_DEFINITION.md)
- [DB Work Log](`DB_WORK_LOG.md` در ریشهٔ `database/`)

## آرشیو
[archive/](archive/) برای اسناد معماری قدیمی و جایگزین‌شده است. آرشیو و گزارش‌های تاریخی برای حفظ منشأ تصمیم‌ها نگهداری می‌شوند و مرجع تصمیم جاری نیستند.

## قواعد نگهداری
- وضعیت Task فقط در Master Working Packet تغییر می‌کند.
- تصمیم معماری فقط در Architecture نهایی می‌شود؛ Master Packet مسیر اجرا و پذیرش را کنترل می‌کند.
- Wave Reports منبع اجرایی شواهد و موانع هر Wave هستند؛ نتیجهٔ آن‌ها برای به‌روزرسانی Checklist Register استفاده می‌شود و پس از reconciliation باید در Master Packet منعکس شود.
- Checklist Register چک‌لیست‌ها را نگه می‌دارد و نباید وضعیت مستقلی مغایر Master Packet بسازد.
- Work Log تاریخچهٔ فشرده است؛ نه checklist، نه مرجع Task و نه جایگزین Master Packet.
- از ساخت گزارش، work log یا checklist موازی برای گام‌های کوچک خودداری شود.
- گزارش تخصصی تا زمانی که شاهد یا تصمیم تاریخی لازم دارد حذف نمی‌شود؛ اسناد کنترلی تکراری و منسوخ فقط پس از انتقال محتوای معتبرشان حذف می‌شوند.
- PDF extraction بازنشسته است؛ ورودی جاری Excel/CSV است. سوابق تصمیم بازنشستگی در گزارش مربوط نگهداری می‌شود.

