Migration 12 و تست‌های مربوط به آن نوشته شد. طبق محدودیت `PROMPT.md`، هیچ migration یا تستی اجرا نکردم؛ فقط نحو فایل‌های Python را با AST بررسی کردم.

**فایل‌های تغییرکرده:**

- [runner.py](D:/winprojects/analyzer/src/migrations/runner.py) — افزودن Migration 12 با نام `valid_jalali_and_derived_input_guards`
- [test_migration_12_constraints.py](D:/winprojects/analyzer/src/tests/test_migration_12_constraints.py) — تست‌های جدید Migration 12
- [test_canonical_writer.py](D:/winprojects/analyzer/src/tests/test_canonical_writer.py)، [test_canonical_share_history.py](D:/winprojects/analyzer/src/tests/test_canonical_share_history.py)، [test_stage1_database_integrity.py](D:/winprojects/analyzer/src/tests/test_stage1_database_integrity.py) و [test_task017_model_constraints.py](D:/winprojects/analyzer/src/tests/test_task017_model_constraints.py) — به‌روزرسانی انتظار نسخهٔ نهایی migration به ۱۲
- [گزارش DB-MIG-001، بخش ۱۳](D:/winprojects/analyzer/database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md) و [Master Packet، بخش ۹.۵۷](D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md) — ثبت طراحی، پوشش و محدودیت راستی‌آزمایی

Migration دو ایندکس جزئی برای یکتایی ورودی‌های `normalized_fact_id` و `derived_input_fact_id` می‌سازد. پیش از ساخت ایندکس‌ها، duplicateهای هر دو شاخه را بررسی می‌کند و در صورت یافتنشان بدون تغییر داده متوقف می‌شود.

برای شش مجموعهٔ تاریخ در `market_daily`، `fx_rates`، تاریخ شروع و پایان `canonical_financial_periods`، `canonical_share_observations` و `company_software_lifecycle`، ۱۲ تریگر INSERT/UPDATE اضافه شده است. دو تریگر دیگر ترتیب تاریخ شروع و پایان دوره را نگه می‌دارند. تاریخ‌های فعلی هم پیش از نصب تریگرها بررسی می‌شوند؛ تاریخ ناقص یا نامعتبر باعث توقف بدون اصلاح داده خواهد شد. در Market و FX فقط سه مقدار کاملاً NULL یا یک تاریخ کامل و معتبر پذیرفته می‌شود.

قاعدهٔ کبیسه با کد نصب‌شدهٔ `jdatetime 6.1.1` تطبیق داده شد: سال کبیسه وقتی است که باقی‌ماندهٔ تقسیم سال بر ۳۳ یکی از ۱، ۵، ۹، ۱۳، ۱۷، ۲۲، ۲۶ یا ۳۰ باشد. بازهٔ سال‌های قابل‌قبول آن نسخه، ۱ تا ۹۳۷۷ است؛ همین قاعده مستقیماً در عبارت‌های SQLite استفاده شده، بدون UDF یا تبدیل تاریخ میلادی.

تست‌های افزوده‌شده عبارت‌اند از `test_migration12_partial_indexes_enforce_both_source_branches`، `test_migration12_fails_closed_on_preexisting_duplicate_inputs`، `test_migration12_checks_existing_dates_before_installing_guards`، `test_migration12_accepts_real_jalali_dates`، `test_direct_sql_rejects_invalid_market_date`، `test_jdatetime_leap_year_rule_matches_sqlite_boundary_samples`، `test_direct_sql_insert_and_update_guards_cover_each_jalali_table`، `test_migration12_period_order_trigger_rejects_reversed_dates` و `test_migration12_is_idempotent_and_preserves_prior_rows_and_schema`.

برای پذیرش نهایی باید مالک پروژه این تست‌ها را اجرا کند. Migration نیز عمداً اجرا نشده؛ بنابراین سازگاری اجرایی آن با SQLite هنوز تأیید نشده است. وضعیت‌ها باقی می‌مانند: DB-MIG-001 **PARTIAL**، DB-MIG-002 **OPEN** و DB-MIG-003 **PARTIAL**.