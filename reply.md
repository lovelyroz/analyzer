
مدل تاریخچهٔ سهام، Migration 11، سرویس ثبت دستی، فرم شرکت‌محور و تست‌های رگرسیون اضافه شدند. تاریخ شروع استفاده باید صریحاً ثبت شود و هیچ سابقه‌ای حدس زده یا backfill نشده است. جزئیات در [گزارش پیاده‌سازی](D:/winprojects/analyzer/database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md:145)، [Master Packet](D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md:2682) و [reply.md](D:/winprojects/analyzer/reply.md) آمده است.

اتصال به Stage 5—خواندن PIT و محاسبهٔ میانگین وزنی با روزهای جلالی—هنوز انجام نشده. `py_compile` و بررسی `git diff --check` موفق بودند؛ pytest اجرا نشد و Migration 11 روی دیتابیس واقعی اعمال نشد.

بازبینی خودکار، تغییر utility مشترک جلالی را به‌دلیل نبود شواهد سازگاری برای مرزهای تقویم و timezone رد کرد؛ patch تست وابسته هم رد شد. این مسیر را دور نزدم. برای ادامهٔ بخش مسدودشده