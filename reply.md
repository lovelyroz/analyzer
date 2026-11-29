## DB-IMPL-003 وضعیت اجرا

بخش مدل داده، migration شمارهٔ ۱۱، سرویس ثبت دستی تاریخچهٔ تعداد کل سهام، فرم مستقل شرکت‌محور و تست‌های رگرسیون اضافه شده‌اند. تاریخ شروع استفادهٔ شرکت صریحاً توسط کاربر وارد می‌شود؛ هیچ مقدار تاریخی یا سابقهٔ سهامی حدس‌زده یا backfill نشده است. مدل Company و جداول legacy دست‌نخورده مانده‌اند.

کار هنوز کامل نیست: خواندن PIT، محاسبهٔ میانگین وزنی با روزهای جلالی، جزئیات audit و اتصال به Stage 5 انجام نشده است. تغییر utility مشترک تاریخ جلالی برای محاسبهٔ روز/تبدیل cutoff به Asia/Tehran توسط بازبینی خودکار رد شد، چون شواهد سازگاری برای مرزهای تقویمی و timezone ارائه نشده بود؛ patch تست وابسته به آن هم رد شد. مسیر مسدودشده دور زده نشده و Stage 5 فعلاً weighted shares را unavailable نگه می‌دارد، بدون fallback به جداول legacy.

`py_compile` برای ماژول‌های Python تغییرکرده موفق بود. طبق PROMPT.md هیچ تستی اجرا نشد و migration روی دیتابیس واقعی اجرا نشده است.

دستور اجرای تست‌های افزوده و مرتبط:

```powershell
pytest src/tests/test_canonical_share_history.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py
```

پس از رفع مانع utility جلالی و تکمیل اتصال Stage 5، تست‌های focused مربوط به Stage 5 نیز باید اضافه و اجرا شوند. گزارش کامل فایل‌ها و موانع در `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`، بخش ۱۰، و `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`، بخش ۹.۵۰، ثبت شده است. وضعیت DB-IMPL-003 برابر PARTIAL است.
