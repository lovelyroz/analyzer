
#  report of Stage 7 — Prompt S7-PARALLEL-057



## گزارش بررسی Forecast در Stage 5 و مصرف‌کنندگان آن

### خلاصه

مسیر runtime برای تولید Forecast در کد وجود دارد: سرویس Stage 5 داده‌های ورودی را می‌خواند، آن‌ها را با ورودی Trend و سایر ورودی‌های caller ترکیب می‌کند، Forecast Engine را اجرا می‌کند و `CompanyForecastResult` را برمی‌گرداند. سناریوها و provenance در حافظه نگهداری می‌شوند؛ سرویس Forecast رکورد خروجی را در دیتابیس ذخیره نمی‌کند.

در بررسی کد، **caller تولیدی‌ای که `generate_forecast` را فراخوانی کند پیدا نشد**. Stageهای 6، 7 و 9 رابط دریافت خروجی Forecast را دارند، اما این رابط‌ها به‌تنهایی وجود caller تولیدی را اثبات نمی‌کنند.

### مسیر تولید تا مصرف

```text
Session تحت مالکیت caller + شناسه شرکت/دوره + cutoff
    ├── خواندن داده‌های Stage 1 و تاریخچه سهام
    ├── دریافت Trend و ورودی‌های دیگر از caller
    └── ساخت financial context
             ↓
        Forecast Engine
             ↓
      CompanyForecastResult
      (سناریوها و provenance در حافظه)
        ├── تحویل به caller
        ├── records() برای ساخت رکوردهای runtime
        └── مصرف در سرویس‌های پایین‌دستی
```

`CompanyForecastResult.records()` رکوردهای Bear، Base و Bull را در حافظه می‌سازد. این رکوردها شناسهٔ دیتابیسی ندارند؛ پارامتر سازگاری `forecast_id_start` نیز نادیده گرفته می‌شود.

### Callerها و مصرف‌کنندگان

| فایل/تابع | نوع | دریافت Forecast | وابستگی به persistence |
|---|---|---|---|
| `src/forecast/service.py:generate_forecast` | نقطهٔ ورودی تولیدی؛ caller تولیدی پیدا نشد | داده‌ها را از Session caller می‌خواند و Trend و ورودی‌های دیگر را از caller می‌گیرد | `CompanyForecastResult` برمی‌گرداند؛ فراخوانی repository یا نوشتن خروجی ندارد |
| `src/valuation/service.py:calculate_valuation_as_of_jalali` و `src/valuation/engine.py:calculate_valuation` | مصرف‌کنندهٔ تولیدی | `CompanyForecastResult` آماده را می‌گیرند | سناریوها و provenance را مصرف می‌کنند؛ به Forecast ID یا جدول خروجی وابسته نیستند |
| `src/decision/service.py:calculate_decision_as_of_jalali` | رابط orchestration تولیدی | Forecast آماده را دریافت می‌کند و برای valuation و Stage 9 به‌کار می‌برد | تولید یا بازیابی Forecast را به caller واگذار می‌کند |
| `src/evaluation/pipeline.py:run_evaluation_pipeline` | رابط مصرفی Stage 6 | فهرستی از `ForecastRecord`ها می‌گیرد | رکوردها را فقط می‌خواند؛ Session دیتابیس یا repository ندارد |
| `src/tests/test_stage5_forecast.py` | فقط تست | سرویس تولید را در تست‌ها فراخوانی می‌کند | نبود write، نبود جدول خروجی، نتیجهٔ runtime، سناریوها و provenance را بررسی می‌کند |
| `src/tests/test_stage789_service_interface.py` | فقط تست | یک Forecast ساخته‌شده به سرویس می‌دهد | handoff از Stage 7 به 9 را بررسی می‌کند؛ caller تولیدی Stage 5 را ثابت نمی‌کند |
| `src/tests/test_stage1_database_integrity.py` | فقط تست | دیتابیس آزمایشی و migrationها را بررسی می‌کند | حذف جدول‌های Forecast و حفظ داده‌های ورودی را می‌سنجد |

جست‌وجوی نمادها، فراخوانی‌های Forecast دیگری را در تست‌های `test_canonical_writer.py` و `test_canonical_stage5_adapter.py` نیز نشان داد. این موارد هم تستی هستند، نه callerهای تولیدی.

### مدل‌ها، جدول‌ها و migrationها

`ForecastVersion` و `ForecastInputRefModel` روی `LegacyForecastBase` تعریف شده‌اند. این metadata جدا از `Base` فعال برنامه است و برای بازسازی schema تاریخی migrationها استفاده می‌شود؛ بنابراین وجود این مدل‌ها به‌معنای فعال‌بودن persistence در runtime نیست.

- Migration 7 دو جدول `forecast_versions` و `forecast_input_refs` را می‌سازد.
- Migration 8 همان دو جدول را حذف می‌کند.
- در مسیر نصب تمیز، migrationهای فعلی تا نسخهٔ 17 اجرا می‌شوند.
- در مسیر بازیابی دیتابیس‌هایی با تاریخچهٔ قدیمی v9، migrationها تا نسخهٔ 18 ادامه پیدا می‌کنند.

تست‌های migration نبود جدول‌های خروجی را پس از upgrade بررسی می‌کنند. در این بررسی دیتابیس واقعی خوانده نشد؛ بنابراین این نتیجه دربارهٔ کد و تست‌هاست، نه وضعیت یک دیتابیس مشخص.

### وابستگی‌ها و ریسک حذف persistence

در مسیرهای runtime بررسی‌شده، مصرف‌کننده‌ای به Forecast ID، ردیف نسخه یا lookup از جدول خروجی وابسته نیست. Stage 6 از داده و provenance موجود در `ForecastRecord` استفاده می‌کند و valuation از سناریوها و ورودی‌های Forecast استفاده می‌کند.

ریسک اصلی، نبود شواهد برای یک هماهنگ‌کنندهٔ تولیدی است که نتیجهٔ Stage 5 را به مراحل بعدی تحویل دهد. تست‌های Stage 7→9 از Forecast ساخته‌شده استفاده می‌کنند و pipeline ارزیابی فهرست رکوردها را از caller می‌گیرد؛ هیچ‌کدام caller تولیدی Stage 5 را اثبات نمی‌کنند.

### پوشش تست و نتیجهٔ اجرای گزارش‌شده

در فایل `reply.md`، اجرای گزارش‌شده چنین بود:

- تست‌های Stage 7→9: **۱۱۴ مورد موفق**
- تست‌های Stage 5 و یکپارچگی دیتابیس: **۳۱۳ مورد موفق، ۱ مورد ناموفق**

شکست اول به انتظار نادرست نسخهٔ migration مربوط بود: مسیر نصب تمیز تا نسخهٔ 17 می‌رود، درحالی‌که تست 18 را انتظار داشت. پس از اصلاح آن، شکست باقی‌مانده نشان داد تست ستون `fiscal_year_start_month` را در جدول اشتباه جست‌وجو می‌کرد. این ستون در `canonical_company_fiscal_calendars` قرار دارد، نه در `companies`. انتظار تست اصلاح شد. **پس از این اصلاح، تست‌ها دوباره اجرا نشدند؛ بنابراین نتیجهٔ اجرای تازه‌ای برای تأیید پاس‌شدن همهٔ موارد نداریم.**

### فایل‌های بررسی‌شده

فایل‌های مشخص‌شده در پرامپت و نیز این فایل‌های اضافی بررسی شدند:

- `src/valuation/engine.py` برای بررسی مصرف Forecast و provenance
- `src/scripts/inspect_database_migration_state.py` برای بررسی گزارش وضعیت جدول‌های تاریخی
- `src/tests/test_stage6_production_pipeline.py` برای بررسی مرز write در pipeline ارزیابی
- `src/tests/test_stage1_database_integrity.py` برای بررسی migrationها و schema فعال
- بخشی از `src/tests/test_canonical_writer.py` برای تعیین اینکه فراخوانی Forecast تستی است یا تولیدی
- `src/models/canonical.py` برای تعیین محل درست ستون تقویم مالی

### وضعیت Task 057

**DONE به‌عنوان گزارش ممیزی فقط‌خواندنی.** این وضعیت به‌معنای تکمیل کارهای پیاده‌سازی 054 و 055 نیست؛ آن‌ها در packet به‌عنوان کارهای جداگانه باقی مانده‌اند.