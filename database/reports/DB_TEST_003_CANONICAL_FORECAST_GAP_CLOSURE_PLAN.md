# وضعیت اصلاح‌شده بر مبنای کد جاری و تست مالک — 2026-12-06

> **این بخش بر یافته‌های متناقض و مبتنی بر snapshot قدیمی در متن تاریخی پایین‌تر اولویت دارد.** معیار وضعیت، فایل‌های جاری شاخهٔ `master` و شواهد تستی است که مالک گزارش می‌کند؛ قدیمی‌بودن گزارش نباید مانع پیشرفت کار شود.

## وضعیت As-built فعلی

لایهٔ Canonical → Forecast در کد production وجود دارد و opt-in است:
- `src/forecast/service.py::generate_forecast` در نبود bindingهای Canonical مسیر Legacy را حفظ می‌کند و با bindingهای صریح به مسیر Canonical dispatch می‌کند.
- `src/forecast/canonical_adapter.py::load_stage5_input` و `CanonicalMetricBinding` ورودی Stage 5 را از facts کانونیکال می‌سازند.
- `src/forecast/canonical_queries.py` کوئری‌های واقعی خواندن Canonical، فیلتر PIT و رتبه‌بندی نسخه‌ها را پیاده می‌کند.
- مسیر Canonical به‌طور پیش‌فرض به Legacy financial facts fallback نمی‌کند.
- Task 023 اصلاحات tie-break نسخه، حفظ `value_state/value_origin`، رد `ZERO_FALLBACK` و provenance مشتق‌شدهٔ Canonical را پیاده کرده است.
- Task 026 تست یکپارچهٔ DB موقت → کوئری Canonical → adapter → `generate_forecast` را افزوده است؛ فقط مرز نهایی `ForecastEngine.generate_forecast` stub شده است.
- Task 027 وابستگی بازهٔ weighted shares در حالت Canonical به `FinancialPeriod` را حذف کرده است. این مسیر اکنون تاریخ شروع و پایان Jalali صریح می‌گیرد؛ تاریخ مفقود/نامعتبر یا بازهٔ وارونه fail-closed می‌شود. شاخهٔ Legacy و رفتار پیش‌فرض آن حفظ شده‌اند.

## شواهد و نتیجهٔ تست مالک

مالک اجرای مجموعهٔ زیر را گزارش کرده است:

```
pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_share_history.py src/tests/test_stage5_forecast.py
366 passed in 13.40s
```

این نتیجه شواهد قبولی همین چهار ماژول در اجرای مالک است؛ نه ادعای قبولی کل test suite یا پذیرش عملیاتی برنامه. Agent و ChatGPT تستی اجرا نکرده‌اند.

## وضعیت واقعی موانع

| مورد | وضعیت جاری | تصمیم |
|---|---|---|
| G1 — تبدیل source unit/currency/scale به IRR | **کد و تست مالک بسته؛ Migration/DB نصب‌شده معوق** | سیاست نسخه‌دار میلیون‌ریال، تبدیل Decimal، marker value_conversion_policy، fail-closed Query/Adapter و تست owner-run 419/420 پاس وجود دارد. Migration 16 clean / 17 historical-v9 در source تعریف شده اما روی DB نصب‌شده اجرا نشده؛ factهای قدیمی marker نمی‌گیرند. |
| G2 — اتصال هویت Metric به Stage 5 key | **باز؛ Guard fail-closed پیاده و تست‌شده** | قرارداد تخصصی BANK Stage5 و mapping/approval معنایی برای NII/NIM/loan/deposit/NPL/attributable profit/equity هنوز مصوب نیست. Guard خطای CANONICAL_BANK_STAGE5_INPUT_CONTRACT_INCOMPLETE می‌دهد و owner-run 420 pass آن را پوشش می‌دهد؛ fixtureها approval تولیدی نیستند. |
| G3 — حفظ value state/origin و ZERO_FALLBACK | اصلاح کد و تست‌شده | `value_state/value_origin` حفظ می‌شوند و `ZERO_FALLBACK` تا تصویب سیاست fail-closed است. |
| G4 — tie-break نسخه‌ها | اصلاح کد و تست‌شده | tie حل‌نشده با شناسهٔ جانشین انتخاب نمی‌شود و fail-closed است. |
| G5 — provenance مشتق‌شده | اصلاح کد و تست‌شده | برچسب مشتق‌شدهٔ Canonical از Legacy جداست و source refs حفظ می‌شوند. |
| G6 — دورهٔ هدف weighted shares | **اصلاح کد و تست‌شده؛ بسته در سطح شکاف** | بازهٔ Canonical از دو تاریخ Jalali صریح می‌آید؛ loader دیگر برای تعیین بازه `FinancialPeriod` را نمی‌خواند. تست عدم اثر دورهٔ Legacy نامنطبق، تاریخ‌های مفقود/نامعتبر و بازهٔ وارونه اضافه/به‌روزرسانی شده است. Legacy path حفظ شده است. |
| G7 — ترتیب زمانی دوره‌های Legacy | اصلاح کد و تست‌شده | مرتب‌سازی بر اساس `end_date` و سپس `period_id` است. |
| G9 — تست یکپارچهٔ واقعی | پیاده‌سازی شده؛ نتیجهٔ مالک تأییدکننده است | تست در مسیر واقعی DB موقت تا Forecast اجرا شده و در اجرای 366تایی مالک سبز بوده است. |

## پیشرفت معیارمحور شکاف‌ها

از ۸ شکاف مستقل G1، G2، G3، G4، G5، G6، G7 و G9، **۷ مورد از ۸ مورد (۸۷٫۵٪)** در سطح کد و تست مالک بسته/دارای شواهد هستند: G1، G3، G4، G5، G6، G7 و G9. G2 تنها شکاف معنایی باز است؛ Guard fail-closed آن پیاده و در تست مالک پوشش داده شده، اما mapping/approval تولیدی BANK Stage5 وجود ندارد. G8 قابلیت مجاز runtime-only است و مانع مستقل محسوب نمی‌شود؛ در مخرج این محاسبه نیست.

این ۸۷٫۵٪ فقط پیشرفت کد/تست مجموعهٔ شکاف‌هاست؛ درصد تکمیل کل Task 019 یا کل پروژه نیست و جایگزین وضعیت رسمی PARTIAL نمی‌شود. Migrationهای 16 clean / 17 historical-v9 اجرا نشده‌اند، factهای قدیمی marker تبدیل ندارند و installed-DB acceptance باز است. نتایج 366/419/420 تست فقط شواهد مجموعه‌های مشخص owner-run هستند، نه پذیرش عملیاتی یا تأیید mappingهای تولیدی.

## اصلاح صریح یافته‌های قبلی

ادعاهای قدیمی این سند مبنی بر نبود `canonical_adapter.py`، نبود `canonical_queries.py`، نبود `load_stage5_input` و نبود مسیر Canonical در `generate_forecast` نادرست و superseded هستند. پیشنهاد ساخت دوبارهٔ همین فایل‌ها منسوخ است و نباید اجرا شود.

توصیف قدیمی G6 به‌عنوان وابسته به `FinancialPeriod` نیز با Task 027 و تست‌های جاری superseded شده است. Callerهای Canonical باید تاریخ شروع و پایان Jalali هدف را ارسال کنند؛ در نبود یا نامعتبر بودن آن‌ها، محاسبهٔ سهام قابل استفاده نخواهد بود. رفتار Legacy بدون تغییر باقی می‌ماند.

جدول‌های G1 و G2 در §۳ و §۴ فقط به‌عنوان فهرست تصمیم‌های دامنه‌ای حل‌نشده معتبرند؛ نه به‌عنوان توصیف نبود adapter. ساخت دوبارهٔ adapter/query/schema ممنوع است.

## گام بعدی

G1 از حیث تصمیم، کد و تست مالک بسته است؛ اما Migration 16/17 و نصب marker در محیط‌های هدف هنوز gate عملیاتی مستقل‌اند. G2 تنها شکاف معنایی باز این مجموعه است: باید قرارداد BANK Stage5 و mapping/approval تولیدی ورودی‌های تخصصی Engine تصویب شود. هیچ Metric ID، معنای مالی یا approval نباید حدس زده یا از fixture تست به production تعمیم داده شود. Task 019 همچنان PARTIAL می‌ماند تا G2، migration/installed-DB acceptance و سایر معیارهای downstream/عملیاتی تکمیل شوند.

## Current reconciliation — 2026-12-13

- G1: current owner evidence in Master Packet §§9.89–9.90 records versioned monetary conversion implementation and 419 passed; §9.92 records the later 420-pass owner run. G1 is closed at code/test level only. Clean Migration 16 / historical-v9 Migration 17 remain unexecuted on installed databases; old facts remain NULL-marker and fail closed.
- G2: Master Packet §§9.90–9.96 records the canonical BANK Stage5 fail-closed guard, its 420-pass owner regression and the semantic contract gaps. The guard prevents incomplete output; it does not create or approve BANK Metric mappings. G2 remains open.
- G6: explicit Jalali weighted-share target range is implemented and owner-tested (366-pass four-module run, §9.86); no Legacy FinancialPeriod lookup is used in Canonical mode.
- The eight-gap code/test subscore is 7/8 (87.5%), not Task 019 overall progress. Task 019 remains PARTIAL.
- Current source migration lineages are clean v1–v19 and historical-v9 v10–v20; owner restoration evidence reaches v13 only. No operational Migration 16/17 execution is inferred.
- No new Metric ID, mapping, financial definition or approval is inferred. No tests, migrations or database operations were run by the agent.

---

# DB-TEST-003 — برنامهٔ بستن شکاف Canonical → Forecast (G1 و G2)

- **وضعیت سند:** PROPOSED — پیش‌نویس تصمیم برای تصویب مالک
- **تاریخ:** 2026-12-06
- **دامنه:** Task 025 / DB-IMPL-002
- **مبنا:** کد و تست‌های موجود در درخت‌های تحویلی (`src/ingestion/canonical_writer.py`، `src/ingestion/canonical_admission.py`، `src/ingestion/approval_catalog.py`، `src/models/canonical.py`، `src/models/normalized.py`، `src/forecast/queries.py`، `src/forecast/schema.py`، `src/tests/test_canonical_writer.py`، `src/migrations/runner.py`) و اسناد `DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`، `DB_STD_005_AND_DB_AUD_001`، `DB_DES_004`، `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.
- **قاعدهٔ حاکم:** در هر تعارض، کد و تست جاری مقدم است؛ تعارض‌ها در §۶ فهرست شده‌اند و با حدس پر نشده‌اند.

> این سند هیچ ضریب، Metric ID، معنای مالی یا approval جدیدی نمی‌سازد. هر ردیف که شواهد کافی ندارد `UNKNOWN` / `MISSING_OWNER_DECISION` است.

---

## ۱. خلاصهٔ مدیریتی

| مانع | وضعیت | دلیل یک‌خطی |
|---|---|---|
| **G1** — تبدیل `(source_unit, source_currency, source_scale)` به IRR | **BLOCKED** | سه فیلد فقط به‌صورت رشتهٔ متنی NOT NULL ذخیره می‌شوند (خط ۴۶۲–۴۶۶ و ۵۰۹–۵۱۱ در `canonical_writer.py`)؛ هیچ کاتالوگ، جدول نگاشت یا ضریب تبدیلی در هیچ درخت تحویلی وجود ندارد. تأییدیه‌ها فقط «وجود و تطابق دامنه» را بررسی می‌کنند، نه معنا یا ضریب. |
| **G2** — نگاشت هویت Metric به کلیدهای Stage 5 | **BLOCKED** | پل ساختاری وجود دارد (`canonical_financial_facts.metric_id` → `financial_metrics.metric_id`) اما هیچ `canonical_adapter.py` / `canonical_queries.py` / کاتالوگ متریک BANK در درخت‌ها نیست؛ `load_stage5_input` فقط در تست p3 تعریف شده و در `src/` وجود ندارد. هیچ migration‌ای برای `canonical_metric_bindings` نیست (هدف ارتقا = ۱۵). |

**نتیجه:** DB-IMPL-002 همچنان **PARTIAL** است. هیچ‌یک از دو مانع با کد فعلی قابل بستن نیست؛ هر دو به تصمیم صریح مالک نیاز دارند.

---

## ۲. شواهد کد (مسیر + تابع/مدل)

### G1
| # | مسیر | شاهد |
|---|---|---|
| 1 | `src/models/canonical.py:156-158` | `source_unit String(100)`، `source_currency String(30)`، `source_scale String(50)` — هر سه `nullable=False`، بدون FK، بدون enum، بدون جدول مرجع. |
| 2 | `src/ingestion/canonical_writer.py:227-228` | همان سه رشته بدون هیچ تبدیلی روی `CanonicalFinancialFact` نوشته می‌شوند. |
| 3 | `src/ingestion/canonical_writer.py:461` | در `_validate_fact` فقط `isinstance(str) and value.strip()` بررسی می‌شود. |
| 4 | `src/ingestion/canonical_writer.py:484-486` + `67` | `_APPROVAL_KIND_ALIASES = {"unit": "source_unit", ...}` — تأییدیهٔ واحد/ارز/مقیاس صرفاً به‌عنوان یک `CanonicalApproval` با دامنهٔ `{"metric_id": ...}` (خط ۵۰۹–۵۱۱) بررسی می‌شود. |
| 5 | `src/ingestion/canonical_writer.py:453-456` | تنها تبدیل مجاز: `Decimal.quantize(Decimal("1"), ROUND_HALF_UP)` و سپس بررسی `rounded != fact.value_integer` → `ROUNDED_VALUE_MISMATCH`. این **گرد کردن ذخیره‌سازی** است، نه تبدیل واحد. |
| 6 | `src/ingestion/canonical_writer.py:725` | بازپخش idempotency فقط برابری سه رشته را چک می‌کند؛ هیچ محاسبه‌ای انجام نمی‌شود. |
| 7 | `src/ingestion/approval_catalog.py` (`resolve_approval`, `canonical_scope_json`) | هیچ منطق تبدیل واحد/ارز/مقیاس ندارد؛ فقط missing/revoked/scope-mismatch. |
| 8 | `src/tests/test_canonical_writer.py:135-137, 174, 272-274, 664-665, 731, 743` | تمام مقادیر نمونه `unit-rial` / `currency-irr` / `scale-unit` هستند — رشته‌های ساختگی تست، نه کاتالوگ واقعی. |

### G2
| # | مسیر | شاهد |
|---|---|---|
| 1 | `src/models/canonical.py:147-165` | `CanonicalFinancialFact.metric_id` کلید خارجی به `financial_metrics.metric_id` است؛ یعنی هویت متریک از جدول قدیمی می‌آید، نه جدول Canonical جدید. |
| 2 | `src/models/normalized.py:40-65` | `FinancialMetric`: `metric_code` (unique)، `category`، `flow_or_stock`، `statement_type`، `parent_metric_id`، `sign_convention`، `is_derived` — هیچ ستون Stage-5-key ندارد. |
| 3 | `src/ingestion/canonical_writer.py:441-450` | `_resolve_binding(session, "metric", ...)` با دامنهٔ `{"industry_code": industry_code}`؛ سپس `metric.is_derived` → `DERIVED_METRIC_PROHIBITED` و `(flow_or_stock == "STOCK") != (kind == "INSTANT")` → `METRIC_TEMPORAL_MISMATCH`. |
| 4 | `src/ingestion/canonical_writer.py:564-575` | `_resolve_binding` نیازمند `CanonicalIdentityBinding(identity_kind="metric", is_active=True)` با `approval_ref` برابر است؛ در غیر این صورت `IDENTITY_BINDING_NOT_RESOLVED`. |
| 5 | `src/migrations/runner.py` | `_add_column_if_missing` فقط `statement_type`, `parent_metric_id`, `sign_convention`, `is_derived` را به `financial_metrics` اضافه می‌کند؛ هیچ جدول `canonical_metric_bindings` ساخته نمی‌شود. |
| 6 | `src/tests/test_canonical_writer.py:627` (`test_stage5_loader_requires_approved_company_calendar_and_metric_bindings`) | API آیندهٔ loader را توصیف می‌کند: `load_stage5_input(session, company_id, cutoff=..., bindings=...)` با `CanonicalMetricBinding(input_key, metric_id, temporal_type, duration_basis, duration_aggregation, source_unit, source_currency, source_scale)` و متریک‌های `BANK_REV/BANK_OP/BANK_NET/BANK_EQ`. **این API در `src/` وجود ندارد.** |
| 7 | `src/forecast/queries.py` | مسیر خواندن فعلی Forecast روی `NormalizedFinancialFact.value_irr` و joinهای legacy است؛ پارامتر `metric_codes` روی `FinancialMetric.metric_code.in_(...)` فیلتر می‌کند و `fact_key=metric_code` می‌گذارد. هیچ نگاشت به `REVENUE`/`OPERATING_PROFIT`/`NET_PROFIT`/`TOTAL_EQUITY` انجام نمی‌شود. |
| 8 | جست‌وجوی `metric_code` در کل درخت‌ها | تنها در `src/tests/test_canonical_writer.py:81, 633, 641`. هیچ کاتالوگ متریک BANK در production وجود ندارد. |

### جست‌وجوهای ناموفق (مسیرهای غایب)
`src/forecast/canonical_adapter.py`، `src/forecast/canonical_queries.py`، `src/models/metric.py`، `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md` (پیش از این سند)، `database/reports/DB_TEST_003_EXCEL_DOWNSTREAM_INTEGRATION.md`، هر فایل کاتالوگ unit/currency/scale، هر فایل BANK mapping، هر migration مربوط به `canonical_metric_bindings` — در `/mnt/data/p3`, `p4`, `p5`, `p6` و بستهٔ `canonical_forecast_read_contract_files` یافت نشدند.

---

## ۳. جدول G1

ستون `Exact Factor` فقط وقتی پر شده که شاهد مستقیم وجود دارد؛ در غیر این صورت `UNKNOWN`.

| Source Unit | Source Currency | Source Scale | Target | Exact Factor | Evidence | Status |
|---|---|---|---|---|---|---|
| `unit-rial` | `currency-irr` | `scale-unit` | IRR | UNKNOWN | فقط fixture تست (`test_canonical_writer.py:174`)؛ رشتهٔ ساختگی، بدون معنای تجاری اثبات‌شده | `MISSING_OWNER_DECISION` |
| ریال (صریح در هدر/یادداشت) | IRR | واحد (بدون مقیاس) | IRR | 1 (پیشنهادی) | T01 §8.94 ردیف‌های ۳۶–۴۱ «ریال» صریح؛ T03 §8.95 واحد ریال | `SUPPORTED_BUT_NOT_APPROVED` |
| ریال | IRR | میلیون | IRR | 1,000,000 (پیشنهادی) | T01 یادداشت A9 فقط مقیاس «میلیون» را نشان می‌دهد؛ Parsian نمونه‌ها «میلیون ریال» (Master §591, §604) | `MISSING_OWNER_DECISION` — مقیاس اثبات شده، ارز نه |
| ریال | IRR | میلیارد | IRR | UNKNOWN | هیچ نمونهٔ واقعی با «میلیارد» در شواهد موجود نیست | `MISSING_OWNER_DECISION` |
| تومان | IRR | واحد | IRR | 10 (پیشنهادی) | تنها شاهد ×۱۰ مربوط به `FREE_MARKET` FX است (`DB_DES_004:28`، `DB_STD_005:46`) و به صورت‌های مالی بانکی تعمیم داده نشده | `SUPPORTED_BUT_NOT_APPROVED` |
| نامشخص / خالی | هر | هر | IRR | — | T01 ردیف ۴۲ واحد نامعلوم؛ `canonical_writer.py:461` فقط non-blank را چک می‌کند | `INVALID_COMBINATION` — باید fail-closed |
| ریال | USD | واحد | IRR | — | `EXCHANGE_CENTER` (`DB_STD_005:45`) — دامنهٔ FX، خارج از دامنهٔ صورت‌های مالی | `APPROVED_BY_EXISTING_CONTRACT` (خارج از G1) |
| تومان | USD | واحد | IRR | 10 | `FREE_MARKET` (`DB_DES_004:28`, `DB_STD_005:46`) — دامنهٔ FX | `APPROVED_BY_EXISTING_CONTRACT` (خارج از G1) |

**نتیجهٔ G1:** هیچ ردیف در دامنهٔ صورت‌های مالی بانکی وضعیت `APPROVED_BY_EXISTING_CONTRACT` ندارد. تنها دو ردیف مصوب موجود، FX هستند و قابل تعمیم نیستند.

### الزامات تصمیم مالک برای G1
1. جدول قطعی `(source_unit, source_currency, source_scale) → factor` با `Decimal` دقیق (نه float) و دامنهٔ اعتبار (metric/industry/report_type).
2. فهرست ترکیب‌های مجاز و نامجاز؛ ترکیب نامجاز = رد قطعی، بدون fallback.
3. ترتیب عملیات: `value × factor` → سپس `ROUND_HALF_UP` به عدد صحیح → سپس بررسی بازهٔ int64. (امروز فقط مرحلهٔ گرد کردن وجود دارد.)
4. رفتار مقدار غیرصحیح پس از تبدیل (پذیرش با گرد کردن یا رد).
5. وضعیت `ZERO_FALLBACK` در مسیر Forecast (آیا مقدار ۰ با مقیاس صفر تبدیل می‌شود یا مستثناست).
6. تأیید صریح این‌که `value_integer` ذخیره‌شده **به‌طور پیش‌فرض IRR فرض نمی‌شود**.

---

## ۴. جدول G2

| Stage5 Key | Canonical Metric ID | Canonical Meaning | Report Scope | Dimensions | Evidence | Approval Status |
|---|---|---|---|---|---|---|
| `REVENUE` | UNKNOWN | UNKNOWN — هیچ تعریف تأییدشده‌ای در کد نیست | UNKNOWN | UNKNOWN | فقط نام متریک ساختگی `BANK_REV` در `test_canonical_writer.py:633` (FLOW) | `MISSING_OWNER_DECISION` |
| `OPERATING_PROFIT` | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | `BANK_OP` ساختگی در همان تست (FLOW) | `MISSING_OWNER_DECISION` |
| `NET_PROFIT` | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | `BANK_NET` ساختگی (FLOW) | `MISSING_OWNER_DECISION` |
| `TOTAL_EQUITY` | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | `BANK_EQ` ساختگی (STOCK) | `MISSING_OWNER_DECISION` |

**نتیجهٔ G2:** هیچ نگاشت تأییدشده‌ای وجود ندارد. `BANK_REV/BANK_OP/BANK_NET/BANK_EQ` صرفاً fixture تست‌اند و **مجوز تولید نیستند**.

### الزامات تصمیم مالک برای G2
1. برای هر کلید Stage 5: `metric_code` پایدار + معنای مالی + `temporal_type` (DURATION برای سه کلید اول، INSTANT برای `TOTAL_EQUITY` طبق DB-DES-010).
2. `duration_basis` و `duration_aggregation` مجاز (YTD/STANDALONE؛ نحوهٔ تجمیع YTD).
3. دامنهٔ approval: industry-scoped (`{"industry_code": "BANK"}`) کافی است یا company-scoped/report-type-scoped هم لازم است.
4. سیاست ابعاد: پیش‌فرض `EMPTY_DIMENSION_SET_ONLY`؛ آیا هیچ کلیدی dimension دارد.
5. سیاست تک‌هویتی: یک متریک → یک کلید، یا چند متریک → یک کلید با قاعدهٔ اولویت.
6. تصمیم دربارهٔ مفاهیم تلفیقی/غیرتلفیقی و «جمع در برابر خالص» به‌عنوان معیار رد نگاشت اشتباه.
7. تأیید این‌که هر چهار کلید برای همهٔ شرکت‌های BANK و همهٔ انواع گزارش معتبرند یا خیر.

---

## ۵. اثر بر سایر مکانیزم‌ها (بخش C)

| موضوع | اثر | نیاز به تغییر schema؟ |
|---|---|---|
| `value_state` / `value_origin` | تبدیل G1 نباید `REPORTED_VALUE` را به `ZERO_FALLBACK` تبدیل کند؛ صفر واقعی صفر می‌ماند | خیر |
| `ZERO_FALLBACK` | نیازمند تصمیم صریح (بند ۵ الزامات G1)؛ رفتار فعلی: `value_integer = 0` با قید `chk_canonical_fact_value_state` | خیر |
| `INSTANT` / `DURATION` | G2 باید `temporal_type` هر کلید را تثبیت کند؛ قید `chk_canonical_fact_temporal` و `chk_canonical_fact_basis` از قبل وجود دارد | خیر |
| `YTD` / `STANDALONE` | `duration_basis` در مدل هست (nullable برای INSTANT)؛ `duration_aggregation` در `CanonicalMetricBinding` **وجود خارجی ندارد** | فقط اگر binding جدول شود |
| dimensions / scenario | پیش‌فرض `EMPTY_DIMENSION_SET_ONLY`؛ `scenario` پیش‌فرض `ACTUAL` و approval جدا دارد | خیر |
| PIT cutoff | مسیر فعلی `_latest_per_metric` بر `publication_datetime` تکیه دارد؛ مسیر Canonical به `available_at` نیاز دارد که در `ForecastInputRef` هست | خیر |
| provenance | `CanonicalFactProvenance` سه رشتهٔ منبع را نگه می‌دارد؛ کافی است، به شرط آن‌که factor و approval_ref تبدیل هم ثبت شود | احتمالاً خیر (ستون JSON موجود) |
| canonical report-version identity | `supersedes_version_id` و `uq_canonical_fact_identity` موجودند | خیر |

**نتیجه:** هیچ‌یک از دو مانع، به‌خودی‌خود نیازمند migration نیست؛ **مگر** مالک تصمیم بگیرد `CanonicalMetricBinding` به جدول تبدیل شود (که امروز فقط در تست وجود دارد).

---

## ۶. تعارض‌های مستند در برابر کد (گزارش رسمی)

| # | سند می‌گوید | کد/تست نشان می‌دهد |
|---|---|---|
| 1 | `DB_TEST_003_..._READ_CONTRACT.md` §4.3 خروجی را Decimal می‌خواهد | `src/forecast/queries.py:145` از `float(value)` استفاده می‌کند |
| 2 | همان سند §4.2 اولویت «حسابرسی‌شده» را الزام می‌کند | `src/models/report.py` هیچ ستون `is_audited` ندارد |
| 3 | همان سند `period_id` مستقل از legacy می‌خواهد | `FinancialPeriod.period_id` کلید عددی legacy است و `load_financial_fact_periods` بر همان مرتب می‌کند |
| 4 | همان سند حفظ `INSTANT/DURATION` و `YTD/STANDALONE` را الزام می‌کند | `ForecastInputRef` (`src/forecast/schema.py`) این دو را حمل نمی‌کند |
| 5 | `DB_TEST_003` §3 مسیر legacy را حفظ می‌کند | `canonical_writer.py` فقط جداول Canonical را می‌نویسد؛ دو مدل قابل تبدیل با rename نیستند |
| 6 | `DB-DES-009` برای DURATION نامنظم `months_length` مثبت می‌خواهد | `DB-DES-011` و قید `chk_canonical_period_month_length_semantics` مقدار NULL را هم مجاز می‌دانند |

تعارض ۶ حل‌نشده است و باید پیش از هر کار روی دوره‌های نامنظم تعیین تکلیف شود.

---

## ۷. برنامهٔ اجرایی (بخش D)

### گام ۰ — بدون تصمیم مالک قابل انجام نیست
تصویب جدول G1 (§۳) و جدول G2 (§۴). **هیچ کدی پیش از این تصویب نوشته نشود.**

### گام ۱ — قابل انجام با کد فعلی (پس از تصویب جداول)
| فایل | تغییر |
|---|---|
| `src/ingestion/common/` (فایل جدید `unit_conversion.py`) | تابع خالص `convert_to_irr(value: Decimal, unit: str, currency: str, scale: str, table) -> Decimal` با جدول تزریقی؛ بدون I/O، بدون fallback |
| `src/ingestion/canonical_writer.py` | در `_validate_fact` پس از `DECIMAL_VALUE_INVALID` و پیش از `ROUND_HALF_UP`: فراخوانی تبدیل + رد ترکیب نامجاز با کد خطای جدید `SOURCE_UNIT_UNSUPPORTED` |
| `src/ingestion/canonical_admission.py` | افزودن فیلد `conversion_approval_ref` به DTO و بررسی آن در `_approval_references` (خط ۵۵۸–۵۶۰) |
| `src/ingestion/approval_catalog.py` | افزودن نوع approval `unit_conversion` با دامنهٔ `{"metric_id", "source_unit", "source_currency", "source_scale"}` |

### گام ۲ — ساخت لایهٔ خواندن Canonical (وابسته به گام ۱)
| فایل | تغییر |
|---|---|
| `src/forecast/canonical_queries.py` (جدید) | کوئری Canonical با PIT روی `available_at`، بدون `float`، حفظ `temporal_type`/`duration_basis` |
| `src/forecast/canonical_adapter.py` (جدید) | `load_stage5_input(session, company_id, cutoff, bindings)` مطابق امضای تست p3؛ `CanonicalMetricBinding` به‌عنوان dataclass تا زمانی که جدول نشده |
| `src/forecast/schema.py` | گسترش `ForecastInputRef` با `temporal_type`, `duration_basis`, `value: Decimal` |
| `src/core/jalali.py` | افزودن `jalali_to_gregorian` (امروز فقط جهت معکوس وجود دارد) |

### گام ۳ — fail-closed باقی بماند
- ترکیب `(unit, currency, scale)` بدون ردیف مصوب → `SOURCE_UNIT_UNSUPPORTED`.
- متریک بدون `CanonicalIdentityBinding` فعال → `IDENTITY_BINDING_NOT_RESOLVED` (موجود).
- متریک بدون approval با دامنهٔ `BANK` → `APPROVAL_MISSING` (موجود).
- `metric_id` بدون نگاشت Stage 5 → کلید از خروجی حذف نمی‌شود؛ **خطای صریح** `STAGE5_KEY_UNMAPPED`.
- `value_state = REPORTED_NULL` هرگز صفر نشود.

### گام ۴ — ترتیب وابستگی
`تصویب جداول` → `unit_conversion.py` → `canonical_writer` → `canonical_admission` → `canonical_queries` → `canonical_adapter` → `schema` → `jalali` → تست‌های یکپارچه.

---

## ۸. تست‌های لازم

| گروه | سناریو |
|---|---|
| G1 مثبت | ریال/واحد → factor 1؛ ریال/میلیون → 1,000,000؛ تومان/واحد → 10 (پس از تصویب) |
| G1 منفی | واحد خالی؛ ترکیب نامجاز؛ واحد نامعلوم (T01 ردیف ۴۲) → `SOURCE_UNIT_UNSUPPORTED` |
| G1 مرزی | مقدار منفی؛ صفر واقعی؛ `2**63-1` و `-2**63`؛ سرریز پس از تبدیل |
| G1 دقت | مقدار اعشاری که پس از تبدیل `.5` می‌شود → `ROUND_HALF_UP`؛ عدم استفاده از float |
| G1 idempotency | بازپخش همان plan با factor یکسان → همان مقدار؛ factor متفاوت → رد |
| G2 مثبت | چهار کلید با binding مصوب BANK → خروجی کامل با `temporal_type` درست |
| G2 منفی | بدون binding؛ approval با دامنهٔ صنعت دیگر؛ متریک `is_derived`؛ `STOCK` روی کلید DURATION |
| G2 ابعاد | `EMPTY_DIMENSION_SET_ONLY` پیش‌فرض؛ dimension غیرخالی بدون approval → رد |
| PIT | نسخهٔ منتشرشده پس از cutoff حذف شود؛ نسخهٔ جایگزین (`supersedes_version_id`) درست انتخاب شود |
| PIT مرزی | `available_at` برابر cutoff دقیقاً → شامل؛ NULL → fail-closed (نه fail-open فعلی) |

---

## ۹. ریسک‌های باقی‌مانده

1. **ریسک اصلی:** اگر `value_integer` امروز به‌عنوان IRR تفسیر شود، اعداد میلیون‌ریالی هزار بار کوچک‌تر خوانده می‌شوند. تا تصویب G1، هر مصرف‌کننده باید fail-closed کند.
2. **ریسک G2:** نگاشت بر اساس شباهت عنوان (مثلاً «سود عملیاتی» در برابر «سود عملیاتی خالص») خطای خاموش تولید می‌کند؛ نگاشت باید فقط با `metric_id` پایدار باشد.
3. **ریسک تلفیقی/غیرتلفیقی:** بدون تصمیم مالک، دو متریک متفاوت می‌توانند به یک کلید بنشینند.
4. **ریسک PIT:** `filter_pit_inputs` امروز در `available_at is None` fail-open است؛ برای دادهٔ Canonical باید fail-closed شود.
5. **ریسک تعارض ۶:** دوره‌های DURATION نامنظم تا حل تعارض DB-DES-009/011 نباید در مسیر Forecast مصرف شوند.

---

## ۱۰. جمع‌بندی

- G1: **BLOCKED** — نیازمند جدول تبدیل مصوب؛ امروز فقط سه رشتهٔ متنی ذخیره می‌شود.
- G2: **BLOCKED** — نیازمند کاتالوگ نگاشت مصوب + لایهٔ adapter که وجود ندارد.
- DB-IMPL-002: **PARTIAL** — تغییری در وضعیت داده نشد.
- هیچ فایل کد، migration، ORM یا تستی در جریان این تحلیل تغییر نکرد و هیچ تستی اجرا نشد.


## الحاقیهٔ جدید — اصلاح مبنای G1 پس از تصمیم قطعی مالک و بازبینی کد/Query — 2026-12-06

این الحاقیه بر تمام عبارات تاریخی این سند که G1 را منتظر تصمیم مالک دربارهٔ ضریب عمومی میلیون ریال می‌دانند اولویت دارد.

### تصمیم دامنه‌ای قطعی
- تمام مبالغ پولی صورت‌های مالی بر حسب **میلیون ریال** هستند؛ ضریب تبدیل به ریال دقیقاً **1,000,000** است.
- این قاعده برای مبالغی که در گزارش از قبل معادل ریالی ارز خارجی‌اند نیز اعمال می‌شود؛ تبدیل FX جداگانه روی آن‌ها اعمال نمی‌شود.
- قاعده فقط برای Metricهای پولی است؛ EPS/per-share، درصدها، تعداد سهام، تعداد معاملات و سایر Metricهای غیرپولی مستثنا هستند.
- مقدار اصلی Decimal و provenance منبع باید حفظ شود؛ ضرب دقیق Decimal، سپس یک‌بار ROUND_HALF_UP و سپس کنترل signed int64.
- قاعدهٔ ×10 نرخ FREE_MARKET فقط مربوط به ورودی نرخ ارز Toman→Rial است و مستقل می‌ماند.

### وضعیت فنی پس از بازبینی
کد جاری هنوز این قاعده را پیاده نمی‌کند:
- Admission عدد منبع را مستقیم گرد می‌کند.
- Writer همان گردکردن خام را اعتبارسنجی می‌کند و تبدیل واحد انجام نمی‌دهد.
- Canonical Query اکنون provenance را می‌خواند، اما DTO خروجی نشانگر/نسخهٔ سیاست تبدیل را منتقل نمی‌کند.
- مدل provenance فیلد اختصاصی برای conversion policy ندارد؛ فیلد موجود `approval_references_json` در Writer به‌صورت آرایهٔ approvalهای واقعی serialize و در idempotency مقایسه می‌شود. تزریق یک pseudo-approval بدون تغییر قرارداد اعتبارسنجی امن نیست.
- Admission خالص به دیتابیس/Metric metadata دسترسی ندارد؛ بنابراین تشخیص value_type باید در مرزی انجام شود که Metric معتبر از binding و DB resolve شده است، نه با حدس از نام Metric.

### تصمیم ایمنی داده‌های موجود
هیچ دادهٔ موجودی تبدیل یا اصلاح نشده است. چون factهای موجود فاقد نشانگر اجرای سیاست‌اند، مخلوط‌کردن آن‌ها با factهای جدیدِ تبدیل‌شده در یک Forecast قابل قبول نیست. قبل از فعال‌کردن تبدیل باید در همان تغییر، ثبت و انتقال نشانگر نسخه‌دار سیاست در provenance و رد fail-closed factهای فاقد نشانگر در مسیر Canonical Forecast پیاده شود. اگر این قرارداد بدون schema change قابل تضمین نباشد، باید تغییر schema جداگانه و با مجوز تازه بررسی شود؛ هیچ migration یا دسترسی به DB عملیاتی در این مرحله انجام نشده است.

### وضعیت شکاف‌ها
- **G1: باز — تصمیم واحد و ضریب قطعی است؛ پیاده‌سازی تبدیل، provenance marker، سازگاری factهای قدیمی و fail-closed Query باقی است.** دیگر نباید از «نبود تصمیم مالک دربارهٔ ضریب» به‌عنوان مانع نام برد.
- **G2: باز — نگاشت معنایی و approval تولیدی Stage5 keyها هنوز اثبات نشده است.** نام Metric در seed، قاعدهٔ زمانی Adapter یا fixture تست به‌تنهایی approval معنایی تولیدی نیست.
- این الحاقیه وضعیت Task 019، داشبورد یا درصد پیشرفت را تغییر نمی‌دهد.


## بررسی تکمیلی G2 — شواهد فعلی کد و seed — 2026-12-06

| Stage5 key | Metric code موجود در seed پایه | شواهد value_type و FLOW/STOCK در seed | قاعدهٔ زمانی فعلی Adapter | نتیجهٔ approval معنایی |
|---|---|---|---|---|
| `REVENUE` | `REVENUE` | `CURRENCY_IRR`, `FLOW` | `DURATION`, `YTD`, `ADDITIVE_YTD` | اثبات نشده |
| `OPERATING_PROFIT` | `OPERATING_PROFIT` | `CURRENCY_IRR`, `FLOW` | `DURATION`, `YTD`, `ADDITIVE_YTD` | اثبات نشده |
| `NET_PROFIT` | `NET_PROFIT` | `CURRENCY_IRR`, `FLOW` | `DURATION`, `YTD`, `ADDITIVE_YTD` | اثبات نشده |
| `TOTAL_EQUITY` | `TOTAL_EQUITY` | `CURRENCY_IRR`, `STOCK` | `INSTANT` | اثبات نشده |

شواهد دقیق:
- `src/scripts/seed_data.py` کدها، نام‌های پایه، `value_type` و `flow_or_stock` بالا را seed می‌کند. این seed به‌تنهایی سند تعریف حسابداری کامل، دامنه اقلام، شرکت/تلفیقی، ابعاد یا approval اتصال Stage5 key به Metric نیست.
- `src/forecast/canonical_adapter.py::validate_stage5_bindings` چهار کلید را اجباری می‌کند و FLOW-like سه مورد اول را در قرارداد DURATION/YTD/ADDITIVE_YTD و Equity را INSTANT می‌خواهد. این اعتبارسنجی ساختاری است؛ `duration_aggregation` در این مسیر به‌عنوان یک رشته در binding کنترل می‌شود و approval مستقل برای معنای جمع‌پذیری/نگاشت Stage5 key اثبات نشده است.
- `validate_active_bank_metric_bindings` فعال‌بودن Metric، دسته BANK و approval هویت Metric را بررسی می‌کند؛ اما approval جداگانه‌ای برای رابطهٔ `Stage5 key → metric_id` یا تعریف دقیق حسابداری آن نشان نمی‌دهد.
- fixtureهای تست که همین کدها را به کلیدهای Stage5 وصل می‌کنند، شاهد رفتار تست‌اند، نه approval تولیدی.

**مواردی که همچنان برای G2 نیازمند سند/تصمیم معتبرند:** تعریف حسابداری و اقلام مشمول/مستثنا برای هر چهار Metric؛ تصریح standalone/YTD و جمع‌پذیری برای سه جریان؛ مبنای زمانی Equity به‌عنوان مقدار لحظه‌ای؛ صورت‌های انفرادی/تلفیقی و سایر ابعاد؛ و approval صریح و قابل resolve برای هر اتصال Stage5 key به Metric identity. هیچ‌یک در این مرحله حدس زده یا ثبت تولیدی نشده است.

نتیجه: G2 باز می‌ماند؛ شواهد فعلی برای پیشنهاد نامزدهای Metric کافی است، اما برای بستن شکاف approval معنایی کافی نیست.


## G1 — پیاده‌سازی کد سیاست تبدیل نسخه‌دار — 2026-12-06

**وضعیت دقیق: کد پیاده‌سازی شده؛ تأیید با تست مالک و اجرای Migration هنوز انجام نشده است. G1 تا آن دو مرحله بسته محسوب نمی‌شود.**

- `src/core/financial_value_policy.py` دو سیاست نسخه‌دار را تعریف می‌کند: `BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1` برای `CURRENCY_IRR` با ضریب دقیق 1,000,000 و `BANK_NON_MONETARY_NO_SCALE_V1` برای انواع شناخته‌شدهٔ `PER_SHARE_IRR`، `PERCENTAGE`، `SHARES`، `SHARE_COUNT`، `COUNT` و `TRADE_COUNT`. نوع ناشناخته fail-closed است.
- `src/ingestion/canonical_writer.py` در مرز DB-backed که Metric واقعی resolve شده، مقدار Decimal خام را دقیقاً یک بار تبدیل و سپس با `ROUND_HALF_UP` به integer Rial تبدیل می‌کند؛ int64 پس از تبدیل کنترل می‌شود. Admission همچنان مقدار خام را گرد می‌کند تا قرارداد Plan تغییر نکند؛ Writer مقدار نهایی ذخیره‌شده را مستقل از آن Plan محاسبه می‌کند.
- `source_decimal_text` همچنان مقدار اعشاری دقیق ورودی را نگه می‌دارد. سیاست اعمال‌شده در ستون افزایشی `canonical_financial_facts.value_conversion_policy` ذخیره می‌شود؛ آرایهٔ approvalها دست‌نخورده می‌ماند.
- Migration تمیز 16 و مسیر تاریخی v9 در نسخهٔ 17 ستون و triggerهای INSERT/UPDATE را اضافه می‌کنند. ردیف‌های تاریخی به‌صورت NULL باقی می‌مانند و هیچ مقدار قدیمی backfill یا بازنویسی نمی‌شود. Triggerها برای ردیف جدید، policy را با `FinancialMetric.value_type` تطبیق می‌دهند.
- Query سیاست را به DTO منتقل می‌کند. Stage5 فقط policy پولی را می‌پذیرد و Metricهای غیر `CURRENCY_IRR` را رد می‌کند. مسیر Stage6 نیز policy را با نوع Metric تطبیق می‌دهد. هیچ تبدیل دیگری در Forecast/KPI انجام نمی‌شود.
- دادهٔ قدیمی فاقد marker در مسیرهای مصرف Canonical رد می‌شود؛ replay یک نسخهٔ قدیمی با payload فاقد policy نیز به‌جای ارتقای خاموش، conflict می‌دهد.
- آزمون‌های واحد/یکپارچهٔ تبدیل پولی، عدم تبدیل نوع غیرپولی، نوع ناشناخته، overflow، marker و trigger دیتابیس به مجموعهٔ تست اضافه شده‌اند. **هیچ تستی توسط پیاده‌ساز اجرا نشده است.**
- Migration فقط در کد تعریف شده است؛ روی DB عملیاتی یا محلی اجرا نشده است.

برای تأیید مالک، پس از دریافت تغییرات، مجموعهٔ چهارماژولی قبلی Stage5/Canonical را به‌علاوهٔ تست‌های Stage6 و Migration اجرا کنید. نتیجهٔ تست مالک باید پیش از بستن G1 ثبت شود.


## بازبینی G1 پس از تست مالک و کشف تکمیلی G2 در مرز واقعی Stage5 بانک — 2026-12-06

### G1 — وضعیت پس از تست مالک

مالک پس از اصلاح import در `src/forecast/canonical_adapter.py` مجموعهٔ هشت‌ماژولی زیر را اجرا کرد:

```powershell
pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_share_history.py src/tests/test_stage5_forecast.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_migration_12_constraints.py src/tests/test_historical_v9_recovery_lineage.py
```

**نتیجهٔ گزارش‌شده توسط مالک: 419 passed in 22.89s.** هیچ تستی توسط ChatGPT یا Agent اجرا نشده است.

بنابراین G1 از حیث تصمیم واحد، پیاده‌سازی کد و مجموعهٔ تست مالک بسته است. این نتیجه شامل اجرای Migration روی دیتابیس نیست؛ Migrationهای 16 (مسیر clean) و 17 (مسیر historical-v9) فقط در کد تعریف شده‌اند و اجرای آن‌ها همچنان gate عملیاتی جداگانه و نیازمند مجوز صریح است. بسته‌شدن G1 به معنی تأیید دیتابیس عملیاتی یا backfill factهای تاریخی نیست.

### G2 — بازبینی اتصال به مصرف‌کنندهٔ واقعی Stage5 بانک

بازبینی هم‌زمان `src/forecast/canonical_adapter.py`، `src/forecast/service.py`، `src/forecast/engine.py`، `src/scripts/seed_data.py` و سند قفل‌شدهٔ `05_Stage5_Forecast_Engine.md` یک شکاف مهم‌تر از صرف نبود approval نشان می‌دهد:

1. Canonical Stage5 adapter فعلی دقیقاً چهار کلید عمومی `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT`, `TOTAL_EQUITY` را اجباری می‌کند.
2. `service.py::_to_context` این کلیدها را به context عمومی `recent_run_rate_revenue`, `recent_operating_profit`, `recent_net_profit`, `forecast_ending_equity` تبدیل می‌کند.
3. اما شاخهٔ واقعی `industry_code == "BANK"` در `ForecastEngine.generate_forecast` از این زنجیرهٔ عمومی Revenue استفاده نمی‌کند. ورودی‌های مستقیم آن شامل `base_nii`, `baseline_nii_growth`, `bank_net_profit_nii_conversion`, `forecast_net_profit`, `beginning_equity`, `forecast_ending_equity`, `npl_ratio`, `nim`, `loan_growth`, `deposit_growth` و weighted shares است.
4. در حالت Canonical، `generate_forecast` وجود `extra_facts` و override مستقل `share_count` را رد می‌کند. در نتیجه caller نمی‌تواند ورودی‌های تخصصی بانک را از مسیر override قدیمی به‌صورت امن وارد کند.
5. سند قفل‌شدهٔ Stage5 نیز برای بانک مسیر تخصصی Loans/Deposits → NII/NIM → Net Profit → EPS → ROE را تعریف کرده است؛ بنابراین نگاشت چهار Metric عمومی به‌تنهایی قرارداد کامل ورودی Canonical بانک نیست.
6. Adapter مستقل Stage6 پنج کلید `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl` دارد؛ این قرارداد Stage6 به‌خودی‌خود Stage5 را تغذیه نمی‌کند و نباید به‌عنوان جایگزین mapping Stage5 تلقی شود.

**نتیجه:** G2 فقط «چهار نامزد Metric بدون approval» نیست. پیش از ساخت approvalهای تولیدی، باید قرارداد Stage5 بانک و ورودی‌های لازم آن به‌صورت کامل با مسیر Canonical تطبیق داده شود. در وضعیت فعلی، حتی اگر چهار اتصال عمومی approval شوند، این کار به‌تنهایی ثابت نمی‌کند که ورودی‌های لازم برای شاخهٔ BANK فراهم شده‌اند.

### تفکیک شواهد و موارد باز

- Seed پایه، نام و value_type چهار Metric عمومی را نشان می‌دهد؛ تعریف کامل حسابداری، دامنهٔ صورت مالی، تلفیقی/انفرادی، ابعاد و اتصال به ورودی‌های بانک را تصویب نمی‌کند.
- اسناد Draft مربوط به فهرست Metricهای تسهیلات/سپرده، نامزدها و تفسیرهای منبعی مفیدی ارائه می‌کنند، اما خودشان صراحتاً پیش‌نویس‌اند و approval تولیدی محسوب نمی‌شوند.
- `NII`، `NIM`، رشد تسهیلات/سپرده، NPL، تبدیل NII به سود خالص، سود خالص قابل انتساب و weighted shares هرکدام semantics و دوره/بُعد/منبع جداگانه می‌خواهند. نباید فرمول، alias یا Metric ID از روی شباهت عنوان ساخته شود.
- `TOTAL_EQUITY` و داده‌های سود خالص می‌توانند بخشی از context بانک باشند، اما بدون قرارداد مصرف‌کننده و مبنای دقیق (از جمله attributable profit برای EPS) کافی نیستند.
- در حال حاضر هیچ کد mapping یا approval تولیدی برای این ورودی‌های Stage5 بانک اضافه نشده است؛ هیچ داده یا DB تغییر نکرده است.

### اقدام فنی بعدی

گام بعدی باید طراحی یک **BANK Stage5 input contract** باشد که برای هر ورودی واقعی Engine این موارد را مشخص کند: نقش ورودی در مدل، Metric/تعریف حسابداری، منبع گزارش و سرستون، temporal basis (INSTANT/DURATION و YTD/STANDALONE)، واحد/ارز/مقیاس، dimensions و selector، صورت انفرادی/تلفیقی، قواعد PIT و approval مستقل. سپس قرارداد باید به Adapter متصل و با تست query→adapter→service→BANK engine اثبات شود.

تا پیش از تکمیل این قرارداد، G2 باز می‌ماند و نباید چهار mapping عمومی فعلی به‌عنوان approval کامل BANK Stage5 معرفی شوند. وضعیت Task019 و داشبورد تغییر نمی‌کند. هیچ Migration یا DB عملیاتی اجرا نشده است.


### G2 — تکمیل crosswalk شواهد منبع برای BANK Stage5 — 2026-12-06

سند فنی `database/reports/DB_DES_011_CANONICAL_BANK_STAGE5_INPUT_CONTRACT_DRAFT.md` با crosswalk واقعی بین کلیدهای Engine و نمونه‌های گزارش بانکی تکمیل شد. شواهد بررسی‌شده:
- Parsian periodic report 3: جدول T01 صورت سود و زیان، T06 تسهیلات و ذخیره، T07 سپرده‌ها، T10 درآمد تسهیلات اعطایی.
- Saman monthly draft catalogues: چهار Metric تسهیلات و چهار Metric سپرده، هر دو محدود به نمونه و هنوز پیش‌نویس.
- Locked Stage5 BANK engine branch: ورودی‌های NII، رشد NII، تبدیل NII به سود خالص، سود خالص Forecast، equity، NPL، NIM، رشد تسهیلات/سپرده و weighted shares.

نتیجه‌های دقیق:
1. نزدیک‌ترین ردیف منبع به NII، Parsian T01/A15 «خالص درآمد تسهیلات و سپرده‌گذاری» است؛ اما A13 شامل اوراق بدهی و A14 فقط هزینه سود سپرده را نام می‌برد. تطبیق A15 با تعریف `base_nii` هنوز اثبات/تصویب نشده است.
2. T06 در نمونه Parsian مقادیر خاکستری را به تفکیک طبقات کیفیت اعتباری در تاریخ جاری دارد؛ جمع مقایسه‌ای J:K خارج از ناحیه خاکستری مجاز است. بنابراین از همین نمونه رشد هم‌مقایسه تسهیلات قابل استخراج نیست. طبقات «سررسید گذشته/معوق/مشکوک‌الوصول» نیز بدون قاعده رسمی، numerator نسبت NPL را تعیین نمی‌کنند.
3. T07 در نمونه Parsian مانده سپرده را در یک تاریخ و به تفکیک انواع سپرده نشان می‌دهد؛ برای رشد سپرده یا میانگین دارایی‌های مولد سود کافی نیست. نرخ متوسط خارج از مرز جدول/سلول‌های استخراج مجاز این نمونه قرار دارد.
4. کاتالوگ Saman برای مانده آغاز/پایان تسهیلات و سپرده‌ها نامزدهای سری زمانی دارد، اما مختص همان نمونه است و تاریخ/علامت/دامنه مقایسه هنوز در بخش‌هایی باز است.
5. هیچ‌یک از منابع بررسی‌شده تعریف کامل NIM (صورت، میانگین دارایی مولد، annualization و دوره)، NII growth، NII-to-net-profit conversion یا سود قابل انتساب EPS را تصویب نمی‌کند.

**تصمیم فنی:** هیچ Metric ID، mapping، فرمول مشتق، approval یا داده‌ای بر اساس این نامزدها ساخته نشد. G2 همچنان باز است. سند DB_DES_011 فقط پیش‌نویس فنی است و cross-bank standard محسوب نمی‌شود.

**گام مهندسی امن پیشنهادی:** تا وقتی قرارداد BANK-specific Stage5 کامل نشده، Canonical Stage5 نباید با چهار کلید عمومی Revenue/Profit/Equity به‌عنوان ورودی کافی برای BANK تلقی شود. گزینهٔ fail-closed در مرز Service/Adapter باید با تست‌های مالک تثبیت شود، بدون تغییر مسیر Legacy. این guard هنوز پیاده‌سازی نشده است. هیچ DB یا Migration اجرا نشده است.
