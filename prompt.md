# Stage 7 — Prompt S7-PARALLEL-059
## Final Acceptance Review and Closure of Task 054 · S7-T026

### هدف
تعیین تکلیف نهایی Task **054 · S7-T026 — حذف write path تولیدی Forecast persistence** بر اساس شواهد کد و تست‌های اجراشده توسط کاربر.

این Prompt ادامهٔ کار قبلی است؛ ممیزی‌های انجام‌شده را از ابتدا تکرار نکن. روی شکاف‌هایی تمرکز کن که باعث شدند Auto-review قبلی اجازهٔ DONE کردن Task را ندهد.

### شواهد قطعی موجود در reply.md

گزارش قبلی می‌گوید:

- `generate_forecast` در `src/forecast/service.py` یک `CompanyForecastResult` برمی‌گرداند.
- `to_record()` و `records()` در `src/forecast/schema.py` فقط اشیای حافظه‌ای می‌سازند.
- جست‌وجوی قبلی، `ForecastRecordRepository`، API ذخیره‌سازی Forecast و caller تولیدی برای persistence پیدا نکرده است.
- `ForecastVersion` و `ForecastInputRefModel` در مدل‌های legacy و migrationها باقی مانده‌اند.
- caller تولیدی Stage 5 در سورس پیدا نشده؛ بنابراین مسیر E2E واقعی اثبات نشده است.
- تست‌های مربوط به عدم persistence و مصرف‌کنندگان اجرا شده‌اند.

**نتایج واقعی تست که کاربر در reply.md ثبت کرده است:**

```text
python -m pytest src/tests/test_stage5_forecast.py src/tests/test_stage6_production_pipeline.py

349 passed in 2.78s
```

```text
python -m pytest src/tests/test_stage789_service_interface.py

4 passed in 1.40s
```

این نتایج را معتبر و اجراشده توسط کاربر تلقی کن. تست‌ها را دوباره اجرا نکن.

### مرحله اول — بررسی دقیق شکاف‌های پذیرش

ابتدا `WORKFLOW_RULES.md` و بخش‌های مرتبط `STAGE7_MASTER_WORKING_PACKET.md` را بخوان.

سپس با استفاده از شواهد موجود و بررسی تکمیلی محدود، این چهار معیار را جداگانه تعیین تکلیف کن:

**1. نبود write path تولیدی**

- همهٔ تعریف‌ها و referenceهای `ForecastRecordRepository`، `save()` و هر API یا helper معادل را در کل `src` بررسی کن.
- ساخت repository، dependency injection، factoryها، orchestration و call chainهای احتمالی را هم بررسی کن.
- test-only و migration-only references را از production references تفکیک کن.
- صرفاً نبودن نام یک repository در جست‌وجو را اثبات کافی تلقی نکن.

**2. نبود امکان persistence ناخواسته در API و defaultها**

- بررسی کن آیا API عمومی Forecast، service constructor، configuration یا default behavior می‌تواند خروجی را ناخواسته در DB ذخیره کند.
- بررسی کن آیا مدل legacy یا repository غیرفعال از مسیر production قابل دسترسی است.
- اگر API یا wiring تولیدی برای persistence وجود ندارد، شواهد دقیق آن را ثبت کن.
- اگر مسیر قابل دسترسی وجود دارد، فقط همان مسیر را در محدودهٔ مجاز حذف یا fail-closed کن.

**3. حفظ خروجی runtime و مصرف‌کنندگان**

- قرارداد `CompanyForecastResult` و مصرف آن در Stage 6، Stage 7 و Stage 9 را بررسی کن.
- مطمئن شو مصرف‌کنندگان به Forecast database ID یا lookup از جدول خروجی وابسته نیستند.
- نبود caller واقعی Stage 5 را صریح ثبت کن؛ مسیر E2E ساختگی نساز.
- فرمول‌ها، خروجی‌های مالی و provenance ورودی را تغییر نده.

**4. تفکیک مدل‌ها و migrationهای تاریخی**

- باقی‌ماندن `ForecastVersion` و `ForecastInputRefModel` در مدل‌ها یا migrationهای تاریخی به‌تنهایی دلیل وجود write path تولیدی نیست.
- Task 055 مسئول حذف schema فعال است؛ در این Prompt هیچ مدل یا جدول یا migration را حذف نکن.
- داده‌های ورودی و source provenance باید دست‌نخورده بمانند.

### مرحله دوم — تصمیم دربارهٔ وضعیت Task

با معیارهای خود Master Packet تصمیم بگیر:

**اگر هر چهار معیار با شواهد مستقیم کد تأیید شدند:**
- Task `054 · S7-T026` را در Master Packet به `[x] DONE` تغییر بده.
- شواهد دقیق فایل، symbol، call relationship و نتایج تست ثبت‌شده توسط کاربر را در بخش closure evidence اضافه کن.
- روشن کن که E2E واقعی اثبات نشده و نبود caller تولیدی یک محدودیت مستقل است، نه نقصی که با ساخت مسیر مصنوعی رفع شود.
- وضعیت Taskهای 055، 056 و 057 را باز نگه دار.

**اگر حتی یک معیار تأیید نشد:**
- Task را DONE نکن.
- فقط اگر یک write path واقعی و قابل دسترسی در production پیدا شد، حداقل اصلاح لازم را انجام بده.
- اگر مانع به تصمیم مالک یا پیش‌نیاز دیگری وابسته است، Task را PARTIAL یا BLOCKED نگه دار و دقیقاً همان مانع را گزارش کن.
- صرفاً برای راضی‌کردن Auto-review تغییر کد غیرضروری ایجاد نکن.

### محدودیت‌های قطعی

- Task 055 · S7-T027 را اجرا نکن.
- Task 056 · S7-T028 را اجرا نکن.
- Task 057 · S7-T029 را اجرا نکن.
- هیچ migration، schema، جدول یا مدل تاریخی را حذف یا تغییر نده.
- هیچ فرمول Forecast یا قرارداد مالی را تغییر نده.
- تست، اسکریپت، برنامه، migration، database command، linter یا Git command اجرا نکن.
- `reply.md` و `zErrors.md` را تغییر نده.
- فایل‌های Database و Database Master Packet را تغییر نده.
- Commit یا Push انجام نده.

### گزارش نهایی اجباری

1. Prompt ID و Task ID.
2. نتیجهٔ جداگانهٔ چهار معیار پذیرش.
3. فایل‌ها و symbolهای بررسی‌شده و شواهد مستقیم.
4. فایل‌های تغییرکرده و دلیل هر تغییر؛ اگر تغییری لازم نبود، صریحاً اعلام کن.
5. وضعیت نهایی Task 054 و دلیل دقیق آن.
6. وضعیت Taskهای 055، 056 و 057 با تأیید اینکه دست‌نخورده مانده‌اند.
7. نتایج تست قبلی کاربر را با همان تعداد و زمان ثبت کن؛ آن‌ها را به‌عنوان اجرای جدید ایجنت معرفی نکن.
8. اگر Task بسته شد، محل ثبت Closure Evidence در Master Packet را اعلام کن.
9. اگر بسته نشد، دقیقاً یک فهرست از شواهد یا اقدام‌های باقی‌مانده ارائه کن.

**اصل نهایی:** Task را نه به‌دلیل نبود یک نام در جست‌وجو و نه به‌دلیل سبز بودن تست‌ها، بلکه فقط با اثبات تمام معیارهای پذیرش ببند.