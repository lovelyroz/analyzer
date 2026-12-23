# پرامپت اجرای واقعی Stage 7 — Package 10
## Structural Provenance Envelope for Historical P/E Candidates

### Prompt ID

```text
S7-P10-PROVENANCE-ENVELOPE-2026-12-23
```

---

## بلوک عامل اجرایی

### 1. هدف این pass

این pass باید یک قابلیت فنی واقعی و محدود اضافه کند: **اعتبارسنجی ساختاریِ provenance envelope برای candidateهای Historical P/E**.

Package 9 ورودی legacy یعنی `historical_pe_values` را بست، اما هنوز هیچ قرارداد runtimeای برای دریافت و اعتبارسنجی ساختاریِ provenance مربوط به EPS، قیمت بازار، زمان‌های publication/availability، cutoff و forecast reference وجود ندارد. این package آن شکاف را در سطح structural validation حل می‌کند، بدون اینکه Historical P/E را محاسبه یا eligible اعلام کند.

خروجی این package یک **provenance envelope validator** است، نه source-of-truth و نه historical valuation engine.

این pass باید:

- یک input contract ساختاریِ روشن برای candidateهای تاریخی تعریف کند؛
- identity، period، source/version/revision، observation date، publication/availability، cutoff و در صورت Forward بودن forecast reference را validate کند؛
- timestampهای خارج از cutoff، timestampهای ناسازگار، candidateهای ناقص و candidateهای mixed-company را fail-closed رد کند؛
- envelope معتبر از نظر ساختاری را فقط با وضعیت `STRUCTURALLY_VALIDATED_NOT_AUTHENTICATED` در metadata ثبت کند؛
- هرگز envelope را به target P/E، historical median، relative assessment، fair value یا خروجی authoritative وارد نکند؛
- تست‌های regression برای پذیرش/رد ساختاری اضافه کند؛
- هیچ source artifact واقعی، approval مالی یا historical P/E calculation جعل نکند.

Stage 7 همچنان `OPEN` است و این package نباید Task 022، 023، 024، 027، 029، 030، 038 یا معیارهای خروج Stage 7 را DONE اعلام کند.

### 2. مراجع و فایل‌های مجاز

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
src/forecast/schema.py
src/tests/test_stage7_valuation.py
src/tests/test_stage789_service_interface.py
src/models/market.py
src/ingestion/market/queries.py
```

فایل‌های مجاز برای تغییر:

```text
src/valuation/engine.py
src/valuation/__init__.py
src/tests/test_stage7_valuation.py
src/tests/test_stage789_service_interface.py   # فقط اگر برای service-boundary regression لازم باشد
```

فایل جدید، migration، schema database، API route، UI، Master Packet، Wave Plan، Wave Report و `WORKFLOW_RULES.md` را تغییر نده.

اگر فایل دیگری واقعاً برای فهم یک symbol لازم شد، پیش از بازکردن آن در گزارش execution notice مسیر دقیق و دلیل فنی را ثبت کن. scope را با search repository-wide گسترش نده.

### 3. baseline الزام‌آور

در revision فعلی:

- `historical_pe_values` غیرخالی با `UnsupportedHistoricalPEInputError` رد می‌شود.
- `None` و `[]` برای `historical_pe_values` مجازند و خروجی بدون benchmark به `INSUFFICIENT_DATA` می‌رسد.
- `industry_forward_pe_values` و `industry_ttm_pe_values` فقط compatibility/informational هستند و authoritative target را تغییر نمی‌دهند.
- `_benchmark_input_provenance` فعلی فقط numeric Industry arrays را گزارش می‌کند؛ این arrays فاقد company، period، source-version، observation، publication و availability linkage هستند.
- `MarketDaily` تاریخ مشاهدهٔ Jalali و source دارد، اما publication/availability/first-recorded برای observation بازار ندارد.
- `CanonicalReportVersion` و `CanonicalFinancialFact` قابلیت نگهداری بخشی از publication، source/revision، period و provenance را دارند، اما وجود schema capability به‌معنی وجود artifact populated یا approved EPS mapping نیست.
- EPS semantics، attribution، basic/diluted، YTD/standalone، reported/derived TTM، market availability evidence و authentic historical artifacts هنوز owner/source-only و unavailable هستند.

بنابراین این package فقط **structural validation of caller-provided envelopes** را پیاده می‌کند. عبور envelope از validator هرگز به‌معنای authenticity، owner approval، source verification یا valuation eligibility نیست.

### 4. تصمیم فنی این package

تصمیم فنی از قبل گرفته شده و به مالک واگذار نمی‌شود:

1. ورودی جدیدی با نام زیر اضافه شود:

```python
historical_pe_observation_envelopes
```

این ورودی حاوی observationهای EPS+market یا Forward forecast+market است، نه مقدار precomputed P/E.

2. ورودی به‌صورت `Optional[Sequence[Mapping[str, object]]]` پذیرفته شود تا schema/database جدید لازم نباشد.

3. validator یک exception پایدار از نوع `ValueError` با نام روشن داشته باشد، مثلاً:

```python
HistoricalPEObservationContractError
```

4. validator فقط structural/temporal consistency را بررسی کند؛ منبع خارجی را fetch نکند، hash را verify نکند، publication واقعی را independently authenticate نکند و owner approval را استنتاج نکند.

5. envelope معتبر structural در metadata با این وضعیت ثبت شود:

```text
STRUCTURALLY_VALIDATED_NOT_AUTHENTICATED
```

و همیشه:

```text
point_in_time_claim = False
valuation_eligible = False
```

6. حتی با envelope معتبر، target P/E باید `None`، `target_pe_source` باید `INSUFFICIENT_DATA` و historical median باید `None` بماند. هیچ محاسبهٔ Historical P/E یا Forward P/E historical انجام نشود.

7. envelope خالی یا `None` یعنی caller چیزی ارائه نکرده و باید با رفتار فعلی سازگار بماند؛ metadata در صورت نیاز وضعیت `NO_OBSERVATION_ENVELOPES` ثبت کند.

### 5. Contract ساختاری envelope

هر عضو `historical_pe_observation_envelopes` باید Mapping باشد و حداقل کلیدهای زیر را داشته باشد:

#### 5.1 کلیدهای عمومی

```text
kind
company_id
financial_period_id
financial_period_ref
financial_period_end_jalali
market_observation_date_jalali
eps_source_ref
market_source_ref
source_version_ref
source_revision_ref
eps_publication_at
eps_available_at
market_publication_at
market_available_at
analysis_cutoff
```

مقادیر:

- `kind` فقط یکی از `TTM` یا `FORWARD` باشد.
- `company_id` و `financial_period_id` positive integer باشند.
- `financial_period_ref`، `eps_source_ref`، `market_source_ref`، `source_version_ref` و `source_revision_ref` string غیرخالی باشند.
- `financial_period_end_jalali` و `market_observation_date_jalali` tuple/list سه‌تایی از integerهای معتبر Jalali باشند. از تاریخ Gregorian برای آن‌ها استفاده نکن و تاریخ Jalali را به‌صورت حدسی تبدیل نکن.
- هر چهار timestamp (`eps_publication_at`، `eps_available_at`، `market_publication_at`، `market_available_at`) و `analysis_cutoff` باید datetime یا ISO-8601 قابل‌تبدیل به datetime باشند.
- timestampها با `normalize_datetime` موجود پروژه به UTC نرمال شوند.
- هر timestamp publication و availability باید `<= analysis_cutoff` باشد.
- برای هر منبع، `publication_at <= available_at` باشد؛ اگر این رابطه در منبع ادعایی نقض شود، envelope رد شود.
- `financial_period_end_jalali` را با `analysis_cutoff` مقایسه نکن؛ بدون قرارداد تقویمی/availability این استنتاج مجاز نیست.

#### 5.2 کلیدهای اضافه برای `FORWARD`

برای `kind == "FORWARD"` این کلیدها نیز اجباری باشند:

```text
forecast_version_ref
forecast_input_refs
```

- `forecast_version_ref` string غیرخالی باشد.
- `forecast_input_refs` sequence غیرخالی از `ForecastInputRef` یا mappingهای قابل‌تبدیل با `ForecastInputRef.from_mapping` باشد.
- هر reference باید fact key غیرخالی، `available_at` معتبر و در صورت وجود `report_version_id`، positive integer داشته باشد.
- هر `available_at` باید `<= analysis_cutoff` باشد.
- از helperهای موجود `_coerce_forecast_input_ref` و `_reject_unverifiable_forecast_refs` reuse کن؛ یک implementation دوم برای همان predicate نساز.

برای `TTM`، `forecast_version_ref` و `forecast_input_refs` لازم نیستند و نباید به‌صورت ساختگی به envelope اضافه شوند.

#### 5.3 identity داخل یک batch

اگر sequence بیشتر از یک envelope دارد:

- همهٔ envelopeها باید `company_id` یکسان داشته باشند؛ mixed-company batch رد شود.
- `analysis_cutoff` برای همه یکسان باشد؛ mixed-cutoff batch رد شود.
- identity تکراری `(kind, company_id, financial_period_id, market_observation_date_jalali, source_version_ref, source_revision_ref)` رد شود؛ duplicate را silently deduplicate نکن.

این validator completeness اقتصادی، accounting semantics یا درست‌بودن مقدار EPS/price را بررسی نمی‌کند. اگر mapping کلیدهای value مثل `eps_value` یا `market_price` داشته باشد، آن‌ها را برای calculation مصرف نکن و نبود/وجودشان را به‌عنوان authenticity تلقی نکن.

### 6. نحوهٔ اتصال به ValuationEngine

در امضای `ValuationEngine.calculate_valuation` یک keyword-only argument اضافه کن:

```python
historical_pe_observation_envelopes: Optional[Sequence[Mapping[str, object]]] = None
```

ترتیب guardها:

1. identity Forecast با `company_id` و `period_id` فعلی؛
2. rejection ورودی غیرخالی `historical_pe_values` طبق Package 9؛
3. validation envelopeهای جدید؛
4. parameter selection و ادامهٔ محاسبهٔ فعلی.

اگر envelope نامعتبر است، هیچ parameter selection یا financial outputی تولید نشود.

اگر envelope معتبر است:

- validator نتیجهٔ normalized structural metadata برگرداند؛
- metadata با کلیدی مانند `historical_pe_observation_provenance` ثبت شود؛
- metadata شامل `contract`، `status`، `accepted_count`، `point_in_time_claim`، `valuation_eligible`، `company_id` و `analysis_cutoff` باشد؛
- source refs و forecast refs را به‌شکل detached copy ثبت کن تا caller mutation نتواند metadata result را تغییر دهد؛
- `target_pe_source`، `historical_median_pe`، scenario targetها و authoritative outputs را تغییر نده.

اگر envelopeها `None` یا خالی باشند، metadata وضعیت absence داشته باشد یا رفتار فعلی حفظ شود؛ اما benchmark eligibility هرگز true نشود.

### 7. exception contract

یک exception مشخص تعریف کن، برای نمونه:

```python
class HistoricalPEObservationContractError(ValueError):
    """Raised when a historical P/E provenance envelope is structurally invalid."""
```

پیام خطا باید:

- stable و قابل‌assert باشد؛
- مسیر/field مسئله‌دار را نام ببرد؛
- بگوید این خطا structural contract violation است؛
- ادعا نکند source authenticity یا owner approval را بررسی کرده است.

نمونهٔ قابل‌قبول:

```text
historical_pe_observation_envelopes[0].market_available_at must not be after analysis_cutoff; structural temporal contract rejected the envelope.
```

### 8. تست‌های regression اجباری

در `src/tests/test_stage7_valuation.py` حداقل این تست‌ها را اضافه کن:

1. envelope معتبر `TTM` از نظر ساختاری پذیرفته می‌شود، اما:
   - `target_pe_source == "INSUFFICIENT_DATA"`
   - `historical_median_pe is None`
   - همهٔ scenario targetها `None` هستند؛
   - `metadata["historical_pe_observation_provenance"]["status"] == "STRUCTURALLY_VALIDATED_NOT_AUTHENTICATED"`؛
   - `point_in_time_claim is False` و `valuation_eligible is False`.

2. envelope معتبر `FORWARD` با `forecast_version_ref` و یک `ForecastInputRef` قبل از cutoff پذیرفته می‌شود، ولی همچنان eligible نمی‌شود.

3. field اجباری missing رد می‌شود؛ حداقل برای `source_version_ref` و `market_available_at`.

4. timestamp availability بعد از cutoff رد می‌شود.

5. publication بعد از availability رد می‌شود.

6. forecast input ref بعد از cutoff در Forward envelope رد می‌شود.

7. `FORWARD` بدون `forecast_version_ref` یا بدون `forecast_input_refs` رد می‌شود.

8. batch mixed-company رد می‌شود.

9. batch mixed-cutoff رد می‌شود.

10. duplicate identity رد می‌شود و deduplicate نمی‌شود.

11. `None` و `[]` بدون envelope معتبر می‌مانند و وضعیت فعلی `INSUFFICIENT_DATA` حفظ می‌شود.

12. `historical_pe_values=[7.0]` همچنان با exception Package 9 رد می‌شود؛ envelope جدید نباید راهی برای دورزدن آن ایجاد کند.

13. mutation ورودی mappingها و `forecast_input_refs` پس از محاسبه نباید metadata نتیجه را تغییر دهد.

14. Industry arrays همچنان authoritative target یا relative assessment را تغییر نمی‌دهند.

در تست‌ها از timestamp و source ref synthetic فقط برای اثبات validator mechanics استفاده کن و کامنت صریح بگذار که این تست‌ها authentic evidence یا historical PIT را اثبات نمی‌کنند.

### 9. چیزهایی که نباید انجام شوند

در این package ممنوع است:

- محاسبهٔ TTM EPS یا Historical P/E؛
- استفاده از `eps_value` یا `market_price` برای target یا median؛
- تعیین attribution، basic/diluted یا YTD/standalone از روی field name؛
- verify کردن واقعی source artifact با filesystem/network؛
- ادعای authenticity، owner approval، calibration یا full PIT؛
- اضافه‌کردن database model، migration یا column؛
- تغییر `MarketDaily`؛
- اضافه‌کردن API route، UI screen یا coordinator؛
- تغییر parameter policy یا threshold؛
- تغییر `historical_pe_values` guard؛
- استفاده از Industry P/E برای target؛
- تغییر Master Packet، Wave Plan، Wave Report یا `WORKFLOW_RULES.md`؛
- تغییر status رسمی Taskها یا dashboard؛
- اجرای pytest، script، application، migration، database operation یا Git command.

### 10. معیار پذیرش package

Package 10 از نظر execution report فقط وقتی `IMPLEMENTED / READY FOR OWNER VERIFICATION` است که:

- validator structural envelope در production boundary وجود داشته باشد؛
- تمام fieldها و invariantهای مشخص‌شده fail-closed validate شوند؛
- envelope معتبر هرگز valuation-eligible نشود؛
- metadata detached و truthful باشد؛
- testهای مثبت structural و منفی temporal/identity کامل باشند؛
- legacy numeric P/E rejection حفظ شده باشد؛
- هیچ financial meaning یا source authenticity استنتاج نشده باشد؛
- فقط فایل‌های مجاز تغییر کرده باشند؛
- تست‌ها اجرا نشده و این امر صریح گزارش شده باشد.

این package هیچ‌یک از موارد زیر را DONE نمی‌کند:

- `023 · S7-T014`؛
- `024 · S7-T015`؛
- `027 · S7-T018`؛
- `052 · S7-T024`؛
- چهار معیار باز `029 · S7-T007`؛
- `022 · S7-T013`؛
- `021 · S7-TEST-005` به‌صورت کلی؛
- OD-01، OD-02، OD-03 یا OD-05؛
- Stage 7 exit criteria.

### 11. فرمان‌های owner برای verification

Agent نباید تست اجرا کند. پس از تغییرات، این فرمان‌ها را برای مالک ارائه کن:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
python -m pytest src/tests/test_stage789_service_interface.py -q
```

اگر تست دیگری واقعاً تحت تأثیر تغییرات قرار گرفت، فقط همان را با مسیر دقیق اضافه کن. هیچ خروجی تستی را از طرف Agent گزارش نکن.

### 12. گزارش نهایی اجباری

گزارش execution باید شامل این بخش‌ها باشد:

1. `Prompt ID / Package`
2. `Files reviewed`
3. `Files changed`
4. `New structural input contract`
5. `Validation rules implemented`
6. `Metadata and eligibility boundary`
7. `Regression tests added/changed`
8. `Behavior intentionally not implemented`
9. `Task disposition`
   - Task 052: فقط structural validator؛ رسمی همچنان BLOCKED
   - Tasks 023/024/027/022/029/030/038/021: unchanged
10. `Owner verification commands`
11. صریحاً: `No tests, scripts, migrations, database operations, or Git commands were run by the agent.`
12. صریحاً: `The envelope is structurally validated only; it is not authenticated evidence and does not establish full PIT.`
13. صریحاً: `Stage 7 remains OPEN.`

---

## بلوک کاربر

1. فایل‌های مرجع و scope را بخوان.
2. یک structural provenance envelope برای candidateهای TTM و Forward تعریف و validate کن.
3. timestamp، cutoff، source identity، period identity، company identity و Forward input refs را fail-closed بررسی کن.
4. envelope معتبر را فقط `STRUCTURALLY_VALIDATED_NOT_AUTHENTICATED` ثبت کن و هرگز وارد target یا calculation نکن.
5. regressionهای positive structural، negative temporal، mixed identity، duplicate و aliasing را اضافه کن.
6. guard Package 9 برای `historical_pe_values` و Industry non-authoritative behavior را حفظ کن.
7. هیچ EPS/TTM/P/E calculation، schema/migration، API/UI، owner approval یا PIT claim اضافه نکن.
8. هیچ تستی اجرا نکن؛ فرمان دقیق owner را ارائه کن.
9. status رسمی Taskها و Stage 7 را تغییر نده.

**خروجی مورد انتظار:** یک implementation واقعی برای structural provenance boundary که گام بعدی source-backed historical valuation را آماده می‌کند، بدون جعل evidence یا اعلام تکمیل Stage 7.