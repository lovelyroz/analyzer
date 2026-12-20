# Stage 7 — Package 8: Valuation Metadata, Test Traceability & Aliasing Evidence Closure

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Date: 2026-12-20  
Official parent Task: **038 · S7-PLAN-004 — Final Valuation Engine Review (PARTIAL)**  
Supporting Task: **021 · S7-TEST-005 — OA1 tests (OPEN; do not change status)**

---

# BLOCK A — دستورالعمل ایجنت

## مأموریت

Package 7 گزارش ماتریس فیلدهای سطحی `ScenarioValuation` و `ValuationResult` را ارائه کرد، اما سه بخش هنوز برای تأیید مستقل کافی نیست:

1. inventory کلیدهای تو‌در‌توی `metadata` و تمام مسیرهای شرطی/تولید آن‌ها؛
2. اتصال هر invariant به نام دقیق تابع تست (نه عنوان‌های کلی مثل «metadata tests»)؛
3. شواهد قابل بازتولید برای مالکیت collectionها، mutation پس از محاسبه و استقلال دو نتیجهٔ جداگانه.

این بسته فقط همین نواقص را می‌بندد. آن را ادامهٔ Task 038 بدان؛ Task، AC یا Wave رسمی جدید نساز. هدف، گزارش ظاهراً طولانی نیست؛ هدف traceability دقیق از schema تا construction تا تست و رفتار runtime است.

## 1. وضعیت و مراجع الزامی

ابتدا این فایل‌ها را بخوان:
1. `WORKFLOW_RULES.md`
2. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
3. `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
4. `stage7/STAGE7_WAVE_REPORT.md`
5. `07_Stage7_Valuation.md`
6. `stage7/archive/STAGE7_REPLY_ARCHIVE_2026-12-20.md` — فقط برای تاریخچهٔ Packageهای قبلی و رفع تناقض؛ مرجع وضعیت جاری نیست.

فایل‌های فنی شروع:
7. `src/valuation/schema.py`
8. `src/valuation/engine.py`
9. `src/valuation/models.py`
10. `src/valuation/service.py`
11. `src/valuation/parameters.py`
12. `src/tests/test_stage7_valuation.py`
13. `src/tests/test_stage789_service_interface.py`

`reply.md` اکنون فایل فعال و خالی گزارش اجرای جاری است. فقط گزارش همین Package را در آن بنویس؛ تاریخچهٔ قبلی در سند آرشیو است و نباید به reply.md بازگردانده شود.

اگر فایل دیگری لازم شد، پیش از بازکردن آن، مسیر دقیق و دلیل فنی را در ابتدای `reply.md` ثبت کن. این مجوز فقط برای خواندن است و مجوز تغییر فایل خارج از دامنه نیست. از جست‌وجوی سراسری و بازکردن نامحدود فایل‌ها خودداری کن.

## 2. Task 1 — بازبینی وضعیت و حفظ اصلاحات قبلی

1. وضعیت Task 038 و Task 021 را مستقیماً از Master Packet استخراج و قبل/بعد گزارش کن.
2. این اصلاحات را در کد جاری تأیید کن و حفظ کن:
   - `ValuationResult.current_price: Optional[float]`
   - guardهای finite در `calculate_forward_pe`، `calculate_forward_pe_fair_value` و `calculate_margin_of_safety`
   - نرمال‌سازی `metadata["nav_per_share_received"]` با `_finite_or_none`
   - اصلاح Package 5 برای `current_price=_finite_or_none(current_price)`
3. نتایج تست مالک را از تاریخچه فقط با برچسب Package درست ثبت کن:
   - Package 5: valuation **148 passed in 2.25s**؛ service-interface **5 passed in 1.99s**.
   - Package 6: valuation **152 passed in 5.74s**؛ service-interface **5 passed in 1.93s**.
   - این‌ها گزارش مالک‌اند؛ تست را ایجنت اجرا نکرده است.
4. تناقض قبلی Package 6 که گفته بود خروجی تست ثبت نشده، در گزارش جدید تکرار نشود. Package 5 و 6 را با هم ادغام نکن.
5. برای Package 7 ادعای تست موفق نساز؛ اگر هیچ تست جدیدی اجرا نشده، صریحاً بگو.

## 3. Task 2 — inventory کامل و بازگشتی metadata

تمام مسیرهای ساخت `ValuationResult.metadata` را از ابتدا تا انتهای Engine و Service دنبال کن. صرفاً فهرست top-level کافی نیست.

برای هر کلید و هر کلید nested ثبت کن:
- مسیر کامل dot-path، مانند `parameter_selection.version_key`؛
- محل دقیق construction: فایل، تابع و شاخه/شرط؛
- نوع runtime واقعی و امکان None؛
- منبع مقدار: ورودی caller، parameter snapshot، محاسبهٔ Engine، یا enrichment در Service؛
- آیا همیشه ساخته می‌شود یا فقط در شاخه‌ای خاص؛
- آیا مقدار scalar است یا collection/mapping تو‌در‌تو؛
- خطر NaN/±inf/overflow یا aliasing در صورت کاربرد؛
- نام دقیق تست‌هایی که آن رفتار را اثبات می‌کنند؛
- اگر تست مستقیمی وجود ندارد، آن را صریحاً **UNCOVERED** علامت بزن؛ از نام کلی یا حدس تست استفاده نکن.

حداقل این ساختارها را با تمام nested keys واقعی و هر شاخهٔ شرطی بررسی کن؛ این فهرست نقطهٔ شروع است، نه فهرست بسته:
- `parameter_selection`
- `parameter_consumption`
- `scenario_dependency`
- `benchmark_input_provenance` و زیرساختارهای `historical_pe`، `industry_forward_pe`، `industry_ttm_pe` و `series`
- `forecast_input_provenance`
- `probability_evidence`
- `scenario_multiple_policy`
- `probability_adjustments_applied`
- `parameter_snapshot`
- `market_price_observation` که ممکن است در Service اضافه شود
- تمام top-level و nested keyهای دیگری که در کد فعلی ساخته می‌شوند.

برای `parameter_snapshot` به حدس اکتفا نکن:
- مسیر دقیق `params.snapshot()` و تابع تولید snapshot را دنبال کن؛
- تمام keyهای snapshot و nested mappingهای آن را از implementation واقعی استخراج کن؛
- مشخص کن snapshot در Engine با چه عملیاتی به metadata منتقل می‌شود و آیا detached copy است؛
- تست‌های واقعی استقلال snapshot و serialization آن را با نام دقیق معرفی کن.

### قاعدهٔ کامل‌بودن

یک جدول inventory نهایی بساز که هر مسیر leaf و هر container را پوشش دهد. تعداد کل مسیرها را اعلام کن و روش شمارش را توضیح بده. اگر مسیر dynamic یا branch-dependent است، تمام variantهای قابل مشاهده در scope را ثبت کن. مسیرهایی را که فقط در تست ساخته شده‌اند، به‌عنوان runtime production metadata معرفی نکن.

## 4. Task 3 — ماتریس دقیق test-to-invariant

برای تمام فیلدهای هر دو dataclass و برای تمام metadata pathها:
1. نام دقیق تابع تست موجود را از فایل تست استخراج کن.
2. بگو آن تست دقیقاً چه assertion/رفتاری را پوشش می‌دهد؛ فقط از روی نام تست نتیجه‌گیری نکن.
3. بین این حالت‌ها تمایز بگذار:
   - DIRECT: تست مستقیماً همان invariant را assert می‌کند.
   - INDIRECT: تست رفتار مرتبط را می‌آزماید، اما invariant را کامل assert نمی‌کند.
   - UNCOVERED: تستی برای invariant پیدا نشد.
4. اگر یک تست چند invariant را پوشش می‌دهد، همان نام را در هر ردیف مرتبط تکرار کن.
5. از عبارت‌های مبهم مانند `metadata tests`، `datetime tests`، `snapshot tests` یا `scenario tests` بدون نام دقیق تابع استفاده نکن.
6. اگر نام تابع یا assertion را نتوانستی تأیید کنی، آن ردیف را UNCOVERED ثبت کن؛ تست فرضی نساز.

خروجی باید حداقل شامل این دو جدول باشد:
- یک ردیف برای تک‌تک فیلدهای `ScenarioValuation` و `ValuationResult`؛
- یک ردیف برای تک‌تک metadata pathهای Task 2.

## 5. Task 4 — بررسی واقعی mutability و aliasing

این موارد را از روی کد و تست موجود تحلیل کن:
1. آیا Engine برای هر فراخوانی، outer metadata mapping و nested collections تازه می‌سازد؟
2. آیا هر `ScenarioValuation.flags` مستقل است یا بین سناریوها alias دارد؟
3. آیا `ValuationResult.scenarios` و هر ScenarioValuation بین دو فراخوانی مستقل‌اند؟
4. آیا `alerts`، `valuation_risk_flags`، `valuation_driver_ranking`، `driver_impact`، `driver_uncertainty` و `review_priority` fresh هستند؟
5. آیا Service هنگام افزودن `market_price_observation` یا هشدار تاریخ، mapping/list را copy می‌کند یا object اصلی را mutate می‌کند؟
6. آیا تغییر بعدی در caller-owned mutable inputها (Forecast assumptions، input refs، probability mappings، scenario adjustment/rationale mappings یا benchmark sequences) می‌تواند نتیجهٔ قبلی را تغییر دهد؟
7. آیا تغییر در result شمارهٔ 1 می‌تواند result شمارهٔ 2 را تغییر دهد؟
8. آیا `params.snapshot()` از registry/parameter set جدا و recursively detached است؟
9. `dataclasses.asdict` در ساختار nested دقیقاً چه می‌کند؟ آیا datetime همان datetime باقی می‌ماند؟ هیچ ادعای JSON serialization نکن، مگر اینکه serializer/contract صریحی در کد وجود داشته باشد.

برای هر ادعا:
- مسیر کد و نوع object را ذکر کن؛
- تست دقیق را با نام تابع بیاور؛
- نتیجه را یکی از VERIFIED / PARTIALLY VERIFIED / NOT VERIFIED ثبت کن.

**تست‌سازی هدفمند:** فقط اگر invariant مهمی در قرارداد موجود است ولی پوشش DIRECT ندارد، یک regression تست مشخص اضافه کن؛ ابتدا مطمئن شو تست مشابه موجود نیست. تست جدید باید mutation را واقعاً انجام دهد و نتیجه را assert کند، نه اینکه فقط object identity را بدون آزمون رفتاری بررسی کند.

نمونهٔ رفتارهایی که فقط در صورت اثبات ضرورت باید بررسی شوند:
- تغییر nested input بعد از calculation نباید metadata قبلی را عوض کند، اگر قرارداد detached copy را مقرر کرده است؛
- تغییر metadata result اول نباید result دوم را تغییر دهد؛
- تغییر flags یک scenario نباید flags سناریوی دیگر را تغییر دهد؛
- افزودن هشدار Service نباید alerts شیء ورودی را mutate کند؛
- تغییر snapshot خروجی نباید parameter registry را تغییر دهد.

این‌ها را پیش‌فرض قراردادی فرض نکن؛ قرارداد و رفتار فعلی را اول بررسی کن. اگر collectionها عمداً mutable هستند، آن‌ها را بدون مجوز immutable نکن.

## 6. Task 5 — اصلاح نقص واقعی، فقط در صورت اثبات

- فقط نقص runtime مستقل و قابل بازتولید را اصلاح کن.
- نبود تست به‌تنهایی مجوز تغییر production code نیست.
- اگر تست جدید فقط پوشش invariant موجود را تکمیل می‌کند، توضیح بده چرا آن invariant در قرارداد موجود است و چرا تست فعلی آن را assert نمی‌کند.
- فرمول مالی، threshold، وزن، precision، rounding، Target P/E، benchmark policy و معنای خروجی را تغییر نده.
- اصلاحات Package 5 و Package 6 را حذف، تضعیف یا دور نزن.
- اگر نقصی پیدا نشد، هیچ refactor یا تغییر ظاهری انجام نده و ماتریس evidence را کامل تحویل بده.

## 7. محدودیت‌های صریح

1. هیچ فرمول یا سیاست مالی را تغییر نده.
2. Industry P/E را وارد مسیر فعال valuation یا relative assessment نکن.
3. PIT/full PIT یا provenance تاریخی جدید ادعا نکن.
4. Taskهای 022/023/024/027 را پیاده‌سازی نکن؛ EPS mapping، Historical P/E selector یا latest-complete fallback نساز.
5. برای OD-03 vintage، calibration، effective date یا evidence جعلی نساز.
6. برای OD-05 coordinator، UI، Session ownership یا transaction lifecycle جدید نساز.
7. هیچ Task، AC، dependency یا status را تغییر نده.
8. `stage7/STAGE7_MASTER_WORKING_PACKET.md` و `WORKFLOW_RULES.md` را تغییر نده.
9. DB، DB schema، migration، seed یا operational data را تغییر نده.
10. تست اجرا نکن؛ اجرای تست فقط با مالک است.
11. هیچ فرمان Git، commit، push، merge، branch یا checkout اجرا نکن.
12. تست interface/mock را production E2E معرفی نکن.
13. فایل آرشیو `stage7/archive/STAGE7_REPLY_ARCHIVE_2026-12-20.md` را تغییر نده.
14. فایل `prompt.md` را تغییر نده؛ این prompt مرجع اجرای جاری است.
15. گزارش قبلی را به `reply.md` کپی نکن؛ فقط گزارش Package 8 را ثبت کن.
16. هر فایل اضافه‌ای که فقط برای خواندن باز می‌کنی، قبل از بازکردن با مسیر و دلیل در reply.md ثبت شود.

## 8. دامنهٔ تغییر مجاز و خروجی فایل‌ها

- این مأموریت **audit + implementation محدود در صورت defect اثبات‌شده + regression tests** است.
- تغییر code فقط در فایل‌های valuation و تست‌های مستقیم مربوط مجاز است؛ هر فایل جدید لازم شد، پیش از ویرایش دلیل و مسیر آن را در reply.md ثبت کن و دامنه را به منطق نامرتبط گسترش نده.
- تغییرات را در working tree اعمال کن. اگر محیط اجازهٔ write نداد، diff کامل و قابل اعمال را به تفکیک فایل ارائه بده؛ فقط توصیهٔ شفاهی کافی نیست.
- `reply.md`: گزارش کامل Package 8 با تمام جدول‌ها و شواهد.
- `stage7/STAGE7_WAVE_REPORT.md`: فقط پس از تکمیل گزارش، یک addendum factual برای Package 8 اضافه کن؛ وضعیت Active Work Package را به Package 8 تغییر بده و Completed Package 7 را حذف نکن. Wave Plan تغییر نکند.
- Master Packet و WORKFLOW_RULES read-only هستند.

## 9. قالب گزارش الزامی در reply.md

### Task 1 — Scope and status
- Task 038 و 021: وضعیت قبل/بعد، منبع status، فایل‌های خوانده‌شده.
- تأیید وجود اصلاحات Package 5/6.
- نتایج Package 5 و Package 6 را جداگانه و دقیق گزارش کن؛ خروجی Package 6 برابر 152 + 5 است.

### Task 2 — Complete metadata path inventory
- تعداد کل container و leaf pathها.
- جدول: full path | runtime type | source | construction location | branch/condition | None/finite | alias/copy | exact test names | coverage classification.
- همهٔ nested keyها و variantهای واقعی؛ `parameter_snapshot` کامل.

### Task 3 — Field-to-test matrix
- تک‌تک 8 فیلد `ScenarioValuation`.
- تک‌تک فیلدهای فعلی `ValuationResult` از schema.
- نام دقیق تست و assertion، DIRECT/INDIRECT/UNCOVERED.

### Task 4 — Serialization and aliasing matrix
- dataclasses.asdict، datetime، nested collections، cross-result independence، caller-input mutation، Service copy behavior و parameter snapshot.
- هر نتیجه VERIFIED / PARTIALLY VERIFIED / NOT VERIFIED با مسیر کد و تست دقیق.

### Task 5 — Defects and changes
- هر defect: reproduction input، pre-fix behavior، root cause، minimal fix، regression test.
- اگر defectی نبود، صریحاً NO PROVEN DEFECT.
- تست‌های تکراری اضافه نکن.

### Task 6 — Owner verification
- فرمان دقیق PowerShell برای هر فایل تست تغییرکرده و تست مکمل مرتبط.
- صریحاً بنویس Agent هیچ تستی اجرا نکرده است.
- هیچ PASS یا نتیجه‌ای را پیش‌بینی نکن.

### Task 7 — Change control and residual blockers
- تأیید عدم تغییر Task/AC/status، Master Packet، WORKFLOW_RULES، سیاست مالی، DB/migration و Git.
- dependencyهای حل‌نشده را فقط به‌عنوان carry-forward ثبت کن؛ پیشنهاد دور زدن gateها ممنوع است.

## 10. معیار پذیرش Package 8

Package 8 فقط وقتی قابل قبول است که:
- تمام nested metadata container و leaf pathهای runtime شناسایی شده باشند؛
- snapshot از implementation واقعی باز شده و keyهای آن کامل باشند؛
- هر ردیف field/metadata به نام دقیق تست یا UNCOVERED متصل باشد؛
- هر ادعای mutability/aliasing با مسیر کد و شاهد تست پشتیبانی شود؛
- تست جدید فقط برای invariant واقعاً uncovered و مصوب قرارداد باشد؛
- اصلاحات قبلی حفظ شوند؛
- هیچ policy، Task یا status رسمی تغییر نکرده باشد؛
- هیچ تستی توسط Agent اجرا نشده باشد.

گزارش «همه چیز درست است» بدون inventory کامل و test traceability پذیرفته نیست. در عین حال، تست جدید یا تغییر production برای بالا بردن تعداد تغییرات نساز.

---

# BLOCK B — کارهای مالک

1. همین prompt را به ایجنت بده و فایل‌های شروع فهرست‌شده را در اختیارش قرار بده.
2. تغییرات code/test و ماتریس شواهد را بررسی کن؛ تست‌ها را خودت اجرا کن.
3. خروجی واقعی تست‌ها را با فرمان و زمان اجرا برای reconciliation بعدی ارسال کن.

**انتظار خروجی:** یک audit قابل راستی‌آزمایی از metadata و aliasing، همراه با اصلاح و regression فقط در صورت وجود نقص واقعی؛ نه یک گزارش کلی و نه تغییر وضعیت Taskها.
