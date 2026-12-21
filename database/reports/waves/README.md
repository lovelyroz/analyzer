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
The Task Checklist Register is [TASK_CHECKLIST_REGISTER.md](../../TASK_CHECKLIST_REGISTER.md). Wave Reports are the operational evidence source used to reconcile that checklist. The formal Task/AC/status authority is [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](../../DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md). The global execution rules are [PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md](../../PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md).
