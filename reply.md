## Task 013 / DB-MIG-003 — ممیزی Migration 14 و کاتالوگ پایدار قالب‌های BANK

**نتیجه: PARTIAL.** ممیزی منبع و اصلاح کد انجام شد؛ تأیید فیزیکی schema و اجرای تست‌ها به مالک پروژه باقی است.

**فایل‌های تغییرکرده:**

- [runner.py](/D:/winprojects/analyzer/src/migrations/runner.py:470)
- [template_repository.py](/D:/winprojects/analyzer/src/ingestion/excel/template_repository.py:204)
- [test_template_catalog_repository.py](/D:/winprojects/analyzer/src/tests/test_template_catalog_repository.py:135)
- [test_historical_v9_recovery_lineage.py](/D:/winprojects/analyzer/src/tests/test_historical_v9_recovery_lineage.py:68)

**یافته‌ها و اصلاح‌ها:** مسیر پاک از migrationهای ۱ تا ۱۳ می‌گذرد و مسیر ادامهٔ تاریخی v9 از ۱۰ تا ۱۴؛ هر دو مسیر از تابع مشترک ساخت کاتالوگ استفاده می‌کنند و نام‌های ledger جدا دارند. triggerهای جدید، parent نامعتبر یا بیرون از bounds را رد می‌کنند، `INHERIT` را به والد مستقیم TABLE محدود می‌کنند و تغییر audit تأیید/بازنشستگی نسخهٔ بازنشسته‌شده را مسدود می‌کنند. repository نیز برای childهای دارای header ارثی، slotهای والد را کپی نمی‌کند. این اصلاح‌ها با قواعد DB-DES-008 دربارهٔ parent/child، ارث‌بری Header و slotها هم‌راستا هستند.

در تست‌ها، پوشش immutability اطلاعات تأیید نسخهٔ بازنشسته، bounds والد، ارث‌بری مستقیم Header، عدم کپی slotها و وجود triggerها در هر دو lineage اضافه شد. نحو چهار فایل Python با AST بررسی شد؛ هر چهار فایل از نظر نحوی معتبرند. **هیچ تست، migration یا دیتابیسی اجرا نشد.**

**فرمان PowerShell برای اجرای مالک:**

```powershell
.\.venv\Scripts\python.exe -m pytest src/tests/test_template_catalog_repository.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_migration_12_constraints.py --basetemp=Temp\pytest-prompt6-catalog-20261203
```

گیت‌های باقی‌مانده شامل اجرای همین تست‌ها توسط مالک، مقایسهٔ ORM با schema روی دیتابیس‌های آزمایشی مجزا، و پذیرش نهایی semantics مربوط به header، extraction span و overlap است. Task 013 همچنان **PARTIAL** است.

گزارش ممیزی و Master Packet به‌روزرسانی نشدند. بازبینی خودکار، نوشتن در `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md` را رد کرد و دلیل داد که sandbox فعال نوشتن در فایل گزارش را مجاز نمی‌داند؛ طبق همان رد، تلاش جایگزین برای نوشتن انجام ندادم. برای تکمیل مستندسازی، دسترسی نوشتن به فایل‌های گزارش باید فراهم شود.


(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests/test_template_catalog_repository.py src/tests/test_excel_template_catalog.py src/tests/test_excel_adapter.py src/tests/test_canonical_writer.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_migration_12_constraints.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_share_history.py src/tests/test_stage1_database_integrity.py src/tests/test_stage1_rules.py --basetemp=Temp\pytest-prompt5-focused-20261203
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 137 items

src\tests\test_template_catalog_repository.py .....                                                              [  3%]
src\tests\test_excel_template_catalog.py ..........                                                              [ 10%]
src\tests\test_excel_adapter.py ...........                                                                      [ 18%]
src\tests\test_canonical_writer.py .......................                                                       [ 35%]
src\tests\test_historical_v9_recovery_lineage.py ....                                                            [ 38%]
src\tests\test_migration_12_constraints.py ................................                                      [ 62%]
src\tests\test_task017_model_constraints.py ..................                                                   [ 75%]
src\tests\test_canonical_share_history.py ................                                                       [ 86%]
src\tests\test_stage1_database_integrity.py .....                                                                [ 90%]
src\tests\test_stage1_rules.py .............                                                                     [100%]

========================================== 137 passed in 3180.49s (0:53:00) =