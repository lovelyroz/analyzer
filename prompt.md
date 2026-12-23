# مأموریت اجرایی W3 — تکمیل و بستن واقعی

**Repository:** `lovelyroz/analyzer`  
**Branch مبنا:** `master`  
**Tasks:** 002, 004, 008, 010  
**اولویت:** بالا  
**هدف:** تکمیل تمام کارهای فنی قابل‌انجام، رفع شکاف‌های واقعی، اجرای تست‌ها و آماده‌سازی شواهد لازم برای بستن W3.

## 1. اختیار اجرایی

مالک مخزن صریحاً اجازه داده است که روی مخزن کار کنی و اصلاحات لازم را انجام دهی.

مجاز هستی:
- کل source و اسناد مرتبط را بررسی کنی.
- کدهای معیوب را اصلاح کنی.
- تست‌های regression اضافه و تست‌های مرتبط را اجرا کنی.
- اسناد موجود را با وضعیت واقعی کد تطبیق دهی.
- commitهای مستقل و کوچک ایجاد کنی.
- در صورت نیاز، چند دور اصلاح و تست را تا رفع کامل مشکلات ادامه دهی.

اما این موارد بدون مجوز جداگانه ممنوع‌اند:
- تغییر schema یا ایجاد migration جدید.
- اجرای migration یا دسترسی نوشتنی به دیتابیس عملیاتی.
- تغییر داده‌های واقعی.
- تغییر وضعیت رسمی Taskها یا معیارهای پذیرش بدون مرجع معتبر.
- حذف یا تضعیف تست‌ها برای سبز شدن نتیجه.
- ساخت شواهد واقعی، خروجی محیط نصب‌شده یا نمونهٔ منبع تأییدشده به‌صورت فرضی.

## 2. ابتدا baseline را تثبیت کن

قبل از هر تغییر:

1. وضعیت working tree، branch و HEAD را بررسی کن.
2. تغییرات محلی موجود را حفظ کن و هیچ تغییر ناشناخته‌ای را overwrite نکن.
3. گزارش W3 و اسناد مرتبط را بخوان.
4. commitهای قبلی مربوط به Tasks 002، 004، 008 و 010 را بررسی کن.
5. تغییرات قبلی را دوباره‌کاری نکن.
6. baseline دقیق شامل HEAD SHA، فایل‌های dirty و تست‌های قبلاً گزارش‌شده را ثبت کن.

آخرین اصلاح شناخته‌شده در تست‌های Stage5:
`9fd64cfdf68469d50511a46b738164890a9e9d43`

این SHA را فقط نقطهٔ شروع تاریخی بدان؛ HEAD واقعی مخزن را خودت بررسی کن.

## 3. اجرای Task 002 — Report identity و Period ownership

موارد زیر را end-to-end بررسی کن:

- هویت پایدار Report و tracking identity.
- CODAL replay و تشخیص duplicate در برابر conflict.
- کنترل تغییر metadata شامل title و source_url.
- کنترل payload و مجموعهٔ factها.
- late-arriving report و publication timestamp.
- انتساب period در سطح هر fact.
- مرز legacy FinancialPeriod در برابر CanonicalFinancialPeriod.
- مصرف‌کننده‌های period در Forecast، KPI، Valuation و Decision.
- رفتار تغییر fiscal calendar پس از ثبت period.

هر شکاف واقعی در کد را اصلاح و برای آن regression test بنویس.

تغییر fiscal calendar پس از ثبت period نباید با تغییر بی‌نسخهٔ تاریخچه انجام شود.

تمام callerها و consumerهای قابل‌کشف را از روی source شناسایی کن. موارد external یا dynamic که از source قابل اثبات نیستند را صریحاً فهرست کن.

**خروجی Task 002:** نقشهٔ Report → ReportVersion → Facts → Period → Consumers، تست‌های regression و فهرست شواهد واقعی موردنیاز مالک.

## 4. اجرای Task 004 — PIT و ReportVersion

موارد زیر را بررسی کن:

- cutoff بر اساس publication datetime.
- انتخاب نسخهٔ سازگار و coherent.
- supersession و restatement.
- audit state و UNKNOWN.
- tie در رتبهٔ نسخه‌ها.
- late arrival و correction/replay.
- فیلتر report_type و جداسازی نسخه‌های گزارش‌های مختلف.
- رفتار fail-closed در legacy و canonical readers.

رفتار فعلی `CANONICAL_VERSION_FLAGS_UNKNOWN` را حفظ کن.

اگر مدل فعلی قادر به نمایش یک وضعیت نیست، دقیقاً مشخص کن مشکل در read behavior است یا persistent representation. برای حل آن بدون مجوز schema تغییر نده.

**خروجی Task 004:** ماتریس انتخاب نسخه، سناریوهای ambiguity، تست‌های regression و فهرست شواهد واقعی ReportVersion موردنیاز.

## 5. اجرای Task 008 — FinancialPeriod و Temporal semantics

موارد زیر را بررسی کن:

- اعتبارسنجی اجزای تاریخ جلالی.
- leap year و آخرین روز ماه.
- ترتیب start و end.
- temporal_type.
- duration_basis.
- YTD در برابر STANDALONE.
- period assignment در سطح fact.
- تطبیق writer، model، adapter و reader.
- محدودیت‌های اعتبارسنجی application-level در برابر DB-level.
- وضعیت migration lineage و قیود مستقیم SQL.

هر نقص قابل‌رفع در سطح برنامه را اصلاح و تست کن.

برای direct-SQL Jalali validity، بدون مجوز migration اقدام نکن. مشخص کن آیا قرارداد رسمی موجود این الزام را تحمیل کرده یا تصمیم مالک لازم است.

**خروجی Task 008:** ماتریس اعتبارسنجی تاریخ، temporal semantics، پوشش تست و محدودیت‌های DB-level.

## 6. اجرای Task 010 — Atomicity و Transaction ownership

تمام مسیرهای مرتبط را بررسی کن:

- Market ingestion.
- FX ingestion.
- Excel canonical ingestion.
- CODAL ingestion.
- ShareHistory.
- retry و conflict handling.
- caller-owned transaction.
- savepoint و rollback boundaries.
- actor attribution و authenticated principal.
- CorporateAction writer و caller واقعی.

اصلاح ShareHistory با nested transaction و flush قبل از savepoint را بررسی کن. رفتار حفظ کارهای نامرتبط caller هنگام conflict باید با تست اثبات شود.

تصمیم قبلی مالک دربارهٔ ShareHistory option A پابرجاست؛ آن را دوباره باز نکن.

اگر CorporateAction writer یا caller فعالی وجود ندارد، همین واقعیت را با محدودهٔ جست‌وجو ثبت کن؛ مسیر فرضی ایجاد نکن.

**خروجی Task 010:** نقشهٔ transaction boundaries، تست atomicity و فهرست شکاف‌های واقعی.

## 7. تست و verification

تست‌ها را در محیط محلی مجاز اجرا کن.

حداقل موارد زیر را پوشش بده:

- تست‌های اختصاصی هر چهار Task.
- تست‌های regression جدید.
- تست‌های مرتبط با consumerهای downstream.
- تست‌های مشترک مربوط به period، PIT و atomicity.
- در پایان، مجموعهٔ کامل تست‌های مرتبط W3.

قواعد:

1. تست شکست‌خورده را حذف یا تضعیف نکن.
2. validation تولید را برای عبور fixture دور نزن.
3. هر نتیجه را به SHA دقیق همان revision نسبت بده.
4. command کامل، تعداد pass/fail و مدت اجرا را ثبت کن.
5. اگر تستی به دلیل محیط اجرا نشد، آن را skipped یا unverified گزارش کن؛ موفق اعلام نکن.
6. تست‌های owner-run تاریخی را به‌عنوان اجرای خودت گزارش نکن.

## 8. اسناد و گزارش‌ها

اسناد موجود را به‌روزرسانی کن، نه اینکه اسناد تکراری بسازی.

حداقل:
- `database/reports/waves/WAVE_W3_REPORT.md`
- اسناد design/audit/test مرتبط با چهار Task، در صورت نیاز واقعی.
- `database/DB_WORK_LOG.md`
- `reply.md` به‌عنوان گزارش تحویل اجرای خودت.

در گزارش W3:
- وضعیت هر Task را جداگانه اعلام کن.
- تست‌ها را با SHA دقیق ثبت کن.
- منبع شواهد را مشخص کن.
- کارهای انجام‌شده را از شواهد مالک‌محور تفکیک کن.
- هیچ AC یا درصد پیشرفتی را بدون مرجع رسمی نساز.

## 9. شرط واقعی خاتمه

مأموریت را تا زمانی ادامه بده که:

- تمام شکاف‌های فنی قابل‌رفع در محدوده برطرف شده باشند.
- regressionهای مربوط اضافه شده باشند.
- تست‌های مرتبط اجرا و سبز شده باشند.
- source-to-consumer trace برای هر Task تکمیل شده باشد.
- اسناد موجود با وضعیت واقعی source هماهنگ شده باشند.
- commitهای نهایی ایجاد شده باشند.
- موانع غیرقابل‌رفع توسط ایجنت به‌صورت دقیق و حداقلی مشخص شده باشند.

اگر برای یک Task فقط مدرک واقعی مالک یا تصمیم رسمی باقی مانده، کارهای مستقل را متوقف نکن. همهٔ کارهای قابل‌انجام را تمام کن و مانع را با درخواست دقیق تحویل بده.

**هیچ‌گاه صرفاً برای اعلام موفقیت، W3 را Done نکن.**

## 10. قالب گزارش نهایی اجباری

گزارش نهایی باید شامل این موارد باشد:

### A. وضعیت کلی
- W3: DONE / PARTIAL / BLOCKED
- دلیل دقیق انتخاب وضعیت.

### B. وضعیت هر Task
برای هر یک از 002، 004، 008 و 010:
- وضعیت قبل و بعد.
- نقص‌های کشف‌شده.
- اصلاحات انجام‌شده.
- فایل‌های تغییرکرده.
- تست‌ها و نتایج.
- شواهد باقی‌مانده.

### C. Commit inventory
برای هر commit:
- SHA کامل.
- عنوان.
- فایل‌های اصلی.
- دلیل تغییر.

### D. Test evidence
- command کامل.
- تعداد passed و failed.
- مدت اجرا.
- SHA تست‌شده.

### E. Traceability matrix
`Requirement → Source → Implementation → Test → Evidence → Status`

### F. Owner dependencies
فقط مواردی که واقعاً به مالک وابسته‌اند:
- چه مدرکی؟
- از کدام محیط؟
- با چه فرمت؟
- برای اثبات کدام شرط؟
- آیا بدون آن می‌توان Task را بست؟

### G. نتیجهٔ نهایی
صریح بگو:
- چه چیزهایی واقعاً تمام شده‌اند؟
- چه چیزهایی هنوز باز هستند؟
- آیا W3 طبق قواعد رسمی قابل‌بستن است؟
- اگر نیست، حداقل اقدام باقی‌ماندهٔ مالک چیست؟

## دستور نهایی

این مأموریت را به یک source review سطحی یا نوشتن گزارش محدود نکن.

**کد را بررسی کن، نقص را پیدا کن، اصلاح کن، تست بنویس، تست را اجرا کن، نتیجه را با SHA ثبت کن و کار را تا پایان تمام کن.**

برای کارهای قابل‌انجام منتظر تأیید مرحله‌ای من نمان. در عین حال، از مرزهای مجوز بالا خارج نشو.

معیار موفقیت، تحویل یک مخزن اصلاح‌شده و قابل‌راستی‌آزمایی است؛ نه صرفاً یک گزارش مثبت.