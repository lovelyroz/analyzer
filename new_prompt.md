# پرامپت اجرای واقعی Stage 7 — Package 11
## Historical P/E Envelope Binding، Cutoff Binding و Service-Path Integration

### Prompt ID

```text
S7-P11-HISTORICAL-PE-BINDING-2026-12-23
```

---

## بلوک عامل اجرایی

### 1. هدف این pass

این pass باید یک مجموعهٔ فنی واقعی و نسبتاً گسترده انجام دهد: **سخت‌کردن قرارداد envelopeهای Historical P/E با اتصال آن‌ها به valuation request واقعی و اثبات عبور صحیح این contract از service boundary تا Stage 9**.

Package 10 فقط بررسی structural envelope را انجام داد. اکنون سه شکاف مهم باقی است:

1. envelope فعلی از نظر structural معتبر می‌شود، اما `financial_period_id` آن با `period_id` درخواست valuation به‌صورت صریح bind نمی‌شود؛
2. `analysis_cutoff` داخل envelope با effective valuation cutoff واقعی request bind نمی‌شود؛
3. integration مستقیم service boundary و Stage 7→9 برای پذیرش/رد این envelope به‌اندازهٔ کافی اثبات نشده است.

این pass باید این سه شکاف را با تغییر واقعی در production code و regression coverage ببندد، بدون اینکه Historical P/E را محاسبه یا eligible اعلام کند.

### نتیجهٔ مورد انتظار

در پایان این pass:

- هر envelope غیرخالی باید به `company_id`، `period_id` و effective `data_cutoff_datetime` همان valuation request متصل باشد؛
- envelope با company، period یا cutoff ناسازگار fail-closed رد شود؛
- effective cutoff با همان قاعدهٔ فعلی Engine تعیین شود: cutoff صریح caller، و در نبود آن cutoff موجود در `forecast_result`؛
- validator پس از تعیین effective cutoff اجرا شود، نه با cutoff مستقل و جدا از valuation request؛
- عبور envelope از `calculate_valuation_as_of_jalali` و `calculate_decision_as_of_jalali` تست structural داشته باشد؛
- Stage 9 در صورت envelope نامعتبر اصلاً اجرا نشود؛
- envelope معتبر فقط structural و request-bound ثبت شود و همچنان `point_in_time_claim=False` و `valuation_eligible=False` باقی بماند؛
- هیچ Historical P/E، TTM EPS، target P/E، median، relative assessment، source authentication یا full PIT claim تولید نشود؛
- Taskهای وابسته و Stage 7 همچنان OPEN/BLOCKED باقی بمانند.

این package یک implementation واقعی است، نه صرفاً audit یا گزارش‌نویسی.

---

### 2. مراجع الزام‌آور

ابتدا این فایل‌ها را بخوان:

```text
WORKFLOW_RULES.md
stage7/STAGE7_MASTER_WORKING_PACKET.md
stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md
stage7/STAGE7_WAVE_REPORT.md
07_Stage7_Valuation.md
src/valuation/engine.py
src/valuation/__init__.py
src/valuation/schema.py
src/valuation/service.py
src/decision/service.py
src/decision/engine.py
src/forecast/schema.py
src/ingestion/market/queries.py
src/tests/test_stage7_valuation.py
src/tests/test_stage789_service_interface.py
```

فایل‌های مجاز برای تغییر:

```text
src/valuation/engine.py
src/valuation/__init__.py
src/tests/test_stage7_valuation.py
src/tests/test_stage789_service_interface.py
stage7/STAGE7_WAVE_REPORT.md       # فقط addendum مستنداتی این package، بدون تغییر status رسمی
```

این فایل‌ها کاملاً خارج از scope تغییر هستند:

```text
WORKFLOW_RULES.md
stage7/STAGE7_MASTER_WORKING_PACKET.md
stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md
```

فایل جدید، migration، database schema، API route، UI، source data و workbook را تغییر نده.

اگر فایل دیگری لازم شد، پیش از بازکردن آن در گزارش execution notice مسیر دقیق و دلیل فنی نیاز را ثبت کن. scope را repository-wide نکن.

---

### 3. baseline فعلی و شواهد Package 10

در revision فعلی:

- `historical_pe_values` غیرخالی با `UnsupportedHistoricalPEInputError` رد می‌شود.
- `None` و `[]` برای آن ورودی مجاز و fail-closed هستند.
- `HistoricalPEObservationContractError` در `src/valuation/engine.py` تعریف و از `src/valuation/__init__.py` export شده است.
- `ValuationEngine.calculate_valuation` ورودی زیر را دارد:

```python
historical_pe_observation_envelopes: Optional[Sequence[Mapping[str, object]]] = None
```

- `_validate_historical_pe_observation_envelopes` در Engine وجود دارد و این موارد را structural validate می‌کند:
  - kind؛
  - company id؛
  - financial period id و ref؛
  - Jalali financial-period end و market-observation date؛
  - EPS و market source/version/revision refs؛
  - publication/availability timestamps؛
  - analysis cutoff داخل خود envelope؛
  - Forward forecast version و input refs؛
  - mixed company، mixed cutoff و duplicate identity.
- metadata فعلی وضعیت زیر را ثبت می‌کند:

```text
STRUCTURALLY_VALIDATED_NOT_AUTHENTICATED
```

و همچنان:

```text
point_in_time_claim = False
valuation_eligible = False
```

- regressionهای Package 10 شامل 173 تست valuation و 5 تست service interface گزارش شده‌اند؛ Agent نباید تست اجرا کند.

### شکاف واقعی Package 10 که باید این pass ببندد

در implementation فعلی، validator با `expected_company_id` فراخوانی می‌شود اما `expected_period_id` و effective request cutoff را دریافت نمی‌کند. بنابراین ممکن است envelopeی با `financial_period_id` متفاوت یا `analysis_cutoff` متفاوت از valuation request از نظر structural پذیرفته شود، هرچند به محاسبه وارد نمی‌شود.

این mismatch هنوز یک ضعف contract boundary است و باید بسته شود. این اصلاح به semantics مالی یا owner evidence نیاز ندارد؛ صرفاً identity/cutoff consistency بین دو ورودی همان request را enforce می‌کند.

---

### 4. تصمیم فنی قطعی این package

تصمیم فنی از قبل گرفته شده و به مالک واگذار نمی‌شود.

#### 4.1 Binding به period

هر envelope غیرخالی باید:

```text
raw["financial_period_id"] == valuation request period_id
```

را رعایت کند. در غیر این صورت `HistoricalPEObservationContractError` در همان boundary صادر شود. از مقایسهٔ رشتهٔ `financial_period_ref` یا period-end برای جایگزین‌کردن period identity استفاده نکن؛ شناسهٔ عددی request مرجع binding است.

#### 4.2 Binding به company

`company_id` همچنان باید با `valuation company_id` برابر باشد. رفتار موجود را حفظ کن و آن را در metadata request-bound صریح‌تر کن.

#### 4.3 Binding به cutoff

effective cutoff باید قبل از validation envelope محاسبه شود:

```text
explicit data_cutoff_datetime اگر caller داده است؛
در غیر این صورت forecast_result.data_cutoff_datetime؛
پس از normalize_datetime به UTC.
```

اگر effective cutoff `None` است و envelope غیرخالی ارائه شده، envelope باید fail-closed رد شود؛ چون structural envelope بدون cutoff قابل request-binding نیست. این رفتار نباید با `valuation_date` جایگزین شود.

تمام envelopeها باید `analysis_cutoff` برابر effective cutoff داشته باشند. مقایسه پس از UTC normalization انجام شود؛ timestampهای معادل در timezoneهای مختلف mismatch محسوب نشوند.

این binding فقط consistency است و ثابت نمی‌کند cutoff واقعی یا availability منبع اصیل است.

#### 4.4 ترتیب guardها

ترتیب production باید این باشد:

1. forecast identity با `company_id`؛
2. forecast period identity با `period_id`؛
3. رد `historical_pe_values` غیرخالی؛
4. محاسبهٔ effective data cutoff؛
5. validation envelope با expected company، expected period و expected cutoff؛
6. parameter selection و ادامهٔ محاسبهٔ فعلی.

اگر guardهای قبلی در revision فعلی precedence متفاوت و مستند دارند، تغییر را حداقلی انجام بده و در گزارش دقیقاً علت precedence نهایی را ثبت کن. اصل اجباری این است که envelope ناسازگار پیش از financial output و قبل از target selection رد شود.

#### 4.5 eligibility boundary

حتی پس از binding موفق:

```text
historical_median_pe = None
target_pe_source = INSUFFICIENT_DATA
all scenario target_pe = None
point_in_time_claim = False
valuation_eligible = False
```

باید حفظ شود. status metadata را می‌توان از `STRUCTURALLY_VALIDATED_NOT_AUTHENTICATED` به مثلاً `STRUCTURALLY_VALIDATED_REQUEST_BOUND_NOT_AUTHENTICATED` ارتقا داد، اما عبارت `AUTHENTICATED` یا `ELIGIBLE` نباید در آن بیاید.

---

### 5. تغییر production مورد انتظار

#### 5.1 امضای validator

امضای داخلی validator را به شکلی تغییر بده که request context را دریافت کند، برای نمونه:

```python
_validate_historical_pe_observation_envelopes(
    envelopes,
    expected_company_id=company_id,
    expected_period_id=period_id,
    expected_analysis_cutoff=data_cutoff_datetime,
)
```

نام پارامترها می‌تواند با convention فعلی متفاوت باشد، اما سه binding باید explicit و قابل‌ردیابی باشند.

validator نباید خودش از `forecast_result`، `valuation_date` یا global state cutoff را حدس بزند.

#### 5.2 تعیین cutoff قبل از validator

کد فعلی cutoff را پس از فراخوانی validator تعیین می‌کند. این ترتیب را اصلاح کن، اما رفتار موجود D9 را تغییر نده:

- caller cutoff normalize شود؛
- اگر caller cutoff نبود، cutoff forecast استفاده شود؛
- `temporal_cutoff_source` همان semantics قبلی را حفظ کند؛
- validator با effective cutoff فراخوانی شود؛
- پارامتر selection بعد از آن طبق مسیر فعلی اجرا شود.

از duplicate کردن منطق cutoff در چند function خودداری کن. اگر یک helper کوچک برای resolve effective cutoff لازم است، فقط در همین فایل و با regression محدود اضافه کن.

#### 5.3 metadata

metadata provenance envelope باید حداقل این موارد را شامل شود:

```text
contract
status
accepted_count
point_in_time_claim
valuation_eligible
company_id
financial_period_id
analysis_cutoff
envelopes
```

`financial_period_id` و `analysis_cutoff` باید request-bound و normalized باشند. `envelopes` باید detached copy باشد.

هیچ fieldی نباید بنویسد:

```text
source_verified
historical_pit_valid
calibrated
approved
```

مگر اینکه صریحاً مقدار `False` یا `NOT_VERIFIED` باشد.

---

### 6. service boundary و Stage 7→9

#### 6.1 `calculate_valuation_as_of_jalali`

این service باید `historical_pe_observation_envelopes` را به‌عنوان `valuation_options` بدون حذف یا تغییر به Engine منتقل کند. اگر reserved options یا conflict handling فعلی وجود دارد، envelope option نباید silently override service-owned inputs کند.

حداقل یک regression در `test_stage7_valuation.py` یا service test اضافه/اصلاح کن که ثابت کند:

- envelope با period mismatch از مسیر `calculate_valuation_as_of_jalali` رد می‌شود؛
- envelope با cutoff mismatch از همین مسیر رد می‌شود؛
- envelope request-bound از مسیر service عبور می‌کند، اما target P/E همچنان `INSUFFICIENT_DATA` است و metadata status truthful باقی می‌ماند.

#### 6.2 `calculate_decision_as_of_jalali`

این wrapper باید `valuation_options` را همان‌طور که هست به Stage 7 منتقل کند. حداقل این integration behavior را test کن:

- با envelope نامعتبر، `calculate_decision_as_of_jalali` قبل از `DecisionEngine.make_decision` exception می‌دهد؛
- با monkeypatch کردن `DecisionEngine.make_decision` به تابعی که در صورت اجرا fail می‌شود، نشان بده که Stage 9 در invalid-envelope case اصلاً اجرا نشده است؛
- با envelope معتبر structurally/request-bound، Decision اجرا می‌شود ولی valuation همچنان insufficient-data و غیرeligible است؛
- metadata envelope در `result.valuation.metadata` باقی می‌ماند و به decision output معنای authenticity اضافه نمی‌کند.

این تست فقط service boundary و fail-closed ordering را اثبات می‌کند؛ E2E production coordinator نیست و چنین ادعایی نکن.

#### 6.3 service-owned inputs

هیچ envelopeای نباید بتواند این service-owned موارد را override کند:

```text
company_id
period_id
forecast_result
valuation_date
market_price_date
```

اگر `valuation_options` بتواند این کلیدها را override کند، همان guard موجود را حفظ/تکمیل کن. برای `data_cutoff_datetime` نیز اگر service contract آن را caller-owned می‌داند، رفتار فعلی را مستند و تست کن؛ cutoff envelope نباید cutoff request را تعیین کند، فقط باید با آن برابر باشد.

---

### 7. regressionهای اجباری

حداقل تست‌های زیر را اضافه یا اصلاح کن. fixtureها synthetic هستند و باید در comment صریحاً گفته شود که authenticity یا full PIT را اثبات نمی‌کنند.

#### 7.1 Engine-level binding

1. envelope با `financial_period_id` متفاوت از `period_id` رد شود.
2. envelope با `company_id` متفاوت رد شود.
3. envelope با `analysis_cutoff` بعد از effective request cutoff رد شود.
4. envelope با `analysis_cutoff` قبل از effective request cutoff نیز رد شود؛ equality لازم است، نه صرفاً `<=`.
5. envelope با timestamp timezone-equivalent نسبت به effective cutoff پذیرفته شود.
6. caller `data_cutoff_datetime` صریح بر cutoff forecast مقدم باشد و envelope باید با caller cutoff match کند.
7. caller cutoff `None` و forecast cutoff موجود باشد؛ envelope برابر forecast cutoff پذیرفته شود.
8. caller و forecast هر دو cutoff نداشته باشند و envelope non-empty باشد؛ fail-closed با `HistoricalPEObservationContractError` رخ دهد.
9. envelope معتبر request-bound همچنان target P/E و historical median تولید نکند.
10. metadata شامل `financial_period_id` و normalized request cutoff باشد.

#### 7.2 Service-level binding

در `test_stage7_valuation.py` یا test service موجود:

11. `calculate_valuation_as_of_jalali` envelope period mismatch را رد کند.
12. `calculate_valuation_as_of_jalali` envelope cutoff mismatch را رد کند.
13. envelope معتبر از service عبور کند ولی `valuation_eligible=False` بماند.

#### 7.3 Stage 7→9 ordering

در `test_stage789_service_interface.py`:

14. invalid envelope پیش از Stage 9 رد شود و `DecisionEngine.make_decision` اجرا نشود.
15. valid request-bound envelope به decision wrapper برسد، result تولید شود و metadata valuation حفظ شود.
16. legacy `historical_pe_values` guard همچنان از wrapper عبور نکند.
17. Industry arrays همراه envelope معتبر نتوانند target یا assessment را تغییر دهند.

#### 7.4 aliasing

18. mutation envelope caller بعد از calculation نباید metadata result را تغییر دهد.
19. mutation nested `forecast_input_refs` caller نباید metadata را تغییر دهد.

---

### 8. چیزهایی که نباید انجام شوند

در این package ممنوع است:

- محاسبهٔ Historical P/E یا Forward Historical P/E؛
- محاسبهٔ TTM EPS یا جمع‌کردن EPSهای YTD/quarterly؛
- استفاده از envelope برای تعیین target P/E، median یا relative assessment؛
- تغییر semantics accounting EPS؛
- authenticating source artifact یا ادعای owner approval؛
- تغییر publication/availability schema یا `MarketDaily`؛
- اضافه‌کردن API route، UI، coordinator یا production E2E؛
- تغییر parameter policy، threshold، formula، rounding یا output meaning؛
- تغییر `historical_pe_values` guard Package 9 مگر برای حفظ compatibility؛
- استفاده از Industry P/E به‌عنوان target؛
- migration، database operation، seed، application، script، pytest یا Git command؛
- تغییر Master Packet، Wave Plan، `WORKFLOW_RULES` یا status رسمی Taskها؛
- گزارش‌کردن envelope structural به‌عنوان evidence اصیل یا full PIT.

---

### 9. معیار پذیرش package

Package 11 فقط وقتی در گزارش اجرا `IMPLEMENTED / READY FOR OWNER VERIFICATION` است که:

- validator به request `company_id`، `period_id` و effective cutoff bind شده باشد؛
- effective cutoff قبل از validator و با semantics فعلی resolve شود؛
- mismatchهای company/period/cutoff deterministic و fail-closed باشند؛
- service valuation و decision options envelope را درست propagate کنند؛
- invalid envelope قبل از Stage 9 رد شود؛
- valid envelope request-bound فقط structural/not-authenticated باقی بماند؛
- regressionهای Engine، service، Stage 7→9 و aliasing اضافه شده باشند؛
- Industry non-authoritative و legacy P/E rejection حفظ شده باشند؛
- هیچ source-backed valuation یا PIT claim اضافه نشده باشد؛
- فقط فایل‌های مجاز تغییر کرده باشند؛
- تست اجرا نشده و این امر صریح گزارش شده باشد.

این package هیچ‌یک از موارد زیر را DONE نمی‌کند:

- `022 · S7-T013`؛
- `023 · S7-T014`؛
- `024 · S7-T015`؛
- `027 · S7-T018`؛
- `029 · S7-T007`؛
- `030 · S7-T008`؛
- `038 · S7-PLAN-004`؛
- `021 · S7-TEST-005` به‌صورت کلی؛
- `052 · S7-T024`؛
- OD-01، OD-02، OD-03 یا OD-05؛
- Stage 7 exit criteria.

---

### 10. owner test commands

Agent نباید تست اجرا کند. پس از تغییرات، این فرمان‌های دقیق را برای مالک ارائه کن:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
python -m pytest src/tests/test_stage789_service_interface.py -q
```

اگر فقط تست‌های جدید و مرتبط لازم‌اند، نام دقیق test nodeها را نیز در گزارش بده؛ اما هیچ خروجی را از طرف Agent گزارش نکن.

---

### 11. گزارش نهایی اجباری

گزارش execution باید شامل این بخش‌ها باشد:

1. `Prompt ID / Package`
2. `Files reviewed`
3. `Files changed`
4. `Effective cutoff resolution change`
5. `Period/company binding change`
6. `Service propagation and Stage 9 ordering`
7. `Regression tests added/changed`
8. `Eligibility boundary preserved`
9. `Task disposition`
   - Task 052: همچنان BLOCKED؛ این pass فقط binding و integration boundary را سخت می‌کند.
   - Tasks 022/023/024/027/029/030/038/021: unchanged.
10. `Owner verification commands`
11. صریحاً: `No tests, scripts, migrations, database operations, or Git commands were run by the agent.`
12. صریحاً: `Request binding does not authenticate the source evidence and does not establish full PIT.`
13. صریحاً: `Stage 7 remains OPEN.`

---

## بلوک کاربر

1. فایل‌های مرجع و scope را بخوان.
2. cutoff فعلی را قبل از envelope validator resolve کن و semantics موجود را حفظ کن.
3. envelope را به company، period و effective cutoff همان request bind کن.
4. mismatchها را fail-closed رد کن.
5. propagation از valuation service و decision wrapper را تست کن.
6. ثابت کن invalid envelope قبل از Stage 9 متوقف می‌شود.
7. valid envelope را همچنان structural/not-authenticated و non-eligible نگه دار.
8. regressionهای engine، service، Stage 7→9 و aliasing را اضافه کن.
9. هیچ Historical P/E، EPS/TTM، source authentication، API/UI، migration یا PIT claim اضافه نکن.
10. هیچ تستی اجرا نکن و فرمان owner را تحویل بده.
11. status رسمی Taskها و Stage 7 را تغییر نده.

**خروجی مورد انتظار:** یک implementation واقعی برای request-bound historical provenance و fail-closed service integration که بعداً امکان source-backed valuation را امن‌تر می‌کند، بدون جعل evidence یا اعلام تکمیل Stage 7.