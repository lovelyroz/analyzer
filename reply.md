# گزارش اجرای مأموریت W3 — ۲۰۲۶-۱۲-۲۳

## وضعیت نهایی

**W3 باز می‌ماند (OPEN — OWNER BLOCKED / NOT BASELINED).** شروط Wave Execution Plan برقرار نیستند: Tasks 002، 004، 008 و 010 هنوز وضعیت رسمی PARTIAL دارند و مبنای رسمی پذیرش برای همهٔ آن‌ها کامل نیست. این اجرا یک نقص فنی در مالکیت تراکنش ShareHistory را اصلاح کرد. هیچ تستی اجرا نشد، مطابق دستور کاربر؛ بنابراین اصلاح تازه هنوز شواهد اجرای آزمون ندارد.

## Task 002 — هویت گزارش و مالکیت دوره

- **اصلاح این اجرا:** کدی تغییر نکرد. بازبینی مسیر جاری نشان داد replay هم‌زمانی CODAL، metadata عنوان/URL، payload کامل، انتساب دورهٔ هر fact و نسخه‌گذاری را کنترل می‌کند؛ رگرسیون عنوان و URL پیش‌تر در `src/tests/test_codal_extraction.py` اضافه شده است.
- **تست‌ها:** تست تازه‌ای برای این Task در این اجرا اضافه نشد. نتیجهٔ 15 passed برای همان ماژول، گزارش مالک از اجرای قبلی است و به تغییرات فعلی منتسب نیست.
- **باقی‌ماندهٔ فنی:** در بازبینی من شکاف مستقل دیگری در کد پیدا نشد. تست‌های تغییر جدید این نشست اجرا نشده‌اند.
- **وابستگی مالک:** مبنای رسمی AC، خروجی فقط‌خواندنی تقویم/اسکیما نصب‌شده و نمونهٔ تأییدشدهٔ چنددوره‌ای/نسخه‌ای لازم است. تغییر تقویم خارج از محدوده است.

## Task 004 — PIT و انتخاب ReportVersion

- **اصلاح این اجرا:** کدی تغییر نکرد. رفتار جاری cutoff بر اساس زمان انتشار و انتخاب نسخهٔ منسجم بررسی شد؛ مسیر canonical برای flag غیر Boolean خطای `CANONICAL_VERSION_FLAGS_UNKNOWN` می‌دهد و fail-closed باقی مانده است.
- **تست‌ها:** تست موجود `test_unknown_canonical_report_version_flags_fail_closed` این رفتار را پوشش می‌دهد. تستی در این اجرا اضافه یا اجرا نشد.
- **باقی‌ماندهٔ فنی:** ذخیره‌سازی حالت UNKNOWN در ستون‌های Boolean فعلی ممکن نیست؛ فقط اگر نیاز به ماندگاری UNKNOWN تصویب شود، تصمیم اسکیما لازم خواهد بود. برای رفتار خواندن fail-closed تغییر اسکیما لازم نیست.
- **وابستگی مالک:** مبنای رسمی AC و شواهد redacted از Report/ReportVersion واقعی شامل انتشار، اصلاح، replay و وضعیت audit/restatement.

## Task 008 — FinancialPeriod و معنای زمانی

- **اصلاح این اجرا:** کدی تغییر نکرد. مسیرهای canonical تاریخ جلالی واقعی را در سطح برنامه اعتبارسنجی می‌کنند و قرارداد temporal basis و YTD/standalone در writer و استخراج دوره‌های مستقل پیاده‌سازی شده است. قیود SQL موجود محدوده و ترتیب اجزا را پوشش می‌دهند.
- **تست‌ها:** پوشش مرتبط از قبل در `test_canonical_writer.py`، `test_canonical_queries.py` و `test_task017_model_constraints.py` وجود دارد. تستی در این اجرا اضافه یا اجرا نشد.
- **باقی‌ماندهٔ فنی:** اعتبارسنجی روز کبیسه/روز ماه برای direct SQL در قرارداد فعلی قطعی نیست؛ اضافه‌کردن آن مستلزم تغییر migration/schema است و مجوزی داده نشده است.
- **وابستگی مالک:** تعیین اینکه اعتبارسنجی کامل Jalali برای direct SQL الزام رسمی است یا کنترل سطح برنامه کافی است، به‌علاوهٔ مبنای AC رسمی و شواهد نصب‌شدهٔ تقویم و نمونهٔ چنددوره‌ای تأییدشده.

## Task 010 — تراکنش، retry و ShareHistory

- **اصلاح انجام‌شده:** `record_share_observation()` در `src/ingestion/share_history.py` اکنون درج و refresh را در nested transaction انجام می‌دهد. برخورد قید، تراکنش بیرونی caller را rollback نمی‌کند و به `SHARE_OBSERVATION_CONFLICT` تبدیل می‌شود. توضیح تابع نیز اصلاح شد تا مشخص کند API هویت ثبت‌کننده را از principal احراز‌شده می‌گیرد و callerهای مورداعتماد دیگر مسئول actor identity هستند.
- **تست اضافه‌شده:** `test_share_observation_integrity_conflict_preserves_caller_transaction` در `src/tests/test_canonical_share_history.py` حفظ کار نامرتبط caller را هنگام خطای درج پوشش می‌دهد. تست اجرا نشد. دستور اجرای آن:

  ```powershell
  .\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py
  ```
- **باقی‌ماندهٔ فنی:** آزمون جدید هنوز اجرا نشده است؛ در این اجرا نقص فنی دیگری در مرز transaction شناسایی نشد. مسیر CorporateAction جدیدی ساخته نشد.
- **وابستگی مالک:** مبنای رسمی AC و شواهد پذیرش گسترده‌تر. انتخاب قبلی ShareHistory option A حفظ شده و برای آن تصمیم تازه‌ای درخواست نمی‌شود.

## فایل‌های تغییرکرده در این اجرا

- `src/ingestion/share_history.py`
- `src/tests/test_canonical_share_history.py`
- `database/reports/waves/WAVE_W3_REPORT.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/DB_WORK_LOG.md`
- `reply.md`

`prompt.md` از قبل تغییر محلی داشت و دست‌نخورده ماند. فایل Task Checklist Register در این checkout موجود نیست و فایل گزارش جدیدی ساخته نشد. Wave Plan تغییر وضعیت نداشت، چون W3 همچنان باز است.

## کنترل‌ها و محدودیت شواهد

- تست `src/tests/test_canonical_share_history.py` را مالک اجرا کرد: **27 passed in 4.72s**. دستور اجراشده همان `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py` است. SHA آزمون گزارش نشده و نتیجه به revision خاصی منتسب نمی‌شود؛ من تست را اجرا یا تکرار نکردم.
- هیچ migration یا schema اجرا/تغییر نکرد؛ به دیتابیس عملیاتی دست زده نشد.
- هیچ commit یا push انجام نشد.
- کارهای فنی مستقلی که در کد فعلی قابل تشخیص بودند تا این حد اصلاح شده‌اند؛ اما کامل‌بودن پذیرش فنی Taskها بدون اجرای تست تازه و حل ابهام direct-SQL در Task 008 قابل اثبات نیست. تمام کارهای Wave مستقل از مالک را نمی‌توان با اطمینان کامل‌شده اعلام کرد.