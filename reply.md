پیاده‌سازی PROMPT 8 انجام شد؛ **وضعیت Task 013 همچنان PARTIAL است**. آزمون‌ها را اجرا نکردم.

مهاجرت‌های forward افزوده‌شده:

| مسیر | نسخهٔ قبلی | نسخهٔ جدید |
|---|---:|---|
| نصب clean | 14 | 15 — `template_catalog_mutation_hardening` |
| ادامهٔ تاریخی v9 | 15 | 16 — `template_catalog_mutation_hardening_after_legacy_v9` |

قواعد جدید، هم در repository و هم در SQLite triggerها، هم‌پوشانی span بین گره‌های یک worksheet و template version را رد می‌کنند و به spanهای مجاور اجازه می‌دهند. تغییر یا حذف BODY range، slot یا header binding نیز وقتی span موجود را نامعتبر کند، رد می‌شود. آزمون‌های مسیر تاریخی v9 هم رفتار این guardها را پوشش می‌دهند.

فایل‌های تغییر‌یافته:

- [runner.py](D:/winprojects/analyzer/src/migrations/runner.py)
- [template_repository.py](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py)
- [test_template_catalog_repository.py](D:/winprojects/analyzer/src/tests/test_template_catalog_repository.py)
- [test_historical_v9_recovery_lineage.py](D:/winprojects/analyzer/src/tests/test_historical_v9_recovery_lineage.py)
- [test_migration_12_constraints.py](D:/winprojects/analyzer/src/tests/test_migration_12_constraints.py)
- [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md) — بخش 9.72 اضافه شد.

گزارش ممیزی [DB_MIG_003](D:/winprojects/analyzer/database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md) به‌روزرسانی نشد. در نوبت قبلی auto-review نوشتن در همین فایل را رد کرده و صریحاً منع کرده بود که رد را با روش جایگزین دور بزنم؛ این محدودیت را در بخش 9.72 ثبت کردم. بنابراین گزارش ممیزی همچنان نیازمند به‌روزرسانی مجاز است.

بررسی نحوی AST برای پنج فایل Python موفق بود؛ این بررسی آزمون محسوب نمی‌شود. هیچ آزمون، migration، عملیات پایگاه‌داده یا فرمان Git اجرا نشد. برای اجرای آزمون‌ها در PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_historical_v9_recovery_lineage.py src\tests\test_template_catalog_repository.py src\tests\test_migration_12_constraints.py
```



(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src\tests\test_historical_v9_recovery_lineage.py src\tests\test_template_catalog_repository.py src\tests\test_migration_12_constraints.py
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 50 items

src\tests\test_historical_v9_recovery_lineage.py ....                                                            [  8%]
src\tests\test_template_catalog_repository.py ..............                                                     [ 36%]
src\tests\test_migration_12_constraints.py ................................                                      [100%]

================================================= 50 passed in 17.20s ====