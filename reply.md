بخش‌های قابل‌خواندن از `PROMPT.md` را انجام دادم. فایل پرامپت در میانهٔ جملهٔ «Do not duplicate…» تمام می‌شود، پس ادامهٔ دستورها در دسترس نبود.

- تناقض سیاست عددی را در مسترپکت و گزارش DB-MIG-003 اصلاح کردم: تصمیم مالک دربارهٔ Decimal، `ROUND_HALF_UP` و ذخیرهٔ INTEGER قطعی است؛ هشت رکورد تاریخی FZAR/METALS بدون تغییر می‌مانند.
- مسیر مهاجرت تمیز v1–v12 را از ادامهٔ تاریخی v9 تا v13 جدا و مستند کردم.
- ماتریس نسخه‌مند ORM و اشیای migration-only، از جمله indexها و triggerها، را به گزارش DB-MIG-003 افزودم.
- انتظار نادرست تست مربوط به v9 ناقص را قبلاً اصلاح کرده بودم؛ تست اکنون خطای پیش‌شرط v10 را انتظار دارد.

فایل‌های تغییر‌یافته:

- [مسترپکت پایگاه داده](D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md)
- [طرح migration و سازگاری داده](D:/winprojects/analyzer/database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md)
- [گزارش تطبیق ORM و schema](D:/winprojects/analyzer/database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md)
- [تست canonical writer](D:/winprojects/analyzer/src/tests/test_canonical_writer.py)

کار هنوز کامل نیست: template catalog متصل به شرکت و نوع گزارش وجود ندارد، و CSV موجود برای OHLC بازار است؛ قرارداد CSV مالی canonical در بخش قابل‌خواندن پرامپت تعریف نشده. این موارد و وضعیت PARTIAL وظایف در گزارش ثبت شدند. تست‌ها اجرا نشدند؛ دیتابیس باز یا تغییر داده نشد و هیچ دستور Git اجرا نکردم.