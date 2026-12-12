# Database Documentation Hub

این پوشه اسناد قرارداد، وضعیت، شواهد و ابزارهای مرتبط با دیتابیس پروژه را نگهداری می‌کند.

## از کجا شروع کنم؟

1. **[وضعیت فعلی پروژه](DATABASE_CURRENT_STATE.md)** — خلاصهٔ مدیریتی: چه چیزی انجام شده، چه چیزی باقی است و قدم بعدی چیست.
2. **[Database Architecture](../12_Database_Architecture_V1.1.md)** — قراردادها و تصمیم‌های معماری مصوب.
3. **[Master Working Packet](DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md)** — تنها مرجع رسمی شناسه، دامنه، معیار پذیرش و وضعیت Taskها.
4. **[DB Work Log](reports/DB_WORK_LOG.md)** — تاریخچهٔ اجرا و شواهد پیشرفت؛ نه مرجع مستقل وضعیت.

## منابع ساختاری
- [Header Dictionary](dictionaries/header_dictionary.json) — دیکشنری ساختاری Headerهای استاندارد.

## گزارش‌ها و شواهد
پوشهٔ [reports/](reports/) شامل گزارش‌های تخصصی ممیزی، طراحی، پیاده‌سازی، آزمون و شواهد نمونه است. این فایل‌ها مکمل‌اند و وضعیت رسمی Task را تعیین نمی‌کنند.

گزارش‌های کلیدی اخیر:
- [ORM ↔ Migration Parity Matrix — Task 001](reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md)
- [Test Coverage & Integrity Risk Matrix — Task 001](reports/DB_AUD_001_TEST_COVERAGE_RISK_MATRIX_V1.md)
- [Task 001 Closure Decision](reports/DB_AUD_001_FINAL_CONSOLIDATION_AND_CLOSURE_DECISION_V1.md)
- [Architecture ↔ Master Packet Alignment Review](reports/DB_REFERENCE_ALIGNMENT_REVIEW_V1.md)
- [Excel/CSV-only CODAL retirement decision](reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md)
- [BANK periodic template evidence](reports/DB_ING_006_PARSIAN_BANK_PERIODIC_TEMPLATE_DEFINITION.md)
- [DB Work Log](reports/DB_WORK_LOG.md)

## آرشیو
[archive/](archive/) برای اسناد معماری قدیمی و جایگزین‌شده است. آرشیو و گزارش‌های تاریخی برای حفظ منشأ تصمیم‌ها نگهداری می‌شوند و مرجع تصمیم جاری نیستند.

## قواعد نگهداری
- وضعیت Task فقط در Master Working Packet تغییر می‌کند.
- تصمیم معماری فقط در Architecture نهایی می‌شود؛ Master Packet مسیر اجرا و پذیرش را کنترل می‌کند.
- Work Log تاریخچه است و نباید به چک‌لیست یا مرجع موازی وضعیت تبدیل شود.
- گزارش تخصصی تا زمانی که شاهد یا تصمیم تاریخی لازم دارد حذف نمی‌شود؛ اسناد کنترلی تکراری و منسوخ فقط پس از انتقال محتوای معتبرشان حذف می‌شوند.
- PDF extraction بازنشسته است؛ ورودی جاری Excel/CSV است. سوابق تصمیم بازنشستگی در گزارش مربوط نگهداری می‌شود.
