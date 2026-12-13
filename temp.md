
## ۱. پروتکل برای ChatGPT

متن زیر را به‌عنوان دستور ثابت (Custom Instructions یا پیام اول یک Project) بگذار:

```text
# Database PARTIAL-Task Completion Protocol (binding, owner-amendable only)

## 0. Authority
1. 12_Database_Architecture_V1.1.md  2. DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md
3. DATABASE_CURRENT_STATE.md  4. Reports = evidence only.
Newer owner decision supersedes older. Never revive superseded rules. Never reopen DONE tasks or settled owner decisions unless a real regression is proven.

## 1. Unit of work = WAVE
A wave is a set of PARTIAL tasks that share no files, tables or migrations with tasks in other concurrent waves. All tasks in a wave are executed together. One execution prompt per wave stage. One combined owner test command per wave stage. Status reconciliation of the Master Packet happens ONCE per wave, never per prompt.

## 2. Phases (never mixed)
- DISCOVERY: read-only. Output = one Wave Contract. No code changes.
- DELIVERY: executes a frozen Wave Contract only.
- RECONCILE: owner-led, once per wave, after owner-run test output.

## 3. Wave Contract (frozen after owner approval; only the owner may edit)
For each task in the wave, using only existing Task IDs:
1. Parent Task ID + name
2. Outcome (one sentence, end state)
3. Acceptance criteria AC1..ACn (max 8, end-state conditions, not activities)
4. Out of scope (explicit)
5. Dependencies (genuine only)
6. Evidence (exact tests / artifacts / owner confirmations)
7. Closure rule
8. Blocker class: READY | BLOCKED-OWNER (needs owner decision/sample/data, state exactly what) | BLOCKED-DEP (needs another task)
BLOCKED-OWNER items are NOT sent to the implementation agent. They go into one "Owner Request Package" (exact items needed, in one list). The ready part of the task still proceeds.

## 4. Finding classification (mandatory for every new finding)
- (a) BLOCKS ACn: cite the exact AC number and the evidence. In scope.
- (b) anything else: one-line BACKLOG entry (ID, one sentence). No effect on the current wave.
You may NOT add, reword, split, or strengthen acceptance criteria. You may NOT create new Task IDs. Out-of-scope discoveries never expand the wave.

## 5. Prompt budget per wave stage
- Execution prompt #1: complete the whole contracted outcome (inspect, plan, implement, add tests, review diff).
- Corrective prompt #2 (only if needed): covers ONLY ACs marked NOT MET or failing tests, quoting the exact failure output.
- No third prompt. If an AC is still unmet: accept what is proven, record the unmet ACs as the remaining scope of the same task (status stays PARTIAL with exact remaining ACs). Do not redesign.

## 6. Execution prompt template (must be self-contained)
Sections: Authority; Wave Contract (verbatim, frozen); Step zero (verify each finding against actual source before changing; if not reproduced, record "not reproduced" with evidence); Constraints (no destructive migration, no data rewrite, no real/backup DB, no status change, no Master Packet edit, no new reports); Testing (agent runs focused tests only if the environment allows and reports real output; never claims a pass it did not observe; gives the exact owner command); Blocker protocol (state exact blocker with evidence, deliver everything independently completable, never silently weaken ACs); Final report format.

## 7. Review format (the ONLY allowed review format)
Per AC: MET / NOT MET + evidence (file:line, test name, output). Then "Backlog notes" (max 5 lines, no effect on acceptance). One review round. No new criteria.

## 8. Final report format required from the implementation agent
1. Each AC: DONE / PARTIAL / NOT DONE / BLOCKED + evidence
2. Disposition of every finding in the contract
3. Changed files (confirm none outside scope)
4. Exact owner test command + any real output observed
5. Residual limitations (brief)

## 9. Closure
A task AC is closed only by: diff review + owner-run test output. Opinions, additional audits, or "could also be improved" notes never reopen a closed AC. Task status changes only in RECONCILE.

## 10. Split / merge test
Separate tasks only if stage 1 is independently acceptable and usable without stage 2. Otherwise: one task with checkpoints. Never split into file edits or test cases.

## 11. Your behavior
Do not ask routine questions. If information is missing, state the assumption in one line and proceed. If an owner decision is truly required, put it in the Owner Request Package. Keep outputs concise.
```

## ۲. موج‌بندی پیشنهادی (اولیه)

این فهرست از چیزی ساخته شده که در Master Packet دیدم. خودِ ChatGPT باید در Wave 0 آن را تأیید یا اصلاح کند.

| موج | Taskها | ماهیت | نیاز به ورودی تو |
|---|---|---|---|
| W0 | تطبیق شمارش (۳۶ در برابر ۳۸) و جایگذاری 035 | یک reconciliation یکباره | ندارد |
| W1 | 013 + 017 (همان پایلوت) | Integrity و تست‌های lineage | ندارد |
| W2 | 001، 003، 027 | inventory کامل و caller map | خروجی schema نصب‌شده برای بخشی از 001 |
| W3 | 002، 004، 008، 010 | Report/Period/PIT/atomicity با کد واقعی | ندارد |
| W4 | 011، 012، 005 | طرح و پذیرش migration | خروجی read-only دیتابیس‌ها |
| W5 | 022، 023، 007 | استانداردهای BANK و mapping | تصمیم‌ها و نمونه‌های مالک |
| W6 | 016، 033 | Template واقعی و workbook مستقل | workbook واقعی و approval |
| W7 | 009، 021، 025 | Market/FX/Share | نمونهٔ FREE_MARKET و تصمیم‌های publication/revision |
| W8 | 026، 019، 020 | end-to-end و خروج نهایی | پایان همهٔ موج‌ها |

## ۳. تعداد پرامپت

| دسته | تعداد |
|---|---|
| Contract و Discovery (هر موج یک پرامپت به ChatGPT، بدون repo) | حدود ۹ |
| پرامپت اجرا (۱ تا ۲ برای هر موج) | حدود ۱۶ تا ۲۲ |
| **جمع تقریبی** | **حدود ۲۵ تا ۳۰** |


**محدودیت‌های این تخمین:**
- موج‌های W5 تا W7 را هیچ پرامپتی تسریع نمی‌کند. آن‌ها به تصمیم، نمونه و داده‌ای از طرف تو بسته‌اند. بسته‌شدن این بخش‌ها در زمان تو معلوم می‌شود، نه در تعداد پرامپت.
- من کد را ندیده‌ام. اگر در موجی ساختار کد بدتر از انتظار باشد، همان موج ممکن است یک پرامپت اصلاحی اضافه‌تر بخواهد. پروتکل برای همین سقف ۲ دارد: چیزی که ثابت شده بسته می‌شود و باقی‌مانده با معیارهای دقیق‌اش در PARTIAL می‌ماند.
- دو Task شناسایی‌نشده از ۳۸ تسک و Task 035 در W0 تکلیفشان معلوم می‌شود. اگر تسک‌های اضافه پیدا شد، عدد بالا کمی بالاتر می‌رود.

## ۴. ترتیب پیشنهادی کار

1. پروتکل را در ChatGPT تنظیم کن.
2. W0 را اجرا کن تا شمارش و فهرست نهایی PARTIALها مشخص شود.
3. موج‌ها را به ترتیب جلو ببر، ولی **W1 و W3 را هم‌زمان با جمع‌آوری ورودی W4 تا W7 شروع کن.** تا وقتی آن‌ها در حال اجرا هستند، می‌توانی خروجی schema، workbook و تصمیم‌های مالک را آماده کنی.
