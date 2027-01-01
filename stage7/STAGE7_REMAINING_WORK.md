# Stage 7 — Code-Derived Remaining Work

**نوع سند:** ممیزی مستقیم کد و برنامهٔ کار باقی‌مانده

**تاریخ ممیزی:** 2027-01-01

**دامنه:** `src/valuation`, `src/forecast`, `src/market`, `src/ingestion/market`, `src/models`, `src/decision`, `src/api`, `src/ui` و تست‌های مستقیم Stage 7/9

**مرجع قرارداد:** `07_Stage7_Valuation.md` و `AMENDMENT-OA1`

**محدودیت اعتبار:** این سند از روی کد فعلی استخراج شده است. وضعیت رسمی Taskها و معیارهای خروج همچنان فقط در `STAGE7_MASTER_WORKING_PACKET.md` معتبر است تا وقتی که این ممیزی به آن سند reconcile شود.

---

## 1. نتیجهٔ اجرایی

هستهٔ محاسبات پایهٔ Stage 7 وجود دارد، اما مسیر ارزش‌گذاری موردنیاز OA1 در production کامل نیست. مهم‌ترین نتیجه‌ها:

- Forward P/E و Fair Value primitive، سناریوهای Bear/Base/Bull و guardهای EPS پیاده شده‌اند.
- انتخاب قیمت بازار در یا پیش از تاریخ تحلیل جلالی، گزارش تاریخ واقعی مشاهده و fail-closed در نبود قیمت پیاده شده است.
- Industry P/E در مسیر فعال Target P/E و ارزیابی نسبی غیرفعال شده است.
- رد precomputed Historical P/E و اعتبارسنجی ساختاری envelope وجود دارد، اما این‌ها جایگزین محاسبهٔ Historical P/E از دادهٔ خام نیستند.
- در مسیر production، Target P/E همیشه با `INSUFFICIENT_DATA` پایان می‌یابد؛ selector فعلی عمداً با `None` فراخوانی می‌شود و target تولیدی ندارد.
- Same-company historical Forward P/E، Historical TTM P/E، قرارداد کامل EPS/TTM و OA1.5 latest-complete fallback در runtime وجود ندارند.
- provenance زمانی واقعی Market شامل publication، availability، first-recorded و version/revision در مدل و query بازار وجود ندارد.
- parameter registry فقط سازوکار versioning است؛ authentic vintage و calibration/validation artifact وجود ندارد.
- Stage 7→9 به‌صورت library handoff وجود دارد، اما coordinator تولیدی از Stage 3/4/5/8 تا Stage 9 و consumer واقعی API/UI وجود ندارد.

**وضعیت نتیجه:** Stage 7 بر اساس کد هنوز `OPEN` است و نباید complete یا production-ready اعلام شود.

---

## 2. قابلیت‌های واقعاً پیاده‌شده

| حوزه | وضعیت کد | شاهد | محدودیت |
|---|---|---|---|
| Forward P/E | `IMPLEMENTED` در سطح فرمول | `src/valuation/models.py::calculate_forward_pe`; `src/valuation/engine.py::calculate_valuation` | به Forecast EPS و price معتبر نیاز دارد |
| Fair Value | `IMPLEMENTED` در سطح primitive و سناریو | `src/valuation/models.py::calculate_forward_pe_fair_value`; `src/valuation/engine.py` | بدون Target P/E معتبر خروجی تهی است |
| Bear/Base/Bull | `IMPLEMENTED` | `src/valuation/engine.py::calculate_valuation` | سناریوها بدون benchmark معتبر fair value ندارند |
| EPS منفی/صفر/sign change guard | `IMPLEMENTED` | `_eps_flags`, `_scenario_sign_change_flags` | فقط guard است؛ قرارداد تاریخی EPS نیست |
| reliability بدون تغییر P/E/Fair Value | `IMPLEMENTED` | `_valuation_confidence`; regressionهای Stage 7 | calibration و reliability تاریخی Stage 7 را ثابت نمی‌کند |
| حذف Industry P/E از مسیر فعال | `IMPLEMENTED` | `_select_target_pe(None)` و `_benchmark_input_provenance` | same-company benchmark هنوز ساخته نشده است |
| latest market price تا تاریخ جلالی | `IMPLEMENTED` | `src/ingestion/market/queries.py::select_market_price_as_of` | publication/availability PIT را ثابت نمی‌کند |
| alert اختلاف تاریخ قیمت | `IMPLEMENTED` | `src/valuation/service.py::calculate_valuation_as_of_jalali` | `ValuationResult.market_price_date` پر نمی‌شود و تاریخ در metadata است |
| رد precomputed P/E | `IMPLEMENTED` به‌عنوان guard | `UnsupportedHistoricalPEInputError` | مسیر raw-source جایگزین هنوز وجود ندارد |
| validation ساختاری Historical P/E envelope | `IMPLEMENTED` به‌عنوان guard | `_validate_historical_pe_observation_envelopes` | envelope `valuation_eligible=False` و authenticated نیست |
| parameter version registry | `PARTIAL` | `src/valuation/parameters.py` | vintage اصیل، evidence تاریخ و calibration موجود نیست |
| Stage 7→9 library handoff | `IMPLEMENTED` در سطح library | `src/decision/service.py::calculate_decision_as_of_jalali` | upstream تولید نمی‌شود و consumer واقعی وجود ندارد |
| عدم persistence خروجی تحلیلی | در مسیر runtime بررسی‌شده `IMPLEMENTED` | `generate_forecast`, `ValuationService`, `DecisionService` | نبود coordinator واقعی همچنان جداگانه باز است |

---

## 3. کارهای اصلی باقی‌مانده، به‌ترتیب dependency

### P0 — قراردادهای لازم پیش از implementation

#### P0.1 — قرارداد کامل EPS و TTM

**وضعیت:** `MISSING / BLOCKING`

کد فعلی:

- `DEFAULT_FACT_METRICS` در `src/forecast/service.py` شامل `EPS` است، اما `_to_context` فقط `REVENUE`, `OPERATING_PROFIT`, `NET_PROFIT` و `TOTAL_EQUITY` را map می‌کند.
- EPS Forecast در `src/forecast/engine.py` از net profit attributable و weighted-average shares ساخته می‌شود؛ این مسیر Historical EPS contract نیست.
- اگر caller attributable بودن سود را اعلام نکند، numerator رد می‌شود و EPS تهی می‌ماند.
- `STAGE5_METRIC_KEYS` در `src/forecast/canonical_adapter.py` شامل EPS نیست.
- `FinancialMetric(metric_code='EPS')` فقط یک metric عمومی است و معنای attributable/consolidated، basic/diluted، unit/scale، period basis و TTM را تعیین نمی‌کند.

**باید مشخص و source-linked شود:**

1. attributable یا consolidated؛
2. basic یا diluted؛
3. unit و scale؛
4. `INSTANT` یا `DURATION`؛
5. `YTD` یا `STANDALONE` و interval کامل؛
6. report/version/publication/restatement lineage؛
7. as-of و comparative selection؛
8. reported TTM یا derivation contract؛
9. numerator و weighted-average-share denominator؛
10. mapping approved برای factهای واقعی، نه فقط schema capability.

**فایل‌های اصلی:**

- `src/models/normalized.py`
- `src/models/canonical.py`
- `src/forecast/canonical_adapter.py`
- `src/forecast/canonical_queries.py`
- `src/forecast/queries.py`
- `src/forecast/service.py`
- `src/forecast/engine.py`

**وابستگی:** تصمیم و artifact مالک برای OD-01.

---

#### P0.2 — قرارداد provenance زمانی Market

**وضعیت:** `MISSING / BLOCKING`

`MarketDaily` فقط trade/Jalali date، source و شناسهٔ row دارد. برای observation واقعی فیلد مستقل زیر وجود ندارد:

- source identity؛
- source version/revision؛
- first-recorded timestamp؛
- publication timestamp؛
- availability timestamp؛
- correction/duplicate semantics در سطح observation.

`MarketDailyCorrection.recorded_at` فقط زمان ثبت correction است و availability اصلی observation نیست.

**باید اضافه یا به‌صورت approved contract تأمین شود:**

- هویت immutable منبع و revision؛
- observation identity؛
- first-recorded/publication/availability مستقل؛
- قواعد correction و duplicate؛
- query و runtime path سازگار با همین contract؛
- حفظ Jalali observation date به‌عنوان observation date، نه availability time.

**فایل‌های اصلی:**

- `src/models/market.py`
- `src/ingestion/market/queries.py`
- مسیر ingestion بازار
- `src/valuation/service.py`

**وابستگی:** تصمیم و artifact مالک برای OD-02 / Task 052.

---

#### P0.3 — Evidence contract برای parameter vintage و benchmark

**وضعیت:** `MISSING / BLOCKING`

`ParameterRegistry` immutable است و selection تاریخ‌دار را بدون evidence contract fail-closed می‌کند، اما موارد زیر وجود ندارد:

- authentic historical parameter vintages؛
- immutable source reference/fingerprint متصل به evidence زمانی؛
- version/revision identity معتبر؛
- effective interval قابل اثبات؛
- first-recorded/publication/availability timestamps؛
- actor/approval/reason برای retroactive dating؛
- calibration/validation artifact شامل input fingerprint، method/version، output، reviewer و threshold مصوب؛
- benchmark P/E source/version/company/period/observation linkage.

`effective_from` تایپی، synthetic test date و hash تنها نباید gate را باز کنند.

**فایل اصلی:**

- `src/valuation/parameters.py`

**وابستگی:** approval رسمی OD-03 و artifactهای واقعی.

---

#### P0.4 — تصمیم رسمی OD-05

**وضعیت:** `MISSING / BLOCKING`

از نظر فنی Path A با سرویس‌های caller-owned Session سازگارتر است، اما برای implementation به این تصمیم‌ها نیاز دارد:

- مجوز product برای analysis endpoint؛
- role/permission؛
- request contract؛
- مالک Session و transaction؛
- propagation `company_id`, `period_id`, cutoff و Jalali analysis date؛
- consumer و مقصد واقعی Stage 9 result.

**وابستگی:** تصمیم رسمی مالک؛ انتخاب فنی به‌تنهایی کافی نیست.

---

### P1 — implementation محاسبات Historical Valuation

#### P1.1 — Historical Forward P/E همان شرکت

**وضعیت:** `MISSING`

در `ValuationResult` سری historical Forward P/E یا assessment مربوط به آن وجود ندارد. `historical_pe_values` رد می‌شود و هیچ raw observation به P/E تبدیل نمی‌شود.

**خروجی لازم:**

- Current Forward P/E؛
- same-company historical Forward P/E series؛
- median/statistics مجاز؛
- relative assessment فقط بر اساس همان شرکت؛
- تاریخ، version و provenance هر observation؛
- عدم استفاده از Industry P/E.

**فایل‌های اصلی:**

- `src/valuation/engine.py`
- `src/valuation/service.py`
- `src/valuation/schema.py`
- query/adapter جدید در مرز دادهٔ خام، پس از تصویب contract

**وابستگی:** P0.1، P0.2، P0.3 و P1.2.

---

#### P1.2 — Historical TTM/Forward P/E از دادهٔ خام

**وضعیت:** `MISSING`

هیچ query فعال برای ترکیب EPS تاریخی، market observation، version و cutoff وجود ندارد. envelope موجود فقط ساختار را validate می‌کند و محاسبه انجام نمی‌دهد.

**باید پیاده شود:**

- enumeration از candidateهای خام؛
- محاسبهٔ runtime P/E؛
- رد numeric P/E مستقل؛
- عدم mixing شرکت، دوره، version یا cutoff ناسازگار؛
- fail-closed در نبود candidate معتبر؛
- گزارش missing inputs دقیق.

**نکته:** derive standalone quarter در `canonical_queries.py` به‌تنهایی TTM EPS Stage 7 نیست و نباید به‌عنوان آن ثبت شود.

---

#### P1.3 — OA1.5 latest-complete selector و fallback

**وضعیت:** `MISSING`

کد فعلی:

- فقط یک `CompanyForecastResult` می‌گیرد؛
- فقط یک current/as-of market price انتخاب می‌کند؛
- candidate set تاریخی ندارد؛
- incomplete جدیدتر را تشخیص نمی‌دهد؛
- fallback به complete قبلی و missing-input list ندارد.

**باید پیاده شود:**

1. candidate contract برای محاسبهٔ واقعی؛
2. انتخاب آخرین مجموعهٔ complete و valid؛
3. fallback به آخرین مجموعهٔ کامل قبلی؛
4. هشدار incomplete بودن مجموعهٔ جدیدتر؛
5. فهرست دقیق missing inputs؛
6. fail-closed در نبود هر مجموعهٔ کامل؛
7. عدم pairing EPS با price قبل از availability EPS؛
8. حفظ company/period/source/version/cutoff identity.

**وابستگی:** P0.1 و P0.2 و P1.2.

---

### P2 — مسیر production تا Stage 9

#### P2.1 — coordinator واقعی

**وضعیت:** `MISSING`

سرویس‌های زیر به‌صورت جداگانه وجود دارند:

- `generate_forecast`؛
- `analyze_market_as_of_jalali`؛
- `calculate_valuation_as_of_jalali`؛
- `calculate_decision_as_of_jalali`.

اما caller تولیدی که Stage 3 → 4 → 5 → 8 → 7 → 9 را بسازد و به هم متصل کند وجود ندارد. `calculate_decision_as_of_jalali` ورودی‌های Forecast، Fundamental و Market آماده را می‌گیرد و آن‌ها را تولید نمی‌کند.

**باید پیاده شود:**

- coordinator در API/Application Service؛
- یک request-scoped Session مشترک؛
- مالکیت transaction روشن؛
- propagation یکسان company/period/cutoff؛
- اجرای واقعی مراحل upstream؛
- runtime-only result؛
- عدم persistence خروجی تحلیلی.

**فایل‌های مرتبط:**

- `src/forecast/service.py`
- `src/market/service.py`
- `src/valuation/service.py`
- `src/decision/service.py`
- `src/api/app.py`
- `src/api/dependencies.py`

**وابستگی:** P0.4.

---

#### P2.2 — API/UI consumer واقعی

**وضعیت:** `MISSING`

`src/api/app.py` routeهای auth/company/ingestion/codal/market-extraction/diagnostics را register می‌کند، اما route تحلیل/valuation/decision ندارد. `src/ui/application.py` نیز consumer یا dashboard Stage 7/9 ندارد.

**باید پیاده شود:**

- endpoint مجاز و permission contract؛
- request schema برای company/period/cutoff؛
- نمایش یا مصرف runtime result؛
- error/fail-closed presentation؛
- عدم ذخیره در جداول analytical output.

**وابستگی:** P2.1 و approval محصول OD-05.

---

### P3 — regression و acceptance

#### P3.1 — تست‌های source-backed Historical Valuation

**وضعیت:** `MISSING`

تست‌های فعلی عمدتاً این موارد را پوشش می‌دهند:

- فرمول‌های پایه؛
- guardهای precomputed P/E؛
- envelope structural validation؛
- market latest-price و date alert؛
- parameter fail-closed؛
- library handoff با upstream آماده یا fixture synthetic.

تست source-backed برای موارد زیر وجود ندارد:

- EPS semantic mapping واقعی؛
- TTM derivation/reporting؛
- raw EPS + market candidate calculation؛
- OA1.5 fallback؛
- exact missing-input list؛
- authenticated temporal provenance؛
- production coordinator؛
- API/UI consumer واقعی.

**تست‌ها باید پس از implementation و توسط مالک اجرا شوند.**

---

#### P3.2 — بازبینی نهایی Engine و exit criteria

**وضعیت:** `BLOCKED تا P1 و P2`

بازبینی فعلی Engine فقط می‌تواند پس از تعیین تکلیف قراردادها و implementationهای اصلی به‌عنوان final review انجام شود. سبز بودن تست‌های فعلی، guardهای structural یا گزارش‌های تاریخی جایگزین این بازبینی نیست.

---

## 4. یافته‌های مجاور که باید هنگام integration بررسی شوند

این موارد blocker اصلی Historical P/E نیستند، اما در مسیر production باید جداگانه بررسی شوند:

1. `ValuationResult.market_price_date` در service مقداردهی نمی‌شود و تاریخ واقعی فقط در metadata باقی می‌ماند.
2. `DecisionEngine` به `relative_strength_state` نگاه می‌کند، درحالی‌که `MarketSignalResult` فیلدهای `relative_strength_industry` و `relative_strength_market` دارد؛ propagation این داده در Stage 9 باید تعیین تکلیف شود.
3. برخی thresholdهای Stage 9 در constants خود `decision/engine.py` هستند و به Stage 7 parameter registry متصل نیستند؛ scope این مورد باید قبل از ادعای versioned production behavior روشن شود.
4. تست `test_stage789_service_interface.py` صراحتاً handoff library را تست می‌کند، نه production E2E؛ نباید به‌عنوان E2E گزارش شود.

---

## 5. ترتیب پیشنهادی اجرای واقعی

```text
P0.1 EPS/TTM contract
  → P0.2 Market temporal provenance
  → P0.3 Evidence/vintage/calibration contract
  → P0.4 OD-05 product and orchestration approval
  → P1.2 raw Historical P/E candidate calculation
  → P1.3 OA1.5 latest-complete selector/fallback
  → P1.1 same-company Forward P/E and Target P/E integration
  → P2.1 production coordinator
  → P2.2 API/UI consumer
  → P3.1 owner regression
  → P3.2 final Engine/Stage exit review
```

هیچ implementationی نباید قبل از فراهم‌شدن contract مربوط به همان بخش با حدس تکمیل شود. اگر هر contract ناقص یا متناقض باشد، همان بخش باید fail-closed باقی بماند.

---

## 6. مرز شواهد و عملیات انجام‌نشده

- این ممیزی فقط از روی فایل‌های کد و تست خوانده‌شده انجام شد.
- هیچ تستی اجرا نشد.
- هیچ migration یا عملیات دیتابیس انجام نشد.
- هیچ درخواست زنده به market provider ارسال نشد.
- هیچ Git operation انجام نشد.
- هیچ فایل source یا test تغییر نکرد.
- `WORKFLOW_RULES.md` و `STAGE7_MASTER_WORKING_PACKET.md` در این ممیزی تغییر نکردند.

## 7. جمع‌بندی نهایی

کد Stage 7 دارای پایهٔ محاسباتی و guardهای مهم است، اما work باقی‌ماندهٔ واقعی این‌هاست:

1. EPS/TTM contract و source mapping؛
2. market temporal provenance؛
3. evidence-backed parameter vintages و calibration؛
4. Historical Forward/TTM P/E از raw observations؛
5. OA1.5 complete-input selection و fallback؛
6. Target P/E و relative assessment همان شرکت؛
7. production coordinator تا Stage 9؛
8. API/UI consumer؛
9. regression source-backed و final exit review.

تا بسته‌شدن این موارد، `INSUFFICIENT_DATA` در Target P/E یک رفتار fail-closed است، نه نشانهٔ تکمیل valuation.
