# report of TASK 021 — Independent Forecast Legacy Dependency & Test Coverage Audit

# گزارش ممیزی مستقل Forecast — Task 021

## نتیجهٔ اجرایی

مسیر Forecast **فقط legacy نیست**: در کد فعلی یک مسیر canonical اختیاری و واقعی وجود دارد. با ارائهٔ `canonical_metric_bindings`، `generate_forecast` از `load_stage5_input` و داده‌های canonical استفاده می‌کند و مسیر legacy مالی را صدا نمی‌زند؛ اما مسیر canonical هنوز به بعضی اجزای legacy، از جمله `FinancialMetric` و `FinancialPeriod`، وابسته است. این رفتار در [service.py](D:/winprojects/analyzer/src/forecast/service.py:337)، [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:515) و [__init__.py](D:/winprojects/analyzer/src/forecast/__init__.py:5) دیده می‌شود.

قرارداد [DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md](D:/winprojects/analyzer/database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md:104) که می‌گوید legacy تنها مسیر اثبات‌شده است و آداپتر هنوز پیاده نشده، با وضعیت فعلی سورس هم‌خوان نیست. با این حال، پوشش تستیِ اتصال واقعی query دیتابیس canonical تا Forecast service هنوز محدود است. ریسک‌های اصلی عبارت‌اند از ترتیب‌دهی legacy بر اساس شناسهٔ period به‌جای تاریخ، tie-break انتخاب نسخهٔ canonical با شناسهٔ داخلی، تبدیل‌نشدن واحد/مقیاس، عبور `ZERO_FALLBACK` به‌صورت مقدار عددی، و ناقص‌شدن provenance در مسیر Forecast.

## ورودی‌ها و نمودار فراخوانی

| ورودی/تابع | مسیر اجرا و شواهد |
|---|---|
| API پکیج Forecast | `src.forecast.generate_forecast` از `service.generate_forecast` صادر می‌شود: [__init__.py](D:/winprojects/analyzer/src/forecast/__init__.py:5). |
| `service.generate_forecast` | ورودی عمومی سرویس است؛ صنعت شرکت را می‌خواند، سپس با نبود `canonical_metric_bindings` مسیر legacy و با وجود آن مسیر canonical را انتخاب می‌کند: [service.py](D:/winprojects/analyzer/src/forecast/service.py:288)، [service.py](D:/winprojects/analyzer/src/forecast/service.py:328). |
| مسیر legacy | `load_financial_facts` و `load_financial_fact_periods` به‌ترتیب از خود سرویس فراخوانی می‌شوند؛ اولی نیز درون خود دومی را فراخوانی می‌کند. هر دو در نهایت به `_period_rows` می‌رسند: [service.py](D:/winprojects/analyzer/src/forecast/service.py:337)، [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:98)، [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:156). |
| مسیر canonical | سرویس `load_stage5_input` را صدا می‌زند؛ آن تابع bindingها و صنعت BANK را اعتبارسنجی می‌کند، `load_canonical_financial_facts` را فرا می‌خواند و نتیجه را به `build_stage5_input` می‌دهد: [service.py](D:/winprojects/analyzer/src/forecast/service.py:351)، [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:515). |
| ادامهٔ سرویس | هر دو مسیر دوره‌ها را به توابع مشتق‌سازی context می‌دهند، `build_financial_context` را اجرا می‌کنند و در پایان `ForecastEngine.generate_forecast` را فرا می‌خوانند: [service.py](D:/winprojects/analyzer/src/forecast/service.py:376)، [service.py](D:/winprojects/analyzer/src/forecast/service.py:413)، [engine.py](D:/winprojects/analyzer/src/forecast/engine.py:1044). |
| مرجع ورودی | `ForecastInputRef` فقط `fact_key`، شناسهٔ عددی نسخه، `available_at` و `source` دارد: [schema.py](D:/winprojects/analyzer/src/forecast/schema.py:159). |

در جست‌وجوی callerهای Python داخل مخزن، caller تولیدی دیگری برای service پیدا نشد؛ `generate_forecast` در پکیج export شده است و آزمون‌ها آن را فرا می‌خوانند. `ForecastEngine.generate_forecast` نیز مستقیماً در تعداد زیادی تست engine مصرف می‌شود. این نتیجه دربارهٔ callerهای خارج از مخزن ادعایی ندارد.

## وابستگی‌های مدل legacy

| وابستگی | نوع و شواهد | پیامد |
|---|---|---|
| `NormalizedFinancialFact` | وابستگی مستقیم ORM در legacy query؛ `_period_rows` از آن `value_irr`، `metric_id`، `period_id` و `source_report_version_id` می‌خواند: [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:58). | مسیر پیش‌فرض Forecast فقط دادهٔ legacy را می‌خواند. |
| `FinancialMetric` | legacy query به `metric_code` join می‌کند. آداپتر canonical نیز همان مدل را برای اعتبارسنجی شناسه و category=`BANK` می‌خواند: [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:68)، [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:311). مدل در [normalized.py](D:/winprojects/analyzer/src/models/normalized.py:40) تعریف شده است. | canonical و legacy در رجیستری metric کاملاً جدا نیستند. کد category و تأیید binding را می‌سنجد، اما تطبیق `metric_id` با معنای کلیدی مثل `REVENUE` را از روی نام تضمین نمی‌کند؛ نگاشت باید صریح و تأییدشده باشد. |
| `FinancialPeriod` | legacy query شناسه و `end_date` میلادی را از این مدل می‌گیرد: [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:58). مسیر canonical weighted shares نیز `forecast_period_id` را از همین مدل می‌خواند و تاریخ میلادی را به جلالی تبدیل می‌کند: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:107). مدل دارای `Date` میلادی و `is_ytd` است: [period.py](D:/winprojects/analyzer/src/models/period.py:15). | مسیر مالی canonical از `CanonicalFinancialPeriod` جلالی استفاده می‌کند، اما دورهٔ هدف Forecast و محاسبهٔ weighted shares هنوز به `FinancialPeriod` legacy وابسته‌اند. |
| `ReportVersion` | legacy query از `publication_datetime` برای PIT و شناسهٔ نسخه برای provenance استفاده می‌کند: [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:64). مدل، تاریخ انتشار، restatement و current-version را نگه می‌دارد: [report.py](D:/winprojects/analyzer/src/models/report.py:37). | legacy انتخاب را با زمان انتشار انجام می‌دهد، ولی `is_audited` و `is_restated` را در query اعمال نمی‌کند. |
| مقدار، واحد و currency | legacy query مستقیماً `value_irr` را به `float` تبدیل می‌کند: [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:139). مدل `NormalizedFinancialFact` مقدار `Numeric(30,4)` با نام `value_irr` دارد: [normalized.py](D:/winprojects/analyzer/src/models/normalized.py:118). | این‌ها فرض قراردادی legacy هستند؛ تبدیل canonical integer به IRR در مسیر canonical انجام نمی‌شود. |
| provenance | legacy refها با `source="normalized_financial_facts"` ساخته می‌شوند: [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:146). آداپتر canonical ref را با شناسهٔ `canonical_report_version_id`، زمان انتشار و `source="canonical_financial_facts"` می‌سازد: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:455). | برچسب منبع، namespace را تا حدی مشخص می‌کند، اما خود `ForecastInputRef` namespace مستقل ندارد و همهٔ جزئیات منشأ را حمل نمی‌کند. |

یک ایراد مشخص در legacy ordering: `load_financial_fact_periods` دوره‌ها را با `sorted(periods)`، یعنی با `period_id`، مرتب می‌کند و `load_financial_facts` آخرین مورد همین فهرست را برمی‌گرداند؛ مرتب‌سازی با `end_date` انجام نمی‌شود: [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:125)، [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:137)، [queries.py](D:/winprojects/analyzer/src/forecast/queries.py:170). بنابراین کد به‌تنهایی ثابت نمی‌کند که بزرگ‌ترین شناسه همیشه جدیدترین دورهٔ تقویمی است.

## سازگاری Canonical با Forecast

طبقه‌بندی‌ها در جدول زیر دربارهٔ کد فعلی‌اند، نه تأیید نگاشت تجاری:

| موضوع | شواهد و ارزیابی |
|---|---|
| شناسه و مقدار Canonical | **نیازمند نگاشت صریح.** Writer مقدار منبع را به `source_value_decimal` نگه می‌دارد و `value_integer` جداگانه می‌سازد: [canonical_admission.py](D:/winprojects/analyzer/src/ingestion/canonical_admission.py:574). مدل canonical مقدار integer، واحد، currency و scale را جدا ذخیره می‌کند: [canonical.py](D:/winprojects/analyzer/src/models/canonical.py:144). آداپتر Forecast integer را بدون تبدیل واحد به facts می‌دهد: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:449). `validate_stage5_bindings` فقط یکسان‌بودن tuple واحد/currency/scale بین bindingها را الزام می‌کند؛ تبدیل به IRR یا factor را اعمال نمی‌کند: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:219). |
| دوره‌های جلالی و میلادی | **تا حدی سازگار، با مرز نیازمند mapping.** Canonical query تاریخ‌های جلالی را به DTO می‌دهد و مرتب‌سازی Forecast canonical نیز بر مبنای tuple جلالی است: [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:301)، [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:503). اما `forecast_period_id` برای weighted shares همچنان شناسهٔ `FinancialPeriod` و تاریخ میلادی می‌خواهد. |
| `INSTANT` و `DURATION`؛ YTD و standalone | **برای زیرمجموعهٔ پیاده‌شده سازگار؛ سایر حالت‌ها پشتیبانی نمی‌شوند.** Stage 5، `TOTAL_EQUITY` را `INSTANT` و سه metric دیگر را `DURATION` می‌خواهد؛ Duration فعلی باید `YTD` باشد و برای مشتق‌سازی quarter، `ADDITIVE_YTD` صریح لازم است: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:219)، [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:247). quarterهای standalone فقط از زنجیرهٔ YTD پیوسته مشتق می‌شوند: [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:206). Durationهای مستقیم `STANDALONE` برای این bindingها پذیرفته نمی‌شوند. |
| Fiscal calendar | **نیازمند calendar و approval معتبر.** مسیر canonical ماه شروع fiscal را از `CanonicalCompanyFiscalCalendar` و approval می‌گیرد و شروع YTD را با آن تطبیق می‌دهد: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:350)، [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:384). |
| Scenario و dimensions | **برای قواعد فعلی در کد صریح است.** fact باید `ACTUAL` باشد؛ dimension باید دقیقاً با binding منطبق شود و تطبیق تقریبی انجام نمی‌شود: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:287). |
| Value state و origin | **ناسازگار با شرط fail-closed قرارداد دربارهٔ fallback.** مدل origin و state را جدا نگه می‌دارد: [canonical.py](D:/winprojects/analyzer/src/models/canonical.py:153). query فقط `value_state` را وارد DTO می‌کند و `value_origin` را منتقل نمی‌کند: [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:301). تابع مشتق‌سازی quarter صریحاً `ZERO_FALLBACK` را می‌پذیرد: [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:215). سپس نتیجه در facts عددی Forecast قرار می‌گیرد. قرارداد می‌گوید تا تعیین سیاست، fallback نباید مثل مقدار گزارش‌شده عرضه شود: [DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md](D:/winprojects/analyzer/database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md:62). |
| PIT و انتخاب نسخه | **PIT با کد پیاده شده؛ tie-break با قرارداد پیشنهادی ناسازگار است.** canonical query زمان انتشار را به cutoff محدود می‌کند: [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:273). رتبهٔ audit/restatement و سپس زمان انتشار، شمارهٔ نسخه و شناسهٔ canonical را مقایسه می‌کند: [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:318). قرارداد پیشنهاد می‌کند اگر اولویت‌های مصوب tie شدند، به‌جای انتخاب با DB ID خطا داده شود: [DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md](D:/winprojects/analyzer/database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md:38). کد فعلی عملاً با `canonical_report_version_id` tie را می‌شکند. |
| Provenance | **تا حدی source-qualified، ولی ناقص.** DTO canonical شامل شناسهٔ نسخهٔ canonical، زمان انتشار، `source_identity`، `revision_identity` و coordinate است: [canonical_queries.py](D:/winprojects/analyzer/src/forecast/canonical_queries.py:301). اما query، artifact hash، source token، مقدار اعشاری دقیق، worksheet و approval references را به DTO برنمی‌گرداند؛ ref نهایی نیز فقط key/ID/time/source دارد. |
| EPS و انتساب سود | **تصمیم تجاری حل‌نشده و مسیر canonical فعلی فاقد ورودی صریح آن است.** bindingهای Stage 5 چهار کلید دارند و `NET_PROFIT_ATTRIBUTABLE` در آن‌ها نیست: [canonical_adapter.py](D:/winprojects/analyzer/src/forecast/canonical_adapter.py:28). مسیر canonical ورود `extra_facts` را ممنوع می‌کند: [service.py](D:/winprojects/analyzer/src/forecast/service.py:351)، در حالی که سرویس بدون اعلام صریح attributable بودن سود، EPS را محاسبه نمی‌کند: [service.py](D:/winprojects/analyzer/src/forecast/service.py:257). |

## پوشش تست موجود

تست‌ها را اجرا نکردم؛ جدول زیر فقط از روی بدنه و assertionهایشان است.

| رفتار | تست و آنچه واقعاً assert می‌کند | دامنه و شکاف |
|---|---|---|
| Legacy PIT و provenance | `test_stage5_forecast.py::test_production_path_keeps_only_cutoff_eligible_runtime_provenance` مقدار future را رد و `available_at <= cutoff` را assert می‌کند: [test_stage5_forecast.py](D:/winprojects/analyzer/src/tests/test_stage5_forecast.py:1242). | مسیر legacy و fixtureمحور؛ canonical را نمی‌آزماید. |
| Canonical PIT و حفظ نسخه‌ها | `test_canonical_writer.py::test_correction_appends_a_report_version_and_pit_uses_publication_time` دو cutoff را به مقادیر قبل/بعد correction وصل می‌کند و count نسخه‌ها را بررسی می‌کند؛ `test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement` انتخاب نسخهٔ audited را بررسی می‌کند: [test_canonical_writer.py](D:/winprojects/analyzer/src/tests/test_canonical_writer.py:576). | query canonical را در fixture دیتابیسی بررسی می‌کند؛ tieهای نهایی و fail-closed نبودن tie را پوشش نمی‌دهد. |
| ترتیب دوره‌ها | تست legacy PIT ترتیب `period_id` در برابر `end_date`های نامرتب را اثبات نمی‌کند. تست‌های pure canonical ترتیب Jalali و مشتق‌سازی quarter را در DTO بررسی می‌کنند: [test_canonical_queries.py](D:/winprojects/analyzer/src/tests/test_canonical_queries.py:23). | تست adversarial برای اختلاف ترتیب ID و تاریخ در legacy query پیدا نشد؛ تست `test_canonical_queries.py` تابع SQL loader را فراخوانی نمی‌کند. |
| تبدیل YTD، دوره و provenance | `test_canonical_stage5_adapter.py::test_stage5_ytd_is_adapted_to_exact_runtime_quarters_with_lineage` مقادیر integer، پایان دوره‌ها، نسخه‌های مبدأ و source string را assert می‌کند: [test_canonical_stage5_adapter.py](D:/winprojects/analyzer/src/tests/test_canonical_stage5_adapter.py:47). | ورودی‌ها DTOهای ساختگی‌اند؛ query دیتابیس و provenance کامل را نمی‌آزماید. |
| Scenario، dimension، واحد و null | تست‌های `test_stage5_rejects_unit_mismatch_and_does_not_guess_dimension`، `test_stage5_ignores_other_report_types_and_rejects_non_actual_scenarios` و `test_stage5_keeps_latest_reported_null_period_missing_instead_of_using_older_quarter` رفتار builder را assert می‌کنند: [test_canonical_stage5_adapter.py](D:/winprojects/analyzer/src/tests/test_canonical_stage5_adapter.py:79). | فقط builder روی DTO؛ سیاست `ZERO_FALLBACK` در Stage 5 مستقیماً آزموده نشده است. |
| سرویس canonical و عدم fallback | `test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts` توابع query legacy را با `pytest.fail` جایگزین می‌کند و منبع refs را assert می‌کند: [test_canonical_stage5_adapter.py](D:/winprojects/analyzer/src/tests/test_canonical_stage5_adapter.py:198). | `load_stage5_input` و canonical shares نیز mock شده‌اند؛ اتصال query واقعی تا service ثابت نمی‌شود. تست failure هم نبود fallback به legacy را بررسی می‌کند. |
| Standalone و lineage | `test_standalone_quarters_are_exact_runtime_differences_with_both_provenances` اختلاف YTD و هر دو version ref را بررسی می‌کند: [test_canonical_queries.py](D:/winprojects/analyzer/src/tests/test_canonical_queries.py:23). | آزمون محاسبهٔ pure است؛ PIT SQL و حالت fallback را پوشش نمی‌دهد. |

## مرز پیشنهادی پیاده‌سازی آینده

مسیر canonical جداگانه همین حالا وجود دارد؛ لازم نیست مسیر legacy جابه‌جا یا بازنویسی شود. اگر تصمیم‌های مسدودکننده تصویب شدند، کوچک‌ترین تغییرات احتمالی این‌ها هستند:

| فایل | دلیل |
|---|---|
| `src/forecast/canonical_queries.py` | انتقال کامل‌تر provenance/state و fail-closed کردن tie مطابق سیاست تأییدشده؛ افزودن تست query برای PIT، tie و ترتیب. |
| `src/forecast/canonical_adapter.py` | اعمال نگاشت واحد/مقیاس تأییدشده، سیاست `ZERO_FALLBACK`، نگاشت دوره و ساخت refs با هویت namespace‌دار. |
| `src/forecast/service.py` | provenance مشتق‌شده اکنون از `FACT_SOURCE` ثابت legacy ساخته می‌شود؛ در حالت canonical، `_stage1_derived_context` refهایی با `derived_from_normalized_financial_facts` می‌سازد: [service.py](D:/winprojects/analyzer/src/forecast/service.py:134). تست canonical فعلی همین برچسب را assert می‌کند: [test_canonical_stage5_adapter.py](D:/winprojects/analyzer/src/tests/test_canonical_stage5_adapter.py:257). |
| `src/forecast/schema.py` | اگر لازم شد source namespace یا provenance بیشتری حمل شود، فیلدهای اختیاری را در انتهای `ForecastInputRef` اضافه کنید تا استفادهٔ positional فعلی نشکند. |
| `src/tests/test_canonical_stage5_adapter.py`، `src/tests/test_canonical_queries.py`، `src/tests/test_stage5_forecast.py` | افزودن تست‌های tie، provenance کامل، zero-fallback، شکست انتخاب واحد و ترتیب adversarial legacy. |
| `src/tests/test_canonical_forecast_read_adapter.py` (فایل جدید، در صورت نیاز) | تست اتصال query canonical، آداپتر و service با fixture مصنوعی؛ تست فعلی service لایهٔ query را mock می‌کند. |

برای سازگاری عقب‌رو، امضای `generate_forecast` و رفتار پیش‌فرض آن بدون binding canonical باید حفظ شود. امضاهای خروجی legacy `load_financial_facts` و `load_financial_fact_periods` نیز نباید با افزودن مسیر canonical تغییر کنند. مسیر canonical باید opt-in بماند تا زمانی که تصمیم‌ها و آزمون‌های مستقل آماده شوند.

## تصمیم‌های حل‌نشدهٔ BANK

پیش از عرضهٔ مقادیر canonical در Forecast، هنوز این موارد نیاز به تأیید مالک دارند؛ من هیچ‌کدام را حدس نمی‌زنم:

1. نگاشت قطعی شناسه‌های canonical به metricهای `REVENUE`، `OPERATING_PROFIT`، `NET_PROFIT` و `TOTAL_EQUITY`.
2. تبدیل هر ترکیب `(source_unit, source_currency, source_scale)` به IRR و factor دقیق آن.
3. dimension selection برای هر metric؛ کد فعلی فقط تطبیق دقیق انتخاب caller را انجام می‌دهد.
4. پذیرش یا رد `ZERO_FALLBACK` در محاسبات Forecast.
5. سیاست tie نهایی نسخه‌ها؛ قرارداد فعلی fail-closed را پیشنهاد می‌کند، ولی query فعلی شناسهٔ DB را tie-break قرار می‌دهد.
6. رابطهٔ `forecast_period_id` legacy با دورهٔ canonical برای هدف Forecast و weighted shares.
7. معنای `NET_PROFIT` در محاسبهٔ EPS: آیا قابل انتساب به سهامداران عادی است یا metric مجزایی لازم است؟
8. تصویب اینکه فقط `PERIODIC_FINANCIAL` با YTDهای ۳/۶/۹/۱۲ماهه و قرارداد additive مورد انتظار Forecast است.

## ترتیب پیشنهادی

ابتدا موارد BANK بالا—به‌ویژه واحد/مقیاس، metric، dimensions، zero-fallback و EPS—تصویب شوند. سپس رفتار انتخاب نسخه و شناسهٔ provenance با قرارداد تعیین تکلیف شود. بعد تغییرات محدود query/adapter/service/schema پیاده و تست‌های query-to-Forecast با دادهٔ مصنوعی نوشته شوند؛ مسیر legacy باید در همان مرحله با تست‌های موجود و تست ترتیب دوره حفظ شود. تا آن زمان، وجود کد canonical را نباید معادل تأیید نگاشت‌های تولیدی یا سازگاری کامل دانست.

**محدودیت ممیزی:** هیچ فایلی تغییر نکرد؛ هیچ تست، اسکریپت برنامه، migration یا عملیات دیتابیسی اجرا نشد؛ هیچ فایل دیتابیسی بررسی یا باز نشد و هیچ عملیات Git انجام نشد.


======================================================================


# report of Task 020 — Read-only Forecast Consumer Compatibility Audit

## گزارش حسابرسی فقط‌خواندنی — Task 020

محدوده بررسی: فایل‌های تحویلی Task 020 (۹ فایل پایتون + قرارداد `DB_TEST_003`) و درخت‌های موجود پروژه (`p3`, `p4`, `p5`) برای یافستن مصرف‌کننده‌ها.

---

### ۱. فهرست مصرف‌کننده‌ها

جست‌وجوی نام‌های هدف (`load_financial_facts`, `load_financial_fact_periods`, `_period_rows`, `ForecastInputRef`, `filter_pit_inputs`) در کل درخت‌های موجود، **هیچ مصرف‌کننده‌ای بیرون از خودِ `src/forecast/` پیدا نکرد**.

| مسیر | موجودیت | نقش |
|---|---|---|
| `src/forecast/queries.py` | `load_industry_code`, `_period_rows`, `_latest_per_metric`, `load_financial_fact_periods`, `load_financial_facts`, `load_share_history` | تولیدکنندهٔ داده |
| `src/forecast/schema.py` | `ForecastInputRef`, `filter_pit_inputs`, `normalize_datetime`, `CompanyForecastResult.to_record/records` | مصرف‌کنندهٔ `ForecastInputRef` (تنها مصرف‌کنندهٔ واقعی) |
| `p3/src/migrations/runner.py:27` | `ForecastInputRefModel` (از `src.models.forecast`) | فقط import برای migration 7/8؛ جدول‌های `forecast_input_refs`/`forecast_versions` در migration 8 حذف می‌شوند — هیچ ارتباطی با `schema.ForecastInputRef` ندارد |
| `p3/src/tests/test_canonical_writer.py:19–20` | `from src.forecast.canonical_queries import load_canonical_financial_facts` و `from src.forecast.canonical_adapter import CanonicalMetricBinding, CanonicalReadError, load_stage5_input` | **این ماژول‌ها در هیچ‌یک از درخت‌های p3/p4/p5 وجود ندارند** (`find` نتیجه‌ای نداد). یعنی تست‌ها به API آیندهٔ adapter ارجاع می‌دهند، نه به کد موجود. |

نتیجهٔ صریح: **هیچ فراخوانندهٔ واقعی `load_financial_facts` / `load_financial_fact_periods` / `_period_rows` در سورس عرضه‌شده وجود ندارد.** تنها شاهدِ مصرف، `CompanyForecastResult.to_record()` در `schema.py` است که `input_refs` را در `ForecastRecord` جای می‌دهد و `filter_pit_inputs` که آن‌ها را بر اساس cutoff جدا می‌کند. هر ادعای دیگری دربارهٔ رفتار مصرف‌کننده استنتاج است، نه شاهد.

---

### ۲. فرض‌های `period_id` و تاریخ

- `_period_rows` فقط `FinancialPeriod.period_id` و `FinancialPeriod.end_date` را انتخاب می‌کند؛ **`start_date`, `period_type`, `fiscal_year`, `months_length`, `is_ytd` انتخاب نمی‌شوند**. پس مصرف‌کننده هیچ راهی برای تشخیص `INSTANT` از `DURATION` یا `YTD` از `STANDALONE` ندارد — دقیقاً همان چیزی که قرارداد §4.4 الزام می‌کند حفظ شود.
- `load_financial_fact_periods` ترتیب را با `sorted(periods)` روی **کلید عددی `period_id`** می‌سازد، نه `end_date`. این یک فرض ضمنی است: «`period_id` صعودی = ترتیب زمانی». قرارداد §5 صریحاً می‌گوید latest باید «latest eligible reporting period» باشد نه «most recently inserted row». با PK خودافزا این دو معمولاً یکی‌اند ولی **تضمین‌شده نیست** (درج گذشته‌نگر، بازپخش، یا import دسته‌ای آن را می‌شکند).
- `load_financial_facts` = `periods[-1]` → فقط آخرین دوره. `load_financial_fact_periods` → همهٔ دوره‌ها. هر دو مصرف‌کننده هم‌زمان لازم‌اند (equity آغازین و revenue دورهٔ قبل از `load_financial_fact_periods`، وضعیت جاری از `load_financial_facts`). adapter آینده باید **هر دو** را پوشش دهد.
- تاریخ‌ها گریگوری‌اند (`Date` در `models/period.py`). canonical تاریخ جلالی دارد (`start_year/month/day`, `end_year/month/day` در `models/canonical.py`) و تبدیل فقط از طریق `src/core/jalali.py` مجاز است؛ ولی آن ماژول **تابع تبدیل جلالی→گریگوری ندارد** — فقط اعتبارسنجی (`validate_jalali_date`), ordinal (`jalali_day_number`), فاصلهٔ روز (`jalali_days_between`) و cutoff→جلالی (`jalali_date_at_utc_cutoff`). یعنی «reusable conversion code» که قرارداد §4.4 به آن تکیه می‌کند **ناقص است**: تبدیل معکوس باید یا اضافه شود یا از `jdatetime.date(...).togregorian()` استفاده شود (که در ماژول مشترک وجود ندارد).

---

### ۳. فرض‌های Provenance و PIT

- `FACT_SOURCE = "normalized_financial_facts"` (رشتهٔ ثابت در `queries.py:27`) در هر `ForecastInputRef.source` قرار می‌گیرد. هیچ namespace دومی وجود ندارد؛ قرارداد §5 می‌خواهد منبع canonical با namespace صریح قابل تفکیک باشد.
- `ForecastInputRef.report_version_id: Optional[int]` — یک int خالی بدون منبع. قرارداد §3.4/§5 صریحاً «هرگز ID نسخهٔ canonical را به‌عنوان `report_version_id` جا نزن» را ممنوع می‌کند. شکل فعلی **قابل گسترش سازگار است** (فیلدهای جدید با default)، ولی بدون افزودن فیلد source-qualified نمی‌تواند الزام را برآورده کند.
- `available_at` = `ReportVersion.publication_datetime` بدون timezone از DB؛ `normalize_datetime` آن را UTC فرض می‌کند. `CanonicalReportVersion.publication_datetime` هم naive UTC است (`_utc_now_naive`) — سازگار.
- **`filter_pit_inputs` fail-open است**: `if ref.available_at is None ... available.append(ref)`. همچنین `available_at_or(fallback)` در صورت `None` مقدار جایگزین برمی‌گرداند. این با اصل fail-closed قرارداد §3.5 در تضاد است.
- `_latest_per_metric` فقط بر اساس `publication_datetime` بیشتر انتخاب می‌کند؛ **هیچ اولویت audited/restated ندارد**. قرارداد §4.2 ترتیب «audited > unaudited، سپس restated > initial، سپس جدیدترین انتشار، سپس fail-closed در تساوی» را الزامی می‌کند. مدل legacy (`ReportVersion.is_current_version`, `is_restated`, `supersedes_version_id` در `models/report.py`) فیلد `is_audited` **ندارد**؛ canonical دارد. پس این اولویت روی مسیر legacy قابل پیاده‌سازی کامل نیست — یک شکاف واقعی.
- `_period_rows` روی `NormalizedFinancialFact.company_id` فیلتر می‌کند ولی `FinancialPeriod.company_id` را join/بررسی نمی‌کند؛ ناسازگاری شرکت بین دو جدول تشخیص داده نمی‌شود.
- `load_industry_code` در نبود ردیف `None` برمی‌گرداند (fail-open) — قرارداد §4.1 دامنهٔ BANK را الزامی می‌داند.

---

### ۴. پوشش تست موجود

هیچ تستی برای `load_financial_facts` / `load_financial_fact_periods` / `_period_rows` / `filter_pit_inputs` / `ForecastInputRef` **وجود ندارد**. `src/forecast/` در p3/p4/p5 اصلاً نیست.

تنها تست‌های مرتبط (همه در `p3/src/tests/test_canonical_writer.py`، هیچ‌کدام قابل اجرا نیستند چون ماژول‌های import‌شده وجود ندارند):

| تست | خط | چه چیزی را محافظت می‌کند |
|---|---|---|
| `test_correction_appends_a_report_version_and_pit_uses_publication_time` | 576 | cutoff قبل/بعد از نسخهٔ اصلاحی مقدار درست می‌دهد |
| `test_pit_quality_order_prefers_audited_initial_over_later_unaudited_restatement` | 592 | اولویت audited بر restatedِ بعدی |
| `test_canonical_read_query_supports_explicit_report_type_filter` | 611 | فیلتر `report_type_id` |
| `test_stage5_loader_requires_approved_company_calendar_and_metric_bindings` | 627 | calendar اجباری + binding متریک + `APPROVAL_REVOKED` |
| `test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` | 210 | زنجیرهٔ کامل تا `load_canonical_financial_facts` (مقادیر، `start_jalali`, `duration_basis`, provenance) |
| `test_writer_persists_jalali_ytd_integer_fact_and_exact_provenance` | 458 | مقدار int + provenance دقیق |
| `test_writer_persists_only_approved_blank_zero_fallback_as_fallback` | 538 | تفکیک `ZERO_FALLBACK` از صفر واقعی |

این تست‌ها **قرارداد adapter آینده** را توصیف می‌کنند (نام‌های `load_canonical_financial_facts`, `CanonicalMetricBinding(input_key, metric_id, temporal_type, duration_basis, duration_aggregation, source_unit, source_currency, source_scale)`, `CanonicalReadError`), ولی خودِ adapter موجود نیست. این مهم‌ترین یافتهٔ Task 020 است: **قرارداد در تست‌ها جلوتر از کد است.**

---

### ۵. شکاف‌ها و اصلاحات لازم در قرارداد

1. **مفقود در قرارداد:** الزام به اینکه adapter باید *هر دو* شکل خروجی را بدهد — dict آخرین دوره + لیست کامل دوره‌ها. قرارداد §5 فقط «one result per requested metric and eligible period» را می‌گوید و تفکیک دو تابع موجود را نام نمی‌برد.
2. **مفقود:** الزام صریح به اینکه `period_id` بازگشتی **نباید** PK جدول legacy باشد؛ چون مصرف‌کننده‌ها (در صورت وجود) ممکن است آن را به‌عنوان FK به `financial_periods` استفاده کنند. قرارداد فقط دربارهٔ `report_version_id` هشدار می‌دهد.
3. **ناسازگار:** §4.3 «No binary-float conversion may occur» در حالی که مسیر legacy موجود `float(value)` روی `Numeric(30,4)` انجام می‌دهد (`queries.py:145`). اگر adapter بخواهد Decimal بدهد، امضای بازگشتی `Dict[str, float]` می‌شکند. قرارداد این تناقض را حل نکرده است.
4. **غیرقابل پیاده‌سازی با مدل فعلی:** اولویت audited (§4.2) روی `ReportVersion` legacy ممکن نیست چون `is_audited` ندارد. فقط canonical دارد.
5. **غیرقابل پیاده‌سازی:** حفظ `INSTANT`/`DURATION` و `YTD`/`STANDALONE` (§4.4) با شکل فعلی خروجی ممکن نیست چون `_period_rows` این ستون‌ها را انتخاب نمی‌کند و `ForecastInputRef` فیلدی برای آن ندارد.
6. **fail-open در برابر fail-closed:** `filter_pit_inputs` و `load_industry_code` و `available_at_or` همه در حالت نبودِ داده «عبور» می‌دهند. قرارداد §3.5 خلافش را می‌خواهد. این تناقض باید قبل از پیاده‌سازی حل شود، وگرنه adapter مجبور است رفتار موجود را بشکند.
7. **تبدیل جلالی→گریگوری** به‌عنوان «موجود» فرض شده (§2 آخرین بولت) ولی `src/core/jalali.py` فقط جهت گریگوری→جلالی را دارد.
8. **مقیاس/واحد:** `CanonicalFinancialFact.source_unit/source_currency/source_scale` رشته‌اند و در تست‌ها مقادیر `"unit-rial"`, `"currency-irr"`, `"scale-unit"` دارند (نام‌گذاری نمونه‌ای، نه تأییدشده). قرارداد §6.2 جدول تبدیل تأییدشده را gate می‌داند — درست است، و هیچ نگاشت معتبری در سورس نیست.

---

### ۶. فایل‌هایی که در پیاده‌سازی آینده باید تغییر کنند

| فایل | تغییر |
|---|---|
| `src/forecast/canonical_queries.py` | **جدید** — `load_canonical_financial_facts` |
| `src/forecast/canonical_adapter.py` | **جدید** — `CanonicalMetricBinding`, `CanonicalReadError`, `load_stage5_input` |
| `src/forecast/schema.py` | افزودن namespace منبع به `ForecastInputRef` (فیلد جدید با default، بدون شکستن سازنده‌های موجود)؛ احتمالاً فیلد temporal |
| `src/core/jalali.py` | افزودن تبدیل جلالی→گریگوری |
| `src/forecast/queries.py` | **دست‌نخورده** (قرارداد §3.1) — مگر برای fail-closed کردن `filter_pit_inputs` که در `schema.py` است |
| `src/tests/test_canonical_writer.py` | بدون تغییر (تست‌ها از قبل API آینده را فرض کرده‌اند) |
| `database/reports/DB_TEST_003_...md` | اصلاح بندهای ۳، ۵، ۶ بالا |

---

### ۷. ترتیب پیشنهادی پیاده‌سازی

1. تصمیم مالک دربارهٔ شکل `ForecastInputRef` (namespace منبع + temporal) — بدون این، هر کد نوشته‌شده دوباره بازنویسی می‌شود.
2. افزودن تبدیل جلالی→گریگوری به `src/core/jalali.py` + تست.
3. `canonical_queries.py` (فقط انتخاب و PIT، بدون نگاشت واحد).
4. `canonical_adapter.py` با نگاشت‌های تزریقی (بدون مقدار hard-coded).
5. تست‌های PIT/اولویت/تساوی.
6. فقط بعد از gateهای §6: اتصال به مسیر تولید.

---

### ۸. بلاکرهای صریح (نیازمند تصمیم مالک یا نگاشت تأییدشده)

1. allowlist متریک BANK برای Forecast — وجود ندارد.
2. جدول تبدیل `(source_unit, source_currency, source_scale) → IRR` — وجود ندارد.
3. سیاست انتخاب dimension برای هر متریک — وجود ندارد.
4. تصمیم دربارهٔ مشارکت `ZERO_FALLBACK` در ورودی Forecast.
5. تصمیم دربارهٔ `float` در برابر `Decimal` در مرز `ForecastInputRef`/خروجی query.
6. تصمیم دربارهٔ اینکه `period_id` canonical چه چیزی باشد و آیا مصرف‌کننده‌ها آن را FK می‌گیرند.
7. نبود `src/models/entity.py`, `share_action.py`, `audit.py`, `core/database.py` در بستهٔ Task 020 — audit بدون آن‌ها نمی‌تواند import یا اجرا شود (و طبق دستور اجرا هم نشد).

**وضعیت:** Task 020 / DB-TEST-003 همچنان **PARTIAL** است. هیچ فایلی تغییر نکرد و هیچ تستی اجرا نشد.