مطالعهٔ مراجع تمام شد و طراحی پایلوت آماده است. هیچ فایلی تغییر نکرده است.

### A. Pilot selection

**پایلوت انتخاب‌شده:** اصلاح و اثبات سازگاری integrity بین ORM و migrationها برای سه نقص تأییدشدهٔ source-level (F-01، F-02، F-03) و برابری رفتار Jalali در lineage تاریخی v9 (F-04). این پایلوت زیر **Task 013 · DB-MIG-003** قرار می‌گیرد. شناسهٔ جدیدی ساخته نشده است.

**چرا بهترین آزمایش کنترل‌شده است:**
- **Outcome مستقل و قابل‌راستی‌آزمایی است.** یک سناریو (دیتابیس pre-v2) و پنج حالت NULL، هرکدام با رفتار مشخص SQLite، به‌صورت direct SQL قابل اثبات‌اند.
- **شواهد از قبل موجودند.** ماتریس Parity، ماتریس Coverage و Closure Decision برای هر یافته ردیف مشخص، اولویت و آزمون لازم را داده‌اند و Closure Decision صریحاً توصیه می‌کند این موارد در یک بستهٔ یکپارچه اجرا شوند، نه ریزکار.
- **به تصمیم یا دادهٔ خارجی وابسته نیست.** workbook مستقل، دادهٔ production یا نمونهٔ جدید لازم ندارد و روی دیتابیس‌های disposable تست می‌شود.
- **کار تکراری یا بازگشودن تصمیم قبلی نیست.** Task 013 در Master Packet صراحتاً «همسان‌سازی constraints/schema با قرارداد» را می‌خواهد و این بخش هنوز باز است.

**چرا گزینه‌های دیگر رد شدند:**
- Task 016 و 033 به Template واقعی approved، semantic approval و workbook مستقل نیاز دارند که موجود نیست.
- Taskهای 021 تا 025 منتظر نمونه یا تصمیم مالک‌اند.
- Task 005 به خروجی read-only مالک وابسته است.
- Task 001 ماهیتاً ممیزی است و باقی‌ماندهٔ آن inventory و شواهد محیط نصب‌شده است. اصلاح defectها بهتر است زیر 013 باشد.
- Task 011 به inventory دیتابیس هدف و تصمیم‌های مالک نیاز دارد.

**مرزهای مهم:**
- **اتکا به گزارش‌ها.** من خود source را ندارم و یافته‌ها از گزارش‌های ممیزی آمده‌اند. دستور اجرا agent را موظف می‌کند هر یافته را قبل از تغییر بازتولید کند.
- **اجازهٔ migration جدید.** برای دیتابیس‌هایی که قبلاً به v18 رسیده‌اند، فقط یک migration افزایشی جدید می‌تواند guard را برسانند. ارسال دستور اجرا یعنی اجازهٔ صریح شما برای یک migration افزایشی و forward-only در هر lineage، بدون rebuild مخرب و بدون بازنویسی داده.
- **قرارداد default در F-03.** برای رفع ابهام، پیش‌فرض‌های موجود در migration (`is_active=1` و `scope_json='{}'`) مرجع قرار گرفته‌اند، چون در دیتابیس‌های واقعی هم‌اکنون اجرا شده‌اند. اگر مخالف‌اید، پیش از ارسال دستور بگویید.
- **همپوشانی با Taskهای دیگر.** اثبات‌های F-01 تا F-04 به گیت بستن Task 001 هم کمک می‌کنند و بخشی از تست‌ها در حوزهٔ Task 017 است. این‌ها فقط evidence هستند. پایلوت هیچ Task دیگری را نمی‌بندد و inventory کامل FK/Index را انجام نمی‌دهد.

### B. Final pilot Task

**1. Parent Task:** Task 013 · DB-MIG-003 — تطبیق ORM و schema نهایی. پایلوت یک Outcome جزئی از 013 است و وضعیت PARTIAL آن را تغییر نمی‌دهد.

**2. Outcome:** در هر دو lineage (clean 1–18 و historical-v9 10–19)، schema نهایی چهار نقص تأییدشده را نداشته باشد و این موضوع با تست direct-SQL اثبات شود:
- FKهای حذف‌شدهٔ migration 2،
- پنج حالت NULL که CHECK آن‌ها را رد نمی‌کند،
- اختلاف server default در `canonical_approvals`،
- نبود ماتریس رد تاریخ Jalali روی Market/FX در lineage تاریخی.

**3. Scope**
- **شامل:**
  - بازتولید هر یافته در source؛
  - اصلاح حداقلی ORM/migration؛
  - حداکثر یک migration افزایشی در هر lineage (clean نسخهٔ 19، تاریخی نسخهٔ 20)؛
  - یک ماژول تست متمرکز؛
  - به‌روزرسانی تست‌های موجودی که شمارهٔ نسخهٔ نهایی را assert می‌کنند، بدون تضعیف آن‌ها؛
  - در صورت افزوده‌شدن migration، افزودن ردیف متناظر به جدول §15 در Architecture.
- **حذف‌شده:**
  - سیاست نگهداری objectهای خارجی روی rebuild (F-05)، که تصمیم مالک است؛
  - inventory کامل FK/Index/CHECK و crosswalk (Task 001)؛
  - caller inventory؛
  - هر دسترسی به دیتابیس واقعی یا backup؛
  - اصلاح دیتابیس‌هایی که از قبل migration 2 را اجرا کرده‌اند (به شواهد محیط مالک در Task 005 وابسته است)؛
  - تغییر وضعیت Taskها، Master Packet و `WORKFLOW_RULES.md`.

**4. Acceptance criteria**

- **AC1 — FK تاریخی.** دیتابیس pre-v2 (جدول‌ها موجود، سه ستون غایب، بدون تاریخچهٔ migration) پس از upgrade از مسیر MigrationRunner این FKها را دارد:
  - `financial_metrics.parent_metric_id` به `financial_metrics.metric_id` با `ON DELETE SET NULL`؛
  - `normalized_financial_facts.raw_fact_id` به `raw_financial_facts.raw_fact_id`؛
  - `normalized_financial_facts.mapping_decision_id` به `mapping_decisions.mapping_decision_id`.

  با FK enforcement فعال، orphan در INSERT و UPDATE رد می‌شود و حذف parent مقدار `parent_metric_id` را NULL می‌کند. نتیجهٔ نصب پاک بدون تغییر می‌ماند.
- **AC2 — پنج حالت NULL.** INSERT و UPDATE مستقیم در SQL موارد زیر را رد می‌کند و دلیل رد، guard مورد نظر است:
  - INSTANT با `months_length` برابر NULL؛
  - DURATION با `duration_basis` برابر NULL؛
  - ZERO_FALLBACK با `value_integer` برابر NULL؛
  - INDUSTRY با `industry_code` برابر NULL؛
  - APPROVED با `approved_by` برابر NULL، و RETIRED با `retired_by` برابر NULL.

  کنترل‌های معتبر پذیرفته می‌شوند: INSTANT با 0، ZERO_FALLBACK با 0، REPORTED_NULL با NULL، scope معتبر BANK/INDUSTRY و actorهای معتبر. این رفتار روی clean نهایی، historical-v9 نهایی و (هرجا جدول از metadata ساخته می‌شود) metadata-created برقرار است. اگر ردیف نقض‌کنندهٔ موجود باشد، migration fail-closed می‌شود و هیچ ردیفی بازنویسی یا حذف نمی‌شود. اجرای مجدد idempotent است.
- **AC3 — defaultها.** `canonical_approvals.is_active` و `scope_json` در schema ساخته‌شده از metadata و schema مهاجرت‌شده، در هر دو lineage، server default یکسان دارند. INSERT خامِ بدون هرکدام نتیجهٔ یکسان می‌دهد. ردیف‌های موجود بدون تغییر می‌مانند و نوشتن از مسیر ORM منحرف نمی‌شود.
- **AC4 — Jalali تاریخی.** در lineage تاریخی نهایی، ماتریس direct-SQL تاپل ناقص، تاریخ غیرممکن، مرز سال کبیسه و UPDATE نامعتبر برای Market و FX همان نتیجهٔ clean را دارد. اگر guardی غایب باشد در همین اجرا اضافه می‌شود.
- **AC5 — سلامت lineage و رگرسیون.**
  - هر دو lineage به نسخهٔ نهایی یکسان‌منطق می‌رسند.
  - migration مخرب یا بازنویسی داده وجود ندارد.
  - هر migration تغییرنکرده در lineage‌ها بدون تغییر می‌ماند، مگر اصلاح لازم migration 2.
  - ماژول‌های متمرکز موجود (`test_migration_12_constraints`، `test_historical_v9_recovery_lineage`، `test_stage1_database_integrity`، `test_task017_model_constraints`، `test_canonical_writer`، `test_template_catalog_repository`) بدون تضعیف assertion پاس می‌شوند.
  - یک فرمان دقیق تست مالک ارائه شده است.
- **AC6 — تعیین تکلیف یافته‌ها.** هر یک از F-01 تا F-04 یکی از دو وضعیت را دارد: «اصلاح‌شده با شاهد» یا «بازتولید نشد، با شاهد». محدودیت‌های باقی‌مانده (از جمله DBهای قبلاً مهاجرت‌شدهٔ F-01) صریح و مختصر ثبت شده‌اند.

**5. Dependencies**
- قرارداد migration policy در Architecture §15 (forward-only، بدون بازنویسی بی‌صدا).
- سه گزارش DB-AUD-001: Parity Matrix، Coverage Matrix و Closure Decision.
- fixtureهای موجود lineage تاریخی و migration 12.
- اجازهٔ migration افزایشی که با ارسال دستور اجرا داده می‌شود.

**6. Evidence**
- diff نهایی نگاشت‌شده به AC1 تا AC6.
- نام آزمون‌های جدید و سناریوی هرکدام.
- خروجی واقعی اجرای مالک برای فرمان دقیق.
- وضعیت هر یافته با شاهد.
- فهرست فایل‌های تغییرکرده بدون خروج از scope.

**7. Closure rule:** Outcome پایلوت فقط وقتی پذیرفته می‌شود که:
1. AC1 تا AC6 در diff قابل‌بازبینی باشند.
2. مالک فرمان دقیق را اجرا و pass کامل را گزارش کند.
3. هیچ مورد fail، error یا skip در آزمون‌های جدید نباشد.
4. هیچ وضعیت رسمی توسط agent تغییر نکرده باشد.

وضعیت Task 013 تا reconciliation جداگانهٔ مالک PARTIAL می‌ماند، چون گیت‌های دیگر آن باز است.

### C. One execution prompt

````text
# Execution — Task 013 / DB-MIG-003 pilot: integrity parity of ORM and migration schemas

You are working in the `lovelyroz/analyzer` repository, Database project. Complete the WHOLE outcome below in this single pass. Do not stop after a first step and ask what to do next. Do not ask routine questions or request approval between steps.

## Authority (in order)
1. `12_Database_Architecture_V1.1.md` (esp. §15 Migration Policy)
2. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` (Task 013 entry, §2, §2.1)
3. `database/DATABASE_CURRENT_STATE.md`
4. Evidence only: `DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md`, `DB_AUD_001_TEST_COVERAGE_RISK_MATRIX_V1.md`, `DB_AUD_001_FINAL_CONSOLIDATION_AND_CLOSURE_DECISION_V1.md`

## Outcome
In BOTH lineages (clean 1–18, historical-v9 continuation 10–19), the final schema must be free of four confirmed defects, proven by direct-SQL tests on disposable SQLite databases:
- F-01: migration 2 adds `financial_metrics.parent_metric_id`, `normalized_financial_facts.raw_fact_id` and `mapping_decision_id` by ALTER without the ORM-declared FKs.
- F-02: five CHECKs let SQL-NULL operands through (INSTANT+NULL months_length; DURATION+NULL duration_basis; ZERO_FALLBACK+NULL value_integer; INDUSTRY+NULL industry_code; APPROVED+NULL approved_by and RETIRED+NULL retired_by).
- F-03: `canonical_approvals.is_active` / `scope_json` have server defaults in migrations but not in ORM metadata. Decision already made: the migration defaults (`is_active=1`, `scope_json='{}'`) are authoritative; align ORM metadata to them.
- F-04: the historical-v9 lineage lacks the direct-SQL invalid-Jalali-date matrix for Market and FX that the clean lineage has.

## Step zero: verify before changing
Inspect all relevant source and tests first (runner, models, existing migration/lineage tests, fixtures). Re-verify each finding against the actual code. The audit reports are evidence, not truth. If a finding does not reproduce, do not force a change: record "not reproduced" with the exact code evidence. Then form a complete plan internally and implement everything together.

## Acceptance (finished state, not activities)
AC1. A pre-v2 legacy DB (tables present, the three columns absent, no migration history) upgraded via MigrationRunner has FKs: parent_metric_id→financial_metrics.metric_id ON DELETE SET NULL; raw_fact_id→raw_financial_facts.raw_fact_id; mapping_decision_id→mapping_decisions.mapping_decision_id. With foreign_keys=ON: orphan INSERT/UPDATE rejected; deleting a parent metric NULLs parent_metric_id. Clean-install result unchanged. Do NOT rebuild or retrofit DBs that already recorded migration ≥2; document that as a residual limitation (needs owner installed-schema evidence).
AC2. For each of the five cases, direct-SQL INSERT and UPDATE (change only the targeted operand on an otherwise valid row) are rejected by the intended guard, on clean-final, historical-v9-final, and metadata-created schema where the table is created from metadata. Valid controls still pass (INSTANT+0, DURATION with each allowed basis, ZERO_FALLBACK+0, REPORTED_NULL+NULL, valid COMPANY/BANK-INDUSTRY scope, APPROVED/RETIRED with actors). Pre-existing violating rows make the migration fail closed BEFORE any change, with no rewrite or delete. Re-running is idempotent.
AC3. `canonical_approvals` defaults are identical between metadata-created and migrated schemas on both lineages; raw INSERT omitting each column yields identical values; existing rows unchanged; ORM writes unaffected.
AC4. The same Jalali direct-SQL matrix (incomplete tuple, impossible date, leap-day boundary, invalid UPDATE; Market and FX) passes on historical-v9-final with outcomes equal to clean. If a guard is missing, add it in this pass.
AC5. Both lineages reach consistent final versions. If you add a migration, add exactly one additive forward-only migration per lineage (clean 19, historical 20), preferably trigger-based guards following the migration-12 pattern. Use a table rebuild only if you can prove triggers cannot meet AC2, and then only with the existing rebuild safeguards; otherwise stop and report it as a blocker. Update version-asserting tests without weakening them. Update the Architecture §15 table only to reflect an added migration. The existing focused suites still pass: test_migration_12_constraints, test_historical_v9_recovery_lineage, test_stage1_database_integrity, test_task017_model_constraints, test_canonical_writer, test_template_catalog_repository.
AC6. Each of F-01..F-04 has a disposition (remediated with evidence, or not reproduced with evidence) and residual limitations are stated briefly.

## Constraints
- Disposable test databases only. Never open, migrate, or modify any real, local, backup, staging or recovery database.
- No destructive migration, no table/column drop, no data rewrite or conversion. Never edit already-applied migrations other than the minimal fix to migration 2's ALTER path required by AC1.
- Out of scope: F-05 external-object policy, full FK/index inventory, caller inventory, Task 001 closure, any other Task's work, refactoring, new reports or planning documents.
- Do NOT change any Task status, the Master Packet, or `WORKFLOW_RULES.md`. Add at most one concise Work Log entry only if repository practice requires it.
- Put new tests in ONE focused module (e.g. `src/tests/test_schema_integrity_parity.py`), reusing existing fixtures.

## Testing
Add all tests in this same pass. If the environment lets you run tests, run the focused command and report the real output. Never claim a pass you did not observe. Formal acceptance still requires the owner to run the exact command, so provide it in this form:
`.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_pilot_20261213 <new module> <the six existing modules above>`

## Finish properly
Review the final diff against AC1–AC6 before reporting. Do not weaken any criterion. If you hit a real blocker, state the exact blocker with evidence (file/line, command, output), deliver everything that is independently completable, and do not manufacture progress.

## Final report (concise, no extra files)
1. AC1–AC6 each marked DONE / PARTIAL / NOT DONE / BLOCKED, with evidence.
2. Disposition of F-01..F-04.
3. Changed files, with confirmation nothing outside scope changed.
4. The exact owner test command and any test output you actually observed.
5. Residual limitations.
````

### D. Expected closure evidence

**شواهد لازم برای بسته‌شدن پایلوت:**
1. گزارش نهایی agent با وضعیت AC1 تا AC6 و ارجاع به فایل و خط.
2. فهرست آزمون‌های جدید و سناریوی هرکدام، شامل کنترل‌های معتبر و دو lineage.
3. خروجی کامل و واقعی فرمان تست که مالک اجرا کرده است، بدون fail، error یا skip در آزمون‌های جدید.
4. وضعیت F-01 تا F-04 با شاهد. «بازتولید نشد» فقط با شاهد کد پذیرفته است.
5. فهرست فایل‌های تغییرکرده که نشان دهد migration مخرب، بازنویسی داده، دسترسی به دیتابیس واقعی و تغییر وضعیت Task وجود نداشته است.
6. بازبینی diff توسط شما برای اطمینان از اینکه هیچ معیاری ساکتانه ضعیف نشده است.

**تنها شرایط موجه برای prompt اصلاحی دوم:**
- خروجی اجرای مالک شکست یا خطایی نشان دهد که به پیاده‌سازی همین scope برمی‌گردد. اگر agent نتوانسته تست اجرا کند، همان خروجی مالک مبنای تصمیم است.
- agent blocker واقعی و مستندی گزارش کند (مثلاً نیاز اثبات‌شده به rebuild جدول) و شما برای آن تصمیم یا اجازه بدهید.
- بازبینی diff نشان دهد یکی از AC1 تا AC6 برآورده نشده یا تضعیف شده است.

یافتهٔ جدید، ایرادهای سلیقه‌ای یا گسترش scope دلیل prompt دوم نیست. آن‌ها باید به Task یا Outcome جداگانه ارجاع شوند.