# DB-IMPL-003 — وضعیت اجرا

پیاده‌سازی DB-IMPL-003 اکنون PARTIAL است. مدل `CanonicalShareObservation`، تاریخ شروع استفادهٔ صریح شرکت، Migration 11، سرویس ورود دستی و فرم ثبت تاریخچه در پیاده‌سازی پایه قرار دارند. در این ادامه موارد زیر اضافه شدند:

- محاسبهٔ ordinal و فاصلهٔ روز جلالی با API `jdatetime` و تبدیل cutoff آگاه UTC به تاریخ تهران با `Asia/Tehran`.
- خواندن PIT فقط از مشاهده‌های canonical، با فیلتر هم‌زمان `recorded_at <= cutoff` و تاریخ مؤثر تا روز جلالی cutoff؛ زنجیرهٔ اصلاحات در همان cutoff resolve می‌شود.
- میانگین وزنی runtime برای بازهٔ `FinancialPeriod` با وزن روزهای جلالی و پوشش کامل بازه؛ سابقهٔ اولیه به عقب تعمیم داده نمی‌شود و صفر از نبود داده جدا می‌ماند.
- اتصال این مقدار فقط به مسیر canonical Stage 5، به همراه شناسهٔ مشاهده، تاریخ مؤثر، زمان ثبت و علت unavailable در audit. مسیر legacy share history استفاده نمی‌شود و شاخهٔ legacy تغییر نکرده است.

فایل‌های تغییرکرده در این ادامه: `requirements.txt`; `src/core/jalali.py`; `src/forecast/canonical_queries.py`; `src/forecast/canonical_adapter.py`; `src/forecast/service.py`; `src/ui/share_history.py`; `src/tests/test_jalali_contract.py`; `src/tests/test_canonical_share_history.py`; `src/tests/test_canonical_stage5_adapter.py`; `src/tests/test_share_history_ui.py` (جدید); `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`; این فایل؛ و `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`. فایل‌های پایهٔ همین کار که پیش‌تر اضافه شده و پذیرفته شده‌اند: `src/models/canonical_share.py`, `src/ingestion/share_history.py`, `src/migrations/runner.py`, `src/ui/__init__.py` و تست‌های migration/service و migration-version expectations در `src/tests/test_canonical_writer.py`, `src/tests/test_stage1_database_integrity.py`, `src/tests/test_task017_model_constraints.py`.

مانع باقیماندهٔ UI: در checkout هیچ entry point، navigation builder یا برنامهٔ اصلی Tk وجود ندارد؛ تنها UI، فرم تاریخچهٔ سهام است. فرم اکنون تابع `register_share_history_menu_action(menu, parent)` دارد تا میزبان آن را به منوی خودش متصل کند، اما میزبان موجودی نیست که این تابع را فراخوانی کند. بنابراین اتصال به navigation واقعی هنوز انجام‌شدنی نیست و وضعیت PARTIAL می‌ماند.

مالک گزارش کرده تست‌های baseline با فرمان قبلی **55 passed در 12.33s** داشته‌اند. در این ادامه هیچ pytest یا تست دیگری اجرا نشد، طبق `PROMPT.md`. `py_compile` و `git diff --check` موفق شدند. محیط Windows فعلی `tzdata` ندارد؛ این وابستگی به `requirements.txt` اضافه شده است و باید پیش از اجرای تست‌های timezone نصب شود. هیچ migration روی دیتابیس واقعی اجرا نشد.

ابتدا وابستگی‌های به‌روز را نصب کنید:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

سپس تست‌های مالک:

```powershell
pytest src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
```

اعمال Migration 11 روی دیتابیس واقعی/هدف یا ثبت دادهٔ عملیاتی نیازمند مجوز جداگانهٔ مالک است.

## تکمیل DB-IMPL-003 — دقت recorded_at

سرویس `record_share_observation()` اکنون زمان UTC را در سمت برنامه با دقت میکروثانیه تولید می‌کند و به‌صورت UTC-naive در SQLite/SQLAlchemy ذخیره می‌کند. `recorded_at` از caller دریافت نمی‌شود و default دیتابیس فقط برای درج مستقیم به‌عنوان fallback باقی مانده است. receipt همچنان زمان را با offset صریح `+00:00` برمی‌گرداند.

تست تازه دو ثبت سرویس در یک ثانیه را بررسی می‌کند، cutoff میان دو زمان ثبت می‌سازد و تأیید می‌کند که PIT فقط مشاهدهٔ اصلی را پیش از correction و correction را در cutoff بعدی می‌بیند. هیچ تستی اجرا نشد؛ طبق `PROMPT.md` اجرای تست بر عهدهٔ مالک است. فرمان مالک در بالا ثبت شده است. DB-IMPL-003 همچنان PARTIAL چون UI host/navigation در مخزن موجود نیست.

## DB-IMPL-003 follow-up — owner failures and provenance ordering

`zErrors.md` reports 397 passed / 8 failed. Seven timezone failures came from running bare `pytest` under the global Python 3.12 interpreter, which lacks `tzdata`; `tzdata` is already in `requirements.txt`. Keep `Asia/Tehran` and the actionable error. The owner should install dependencies and run tests with this same interpreter:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
```

The independent failure was provenance order. Stage 5 now appends canonical share-history refs after canonical/source financial refs and derived Stage 1 refs. This deterministic ordering preserves all valid financial provenance while leaving canonical share provenance last. The focused test asserts all sources and ordering, and existing fail-fast monkeypatches ensure canonical mode never reads legacy financial facts or share history. Tests were not run by the agent; DB-IMPL-003 remains PARTIAL pending the owner's test run and UI host/navigation integration.

Files changed in this pass: `src/forecast/service.py`, `src/tests/test_canonical_stage5_adapter.py`, `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`, `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, and `reply.md`. `PROMPT.md` and `zErrors.md` were read only.

## DB-MIG-001 handoff — 2026-11-29

طرح forward-only و سازگاری داده تهیه شد: [DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md](database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md). وضعیت Task 011 برابر PARTIAL است؛ طرح مخزنی تکمیل شده اما شواهد دیتابیس هدف و تصمیم‌های مالک برای اجرای امن باقی است.

یافتهٔ اصلی: runner فعلی migrationهای 1 تا 11 را ثبت می‌کند و نسخهٔ 9 را با نام `canonical_jalali_excel_writer` می‌شناسد؛ گزارش تاریخی DB-AUD-010 از ledger مالک با نام متفاوت `codal_excel_source_metadata` خبر می‌دهد. همچنین مسیر نسبی SQLite، فایل هدف را به working directory زمان اجرای برنامه وابسته می‌کند. پس Migration 10/11 یا هر migration بعدی روی دیتابیس مالک تا inventory فقط‌خواندنی مسیر واقعی، بازیابی source دقیق v9، و backup/restore تأییدشده مسدود است. ریسک حذف نسخهٔ 8 (`forecast_versions` و `forecast_input_refs`) و حفظ کامل provenance و جداول legacy در طرح مشخص شده است.

فایل‌های تغییرکرده: `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md` (جدید)، `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`، `reply.md`. هیچ کدی، ORM، migration، دیتابیس یا workflow تغییر نکرد؛ تستی اجرا نشد.

**گام بعدی پیشنهادی:** DB-MIG-002A — گردآوری read-only از connection واقعی برنامه، ledger/DDL/FK/index/triggerها و recovery دقیق Migration 9؛ سپس مالک طرح و دامنهٔ اجرا را تأیید کند. DB-MIG-001 تا آن زمان PARTIAL می‌ماند.
