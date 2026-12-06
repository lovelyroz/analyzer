تغییرها انجام شد و ZIP با حفظ مسیر فایل‌ها آماده است:

[دانلود ZIP اصلاحات Task 023](</D:/winprojects/analyzer/Temp/task023_canonical_forecast_fixes_c4e000971040459c80e4fb170f0d9931.zip>)

فایل‌های داخل ZIP:

- `src/forecast/canonical_queries.py` — تساوی نسخه‌ها بر اساس اولویت‌های کسب‌وکاری حل می‌شود؛ تساوی نهایی خطای `CANONICAL_VERSION_AMBIGUOUS` می‌دهد. منشأ مقدار هم وارد DTO شده است.
- `src/forecast/canonical_adapter.py` و `src/forecast/schema.py` — حالت و منشأ مقدار و ارجاع‌های منبع در provenance حفظ می‌شوند؛ `ZERO_FALLBACK` از ورودی عددی Forecast رد می‌شود.
- `src/forecast/service.py` — برچسب ارجاع‌های مشتق‌شده با مسیر legacy یا canonical هماهنگ است و مراجع منبع مشتق‌ها ثبت می‌شوند.
- `src/forecast/queries.py` — ترتیب دوره‌های legacy بر اساس `end_date` است و `period_id` فقط برای ترتیب قطعی تاریخ‌های برابر به‌کار می‌رود.
- `src/tests/test_canonical_stage5_adapter.py` — مقدار گزارش‌شده، NULL و رد fallback را بررسی می‌کند.
- `src/tests/test_canonical_writer.py` — تساوی حل‌نشدهٔ نسخه‌ها را بررسی می‌کند؛ پوشش PIT و ترجیح نسخهٔ واجد اولویت بالاتر نیز حفظ شده است.
- `src/tests/test_stage5_forecast.py` — ترتیب تاریخ‌محور، تاریخ‌های برابر، جدیدترین دوره با شناسهٔ کمتر و انتساب منبع مشتق‌های legacy/canonical را بررسی می‌کند.

هیچ تست یا اسکریپت پروژه، فرمان برنامه، linters یا benchmark اجرا نشد. به دیتابیس عملیاتی دسترسی نداشتم؛ migration و عملیات Git هم انجام نشد. تست‌ها اضافه شده‌اند اما اجرا نشده‌اند. قاعدهٔ تأییدشده‌ای برای شکستن تساوی با `version_number` پیدا نشد، بنابراین تساوی پس از وضعیت حسابرسی/تجدیدنظر و زمان انتشار عمداً خطا می‌دهد.