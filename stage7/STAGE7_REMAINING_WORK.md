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
| تاریخ واقعی observation و alert اختلاف تاریخ | `IMPLEMENTED` | `ValuationResult.market_price_jalali_date`; `src/valuation/service.py::calculate_valuation_as_of_jalali` | فیلد Gregorian قدیمی `market_price_date` جدا و بدون حدس باقی می‌ماند؛ تاریخ جلالی typed و در metadata هم حفظ می‌شود |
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

1. `ValuationResult.market_price_date` همچنان مقداردهی نمی‌شود؛ پس از S7-INDEPENDENT-IMPLEMENTATION-WAVE-2 تاریخ واقعی در `market_price_jalali_date` typed و در metadata حفظ می‌شود، بدون تبدیل Gregorian.
2. مورد قبلی propagation در Stage 9 با S7-INDEPENDENT-IMPLEMENTATION-WAVE-2 رفع شد: دو فیلد `relative_strength_industry` و `relative_strength_market` جداگانه منتقل می‌شوند و `relative_strength_state` تا تصویب aggregate canonical، `INSUFFICIENT_DATA` باقی می‌ماند.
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

---

## 14. Independent implementation execution — S7-INDEPENDENT-FIX-001 — 2027-01-01

### Scope and rationale

این اصلاح مستقل از Owner Implementation Packet و از یک contract موجود در Stage 7 Spec استفاده می‌کند: `current_price` خروجی Valuation باید همان قیمت معتبر مورد استفاده در محاسبه باشد. کد قبل از اصلاح، قیمت نامعتبر را برای محاسبات داخلی به `None` تبدیل می‌کرد، اما در `ValuationResult.current_price` مقدار خام نامعتبر را دوباره قرار می‌داد؛ بنابراین output contract می‌توانست قیمت صفر/منفی/غیرمتناهی را گزارش کند، درحالی‌که P/E و margin آن را invalid می‌دانستند.

### Changed files

- `src/valuation/engine.py`
  - `ValuationEngine.calculate_valuation`: خروجی `ValuationResult.current_price` اکنون از مقدار sanitized `price` استفاده می‌کند.
- `src/tests/test_stage7_valuation.py`
  - regressionهای قیمت صفر و منفی و non-finite اکنون صریحاً `current_price is None` را pin می‌کنند.

### Acceptance chain

`Stage 7 output contract §7/§69 → sanitized price in calculate_valuation → ValuationResult.current_price → regression assertions`

این اصلاح Historical P/E، EPS/TTM، OA1.5 یا full PIT را پیاده نمی‌کند و blockerهای آن حوزه‌ها همچنان پابرجا هستند.

### Test handoff

Agent تست اجرا نکرد. مالک فرمان زیر را اجرا کرد:

```powershell
.\\.venv\\Scripts\\python.exe -m pytest src\\tests\\test_stage7_valuation.py -q
```

**Owner result:** `177 passed in 4.28s`.

این نتیجه فقط scope فایل `test_stage7_valuation.py` را پوشش می‌دهد؛ full suite، source-backed Historical Valuation، full PIT، production E2E یا Stage 7 closure را اثبات نمی‌کند.

### Checklist reconciliation

- P3.1 / source-backed regression: `[!] BLOCKED` باقی می‌ماند؛ regression مستقل و owner result این scope ثبت شد (`177 passed in 4.28s`)، اما source-backed Historical Valuation suite و پوشش کامل owner موجود نیست.
- P3.2 / final Engine and Stage exit: `[!] BLOCKED` باقی می‌ماند؛ این اصلاح final review یا exit criteria را نمی‌بندد.
- P1/P2 checklistها: بدون تغییر؛ blockerهای EPS/TTM، Market provenance، OD-03، OD-05 و Historical P/E باقی هستند.

### Official status boundary

- این اصلاح یک independent code fix است و status رسمی Master Packet را تغییر نمی‌دهد.
- Stage 7 همچنان `OPEN` است.
- `WORKFLOW_RULES.md` و `stage7/STAGE7_MASTER_WORKING_PACKET.md` تغییر نکرده‌اند.
- تست اجرا نشده؛ migration، database operation، provider request و Git operation انجام نشده است.

### Execution log

| Date | Prompt ID | New evidence | Selected task | Outcome | Files changed | Tests | Blockers | Next action |
|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | `S7-INDEPENDENT-FIX-001` | contract موجود Stage 7 و defect قابل‌اثبات در output sanitization | P3.1 narrow regression / Engine output fix | `IMPLEMENTED / OWNER_VERIFIED` | `src/valuation/engine.py`, `src/tests/test_stage7_valuation.py`, همین report | Owner: `177 passed in 4.28s` | Historical P/E، EPS/TTM، OA1.5، PIT، OD-05 | اجرای source-backed work پس از فراهم‌شدن contractهای لازم |

---

## 8. Persistent progress checklist

این checklist باید پس از هر اجرای prompt در همین فایل reconcile شود. تاریخچهٔ اجراها نباید overwrite شود.

### Legend

- `[ ]` — `NOT_STARTED / OPEN`
- `[~]` — `PARTIAL`
- `[x]` — `DONE` با evidence کامل و قابل‌بررسی
- `[!]` — `BLOCKED` به‌علت dependency، تصمیم، قرارداد یا artifact مفقود
- `[-]` — `CANCELLED / NOT_APPLICABLE` با دلیل ثبت‌شده

### P0 — contracts and owner gates

#### P0.1 / `023 · S7-T014` — EPS and TTM contract — **[!] BLOCKED**

- [!] owner-approved EPS semantic identity: attributable/consolidated و basic/diluted
- [!] approved unit, scale, temporal type و YTD/standalone interval
- [!] source/report/version/publication/restatement/as-of lineage
- [!] reported TTM یا derivation contract با numerator و weighted-average-share denominator
- [ ] source-backed query/adapter برای factهای approved
- [ ] owner verification command و result

#### P0.2 / `052 · S7-T024` — Market temporal provenance — **[!] BLOCKED**

- [!] source identity و version/revision contract
- [!] observation identity و first-recorded/publication/availability timestamps
- [!] correction/duplicate semantics
- [ ] model/ingestion fields و runtime query سازگار
- [ ] valuation historical selection بر اساس availability، نه فقط observation date
- [ ] owner verification command و result

#### P0.3 / `029 · S7-T007` — Evidence, parameter vintage and calibration — **[!] BLOCKED**

- [!] approved evidence-acceptance contract
- [!] authentic historical parameter vintages با source-linked timeline
- [!] retroactive dating approval/reason
- [!] reproducible calibration/validation artifact با input fingerprint، method/version، output، reviewer و threshold
- [ ] runtime effective-date validation و anti-backdating
- [ ] owner verification command و result

#### P0.4 / `OD-05` — Product and orchestration approval — **[!] BLOCKED**

- [!] product approval برای analysis endpoint
- [!] role/permission و request contract
- [!] Session/transaction owner
- [!] company/period/cutoff propagation contract
- [!] Stage 9 destination/consumer
- [ ] formal decision recorded by owner

### P1 — historical valuation implementation

#### P1.2 / `023+024+027` — Raw Historical P/E calculation — **[!] BLOCKED**

- [!] approved EPS and market temporal contracts
- [ ] candidate enumeration from raw source observations
- [ ] runtime TTM/Forward P/E derivation
- [ ] rejection of independent numeric P/E input
- [ ] company/period/version/cutoff compatibility checks
- [ ] fail-closed missing-input report
- [ ] source-backed regression and owner result

#### P1.3 / `024 · S7-T015` — OA1.5 latest-complete selector/fallback — **[!] BLOCKED**

- [!] calculation-specific completeness contract
- [ ] latest complete and valid candidate selection
- [ ] fallback to latest earlier complete candidate
- [ ] incomplete-newer warning
- [ ] exact missing-input list
- [ ] no cross-company/cross-period/cross-version mixing
- [ ] fallback regression and owner result

#### P1.1 / `022 · S7-T013` — Same-company historical Forward P/E — **[!] BLOCKED**

- [!] valid raw historical candidates and temporal provenance
- [ ] current Forward P/E separated from historical Forward P/E series
- [ ] supported median/statistics
- [ ] same-company-only relative assessment
- [ ] Target P/E integration without Industry fallback
- [ ] provenance in output and owner regression

### P2 — production path

#### P2.1 / `020+032+036+043` — Production coordinator to Stage 9 — **[!] BLOCKED**

- [!] OD-05 product and ownership approval
- [ ] request-scoped shared Session
- [ ] transaction lifecycle and error policy
- [ ] real Stage 3 → 4 → 5 → 8 → 7 → 9 orchestration
- [ ] identity/cutoff propagation
- [ ] runtime-only output
- [ ] production integration test and owner result

#### P2.2 / `020+032+036+043` — API/UI consumer — **[!] BLOCKED**

- [!] approved endpoint, permission and request contract
- [ ] API route/schema
- [ ] UI/dashboard consumer
- [ ] fail-closed error presentation
- [ ] no analytical-output persistence
- [ ] consumer verification and owner result

### P3 — regression and closure

#### P3.1 / `021+037` — Source-backed regression and owner verification — **[!] BLOCKED**

- [!] implementation scope complete
- [ ] EPS/TTM source-backed tests
- [ ] raw Historical P/E tests
- [ ] OA1.5 fallback and missing-input tests
- [ ] temporal provenance tests
- [ ] coordinator/API/UI tests
- [ ] owner reports exact pass/fail/skip/warning counts

#### P3.2 / `033+034+038+039+040–047` — Final Engine and Stage exit — **[!] BLOCKED**

- [!] P1 and P2 dependencies complete
- [ ] final `src/valuation/engine.py` review
- [ ] exit criteria `040–047` individually classified with evidence
- [ ] final owner test evidence
- [ ] no unresolved critical blocker without decision
- [ ] Stage 7 closure decision by ChatGPT

---

## 9. Mandatory update protocol

هر اجرای `STAGE7_PROGRESS_EXECUTION_PROMPT.md` باید این فایل را به‌روزرسانی کند؛ حتی اگر نتیجه فقط `NO_NEW_EVIDENCE` باشد.

حداقل بخش‌های لازم برای هر execution update:

1. `New-input notice`
2. `Task 1 — Delta checkpoint`
3. `Task 2 — Checklist reconciliation`
4. `Task 3 — Dependency disposition`
5. `Task 4 — Implementation/audit result`
6. `Owner handoff`
7. `Official status boundary`
8. `Files changed`
9. `Tests and out-of-scope operations`
10. `Execution log`

هیچ checklist item بدون مسیر evidence و توضیح limitation به `[x]` تبدیل نشود. وضعیت این checklist جایگزین status رسمی Master Packet نیست.

## 10. Execution log

| Date | Prompt ID | New evidence | Selected task | Outcome | Files changed | Tests | Blockers | Next action |
|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | `CODE-AUDIT-2027-01-01` | ممیزی مستقیم کد؛ owner decision یا artifact جدید ارائه نشد | هیچ task dependency-clearedی انتخاب نشد | `NO_NEW_EVIDENCE`; `NO_DEPENDENCY_CLEARED_TASK` | فقط همین report در آن ممیزی ساخته شد | `NOT RUN` | EPS/TTM، Market provenance، OD-03 و OD-05 | اجرای `S7-PROGRESS-CONTINUATION-V1` فقط پس از delta معتبر یا برای ثبت fail-closed جدید |

## 11. Official status boundary

- این report وضعیت رسمی Taskها را تغییر نمی‌دهد.
- مرجع رسمی status و exit criteria همچنان `stage7/STAGE7_MASTER_WORKING_PACKET.md` است.
- Stage 7 بر اساس ممیزی فعلی `OPEN` است.
- هر prompt بعدی باید این report را update کند؛ report بدون execution log معتبر نیست.


## 12. Execution update — S7-PROGRESS-CONTINUATION-V1 — 2027-01-01

### New-input notice
- تنها ورودی همراه این اجرا، فایل prompt7.md است: دستور اجرای همین checkpoint؛ تصمیم مالک، قرارداد مصوب یا artifact منبع‌اصیل جدید همراه آن ارائه نشد.
- فایل‌های الزامی این prompt، از جمله stage7/STAGE7_PROGRESS_EXECUTION_PROMPT.md، برای اجرای دستور بازبینی شدند. ورودی اجرایی جدید محسوب نمی‌شوند و مدرک بازشدن gate نیستند.

### Task 1 — Delta checkpoint
- Baseline: آخرین ردیف Execution log پیش از این اجرا، CODE-AUDIT-2027-01-01 در بخش 10 همین گزارش.
- نتیجه: NO_NEW_EVIDENCE.
- فایل‌های source و test الزامی خوانده شدند؛ زمان تغییر ثبت‌شدهٔ آن‌ها حداکثر 2026-12-30 است و از checkpoint گزارش در 2027-01-01 12:30 UTC جدیدتر نیست. هیچ owner decision یا artifact جدیدی در ورودی این اجرا نبود.

| Evidence item | Category | Affected checklist/task | Authenticity | New progress? | Disposition |
|---|---|---|---|---|---|
| prompt7.md همراه این اجرا | HISTORICAL_OR_DUPLICATE_EVIDENCE (دستور اجرا، نه تصمیم/مدرک فنی) | همهٔ checklistها؛ به‌تنهایی هیچ‌کدام | ورودی دستور قابل‌شناسایی؛ فاقد قرارداد یا دادهٔ منبع | خیر | برای اجرای workflow استفاده شد؛ gate باز نمی‌کند |
| Owner decision یا artifact جدید | NO_NEW_EVIDENCE | P0.1–P3.2 | در این اجرا ارائه نشد | خیر | هیچ status یا sub-item تغییر نکرد |
| Code/test delta پس از baseline | NO_NEW_EVIDENCE | P0.1–P3.2 | در فایل‌های الزامی delta تازه‌ای مشاهده نشد؛ timestampها همگی قدیمی‌تر از checkpoint هستند | خیر | هیچ source/test تغییری نکرد |

### Current checklist
وضعیت قبلی و فعلی checklist محلی این گزارش برای همهٔ موارد زیر یکسان است؛ هیچ sub-item با evidence این اجرا قابل تغییر نبود. این وضعیت‌ها جایگزین status رسمی Master Packet نیستند.

| Checklist item | Previous | Current | Evidence/disposition |
|---|---|---|---|
| P0.1 / 023 · S7-T014 — EPS and TTM contract | [!] BLOCKED | [!] BLOCKED | قرارداد و mapping منبع‌پیوندخوردهٔ مالک ارائه نشد |
| P0.2 / 052 · S7-T024 — Market temporal provenance | [!] BLOCKED | [!] BLOCKED | artifact واقعی publication/availability/first-recorded ارائه نشد |
| P0.3 / 029 · S7-T007 — Evidence, parameter vintage and calibration | [!] BLOCKED | [!] BLOCKED | artifactهای vintage و calibration معتبر ارائه نشد؛ Master Packet مقدار رسمی 4/8 PARTIAL را نگه می‌دارد |
| P0.4 / OD-05 — Product and orchestration approval | [!] BLOCKED | [!] BLOCKED | تصمیم رسمی permission/consumer/Session ownership ارائه نشد |
| P1.2 / 023+024+027 — Raw Historical P/E calculation | [!] BLOCKED | [!] BLOCKED | وابستگی‌های EPS و market contract همچنان بازند |
| P1.3 / 024 · S7-T015 — OA1.5 latest-complete selector and fallback | [!] BLOCKED | [!] BLOCKED | completeness و temporal pairing contract همچنان بازند |
| P1.1 / 022 · S7-T013 — Same-company historical Forward P/E and Target P/E | [!] BLOCKED | [!] BLOCKED | candidate معتبر و provenance لازم فراهم نیست |
| P2.1 / 020+032+036+043 — Production coordinator to Stage 9 | [!] BLOCKED | [!] BLOCKED | OD-05 و مسیر واقعی production بازند |
| P2.2 / 020+032+036+043 — API/UI consumer | [!] BLOCKED | [!] BLOCKED | approval و coordinator وابسته فراهم نیستند |
| P3.1 / 021+037 — Source-backed regression and owner verification | [!] BLOCKED | [!] BLOCKED | implementation وابسته و نتیجهٔ تست مالک موجود نیست |
| P3.2 / 033+034+038+039+040–047 — Final Engine and Stage exit | [!] BLOCKED | [!] BLOCKED | dependencyهای P1/P2 و شواهد خروج تکمیل نشده‌اند |

### Task 2 — Checklist reconciliation
- Reconciliation انجام شد: همهٔ 11 مورد بدون تغییر باقی ماندند؛ هیچ status رسمی در Master Packet تغییر نکرد.
- جزئیات و محدودیت‌های قبلی هر sub-item حفظ شد. شواهد قدیمی Master Packet و Wave Report به‌عنوان پیشرفت این اجرا حساب نشدند.

### Task 3 — Dependency disposition
- اولین گزینهٔ بررسی‌شده P0.1 است؛ قرارداد/تصمیم و artifact معتبر EPS/TTM در این اجرا فراهم نشد.
- گزینه‌های بعدی نیز با evidence جدید باز نشدند. نتیجه: NO_DEPENDENCY_CLEARED_TASK؛ task انتخاب‌شده: هیچ‌کدام.

### Task 4 — Implementation/audit result
- اجرا نشد، چون Task 3 dependency-cleared task نداشت.
- هیچ contract جدید، تغییر source/test یا فرمان owner test برای task جدید مجاز/لازم نشد.

### Owner handoff
برای بازکردن اولین gate، مالک باید قرارداد EPS/TTM و mapping مصوب به factهای واقعی را همراه source/report/version و lineage زمانی ارائه کند. برای gateهای بعدی، artifactهای market availability، evidence contract و vintage/calibration واقعی برای OD-03، و تصمیم رسمی OD-05 شامل permission، مالکیت Session/transaction و مقصد Stage 9 لازم‌اند. هیچ تست اجرا نشده است؛ فرمان owner برای scopeی که هنوز contract آن تصویب نشده تعیین نمی‌شود.

### Official status boundary
- gate جدیدی باز نشد؛ dependency-cleared task پیدا نشد؛ کد/تست تغییر نکرد.
- Stage 7 همچنان OPEN است؛ evidence رسمی برای بستن Stage ارائه نشد.
- Master Packet و WORKFLOW_RULES.md تغییر نکردند؛ status رسمی فقط در Master Packet تعیین می‌شود.

### Files changed
- فقط stage7/STAGE7_REMAINING_WORK.md برای ثبت نتیجهٔ همین اجرا.

### Tests and out-of-scope operations
- تست: NOT RUN، مطابق دستور؛ هیچ نتیجه‌ای PASS تلقی نشده است.
- migration، اتصال/بازرسی database، درخواست به market provider و عملیات Git انجام نشد.
- هیچ فایل source یا test تغییر نکرد.

### Execution log
| Date | Prompt ID | New evidence | Selected task | Outcome | Files changed | Tests | Blockers | Next action |
|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | S7-PROGRESS-CONTINUATION-V1 | NO_NEW_EVIDENCE | هیچ‌کدام — NO_DEPENDENCY_CLEARED_TASK | checklist بدون تغییر؛ بدون implementation | فقط همین report | NOT RUN | EPS/TTM؛ Market provenance؛ OD-03 evidence/vintage/calibration؛ OD-05 | پس از ارائهٔ قرارداد/artifact معتبر مالک، همین checkpoint را اجرا و اولین gate بازشده را بررسی کن |

## 13. Implementation execution — S7-IMPLEMENTATION-WAVE-1 — 2027-01-01

### Implementation-input notice
- ورودی این اجرا `prompt7.md` بود. هیچ Owner Implementation Packet یا artifact همراهی که قراردادهای approved و source-linked EPS/TTM، market temporal provenance، completeness/fallback و evidence eligibility را تعریف کند ارائه نشد.
- شواهد گزارش‌شده در این سند نیز کمبودهای پیشین را تأیید می‌کنند؛ گزارش‌ها و قراردادهای عمومی موجود جایگزین packet صریح و مصوب این اجرا نیستند.
- گیت پیش از خواندن یا تغییر source/test بسته شد. مطابق prompt، به‌دلیل عدم مجوز implementation، فایل‌های پیاده‌سازی لازم برای شروع کدنویسی بررسی نشدند.

### Implementation gate result
**`BLOCKED / NO_IMPLEMENTATION`** — پیش‌شرط قطعی Owner Implementation Packet کامل نیست. هیچ کد یا تستی تغییر نکرد.

موارد مشخصِ مفقود یا تأییدنشده در packet:
- **EPS/TTM:** تصمیم attributable/consolidated و basic/diluted؛ metric identity و mapping به fact واقعی؛ unit/scale؛ INSTANT/DURATION؛ YTD/STANDALONE و interval؛ report/version/publication/restatement lineage؛ as-of/comparative selection؛ reported TTM یا formula با numerator و weighted-average-share denominator؛ semantics مربوط به missing/null/estimated/rejected.
- **Market temporal:** source identity و version/revision؛ observation identity/date؛ first-recorded، publication و availability مستقل با field/runtime source؛ correction/duplicate semantics؛ و منع صریح استنتاج availability از trade/observation date یا ingestion time.
- **Candidate/completeness:** تعریف دقیق valid/complete، required inputs، compatibility key، ترتیب latest، fallback، واژگان دقیق missing-input، warning codeهای مصوب و رفتار fail-closed.
- **Evidence/eligibility:** immutable reference/fingerprint، version/revision، effective interval، temporal linkage، authenticity/eligibility rules و جداسازی اعتبار ساختاری از احراز اصالت و eligibility.

### Task status and checklist reconciliation
وضعیت قبل و بعد برای همهٔ Taskهای این prompt بدون تغییر است؛ هیچ checklistی با حدس تکمیل نشد.

| Task | Before | After | Checklist delta / evidence | Limitation |
|---|---|---|---|---|
| Task 1 — source contract boundary | BLOCKED | BLOCKED | بدون تغییر؛ packet و field-to-source mapping تأییدشده ارائه نشد | اعتبار ساختاری به‌تنهایی authenticity یا eligibility را اثبات نمی‌کند |
| Task 2 — raw Historical EPS/TTM and P/E | BLOCKED | BLOCKED | بدون تغییر؛ قرارداد EPS/TTM و market temporal منبع‌پیوندخورده موجود نیست | محاسبه یا pairing معتبر از ورودی‌های فعلی قابل استنتاج نیست |
| Task 3 — OA1.5 selection/fallback | BLOCKED | BLOCKED | بدون تغییر؛ completeness، ordering، fallback، missing vocabulary و warning code مصوب ارائه نشد | هیچ رفتار selector یا کد هشدار حدس زده نمی‌شود |
| Task 4 — same-company Forward P/E and Target P/E | BLOCKED | BLOCKED | بدون تغییر؛ زنجیرهٔ تاریخی واجد شرایط و evidence eligibility موجود نیست | Target P/E و assessment باید fail-closed بمانند؛ Industry ورودی جایگزین نیست |
| Task 5 — owner test handoff | NOT STARTED | NOT STARTED | تستی اضافه یا اجرا نشد چون implementation مجاز نشد | فرمان تستِ تغییرات این اجرا وجود ندارد؛ `NOT RUN` به معنی PASS نیست |
| Task 6 — implementation report | PENDING | COMPLETE (report update only) | همین نتیجه و محدودیت‌ها در گزارش و execution log ثبت شد | به‌روزرسانی گزارش gate را باز نمی‌کند و status رسمی را عوض نمی‌کند |

### Files changed
- فقط `stage7/STAGE7_REMAINING_WORK.md`، برای ثبت outcome اجباری این اجرا.
- هیچ فایل source یا test تغییر نکرد.

### Tests added and owner commands
- تست جدیدی اضافه نشد و هیچ تستی اجرا نشد (`NOT RUN`).
- چون implementation انجام نشد، فرمان owner برای کد تغییرکرده‌ای وجود ندارد. پس از ارائه و تصویب packet، فرمان باید دقیقاً بر اساس فایل‌های واقعی تغییرکرده تعیین شود.
- هیچ خروجی warning/missing-input از runtime تولید نشده؛ واژگان و codeهای آن منتظر قرارداد مصوب هستند.
- هر fixture احتمالی آینده فقط رفتار کد را می‌سنجد و به‌تنهایی authenticity یا point-in-time evidence را اثبات نمی‌کند.

### Owner handoff
برای بازکردن گیت، Owner Implementation Packet کامل و source-linked را همراه همین اجرا ارائه کند: قرارداد EPS/TTM و mapping واقعی، قرارداد زمانی Market با timestampهای مستقل و correction semantics، قواعد completeness/ordering/fallback و vocabulary مصوب، و قرارداد evidence/authenticity/eligibility. پس از آن implementation و regressionها قابل انجام‌اند؛ مالک باید فرمان‌های scope‌دار تست را اجرا کند و نتیجهٔ واقعی را گزارش دهد.

### Official status boundary
- نتیجهٔ این اجرا فقط `BLOCKED / NO_IMPLEMENTATION` است؛ هیچ Task رسمی بسته یا بازنشانی نشد.
- `stage7/STAGE7_MASTER_WORKING_PACKET.md` و `WORKFLOW_RULES.md` تغییر نکردند. مرجع status رسمی همچنان Master Packet است.
- Stage 7 همچنان `OPEN` است؛ این گزارش execution status رسمی را تعیین نمی‌کند.

### Execution log
| Date | Prompt ID | New evidence | Selected task | Outcome | Files changed | Tests | Blockers | Next action |
|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | `S7-IMPLEMENTATION-WAVE-1` | فقط prompt7.md؛ Owner Implementation Packet یا artifact مصوب همراه اجرا ارائه نشد | Taskهای 1–4 اجرا نشدند؛ Task 6 گزارش را ثبت کرد | `BLOCKED / NO_IMPLEMENTATION` | فقط همین report | `NOT RUN`; تستی اضافه نشد | قراردادهای کامل EPS/TTM، Market temporal، candidate/completeness و evidence/eligibility | پس از ارائهٔ packet کامل و source-linked، گیت را دوباره ارزیابی و implementation مجاز را انجام بده |

## 15. Implementation execution — S7-INDEPENDENT-IMPLEMENTATION-WAVE-2 — 2027-01-01

### Implementation-input notice
- فایل‌های الزامی prompt7.md پیش از تغییر خوانده شدند.
- یک فایل خارج از فهرست اولیه نیز بررسی شد: `src/decision/service.py`؛ دلیل فنی: تعیین مرز واقعی `calculate_decision_as_of_jalali` برای regression handoff در Task 4 و اطمینان از اینکه تست مسیر library/service موجود را پوشش می‌دهد، نه coordinator تولیدی.

### Task outcomes (before → after)
| Task | Before | After | Evidence |
|---|---|---|---|
| Task 1 — Typed Jalali market-price date | تاریخ observation فقط در metadata بود | `IMPLEMENTED` | `ValuationResult.market_price_jalali_date` از `observation.source_jalali_date` پر می‌شود؛ تست‌های same-day، stale-date و مسیر واقعی service آن را pin می‌کنند؛ no-price همچنان exception/fail-closed است. |
| Task 2 — Preserve relative-strength dimensions | دو مقدار Stage 8 به Stage 9 منتقل نمی‌شدند؛ legacy state از فیلد ناموجود خوانده می‌شد | `IMPLEMENTED` | هر دو مقدار مستقل در schema و `evidence_summary` حفظ می‌شوند؛ `relative_strength_state` به `INSUFFICIENT_DATA` باقی می‌ماند و هیچ aggregate یا precedence جدیدی ساخته نشده است. |
| Task 3 — Valuation output integrity regression | sanitized `current_price` در کد بود؛ assertionهای خروجی برای همهٔ حالت‌های لازم کامل نبودند | `IMPLEMENTED` | تست valid price مقدار دقیق `1000.0` را pin می‌کند؛ صفر، منفی، NaN، Infinity و out-of-range خروجی price/P-E/margin را fail-closed نگه می‌دارند و fair value مستقل از price در تست مجاز باقی می‌ماند. |
| Task 4 — Real service-handoff regression | مسیر library/service واقعی موجود بود اما fieldهای تازه را بررسی نمی‌کرد | `IMPLEMENTED` | `test_real_service_path_preserves_stage5_eps_and_market_provenance` مسیر واقعی DB-backed Stage 7 → Stage 9 را برای تاریخ typed، alert stale و دو dimension جداگانه می‌خواند؛ این تست production coordinator یا E2E را اثبات نمی‌کند. |
| Task 5 — Owner handoff and execution report | گزارش این موج وجود نداشت | `OWNER_TEST_PENDING` | این بخش و ردیف Execution log اضافه شدند؛ فرمان مالک ثبت شد؛ اجرای آن باقی است (`NOT RUN`). |

### Changed files and symbols
- `src/valuation/schema.py` — `ValuationResult.market_price_jalali_date: Optional[Tuple[int, int, int]]`.
- `src/valuation/service.py` — انتقال `observation.source_jalali_date` به field typed و جلوگیری از override آن از optionهای caller.
- `src/decision/schema.py` — فیلدهای `relative_strength_industry` و `relative_strength_market`.
- `src/decision/engine.py` — انتقال مستقیم دو مقدار و ثبت جداگانه در `evidence_summary`؛ legacy aggregate همچنان fail-closed است.
- `src/tests/test_stage7_valuation.py` — regression تاریخ مشاهده و output integrity قیمت.
- `src/tests/test_stage789_service_interface.py` — regression handoff واقعی service/engine و حفظ مستقل دو مقدار.
- `src/tests/test_stage9_decision.py` — regression schema/engine برای دو مقدار متفاوت و legacy fail-closed.
- `stage7/STAGE7_REMAINING_WORK.md` — همین گزارش و Execution log.

### Owner test handoff and limits
فرمان دقیق مالک:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py src\tests\test_stage9_decision.py -q
```

**نتیجهٔ مالک:** `NOT RUN`.

این نتیجه فقط سه فایل تست فهرست‌شده را پوشش می‌دهد و source-backed Historical P/E، full PIT، production E2E یا بسته‌شدن Stage 7 را اثبات نمی‌کند. Historical P/E، EPS/TTM، OA1.5، Market availability و coordinator تولیدی خارج از این موج مانده‌اند.

### Status boundary
- outcome موج: `IMPLEMENTED / OWNER_TEST_PENDING`؛ Taskهای 1 تا 5 در scope همین موج پیاده شدند ؛ فرمان مالک مشخص است و هنوز اجرا نشده (`NOT RUN`).
- متن یافتهٔ قبلی در بخش 4، فقدان propagation را برای baseline ثبت می‌کند؛ تغییر این موج آن یافته را برطرف کرده است.
- `WORKFLOW_RULES.md` و `stage7/STAGE7_MASTER_WORKING_PACKET.md` تغییر نکردند. این گزارش status رسمی Master Packet را تغییر نمی‌دهد و Stage 7 همچنان OPEN است.
- تست اجرا، migration، database inspection/operation، provider request و Git operation انجام نشد.

### Execution log
| Date | Prompt ID | New evidence | Selected task | Outcome | Files changed | Tests | Blockers | Next action |
|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | `S7-INDEPENDENT-IMPLEMENTATION-WAVE-2` | contractهای موجود OA1.6 و Market/Decision schema و مسیر library/service | Tasks 1–5 | `IMPLEMENTED / OWNER_TEST_PENDING` | schema/service/engine و سه test file؛ همین report | Owner: `NOT RUN` | Historical P/E، EPS/TTM، OA1.5، full PIT، production coordinator/E2E | اجرای موج مستقل بعدی بدون تغییر status رسمی Master Packet |

## 16. Implementation execution - S7-INDEPENDENT-IMPLEMENTATION-WAVE-3 - 2027-01-01

### Implementation-input notice
- All required files named by prompt7.md were reviewed before implementation.
- No files outside the required input list were opened for this wave.

### Task outcomes
| Task | Result | Changed symbols and evidence | Limitation |
|---|---|---|---|
| Task 1 - Enforce Jalali as-of identity | IMPLEMENTED | `src/decision/service.py`: `calculate_decision_as_of_jalali` now compares the request tuple with `MarketSignalResult.as_of_date` before Stage 7; its ValueError reports both values. `src/tests/test_stage9_decision.py`: matching orchestration remains covered and mismatched date is rejected while Stage 7 is patched to fail if reached. | Tests are unexecuted. |
| Task 2 - Propagate selected observation date | IMPLEMENTED | `src/decision/schema.py`: added optional `market_price_jalali_date: Optional[Tuple[int, int, int]]`. `src/decision/engine.py`: copies it from `ValuationResult`. Tests cover same-day and stale-date results; Gregorian `market_price_date` is untouched. | No availability or full-PIT claim. |
| Task 3 - Preserve market observation evidence | IMPLEMENTED | `src/decision/engine.py`: deep-copies `market_price_observation` into `FinalDecisionResult.metadata["valuation_market_price_observation"]`. `src/tests/test_stage789_service_interface.py` verifies the real service handoff preserves analysis date, selected source date, source, row id, exact stale alert, typed date, and detached values. `src/tests/test_stage9_decision.py` covers nested mutation isolation. | Preserves existing metadata only; adds no temporal interpretation. |
| Task 4 - Owner handoff and execution report | IMPLEMENTED | This report records every task, changed files/symbols, evidence, limitations, and the owner command below. | Owner command remains NOT RUN. |

### Changed files and symbols
- `src/decision/service.py` - request/market Jalali as-of identity guard.
- `src/decision/schema.py` - `FinalDecisionResult.market_price_jalali_date`.
- `src/decision/engine.py` - date propagation and detached namespaced observation metadata.
- `src/tests/test_stage9_decision.py` - date-match/mismatch and metadata-copy regressions.
- `src/tests/test_stage789_service_interface.py` - real stale-date and same-day handoff regressions.
- `stage7/STAGE7_REMAINING_WORK.md` - this execution report and log row.

### Owner test command
```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py src\tests\test_stage9_decision.py -q
```

Owner result: `NOT RUN` (as required by prompt7.md). This command does not prove source-backed Historical P/E, full PIT, production E2E, or Stage 7 closure. No unexecuted test is reported as PASS.

### Scope and status boundary
- No Historical P/E, EPS/TTM, OA1.5, market availability provenance, or production coordinator semantics were added.
- Recommendation, confidence, and relative-strength aggregation behavior were not changed.
- `WORKFLOW_RULES.md` and `stage7/STAGE7_MASTER_WORKING_PACKET.md` were not changed; official Stage 7 status is untouched.
- No migration, database operation, provider call, or Git operation was performed.

### Execution log
| Date | Prompt ID | New evidence | Selected task | Outcome | Files changed | Tests | Blockers | Next action |
|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | `S7-INDEPENDENT-IMPLEMENTATION-WAVE-3` | Jalali identity guard, typed date propagation, copied Stage 7 observation metadata and regressions added | Tasks 1-4 | `IMPLEMENTED / OWNER_TEST_PENDING` | decision service/schema/engine, two test files, this report | Owner command: `NOT RUN` | None within this wave; Historical P/E/full PIT/production E2E out of scope | Owner runs the exact command above and reports actual result |