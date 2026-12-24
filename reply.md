**خلاصه:** چرخهٔ عمر نسخه‌های Canonical و اعتبارسنجی PIT تکمیل شد. خروجی تست‌ها: **۶۶ موفق**. Commit نساختم، طبق درخواست شما.

**فایل‌های تغییر‌یافته در این کار:**

- `src/ingestion/canonical_writer.py`
- `src/forecast/canonical_queries.py`
- `src/tests/test_canonical_writer.py`
- `src/tests/test_canonical_queries.py`



در writer، اعتبارسنجی هویت و replay، کامل‌بودن snapshot اصلاحی و صحت lineage پوشش داده شده‌اند. PIT نیز lineage کامل، provenance، scope و cutoff را fail-closed بررسی می‌کند. برای افزودن fact با period جدید، predecessor بین گزارش‌ها، هویت fact resolve‌نشده و چرخهٔ خارج از cutoff تست رگرسیون اضافه شده است. هیچ schema یا migration تغییر نکرده است.

**چک‌لیست پذیرش**

1. PASS — هویت report، version، source، revision و company اعتبارسنجی می‌شود.
2. PASS — correction ناقص رد می‌شود.
3. PASS — حذف ضمنی fact پذیرفته نمی‌شود.
4. PASS — اصلاح fact موجود و افزودن fact جدید پشتیبانی می‌شود.
5. PASS — predecessor ناموجود یا متعلق به scope دیگر رد می‌شود.
6. PASS — fork و cycle رد می‌شوند.
7. PASS — cutoff تاریخی lineage خراب را پنهان نمی‌کند.
8. PASS — replay فقط برای نسخهٔ یکسان idempotent است.
9. PASS — replay متعارض نسخه یا fact اضافه ایجاد نمی‌کند.
10. PASS — خطاها state ناقص باقی نمی‌گذارند.
11. PASS — PIT فقط facts نسخهٔ انتخاب‌شده را می‌خواند.
12. PASS — PIT برای پرکردن snapshot ناقص fallback نمی‌کند.
13. PASS — publication time و cutoff رفتار قطعی دارند.
14. PASS — تست‌های رگرسیون موارد اصلی را پوشش می‌دهند.
15. PASS — تست‌های مرتبط موفق‌اند: ۶۶ passed.
16. PASS — تغییرها در Git قابل ردیابی‌اند.

(analyzer) PS D:\winprojects\analyzer> python -m pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_queries.py
>>
..................................................................                                               [100%]
66 passed in 18.96s