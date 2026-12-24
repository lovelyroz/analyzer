# Database Configuration — Consolidated Wave Execution Plan (V2)

**Authority:** The Master Working Packet remains the sole formal authority for Task IDs, Outcomes, Acceptance Criteria, dependencies and formal statuses. This plan only groups existing Tasks into executable Waves; it does not create or redefine Tasks.

**Supersession:** This three-wave allocation supersedes the former W0–W8 execution allocation. W0–W8 reports remain historical evidence and are not active Waves. Completed Tasks are not reopened. No formal Task status or AC is changed by this reassignment.

## Remaining Task inventory

Current formal register: **41 Tasks = 17 DONE / 24 PARTIAL / 0 OPEN**.

- **17 DONE:** excluded from execution Waves; retain their existing acceptance evidence.
- **21 PARTIAL with active residual work:** assigned exactly once to N1–N3 below.
- **3 PARTIAL carryovers with no remaining action in their agreed W2 scope:** Tasks **001, 003 and 027**. Their formal status remains PARTIAL because their independent numbered AC denominator was not established. Do not reopen them or create work merely to force a DONE label. Revisit only if the authoritative Task Outcome/AC is formally baselined or a reproducible regression is found.

| New Wave | Title | Task IDs | Count | Purpose |
|---|---|---|---:|---|
| **N1** | Period, PIT and Migration Safety Foundation | 002, 004, 005, 008, 010, 011, 012 | 7 | Resolve report/period/PIT/atomicity foundations; establish installed-environment evidence and safe migration readiness/rehearsal. |
| **N2** | Semantic Standards and Market/FX/Share Feeds | 007, 009, 021, 022, 023, 025, 035, 037 | 8 | Complete BANK Metric/Dimension standards and non-financial Feed contracts, atomic Market/FX ingestion and canonical ShareHistory. |
| **N3** | Canonical Excel Delivery and Final Exit | 016, 019, 020, 026, 033, 036 | 6 | Complete shared Template/Adapter acceptance, canonical Excel integration and downstream contracts, then final exit assessment. |

**Allocation check:** 7 + 8 + 6 = 21 active Tasks. No active Task is omitted or assigned twice. Tasks 001/003/027 are explicitly excluded as formal-status carryovers; DONE Tasks are excluded.

## Dependency and execution order

Default delivery order: **N1 → N2 → N3**.

1. **N1 → N2:** N1 establishes the Report/Period/PIT, transaction and migration/installed-target boundaries. N2 may perform read-only Discovery earlier, but no implementation may assume a migration is installed or a target is approved.
2. **N2 internal dependencies:** Task 035 consumes the contracts in 009/021/025. Task 037 establishes canonical ShareHistory before Task 019 accepts Stage 5 weighted-share behavior in N3. Tasks 007/022/023 establish semantic Metric/Dimension and BANK standard decisions before N3 Template/Adapter acceptance.
3. **N2 → N3:** N3 depends on approved semantics, Feed/Share boundaries, and N1's period/PIT/migration evidence. Candidate workbooks, mappings or templates are not production-approved until the owner evidence required by their original Task Outcomes is present.
4. **N3 final gate:** Task 020 is assessed last, after the relevant Outcomes in N1 and N2 and the canonical Excel/downstream work in N3 have evidence. It must not be used to bypass an upstream blocker.

## Wave contracts — scope and non-negotiable boundaries

### N1 — Period, PIT and Migration Safety Foundation

**Members:** 002, 004, 005, 008, 010, 011, 012.

- Reconcile legacy and canonical Report/ReportVersion identity, period ownership, Jalali temporal semantics, PIT selection and current atomicity behavior.
- Close actionable source/test/documentation gaps within the existing Task Outcomes; preserve the distinction between source-defined migration lineage and installed-target evidence.
- Obtain only missing owner evidence: other configured environment inventories (if any), sanitized real Report/ReportVersion identity and publication/replay evidence, and approved multi-period temporal source evidence.
- Complete target-specific migration plan, data-preservation disposition and isolated rehearsal evidence for the current clean and historical-v9 lineages.
- **Hard boundary:** no agent-run migration, no migration on operational/backup/recovery DBs, no production data rewrite, and no destructive action. Owner approval and target-specific preservation evidence are prerequisites to any future deployment.

**Exit:** Each included Task is reconciled against its existing Outcome/AC; all agent-actionable implementation/test gaps are addressed; installed-target and owner-only gaps are explicit; migration plans/rehearsals are tied to exact lineage and revision; no unsupported claim of migration deployment or operational acceptance.

### N2 — Semantic Standards and Market/FX/Share Feeds

**Members:** 007, 009, 021, 022, 023, 025, 035, 037.

- Finalize the BANK monthly and periodic semantic distinctions without conflating structural Standard Headers with Metrics.
- Reconcile candidate Metric/Dimension identities, units, sign, temporal basis, mapping and approval behavior; do not silently approve candidates or overwrite protected JSON.
- Complete MarketDaily/FX/Share/CorporateAction input contracts, source identity, publication/availability, revision/correction and provenance boundaries.
- Close actionable Market/FX atomic-ingestion gaps and canonical ShareHistory/UI integration where a real host exists.
- Obtain owner-only evidence for independent BANK period workbooks, corrected hash/geometry, authenticated source identity, FREE_MARKET sample/provenance, and Share/CorporateAction policy.
- **Hard boundary:** no Feed activation, no semantic mapping approval by inference, no synthetic evidence represented as real-source acceptance, and no production data changes.

**Exit:** Existing standards and mapping contracts are reconciled; every candidate/approved distinction is explicit; implementation/test gaps in Market/FX/Share are closed; real-source and owner-approval blockers are evidenced without inventing values or approvals.

### N3 — Canonical Excel Delivery and Final Exit

**Members:** 016, 019, 020, 026, 033, 036.

- Complete shared BANK Template identity/geometry and deterministic Matcher/Adapter acceptance.
- Integrate the canonical Excel path through Admission, Writer, ReportVersion, period/fact/provenance persistence and downstream Stage 5/Forecast consumers.
- Reconcile the CODAL-specific caller path separately from the generic Excel writer; do not claim canonical CODAL production wiring where only generic Excel is implemented.
- Close canonical Writer lifecycle/PIT and historical migration-lineage/installed-target gaps only against N1 evidence and owner-approved source/template/semantic bindings.
- Assess all original global exit criteria in Task 020 after upstream gates are resolved; report each as PASS/BLOCKED/OPEN with evidence.

**Exit:** Template and independent later-period evidence are accepted under original Task criteria; canonical Excel and downstream behavior are verified; CODAL-specific integration is accurately classified; all Task 020 exit criteria have evidence-backed dispositions. No global project closure is claimed while any critical upstream criterion remains BLOCKED/OPEN.

## Progress and acceptance rules

- Master Packet is the sole authority for Task Outcomes, ACs and formal statuses.
- Do not invent or promote narrative design clauses into formal ACs. Reconcile each existing AC before publishing a numeric Wave percentage.
- If any member Task lacks a complete authoritative AC denominator, the Wave is **NOT BASELINED**. Task 016/033's known 10/15 (66.7%) remains a Task-pair subscore only; it is not the N3 Wave percentage.
- Discovery, Delivery and Reconcile checklists are reported separately from acceptance progress.
- A Wave may finish its own delivery while a Task remains PARTIAL only when all agent-actionable work is complete and the exact owner-only blocker is evidenced.
- Do not change formal Task statuses during delivery; update them only in the Master Packet after evidence-based reconciliation.
- Owner-reserved tests remain owner-run. Provide one consolidated PowerShell verification command per Wave, based on current source and the exact frozen scope. Record test results only from the owner's actual terminal output; record the tested revision when supplied, and explicitly mark it unknown when the output omits a SHA rather than discarding valid owner-run results or inventing a revision. Do not rerun an unchanged bundle merely to obtain a SHA. If later changes touch tested code/tests, request only the affected focused tests.
- Local agents may change code/tests and prepare complete evidence, but must leave all changes uncommitted for the owner to review and commit. **No commit or commit-message requirement.**

## Active Wave reports

- [N1 Report](reports/waves/WAVE_N1_REPORT.md)
- [N2 Report](reports/waves/WAVE_N2_REPORT.md)
- [N3 Report](reports/waves/WAVE_N3_REPORT.md)

Historical evidence only (not active Waves): W0–W8 reports in reports/waves/.

## 5. ساختار مستندات و گزارش‌های موج

> **مرزبندی تاریخچه:** از این نقطه به بعد، متن‌های جذب‌شده و نقل‌قول‌های قدیمی ممکن است به W0–W8، موجودی ۳۸ Task یا ترتیب قبلی اشاره کنند. این موارد صرفاً سابقهٔ ممیزی‌اند؛ تخصیص و ترتیب اجرایی معتبر فقط همان N1–N3 در ابتدای این سند است. هیچ جدول یا ارجاع تاریخیِ W0–W8 در ادامه، موج فعال ایجاد نمی‌کند.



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
- Distinguish an incomplete design from an absent formal denominator. If an existing Outcome/AC, scope, dependency, required change or test is unknown in a way the agent can resolve, mark the Wave **NOT READY** and resolve it before Delivery. If no complete authoritative numbered AC inventory exists, preserve formal acceptance as **NOT BASELINED**; do not invent a denominator. Delivery may proceed and later close when every existing Outcome and available AC is reconciled, every agent-actionable gap is complete, and the exact remaining owner-only gates are evidenced. Never invent or weaken ACs.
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

## 10. Delivery closure and formal acceptance

A Wave has two separately reported states: **delivery disposition** and **formal acceptance**. Delivery is closed when the contracted work has been reconciled, the Wave report/checklists/evidence are complete, all agent-actionable in-scope work is done, and every remaining dependency is an exact owner-only gate with its required evidence/action recorded. A Task may remain PARTIAL or BLOCKED for those owner-only gates. Delivery closure does not change any Task status or establish formal Wave acceptance.

Formal Wave acceptance closes only when its authoritative Outcome/AC requirements are evidenced and the Master Packet supports that disposition. If any member Task lacks a complete authoritative numbered AC denominator, formal Wave acceptance remains **NOT BASELINED**; if an established criterion or owner gate remains unmet, formal acceptance remains open. Task status changes only in the authoritative Master Packet and only when its original Outcome/AC and verification requirements are met.

## 11. Complete-delivery objective and exit gate
Design each Wave to reach complete delivery with one comprehensive agent prompt, one consolidated owner-run final verification command, and at most one corrective agent prompt only when owner verification reveals actionable failures. **Close delivery** when objective delivery criteria are met: original Outcomes and all available authoritative ACs have been reconciled; all agent-actionable implementation, test and documentation gaps are addressed; owner-run evidence is recorded when available and accurately scoped; the Wave report and checklist are complete; and remaining owner-only dependencies are exact, necessary and paired with the evidence/action required. Do not keep delivery open solely because an owner-only gate cannot be completed by the agent.

**Formal acceptance is a separate state.** Acceptance requires evidence for every mandatory authoritative AC, reconciled owner output, and the formal status basis in the Master Packet. If the complete authoritative AC denominator is absent, preserve **NOT BASELINED** and do not calculate a percentage or claim formal acceptance. Missing owner evidence for an established AC keeps formal acceptance open. A delivery-closed Wave may therefore have formal acceptance NOT BASELINED/OPEN and member Tasks PARTIAL/BLOCKED. No Task status or AC is promoted by delivery closure.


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

A **delivery disposition** is not closed merely because its administrative checklist or regression run is complete: every agent-actionable in-scope gap must be addressed, and all remaining owner-only gates must be explicit. A delivery may then be marked **DELIVERY CLOSED — OWNER GATES REMAIN** even while a member Task is PARTIAL/BLOCKED. **Formal Wave acceptance** remains open while any established authoritative Outcome/AC is unmet, and remains **NOT BASELINED** when a complete authoritative denominator is unavailable. Keep both states visible; neither delivery closure nor test counts change formal Task status.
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

