بله؛ **اجرای PROMPT.md کامل شد** و تغییرات پیاده‌سازی و گزارش‌ها انجام شد. خود Taskها هنوز بسته نیستند و هر شش مورد **PARTIAL** می‌مانند، چون پذیرش مالک و شواهد/تصمیم‌های تکمیلی لازم است.

شکاف اصلی DB-ING-003 و DB-ING-006 را پیاده‌سازی کردم: adapter و مسیر writer اکنون به‌جای دریافت یک `TemplateVersion` خام، کاتالوگ نسخه‌ها و شناسهٔ شرکت و نوع گزارش را می‌گیرند. resolver فقط یک نسخهٔ `APPROVED` در همان محدوده را می‌پذیرد؛ نسخه‌های ناموجود، غیرفعال، مبهم یا ناسازگار و انتخاب‌های خارج از محدوده رد می‌شوند. برای lifecycle، نسخه‌های تغییرناپذیر و زنجیرهٔ صریح `supersedes` هم منطق خالص و آزمون‌های متمرکز اضافه شد. جزئیات تصمیم‌های حل‌نشدهٔ DB-DES-008 در گزارش ثبت شده است.

وضعیت Taskها:

- **011 / DB-MIG-001 — PARTIAL:** مسیر نصب پاک v1–12 و ادامهٔ lineage تاریخی v9 در نسخه‌های 10–13 مستند و تطبیق داده شد. بررسی read-only دیتابیس هدف، inventory مصرف‌کنندگان بیرونی و پذیرش مالک باقی است.
- **013 / DB-MIG-003 — PARTIAL:** ماتریس نسخه‌محور ORM و اشیای migration-only تکمیل شد؛ ناسازگاری مشخص و امنی برای اصلاح در ORM پیدا نشد. تطبیق فیزیکی schema و پذیرش مالک باقی است.
- **014 / DB-ING-001 — PARTIAL:** قواعد موجود Decimal، تخصیص دوره برای هر واقعیت و رد انتخاب‌های خارج از محدوده حفظ شد. کاتالوگ‌های معنایی/هویتی و parser فارسی هنوز فراهم نیستند.
- **015 / DB-ING-002 — PARTIAL:** admission، کنترل تکرار و replay، provenance، محدودیت int64 و مرز تراکنش writer بررسی شدند. پذیرش مالک و شواهد تولیدی باقی است.
- **016 / DB-ING-003 — PARTIAL:** adapter و writer به resolver محدود به شرکت/نوع گزارش وصل شدند. کاتالوگ پایدار، قرارداد CSV مالی V1، نگاشت‌های مصوب و شواهد end-to-end باقی است.
- **033 / DB-ING-006 — PARTIAL:** lifecycle و اعتبارسنجی نسخه و supersession اضافه شد. کاتالوگ پایدار و UI، تأیید کامل bounds و mappings، و اعتبارسنجی drift دورهٔ مستقل باقی است. Parsian همچنان `CANDIDATE_ONLY_NOT_APPROVED` است.

**فایل‌های تغییرکرده**

- کد: [template_catalog.py](/D:/winprojects/analyzer/src/ingestion/excel/template_catalog.py)، [adapter.py](/D:/winprojects/analyzer/src/ingestion/excel/adapter.py)، [canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py)
- آزمون‌های تعریف‌شده/به‌روزشده: [test_excel_template_catalog.py](/D:/winprojects/analyzer/src/tests/test_excel_template_catalog.py)، [test_excel_adapter.py](/D:/winprojects/analyzer/src/tests/test_excel_adapter.py)، [test_canonical_writer.py](/D:/winprojects/analyzer/src/tests/test_canonical_writer.py)
- گزارش‌ها: [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](/D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md)، [DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md](/D:/winprojects/analyzer/database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md)، [DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md](/D:/winprojects/analyzer/database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md)، [DB_ING_003_EXCEL_ADAPTER_READINESS.md](/D:/winprojects/analyzer/database/reports/DB_ING_003_EXCEL_ADAPTER_READINESS.md)، [DB_ING_006_VISUAL_TABLE_REGION_DETECTION.md](/D:/winprojects/analyzer/database/reports/DB_ING_006_VISUAL_TABLE_REGION_DETECTION.md)، [DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md](/D:/winprojects/analyzer/database/reports/DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md)

تصمیم‌های باز DB-DES-008 عبارت‌اند از مقصد FK برای کاتالوگ نوع گزارش، اتصال FK نسخهٔ template به canonical report version، و تعیین میزبان UI و اختیاردهندهٔ چرخهٔ تأیید. همچنین قرارداد CSV مالی در مخزن تعریف نشده؛ آن را حدس نزدم.

فایل‌های Python بالا از نظر نحو به‌صورت ایستا بررسی شدند. **هیچ تستی اجرا نشد.** دستورهای زیر برای اجرای مالک هستند؛ هر گروه `--basetemp` جداگانه دارد.

**Numeric admission/writer**

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_numeric_20261203 src/tests/test_canonical_ingestion_admission.py src/tests/test_canonical_writer.py
```

**ORM/schema و migration runner**

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_migration_20261203 src/tests/test_stage1_rules.py src/tests/test_stage1_database_integrity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_canonical_share_history.py src/tests/test_task017_model_constraints.py
```

**Temporal/period allocation**

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_temporal_20261203 src/tests/test_excel_canonical_input.py src/tests/test_excel_adapter.py
```

**Template resolution و Excel adapter**

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_template_20261203 src/tests/test_excel_template_catalog.py src/tests/test_excel_template_matching.py src/tests/test_excel_adapter.py src/tests/test_canonical_writer.py
```

**مجموعهٔ کامل regression**

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_full_20261203 src/tests
```

تأیید می‌کنم که من هیچ تست، عملیات دیتابیس، migration یا عملیات Git انجام ندادم.


(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_numeric_20261203 src/tests/test_canonical_ingestion_admission.py src/tests/test_canonical_writer.py
.........................................                                                                        [100%]
41 passed in 733.95s (0:12:13)
(analyzer) PS D:\winprojects\analyzer>
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_temporal_20261203 src/tests/test_excel_canonical_input.py src/tests/test_excel_adapter.py
...............................                                                                                  [100%]
31 passed in 2.08s

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_migration_20261203 src/tests/test_stage1_rules.py src/tests/test_stage1_database_integrity.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_canonical_share_history.py src/tests/test_task017_model_constraints.py
.......................................................................................                          [100%]
87 passed in 1683.99s (0:28:03)

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_template_20261203 src/tests/test_excel_template_catalog.py src/tests/test_excel_template_matching.py src/tests/test_excel_adapter.py src/tests/test_canonical_writer.py
...................................................                                                              [100%]
51 passed in 538.02s (0:08:58)

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt4_full_20261203 src/tests
................................................................................................................ [  5%]
................................................................................................................ [ 11%]
................................................................................................................ [ 16%]
................................................................................................................ [ 22%]
................................................................................................................ [ 27%]
................................................................................................................ [ 33%]
................................................................................................................ [ 38%]
................................................................................................................ [ 44%]
................................................................................................................ [ 49%]
................................................................................................................ [ 55%]
................................................................................................................ [ 60%]
................................................................................................................ [ 66%]
................................................................................................................ [ 71%]
................................................................................................................ [ 77%]
................................................................................................................ [ 82%]
................................................................................................................ [ 88%]
................................................................................................................ [ 93%]
................................................................................................................ [ 99%]
...........                                                                                                      [100%]
2027 passed in 1860.16s (0:31:00)