# گزارش کامل اجرای PROMPT — Task 013 / DB-MIG-003

**تاریخ:** 2026-12-13  
**وضعیت:** کار ناتمام است. بخشی از اصلاح مدل‌ها، runner و انتظار نسخه‌ها انجام شد؛ آزمون جامع جدید کامل نشده است.  
**نقطه شروع:** شاخه master، HEAD cddb08ced1f1035fd861dc7c41bf366e9e16f32b. تغییر موجود کاربر در prompt.md حفظ شد.

## A. ماتریس پذیرش

| معیار | نتیجه |
|---|---|
| AC1 / F-01 | **BLOCKED — تصمیم مالک لازم است.** Migration 2 دست‌نخورده ماند. ستون‌های قدیمی بدون FK واقعی اضافه شده‌اند، اما ORM FK دارد. افزودن FK به ستون موجود با ALTER TABLE معمولی SQLite ممکن نیست و بازسازی جدول می‌خواهد؛ بازسازی خارج از دامنه است. |
| AC2 / F-02 | CHECKهای metadata اصلاح و guardهای افزایشی INSERT/UPDATE با preflight ردیف‌های موجود به runner اضافه شد. آزمون‌های مستقیم SQL، کنترل معتبر و preflight هنوز کامل نشده‌اند؛ پذیرش اثبات نشده است. |
| AC3 / F-03 | server defaultهای metadata برای is_active=1 و scope_json='{}' اضافه شد و defaultهای ORM حفظ شدند. آزمون parity و ORM نوشته/اجرا نشده است. |
| AC4 / F-04 | helper triggerهای Jalali در مسیر clean و historical-v9 مشترک است. آزمون رفتاری INSERT/UPDATE و مرز کبیسه تکمیل نشده؛ parity نهایی تأیید نشده است. |
| AC5 | migrationهای clean 19 و historical-v9 20 ثبت شدند و بخشی از assertionهای نسخه اصلاح شد. تطبیق کامل ledger تاریخی و تمام انتظارهای نهایی نیازمند بازبینی است. |
| AC6 | F-01 مسدود به تصمیم مالک؛ F-02 و F-03 پیاده‌سازی اولیه دارند ولی شواهد آزمونی ناقص‌اند؛ F-04 آزمون رفتاری لازم را ندارد. Task 013 باید PARTIAL بماند. |

## B. فایل‌های تغییرکرده

- src/migrations/runner.py — preflight و triggerهای F-02؛ ثبت migrationهای 19 و 20.
- src/models/canonical.py — اصلاح CHECKهای دوره و fact؛ افزودن server defaultهای CanonicalApproval.
- src/models/template_catalog.py — اصلاح CHECKهای scope و lifecycle actor.
- 12_Database_Architecture_V1.1.md — ثبت migration جدید؛ متن snapshot بالای §15 هنوز باید با نسخه‌های 1–19 و 10–20 همسان شود.
- src/tests/test_historical_v9_recovery_lineage.py
- src/tests/test_migration_12_constraints.py
- src/tests/test_stage1_database_integrity.py
- src/tests/test_task017_model_constraints.py
- src/tests/test_canonical_writer.py
- src/tests/test_template_catalog_repository.py — به‌روزرسانی تعدادی assertion نسخهٔ نهایی.
- reply_db.md — این گزارش به درخواست کاربر.

prompt.md در ابتدا تغییر کاربر داشت و در این کار ویرایش نشد. فایل src/tests/test_schema_integrity_parity.py در حال حاضر وجود ندارد.

## C. جزئیات migration

- Clean lineage: نسخه 19، نام nullable_check_integrity_guards.
- Historical-v9 lineage: نسخه 20، نام nullable_check_integrity_guards_after_legacy_v9.

هر دو تابع مشترکی را اجرا می‌کنند که ابتدا جدول‌ها/ستون‌ها و داده‌های ناسازگار را بررسی می‌کند؛ در صورت وجود تخلف، قبل از ساخت triggerها خطا می‌دهد. سپس برای شش حالت NULL، triggerهای INSERT و UPDATE می‌سازد. هیچ migrationای توسط من اجرا نشده است.

## D. بررسی مالک

فرمان درج‌شده در PROMPT:

    .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task013_integrity src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py

فعلاً این فرمان قابل اجرا نیست چون src/tests/test_schema_integrity_parity.py ایجاد نشده است.

**Tests were not run by the agent. Owner execution is pending.** هیچ پایگاه‌داده عملیاتی یا ماندگار باز/تغییر داده نشد.

## E. مانع باقیمانده

برای F-01 مالک باید جداگانه تصمیم بگیرد آیا طراحی migration جدیدی برای retrofit پایگاه‌هایی که از Migration 2 عبور کرده‌اند مجاز است. طراحی باید بازسازی برای FK واقعی، حفظ داده/schema/index/trigger، نحوه برخورد با orphanهای موجود و هر دو lineage را پوشش دهد. تا آن زمان Migration 2 و داده‌ها نباید بازنویسی شوند.

## کار باقی‌مانده برای تکمیل

1. تکمیل ماژول آزمون جامع: هر شش حالت F-02 در INSERT و UPDATE برای metadata و دو lineage؛ کنترل معتبر و preflight؛ parity defaultها؛ Jalali ناقص/نامعتبر/کبیسه در INSERT و UPDATE.
2. بازبینی expectationهای نسخهٔ نهایی و ledger historical-v9، از جمله نام migration نسخه 20.
3. همسان‌کردن همه متن §15 با نسخه‌های clean 1–19 و historical-v9 10–20.
4. اجرای فرمان مالک و ثبت نتیجه؛ من pytest را اجرا نکرده‌ام.
