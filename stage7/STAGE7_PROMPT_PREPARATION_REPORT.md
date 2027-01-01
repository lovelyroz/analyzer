# گزارش آماده‌سازی پرامپت ادامه Stage 7

**تاریخ بررسی:** 2027-01-01  
**شاخهٔ مبنا:** `master`  
**نوع کار:** گزارش‌محور و read-only؛ بدون تغییر کد، تست، دیتابیس یا Git  
**مبنای وضعیت رسمی:** `stage7/STAGE7_MASTER_WORKING_PACKET.md`  

## 1. دامنه و روش بررسی

هدف این بررسی، تولید پرامپت اجرایی برای ادامهٔ Stage 7 بود، نه اجرای Stage 7. وضعیت اعلام‌شده در اسناد با پیاده‌سازی و تست‌های موجود تطبیق داده شد. قاعدهٔ مرجع این است که Master Packet تنها مرجع `Task ID`، وضعیت رسمی، معیار پذیرش و dependency است؛ Wave Plan ترتیب و gateها را تعیین می‌کند و Wave Report فقط شواهد پشتیبان/تاریخی است.

اسناد اصلی بررسی‌شده:

- `WORKFLOW_RULES.md`
- `index.md`
- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `stage7/STAGE7_WAVE_REPORT.md`
- `stage7/archive/STAGE7_REPLY_ARCHIVE_2026-12-20.md`
- `07_Stage7_Valuation.md`
- `prompts/07_Stage7_Implementation_Prompt.md`
- `temp.md`
- `reply.md` فقط برای تشخیص مرز اسناد؛ محتوای فعلی آن گزارش DB است و مرجع active Stage 7 نیست.

فایل `stage7/STAGE7_S0_DISCOVERY_REPORT_V1.md` در مخزن فعلی موجود نیست. `temp.md` موجود اما خالی است. چهار گزارش DB که در Wave Report به‌عنوان شواهد قبلی نام برده شده‌اند، مبنای تازهٔ این بررسی قرار نگرفتند؛ خود Wave Report نیز نبود آن‌ها را ثبت کرده است.

فایل‌های فنی و تست‌های بررسی‌شده شامل این مرزها بودند:

- `src/valuation/engine.py`, `src/valuation/service.py`, `src/valuation/schema.py`, `src/valuation/models.py`, `src/valuation/parameters.py`
- `src/forecast/schema.py`, `src/forecast/queries.py`, `src/forecast/canonical_adapter.py`, `src/forecast/service.py`
- `src/market/service.py`, `src/ingestion/market/queries.py`, `src/models/market.py`
- `src/decision/service.py`, `src/decision/engine.py`
- `src/api/app.py`, `src/ui/application.py`, `src/core/database.py`
- `src/models/canonical.py`, `src/models/normalized.py`, `src/models/report.py`
- `src/scoring/engine.py`, `src/trend/engine.py`
- `src/tests/test_stage7_valuation.py`, `src/tests/test_stage789_service_interface.py`, `src/tests/test_stage8_market_service.py`, `src/tests/test_stage5_forecast.py`, `src/tests/test_stage6_production_pipeline.py`, `src/tests/test_stage9_decision.py`

## 2. وضعیت واقعی فعلی

### 2.1 وضعیت رسمی Master Packet

Master Packet در آخرین نسخهٔ ثبت‌شده این وضعیت رسمی را دارد:

- داشبورد: **36 DONE، 3 PARTIAL، 5 OPEN، 9 BLOCKED** از 53 Task اجرایی/تصمیمی؛ امتیاز وزنی حدود 71٪.
- Stage 7 هنوز **OPEN** است؛ این درصد به معنی تکمیل Stage نیست.
- `029 · S7-T007`: **PARTIAL، 4/8**. چهار معیار باقیمانده: evidence اصیل برای `effective_from` و anti-backdating، vintage تاریخی اصیل، calibration/validation قابل‌بازتولید و provenance/linkage زمانی Benchmark P/E.
- `030 · S7-T008`: **PARTIAL، 6/8**. D6 sector-specific همچنان تعریف/تصویب نشده و OA1.5 برای آخرین مجموعهٔ کامل و fallback پیاده‌سازی نشده است.
- `038 · S7-PLAN-004`: **PARTIAL، 4/5**. بازنگری نهایی engine هنوز به dependencyهای بالادستی وابسته است.
- `021 · S7-TEST-005`: **OPEN**.
- `022 · S7-T013`, `023 · S7-T014`, `024 · S7-T015`, `027 · S7-T018`, `052 · S7-T024`: **BLOCKED**.
- `020 · S7-TEST-004`, `032 · S7-T010`, `036 · S7-PLAN-002`, `033 · S7-T011`: **BLOCKED**.
- `034 · S7-T012`, `035 · S7-PLAN-001`, `037 · S7-PLAN-003`, `039 · S7-PLAN-005`, `043 · S7-EXIT-004`: **OPEN**.
- `025 · S7-T016` و `026 · S7-T017` و audit معماری `031 · S7-T009` بسته‌اند؛ نباید بدون شاهد جدید دوباره اجرا یا بازگشایی شوند.
- Taskهای persistence `053` تا `059` بسته و `060` به علت بازنشستگی PDF لغو شده است؛ این حوزه خارج از ادامهٔ Stage 7 است.

Wave Plan صریحاً می‌گوید پس از S5-FU، تا زمانی که owner decision یا dependency-cleared task جدیدی فراهم نشده، Wave جدیدی برای تکرار audit اختصاص داده نشود. بنابراین اجرای بعدی نباید همان S4/S5/S5-FU را دوباره گزارش کند.

### 2.2 وضعیت واقعی کد Valuation

در `src/valuation/engine.py`:

- هویت `company_id` و `period_id` Forecast با درخواست بررسی می‌شود.
- `historical_pe_values` غیرخالی با `UnsupportedHistoricalPEInputError` رد می‌شود؛ مقدار precomputed عددی بدون منبع، مسیر معتبر نیست.
- `historical_pe_observation_envelopes` فقط از نظر ساختاری، هویت شرکت/دوره، cutoff، تاریخ‌های جلالی، timestampهای publication/availability و شکل provenance اعتبارسنجی می‌شوند.
- خروجی envelope به‌صراحت `STRUCTURALLY_VALIDATED_REQUEST_BOUND_NOT_AUTHENTICATED`، `point_in_time_claim=False` و `valuation_eligible=False` دارد. این contract guard است و evidence واقعی نیست.
- آرایه‌های Industry Forward/TTM صرفاً disclosure/legacy هستند و در target یا relative assessment اثر authoritative ندارند.
- `_select_target_pe(None)` در مسیر فعلی باعث `INSUFFICIENT_DATA` و نبود target multiple می‌شود؛ historical source-backed selector در production موجود نیست.
- پارامترهای Genesis در registry درون‌حافظه‌ای immutable هستند؛ انتخاب explicit version هویت دقیق را مصرف می‌کند اما PIT را ثابت نمی‌کند.
- انتخاب dated/as-of عمداً fail-closed است، چون قرارداد evidence قابل‌اعتماد برای `effective_from` وجود ندارد.
- Forward P/E، fair value، probability، risk/confidence و finite-value guards در محدودهٔ فعلی وجود دارند، اما وجود این قابلیت‌ها به معنی حل historical P/E، full PIT، calibration یا production E2E نیست.

در `src/valuation/service.py`، قیمت آخرین observation واجد شرایط در یا پیش از تاریخ جلالی انتخاب می‌شود، تاریخ واقعی observation در metadata می‌آید و اختلاف تاریخ هشدار می‌سازد. نبود قیمت fail-closed است. این رفتار OA1.6 است و به تنهایی publication/availability PIT را اثبات نمی‌کند.

### 2.3 قرارداد EPS و دادهٔ خام

- `CanonicalReportVersion` می‌تواند publication، source/revision identity، artifact hash، restatement و supersession را نگه دارد.
- `CanonicalFinancialPeriod` و `CanonicalFinancialFact` می‌توانند period، `INSTANT/DURATION`، `YTD/STANDALONE`، unit/currency/scale و origin را نگه دارند.
- `CanonicalFactProvenance` مختصات source را نگه می‌دارد.
- این‌ها **قابلیت schema** هستند، نه evidence وجود mapping تأییدشده یا fact تولیدی معتبر.
- `src/forecast/canonical_adapter.py::STAGE5_METRIC_KEYS` شامل EPS نیست.
- metric عمومی `EPS` در مدل legacy، به‌تنهایی basic/diluted، attributable/consolidated، واحد، period basis، TTM یا approval را تعیین نمی‌کند.
- A41 در شواهد قدیمی فقط candidate basic EPS است؛ approval معنا، attribution، duration basis، unit/scale، ReportVersion/publication lineage و reported-vs-derived TTM هنوز وجود ندارد.
- بنابراین نباید با `metric_code='EPS'` به‌تنهایی query، TTM یا historical P/E تولید شود.

### 2.4 قرارداد Market و temporal provenance

`MarketDaily` شامل Jalali observation/trade date، قیمت، source و شناسهٔ ردیف است، اما برای هر observation فیلد واقعی `publication_at`، `availability_at` یا `first_recorded_at` ندارد. `MarketDailyCorrection.recorded_at` زمان ثبت correction است و زمان نخستین دسترسی observation را ثابت نمی‌کند. Query فعلی latest price on-or-before را انتخاب می‌کند، ولی availability تاریخی را ثابت نمی‌کند.

نتیجه: OD-02 و بخش زمانی Task 052 همچنان باز/blocked هستند. observation date یا ingestion time نباید جای availability time جا زده شود.

### 2.5 مسیر واقعی اجرای برنامه

- `src/forecast/service.py::generate_forecast`، `src/market/service.py::analyze_market_as_of_jalali` و valuation service از caller-owned `Session` استفاده می‌کنند.
- `src/decision/service.py::calculate_decision_as_of_jalali` Forecast، Fundamental و Market آماده را می‌گیرد، Stage 7 را اجرا می‌کند و نتیجه را به `DecisionEngine` می‌دهد.
- `src/api/app.py` routeهای auth، company، user، share، ingestion، Codal، backup، market extraction و diagnostics را ثبت می‌کند؛ route تحلیل/valuation/decision ثبت نشده است.
- `src/ui/application.py` صفحه‌های import و مدیریت را به هم وصل می‌کند؛ analytics coordinator یا مصرف‌کنندهٔ نتیجهٔ Stage 9 ندارد.
- تست `test_stage789_service_interface.py` مسیر واقعی market query، ValuationEngine و DecisionEngine را با SQLite in-memory اجرا می‌کند، اما Forecast/Fundamental/Market را helperهای تست می‌سازند. این تست handoff کتابخانه‌ای است، نه production E2E.
- owner هنوز product permission برای route تحلیل، مالکیت Session/transaction و مقصد/مصرف‌کنندهٔ نتیجهٔ Stage 9 را مشخص نکرده است.

## 3. تناقض‌ها و مرز اعتبار شواهد

1. برخی یادداشت‌های قدیمی Package 8، Task 029 را 3/8 نوشته‌اند؛ Master Packet جاری و S1 reconciliation آن را **4/8** ثبت می‌کنند. عدد رسمی 4/8 است و عدد 3/8 فقط سابقهٔ تاریخی است.
2. Wave Report در برخی addendumهای اجرایی، disposition گزارشی مثل `PARTIAL` برای Task 021 نوشته است، اما وضعیت رسمی Master Packet همچنان `OPEN` است. گزارش execution نباید status رسمی را silently تغییر دهد.
3. Stage 7 specification بخش‌های قدیمی Industry hierarchy را نگه داشته، اما OA1.4 آن‌ها را superseded کرده است. سیاست فعال: Industry P/E نه مبنای cheap/expensive است و نه Target P/E؛ فیلدهای Industry فقط legacy/informational می‌توانند باقی بمانند.
4. نتایج owner-reported مانند 177/6 یا 472 تست مربوط به scopeهای متمرکز و زمان‌های قبلی‌اند. هیچ‌کدام full suite، authentic PIT یا production E2E را اثبات نمی‌کنند. Agent نباید هیچ تستی اجرا کند یا این اعداد را به‌عنوان اجرای جدید گزارش کند.
5. `reply.md` فعلی گزارش DB است، نه گزارش active Stage 7. `temp.md` خالی است و S0 discovery report مورد انتظار وجود ندارد. نبود این فایل‌ها نباید با حدس یا بازسازی تاریخی جبران شود.
6. Working tree در ابتدای این بررسی تغییرات محلی متعددی خارج از این مأموریت داشت، از جمله فایل‌های operation logging، `prompt.md`، `new_prompt.md` و فایل‌های موقت pytest. این فایل‌ها متعلق به کار جاری کاربرند و نباید overwrite، reset، clean یا در scope Stage 7 ادغام شوند.

## 4. تحلیل مستقل OD-03

### نتیجهٔ فنی

قرارداد Evidence باید event-based، strict و fail-closed باشد. یک `effective_from` تایپی، hash تنها، synthetic test date، policy document یا assertion صرفاً ساختاری، برای تاریخی‌بودن کافی نیست. نبود evidence معتبر باید نتیجهٔ «نامعتبر/غیرقابل‌اثبات» بدهد، نه موفقیت.

حداقل اجزای لازم برای پذیرش evidence، که باید توسط owner تصویب و سپس با artifact واقعی آزموده شوند:

- source identity و reference/fingerprint immutable؛
- version/revision identity؛
- effective interval؛
- timestampهای جداگانهٔ first-recorded، publication و availability؛
- رابطهٔ قابل‌ردیابی بین source، fact، period و observation؛
- actor/approval/reason برای هر retroactive date یا backdating مجاز؛
- calibration/validation artifact شامل input fingerprint، method/version، output، reviewer/approval و threshold مصوب؛
- برای Benchmark P/E: company، financial period، EPS source/version، market observation/source/date و publication/availability linkage.

### آنچه کد فعلی ثابت می‌کند

کد فعلی در dated parameter selection fail-closed است و envelopeهای تاریخی را فقط structurally validate می‌کند و `valuation_eligible=False` نگه می‌دارد. این رفتار با اصول strict/fail-closed سازگار است، ولی قرارداد مصوب، vintage اصیل، calibration artifact یا source-backed benchmark تولید نمی‌کند. بنابراین OD-03 از نظر فنی جهت‌گیری مشخص دارد، اما از نظر رسمی **PENDING** است و مالک باید آن را تصویب و artifact واقعی فراهم کند.

### تصمیم اجرایی

تا قبل از approval رسمی و artifact واقعی:

- انتخاب مثبت historical parameter انجام نشود؛
- synthetic date به‌عنوان vintage پذیرفته نشود؛
- observation date به‌عنوان availability تلقی نشود؛
- hash تنها به‌عنوان timeline evidence پذیرفته نشود؛
- benchmark envelope ساختاری به valuation eligible تبدیل نشود؛
- calibration از مقادیر Genesis یا تست‌های synthetic ادعا نشود.

## 5. تحلیل مستقل OD-05

### مقایسهٔ معماری

**Path A — coordinator واقعی در API/Application Service:**

- یک request-scoped Session مشترک از entrypoint به coordinator و سرویس‌های read-side منتقل می‌کند؛
- company، period و Jalali cutoff را یک‌بار از request می‌گیرد و در همهٔ stages propagate می‌کند؛
- Stage 3، Stage 4، Stage 5 و Stage 8 را با caller واقعی اجرا/فراخوانی می‌کند؛
- Stage 7 و Stage 9 را از همان runtime results عبور می‌دهد؛
- نتیجهٔ runtime را به destination/consumer واقعی UI یا API برمی‌گرداند؛
- خروجی تحلیلی را persist نمی‌کند و transaction/session ownership را صریح می‌کند.

این مسیر با مرز فعلی سرویس‌ها سازگارتر است، چون سرویس‌ها caller-owned Session می‌گیرند، Forecast/Valuation/Decision نتیجهٔ runtime می‌دهند و persistence خروجی طبق OA1.7 ممنوع است. همچنین یک coordinator در لایهٔ application/API کمترین مسئولیت را به engineها تحمیل می‌کند.

**Path B — مستندسازی gap:**

- کم‌هزینه است و با کد فعلی سازگار است؛
- اما هیچ قابلیت تحلیل end-to-end یا نمایش نتیجه ایجاد نمی‌کند؛
- Tasks 020/032/036 blocked و 043 open باقی می‌مانند؛
- نباید به‌عنوان E2E یا readiness معرفی شود.

### تصمیم فنی و تصمیم رسمی

**تصمیم فنی پیشنهادی قطعی:** Path A، با coordinator در لایهٔ API/Application Service، یک Session مشترک request-scoped، اجرای read-only، و خروجی runtime به consumer UI/API.

**اما:** این تصمیم فنی، تأیید رسمی مالک نیست. OD-05 همچنان **PENDING** است تا مالک صریحاً موارد زیر را تعیین کند:

1. آیا تحلیل از طریق API/application مجاز و در product scope است؟
2. چه componentی مالک lifecycle Session و transaction است؟
3. request contract و نقش/permission چیست؟
4. نتیجهٔ Stage 9 دقیقاً کجا و توسط چه consumerای مصرف/نمایش داده می‌شود؟

تا این ورودی‌ها نیامده‌اند، coordinator placeholder، test-only coordinator، UI-owned Session، چند Session جداگانه یا route ظاهری نباید ساخته شود.

## 6. گیت‌ها و وابستگی‌های واقعی

| گیت | Taskهای وابسته | پیش‌نیاز واقعی | نتیجهٔ فعلی |
|---|---|---|---|
| G0 baseline | همه | Master Packet جاری، شواهد جدید، عدم تکرار audit بسته | قابل انجام فقط به‌صورت gate check؛ اگر شاهد جدید نیست، implementation متوقف شود |
| G1 OD-03 | 029، 052 و بخش تاریخی 038 | قرارداد evidence مصوب + vintage/calibration/benchmark artifact واقعی | BLOCKED |
| G2 EPS/OD-01 | 023، 024، 022، 027 | mapping مصوب EPS، attribution/basic-diluted، unit، period/YTD/standalone، reported/derived TTM و lineage | BLOCKED |
| G3 Market/OD-02 | 024، 052 | publication/availability/first-recorded evidence و data path سازگار | BLOCKED |
| G4 candidate set | 024، 030 | G2 و G3، completeness contract، temporal pairing و fallback rules | BLOCKED |
| G5 historical valuation | 022، 027، 030، 021 | candidateهای source-backed و historical forecast/market series سازگار | BLOCKED |
| G6 production path | 020، 032، 036، 043 | owner approval OD-05، permission، request contract، Session owner، Stage 9 consumer | BLOCKED/OPEN |
| G7 final review | 033، 037، 038، 034، 039، 040–047 | G1 تا G6 و owner-run tests | NOT READY |

## 7. برنامهٔ پیشنهادی ادامهٔ Stage 7

این برنامه جای Master Packet را نمی‌گیرد و status رسمی را تغییر نمی‌دهد. هر موج فقط پس از عبور از gate قبلی شروع می‌شود.

### Wave W0 — Entry gate و شناسایی شاهد جدید

**نوع:** audit کوتاه، report-only.  
**ورودی:** Master Packet، Wave Plan/Report، کد و تست‌های مرزی.  
**معیار پذیرش:** owner decision، artifact، کد یا test evidence جدید بعد از checkpoint قبلی دقیقاً شناسایی شود؛ اگر چیزی نیست، تکرار S4/S5 ممنوع و همهٔ implementation taskها BLOCKED/OPEN با دلیل باقی بمانند.  
**خروجی:** gate matrix و انتخاب اولین task dependency-cleared یا گزارش «هیچ taskی واجد شروع نیست».

### Wave W1 — OD-01/EPS contract و OD-02/market contract

این دو مسیر پس از دریافت inputهای مالک می‌توانند موازی باشند، چون فایل‌ها و قراردادهای متفاوت دارند.

**W1-A / Task 023:** mapping EPS را فقط از artifact و approval واقعی استخراج کن؛ A41 را candidate نگه دار مگر معنای آن تصویب شده باشد؛ TTM را reported یا derived بدون قرارداد انتخاب نکن.  
**AC:** mapping شامل attribution، basic/diluted، unit/scale، temporal type، duration basis، period interval، report version/publication و restatement/as-of rule باشد؛ نبود هر بخش fail-closed و با missing evidence گزارش شود.

**W1-B / Task 052 / OD-02:** قرارداد temporal market observation را با publication/availability/first-recorded evidence واقعی مشخص کن.  
**AC:** trade/Jalali date با availability قاطی نشود؛ source/version/revision linkage و duplicate/correction semantics روشن باشد؛ نبود evidence، historical PIT را eligible نکند.

### Wave W2 — OD-03 و Task 029

پس از approval رسمی OD-03، evidence contract را در boundary مناسب پیاده و با artifact واقعی validate کن؛ قبل از آن schema یا policy حدسی اضافه نکن.

**AC:** dated parameter فقط با evidence معتبر انتخاب شود؛ backdating بدون approval/reason رد شود؛ vintage source-linked و immutable باشد؛ calibration artifact قابل بازتولید و threshold آن approved باشد؛ benchmark provenance کامل و قابل اعتبارسنجی باشد؛ در هر نقص، fail-closed. تست‌های synthetic فقط guard را ثابت کنند و به‌عنوان historical evidence شمرده نشوند.

### Wave W3 — OA1.5 candidate enumeration/fallback

پس از W1-A و W1-B، Task 024 یک candidate contract واقعی برای EPS + market observation بسازد.

**AC:** آخرین complete/valid set بر اساس company، period، source/version، cutoff و temporal compatibility انتخاب شود؛ دادهٔ ناقص جدیدتر به آخرین set کامل قبلی fallback کند؛ تاریخ/version واقعی، هشدار incomplete و فهرست دقیق missing inputs ثبت شود؛ نبود set کامل fail-closed؛ cross-company، cross-period یا forecast-version stitching ممنوع.

### Wave W4 — historical Forward P/E و رد precomputed path

پس از candidate contract و historical forecast provenance، Taskهای 022 و 027 و بخش OA1 مربوط به Task 030 اجرا شوند.

**AC:** same-company historical Forward P/E تنها مبنای active cheap/expensive باشد؛ current Forward P/E، historical Forward series، statistics، relative assessment و provenance جدا باشند؛ TTM historical فقط context جداگانه باشد؛ Industry هیچ اثر active نداشته باشد؛ numeric precomputed P/E بدون raw source/provenance رد شود؛ full PIT فقط با evidence واقعی اعلام شود.

نکتهٔ مهم: یک `CompanyForecastResult` فعلی یا Stage 5 period list به‌تنهایی historical forecast-vintage series نیست. اگر series قابل‌بازسازی با provenance وجود ندارد، Task 022 باید BLOCKED بماند و series مصنوعی ساخته نشود.

### Wave W5 — OD-05 Path A و production coordinator

فقط بعد از approval رسمی OD-05 اجرا شود. Path A technical baseline ثابت می‌ماند.

**AC:** API/application entrypoint واقعی، permission، request contract، یک Session مشترک request-scoped، transaction/error lifecycle روشن، propagation هویت و cutoff، فراخوانی واقعی upstreamها، Stage 7/9 handoff و consumer نتیجهٔ Stage 9 وجود داشته باشد؛ خروجی تحلیلی persist نشود؛ تست از مسیر واقعی اجرا شود، نه helper result یا coordinator ساختگی.

### Wave W6 — regression و final review

پس از W2 تا W5، Taskهای 021، 033، 037، 038 و exit taskهای 034/039 و criteria 040–047 بررسی شوند.

**AC:** هر AC زنجیرهٔ `Task/AC → Source/Contract → Change → Test → Owner Evidence` داشته باشد؛ focused tests و full suite را فقط owner اجرا کند؛ test result دقیق و scope آن ثبت شود؛ هیچ blocked criterion به‌عنوان DONE ثبت نشود؛ Stage 7 فقط در صورت عبور واقعی از exit criteria بسته شود.

### امکان اجرای موازی

- W1-A (EPS/OD-01) و W1-B (Market/OD-02) پس از فراهم‌شدن owner inputs مستقل‌اند.
- W2 (OD-03) و W5 (OD-05) پس از تصمیم‌های رسمی می‌توانند در شاخه‌های کاری جدا و بدون دست‌زدن به فایل‌های مشترک اجرا شوند.
- W3 به W1-A/W1-B وابسته است و W4 به W3 و evidence تاریخی وابسته است.
- W6 آخرین مرحله است و تا جمع‌شدن خروجی‌های قبلی اجرا نمی‌شود.

## 8. فرمان‌های تست برای owner

Agent نباید هیچ‌کدام را اجرا کند؛ پس از تغییرات مجاز، owner بر اساس scope واقعی اجرا کند:

### مرز فعلی Stage 7/9

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py -q
```

### مرزهای market/forecast در صورت تغییر آن‌ها

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage8_market_service.py src\tests\test_market_history_query.py src\tests\test_stage5_forecast.py src\tests\test_stage6_production_pipeline.py -q
```

### اجرای کامل پس از تکمیل همهٔ تغییرات

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests -q
```

هر گزارش باید تعداد دقیق pass/fail/skip، warningها و scope فرمان را ذکر کند. focused pass به‌تنهایی full suite، PIT، calibration یا production E2E نیست.

## 9. محدودیت‌های تغییر

- `WORKFLOW_RULES.md` و `stage7/STAGE7_MASTER_WORKING_PACKET.md` مطلقاً تغییر نکنند.
- status رسمی Taskها فقط توسط ChatGPT و بر اساس evidence کافی تغییر می‌کند.
- هیچ migration، schema change، operational database access/write، seed، backup/restore یا DB Wave انجام نشود.
- هیچ live market-provider request ارسال نشود.
- هیچ Git operation، branch، commit، push، merge یا PR انجام نشود.
- داده، workbook، mapping، EPS semantics، TTM formula، threshold، parameter date، provenance یا route را حدس نزن.
- خروجی تحلیلی Stage 5/7/9 در DB persist نشود.
- تغییرات محلی خارج از scope overwrite یا discard نشوند.
- تست‌ها توسط owner اجرا می‌شوند؛ agent فقط command دقیق و انتظار پذیرش را ارائه می‌دهد.

## 10. جمع‌بندی

Stage 7 از نظر معماری طراحی‌شده و بخشی از guardها، OA1.6، version enforcement و مرز fail-closed موجود است؛ اما Stage 7 آمادهٔ اعلام تکمیل نیست. موانع اصلی واقعی عبارت‌اند از قرارداد و evidence EPS/TTM، availability زمانی market، OD-03 evidence/vintage/calibration، candidate selector OA1.5 و production coordinator/consumer تحت OD-05. دو فایل خروجی این مأموریت عبارت‌اند از:

- `stage7/STAGE7_PROMPT_PREPARATION_REPORT.md`
- `stage7/STAGE7_NEXT_EXECUTION_PROMPT.md`

هیچ کد، تست، migration، database operation یا Git write در این مأموریت انجام نشد.
