## گزارش کامل اجرای W2

در این نوبت، کارهای قابل‌انجام در مخزن انجام شد: API و رابط کاربری به هم متصل شدند، چرخهٔ عمر API در Windows اضافه شد، مسیر ورود CODAL XLSX از Draft تا پذیرش و ثبت پیاده‌سازی شد، آزمون‌ها اجرا شدند و سه سند موجود به‌روز شدند. **W2 را COMPLETE اعلام نکردم** چون چند گیت هنوز به شواهد یا تصمیم مالک وابسته‌اند.

### پیاده‌سازی

- API اکنون مسیرهای احراز هویت و نشست، فهرست صنعت و شرکت، ثبت شرکت، تقویم مالی، مدیریت کاربران، تاریخچهٔ سهام و شروع استفاده از نرم‌افزار، ورود CSV شرکت‌ها، ورود Market CSV، ورود FX XLSX و ورود CODAL XLSX را ارائه می‌دهد.
- رابط‌های Tkinter از HTTP Client مشترک استفاده می‌کنند. آزمون Structural Import Guard بررسی می‌کند که UI مستقیماً SQLAlchemy، مدل ORM، SessionLocal یا سرویس‌های Backend را وارد نکند.
- Launcher، API را روی `127.0.0.1` راه می‌اندازد، منتظر Health می‌ماند، خطای شروع یا خروج زودهنگام را گزارش می‌کند و هنگام خروج برنامه، فرایند فرزند را متوقف می‌کند.
- برای CODAL، Backend حجم بارگذاری را محدود می‌کند، SHA-256 را خودش محاسبه می‌کند، Draft ID تصادفی می‌سازد، فایل موقت را تا زمان انقضا نگه می‌دارد و پاک می‌کند. اعتبارسنجی، انتخاب نگاشت‌های کاتالوگ، Admission، بررسی دوبارهٔ Hash و ثبت از مسیر Canonical Writer انجام می‌شوند. ثبت نیازمند مجوز سروری است و Actor از Principal احراز هویت‌شده می‌آید.
- آزمون‌های چرخهٔ عمر، شروع و توقف فرایند، خروج زودهنگام، برخورد پورت و پاک‌سازی پس از timeout را بررسی می‌کنند. آزمون‌های Draft نیز Hash، انقضا، حذف فایل پس از commit، جلوگیری از استفادهٔ مجدد و اعتبارسنجی فراداده را پوشش می‌دهند.
- هیچ دیتابیس عملیاتی، دادهٔ واقعی یا Migration اجرا یا تغییر داده نشد. فایل واقعی مالک برای آزمون CODAL استفاده نشد.

### فایل‌های تغییرکرده

**API:**

- `src/api/app.py`
- `src/api/client.py`
- `src/api/routes/companies.py`
- `src/api/schemas.py`

**فایل‌های API جدید:**

- `src/api/codal_service.py`
- `src/api/lifecycle.py`
- `src/api/routes/codal.py`
- `src/api/routes/ingestion.py`

**رابط کاربری:**

- `src/ui/application.py`
- `src/ui/company_fiscal_calendar.py`
- `src/ui/company_registration.py`
- `src/ui/login.py`
- `src/ui/market_fx_import.py`
- `src/ui/report_import.py`
- `src/ui/share_history.py`
- `src/ui/user_management.py`

**آزمون‌ها:**

- تغییرکرده: `src/tests/test_api_client.py`، `test_api_companies.py`، `test_application_shell.py`، `test_company_fiscal_calendar_ui.py`، `test_company_registration_ui.py`، `test_report_import_ui.py` و `test_share_history_ui.py`
- جدید: `src/tests/test_api_codal_drafts.py` و `src/tests/test_api_lifecycle.py`

**مستندات:**

- `database/reports/waves/WAVE_W2_REPORT.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/DB_WORK_LOG.md`

تغییرات موجود شما در `prompt.md` و `ztest.txt` حفظ شدند و جزو تغییرات پیاده‌سازی من نیستند.

### آزمون و بررسی

مجموعهٔ بازسازی‌شدهٔ W2/API/UI شامل **۳۴ ماژول** بود: ۱۰ ماژول Task 001 و Industry، ۸ ماژول Company/تقویم/سهام/Canonical، ۸ ماژول Excel/Admission/Template و ۸ ماژول API/UI.

فرمان اجراشده:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error --basetemp "$env:TEMP\analyzer-w2-final3-20261222" `
  src/tests/test_task017_model_constraints.py `
  src/tests/test_stage1_database_integrity.py `
  src/tests/test_historical_v9_recovery_lineage.py `
  src/tests/test_migration_12_constraints.py `
  src/tests/test_schema_integrity_parity.py `
  src/tests/test_stage1_database_architecture.py `
  src/tests/test_industry_seed.py `
  src/tests/test_migration_2_foreign_key_retrofit.py `
  src/tests/test_stage1_rules.py `
  src/tests/test_task001_compiled_metadata_parity.py `
  src/tests/test_company_registration_ui.py `
  src/tests/test_company_fiscal_calendar_service.py `
  src/tests/test_company_fiscal_calendar.py `
  src/tests/test_company_fiscal_year.py `
  src/tests/test_canonical_writer.py `
  src/tests/test_company_fiscal_calendar_ui.py `
  src/tests/test_canonical_share_history.py `
  src/tests/test_share_history_ui.py `
  src/tests/test_excel_adapter.py `
  src/tests/test_excel_canonical_ingestion_integration.py `
  src/tests/test_excel_canonical_input.py `
  src/tests/test_excel_source_reader.py `
  src/tests/test_excel_template_catalog.py `
  src/tests/test_excel_template_matching.py `
  src/tests/test_canonical_ingestion_admission.py `
  src/tests/test_template_catalog_repository.py `
  src/tests/test_api_auth.py `
  src/tests/test_api_companies.py `
  src/tests/test_api_users_shares.py `
  src/tests/test_api_client.py `
  src/tests/test_api_lifecycle.py `
  src/tests/test_api_codal_drafts.py `
  src/tests/test_application_shell.py `
  src/tests/test_report_import_ui.py
```

خروجی نهایی: **۴۴۹ passed در ۶۶٫۱۸ ثانیه؛ صفر شکست و صفر هشدار pytest.** `compileall` موفق شد. بررسی واردسازی UI هیچ وابستگی مستقیم ممنوع‌شده‌ای پیدا نکرد. `git diff --check` خطای whitespace نداد؛ فقط پیام‌های Git دربارهٔ تبدیل LF/CRLF دیده شد. آزمون متمرکز چرخهٔ عمر هم جداگانه **۵ passed** بود.

### وضعیت Taskها و گیت‌های باز

- **Task 001 — PARTIAL:** آزمون فعلی تطبیق جدول/ستون/PK/FK، قیود CHECK و UNIQUE، ایندکس‌ها و ایندکس‌های جزئی، server defaultها، همگرایی lineage تمیز و historical-v9 و سیاست‌های Trigger را پوشش می‌دهد. بااین‌حال، تعیین تکلیف کامل سیاست‌های عملیات Migration و شواهد G-05/G-06/G-09 هنوز بسته نشده‌اند.
- **Task 003 — PARTIAL:** پیاده‌سازی API، انتقال UI، Guard ساختاری و lifecycle حاضر و آزموده‌اند، اما شواهد رسمی پذیرش مالک/بستن Task کامل نیست.
- **Task 027 — PARTIAL:** مسیر مصنوعی XLSX و Draft/Admission پوشش تستی دارد؛ فایل نمایندهٔ واقعی CODAL، هویت نسخه/منبع آن و پذیرش مالک از مسیر UI هنوز ارائه نشده است.
- **Wave — OPEN / NOT BASELINED:** AC denominator رسمی برای محاسبهٔ درصد وجود ندارد.

### وضعیت Git

شاخهٔ فعال `master` است و در زمان بررسی با `origin/master` روی `2a5db9f7` هم‌تراز بود. تغییرات این کار هنوز commit نشده‌اند. Stage/commit را انجام ندادم چون بررسی خودکار آن عملیات را رد کرد و مجوز صریح staging و commit احراز نکرد. عملیات ردشده را تکرار یا دور نزدم. **برای ثبت commit لازم است مجوز صریح شما ارائه شود.**

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q -W error --basetemp "$env:TEMP\analyzer-w2-final3-20261222" `
>>   src/tests/test_task017_model_constraints.py `
>>   src/tests/test_stage1_database_integrity.py `
>>   src/tests/test_historical_v9_recovery_lineage.py `
>>   src/tests/test_migration_12_constraints.py `
>>   src/tests/test_schema_integrity_parity.py `
>>   src/tests/test_stage1_database_architecture.py `
>>   src/tests/test_industry_seed.py `
>>   src/tests/test_migration_2_foreign_key_retrofit.py `
>>   src/tests/test_stage1_rules.py `
>>   src/tests/test_task001_compiled_metadata_parity.py `
>>   src/tests/test_company_registration_ui.py `
>>   src/tests/test_company_fiscal_calendar_service.py `
>>   src/tests/test_company_fiscal_calendar.py `
>>   src/tests/test_company_fiscal_year.py `
>>   src/tests/test_canonical_writer.py `
>>   src/tests/test_company_fiscal_calendar_ui.py `
>>   src/tests/test_canonical_share_history.py `
>>   src/tests/test_share_history_ui.py `
>>   src/tests/test_excel_adapter.py `
>>   src/tests/test_excel_canonical_ingestion_integration.py `
>>   src/tests/test_excel_canonical_input.py `
>>   src/tests/test_excel_source_reader.py `
>>   src/tests/test_excel_template_catalog.py `
>>   src/tests/test_excel_template_matching.py `
>>   src/tests/test_canonical_ingestion_admission.py `
>>   src/tests/test_template_catalog_repository.py `
>>   src/tests/test_api_auth.py `
>>   src/tests/test_api_companies.py `
>>   src/tests/test_api_users_shares.py `
>>   src/tests/test_api_client.py `
>>   src/tests/test_api_lifecycle.py `
>>   src/tests/test_api_codal_drafts.py `
>>   src/tests/test_application_shell.py `
>>   src/tests/test_report_import_ui.py
>>
................................................................................................................ [ 24%]
................................................................................................................ [ 49%]
................................................................................................................ [ 74%]
................................................................................................................ [ 99%]
.                                                                                                                [100%]
449 passed in 66.24s (0:01:06)