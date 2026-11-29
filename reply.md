(analyzer) PS D:\Winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src/tests/test_share_history_ui.py src/tests/test_canonical_share_history.py src/tests/test_jalali_contract.py
.........................................                                                                        [100%]
41 passed in 2.65s
(analyzer) PS D:\Winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
................................................................................................................ [ 27%]
................................................................................................................ [ 55%]
................................................................................................................ [ 82%]
.....................................................................                                            [100%]
405 passed in 717.15s (0:11:57)
(analyzer) PS D:\Winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py src/tests/test_stage2_kpis.py
................................................................................................................ [ 30%]
................................................................................................................ [ 60%]
................................................................................................................ [ 90%]
..................................                                                                               [100%]
370 passed in 7.82s
(analyzer) PS D:\Winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task017_20261120 src/tests/test_task017_model_constraints.py src/tests/test_stage1_database_integrity.py
.......................                                                                                          [100%]
23 passed in 199.94s (0:03:19)

## ۱. بسته‌های کاری

ممیزی‌های repository-level بسته‌های A تا D انجام و گزارش‌ها به‌روزرسانی شدند. به‌دلیل موانع زیر، وضعیت Taskها ارتقا پیدا نکرد.

- **A — DB-MIG-001 / DB-MIG-002A:** ماتریس وابستگی‌ها، بررسی `CODAL_XLSX_TEMP_TEST` و شکاف lineage نسخهٔ ۹ ثبت شد. اجرای آزمایشی migration فقط روی کپی staging و پس از تأیید مالک قابل بررسی است؛ انجام نشد.
- **B — DB-MIG-003:** ممیزی ORM و migration انجام شد. یک نقص تأییدشده در یکتایی SQLite ثبت شد؛ برای اصلاح آن migration جدید لازم است و ساخته نشد.
- **C — DB-IMPL-002:** caller تولیدی یا mapping تأییدشده برای مسیر canonical در مخزن پیدا نشد؛ بنابراین integration امنی برای انجام نبود.
- **D — DB-IMPL-003:** مسیر UI بررسی شد. چون میزبان واقعی برنامه و navigation وجود ندارد، اتصال منو تکمیل‌پذیر نبود. خطای مدیریت exceptionهای پایگاه‌داده در UI اصلاح شد.

## ۲. موارد ناقص و موانع

دو رکورد `CODAL_XLSX_TEMP_TEST` از شواهد موجود قابل طبقه‌بندی قطعی نیستند. منبع پیاده‌سازی تاریخی `codal_excel_source_metadata` برای migration 9 هم هنوز بازیابی نشده است. برای Stage 5/6 mapping تولیدی و caller واقعی لازم است؛ برای Share History نیز میزبان برنامه باید منوی موجود و پنجرهٔ والد را فراهم کند.

## ۳. فایل‌های دقیق تغییر‌یافته

- `src/ui/share_history.py`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`
- `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md` — ایجاد شد
- `database/reports/DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md`
- `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`

## ۴. نقص‌های تأییدشده و رسیدگی

در `src/ui/share_history.py`، خطاهای SQLAlchemy هنگام بارگذاری و ذخیره از callbackهای رابط کاربری بیرون می‌زدند. حالا پیام خطای قابل‌فهم به کاربر نشان داده می‌شود.

نقص دیگری ثبت شد، اما اصلاح نشد: در `DerivedFinancialFactInput`، قید UNIQUE شامل ستون nullable است؛ SQLite می‌تواند در شاخهٔ دارای `NULL` رکورد تکراری بپذیرد. اصلاح ایمن به طراحی و migration جدید نیاز دارد.

## ۵. تصمیم‌ها و اطلاعات موردنیاز از مالک

۱. برای هر یک از دو گزارش `CODAL_XLSX_TEMP_TEST` کدام تصمیم را می‌گیرید: حفظ به‌عنوان legacy/test نامشخص، تعیین نوع عملیاتیِ تأییدشده با مدرک، یا مجوز تهیهٔ طرح جداگانه برای بایگانی/حذف؟

۲. آیا اجرای آزمایشی migrationهای فعلی ۹ تا ۱۱ را روی **کپی staging تأییدشده** مجاز می‌دانید، با این تصریح که migration تاریخی v9 بازیابی نشده است؟

۳. آیا برای محیط اجرای واقعی، فهرست consumerها و custom objectهای خارج از این مخزن را ارائه می‌کنید؟ جست‌وجوی repository نمی‌تواند مصرف‌کنندگان بیرونی را رد کند.

۴. لطفاً mapping تأییدشدهٔ هر ۹ ورودی Stage 5/6 را مشخص کنید: شرکت، منبع و نوع گزارش، header، metric ID، واحد/ارز/scale، dimensions، مبنای دوره، approval reference و شواهد fiscal calendar/YTD. همچنین caller واقعی و محل انتخاب canonical mode را معرفی کنید.

۵. میزبان برنامه کجاست و از چه menu و parent window باید hook تاریخچهٔ سهام استفاده کند؟ در checkout فعلی چنین shellای پیدا نشد.

۶. آیا اعتبار کامل تاریخ جلالی باید برای نوشتن مستقیم SQL هم در سطح دیتابیس enforce شود؟

۷. آیا طراحی migration رو‌به‌جلویی برای رفع نقص یکتایی `DerivedFinancialFactInput` را تأیید می‌کنید؟ پیش از آن باید duplicate inventory انجام شود.

## ۶. فرمان‌های تست برای مالک

هیچ تستی را من اجرا نکردم. پس از بازبینی اصلاح UI، این فرمان‌ها را خودت اجرا کن:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src/tests/test_share_history_ui.py src/tests/test_canonical_share_history.py src/tests/test_jalali_contract.py
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
.\.venv\Scripts\python.exe -m pytest -q src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py src/tests/test_stage2_kpis.py
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task017_20261120 src/tests/test_task017_model_constraints.py src/tests/test_stage1_database_integrity.py
```

## ۷. وضعیت Taskها و dashboard

وضعیت‌ها همان‌طور که بودند باقی ماندند: DB-MIG-001 **PARTIAL**، DB-MIG-002 **OPEN**، DB-MIG-003 **PARTIAL**، DB-IMPL-002 **PARTIAL** و DB-IMPL-003 **PARTIAL**.

Dashboard با قاعدهٔ Master Packet دوباره محاسبه شد: **۸ DONE، ۲۷ PARTIAL، ۲ OPEN از ۳۷ Task = ۵۸٪**. بخش DB-MIG/DB-IMPL: **۰ DONE، ۳ PARTIAL، ۲ OPEN = ۳۰٪**.

## ۸. ایمنی دیتابیس

هیچ تست، migration، staging rehearsal یا عملیات پایگاه‌داده انجام نشد. دیتابیس واقعی و backup باز یا تغییر داده نشد؛ دادهٔ تولیدی هم وارد نشد.

## ۹. Git و انتشار

هیچ فرمان Git اجرا نکردم و چیزی به GitHub منتشر نکردم؛ طبق ترجیح قبلی‌ات، بررسی وضعیت Git را هم انجام ندادم. مسیرهای تغییر‌یافته در `.gitignore` نادیده گرفته نمی‌شوند. خود `PROMPT.md` صریحاً در `.gitignore` آمده؛ اگر انتظار داری آن فایل در Git track شود، باید آن قاعده را خودت اصلاح کنی.