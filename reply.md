## A. نتیجه

- **G1 — تبدیل واحد/ارز/مقیاس به IRR: نیازمند تصمیم مالک.** کد سه‌تایی منبع را اعتبارسنجی و با داده تطبیق می‌دهد، اما هیچ ضریب تبدیلی به مقدار اعمال نمی‌کند. برای داده‌های مالی BANK، سیاست تبدیل مصوبی در شواهد متنی مخزن پیدا نشد.
- **G2 — نگاشت Metric به کلید Stage 5: نیازمند تصمیم مالک.** مسیر Canonical و اعتبارسنجی Metric فعال و تأییدشده وجود دارد، اما تأیید `metric_id` هویت آن را تأیید می‌کند؛ ارتباط همان Metric با کلیدهایی مثل `REVENUE` را تأیید نمی‌کند.

بنابراین هیچ‌کدام از G1 و G2 بسته نیستند.

## B. شواهد

### G1 — واحد، ارز، مقیاس و تبدیل

| زمینه/Metric | `source_unit` | `source_currency` | `source_scale` | مقصد | ضریب دقیق | شاهد، نوع مدرک و وضعیت |
|---|---|---|---|---|---:|---|
| Fixtureهای Canonical | `unit-rial` | `currency-irr` | `scale-unit` | IRR | **نامعلوم** | در `src/tests/test_canonical_stage5_adapter.py` و `src/tests/test_canonical_writer.py` به‌عنوان مقادیر آزمایشی دیده می‌شود. مدرک آزمایشی است، نه قرارداد دامنه یا تأیید تبدیل. |
| مبالغ صورت مالی با یادداشت «میلیون ریال» در نمونه Saderat | ریال، طبق یادداشت منبع | IRR، طبق یادداشت منبع | میلیون | IRR | **۱٬۰۰۰٬۰۰۰** از نظر ریاضی | `database/reports/saderat_seasonal_report_2.md`، از جمله یادداشت واحد A9 و جدول‌های مشخص گزارش. مدرک مشاهدهٔ یک گزارش/فایل مشخص است؛ دامنه‌اش به همان منبع محدود است و قاعدهٔ عمومی یا تأیید مالک برای همهٔ BANKها نیست. |
| Parsian T01، مبالغ جدول | معلوم نیست | معلوم نیست | «میلیون» در یادداشت | IRR | **نامعلوم** | `database/reports/DB_DES_016_PARSIAN_T01_INCOME_STATEMENT_MAPPING_PROOF.md`، §واحدها: یادداشت مقیاس ارز را مشخص نمی‌کند. سند، طرح/مدرک محدود است و خودش تأیید تولیدی نیست. |
| Parsian T01، ردیف EPS | «ریال/سهم» در برچسب ردیف | ریال در برچسب | مقیاس میلیون را نباید به آن تعمیم داد | قرارداد per-share | برای تبدیل عمومی به IRR قابل تعیین نیست | همان سند، ردیف A41. مقدار per-share است؛ نباید ضریب عمومی مبالغ جدول را به آن اعمال کرد. |
| Parsian T03، جمع دارایی‌ها | حل‌نشده | حل‌نشده | بین اسناد، شواهد کامل و یکسانی ندارد | IRR | **نامعلوم** | `database/reports/DB_DES_009_CANONICAL_FINANCIAL_FACT_PHYSICAL_MODEL.md`، §30.2، واحد را «میلیون» ولی ارز را نامشخص ثبت می‌کند؛ `DB_DES_015_PARSIAN_T03_TOTAL_ASSETS_MAPPING_PROOF.md` می‌گوید از شواهد موجود نمی‌توان واحد/مقیاس را قطعی کرد. هر دو سند طراحی/اثبات محدود هستند، نه تصمیم مالک. |
| Toman به Rial در نرخ ارز FREE_MARKET | تومان | USD | واحد | Rial/USD | **۱۰**، فقط در قرارداد FX | `database/reports/DB_STD_005_AND_DB_AUD_001_MARKET_FX_EVIDENCE_REVIEW.md`، §11 و ردیف S07. این تصمیم فقط برای نرخ ارز است و مجوز استفاده در صورت‌های مالی BANK نیست. |
| واحد یا مقیاس خالی/نامعلوم | نامعلوم | هر | هر | IRR | ندارد | باید رد شود؛ مقدار عددی به‌تنهایی واحد یا مقیاس را ثابت نمی‌کند. |

در مسیر نوشتن، `src/ingestion/canonical_writer.py::_validate_fact` مقدار `Decimal` را مستقیماً با `ROUND_HALF_UP` گرد می‌کند و بررسی می‌کند با `value_integer` برابر باشد؛ پیش از گردکردن، ضربی در ضریب تبدیل ندارد. `src/models/canonical.py` مقدار منبع را در `CanonicalFactProvenance.source_decimal_text` ثبت می‌کند و writer آن را از `format(source_value_decimal, "f")` می‌سازد. پس متن عددی Decimal و توکن منبع حفظ می‌شوند، اما این به معنی ثبت ضریب یا مجوز تبدیل نیست.

اگر مالک یک تبدیل را تأیید کند، ترتیب فنی پیشنهادی در `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md` چنین است: **ضرب Decimal در ضریب → یک‌بار `ROUND_HALF_UP` → بررسی محدودهٔ int64**. این ترتیب هنوز مجوز اعمال تبدیل نیست.

### G2 — اتصال Metric به Stage 5

| Stage 5 key | کد Metric نامزد | معنای مالی نامزد | قرارداد زمانی | ابعاد و دامنه گزارش | شاهد، نوع مدرک و وضعیت |
|---|---|---|---|---|---|
| `REVENUE` | `REVENUE` | «درآمد عملیاتی / فروش» در واژگان seed | کد فعلی `DURATION` و `YTD` می‌خواهد؛ `ADDITIVE_YTD` را برای اشتقاق runtime به‌کار می‌برد | Adapter فقط `PERIODIC_FINANCIAL` می‌خواند؛ binding ابعاد را از فراخواننده می‌گیرد | `src/scripts/seed_data.py` ردیف 19 نام و کد را دارد. `DB_DES_010` §9 آن را پیشنهاد اولیه می‌داند، نه مجوز ساخت نگاشت. شمول اقلام و نگاشت BANK تأیید نشده است. |
| `OPERATING_PROFIT` | `OPERATING_PROFIT` | «سود (زیان) عملیاتی» در واژگان seed | مانند بالا: `DURATION`, `YTD`, `ADDITIVE_YTD` در مسیر فعلی | مانند بالا | `src/scripts/seed_data.py` ردیف 20 و `DB_DES_010` §9. تعریف دقیق اقلام و تأیید نگاشت BANK موجود نیست. |
| `NET_PROFIT` | `NET_PROFIT` | «سود (زیان) خالص» در واژگان seed | مانند بالا | مانند بالا | `src/scripts/seed_data.py` ردیف 21 و `DB_DES_010` §9. انتساب سود، اجزای تداوم/توقف و نسبت آن با EPS باید روشن شود؛ DB-DES-010 صریحاً نمی‌گذارد `NET_PROFIT` را خودکار سود منتسب به سهام‌داران عادی فرض کنیم. |
| `TOTAL_EQUITY` | `TOTAL_EQUITY` | «جمع حقوق مالکانه» در واژگان seed | کد فعلی `INSTANT` می‌خواهد | `PERIODIC_FINANCIAL`؛ سیاست ابعاد/تلفیق هنوز نیازمند قاعدهٔ مصوب است | `src/scripts/seed_data.py` ردیف 25 و `DB_DES_010` §9. معنای دقیق دامنهٔ تلفیق و binding تولیدی BANK تأیید نشده است. |

کدهای بالا در seed وجود دارند، اما دسته‌بندی seed برای این موارد `INCOME_STATEMENT` یا `BALANCE_SHEET` است، نه `BANK`. Adapter جاری `FinancialMetric.category == "BANK"` را الزام می‌کند. همچنین شناسه‌های Metric از seed به‌تنهایی به دست نمی‌آیند و هیچ شناسهٔ تولیدی از پایگاه عملیاتی بررسی نشده است.

`DB_DES_010` §9 این کدها، temporal type و ابعاد خالی را **پیشنهاد اولیه** می‌خواند و تصریح می‌کند که این پیشنهاد مجوز ساخت نگاشت نیست. همان سند §13 temporal comparability و dimension selection را پیشنهادی ثبت می‌کند. پیاده‌سازی فعلی برای سه کلید اول فقط `YTD` را قبول می‌کند و `ADDITIVE_YTD` را الزام می‌کند؛ کد و تست، به‌تنهایی تصمیم مالک برای تعریف حسابداری این چهار Metric نیستند.

## C. تصمیم‌های مصوب در برابر پیشنهادها

شواهد متنی فعلی، تصمیم مالک برای **ضریب تبدیل صورت مالی BANK** یا برای **نگاشت تولیدی هر چهار Stage 5 key** نشان نمی‌دهند.

تصمیم مجاور و محدود که در `DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`، بخش «As-built reconciliation — Task 021» ثبت شده، اجازهٔ اشتقاق runtime-only از زنجیره‌های سازگار YTD را می‌دهد: فقط برای `PERIODIC_FINANCIAL`، دوره‌های پشتیبانی‌شده و جمع‌پذیری اعلام‌شده؛ مقدار مشتق‌شده ذخیره نمی‌شود. این رفتار زمانی، نگاشت معنایی Metric را تأیید نمی‌کند.

ضریب ×۱۰ برای Toman فقط در قرارداد FX ثبت شده و به BANK تعمیم‌پذیر نیست. Fixtureهای `BANK_REV`, `BANK_OP`, `BANK_NET`, `BANK_EQ` نیز صرفاً تست هستند؛ از آنها مجوز Metric یا شناسهٔ تولیدی نتیجه نمی‌شود.

## D. کوچک‌ترین برگهٔ تصمیم مالک

برای پیشبرد کار، تصمیم‌ها باید به این موارد محدود شوند:

1. **G1:** برای هر منبع یا خانوادهٔ قالبی که قرار است پذیرفته شود، واحد، ارز و مقیاس صریح؛ مقصد؛ ضریب دقیق؛ و دامنهٔ مجاز آن را تعیین کنید. مشخص کنید مقادیر مبهم/ناسازگار رد شوند و تبدیل با Decimal و ترتیب بالا انجام شود. این تصمیم باید روشن کند قاعده برای کدام شرکت، نوع گزارش و Metric معتبر است.
2. **G2:** برای هر یک از چهار کلید، کد پایدار Metric، تعریف حسابداری و اقلام داخل/خارج، نوع `FLOW/STOCK` و `DURATION/INSTANT`، مبنای `YTD/STANDALONE` و سیاست اشتقاق، ابعاد و دامنهٔ تلفیق، نوع گزارش مجاز، و دامنهٔ approval را تعیین کنید. مشخص کنید نگاشت در کل BANK یکسان است یا شرکت/قالب/گزارش خاص می‌خواهد.

## E. برنامهٔ پیاده‌سازی ایمن

**اکنون، بدون فرض دامنه‌ای:** کدهای جاری را نباید با ضریب یا association حدسی توسعه داد. تغییر فنی‌ای که G1 یا G2 را ببندد بدون تصمیم‌های بالا ممکن نیست. مسیر Canonical فعلاً اختیاری است و در صورت خطای binding به Legacy برنمی‌گردد؛ این جداسازی در `src/forecast/service.py::generate_forecast` اعمال شده است.

**پس از تصمیم مالک:** برای G1 باید تبدیل دقیق در مرز نوشتن Canonical وصل شود، اعتبارسنجی دامنهٔ تبدیل انجام گیرد، مقدار گرد‌شده در int64 بررسی شود و provenance ضریب/approval قابل ردیابی بماند. برای G2 باید binding تأییدشدهٔ Stage 5 به‌طور مستقل از binding هویت Metric بررسی شود و ابعاد، temporal policy و report scope نیز در همان تصمیم اعمال شوند.

**آزمون‌های لازم پس از پیاده‌سازی، اجرا نشده‌اند:** ماتریس مثبت و منفی تبدیل‌های تأییدشده؛ rounding مثبت/منفی و overflow؛ حفظ Decimal و provenance؛ رد tuple یا دامنهٔ approval ناسازگار؛ رد اتصال key به Metric اشتباه حتی وقتی Metric فعال و BANK است؛ و پوشش temporal basis، ابعاد، نوع گزارش، missing/null و مسیر Legacy بدون تغییر.

## F. فایل‌های پیاده‌سازی آینده

فایل‌های اصلی محتمل بر اساس مرزهای فعلی کد:

- G1: `src/ingestion/canonical_admission.py`، `src/ingestion/canonical_writer.py` و احتمالاً `src/models/canonical.py` برای provenance تبدیل؛ `src/forecast/canonical_adapter.py` برای اطمینان از قرارداد واحد مقصد هنگام خواندن.
- G2: `src/forecast/canonical_adapter.py` برای اتصال تأییدشدهٔ Stage 5 key به Metric؛ `src/ingestion/approval_catalog.py` اگر روش resolution تأیید نیازمند تغییر باشد؛ `src/models/canonical.py` فقط اگر تصمیم مالک به ذخیرهٔ binding مستقل در schema نیاز داشته باشد. اگر نگاشت در caller یا تنظیمات تولید تعریف شود، `src/forecast/service.py` نیز ممکن است لازم شود.
- آزمون‌ها: `src/tests/test_canonical_writer.py`، `src/tests/test_canonical_ingestion_admission.py`، `src/tests/test_canonical_stage5_adapter.py` و در صورت تغییر قرارداد query، `src/tests/test_canonical_queries.py`.

در `src/forecast/canonical_adapter.py`، `validate_stage5_bindings` فقط کامل‌بودن چهار کلید، یکتایی شناسه‌ها، شکل temporal و یکسانی tupleها را بررسی می‌کند؛ `matching_canonical_facts` همان tuple را با fact تطبیق می‌دهد؛ و `build_stage5_input` مقدار `value_integer` را با کلید caller می‌چیند. `validate_active_bank_metric_bindings` وجود Metric از دستهٔ BANK و یک binding هویت فعال با approval صنعت BANK را بررسی می‌کند، اما رابطهٔ معنایی `input_key → metric_code` را نمی‌سنجد.

در نتیجه، اگر caller یک Metric معتبر و هم‌نوع زمانی را زیر Stage 5 key اشتباه بدهد، کد می‌تواند عدد را با همان کلید اشتباه به Forecast تحویل دهد. همچنین اگر مقادیر منبع در مقیاس میلیون باشند، تطبیق tuple جلوی خطای مقیاس را نمی‌گیرد؛ چون تبدیل انجام نمی‌شود.

هیچ فایلی را تغییر ندادم و تست، اسکریپت، Git یا پایگاه داده اجرا/بازرسی نشد؛ این مطابق محدودیت‌های `PROMPT.md` بود. در جست‌وجوی متنی مخزن، سه مسیر `Temp/pytest-prompt*` به‌علت دسترسی فایل‌سیستم قابل خواندن نبودند؛ بنابراین نتیجه دربارهٔ آن دایرکتوری‌ها ادعایی ندارد.