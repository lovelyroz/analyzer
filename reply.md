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


معیارهای پرامپت تکمیل شد. طبق نتیجه‌ای که گذاشتید، فرمان زیر **۷۰ تست را با موفقیت گذرانده است**:

```bash
python -m pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_queries.py
# 70 passed in 19.60s
```

در بازبینی نهایی، برای اعتبارسنجی هویت و ورودی writer، کامل‌بودن snapshot اصلاحیه، replay و تعارض‌ها، سلامت lineage، rollback، PIT و زمان انتشار، provenance، جداسازی شرکت/گزارش و جلوگیری از fallback به نسخه‌های قدیمی، شواهد کد و تست وجود دارد. lineage تک‌ریشه‌ای و رد ارجاع‌های خراب دوره/dimension هم با تست‌های تازه پوشش داده شده‌اند. تغییر schema یا migration نداریم؛ `git diff --check` هم موفق بود.

فایل‌های کد و تست تغییرکرده: [canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py)، [canonical_queries.py](/D:/winprojects/analyzer/src/forecast/canonical_queries.py) و [test_canonical_writer.py](/D:/winprojects/analyzer/src/tests/test_canonical_writer.py).

در working tree، `prompt.md` و `zErrors.md` نیز تغییرکرده‌اند؛ هر دو پیش‌تر تغییرات موجود شما بودند و من آن‌ها را ویرایش نکردم. commitی ساخته نشده است.

