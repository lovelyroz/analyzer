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
