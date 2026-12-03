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

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src/tests/test_template_catalog_repository.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_migration_12_constraints.py --basetemp=Temp\pytest-prompt6-catalog-20261203
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 44 items

src\tests\test_template_catalog_repository.py ........                                                           [ 18%]
src\tests\test_historical_v9_recovery_lineage.py ....                                                            [ 27%]
src\tests\test_migration_12_constraints.py ................................                                      [100%]

=========================================== 44 passed in 1140.79s (0:19:00) ==

=================================================================
# PROMPT 7 — Template Catalog Migration Hardening and Extraction-Span Integrity

**وضعیت: PARTIAL.** تغییرات کد و تعریف آزمون‌ها انجام شد، اما دو به‌روزرسانی مستندات انجام نشد؛ بنابراین کار کامل نیست.

فایل‌های تغییر‌یافته:

- [runner.py](D:/winprojects/analyzer/src/migrations/runner.py) — مهاجرت‌های forward برای هر دو lineage و guardهای parent و extraction span
- [template_repository.py](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py) — اعتبارسنجی و عملیات افزودن/به‌روزرسانی span؛ binding صریح `OWN` برای گره‌های TABLE
- [test_template_catalog_repository.py](D:/winprojects/analyzer/src/tests/test_template_catalog_repository.py) — آزمون‌های parent range و span
- [test_historical_v9_recovery_lineage.py](D:/winprojects/analyzer/src/tests/test_historical_v9_recovery_lineage.py) — نسخه‌ها، ledger، اجرای تکراری و guardهای lineage تاریخی
- [test_migration_12_constraints.py](D:/winprojects/analyzer/src/tests/test_migration_12_constraints.py) — انتظار نسخه نهایی clean lineage

| مسیر مهاجرت | نسخه قبلی | نسخه جدید | نام مهاجرت جدید |
|---|---:|---:|---|
| نصب clean | 13 | 14 | `template_catalog_guard_hardening` |
| ادامه تاریخی v9 | 14 | 15 | `template_catalog_guard_hardening_after_legacy_v9` |

Guard جدید اجازه نمی‌دهد محدوده TABLE طوری کوچک شود که SUBTABLE فرزند از آن خارج بماند. Spanها با مختصات ردیفِ شامل دو سر بررسی می‌شوند: هم‌پوشانی در همان گره و ستون رد می‌شود، span باید کامل در یک BODY range قرار بگیرد و ستون آن باید slot محلی یا slot معتبرِ والد مستقیم باشد. این قواعد هم در اعتبارسنجی repository و هم برای نوشتن مستقیم SQL تعریف شده‌اند.

آزمون‌ها اضافه شده‌اند، اما اجرا نشده‌اند. بررسی نحوی ایستای فایل‌های Python موفق بود. دستور پیشنهادی PowerShell برای اجرای آزمون‌ها توسط مالک:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_historical_v9_recovery_lineage.py src\tests\test_template_catalog_repository.py src\tests\test_migration_12_constraints.py
```

هیچ آزمونی، migration، عملیات پایگاه‌داده یا فرمان Git اجرا نشد.

دو فایل زیر به‌روزرسانی نشدند: `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md` و `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`. در نوبت قبلی، بررسی خودکار مجوز نوشتن برای گزارش ممیزی را رد کرد و صریحاً گفت از دور زدن آن از راه جایگزین یا اجرای غیرمستقیم خودداری شود؛ به همین دلیل این بخش مستندات را انجام‌نشده گزارش می‌کنم.

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest src\tests\test_historical_v9_recovery_lineage.py src\tests\test_template_catalog_repository.py src\tests\test_migration_12_constraints.py
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 46 items

src\tests\test_historical_v9_recovery_lineage.py ....                                                            [  8%]
src\tests\test_template_catalog_repository.py ..........                                                         [ 30%]
src\tests\test_migration_12_constraints.py ................................                                      [100%]

================================================= 46 passed in 14.29s ===