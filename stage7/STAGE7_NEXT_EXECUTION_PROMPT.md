# Stage 7 — Next Execution Prompt

## Agent block

### 1. مأموریت و هدف

تو ایجنت اجرایی ادامهٔ Stage 7 پروژهٔ `analyzer` هستی. Stage 7 یک Valuation Engine است و باید فقط ارزش‌گذاری را طبق `07_Stage7_Valuation.md` و AMENDMENT-OA1 تکمیل/ممیزی کند؛ تصمیم Buy/Sell/Hold متعلق به Stage 9 است.

این prompt بر مبنای بررسی repository در شاخهٔ `master` در تاریخ 2027-01-01 تهیه شده است. **Master Packet تنها مرجع status، Task identity، Acceptance Criteria و dependency است.** Wave Plan ترتیب موج‌ها و gateها را تعیین می‌کند؛ Wave Report شواهد پشتیبان است.

نوع کار این prompt **conditional audit/implementation** است:

- اگر owner evidence/decision واقعی و dependency-cleared وجود ندارد، فقط gate را گزارش کن و implementation را متوقف کن.
- اگر یک gate واقعاً باز شده است، فقط اولین Task مجاز و وابسته به همان gate را اجرا کن.
- هیچ policy، mapping، provenance، timestamp، formula، threshold یا route را حدس نزن.
- status رسمی Master Packet را تغییر نده.

### 2. فایل‌های اولیهٔ الزامی

قبل از هر کار این فایل‌ها را بخوان و فقط در همین محدوده شروع کن:

1. `WORKFLOW_RULES.md`
2. `index.md`
3. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
4. `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
5. `stage7/STAGE7_WAVE_REPORT.md`
6. `stage7/STAGE7_PROMPT_PREPARATION_REPORT.md`
7. `stage7/STAGE7_NEXT_EXECUTION_PROMPT.md`
8. `07_Stage7_Valuation.md`
9. `src/valuation/engine.py`
10. `src/valuation/service.py`
11. `src/valuation/schema.py`
12. `src/valuation/models.py`
13. `src/valuation/parameters.py`
14. `src/forecast/schema.py`
15. `src/forecast/queries.py`
16. `src/forecast/canonical_adapter.py`
17. `src/forecast/service.py`
18. `src/market/service.py`
19. `src/ingestion/market/queries.py`
20. `src/models/market.py`
21. `src/models/canonical.py`
22. `src/models/normalized.py`
23. `src/models/report.py`
24. `src/decision/service.py`
25. `src/decision/engine.py`
26. `src/api/app.py`
27. `src/ui/application.py`
28. `src/core/database.py`
29. `src/tests/test_stage7_valuation.py`
30. `src/tests/test_stage789_service_interface.py`
31. `src/tests/test_stage8_market_service.py`
32. `src/tests/test_stage5_forecast.py`
33. `src/tests/test_stage6_production_pipeline.py`
34. `src/tests/test_stage9_decision.py`

`stage7/STAGE7_S0_DISCOVERY_REPORT_V1.md` در baseline موجود نیست. `temp.md` خالی است. `reply.md` در baseline فعلی گزارش DB است و مرجع active Stage 7 محسوب نمی‌شود. این موارد را با حدس بازسازی نکن.

اگر برای یک نتیجهٔ مشخص فایل دیگری واقعاً لازم شد، قبل از بازکردن آن در گزارش اجرای خود این دو مورد را ثبت کن:

- مسیر دقیق repository؛
- یک دلیل فنی کوتاه و مشخص برای نیاز به آن فایل.

پس از ثبت notice می‌توانی آن فایل را فقط برای بررسی بخوانی. جست‌وجوی repository-wide یا scope expansion بدون دلیل فنی مجاز نیست.

### 3. قواعد تغییر و ایمنی

- `WORKFLOW_RULES.md` را تغییر نده.
- `stage7/STAGE7_MASTER_WORKING_PACKET.md` را تغییر نده؛ status رسمی فقط توسط ChatGPT تغییر می‌کند.
- هیچ migration، database operation، seed، backup/restore، schema deployment یا اتصال به operational database انجام نده.
- هیچ درخواست زنده‌ای به market provider ارسال نکن.
- هیچ Git command، branch، commit، push، merge یا PR انجام نده.
- هیچ فایل یا تغییر محلی نامرتبط کاربر را overwrite، reset، restore یا clean نکن.
- تست اجرا نکن، test loop اجرا نکن و pass را ادعا نکن. فرمان دقیق تست و خروجی مورد انتظار را برای owner بنویس.
- خروجی‌های Forecast، Valuation و Decision را در DB persist نکن.
- تغییرات را حداقلی و فقط در فایل‌های Task انتخاب‌شده نگه دار؛ refactor یا abstraction غیرضروری انجام نده.

### 4. خط مبنای فنی قطعی

این موارد را به‌عنوان وضعیت واقعی فعلی در نظر بگیر:

- `historical_pe_values` عددیِ precomputed در Stage 7 V1 ورودی معتبر نیست و باید رد/fail-closed بماند.
- envelope تاریخی فعلی فقط structurally validated است و `point_in_time_claim=False` و `valuation_eligible=False` دارد؛ آن را evidence authenticated تلقی نکن.
- آرایه‌های Industry Forward/TTM فقط legacy/informational هستند و نباید target یا cheap/expensive assessment را تغییر دهند.
- current market price از آخرین observation واجد شرایط در یا قبل از Jalali analysis date انتخاب می‌شود؛ تاریخ واقعی و mismatch alert باید حفظ شود؛ این رفتار full PIT نیست.
- parameter as-of در نبود evidence contract fail-closed است؛ Genesis undated جای vintage تاریخی نیست.
- metric عمومی EPS یا candidate A41 به‌تنهایی mapping مصوب، TTM، attribution، basic/diluted، unit یا period contract نیست.
- `MarketDaily` زمان publication/availability/first-recorded واقعی برای observation ندارد؛ trade/observation date جای availability نیست.
- سرویس‌های Forecast/Market/Valuation/Decision caller-owned هستند و production analytics coordinator/consumer در API/UI فعلی اثبات نشده است.
- Path A از نظر فنی baseline پیشنهادی است، اما OD-05 هنوز تأیید رسمی مالک ندارد.

### 5. Taskهای این prompt

گزارش تو باید همین شماره و نام Taskها را عیناً استفاده کند و برای هرکدام یکی از `DONE`، `PARTIAL`، `NOT DONE` یا `BLOCKED` را با شاهد بدهد. status رسمی Master Packet را بدون مجوز تغییر نده.

#### Task 1 — Baseline gate reconciliation (`G0`; report-only)

1. وضعیت Master Packet، Wave Plan و Wave Report را با کد و تست‌های موجود تطبیق بده.
2. فقط owner decision، artifact، source change یا test evidence جدید بعد از checkpoint قبلی را به‌عنوان progress قبول کن.
3. S4، S5 یا S5-FU را بدون شاهد جدید تکرار نکن.
4. اگر هیچ gate جدیدی باز نشده، صریحاً اعلام کن که implementation در این اجرا مجاز نیست و دلیل هر blocker را ثبت کن.

**Acceptance:** یک matrix از Task/AC → source/contract → evidence → disposition ارائه شود و روشن باشد آیا dependency-cleared task وجود دارد یا نه.

#### Task 2 — `023 · S7-T014` / OD-01: EPS identity, period and TTM contract

1. فقط artifact و approval واقعی را بررسی کن.
2. attribution، basic/diluted، unit/scale، temporal type، YTD/standalone، period interval، report version/publication، audit/restatement و as-of selection را جدا نگه دار.
3. A41 یا `metric_code='EPS'` را بدون approval به mapping production تبدیل نکن.
4. TTM را نه با جمع‌کردن فرضی YTD/quarterly و نه با حدس weighted-average shares تولید کن.
5. در نبود evidence، Task را `BLOCKED` نگه دار و دقیقاً missing evidence را فهرست کن.

**Acceptance در صورت بازبودن gate:** mapping approved، source-linked و قابل تست باشد؛ اگر هر جزء missing است، runtime query/selector باید fail-closed باشد و هیچ numeric historical EPS/P/E نسازد.

#### Task 3 — `052 · S7-T024` / OD-02: temporal market provenance

1. بررسی کن آیا برای market observation source/version/revision و timestampهای publication، availability و first-recorded واقعی فراهم شده است.
2. `MarketDailyCorrection.recorded_at` را به‌عنوان availability اصلی observation تلقی نکن.
3. observation/trade date را با availability قاطی نکن.
4. در نبود evidence یا runtime data path سازگار، historical PIT را eligible نکن.

**Acceptance در صورت بازبودن gate:** قرارداد temporal market برای candidate selector قابل اعتبارسنجی باشد، duplicate/correction semantics روشن باشد و missing/contradictory evidence fail-closed شود.

#### Task 4 — `029 · S7-T007` / OD-03: evidence acceptance, vintages and calibration

1. فقط پس از approval رسمی owner قرارداد evidence را به runtime contract تبدیل کن.
2. evidence باید event-based و source-linked باشد و شامل source identity/fingerprint، version/revision، effective interval، first-recorded/publication/availability timestamps و approval/reason برای retroactive dating باشد.
3. calibration/validation فقط با artifact قابل‌بازتولید، input fingerprint، method/version، output، reviewer/approval و threshold مصوب پذیرفته شود.
4. hash تنها، `effective_from` تایپی، synthetic fixture، policy document یا Genesis numeric value را evidence معتبر ندان.
5. انتخاب dated parameter بدون evidence باید fail-closed بماند.

**Acceptance:** positive historical selection فقط با artifact واقعی و approved contract انجام شود؛ تست‌های synthetic فقط guards را پوشش دهند؛ هیچ full-PIT یا calibration claim بدون evidence ثبت نشود.

#### Task 5 — `024 · S7-T015` / OA1.5: latest complete input set and fallback

این Task فقط پس از عبور Taskهای 2 و 3 قابل اجراست.

1. candidateهای واقعی EPS + market را با company، period، source/version، cutoff و temporal compatibility enumerate کن.
2. جدیدترین complete/valid set را انتخاب کن.
3. اگر set جدید ناقص است، آخرین set کامل قبلی را انتخاب کن و تاریخ/version واقعی، هشدار incomplete و فهرست دقیق missing inputs را بده.
4. اگر set کامل وجود ندارد، fail-closed کن.
5. دادهٔ cross-company، cross-period، incompatible forecast version یا price قبل از availability EPS را ترکیب نکن.
6. Stage 5 current `CompanyForecastResult` یا period ordering را به‌عنوان historical forecast-vintage series جا نزن.

**Acceptance:** regressionهای positive، incomplete-newer/fallback، exact-missing-inputs، no-complete-set و identity/temporal mismatch وجود داشته باشند. هیچ synthetic numeric P/E بدون underlying source وارد output نشود.

#### Task 6 — `022 · S7-T013`, `027 · S7-T018`, `030 · S7-T008`: same-company historical Forward P/E and active OA1 boundary

این Task فقط پس از Task 5 و فراهم‌شدن historical forecast provenance قابل اجراست.

1. historical Forward P/E همان شرکت را از underlying observations در runtime محاسبه کن.
2. Current Forward P/E، historical Forward series، supported statistics، relative assessment و provenance را جدا نگه دار.
3. Industry Forward/TTM را از active cheap/expensive و Target P/E حذف/غیرفعال نگه دار؛ فیلد legacy در صورت نیاز فقط informational باشد.
4. TTM historical را اگر وجود دارد به‌عنوان context جدا از Forward نگه دار؛ populationها را مخلوط نکن.
5. precomputed numeric P/E بدون raw source/provenance را رد کن.
6. full PIT فقط با publication/availability evidence واقعی ادعا کن.

**Acceptance:** تست‌ها ثابت کنند active relative assessment فقط به same-company historical Forward P/E وابسته است، Industry روی آن اثر ندارد، missing source fail-closed است و provenance قابل ردیابی است.

#### Task 7 — OD-05 و `020 · S7-TEST-004`, `032 · S7-T010`, `036 · S7-PLAN-002`, `043 · S7-EXIT-004`: Path A production execution

این Task فقط پس از approval رسمی OD-05 اجرا شود. تصمیم فنی baseline این است:

- coordinator در API/Application Service؛
- یک request-scoped shared Session؛
- lifecycle transaction/session روشن؛
- execution read-only برای analytics؛
- propagation صریح company، period و Jalali cutoff؛
- runtime result به consumer واقعی UI/API.

قبل از owner approval هیچ placeholder route، test-only coordinator، UI-owned Session، چند Session جدا، fake upstream result یا consumer نمایشی نساز.

**Acceptance:** product permission/role، request contract، coordinator واقعی، shared Session/transaction ownership، upstream execution، Stage 7→9 handoff، error handling و Stage 9 result consumer با کد و تست مسیر واقعی اثبات شوند؛ هیچ analytical output در DB persist نشود.

#### Task 8 — `021 · S7-TEST-005`, `033 · S7-T011`, `037 · S7-PLAN-003`, `038 · S7-PLAN-004`, `034 · S7-T012`, `035 · S7-PLAN-001`, `039 · S7-PLAN-005`, criteria `040–047`: regression and final exit

این Task آخر است و فقط بعد از تعیین تکلیف dependencyهای 2 تا 7 اجرا می‌شود.

1. برای هر AC زنجیرهٔ `Task/AC → Source/Contract → Change → Test → Owner Evidence` بساز.
2. engine را آخر بازبینی کن؛ بازطراحی زودهنگام مجاز نیست.
3. تست OA1، historical Forward P/E، complete-input fallback، temporal provenance، market-date alert، Industry non-authority و production E2E را از هم تفکیک کن.
4. focused pass را با full suite یا E2E اشتباه نگیر.
5. هیچ criterion blocked را DONE اعلام نکن.
6. Stage 7 را فقط وقتی complete اعلام کن که exit criteria با evidence واقعی pass شده باشند؛ در غیر این صورت Stage 7 را OPEN نگه دار و blockers را دقیق گزارش کن.

**Acceptance:** گزارش نهایی تک‌تک Task IDهای خواسته‌شده، وضعیت، شاهد، فرمان owner، خروجی واقعی owner و محدودیت evidence را دارد.

### 6. ترتیب اجرا و parallelism

ترتیب پیش‌فرض:

`Task 1 → (Task 2 و Task 3 موازی پس از owner input) → Task 4 → Task 5 → Task 6 → Task 7 → Task 8`

توضیح:

- Task 2 و Task 3 در صورت وجود ورودی مالک می‌توانند مستقل اجرا شوند.
- Task 4 بعد از approval OD-03 مستقل از مسیر production است.
- Task 7 بعد از approval OD-05 می‌تواند در مسیر کاری جدا از Taskهای داده اجرا شود، اما برای Task 8 باید هر دو مسیر جمع شوند.
- Task 5 به Taskهای 2 و 3 وابسته است.
- Task 6 به Task 5 و historical forecast provenance وابسته است.
- Task 8 همیشه آخر است.

اگر Task 1 نشان داد هیچ gateای باز نشده، همین‌جا implementation را متوقف کن و فقط گزارش gate، شواهد موجود و owner inputs لازم را تحویل بده. این توقف failure نیست؛ نتیجهٔ صحیح fail-closed است.

### 7. تست‌های الزامی برای owner

تو این تست‌ها را اجرا نکن. پس از تغییرات مجاز، فرمان‌های دقیق زیر را با scope واقعی به owner تحویل بده:

مرز فعلی Stage 7/9:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py -q
```

مرز market/forecast در صورت تغییر آن‌ها:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests\test_stage8_market_service.py src\tests\test_market_history_query.py src\tests\test_stage5_forecast.py src\tests\test_stage6_production_pipeline.py -q
```

پس از آماده‌شدن کل Stage 7:

```powershell
.\.venv\Scripts\python.exe -m pytest src\tests -q
```

گزارش owner باید pass/fail/skip، warning count/details، فرمان دقیق و scope را ثبت کند. اگر تست اجرا نشده است، صریحاً `NOT RUN` بنویس.

### 8. قالب گزارش تحویل Agent

گزارش باید با همین شماره‌ها ارائه شود:

1. `Task 1 — Baseline gate reconciliation`
2. `Task 2 — 023 · S7-T014 / OD-01`
3. `Task 3 — 052 · S7-T024 / OD-02`
4. `Task 4 — 029 · S7-T007 / OD-03`
5. `Task 5 — 024 · S7-T015 / OA1.5`
6. `Task 6 — 022 · S7-T013, 027 · S7-T018, 030 · S7-T008`
7. `Task 7 — OD-05 / 020, 032, 036, 043`
8. `Task 8 — 021, 033, 037, 038, 034, 035, 039, 040–047`

برای هر Task بنویس:

- `Outcome`: DONE / PARTIAL / NOT DONE / BLOCKED؛
- status رسمی قبل و بعد، بدون تغییر جعلی؛
- فایل‌ها و symbolهای بررسی‌شده؛
- فایل‌های تغییرکرده و دلیل؛
- ACهای pass/open؛
- evidence دقیق؛
- تست‌های لازم و اینکه اجرا نشده‌اند؛
- blocker و owner input؛
- کارهای خارج از scope که انجام نشدند.

در پایان این بخش‌ها را اضافه کن:

- وضعیت Stage 7؛
- matrix dependency و موج بعد؛
- test commands برای owner؛
- warningها و محدودیت evidence؛
- تأیید صریح اینکه `WORKFLOW_RULES.md` و Master Packet تغییر نکرده‌اند؛
- تأیید صریح اینکه تست، migration، database operation، provider request و Git operation توسط agent انجام نشده است.

## User block

### فایل‌های لازم برای آماده‌سازی و اجرای prompt

این فایل‌ها را در اختیار ایجنت قرار بده:

- `WORKFLOW_RULES.md`
- `index.md`
- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `stage7/STAGE7_WAVE_REPORT.md`
- `stage7/STAGE7_PROMPT_PREPARATION_REPORT.md`
- `stage7/STAGE7_NEXT_EXECUTION_PROMPT.md`
- `07_Stage7_Valuation.md`
- فایل‌های `src/valuation/`، `src/forecast/`، `src/market/`، `src/decision/`، `src/models/`، `src/api/`، `src/ui/` و `src/core/` که در Agent block به‌طور صریح آمده‌اند
- تست‌های Stage 7/8/5/6/9 فهرست‌شده در Agent block

### فهرست کارها

1. baseline و gateهای واقعی Stage 7 را reconcile کن.
2. قرارداد EPS/period/TTM و گیت OD-01 را فقط با evidence واقعی تعیین تکلیف کن.
3. قرارداد temporal provenance بازار و OD-02/Task 052 را بررسی کن.
4. قرارداد strict و fail-closed Evidence در OD-03/Task 029 را با artifact واقعی بررسی کن.
5. OA1.5 را برای latest complete input set و fallback، فقط پس از رفع dependencyها، اجرا کن.
6. same-company historical Forward P/E و رد precomputed P/E را فقط با source-backed inputs اجرا کن.
7. مسیر تولیدی Path A، coordinator، Session مشترک و مصرف‌کنندهٔ Stage 9 را فقط پس از تأیید رسمی OD-05 اجرا کن.
8. regression، final engine review و exit criteria را در پایان با شواهد owner تکمیل کن.

**نتیجهٔ مورد انتظار:** گزارش اجرایی دقیق و evidence-bound؛ در صورت نبود owner decision یا source artifact، گزارش blocker و توقف fail-closed، نه پیاده‌سازی حدسی. Agent نباید تست اجرا کند؛ فرمان‌های تست را برای اجرای owner تحویل دهد.
