## گزارش اجرای PROMPT.md — Task 058

**وضعیت: DONE.**

- در ۲۴ محل تاریخی Audit، `datetime.utcnow()` پیش‌تر با روشی سازگار با قرارداد naive UTC جایگزین شده بود؛ این نوبت مورد باقیمانده‌ای پیدا نشد.
- آزمون Stage 1 مسیر واقعی ingestion را با ساعت ثابت بررسی می‌کند.
- آزمون KPI قرارداد زمانی هر ۲۱ خروجی را pin می‌کند.
- آزمون Trend زمان ثابت و محاسبات سه افق را بررسی می‌کند.
- فرمول‌ها و رفتار محاسباتی تغییر نکرده‌اند و warningها مخفی نشده‌اند.

**فایل‌های تغییرکرده:** `src/tests/test_stage1_rules.py`، `src/tests/test_stage2_kpis.py`، `src/tests/test_stage4_trend.py` و `STAGE7_MASTER_WORKING_PACKET.md`.

**نتیجهٔ اجرای شما:** ۱۳۴ تست موفق در ۱٫۳۰ ثانیه. این نتیجه در [Master Working Packet](/D:/winprojects/analyzer/STAGE7_MASTER_WORKING_PACKET.md:82) ثبت شد. درصد کلی Stage 7 در Packet تعریف نشده است؛ وضعیت کلی آن همچنان OPEN است.

## گزارش Prompt S7-REMED-003 — Task 059 · S7-REMED-002

**Status: DONE**

**Files inspected:** `WORKFLOW_RULES.md`, بخش Task 059 از `STAGE7_MASTER_WORKING_PACKET.md`, `src/tests/test_ingestion_fx.py`, `requirements.txt`, `.github/workflows/tests.yml`.

**Files changed:** `src/tests/test_ingestion_fx.py`, `STAGE7_MASTER_WORKING_PACKET.md`, `reply.md`.

**Exact implementation:** import محلی `openpyxl` در تست XLSX داخل `try/except ModuleNotFoundError` قرار گرفت. اگر خود `openpyxl` غایب باشد، تست با پیام صریح dependency اجباری XLSX و دستور نصب requirements شکست می‌خورد؛ اگر dependency دیگری مفقود باشد، خطای مربوط به آن بدون تغییر بالا می‌رود. تست واقعی `ingest_fx_xlsx` و assertionهای اصلی آن حفظ شدند. بررسی نشان داد قبل از تغییر نیز تست به‌جای Skip با import مستقیم شکست می‌خورد، اما پیام روشنی برای dependency اجباری نداشت.

**Acceptance evidence:** با نصب dependency تست XLSX همان مسیر واقعی را اجرا می‌کند؛ در نبود `openpyxl` مسیر جدید به‌جای Skip خطای قابل‌تشخیص می‌دهد؛ تست و assertions حذف یا تضعیف نشدند. `openpyxl` در `requirements.txt` درج شده و CI با `pip install -r requirements.txt pdfplumber` آن را نصب می‌کند. هر دو فایل فقط خوانده شدند و تغییر نکردند. Migration، دیتابیس و Taskهای خارج از محدوده دست‌نخورده ماندند.

**Test execution:** توسط Agent اجرا نشد. نتیجه‌ای که مالک گزارش کرد: **8 passed in 5.49s**.

**Exact test command for owner:** `python -m pytest D:\winprojects\analyzer\src\tests\test_ingestion_fx.py`

**Remaining blockers:** ندارد.



1. **Prompt ID:** `S7-AUDIT-057`
2. **Task:** `057 · S7-T029`
3. **نوع کار:** ممیزی فقط‌خواندنی
4. **فایل‌های بررسی‌شده:**
   - `WORKFLOW_RULES.md`
   - `STAGE7_MASTER_WORKING_PACKET.md`
   - `src/forecast/service.py`
   - `src/forecast/schema.py`
   - `src/evaluation/pipeline.py`
   - `src/evaluation/observation.py`
   - `src/valuation/service.py`
   - `src/decision/service.py`
   - `src/tests/test_stage5_forecast.py`
   - `src/tests/test_stage6_production_pipeline.py`
   - `src/tests/test_stage789_service_interface.py`

5. **فایل‌های اضافی بررسی‌شده:** هیچ‌کدام.

6. **نقشهٔ جریان داده:**
   - **Stage 5 تولید:** `generate_forecast` در `src/forecast/service.py:316` ورودی Stage 1 را با Session می‌خواند (`:372–422`)، context و provenance می‌سازد، `ForecastEngine` را صدا می‌زند (`:461`) و `CompanyForecastResult` را برمی‌گرداند (`:484`). در مسیر تولیدی بررسی‌شده، نوشتن خروجی Forecast، commit یا lookup از جدول خروجی دیده نشد.
   - **خروجی runtime:** `CompanyForecastResult` در `src/forecast/schema.py:34` یک dataclass است. `to_record()` و `records()` در `:53–107` رکوردهای `ForecastRecord` را در حافظه می‌سازند. `forecast_id` و `forecast_id_start` فقط برای سازگاری قدیمی پذیرفته و نادیده گرفته می‌شوند؛ `ForecastRecord` در `:194` شناسهٔ دیتابیس ندارد.
   - **Stage 6:** `run_evaluation_pipeline` در `src/evaluation/pipeline.py:134` فهرست `ForecastRecord` و Actualهای caller-supplied را می‌گیرد؛ قراردادش رکوردها را read-only و بدون بازنویسی تعریف می‌کند (`:147–148`). `evaluation_key_for` و `build_observation` در `src/evaluation/observation.py:113,286` هویت، cutoff و provenance همان رکورد runtime را منتقل می‌کنند. این pipeline خود به ForecastRecord ذخیره‌شده نیاز ندارد.
   - **Stage 7 و 9:** `calculate_valuation_as_of_jalali` در `src/valuation/service.py:18` مستقیماً `CompanyForecastResult` می‌گیرد و از Session برای بازیابی قیمت بازار استفاده می‌کند (`:45`)، سپس همان نتیجهٔ Forecast را به ValuationEngine می‌دهد (`:52–58`). `calculate_decision_as_of_jalali` در `src/decision/service.py:26` همان نتیجهٔ درون‌حافظه‌ای را به Valuation (`:56–63`) و سپس DecisionEngine (`:65`) می‌فرستد. این مسیرها به رکورد Forecast یا شناسهٔ دیتابیس وابسته نیستند.

7. **وابستگی‌های persistence:**
   - **وابستگی تولیدی اثبات‌شده به persistence خروجی Forecast:** در فایل‌های runtime بررسی‌شده موردی پیدا نشد. Session در Stage 5 برای خواندن ورودی‌های منبع به کار می‌رود؛ استفاده از Session در valuation نیز برای قیمت بازار است.
   - **تاریخی:** Master Packet در شواهد Task 054 ثبت می‌کند که `ForecastVersion` و `ForecastInputRefModel` به مدل‌ها و migrationهای تاریخی مربوط‌اند و در مسیر runtime فعال مصرف نمی‌شوند. این ممیزی migration یا مدل‌های خارج از فهرست مجاز را دوباره باز نکرد.
   - **test-only:** تست Stage 5 در `src/tests/test_stage5_forecast.py:1237–1257` صریحاً نبود writeهای دیتابیس و نبود جدول‌های خروجی را می‌سنجد. تست Stage 6 در `src/tests/test_stage6_production_pipeline.py:69–91` رکوردهای Forecast را مستقیماً می‌سازد و در `:544–551` کنترل می‌کند که pipeline فاقد writeهای Stage 5 باشد. تست Stage 7→9 در `src/tests/test_stage789_service_interface.py:61–78,114–131` یک `CompanyForecastResult` مصنوعی می‌سازد و سرویس‌های واقعی پایین‌دستی را اجرا می‌کند؛ این تست، تولید واقعی Stage 5 را به آن‌ها وصل نمی‌کند.

8. **شواهد و ریسک حذف schema:** شواهد موجود نشان می‌دهد مصرف‌کنندگان runtime خروجی را از طریق dataclassهای حافظه‌ای می‌گیرند؛ بنابراین حذف جداول خروجی به‌خودی‌خود مسیر مصرف‌کنندگان بررسی‌شده را قطع نمی‌کند. provenance ورودی با `ForecastInputRef` و `input_refs` داخل نتیجه/رکورد runtime منتقل می‌شود. سیاست داده‌های نصب‌های موجود و سازگاری migration همچنان باید در Task 055 بررسی شود.

9. **موارد اثبات‌نشده و محدودیت‌ها:** در فایل‌های مجاز این ممیزی caller واقعی برنامه‌ای که `generate_forecast` را تولیدی اجرا و خروجی را به Stage 6 یا Stage 7 تحویل دهد پیدا نشد. شواهد Task 054 در Master Packet نیز نبود caller تولیدی را ثبت کرده است؛ بنابراین مسیر کامل E2E از Stage 5 اثبات‌شده نیست. تست Stage 7→9 صرفاً قرارداد پایین‌دستی را با Forecast مصنوعی می‌سنجد. پس از تغییرات Taskهای 055 یا 056، این جریان باید دوباره ممیزی شود.

10. **وضعیت پیشنهادی Task:** **DONE**؛ دامنهٔ ممیزی و مصرف‌کنندگان مشخص‌شده بررسی شد و نبود caller تولیدی به‌عنوان یافته و محدودیت ثبت شد، نه به‌عنوان مسیر اثبات‌شده.

11. **فرمان تست پیشنهادی:** لازم نیست؛ این Task ممیزی فقط‌خواندنی بود و تست اجرا نشد.

12. **کارهای خارج از محدوده:** هیچ کد، schema، migration، دیتابیس، تست یا سندی تغییر نکرد؛ هیچ تست، اسکریپت، lint یا فرمان Git اجرا نشد. Taskهای 055 و 056 انجام نشدند.



- **Task:** `055 · S7-T027`
- **وضعیت:** DONE
- **فایل‌های تغییرکرده:** `src/migrations/runner.py`، `src/tests/test_stage1_database_integrity.py`، `src/tests/test_migration_12_constraints.py`
- **Migrationهای جدید:** نسخهٔ ۱۸ برای clean lineage با نام `forecast_output_persistence_removed_final` و نسخهٔ ۱۹ برای legacy-v9 lineage با نام `forecast_output_persistence_removed_final_after_legacy_v9`.
- **رفتار حذف:** فقط جدول‌های `forecast_input_refs` و سپس `forecast_versions` حذف می‌شوند. اگر جدول‌ها وجود نداشته باشند، migration بدون خطا عبور می‌کند. وابستگی خارجی FK، view یا trigger باعث توقف امن و rollback می‌شود؛ برای dialect غیر SQLite نیز در صورت وجود جدول‌های هدف، migration fail-closed می‌کند.
- **تست‌ها:** پوشش هر دو lineage، اجرای تکراری، نبود جدول‌های هدف، حفظ دادهٔ نامرتبط و توقف در حضور وابستگی اضافه شد. شکست ثبت‌شده در `zErrors.md` برطرف شد: fixtureها اکنون فقط جدول‌های Forecast موردنیاز را می‌سازند.
- **نتیجهٔ اجرا:** طبق خروجی شما، `43 passed in 11.20s` با فرمان `pytest src/tests/test_stage1_database_integrity.py src/tests/test_migration_12_constraints.py`.
- **محدودیت:** migration روی دیتابیس عملیاتی اجرا نشده است.


## گزارش Task 056 · S7-T028 — 2026-12-09

- **وضعیت پیشنهادی:** DONE پس از اجرای فرمان‌های مالک؛ تستی توسط Agent اجرا نشده است.
- **فایل‌های تغییرکرده:** `src/tests/test_stage5_forecast.py`، `src/tests/test_stage6_production_pipeline.py`، `src/tests/test_stage1_database_integrity.py` و این گزارش در `reply.md`.
- **تغییر Stage 5:** استفادهٔ تستی از پارامترهای قدیمی `forecast_id` و `forecast_id_start` حذف شد و نام سه تست «stored record» به «runtime record» تغییر کرد. تست تبدیل runtime حالا سناریوهای BEAR/BASE/BULL، مقدارهای رکورد BASE در برابر chain اصلی و نبود شناسهٔ persistence را بررسی می‌کند. تست‌های واقعی تولید بدون write، حفظ داده‌های ورودی و provenance/PIT نگه داشته شدند.
- **تغییر Stage 6:** عنوان قرارداد از `Forecast Version` به `Runtime ForecastRecord` اصلاح شد؛ تست‌های scoring، عدم mutation، قرنطینهٔ PIT و نبود writeهای Stage 5 حفظ شدند.
- **تغییر migration integration:** تست جدید clean v17→18 با جدول‌های خروجی seedشده، idempotence، حذف نهایی جدول‌ها و حفظ sentinelهای `raw_financial_facts` و `normalized_financial_facts` افزوده شد. تست legacy-v9 v18→19 نیز حفظ همین sentinelها را بررسی می‌کند. تست‌های Task 055 حذف یا تضعیف نشدند.
- **معیارها و شواهد:**
  1. تولید `CompanyForecastResult` در حافظه: `test_production_path_builds_runtime_forecast_from_stage1_facts` و `test_production_path_returns_three_runtime_scenario_records`.
  2. تبدیل مقادیر و provenance به رکوردهای runtime: `test_production_path_returns_three_runtime_scenario_records` و `test_production_path_preserves_stage4_and_input_provenance`.
  3. نبود write یا رکورد خروجی در مسیر تولید: `test_production_path_performs_no_database_writes_or_output_persistence`.
  4. نبود جدول خروجی در schema نهایی clean و legacy-v9: `test_clean_install_migrations_reach_version_eighteen_without_forecast_tables`، `test_clean_v17_final_migration_preserves_source_sentinels` و `test_legacy_v9_lineage_removes_forecast_tables_at_version_nineteen`.
  5. نبود نیاز runtime به repository/save و side effect پنهان: مسیر واقعی `generate_forecast` بدون API ذخیره‌سازی فراخوانی می‌شود و تست SQL، DML را رد می‌کند؛ بررسی کد runtime نیز repository/save path نیافت.
  6. حفظ داده‌های ورودی: `test_production_path_preserves_input_rows` و دو تست migration بالا sentinelهای خام و نرمال‌شده را می‌خوانند.
  7. حفظ PIT/provenance: `test_production_path_preserves_stage4_and_input_provenance`، `test_production_path_keeps_only_cutoff_eligible_runtime_provenance`، `test_pit_leaking_input_quarantined_on_path` و تست‌های `test_input_refs_*` در Stage 5.
  8. قرارداد پایین‌دستی: `test_normal_path_scores_end_to_end` در Stage 6 و `test_real_service_path_preserves_stage5_eps_and_market_provenance` در Stage 7→9؛ Forecast به‌صورت runtime مصرف می‌شود.
- **یافته و محدودیت:** جست‌وجوی تست‌های مرتبط انتظار فعال برای repository/save یا Forecast row در runtime نشان نداد؛ fixtureهای migration تاریخی حفظ شدند. caller واقعی برنامه‌ای که تولید Stage 5 را به Stage 6/7 وصل کند در این Task ساخته یا ادعا نشد؛ تست Stage 7→9 قرارداد سرویس واقعی را با Forecast fixture بررسی می‌کند.
- **فرمان پیشنهادی مالک:** `pytest src/tests/test_stage5_forecast.py src/tests/test_stage6_production_pipeline.py src/tests/test_stage789_service_interface.py src/tests/test_stage1_database_integrity.py src/tests/test_migration_12_constraints.py`
- **محدودیت اجرا:** pytest، migration، application، script، lint و Git اجرا نشدند و دیتابیس عملیاتی دسترسی/تغییری نداشت.


## گزارش Task 056 · S7-T028

**وضعیت پیشنهادی: DONE.** طبق خروجی شما، مجموعهٔ تست‌های پیشنهادی با نتیجهٔ `397 passed in 13.59s` اجرا شد.

- **فایل‌های تغییرکرده:** `src/tests/test_stage5_forecast.py`، `src/tests/test_stage6_production_pipeline.py`، `src/tests/test_stage1_database_integrity.py` و `reply.md`.
- **Stage 5:** حذف استفادهٔ تستی از آرگومان‌های قدیمی `forecast_id` و `forecast_id_start` و تغییر نام سه تست از «stored record» به «runtime record». تست‌ها ساخت Forecast در حافظه، سناریوهای BEAR/BASE/BULL، برابری مقادیر رکورد BASE با chain و نبود شناسهٔ دیتابیس را بررسی می‌کنند.
- **عدم persistence:** مسیر واقعی `generate_forecast` بدون write دیتابیس اجرا و نبود جدول‌های خروجی سنجیده می‌شود. داده‌های ورودی و provenance آن‌ها پس از تولید حفظ می‌شوند.
- **Migrationها:** تست clean lineage مسیر v17→18 و legacy-v9 مسیر v18→19 را پوشش می‌دهد. هر دو نبود جدول‌های Forecast و حفظ sentinelهای دادهٔ خام و نرمال‌شده را بررسی می‌کنند.
- **PIT و provenance:** تست‌های Stage 5 و 6 برای cutoff، ارجاع‌های ورودی و قرنطینهٔ دادهٔ آینده حفظ شده‌اند.
- **قرارداد پایین‌دستی:** Stage 6، Stage 7 و Stage 9 با اشیای runtime Forecast آزموده می‌شوند؛ مسیر Stage 7→9 از سرویس‌های واقعی استفاده می‌کند.
- **محدودیت:** caller واقعی برنامه که تولید Stage 5 را به مراحل بعد وصل کند اثبات نشده است؛ تست E2E مصنوعی ساخته نشده. دیتابیس عملیاتی نیز بررسی یا تغییر نکرد.
