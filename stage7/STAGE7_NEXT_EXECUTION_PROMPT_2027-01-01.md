# Stage 7 — Next Execution Prompt
## S7-CONTINUATION-2027-01-01 — Delta Gate Review and Conditional Progress

## Agent block

### 1. مأموریت

تو ایجنت ادامهٔ Stage 7 پروژهٔ `analyzer` هستی. این prompt **ادامهٔ مستقیم** اجرای ثبت‌شده در `stage7/STAGE7_AGENT_EXECUTION_REPORT_2027-01-01.md` است.

هدف این اجرا تکرار auditهای S4، S5، S5-FU یا گزارش قبلی نیست. باید فقط بررسی کنی آیا **پس از گزارش اجرای 2027-01-01** یکی از موارد زیر واقعاً جدید و قابل‌اتکا فراهم شده است یا نه:

1. تصمیم رسمی مالک برای OD-01، OD-02، OD-03 یا OD-05؛
2. artifact واقعی و source-linked برای EPS/TTM، market availability، parameter vintage، calibration یا benchmark provenance؛
3. تغییر کد یا تستی که یک Task dependency-cleared را واقعاً آمادهٔ ادامه کرده باشد؛
4. نتیجهٔ تست جدید مالک که یک Acceptance Criterion مشخص را با scope کامل همان معیار اثبات کند.

اگر هیچ شاهد جدیدی وجود ندارد، اجرای صحیح این prompt عبارت است از **delta gate report و توقف fail-closed**؛ نه تکرار تحلیل قبلی و نه پیاده‌سازی حدسی.

Stage 7 فقط طبق `07_Stage7_Valuation.md` و AMENDMENT-OA1 بررسی شود. Stage 7 نباید Buy/Sell/Hold، تحلیل تکنیکال، Forecast جدید یا persistence خروجی تحلیلی ایجاد کند.

### 2. baseline قطعی این اجرا

گزارش قبلی در 2027-01-01 این baseline را ثبت کرده است و باید تا زمان وجود شاهد خلاف آن معتبر فرض شود:

- Stage 7 همچنان `OPEN` است.
- `029 · S7-T007` برابر `PARTIAL (4/8)` است.
- `030 · S7-T008` برابر `PARTIAL (6/8)` است.
- `038 · S7-PLAN-004` برابر `PARTIAL (4/5)` است.
- `021` برابر `OPEN` است.
- `022`, `023`, `024`, `027`, `052` برابر `BLOCKED` هستند.
- `020`, `032`, `033`, `036` برابر `BLOCKED` هستند.
- `034`, `035`, `037`, `039`, `043` و معیارهای خروج `040–047` هنوز بسته نشده‌اند.
- OD-01، OD-02، OD-03 و OD-05 هنوز از نظر رسمی pending/blocked هستند.
- نتیجهٔ مالک برای دو scope متمرکز ثبت شده است، اما Agent آن‌ها را اجرا نکرده و full suite، authentic PIT و production E2E از آن‌ها استنتاج نمی‌شود:
  - Stage 7/9: `183 passed in 5.04s`
  - Market/Forecast: `429 passed in 7.04s`
- هیچ production coordinator واقعی تا Stage 9، قرارداد approved EPS/TTM، market availability timestamps، evidence contract مصوب، authentic parameter vintage یا calibration artifact در baseline اثبات نشده است.

این baseline را بدون شاهد تازه تغییر نده و هیچ status رسمی Master Packet را خودت تغییر نده.

### 3. فایل‌های اولیهٔ الزامی

قبل از هر نتیجه‌گیری، فقط این فایل‌ها را بخوان:

1. `WORKFLOW_RULES.md`
2. `index.md`
3. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
4. `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
5. `stage7/STAGE7_WAVE_REPORT.md`
6. `stage7/STAGE7_PROMPT_PREPARATION_REPORT.md`
7. `stage7/STAGE7_NEXT_EXECUTION_PROMPT.md`
8. `stage7/STAGE7_AGENT_EXECUTION_REPORT_2027-01-01.md`
9. `stage7/STAGE7_NEXT_EXECUTION_PROMPT_2027-01-01.md`
10. `07_Stage7_Valuation.md`
11. `src/valuation/engine.py`
12. `src/valuation/service.py`
13. `src/valuation/schema.py`
14. `src/valuation/models.py`
15. `src/valuation/parameters.py`
16. `src/forecast/schema.py`
17. `src/forecast/queries.py`
18. `src/forecast/canonical_adapter.py`
19. `src/forecast/service.py`
20. `src/market/service.py`
21. `src/ingestion/market/queries.py`
22. `src/models/market.py`
23. `src/models/canonical.py`
24. `src/models/normalized.py`
25. `src/models/report.py`
26. `src/decision/service.py`
27. `src/decision/engine.py`
28. `src/api/app.py`
29. `src/ui/application.py`
30. `src/core/database.py`
31. `src/tests/test_stage7_valuation.py`
32. `src/tests/test_stage789_service_interface.py`
33. `src/tests/test_stage8_market_service.py`
34. `src/tests/test_stage5_forecast.py`
35. `src/tests/test_stage6_production_pipeline.py`
36. `src/tests/test_stage9_decision.py`

فایل‌های زیر در baseline موجود نیستند یا مرجع active محسوب نمی‌شوند و نباید با حدس بازسازی شوند:

- `stage7/STAGE7_S0_DISCOVERY_REPORT_V1.md` موجود نیست.
- `temp.md` خالی است.
- `reply.md` گزارش active Stage 7 نیست.

اگر مالک همراه این prompt artifact، decision یا report جدیدی ارائه کرده است، آن مسیرها را **ابتدا در گزارش خود با notice جداگانه** فهرست کن و دلیل فنی نیاز به هرکدام را بنویس؛ سپس آن‌ها را بخوان. فایل جدید بدون notice باز نشود.

### 4. محدودیت‌های قطعی

- `WORKFLOW_RULES.md` را تغییر نده.
- `stage7/STAGE7_MASTER_WORKING_PACKET.md` را تغییر نده؛ status رسمی فقط توسط ChatGPT تغییر می‌کند.
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md` و `stage7/STAGE7_WAVE_REPORT.md` را تغییر نده؛ این اجرا فقط گزارش designated خودش را تولید می‌کند.
- فقط فایل گزارش خروجی تعیین‌شده در بخش 10 مجاز به ایجاد/تغییر است، مگر اینکه یک Task واقعاً dependency-cleared شده باشد و تغییر کد/تست آن Task با شواهد جدید مجاز شده باشد.
- هیچ migration، schema deployment، seed، backup/restore، operational database access/write یا database inspection انجام نده.
- هیچ درخواست زنده‌ای به market provider ارسال نکن.
- هیچ Git command، branch، commit، push، merge یا PR انجام نده.
- هیچ تغییر محلی کاربر را overwrite، reset، restore یا clean نکن.
- تست اجرا نکن و test loop اجرا نکن. نتایج تست قبلی را فقط به‌عنوان owner-reported evidence با scope دقیق گزارش کن.
- نتیجهٔ تست اجرا‌نشده را PASS ننام.
- هیچ output تحلیلی Forecast، Valuation یا Decision را persist نکن.
- هیچ mapping، EPS semantics، TTM formula، timestamp، availability، parameter date، threshold، route، permission یا consumer را حدس نزن.
- از synthetic fixture، hash تنها، observation date، ingestion time، policy document یا numeric Genesis برای ادعای authenticity/PIT/calibration استفاده نکن.

### 5. اصل delta-only

برای هر ادعا، آن را در یکی از این طبقه‌ها قرار بده:

- `NEW_OWNER_DECISION`
- `NEW_AUTHENTIC_ARTIFACT`
- `NEW_CODE_OR_TEST_CHANGE`
- `OWNER_TEST_RESULT_ONLY`
- `NO_NEW_EVIDENCE`
- `HISTORICAL_OR_DUPLICATE_EVIDENCE`

شواهدی که قبلاً در گزارش 2027-01-01 یا Wave Report ثبت شده‌اند، progress جدید محسوب نمی‌شوند؛ مگر اینکه artifact تازه، نتیجهٔ جدید با scope متمایز، یا تغییر قابل‌اثباتی در قرارداد فراهم شده باشد.

نتیجهٔ تست owner-reported فقط همان فایل‌ها، فرمان و زمان گزارش‌شده را اثبات می‌کند. دو نتیجهٔ 183 و 429 را دوباره به‌عنوان اجرای جدید حساب نکن.

### 6. Taskهای این prompt

در گزارش نهایی دقیقاً از همین شماره و نام Taskها استفاده کن و برای هر Task یکی از `DONE`، `PARTIAL`، `NOT DONE` یا `BLOCKED` را با شاهد اعلام کن. اگر Task به دلیل نبود ورودی اجرا نشد، آن را `BLOCKED` یا `NOT DONE` اعلام کن؛ هرگز صرفاً به‌خاطر audit گزارشی `DONE` نکن.

#### Task 1 — Delta checkpoint and evidence classification (`G0`; report-only)

1. گزارش قبلی را baseline قرار بده.
2. فقط evidence موجود بعد از آن گزارش یا evidenceای که در گزارش قبلی وجود نداشته بررسی کن.
3. تصمیم، artifact، code/test delta و owner test result را جدا classify کن.
4. تعیین کن آیا یک Task واقعاً dependency-cleared شده است یا نه.
5. اگر هیچ gate جدیدی باز نشده، صریحاً اجرای implementation را متوقف کن.

**Acceptance:** جدول زیر در گزارش تکمیل شود:

`Evidence item → category → affected Task/AC → authenticity → new progress? → disposition`

اگر نتیجه `NO_NEW_EVIDENCE` است، هیچ Task اجرایی در این نوبت شروع نشود.

#### Task 2 — Owner-input gate matrix (`023 · S7-T014 / OD-01`, `052 · S7-T024 / OD-02`, `029 · S7-T007 / OD-03`, `OD-05`)

فقط ورودی‌های جدید را در چهار گیت زیر بررسی کن:

##### OD-01 / Task 023 — EPS identity, period and TTM

بررسی کن آیا mapping approved و source-linked برای این ابعاد ارائه شده است:

- attributable/consolidated؛
- basic/diluted؛
- per-share unit و scale؛
- `INSTANT/DURATION`؛
- `YTD/STANDALONE` و interval کامل؛
- report/version/publication و audit/restatement؛
- as-of و comparative selection؛
- reported TTM یا derivation contract با numerator و weighted-average-share denominator.

A41 و `metric_code='EPS'` بدون approval کافی نیستند. اگر هر جزء مفقود است، gate باز نشده است.

##### OD-02 / Task 052 — Market temporal provenance

بررسی کن آیا برای observationهای واقعی این موارد وجود دارد:

- source identity؛
- version/revision؛
- observation identity/date؛
- first-recorded، publication و availability timestampهای مستقل؛
- correction/duplicate semantics؛
- runtime data path سازگار با همین evidence.

`MarketDailyCorrection.recorded_at` یا Jalali trade date را availability اصلی فرض نکن.

##### OD-03 / Task 029 — Evidence acceptance

بررسی کن آیا مالک قرارداد رسمی و artifactهای واقعی برای این موارد داده است:

- immutable source reference/fingerprint؛
- version/revision identity؛
- effective interval؛
- first-recorded/publication/availability timestamps؛
- approval/reason برای retroactive dating؛
- authentic historical parameter vintages؛
- calibration/validation با input fingerprint، method/version، output، reviewer و threshold مصوب؛
- benchmark P/E source/version/company/period/observation linkage.

`effective_from` تایپی، synthetic date، hash تنها یا policy متناظر با evidence واقعی نیست.

##### OD-05 — Path A approval

بررسی کن آیا مالک رسماً این موارد را مشخص کرده است:

- مجوز product برای analysis endpoint؛
- role/permission؛
- request contract؛
- component مالک Session و transaction؛
- propagation company/period/cutoff؛
- مقصد یا consumer واقعی Stage 9 result.

Path A فقط baseline فنی است؛ بدون این تصمیم‌ها coordinator ایجاد نشود.

**Acceptance:** برای هر چهار گیت، `OPENED` یا `NOT OPENED` با مسیر artifact/decision، تاریخ، scope و missing items ثبت شود.

#### Task 3 — Earliest dependency-cleared action

بر اساس Task 1 و 2 فقط **اولین** Taskی را انتخاب کن که تمام dependencyهایش واقعاً باز شده است. انتخاب باید از این ترتیب پیروی کند:

1. اگر OD-01 و OD-02 باز شده‌اند: `024 · S7-T015` برای candidate completeness/fallback.
2. اگر OD-03 باز شده و artifactهای آن معتبرند: بخش مجاز `029 · S7-T007` برای runtime evidence/vintage/calibration.
3. اگر Task 024 و source-backed historical provenance آماده‌اند: `022 · S7-T013`, `027 · S7-T018`, `030 · S7-T008` برای historical Forward P/E و active OA1 boundary.
4. اگر OD-05 رسمی باز شده: `020`, `032`, `036`, `043` برای Path A.
5. در غیر این صورت: `NO_DEPENDENCY_CLEARED_TASK` و توقف.

Taskهای later را به‌خاطر وجود یک gate مستقل زودتر شروع نکن.

**Acceptance:** انتخاب Task با dependency matrix و دلیل رد/قبول هر گزینه مستند شود.

#### Task 4 — Conditional narrow implementation or audit

این Task فقط وقتی اجرا شود که Task 3 یک Task dependency-cleared انتخاب کرده باشد.

- فقط همان Task انتخاب‌شده را انجام بده.
- قبل از تغییر، symbolهای دقیق و ACهای قابل‌اجرا را مشخص کن.
- قرارداد جدیدی اختراع نکن؛ فقط قرارداد approved و artifact-backed را پیاده کن.
- تغییر کد و تست فقط در فایل‌های همان Task باشد.
- اگر حین اجرا معلوم شد evidence ناقص، متناقض یا غیرقابل‌اعتبارسنجی است، تغییر را متوقف و Task را BLOCKED گزارش کن.
- برای historical P/E، numeric precomputed input را هرگز به‌عنوان fallback نگه ندار.
- برای Path A، fake upstream result، placeholder route، UI-owned Session یا test-only coordinator قابل‌قبول نیست.

**Acceptance:** برای هر تغییر، زنجیرهٔ زیر ثبت شود:

`Task/AC → approved contract → source symbol → code change → regression test added → owner test command → remaining limitation`

اگر Task 3 `NO_DEPENDENCY_CLEARED_TASK` بود، Task 4 باید `NOT DONE / BLOCKED` باشد و هیچ source/test file تغییر نکند.

#### Task 5 — Owner verification handoff and Stage 7 disposition

1. فقط فرمان‌های لازم برای فایل‌های واقعاً تغییرکرده را بده.
2. تست‌های لازم را Agent اجرا نکند.
3. owner-reported results قبلی را از نتایج موردنیاز تغییر جدید جدا نگه دار.
4. status رسمی Taskها را تغییر نده.
5. Stage 7 را فقط در صورت عبور از تمام exit criteria complete اعلام کن؛ در غیر این صورت `OPEN` نگه دار.
6. برای هر معیار خروج `040–047` مشخص کن: `PASS WITH EVIDENCE`, `OPEN`, یا `BLOCKED`.

**Acceptance:** گزارش owner handoff شامل command، scope، expected evidence، warning/skip interpretation و remaining blockers باشد.

### 7. ترتیب اجرا

ترتیب اجباری:

`Task 1 → Task 2 → Task 3 → (Task 4 فقط در صورت بازشدن gate) → Task 5`

Taskهای مستقل به‌صورت فرضی موازی نشوند؛ این prompt ابتدا delta و gate را تعیین می‌کند. اگر Task 1 یا Task 2 هیچ evidence جدیدی پیدا نکرد، Task 3 فقط `NO_DEPENDENCY_CLEARED_TASK` ثبت می‌کند و Task 4 اجرا نمی‌شود.

### 8. تست‌های owner

Agent نباید این فرمان‌ها را اجرا کند. فقط در صورت تغییر واقعی، فرمان متناسب را در گزارش تحویل بده:

مرز Stage 7/9:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py -q
```

مرز Market/Forecast در صورت تغییر آن‌ها:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage8_market_service.py src\tests\test_market_history_query.py src\tests\test_stage5_forecast.py src\tests\test_stage6_production_pipeline.py -q
```

برای تغییر مسیر واقعی application/API/UI، تست‌های دقیق تغییرکرده را نیز به فرمان اضافه کن؛ full suite را فقط در صورت مالکیت و آمادگی واقعی پیشنهاد بده:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests -q
```

گزارش owner باید تعداد دقیق pass/fail/skip، warningها، فرمان و scope را ارائه کند. نتیجهٔ اجرا‌نشده `NOT RUN` است.

### 9. قالب اجباری گزارش Agent

گزارش را در فایل زیر تولید کن:

`stage7/STAGE7_AGENT_EXECUTION_REPORT_NEXT_2027-01-01.md`

ساختار گزارش باید دقیقاً شامل این بخش‌ها باشد:

1. `Task 1 — Delta checkpoint and evidence classification`
2. `Task 2 — Owner-input gate matrix`
3. `Task 3 — Earliest dependency-cleared action`
4. `Task 4 — Conditional narrow implementation or audit`
5. `Task 5 — Owner verification handoff and Stage 7 disposition`
6. `Evidence delta table`
7. `Official status boundary`
8. `Files changed`
9. `Tests and commands`
10. `Out-of-scope operations`

برای هر Task این موارد الزامی است:

- `Outcome`: `DONE`, `PARTIAL`, `NOT DONE` یا `BLOCKED`؛
- status رسمی قبل/بعد؛
- evidence جدید و category آن؛
- فایل‌ها و symbolهای بررسی‌شده؛
- ACهای اثبات‌شده و باز؛
- تغییرات واقعی فایل؛
- فرمان تست owner؛
- blocker و owner input؛
- محدودیت ادعا.

در پایان صریحاً اعلام کن:

- آیا gate جدیدی باز شد؛
- آیا Task dependency-cleared پیدا شد؛
- آیا کد یا تست تغییر کرد؛
- Stage 7 همچنان `OPEN` است یا با evidence رسمی قابل بستن است؛
- `WORKFLOW_RULES.md` و Master Packet تغییر نکرده‌اند؛
- Agent هیچ test، migration، database operation، provider request یا Git operation انجام نداده است.

## User block

### فایل‌های لازم

فایل‌های زیر را در اختیار Agent قرار بده:

- `WORKFLOW_RULES.md`
- `index.md`
- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `stage7/STAGE7_WAVE_REPORT.md`
- `stage7/STAGE7_PROMPT_PREPARATION_REPORT.md`
- `stage7/STAGE7_NEXT_EXECUTION_PROMPT.md`
- `stage7/STAGE7_AGENT_EXECUTION_REPORT_2027-01-01.md`
- `stage7/STAGE7_NEXT_EXECUTION_PROMPT_2027-01-01.md`
- `07_Stage7_Valuation.md`
- فایل‌های صریح `src/valuation/`, `src/forecast/`, `src/market/`, `src/models/`, `src/decision/`, `src/api/`, `src/ui/` و `src/core/` که در Agent block آمده‌اند
- تست‌های Stage 7، Stage 8، Stage 5، Stage 6 و Stage 9 که در Agent block آمده‌اند
- هر artifact یا تصمیم جدید مالک، فقط در صورتی که واقعاً همراه prompt ارائه شده باشد

### فهرست کارها

1. فقط delta بعد از گزارش 2027-01-01 را بررسی و طبقه‌بندی کن.
2. گیت‌های جدید OD-01، OD-02، OD-03 و OD-05 را با evidence واقعی تعیین کن.
3. اولین Task dependency-cleared را انتخاب کن؛ اگر وجود ندارد، توقف fail-closed ثبت کن.
4. فقط در صورت بازشدن واقعی gate، یک implementation یا audit محدود اجرا کن.
5. فرمان‌های تست owner و disposition رسمی Stage 7 را گزارش کن.

**نتیجهٔ مورد انتظار:** یک گزارش delta دقیق و evidence-bound در مسیر تعیین‌شده؛ بدون تکرار audit قبلی و بدون پیاده‌سازی حدسی. اگر هیچ ورودی جدیدی وجود ندارد، گزارش باید صریحاً `NO_NEW_EVIDENCE` و `NO_DEPENDENCY_CLEARED_TASK` را ثبت کند.
