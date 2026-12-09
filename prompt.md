# Stage 7 — Prompt S7-PARALLEL-057
## Task 057 · S7-T029 — ممیزی حفظ جریان Runtime و مصرف‌کنندگان Forecast

### بخش اول — دستورهای Agent

**مرجع انحصاری:** `STAGE7_MASTER_WORKING_PACKET.md`

**نوع مأموریت:** AUDIT-ONLY / READ-ONLY

**هدف:** بررسی مستقل مسیر تولید Forecast در Stage 5 و تمام مصرف‌کنندگان آن، برای تعیین اینکه حذف persistence خروجی Forecast چگونه باید انجام شود و آیا جریان runtime بین Stage 5 و مراحل بعدی سالم و قابل حفظ است.

### 1. فایل‌های اولیهٔ مجاز

ابتدا فقط این فایل‌ها را بخوان:

- `STAGE7_MASTER_WORKING_PACKET.md`
- `WORKFLOW_RULES.md`
- `src/forecast/service.py`
- `src/forecast/schema.py`
- `src/forecast/engine.py`
- `src/forecast/queries.py`
- `src/forecast/adapter.py`
- `src/forecast/canonical_adapter.py`
- `src/forecast/canonical_queries.py`
- `src/models/forecast.py`
- `src/migrations/runner.py`
- `src/tests/test_stage5_forecast.py`
- `src/tests/test_stage789_service_interface.py`
- `src/evaluation/pipeline.py`
- `src/evaluation/schema.py`
- `src/valuation/service.py`
- `src/decision/service.py`
- `src/market/service.py`
- `src/trend/engine.py`

اگر فایل دیگری واقعاً لازم شد، پیش از بازکردن آن، مسیر دقیق و دلیل فنی نیاز به آن را در گزارش خود ثبت کن. این مجوز فقط برای خواندن است.

### 2. ممنوعیت‌ها

1. هیچ فایلی را تغییر نده، ایجاد نکن، حذف نکن یا جابه‌جا نکن.
2. `STAGE7_MASTER_WORKING_PACKET.md` و `WORKFLOW_RULES.md` مطلقاً فقط خواندنی هستند.
3. `reply.md` و `zErrors.md` را تغییر نده.
4. هیچ Migration، دیتابیس، جدول یا داده‌ای را اجرا یا دست‌کاری نکن.
5. هیچ تست، برنامه، اسکریپت، لاینتر یا فرمان Git اجرا نکن.
6. هیچ Commit یا Push انجام نده.
7. فرمول Forecast، خروجی مالی، پارامترها و قراردادهای Stage 5 تا Stage 7 را تغییر نده.
8. فرض نکن هر ارجاعی به `ForecastRecord` در تست، الزاماً مسیر تولیدی است.

### 3. بررسی‌های الزامی

**A — مسیر تولید Forecast**

از تابع عمومی تولید Forecast شروع کن و مسیر را تا خروجی نهایی دنبال کن:

- ورودی‌های Session و هویت شرکت/دوره
- خواندن داده‌های خام و نرمال‌شده
- ورودی‌های Trend و سایر ورودی‌های caller
- اجرای Forecast Engine
- ساخت `CompanyForecastResult`
- نگهداری Scenarioها و provenance در حافظه
- بازگشت نتیجه به caller

مشخص کن آیا در مسیر تولیدی هیچ INSERT/UPDATE یا فراخوانی repository برای ذخیرهٔ Forecast انجام می‌شود یا خیر.

**B — جداول و Migrationها**

وضعیت این موارد را از روی کد مشخص کن:

- `ForecastVersion`
- `ForecastInputRefModel`
- `forecast_versions`
- `forecast_input_refs`
- Migration ایجاد جداول تاریخی
- Migration حذف جداول خروجی

تفکیک کن:
- مدل‌های فعال ORM
- مدل‌های صرفاً legacy برای بازسازی Migration تاریخی
- جداولی که در schema فعال ساخته می‌شوند
- جداولی که Migration حذف می‌کند

وجود کلاس legacy را به‌اشتباه معادل فعال‌بودن persistence تلقی نکن.

**C — مصرف‌کنندگان واقعی Forecast**

تمام ارجاع‌های برنامه‌ای به این موارد را به‌صورت هدفمند جست‌وجو کن:

- `generate_forecast`
- `CompanyForecastResult`
- `ForecastRecord`
- `records()`
- `ForecastVersion`
- `ForecastRecordRepository`
- `forecast_versions`
- `forecast_input_refs`

برای هر caller مشخص کن:

- فایل و تابع
- production یا test-only
- ورودی Forecast را چگونه دریافت می‌کند
- آیا خروجی runtime را مستقیم مصرف می‌کند؟
- آیا به DB persistence یا Forecast ID ذخیره‌شده وابسته است؟
- حذف persistence چه اثری بر آن دارد؟

Stage 6، Stage 7 و Stage 9 را جداگانه بررسی کن. وجود service interface به‌تنهایی اثبات caller تولیدی نیست.

**D — آزمون‌های موجود**

تست‌های موجود را فقط بخوان. بررسی کن آیا تست‌ها این موارد را اثبات می‌کنند:

1. تولید Forecast بدون write به دیتابیس
2. نبود جداول خروجی در schema فعال پس از Migration
3. بازگشت `CompanyForecastResult` در runtime
4. حفظ Bear / Base / Bull
5. عدم تغییر داده‌های خام و نرمال‌شده
6. حفظ provenance ورودی در حافظه
7. مصرف‌کنندگان downstream بدون Forecast persistence

هیچ تستی اجرا نکن و نتیجهٔ PASS ادعا نکن.

### 4. نتیجهٔ مورد انتظار

برای Task **057 · S7-T029** یک گزارش قابل ممیزی تهیه کن:

1. خلاصهٔ اجرایی
2. نمودار متنی مسیر تولید Forecast تا مصرف‌کنندگان
3. جدول callerها و مصرف‌کنندگان با تفکیک production/test
4. وضعیت مدل‌ها و جداول Forecast
5. وضعیت Migration 7 و 8 و ترتیب اجرای آن‌ها
6. وابستگی‌های واقعی به persistence
7. ریسک‌های حذف persistence و راه حفظ جریان runtime
8. تست‌های موجود و شکاف‌های تستی
9. فایل‌های بررسی‌شده و فایل‌های اضافه‌ای که با دلیل باز شده‌اند
10. وضعیت Task 057: `DONE`، `PARTIAL`، `NOT DONE` یا `BLOCKED` با شاهد

**مهم:** اگر مسیر واقعی تولیدی برای یک مصرف‌کننده پیدا نشد، صریحاً بنویس «اثبات نشد». caller تستی را به‌عنوان caller برنامه معرفی نکن.

### 5. خروجی و تحویل

گزارش را در پاسخ خودت ارائه کن. هیچ فایل پروژه‌ای را تغییر نده.

فرمان‌های دقیق تست پیشنهادی را برای اجرای بعدی توسط کاربر بنویس؛ اما تست‌ها را اجرا نکن.

---

### بخش دوم — دستور User

- ابتدا `Fetch origin` و `Pull origin` را در GitHub Desktop انجام بده تا ایجنت آخرین نسخهٔ Master Packet را ببیند.
- فقط همین Prompt را به ایجنت لوکال بده.
- گزارش کامل ایجنت را بدون خلاصه‌سازی برای ChatGPT بفرست.
- هیچ فایل یا تغییر دیگری را دستی جابه‌جا یا جایگزین نکن.
- نتیجهٔ تست را فقط وقتی ارائه کن که خودت فرمان پیشنهادی را اجرا کرده باشی.