> **مرجع فنی:** قرارداد معماری Stage 7 در `07_Stage7_Valuation.md` و تصمیم‌های معتبر فنی. این Master Packet مرجع یگانهٔ Task identity، Outcome، Acceptance Criteria، dependency، وضعیت و پیشرفت رسمی است.

# Stage 7 — Master Working Packet

**آخرین بازنگری:** 2026-12-19

## ساختار اسناد اجرایی Stage 7
- **همین فایل:** تنها مرجع Taskها، Outcome/AC، dependency، وضعیت و درصد پیشرفت.
- [Wave Execution Plan](STAGE7_WAVE_EXECUTION_PLAN_V1.md): ترتیب موج‌ها، gateها، محدوده و معیار ورود/خروج.
- [Wave Report](STAGE7_WAVE_REPORT.md): خلاصهٔ موج‌های اجراشده و شواهد مالک؛ گزارش مرجع مستقل status نیست.

هیچ checklist، current-state، work-log، handoff یا protocol جداگانه‌ای مرجع موازی Stage 7 نیست. قواعد اجرایی ضروری در همین Master Packet و Wave Plan آمده‌اند.

## قواعد کنترل و نگهداری
- کد و تست‌ها معیار اصلی‌اند؛ اسناد ابزار ردیابی و ثبت تصمیم/شاهد هستند، نه جایگزین شواهد اجرایی.
- هر Wave با یک prompt جامع agent آغاز می‌شود؛ اجرای نهایی تست با مالک است؛ حداکثر یک prompt اصلاحی پس از نتیجهٔ مالک مجاز است، مگر مالک scope جدیدی تصویب کند.
- پیش از اجرا، Task/AC/dependency، source files/callers/contracts، تست‌های regression و owner-only evidence/actionها مشخص شوند.
- برای هر AC زنجیرهٔ `Task/AC → Source/Contract → Change → Test → Evidence → Closure` روشن باشد.
- agent تست اجرا نمی‌کند؛ هیچ نتیجه‌ای بدون گزارش واقعی مالک pass اعلام نمی‌شود.
- Task DONE بدون regression یا دستور صریح مالک باز نمی‌شود. Task PARTIAL با صرف موفقیت تست DONE نمی‌شود.
- owner-only action باید با فرمان، ورودی، خروجی مورد انتظار و معیار پذیرش مشخص شود.
- بعد از موج، Wave Report خلاصه می‌شود؛ Master Packet و Wave Plan به‌روزرسانی و بخش موج فعال در Report reset می‌شود.
- تصمیم فنی، وجود داده یا runtime evidence را ثابت نمی‌کند. full PIT، vintage، calibration، production E2E یا persistence فقط با شاهد واقعی ادعا می‌شود.
- تغییر AC یا مخرج معیارها بدون ثبت علت و اثر ممنوع است. درصد کل Stage و درصد درون Task با هم مخلوط نشوند.

---

# Stage 7 — Master Working Packet


این فایل **تنها مرجع اجرایی Stage 7** است. وضعیت Taskها، ترتیب اجرا، وابستگی‌ها، تصمیم‌های لازم و معیارهای پایان فقط در همین فایل تعیین می‌شوند. اسناد و گزارش‌های دیگر صرفاً شواهد تاریخی/تکمیلی‌اند و هیچ مرجعیت مستقلی برای تعیین وضعیت ندارند.

آخرین بازنگری: 2026-12-19 — همهٔ موارد پیشین حفظ شده‌اند؛ نتیجهٔ موج S5-FU و وضعیت بدون تغییر Task 029، 020، 032، 036، 043 و OD-03/OD-05 با شواهد ممیزی در Wave Report تطبیق داده شد. هیچ Task/AC یا وضعیت رسمی به‌صرف ممیزی تغییر نکرد.

## 1. داشبورد سادهٔ پیشرفت Stage 7

**آخرین محاسبه: 2026-12-11** — وضعیت ۵۳ Task اجرایی/تصمیمیِ شماره‌دار بررسی‌شده: **۳۶ DONE، ۳ PARTIAL، ۵ OPEN و ۹ BLOCKED**؛ امتیاز وزنی وضعیت برابر **۷۱٪** است (۷۰٫۷۵٪ پیش از گردکردن).

| وضعیت | تعداد Task | امتیاز هر Task | امتیاز حاصل |
|---|---:|---:|---:|
| DONE | ۳۶ | ۱۰۰٪ | ۳۶ |
| PARTIAL | ۳ | ۵۰٪ | ۱٫۵ |
| OPEN | ۵ | ۰٪ | ۰ |
| BLOCKED | ۹ | ۰٪ | ۰ |
| **مجموع** | **۵۳** | — | **۳۷٫۵ از ۵۳** |

**روش محاسبه:** همهٔ Taskهای اجرایی/تصمیمی وزن برابر دارند؛ DONE = ۱۰۰، PARTIAL = ۵۰، و OPEN/BLOCKED = صفر. بنابراین:

`(36 + 0.5 × 3) ÷ 53 × 100 = 70.75% ≈ 71%`

دامنهٔ شمارش شامل Taskهای شماره‌دار **001–039 و 048–061** است. معیارهای خروج **040–047** در مخرج وارد نمی‌شوند، چون Gateهای پذیرش نهایی‌اند، نه Taskهای مستقل؛ بااین‌حال برای اعلام پایان Stage 7 باید تعیین تکلیف شوند. Taskهای لغوشده فقط وقتی در DONE منظور می‌شوند که دامنه‌شان با تصمیم معتبر از Stage 7 خارج شده باشد؛ از جمله **060** پس از بازنشستگی ورودی PDF.

این شاخص فقط وضعیت رسمی Taskها را نشان می‌دهد و عمداً پیشرفت درون Taskهای PARTIAL را تخمین نمی‌زند. تغییر درصد فقط با تغییر وضعیت مستند یک Task و شواهد قابل بازبینی مجاز است. **۷۱٪ به معنی تکمیل Stage 7 نیست**؛ معیارهای خروج بخش E و موانع حیاتی همچنان حاکم‌اند.

---

### پیشرفت معیارمحور در Taskهای فعال

این جدول، مانند داشبورد Database، پیشرفت درون Taskهای `PARTIAL` را با معیارهای پذیرش مستقل و قابل‌اثبات نشان می‌دهد. معیارهای هر Task وزن برابر دارند؛ فقط معیار دارای شاهد صریح در کد، سند یا نتیجهٔ تست مالک بسته محسوب می‌شود. درصدهای این جدول **فقط متعلق به همان Taskها هستند** و با درصد کل Stage 7 جمع یا میانگین‌گیری نمی‌شوند.

| Task | معیارهای بسته‌شده | کل معیارها | پیشرفت معیارمحور | معیارهای باقی‌مانده |
|---|---:|---:|---:|---|
| 029 · S7-T007 | 4 | 8 | **50%** | اعتبارسنجی runtime برای evidence تاریخ `effective_from` و جلوگیری از backdating؛ vintages تاریخی اصیل؛ شواهد calibration/validation؛ provenance و validation/linkage زمانی Benchmark P/E |
| 030 · S7-T008 | 6 | 8 | **75%** | تعیین تکلیف معتبر Driverها/فرمول‌های sector-specific برای D6؛ پیاده‌سازی و اثبات OA1.5 برای انتخاب آخرین مجموعهٔ کامل و معتبر و fallback |
| 038 · S7-PLAN-004 | 4 | 5 | **80%** | تکمیل بازنگری نهایی `src/valuation/engine.py` پس از تعیین تکلیف وابستگی‌های باز؛ بازبینی مقدماتی و دو اصلاح انجام‌شده جایگزین این معیار نهایی نیستند |

**مبنای 029:** چهار معیار بسته‌شده عبارت‌اند از (1) وجود registry و ساختارهای immutable برای `ParameterRecord` و `ParameterSetVersion`؛ (2) انتخاب نسخه‌های تاریخ‌دار در حالت as-of و fail-closed در نبود نسخهٔ معتبر؛ (3) برچسب‌گذاری Genesis بدون تاریخ به‌عنوان `FIXED_GENESIS_LEGACY`، بدون ادعای PIT؛ و (4) الزام version enforcement برای تغییرهای مادی پارامتر طبق OD-06. معیار چهارم اکنون در `src/valuation/parameters.py` از طریق هویت محاسباتی قطعی، منع استفادهٔ مجدد از `version_key` برای محتوای متفاوت، ثبت ممیزی برای تغییر توضیحی و fingerprint نسخه اعمال شده و در `src/tests/test_stage7_valuation.py` پوشش regression دارد؛ مالک اجرای `python -m pytest src/tests/test_stage7_valuation.py -q` را با نتیجهٔ **148 passed in 3.31s (اجرای نهایی پس از افزودن regression برای دستکاری مستقیم `_data`)** گزارش کرده است. چهار معیار باز عبارت‌اند از کنترل runtime evidence تاریخ و anti-backdating، vintageهای تاریخی اصیل، شواهد calibration/validation و provenance/validation/linkage زمانی Benchmark P/E. Registry فعلی in-memory است؛ این معیار هیچ ادعای persistence یا audit durability بین اجراها ایجاد نمی‌کند.

**مبنای 030:** شش معیار بسته‌شده عبارت‌اند از (1) تعیین D1–D5 به‌صورت deferred/inactive در V1؛ (2) محدودکردن دامنهٔ D6 در V1 به EPS و TARGET_PE بدون اختراع فرمول؛ (3) ثبت الزام temporal provenance برای D7 و منع ادعای full PIT از تاریخ مشاهده به‌تنهایی؛ (4) تثبیت واژگان alert فعلی به‌عنوان قرارداد D8؛ (5) پیاده‌سازی و تأیید مالک برای OA1.6، شامل تاریخ واقعی مشاهدهٔ قیمت و هشدار اختلاف تاریخ؛ (6) پیاده‌سازی قرارداد runtime provenance محدود و شفاف D7 و تأیید مجموعهٔ تست متمرکز توسط مالک. دو معیار باقی‌مانده عبارت‌اند از تعریف معتبر Driver/فرمول‌های sector-specific در صورت تصویب و وجود شواهد، و پیاده‌سازی OA1.5. این بسته‌شدن به معنی اثبات پوشش کامل ورودی‌ها، full PIT یا provenance برای benchmarkهای تاریخی نیست؛ آن محدودیت‌ها در Task029 و Task052 باقی‌اند. در 2026-12-10، `src/valuation/engine.py` برای D7 metadata ماشین‌خوان `forecast_input_provenance` را اضافه کرد: refs پذیرفته‌شده، نبود refs، ورودی‌های حذف‌شده در Stage 5، ورودی‌های اجباری بدون provenance، cutoff و وضعیت عدم اثبات پوشش ثبت می‌شوند؛ `fact_key` و `report_version_id` نیز اعتبارسنجی می‌شوند. این پیاده‌سازی صریحاً `point_in_time_claim=False` و `coverage_status=NOT_PROVEN` نگه می‌دارد؛ بنابراین full PIT یا پوشش همهٔ مقادیر مصرف‌شده ادعا نمی‌شود. مالک در 2026-12-10 مجموعهٔ متمرکز Valuation و Stage 7→9 را با نتیجهٔ **124 passed in 2.04s** تأیید کرد؛ بنابراین معیار D7 برای قرارداد محدود runtime بسته و Task 030 از 5/8 (63٪) به 6/8 (75٪) رسید. این نتیجه full PIT یا پوشش کامل ورودی‌ها را اثبات نمی‌کند. deferred بودن D1–D5 یا D6 به‌معنی پیاده‌سازی قابلیت‌های deferred نیست؛ فقط تصمیم دامنهٔ V1 را ثبت می‌کند.



**تکمیل سابقهٔ گزارش‌های Package 5–7 (2026-12-20):** گزارش‌های کامل agent که قبلاً در ریشهٔ `reply.md` انباشته شده بودند، بدون حذف در `stage7/archive/STAGE7_REPLY_ARCHIVE_2026-12-20.md` آرشیو شدند؛ `stage7/STAGE7_WAVE_REPORT.md` خلاصهٔ شواهد و اصلاح تناقض نتایج تست Package 6 را نگه می‌دارد. نتایج مالک: Package 5، مجموعهٔ valuation برابر 148 passed در 2.25s و service-interface برابر 5 passed در 1.99s؛ Package 6، valuation برابر 152 passed در 5.74s و service-interface برابر 5 passed در 1.93s. Package 7 به‌دلیل نیاز به ردیابی دقیق کلیدهای تو‌در‌توی metadata، نام دقیق تست‌ها و شواهد mutation/aliasing، تحویل شواهدی کامل تلقی نمی‌شود. این ثبت صرفاً تکمیل provenance مستندات است؛ **وضعیت 038 همچنان PARTIAL است و هیچ Task/AC/dependency/status تغییر نکرده است.** گزارش کامل تاریخی در سند آرشیو محفوظ است.
### تکمیل شواهد Package 8 — Valuation Metadata, Traceability & Aliasing | 2026-12-21

این ثبت، شواهد نهایی Package 8 را از گزارش agent در `reply.md` به مرجع اصلی منتقل می‌کند. جزئیات path-by-path شامل نوع runtime، سازنده، شرطی‌بودن، mutability، نام دقیق تست و طبقه‌بندی DIRECT / INDIRECT / UNCOVERED در `STAGE7_WAVE_REPORT.md` نگهداری می‌شود؛ این Master Packet خلاصهٔ قابل‌استناد و وضعیت رسمی را ثبت می‌کند.

- **دامنهٔ metadata:** 20 کلید سطح اول (19 کلید engine و یک کلید conditional در service)، 19 مسیر container تو‌در‌تو، 155 scalar leaf (146 مورد تو‌در‌تو)، 30 مسیر conditional و 8 الگوی dynamic list-member؛ در مجموع 185 مسیر finite و 8 الگوی dynamic.
- **ردیابی تست metadata:** برای 185 مسیر finite: DIRECT 105، INDIRECT 36، UNCOVERED 44. برای 8 الگوی dynamic: DIRECT 3، INDIRECT 2، UNCOVERED 3. جمع دو دسته: DIRECT 108، INDIRECT 38، UNCOVERED 47. موارد UNCOVERED صریحاً شکاف شواهد هستند و از رفتار مرتبط به‌عنوان پوشش مستقیم استنباط نشده‌اند.
- **Parameter snapshot:** تعداد 59 کلید Genesis از `_genesis_records()`؛ 58 مقدار scalar و یک mapping خالی `INDUSTRY_TARGET_PE`. snapshot شامل مقادیر ثبت‌شدهٔ audit حتی در مواردی است که engine آن‌ها را مصرف نمی‌کند؛ `ALERT_THRESHOLDS.high_dependence_share` نیز declared ولی unwired گزارش شده است. تست‌های snapshot استقلال و شکل داده را بررسی می‌کنند؛ full JSON-serialization contract ادعا نشده است.
- **Dataclass traceability:** هر 39 فیلد `ScenarioValuation` و `ValuationResult` بررسی شده‌اند. `ScenarioValuation`: DIRECT 6، INDIRECT 1، UNCOVERED 1؛ `ValuationResult`: DIRECT 29، INDIRECT 1، UNCOVERED 1.
- **Aliasing / serialization:** ادعاها به VERIFIED، PARTIALLY VERIFIED و NOT VERIFIED تفکیک شده‌اند. تست موجود استقلال برخی collectionها، metadata بیرونی، ورودی‌های caller و parameter snapshot را بررسی می‌کند؛ استقلال تمام driver mappingها، service-enriched mapping و کپی اولیهٔ alerts به‌طور مستقیم اثبات نشده است. حفظ نوع datetime پس از `dataclasses.asdict` و full-result JSON serialization نیز قرارداد تست‌شده محسوب نمی‌شوند.
- **Defect assessment:** **NO PROVEN DEFECT**. شکاف شواهد به‌تنهایی مجوز تغییر کد نیست؛ به‌ویژه `probability_adjustments_applied` به‌عنوان leaf بدون assertion دقیق گزارش شده و تست‌ها direct probability adjustments را رد می‌کنند. در Package 8 هیچ تغییر production code یا فرمول مالی گزارش نشده است.
- **Owner-reported focused tests (agent اجرا نکرده):** `src/tests/test_stage7_valuation.py` — 153 passed در 4.48s؛ `src/tests/test_stage789_service_interface.py` — 5 passed در 1.83s. این‌ها دو اجرای جداگانه و محدودند (158 مورد مجموع)، نه full suite و نه production E2E.
- **مرز تکمیل:** Package 8 تحویل evidence-reporting را تکمیل می‌کند؛ Task 038 همچنان PARTIAL و Task 021 همچنان OPEN است. هیچ Task، AC، dependency یا وضعیت رسمی با این ممیزی تغییر نمی‌کند.

**تطبیق آخرین وضعیت Task 029:** مرجع فعلی همین Master Packet، Task 029 / S7-T007 را **PARTIAL، 4/8 (50%)** ثبت کرده است. عبارت 3/8 (38%) در بخش post-Package 8 gate check داخل نسخهٔ قبلی `reply.md` با وضعیت ثبت‌شده در این Master Packet سازگار نیست و به‌عنوان گزارش قدیمی/خطای تطبیق کنار گذاشته می‌شود؛ هیچ معیار یا وضعیت رسمی در این انتقال تغییر نکرده است. چهار معیار باز همچنان عبارت‌اند از runtime effective-date evidence و anti-backdating، authentic historical vintages، calibration/validation evidence و temporal Benchmark P/E provenance/linkage.

### Post-Package 8 gate check | 2026-12-22

بازبینی مجازِ اسناد پس از Package 8، owner decision، contract یا artifact جدیدی را که یکی از gateهای باز Stage 7 را برآورده کند شناسایی نکرد. بنابراین هیچ Task جدیدی واجد شرایط شروع نشد و هیچ وضعیت، dependency، AC یا dashboard figure تغییر نمی‌کند.

موارد gate بازِ مرتبط:
- **OD-03 / Task 029:** قرارداد مصوب پذیرش evidence؛ vintages تاریخی اصیل و source-linked؛ تفکیک effective/publication/availability/first-recorded timestamps؛ مجوز و دلیل backdating؛ artifacts قابل‌بازتولید calibration/validation با روش و threshold مصوب؛ و provenance زمانی Benchmark P/E.
- **Tasks 023/024/027:** قرارداد مصوب هویت و معنای EPS (attribution، basic/diluted، unit و period basis)، سیاست reported-vs-derived TTM، قواعد completeness، جفت‌سازی زمانی EPS/price و قواعد candidate selection/fallback.
- **OD-05 / Tasks 020/032/036/043:** انتخاب صریح مالک بین Path A و B. برای Path A، مالکیت Session/transaction و مقصد/مصرف‌کنندهٔ نتیجهٔ Stage 9 نیز باید مشخص شود. Path B صرفاً شکاف معماری را مستند می‌کند و E2E را اثبات یا Taskهای وابسته را بسته نمی‌کند.

جزئیات بررسی و prompt/result provenance در `STAGE7_WAVE_REPORT.md` ثبت شده است. این gate check صرفاً مستنداتی است؛ هیچ تست، implementation یا عملیات DB در آن اجرا نشده است.

**مبنای 038:** چهار معیار بسته‌شده عبارت‌اند از (1) کنترل تطبیق `company_id` Forecast با درخواست Valuation؛ (2) کنترل تطبیق `forecast_period_id`؛ (3) مدیریت `OverflowError` در `_finite_or_none` و `_clamp_score`؛ (4) افزودن regression و اجرای موفق تست هدفمند توسط مالک با نتیجهٔ **110 passed**. معیار پنجم، بازنگری نهایی پس از تعیین تکلیف وابستگی‌های S7-T007 تا S7-T018 است؛ این معیار هنوز بسته نیست و با اصلاحات محدود قبلی یا تست هدفمند جایگزین نمی‌شود.

**قاعدهٔ به‌روزرسانی:** پس از هر اجرای واقعی Task، فقط معیارهایی که خروجی جدید و قابل‌بررسی دارند تغییر می‌کنند. گزارش تکراری، ممیزی بدون نتیجهٔ جدید، یا تست اجرا‌نشده پیشرفت محسوب نمی‌شود. اگر معیار جدیدی به دامنه اضافه یا حذف شود، علت و اثر آن بر مخرج همان Task باید ثبت شود. وضعیت رسمی `DONE/PARTIAL/OPEN/BLOCKED` همچنان فقط طبق قواعد اصلی Task تغییر می‌کند؛ رسیدن درصد معیارمحور به ۱۰۰٪ به‌تنهایی مجوز DONE نیست و باید کل دامنه و وابستگی‌های Task نیز بسته شده باشند.

---

## قواعد استفاده از این چک‌لیست

- `[x]` فقط وقتی مجاز است که تمام دامنهٔ همان Task انجام شده، شواهد کافی موجود باشد و هیچ اقدام، بررسی یا شرطِ باقی‌مانده‌ای در خود آن Task وجود نداشته باشد. گزارش‌نویسی به‌تنهایی اجرای کد را تکمیل نمی‌کند.
- `[~]` یعنی PARTIAL؛ بخشی از دامنه انجام شده، اما هنوز اقدام، بررسی، مدرک یا شرطی در همان Task باقی است. تا رفع موارد باقی‌مانده، تبدیل آن به `[x]` ممنوع است.
- `[ ]` یعنی OPEN؛ `[!]` یعنی BLOCKED و انجام کار به پیش‌نیاز یا تصمیمی خارج از اختیار/دسترسی فعلی وابسته است.
- یافتهٔ حل‌نشده در یک Audit، به‌خودی‌خود آن Audit را PARTIAL نمی‌کند؛ فقط وقتی `[x]` معتبر است که خودِ کار ممیزی کامل شده و remediation آن به‌صورت Task مستقل و صریح ثبت شده باشد. همین قاعده دربارهٔ اجرای تستی است که Skipهایش در Task مستقل پیگیری می‌شوند.
- هر Task علاوه بر شناسهٔ ثابت، شمارهٔ ترتیبی مستقل دارد. در prompt و گزارش، شماره و شناسه باید هر دو عیناً درج شوند. شماره‌ها فقط برای ارجاع سریع‌اند؛ شناسهٔ S7 مرجع پایدار Task است. شمارهٔ Task حذف‌شده یا بسته‌شده دوباره استفاده نشود.
- ایجنت باید در گزارش نهایی تمام شناسه‌های خواسته‌شده را عیناً فهرست کند و برای هرکدام یکی از وضعیت‌های `DONE`، `PARTIAL`، `NOT DONE` یا `BLOCKED` را همراه شاهد اعلام کند. حذف، ادغام یا تغییر شناسه‌ها مجاز نیست.
- `[x]` در این فایل به معنی بسته‌شدن کل Stage 7 نیست؛ وضعیت کلی فقط طبق معیارهای پایان در بخش آخر تعیین می‌شود.

## A. کارهای انجام‌شده و مستندشده

### A1. تصمیم‌ها و مستندات سیاست مالک
- **OD-06 (2026-12-15, delegated technical decision):** Option B adopted under the owner's explicit delegation. Material changes that can affect model behavior require a new immutable parameter version; descriptive-only metadata is audit-tracked without a computational version. No numeric tolerance is assumed. Full operational rule: any model-affecting change to value, unit, formula/method, bounds/constraints, source/extraction, semantic context or effective interval requires a new immutable version with an independent `version_key`; descriptive-only metadata is audit-tracked only when it has no computational, selection, control or semantic effect. No numeric tolerance is approved; ambiguous cases fail closed; a hash alone is insufficient. This was a delegated technical decision, not a claim of direct owner selection. See `STAGE7_WAVE_REPORT.md` — S0. S1 implementation and owner test evidence are reconciled below; only the version-enforcement criterion is closed, not Task 029 or its other criteria.



### A2. ممیزی‌های فنی و معماری انجام‌شده

- **S5-FU reconciliation (2026-12-19):** ممیزی تکمیلی OD-03/Task 029 و OD-05 انجام شد؛ جزئیات فنی و شواهد در بخش Completed Wave با همین شناسه در `STAGE7_WAVE_REPORT.md` ثبت است. چهار معیار باز Task 029 همچنان فاقد evidence واقعی‌اند؛ مسیر تولیدی coordinator تا Stage 9، مالکیت Session/transaction و مصرف‌کنندهٔ نتیجه اثبات نشده است. هیچ نقص مستقلِ قابل‌پیاده‌سازی بدون قرارداد/evidence یا تصمیم مالک احراز نشد. **هیچ Task، AC، dependency یا status تغییر نکرد.** OD-03 و OD-05 همچنان PENDING؛ Task 029 PARTIAL (4/8)، Task 020/032/036 BLOCKED و Task 043 OPEN باقی می‌مانند. این ثبت صرفاً cross-reference است و Wave Report جزئیات را نگه می‌دارد.

### A3. تست‌های اجراشده توسط کاربر

- [!] **020 · S7-TEST-004 — تست E2E واقعی تا Stage 9 — BLOCKED:** callable قابل تمرین به‌عنوان entrypoint تولیدی وجود/اثبات نشد. `calculate_decision_as_of_jalali` فقط مرز Stage 7→9 است و Forecast/Fundamental/Market آماده را از caller می‌خواهد؛ تست موجود هم همین نتایج را خودش می‌سازد. اجزای مفقود: caller برنامه‌ای برای تولید/انتقال Stage 3 و 4، فراخوانی Stage 5 و Stage 8، ساخت و بستن Session/مدیریت transaction در execution path، و مصرف برنامه‌ای خروجی Stage 9. چون مسیر واقعی اثبات نشد، callable و فرمان E2E معتبر قابل تعیین نیست؛ تستی پیاده‌سازی یا اجرا نشد.
- [ ] **021 · S7-TEST-005 — تست‌های OA1:** تست‌های مربوط به same-company historical Forward P/E، complete-input fallback، هشدار تاریخ قیمت، رد P/E پیش‌محاسبه‌شده و عدم وابستگی به Industry P/E باید پس از پیاده‌سازی توسط کاربر اجرا شوند.

## B. کارهای باقی‌مانده به ترتیب اجرا

### بستهٔ 0 — پیاده‌سازی سیاست‌های مصوب مالک (AMENDMENT-OA1)

- [!] **022 · S7-T013 — Same-company historical Forward P/E:** پیاده‌سازی تنها مبنای نسبی ارزانی/گرانی با historical Forward P/E همان شرکت. بخش‌های وابسته به provenance زمانی و PIT کامل تا تأمین قرارداد/شواهد S7-T007 باز می‌مانند.
  Package 2 audit: BLOCKED. The current valuation boundary has only the unproven `historical_pe_values` float sequence; the supplied Forecast records do not provide an integrated historical forecast-to-market observation contract with compatible Jalali dates and validated provenance. No history, statistic, or relative assessment was fabricated.
- [!] **023 · S7-T014 — Historical P/E از دادهٔ خام:** محاسبه از دادهٔ مالی و بازار زیربنایی با provenance؛ رد ورودی عددی پیش‌محاسبه‌شدهٔ بدون provenance.
  Package 2 audit: BLOCKED. Raw and normalized financial fact models carry company, period, report-version, and provenance links, but the supplied scope has no approved EPS metric-code mapping or query contract for selecting EPS observations. Do not derive historical P/E until that mapping and calculation input definition are supplied.
- [!] **024 · S7-T015 — Latest complete input set:** انتخاب آخرین مجموعهٔ کامل و معتبر؛ fallback به مجموعهٔ کامل قبلی در صورت ناقص بودن دادهٔ جدیدتر، همراه هشدار و فهرست دقیق ورودی‌های مفقود.
  Package 2 audit: BLOCKED. Stage 7 receives a single `CompanyForecastResult`; the supplied service has no candidate-set/version selection interface or calculation-specific completeness contract. Do not invent completeness rules, fallback selection, or missing-input lists.
  **Refined cross-stage source review (2026-12-10, scope correction):** Stage 5 does read PIT-filtered reporting periods in chronological order (`load_financial_fact_periods`) and builds one Forecast from the latest period plus earlier observations used for explicitly documented derivations. That fact is relevant to Stage 5 forecast-input semantics, but it is **not itself the OA1.5 implementation target for historical P/E**. OA1.5 §1.2/§1.3 requires a coherent historical P/E candidate set built from underlying company EPS and market-price observations, each with compatible period/observation identity, source and publication/availability evidence, and the applicable cutoff. The current Stage 7 engine accepts `historical_pe_values` as plain numeric values and calculates a median; the market service selects a single current/as-of market price, while no integrated raw EPS + market-history candidate query/selector exists. `FinancialMetric` has a seeded `EPS` code, but the active normalized-fact path still needs an approved/valid EPS mapping and a defined period basis before it can be treated as the historical P/E numerator. Therefore Task 024's selector belongs at the Stage 7 historical-P/E source/calculation boundary (with the underlying EPS contract supplied by Task 023), not merely in Stage 5's period selection. Do not mix a new EPS from one period with a price observation from an incompatible date, do not infer publication time from financial period end, and do not treat Stage 5's one current `CompanyForecastResult` as a historical forecast vintage. Task 024 remains BLOCKED pending the Task 023 EPS observation contract and the calculation-specific temporal pairing rules.

- [!] **027 · S7-T018 — رد precomputed P/E بدون provenance:** مسیر ورودی سری عددی P/E بدون دادهٔ زیربنایی و provenance باید رد یا fail-closed شود.
  Package 2 audit: BLOCKED. The public engine still accepts unproven numeric `historical_pe_values` and uses them as historical context. Rejecting them safely requires the compatible source-observation input contract that is not present in the supplied files; the legacy path has not been treated as provenance evidence.
  **S2 source reconciliation (2026-12-14):** `ValuationEngine.calculate_valuation` still exposes the legacy argument, but current implementation keeps unproven benchmark arrays out of authoritative medians/Target P/E and returns no eligible target; current regression tests cover this fail-closed behavior. The owner-reported `test_stage7_valuation.py` result is 131 passed after the current implementation. Historical P/E calculation from raw EPS/market observations remains unavailable pending the approved EPS identity/period and temporal candidate contract in Tasks 023/024. Therefore Task 027 remains **BLOCKED**; this supersedes the earlier Package 2 statement below and does not claim a source-backed calculation exists.

**Package 2 user test verification:** User supplied execution output for the focused commands: `test_stage7_valuation.py` — 107 passed; `test_stage789_service_interface.py` — 4 passed; `test_market_history_query.py` — 17 passed. Full `pytest src/tests -q` — 1900 passed, 2 skipped, 153 warnings. These results verify the implemented portions only; they do not close BLOCKED Tasks 022, 023, 024, or 027. At the time of this Package 2 evidence, the skips were unexplained; their causes were subsequently established and **019 · S7-TEST-003** is now DONE. Tests were run by the user, not by the agent.



### بستهٔ 1 — قراردادها و موانع باز

**یادداشت بازبینی گزارش Package 1 و کنترل محدوده:** گزارش ثبت‌شده در `reply.md` دو ایراد داشت که بدون اجرای مجدد بسته یا prompt اصلاحی جداگانه ثبت می‌شوند: (1) ادعای نبود تناقض شناخته‌شده میان Master Packet و `07_Stage7_Valuation.md` دقیق نبود؛ متن OA1.7 در Stage 7 Spec هنوز به‌روزرسانی مستندات Stage 5 را منعکس نمی‌کرد و عملیات اصلاح آن در **053-10** باقی بود (یادداشت تاریخی؛ عملیات بعداً بسته شد)؛ (2) Agent فایل `PROMPT.md` را خارج از فهرست مجاز بررسی کرده بود. همین انحراف از محدوده در گزارش Package 2 نیز تکرار شده است؛ هیچ تغییر در این فایل گزارش نشده است. این موارد به‌خودی‌خود نیازمند اجرای مجدد Package 1 نیستند.

- [~] **029 / S7-T007 -- D9/PIT and dated parameters:** **Implemented mechanism:** code/Git registry; frozen `ParameterRecord` and `ParameterSetVersion`; undated Genesis; as-of selection uses dated versions only and fails closed when none exists; legacy selection labels live Genesis `FIXED_GENESIS_LEGACY` without a PIT claim. **Documented policy, not runtime guarantee:** `effective_from` must have evidence and must never be invented/backdated; every material output-affecting parameter must belong to an immutable model version and material changes require a new version. The mechanism does not verify date evidence or enforce a new model version for every material parameter change; default Genesis is rebuilt from live module constants. **Missing historical evidence:** authentic dated vintages and calibration/validation evidence. **Missing runtime enforcement:** temporal provenance and validation/linkage for historical Benchmark P/E. Genesis numeric values are formally unapproved for financial use and provisional/unapproved for technical execution/testing only. Status PARTIAL; no historical-validity or full-PIT claim is permitted.
- [~] **030 · S7-T008 — تعیین تکلیف قراردادهای هشدار و ورودی:** تصمیم‌های قرارداد مستند شدند: D1–D5 deferred/inactive در V1 (بدون اختراع trigger/formula/threshold/severity)؛ D6 در V1 فقط به دو Driver موجود **EPS** و **TARGET_PE** محدود می‌ماند و Driverها/فرمول‌های sector-specific (از جمله فرمول‌های مخصوص Bank/Holding) در V1 deferred هستند، چون تعاریف مالی معتبر و شواهد پشتیبان در دسترس نیست — **D6 به‌طور کامل حل‌نشده است**؛ D7 نیازمند temporal provenance واقعی (بدون ادعای full PIT از تاریخ مشاهده alone)؛ D8 واژگان alert فعلی engine به‌عنوان canonical V1؛ OA1.5 در T015 هنوز پیاده‌سازی نشده و BLOCKED است؛ OA1.6 در T016 پیاده‌سازی و با تست‌های اجراشده توسط کاربر تأیید شده است (مستندسازی ≠ پیاده‌سازی)؛ نبود قیمت بازار واجد شرایط fail-closed؛ قیمت قدیمی‌تر باید با تاریخ جلالی واقعی گزارش شود. Code audit: engine alert vocabulary is visible in `_alerts`, but `calculate_valuation` accepts benchmark arrays as plain floats and market price/date as caller-supplied values. For D7, the 2026-12-10 code emits explicit forecast_input_provenance status and coverage limitations and validates declared reference identifiers/timestamps. The owner has now confirmed the focused Valuation/Stage 7→9 regression set: **124 passed in 2.04s**. This verifies the implemented limited disclosure/validation contract only; it does not prove complete input coverage or full PIT. This interface does not establish OA1.5 complete/valid-input selection or OA1.6 eligible-price selection and actual-date reporting. Both remain active requirements and must not be called implemented merely because documented. Status PARTIAL (اصلاح‌شده از DONE در 2026-10-31)؛ قرارداد runtime محدود D7 و OA1.6 با تست مالک تأیید شده‌اند، اما D6 (Driverها و فرمول‌های sector-specific) deferred است و OA1.5 هنوز پیاده‌سازی نشده؛ بنابراین Task نمی‌تواند [x] شود.

- [!] **032 · S7-T010 — تست یکپارچهٔ واقعی بین مراحل — BLOCKED:** `src/tests/test_stage789_service_interface.py` مسیر واقعی سرویس Stage 7→9 و query بازار را با SQLite حافظه‌ای اجرا می‌کند، اما helperهای `_forecast`، `_fundamental` و `_market` نتایج بالادست را مستقیماً در تست می‌سازند و `_run` آن‌ها را به `calculate_decision_as_of_jalali` می‌دهد. پس این تست handoff سرویس را ثابت می‌کند، نه تولید واقعی داده‌های Stage 3/5/8 یا اجرای entrypoint برنامه. چون entrypoint و callerهای upstream وجود/شواهد ندارند، E2E واقعی ممکن نیست؛ تست جایگزین ساخته یا اجرا نشد.
- [!] **033 · S7-T011 — بازنگری نهایی `src/valuation/engine.py` — BLOCKED (بازبینی مقدماتی انجام شد):** Package 4 بازبینی محدود را انجام داد و دو نقص مستقل را اصلاح کرد: تطبیق `company_id` و `forecast_period_id` میان Forecast و درخواست Valuation، و مدیریت `OverflowError` در تبدیل ورودی عددی به float. تست‌های رگرسیون افزوده و توسط کاربر اجرا شدند (`pytest src/tests/test_stage7_valuation.py -q`: **110 passed**). بااین‌حال معیار پذیرش نهایی این Task محقق نشده است: وابستگی‌های S7-T007 تا S7-T010 و S7-T013 تا S7-T018 همچنان حل‌نشده‌اند؛ به‌ویژه 029 PARTIAL و 022/023/024/027 BLOCKED. بنابراین این بازبینی مقدماتی جایگزین بازنگری نهایی پس از تعیین تکلیف وابستگی‌ها نیست و Task همچنان BLOCKED می‌ماند.
- [ ] **034 · S7-T012 — تأیید نهایی Stage 7:** معیارهای خروج بخش E همین Master Packet با PASS/BLOCKED/OPEN و شواهد واقعی ثبت شوند؛ Stage 7 فقط با بسته‌شدن معیارهای حیاتی تکمیل اعلام شود.

### بستهٔ 2 — تصمیمات مالک باقی‌مانده از Target 4

> فقط تکالیف حل‌نشدهٔ فهرست‌شده در فایل قدیمی Target 4 نگه داشته شده‌اند. گزارش‌ها، ادعاهای انجام کار، SHAها و نتایج تست آن فایل مبنای تأیید یا تغییر وضعیت نیستند. هیچ‌یک از Taskهای زیر DONE محسوب نمی‌شود.


- [!] **052 · S7-T024 — R9/D7: قرارداد provenance زمانی Benchmark P/E:** قرارداد مسئولیت ثبت شد: Caller مشاهدات benchmark و provenance مبتنی بر منبع، شناسهٔ شرکت، تاریخ مشاهدهٔ جلالی، هویت دورهٔ مالی، ارجاعات قابل‌ردیابی منبع و شناسه‌های source/version/revision در صورت دسترسی را می‌دهد؛ برای ادعای تاریخی PIT، شواهد timestamp انتشار/دسترس‌پذیری و پیوند کافی EPS و قیمت بازار را نیز فراهم می‌کند. Stage 7 وجود و سازگاری این موارد و انطباق شرکت/دوره را اعتبارسنجی می‌کند، provenance مفقود/متناقض/ناکافی را رد یا fail-closed می‌کند، زمان انتشار را از تاریخ مشاهده استنباط نمی‌کند و P/E تاریخی precomputed اثبات‌نشده را نمی‌پذیرد. این تصمیم، وجود دادهٔ واقعی یا اجرای runtime validation را ثابت نمی‌کند. در کد بررسی‌شده benchmarkها آرایه‌های float بدون provenance هستند و validation زمانی/شرکتی/دوره‌ای برای آن‌ها وجود ندارد؛ شواهد بیرونی provenance نیز ارائه نشده است. بنابراین Task و ادعای full PIT همچنان BLOCKED می‌مانند.

### بستهٔ 3 — انطباق Stage 5 با ممنوعیت persistence خروجی (تصمیم قطعی مالک)

### F2-A. شرح و معیار پذیرش Taskهای Forecast persistence remediation

- [x] **053 · S7-T025 — هم‌ترازی مستندات Stage 5 با منع persistence خروجی — DONE:** بخش‌های فعال Stage 5 دربارهٔ Forecast Versioning، Forecast Record و Auditability با R-05 هم‌راستا هستند؛ طراحی قدیمی version history صریحاً HISTORICAL / SUPERSEDED است. عملیات 053-10 با بازخوانی OA1.7 در `07_Stage7_Valuation.md` و بخش‌های 24، 28 و 29 در `05_Stage5_Forecast_Engine.md` بسته شد. این closure فقط هم‌ترازی مستندات را ثبت می‌کند. remediationهای اجرایی مستقل در Taskهای 054–057 نیز جداگانه DONE ثبت شده‌اند؛ محدودیت نبود caller برنامه‌ای واقعی و اثبات E2E همچنان در Taskهای مسیر تولیدی پیگیری می‌شود.
- [x] **054 · S7-T026 — حذف write path تولیدی Forecast persistence — DONE:** بازبینی فعلی `src` هیچ `ForecastRecordRepository`، save/persist API، factory/wiring تولیدی یا فراخوانی ذخیرهٔ Forecast پیدا نکرد. `src/forecast/__init__.py` فقط result/engine/service را export می‌کند؛ `generate_forecast` در `src/forecast/service.py` داده‌ها را می‌خواند، `ForecastEngine` را فراخوانی می‌کند و `CompanyForecastResult` را برمی‌گرداند، بدون DB mutation. `to_record()`/`records()` در `src/forecast/schema.py` فقط dataclass حافظه‌ای می‌سازند؛ `forecast_id` ورودی نادیده گرفته می‌شود و `ForecastRecord` شناسهٔ DB ندارد. جست‌وجوی کل `src` نشان داد مدل‌های `ForecastVersion`/`ForecastInputRefModel` فقط در تعریف legacy و migration runner ارجاع می‌شوند; Migration 7 تاریخی جدول‌ها را می‌سازد و Migration 8 حذف می‌کند. Stage 6 در `evaluation/pipeline.py` رکوردهای runtime را ورودی read-only می‌گیرد؛ Stage 7 در `valuation/service.py` نتیجهٔ runtime را می‌گیرد و Stage 9 در `decision/service.py` همان نتیجه را به valuation/decision می‌رساند. caller تولیدی Stage 5 در سورس پیدا نشد، پس E2E واقعی اثبات نشده؛ نبود آن محدودیت مستقلی است و مسیر مصنوعی ساخته نمی‌شود. تست‌های اجراشده توسط کاربر (ثبت‌شده در `reply.md`): `test_stage5_forecast.py` + `test_stage6_production_pipeline.py`: 349 passed in 2.78s؛ `test_stage789_service_interface.py`: 4 passed in 1.40s. هیچ تستی در این Task اجرا نشد. حذف مدل/schema تاریخی به Task 055 واگذار است.
- [x] **055 · S7-T027 — حذف schema persistence خروجی Forecast با migration ایمن — DONE (2026-12-09):** Migration 18 در clean lineage و Migration 19 در legacy-v9 lineage فقط دو جدول منسوخ `forecast_input_refs` و `forecast_versions` را حذف می‌کنند؛ Migrationهای تاریخی حفظ شده‌اند. پیش از حذف، SQLite بررسی FKهای خارجی، viewها و triggerها را انجام می‌دهد و در صورت وابستگی/ابهام fail-closed و rollback می‌کند؛ dialect غیر SQLite نیز در صورت وجود جدول هدف از حذف تأییدنشده خودداری می‌کند. اجرای تکراری و نبود جدول هدف بی‌خطر است. تست‌ها هر دو lineage، حفظ جدول/دادهٔ نامرتبط و توقف در حضور وابستگی را پوشش می‌دهند. طبق نتیجهٔ اعلام‌شدهٔ مالک: **43 passed in 11.20s** با فرمان `pytest src/tests/test_stage1_database_integrity.py src/tests/test_migration_12_constraints.py`. Migration روی دیتابیس عملیاتی اجرا نشده است. مرجع گزارش: `reply.md`، Task 055.
- [x] **056 · S7-T028 — بازطراحی تست‌ها برای اثبات عدم persistence خروجی — DONE (2026-12-10):** تست‌های runtime Stage 5 و Stage 6 تولید/تبدیل Forecast و نبود write خروجی را می‌سنجند؛ migration clean v17→18 و legacy-v9 v18→19 نبود جداول خروجی و حفظ sentinelهای خام و نرمال‌شده را می‌سنجند. PIT/provenance ورودی، مصرف پایین‌دستی و تست‌های Task 055 حفظ شده‌اند. شواهد تفصیلی و محدودیت E2E در «Closure Evidence — Task 056» انتهای Packet آمده است. نتیجهٔ `397 passed in 13.59s` فقط طبق گزارش مالک ثبت می‌شود؛ این ایجنت تست اجرا نکرد.
- [x] **057 · S7-T029 — ممیزی حفظ جریان runtime و مصرف‌کنندگان Forecast — DONE (2026-12-09):** گزارش مالک در `reply.md` مسیرهای Stage 5 تولید (`generate_forecast`)، ساخت `CompanyForecastResult`/`ForecastRecord` در حافظه، مصرف read-only در Stage 6، و handoff مستقیم نتیجه به Stage 7 و Stage 9 را با مسیرها و شماره‌خط‌ها ثبت کرد. در محدودهٔ runtime بررسی‌شده هیچ وابستگی مصرف‌کننده به Forecast ID، ForecastRecord ذخیره‌شده یا repository persistence مشاهده نشد؛ provenance ورودی در `input_refs` و نتیجهٔ runtime منتقل می‌شود. تست‌های Stage 5/6/7→9 به‌عنوان test-only تفکیک شدند. محدودیت مهم نیز ثبت شد: caller برنامه‌ای واقعی که Stage 5 را تولید و خروجی را به مراحل پایین‌دست تحویل دهد پیدا/اثبات نشد؛ بنابراین E2E ادعا نمی‌شود و این شکاف در Taskهای مسیر واقعی/E2E باقی است. هیچ کد یا تستی در این Task تغییر یا اجرا نشد. مرجع گزارش: `reply.md`، Prompt `S7-AUDIT-057`.

### بستهٔ 4 — پیگیری Supplementary Audit (2026-11-01)

- [x] **058 · S7-REMED-001 — DONE:** هیچ `utcnow()` در فایل‌های هدف باقی نمانده و timestampهای تولیدی با `datetime.now(timezone.utc).replace(tzinfo=None)` قرارداد naive UTC را حفظ می‌کنند؛ 24 محل تاریخی Audit از قبل اصلاح شده بودند. Regressionهای Stage 1، KPI و Trend قرارداد زمانی را pin می‌کنند: آزمون ingestion ساعت سرویس را ثابت می‌کند و مقدار UTC و naive بودن `finished_at` ذخیره‌شده را بررسی می‌کند؛ آزمون KPI هر 21 خروجی را می‌پوشاند و آزمون Trend هم زمان ثابت و مقادیر محاسباتی سه افق را بررسی می‌کند. هیچ فرمول یا رفتار محاسباتی تغییر نکرده و Warningها filter یا suppression نشده‌اند. نتیجهٔ مالک: **134 passed in 1.30s**. Prompt جاری این Task را `058 · S7-T030` نامیده؛ این شناسه با Task ثبت‌شدهٔ `058 · S7-REMED-001` تعارض دارد و برای جلوگیری از تغییر/تکرار شناسه، ثبت ثابت Packet حفظ شده است.
- [x] **059 · S7-REMED-002 — DONE:** در `src/tests/test_ingestion_fx.py` نبود خود `openpyxl` با شکست صریح pytest و پیام dependency اجباری و راهنمای نصب requirements گزارش می‌شود؛ خطاهای مربوط به dependencyهای دیگر دست‌نخورده بالا می‌روند. مسیر واقعی XLSX و assertionهای اصلی حفظ شده‌اند. `openpyxl` در `requirements.txt` موجود است و CI آن را از requirements نصب می‌کند؛ این دو فایل تغییر نکردند. اجرای کاربر: **8 passed in 5.49s**. گزارش Task در `reply.md` ثبت شد.
- [x] **060 · S7-AUD-011 — CANCELLED (ورودی PDF بازنشسته شد):** ممیزی شکست استخراج PDF فزر دیگر در دامنهٔ فعال Stage 7 نیست. تصمیم مالک در DB-CODAL-RETIRE-001 (2026-11-21) ورودی فایل CODAL را به Excel/CSV محدود و مسیرهای acquisition/extraction/adapter/pipeline مربوط به PDF و corpus آن را بازنشسته کرده است؛ یادداشت تاریخی بالای همین Master Packet نیز اعلام می‌کند هر دستور تست/وضعیت PDF پیشین superseded است. بنابراین بررسی شکست قدیمی `Fzar.pdf` و اجرای مجدد تست PDF انجام نمی‌شود و هیچ معیار تست/کد PDF برای احیای مسیر تغییر نخواهد کرد. این Task با وضعیت **CANCELLED** بسته می‌شود، نه DONE؛ هیچ ادعایی دربارهٔ رفع باگ PDF مطرح نیست.

**تعیین تکلیف Task 060 پس از بازنشستگی PDF — 2026-12-09:** Task 060 صرفاً دربارهٔ شکست مسیر PDF بود. تصمیم بعدی مالک و سند DB-CODAL-RETIRE-001، PDF را از ورودی‌های پشتیبانی‌شده خارج کرده و مسیرهای استخراج/تست PDF را بازنشسته کرده‌اند؛ بنابراین انجام ممیزی یا اصلاح PDF اکنون خارج از معماری فعال و غیرضروری است. Task با وضعیت CANCELLED ثبت شد؛ گزارش شکست تاریخی حفظ می‌شود، اما مسیر PDF احیا نمی‌شود.

**ثبت یافته‌های Supplementary Audit (گزارش `reply.md`، 2026-11-01):** اجرای کامل گزارش‌شدهٔ کاربر 153 رخداد `DeprecationWarning` داشته است؛ ممیزی 24 محل `datetime.utcnow()` را شمرده، نه 153 محل کد. یافته‌ها: ingestion یک محل، fixture تست Stage 1 یک محل، KPI عمومی 11، KPI شرطی 1، KPI صنعت 9، Trend یک محل. قرارداد موجود naive UTC است؛ `src/models/audit.py` آن را برای DateTime مدل حفظ می‌کند و تست Trend نیز خروجی timestamp را naive pin می‌کند. تبدیل مستقیم به aware UTC ممنوع تا قراردادهای DB و مصرف‌کننده بررسی شوند. فایل‌های هدف شناسایی‌شده در گزارش: `src/ingestion/codal/ingestion.py`, `src/kpi/universal.py`, `src/kpi/conditional.py`, `src/kpi/industry.py`, `src/trend/engine.py`, `src/tests/test_stage1_rules.py`, `src/tests/test_stage2_kpis.py`, `src/tests/test_stage4_trend.py`. برای openpyxl، `requirements.txt` و `.github/workflows/tests.yml` آن را نصب/اعلام می‌کنند، اما `src/tests/test_ingestion_fx.py` با `importorskip` نبود آن را پنهان می‌کند؛ نصب در محیط محلی کاربر بر عهدهٔ کاربر است. برای PDF، گزارش اجرای کاربر با `Fzar.pdf` از Skip خارج شد و شکست line 412 را ثبت کرد؛ هیچ تحلیل محتوای PDF یا علت قطعی در این به‌روزرسانی ادعا نمی‌شود. خود گزارش Supplementary Audit تست یا فرمانی اجرا نکرده است.

### بسته‌های اجرایی بعدی

- [ ] **035 · S7-PLAN-001 — اصلاحات قطعی PIT/پارامتر/قرارداد:** فقط پس از فراهم‌شدن قرارداد یا شواهد معتبر و فقط برای نقص اجرایی اثبات‌شده؛ رفتار deferred بدون مصوبه فعال نشود.
- [!] **036 · S7-PLAN-002 — اثبات مسیر اجرایی و تست یکپارچهٔ واقعی — BLOCKED:** ماتریس شواهد این Package در ادامهٔ ردیف ثبت شده است. نبود coordinator و Session owner در application path مانع اثبات زنجیره تا Stage 9 است؛ E2E بر مبنای اتصال ساختگی مجاز نیست.

  **Execution matrix (ورودی → اجرا → خروجی / caller / Session):**

  | Stage | ورودی و منبع | اجرا و خروجی | Caller و Session | مصرف‌کنندهٔ اثبات‌شده |
  |---|---|---|---|---|
  | 1 — دادهٔ منبع | دادهٔ مالی ذخیره‌شده؛ `src/forecast/queries.py` آن را با `Session` می‌خواند | `ingest_codal_report` در `src/ingestion/service.py` ورودی منبع را می‌نویسد؛ خروجی تحلیلی تولید نمی‌کند | ingestion caller باید Session بدهد؛ سرویس در مسیر نوشتن commit/rollback می‌کند و آن را نمی‌بندد | Stage 5 queryها می‌توانند facts را بخوانند؛ زنجیرهٔ کامل از ingestion تا مراحل بعد اثبات نشده |
  | 3 — Fundamental | `KPIResult`ها و identity/peer/history از caller | `FundamentalScoringEngine.calculate_score` → `FundamentalScoreResult` | engine دادهٔ آماده می‌گیرد؛ Session ندارد؛ caller تولیدی اثبات نشد | `calculate_decision_as_of_jalali` نتیجهٔ آماده را می‌پذیرد؛ تولید آن را هماهنگ نمی‌کند |
  | 4 — Trend | سری‌های تاریخی از caller | `TrendEngine.evaluate_trend` → `TrendResult` | engine دادهٔ آماده می‌گیرد؛ Session ندارد؛ caller تولیدی اثبات نشد | `generate_and_persist_forecast`، `TrendResult` آماده را می‌پذیرد؛ caller تولیدی اثبات نشد |
  | 5 — Forecast | facts و periodها از `src/forecast/queries.py` به‌علاوهٔ `TrendResult` | `generate_and_persist_forecast` → `CompanyForecastResult`؛ service فعلی `ForecastRecordRepository` persistence هم دارد | Session از caller می‌آید؛ service مستنداً caller-owned است و commit/close نمی‌کند؛ app caller اثبات نشد | Decision service Forecast آماده می‌گیرد؛ آن را تولید/بازیابی نمی‌کند |
  | 8 — Market | ردیف‌های MarketDaily تا تاریخ جلالی از `select_market_history_as_of` | `analyze_market_as_of_jalali` → `MarketSignalResult` | Session از caller می‌آید؛ سرویس نمی‌بندد؛ benchmark نیز caller-supplied است؛ app caller اثبات نشد | Decision service Market result آماده می‌گیرد؛ آن را تولید نمی‌کند |
  | 7 — Valuation | Forecast آماده + قیمت ذخیره‌شده تا تاریخ جلالی | `calculate_valuation_as_of_jalali` → `ValuationResult` | Session از caller می‌آید؛ orchestration Stage 7→9 می‌تواند آن را استفاده کند | `calculate_decision_as_of_jalali` همان خروجی را به Stage 9 می‌دهد |
  | 9 — Decision | Fundamental، Valuation و Market آماده | `DecisionEngine.make_decision` → `FinalDecisionResult` | Session ندارد؛ `calculate_decision_as_of_jalali` wrapper آن است و نتیجه را به caller برمی‌گرداند؛ app/UI caller یا persistence اثبات نشد | مصرف‌کنندهٔ برنامه‌ای/نمایشی اثبات نشد |

  **Session lifecycle و هویت:** `src/core/database.py` فقط `SessionLocal = sessionmaker(...)` تعریف می‌کند؛ `src/scripts/init_db.py:init_db` و `src/scripts/migrate_db.py:main` schema operations هستند و Session اجرایی stage نمی‌سازند. stage services Session موجود را دریافت می‌کنند؛ Forecast و Market/Valuation/Decision orchestration transaction را commit/rollback یا Session را close نمی‌کند. ingestion write services خودشان commit/rollback دارند، ولی Session را caller می‌دهد. یک Session owner یا transaction policy مشترک برای اجرای stages اثبات نشد. Company/period در Forecast/Decision نتایج منتقل و در Decision wrapper تطبیق داده می‌شوند؛ تاریخ تحلیل جلالی برای Market/Valuation پاس داده می‌شود؛ caller تولیدی‌ای که این مقادیر را از Stage 1 تا 9 پیوسته propagate کند یافت نشد.
- [ ] **037 · S7-PLAN-003 — رگرسیون و اجرای تست نهایی توسط کاربر:** پس از تغییرات، فرمان دقیق تست‌های هدفمند و مجموعهٔ کامل ارائه شود؛ ایجنت تست اجرا نکند و تست اجرا‌نشده موفق شمرده نشود.
- [~] **038 · S7-PLAN-004 — بازنگری نهایی engine — PARTIAL:** Package 4 بازبینی محدود را انجام داد و دو اصلاح مستقل در `src/valuation/engine.py` به‌همراه تست رگرسیون در `src/tests/test_stage7_valuation.py` ثبت شد: (1) رد Forecast با `company_id` یا `forecast_period_id` نامنطبق با درخواست Valuation؛ (2) مدیریت `OverflowError` در `_finite_or_none` و `_clamp_score`. فرمول مالی، پارامترها، آستانه‌ها، وزن سناریوها و قواعد گردکردن تغییر نکردند. کاربر فرمان `pytest src/tests/test_stage7_valuation.py -q` را اجرا کرد: **110 passed**. این نتیجه فقط تست هدفمند را تأیید می‌کند؛ 038 تا زمان تعیین تکلیف وابستگی‌ها و تکمیل بازنگری نهایی DONE نیست.

**Package 4 — Final Valuation Engine Review (گزارش `reply.md`، 2026-11-01):** بازبینی محدود انجام شد؛ دو نقص مستقل در `src/valuation/engine.py` اصلاح و برای آن‌ها تست رگرسیون در `src/tests/test_stage7_valuation.py` افزوده شد: تطبیق identity شرکت/دورهٔ Forecast با درخواست Valuation و guard کردن `OverflowError` در `_finite_or_none` و `_clamp_score`. تغییر فرمول، پارامتر، آستانه، وزن سناریو یا rounding گزارش نشد. کاربر `pytest src/tests/test_stage7_valuation.py -q` را اجرا کرد: **110 passed**. این شواهد فقط اصلاحات و تست هدفمند را پوشش می‌دهد؛ provenance تاریخی P/E، completeness، PIT و مسیر واقعی تولیدی حل نشده‌اند. وضعیت: **033 BLOCKED با بازبینی مقدماتی؛ 038 PARTIAL**. کنترل محدوده: Agent برخلاف فهرست مجاز، `PROMPT.md` را خوانده است؛ مورد به‌عنوان انحراف گزارش‌شده ثبت شد و هیچ تغییر آن فایل گزارش نشده است. Agent تست اجرا نکرده است.
- [ ] **039 · S7-PLAN-005 — بستن Stage 7:** همهٔ معیارهای پایان باید PASS شوند یا موانع بحرانی با اثر و تصمیم لازم صریحاً BLOCKED بمانند؛ مورد BLOCKED هرگز DONE محسوب نشود.

## C. داشبورد وضعیت فعلی (ارجاع به Taskهای بخش A و B)

این بخش **Task Register مستقل نیست**؛ خلاصهٔ وضعیت جاری است. هر ردیف به Task اصلی ارجاع می‌دهد تا از ایجاد شماره یا شناسهٔ تکراری جلوگیری شود. وضعیت هر Task فقط در ردیف اصلی آن در بخش A یا B تغییر می‌کند.

- [STATUS] **C-01 — وضعیت کل Stage 7:** OPEN؛ تا عبور از معیارهای پایان بخش E باز می‌ماند.
- [STATUS] **C-02 — AMENDMENT-OA1:** سیاست مالک مستند و مصوب است؛ پیاده‌سازی جزئی انجام شده: **025 و 026 DONE**؛ **022، 023، 024 و 027 BLOCKED** و هنوز مانع تکمیل OA1 هستند.
- [STATUS] **C-03 — قرارداد D9/PIT و پارامترهای تاریخ‌دار:** PARTIAL؛ سیاست معماری D9 مستند شد؛ vintages تاریخی و full PIT هنوز باز؛ ارجاع: **029 · S7-T007**.
- [STATUS] **C-04 — قرارداد هشدارها و ورودی‌ها:** PARTIAL؛ D1–D5 deferred؛ D6 فقط EPS و TARGET_PE و Driverها/فرمول‌های sector-specific (از جمله Bank/Holding) در V1 deferred و D6 حل‌نشده؛ قرارداد runtime محدود D7 و OA1.6 با تست متمرکز مالک تأیید شده‌اند، بدون ادعای full PIT یا پوشش کامل ورودی‌ها؛ OA1.5 انتخاب مجموعهٔ کامل در **024 · S7-T015** همچنان BLOCKED؛ ارجاع: **030 · S7-T008**.
- [STATUS] **C-05 — مسیر واقعی یکپارچه تا Stage 9:** audit DONE؛ فقط handoff کتابخانه‌ای Stage 7→9 موجود است؛ تولید و هماهنگی مراحل upstream، entrypoint، Session owner و caller UI اثبات نشده‌اند؛ ارجاع: **031 · S7-T009**.
- [STATUS] **C-06 — تست E2E واقعی:** BLOCKED؛ تست سرویس Stage 7→9 ورودی‌های Stage 3/5/8 را خودش می‌سازد؛ ارجاع: **032 · S7-T010**، **036 · S7-PLAN-002** و معیار **043 · S7-EXIT-004**.
- [STATUS] **C-07 — بازنگری نهایی engine:** بازبینی مقدماتی و دو اصلاح مستقل انجام شد؛ تست هدفمند کاربر 110 passed؛ اما تکمیل نهایی همچنان BLOCKED تا تعیین تکلیف وابستگی‌ها؛ ارجاع: **033 · S7-T011** و **038 · S7-PLAN-004 (PARTIAL)**.
- [STATUS] **C-08 — تأیید نهایی Stage 7:** OPEN؛ ارجاع: **034 · S7-T012**.
- [STATUS] **C-09 — Audit کامل Forecast persistence:** ممیزی DONE؛ تعارض با OA1.7 قطعی و تصمیم مالک روشن است. حذف schema در **055 DONE** و remediation تست در **056 · S7-T028 DONE** است؛ ارجاع: **016 و 028** برای audit تکمیل‌شده و **053 تا 057 DONE**؛ نبود caller تولیدی و E2E محدودیت مستقل باقی است.
- [STATUS] **C-10 -- Owner decisions R5 through R9/D7:** Statuses are recorded in Tasks **048-052 / S7-T020 through S7-T024**. R5 (**048**) records formal non-approval of Genesis and is DONE as a decision; R6 (**049**) is DONE for V1 scope; R7/R8 (**050-051**) are recorded; R9/D7 (**052**) remains BLOCKED for missing evidence and runtime validation. None establishes historical vintages or full PIT; **029 / S7-T007** remains PARTIAL.
- [STATUS] **C-11 — دو Skip در full suite:** علت‌های تاریخی در **019 · S7-TEST-003 DONE** ثبت شد. Remediation XLSX در **059 · S7-REMED-002 DONE** است. آزمون PDF تاریخی پس از بازنشستگی رسمی PDF از دامنه خارج شد و **060 · S7-AUD-011 CANCELLED** است؛ این نتیجه به معنی رفع یا تأیید مسیر PDF نیست.
- [STATUS] **C-12 — شواهد تست موجود:** نتایج گزارش‌شده در **017 و 018 · S7-TEST-001/002** فقط همان فرمان‌های اجراشده را پوشش می‌دهند و اثبات E2E یا PIT کامل نیستند.

## D. قواعد و محدودیت‌های ثابت (Rule Register)

موارد این بخش **Task اجرایی نیستند**؛ قواعد حاکم بر همهٔ Taskها هستند. بنابراین به‌جای checkbox وضعیت انجام، شناسهٔ پایدار Rule دارند. اگر اجرای یک Rule نیازمند کار جدید باشد، آن کار باید به‌صورت Task مستقل در بخش B ثبت شود؛ خود Rule با انجام یک کار تیک نمی‌خورد.

- [RULE] **R-01 — تقویم:** تاریخ‌های منطق مالی فقط با تقویم جلالی و قراردادهای موجود تفسیر شوند.
- [RULE] **R-02 — منع حدس مالی/داده‌ای:** فرمول، threshold، تاریخ اعتبار، مقدار پارامتر، نگاشت صنعت، منبع داده یا مقصد ذخیره‌سازی حدس زده نشود.
- [RULE] **R-03 — مالکیت اجرای تست:** تست‌ها را کاربر اجرا می‌کند؛ ایجنت فقط فرمان دقیق پیشنهادی را ارائه می‌دهد.
- [RULE] **R-04 — حذف Industry P/E از سیاست فعال:** Industry P/E مبنای فعال ارزانی/گرانی یا Target P/E نیست.
- [RULE] **R-05 — عدم persistence خروجی محاسباتی/تحلیلی:** دیتابیس برنامه فقط ورودی‌ها و داده‌های منبع را نگهداری می‌کند. هیچ خروجی محاسباتی یا تحلیلی، از جمله Forecast Record/Version، سناریوها، نتایج valuation/decision یا تاریخچهٔ آن‌ها، در DB ذخیره نشود؛ provenance مربوط به خروجی نیز نباید با اتصال به رکورد خروجی در DB ماندگار شود. خروجی برای نمایش در UI به‌صورت runtime مصرف می‌شود؛ اگر کاربر بخواهد خروجی‌ای را نگه دارد، ذخیره‌سازی باید از قابلیت UI و خارج از جداول دیتابیس برنامه انجام شود. وضعیت audit Forecast: DONE؛ هم‌ترازی مستندات Stage 5 در **053 · S7-T025 DONE** است؛ متن OA1.7 در `07_Stage7_Valuation.md` با قرارداد فعال Stage 5 هم‌راستا شده و حذف schema در **055 · S7-T027 DONE** بسته شد؛ remediation تست‌ها در **056 · S7-T028 DONE** است؛ runtime consumer audit در **057 · S7-T029 DONE** است. Task 054 با شواهد closure در انتهای این بسته DONE شد.
- [RULE] **R-06 — ترتیب بازنگری engine:** `src/valuation/engine.py` تا آخرین بستهٔ فنی بازطراحی نشود.

## E. معیار پایان Stage 7

- [ ] **040 · S7-EXIT-001:** کد، مشخصات و تست‌ها با سیاست‌های V1 و AMENDMENT-OA1 سازگار باشند.
- [ ] **041 · S7-EXIT-002:** D7/D9 و PIT بر اساس شواهد و تصمیم معتبر تعیین تکلیف شده باشند؛ full PIT بدون provenance واقعی ادعا نشود.
- [ ] **042 · S7-EXIT-003:** قرارداد هشدارها و مصرف‌کنندگان مطابق شواهد باشد؛ هشدارهای OA1.5 و OA1.6 پیاده‌سازی و تست شده باشند.
- [ ] **043 · S7-EXIT-004:** مسیر واقعی برنامه تا Stage 9 با تست معتبر اثبات شده باشد؛ یا شکاف معماری، اثر و تصمیم لازم مالک صریحاً ثبت شده باشد، بدون ادعای تکمیل زنجیره.
- [ ] **044 · S7-EXIT-005:** کاربر خروجی واقعی تست‌های هدفمند، تست یکپارچهٔ ممکن و مجموعهٔ کامل لازم را ارائه کرده باشد؛ علت Skipها روشن شده باشد.
- [ ] **045 · S7-EXIT-006:** بازنگری نهایی `src/valuation/engine.py` انجام شده باشد.
- [ ] **046 · S7-EXIT-007:** هیچ مانع بحرانی بدون تصمیم روشن و ثبت‌شده باقی نمانده باشد؛ تعارض Forecast persistence حل یا صریحاً با اثر و تصمیم لازم BLOCKED شده باشد.
- [ ] **047 · S7-EXIT-008:** Industry P/E در مسیر فعال ارزانی/گرانی یا Target P/E استفاده نشود و same-company historical Forward P/E پیاده‌سازی و تأیید شده باشد.

**قانون نهایی:** سبز بودن تست‌های موجود، تکمیل مستندات یا بسته‌شدن بعضی auditها به‌تنهایی پایان Stage 7 را ثابت نمی‌کند. Stage 7 تا زمانی که معیارهای حیاتی با شواهد کافی بسته نشده‌اند، OPEN باقی می‌ماند.

## F. شرح اجرایی کامل Taskها و قواعد ثبت وضعیت (ادغام‌شده از tasksToDo.md)

این بخش جزئیات اجرایی و معیارهای پذیرش Taskهای فعال را تکمیل می‌کند. شماره و شناسهٔ هر Task همان شماره و شناسهٔ بخش B است؛ این بخش Task جدید ایجاد نمی‌کند و در صورت اختلاف، تصمیم‌های مالک در AMENDMENT-OA1 و محدودیت‌های بخش D اولویت دارند.

### F1. تعریف وضعیت‌ها

- **OPEN:** کار انجام نشده یا شواهد کافی برای پذیرش آن وجود ندارد.
- **IN_PROGRESS:** کار در حال انجام است.
- **BLOCKED:** ادامهٔ کار به تصمیم مالک، منبع داده، قرارداد یا پیش‌نیاز مفقود وابسته است.
- **DONE:** تمام معیارهای پذیرش با شواهد قابل بررسی احراز شده‌اند؛ گزارش ایجنت به‌تنهایی کافی نیست.
- **CANCELLED:** کار با دلیل روشن و ثبت‌شده دیگر لازم نیست.
- وضعیت‌های گزارش Prompt یعنی DONE، PARTIAL، NOT DONE و BLOCKED باید برای تک‌تک شناسه‌های خواسته‌شده اعلام شوند؛ این وضعیت گزارش اجراست و جایگزین وضعیت پایدار Task در چک‌لیست نیست.

### F2. شرح و معیار پذیرش تفصیلی Taskهای OA1

**022 · S7-T013 — Same-company historical Forward P/E**
- پیاده‌سازی و مصرف historical Forward P/E همان شرکت به‌عنوان تنها مبنای ارزیابی نسبی ارزانی/گرانی.
- خروجی باید Current Forward P/E، سری تاریخی همان شرکت، آمار پشتیبانی‌شده (از جمله median فقط در صورت مجازبودن در مشخصات و وجود مشاهدات معتبر)، ارزیابی نسبی و تاریخ/provenance مشاهدات را از هم تفکیک کند.
- بخش‌های مستقلاً قابل اقدام: مصرف سری تاریخی موجود فقط در صورت تأمین caller با هویت شرکت/دوره؛ تفکیک current از historical series/median؛ حذف Industry از relative assessment؛ ثبت provenance در حد اطلاعاتی که caller واقعاً فراهم می‌کند.
- بخش‌های متوقف تا تأمین قرارداد/شواهد: منبع دادهٔ خام با publication/availability، انتخاب latest-complete set با cutoff زمانی معتبر، و هرگونه ادعای full PIT. این موارد به S7-T007 و قرارداد D7/D9 وابسته‌اند.
- **پذیرش:** تست‌های کاربر اثبات کنند relative assessment فقط به same-company historical Forward P/E وابسته است و Industry در آن دخالت ندارد. در نبود provenance کامل، محدودیت یا fail-closed صریح باشد؛ full PIT ادعا نشود.
- **ممنوع:** اختراع منبع داده، قرارداد provenance، threshold یا formula.

**023 · S7-T014 — Historical P/E از دادهٔ خام**
- Historical P/E از دادهٔ مالی و بازار زیربنایی همان شرکت محاسبه شود؛ مقدار عددی آماده و بدون منبع/provenance به‌عنوان ورودی معتبر پذیرفته نشود.
- تاریخ دورهٔ مالی باید از تاریخ انتشار و زمان دسترس‌پذیری جدا باشد.
- اگر دادهٔ جدیدتر ناقص است، آخرین مجموعهٔ کامل قبلی استفاده شود؛ تاریخ واقعی دادهٔ انتخاب‌شده، هشدار و فهرست ورودی‌های مفقود ثبت شود.
- **پذیرش:** تست‌های منفی برای precomputed P/E بدون provenance، گزارش تاریخ واقعی دادهٔ استفاده‌شده و fail-closed در نبود هر مجموعهٔ کامل معتبر را پوشش دهند.
- **ممنوع:** ساختن یا حدس‌زدن مقدار P/E.

**024 · S7-T015 — Latest complete input set**
- برای هر محاسبه، آخرین مجموعهٔ کامل و معتبر انتخاب شود که هویت شرکت، دوره، منبع، cutoff و اعتبار زمانی لازم را برآورده کند.
- مشاهدات شرکت‌ها، دوره‌ها یا نسخه‌های Forecast ناسازگار نباید با هم ترکیب شوند.
- تعریف completeness باید از قرارداد ورودی همان محاسبه پیروی کند و نباید به‌صورت سلیقه‌ای تعریف شود.
- اگر مجموعهٔ جدیدتر ناقص است، آخرین مجموعهٔ کامل قبلی انتخاب و هشدار به‌همراه فهرست دقیق missing inputs صادر شود.
- **پذیرش:** تست‌های کاربر fallback، تاریخ/نسخهٔ واقعی انتخاب‌شده، هشدار و فهرست missing inputs را اثبات کنند.

**025 · S7-T016 — Market-price observation date alert**
- آخرین قیمت بازار در یا قبل از تاریخ تحلیل جلالی انتخاب شود.
- تاریخ واقعی مشاهدهٔ قیمت گزارش شود؛ اگر با تاریخ تحلیل تفاوت دارد، هشدار صریح باید هر دو تاریخ را نشان دهد.
- نبود قیمت واجد شرایط باید fail-closed شود، مگر اینکه مالک تصمیم جداگانه‌ای بگیرد.
- **پذیرش:** تست‌های کاربر اختلاف تاریخ و fail-closed در نبود قیمت واجد شرایط را پوشش دهند.
- این رفتار به‌تنهایی اثبات PIT کامل نیست؛ publication/availability واقعی را نمی‌توان از تاریخ معامله یا زمان ingestion استنتاج کرد.

**026 · S7-T017 — حذف Industry P/E از مسیر فعال**
- Industry Forward P/E و Industry TTM P/E از ارزیابی cheap/expensive و hierarchy فعال Target P/E حذف یا غیرفعال شوند تا OA1.4 رعایت شود.
- fallback قدیمی مبتنی بر Industry نباید به‌عنوان سیاست فعال V1 باقی بماند.
- اگر فیلدهای Industry برای سازگاری قرارداد قدیمی باقی می‌مانند، صرفاً metadata/legacy باشند و مبنای تصمیم ارزانی/گرانی قرار نگیرند.
- **پذیرش:** تست‌ها نشان دهند Target P/E و relative assessment به Industry median وابسته نیستند.

**027 · S7-T018 — رد precomputed P/E بدون provenance**
- هر مسیر ورودی که سری عددی P/E را بدون دادهٔ زیربنایی و provenance بپذیرد باید رد یا fail-closed شود.
- P/E مشتق‌شده فقط در runtime از مشاهدات خام محاسبه شود.
- **پذیرش:** تست‌های منفی، ورودی precomputed فاقد منبع/provenance را رد کنند.

**028 · S7-T019 — Audit Forecast persistence**
- مدل‌ها، جداول، repositoryها و مسیرهای write مربوط به Forecast Record/Versioning در مشخصات Stage 5 و کد موجود شناسایی شوند.
- هر مورد با OA1.7 (ممنوعیت persistence خروجی تحلیلی) مقایسه شود؛ تعارض، محل دقیق، اثر و گزینه‌های remediation برای تصمیم مالک گزارش شوند.
- **پذیرش:** گزارش audit محل‌های persistence و گزینه‌های remediation را با شواهد فایل/کد مشخص کند.
- **ممنوع:** در این Task هیچ مدل، جدول یا کد persistence حذف یا تغییر داده نشود. این audit اکنون DONE است؛ remediation مستندات در 053، write path در 054، حذف schema در 055، بازطراحی تست در 056 و runtime consumers در 057 بسته شده‌اند.
- [x] **053 · S7-T025 — هم‌ترازی مستندات Stage 5 با منع persistence خروجی:** قراردادهای قدیمی Stage 5، به‌ویژه بخش‌های 24 (Forecast Versioning)، 26 (ذخیرهٔ اطلاعات برای ارزیابی)، 28 (Forecast Record) و 29 (Auditability)، با تصمیم مالک و R-05 بازنویسی شدند. نگهداری تاریخچهٔ خروجی در DB ممنوع است؛ اطلاعات تاریخی/طراحی قبلی فقط با برچسب تاریخی یا superseded حفظ شود. قرارداد باید روشن کند Forecast در runtime تولید/مصرف می‌شود و ذخیرهٔ انتخابی خروجی فقط از مسیر UI و خارج از DB برنامه است. هیچ فرمول یا رفتار مالی جدیدی اختراع نشود.
- [x] **054 · S7-T026 — حذف write path تولیدی Forecast persistence — DONE:** بسته‌شدن بر اساس closure evidence ثبت‌شده در F2-A؛ مسیر ذخیرهٔ تولیدی/API یا wiring آن پیدا نشد، خروجی و مصرف runtime حفظ‌اند، تست‌های اجراشدهٔ کاربر در F2-A ثبت شده‌اند، و نبود caller تولیدی Stage 5 صریحاً به‌عنوان محدودیت مستقل نگه داشته شده است. مدل‌ها و schema تاریخی خارج از Task 054 و در Task 055 باقی می‌مانند.
- [x] **055 · S7-T027 — DONE:** Migration 18 در clean lineage و Migration 19 در legacy-v9 lineage، حذف نهایی دو جدول خروجی منسوخ را انجام می‌دهند. وابستگی FK/view/trigger پیش از حذف بررسی و در صورت وابستگی، خطا و rollback اعمال می‌شود؛ migrationهای تاریخی بازنویسی نشده‌اند. آزمون‌های clean و legacy-v9، اجرای تکراری، نبود جدول هدف، حفظ دادهٔ نامرتبط و fail-closed dependency اضافه شده‌اند. نتیجهٔ اعلام‌شدهٔ مالک: **43 passed in 11.20s**؛ migration روی دیتابیس عملیاتی اجرا نشده است. جزئیات در F2-A و گزارش `reply.md` ثبت شده است.
- [x] **056 · S7-T028 — بازطراحی تست‌ها برای اثبات عدم persistence خروجی — DONE:** criteria و closure evidence در انتهای Packet ثبت شده‌اند؛ آزمون‌های Stage 5/6، migration و حفظ provenance تکمیل‌اند. نتیجهٔ آزمون فقط گزارش مالک است.
- [x] **057 · S7-T029 — ممیزی حفظ جریان runtime و مصرف‌کنندگان Forecast — CLOSED:** معیارهای ممیزی در F2-A و Closure Evidence این Task ثبت شده‌اند. نتیجهٔ ممیزی، نبود وابستگی persistence در مصرف‌کنندگان بررسی‌شده و اثبات‌نشدن caller تولیدی Stage 5 است؛ این محدودیت، مانع بسته‌شدن خود Task ممیزی نیست و همچنان در کارهای E2E/entrypoint پیگیری می‌شود.


### F3. شرح Taskهای قرارداد، یکپارچگی و بستن Stage

**029 · S7-T007 — D9/PIT و پارامترهای تاریخ‌دار**
- **تصمیم‌های معماری ثبت‌شده (2026-10-31):** registry پارامتر V1 درون‌کدی و version-controlled است (نه DB-backed analytical registry)؛ نسخه‌ها فقط با effective_from مبتنی بر شواهد در انتخاب تاریخی شرکت می‌کنند؛ invent/backdate ممنوع؛ Genesis undated برای انتخاب تاریخی ممنوع؛ missing historical fail-closed؛ backtest فقط با vintage و PIT evidence واقعی؛ همهٔ پارامترهای اثرگذار به model version immutable؛ مقادیر عددی Genesis تصویب‌نشده‌اند.
- قرارداد provenance حداقلی برای هر مشاهدهٔ historical Forward P/E: هویت شرکت، تاریخ جلالی مشاهده، هویت دورهٔ مالی، ارجاع منابع مالی/بازار، هویت source/version/revision در صورت وجود، timestamp انتشار/دسترسی‌پذیری در صورت نیاز، رابطهٔ قابل ردیابی بین EPS و قیمت بازار. Caller provenance را تأمین می‌کند؛ Stage 7 اعتبارسنجی می‌کند و در نبود fail-closed.
- **وضعیت:** PARTIAL — سیاست معماری حل‌شده؛ vintages تاریخی و شواهد provenance runtime هنوز موجود نیست.
- **ممنوع:** ساختن تاریخ، مقدار پارامتر یا provenance.

**030 · S7-T008 — قراردادهای هشدار و ورودی**
- D1–D5 deferred/inactive در V1؛ D6 محدود به Driverهای موجود EPS و TARGET_PE (حفظ‌شده)؛ Driverها و فرمول‌های sector-specific (از جمله Bank/Holding) در V1 deferred هستند، چون تعاریف مالی معتبر و شواهد پشتیبان موجود نیست؛ D6 به‌طور کامل حل‌نشده است؛ D7 نیازمند temporal provenance واقعی؛ D8 واژگان alert فعلی engine canonical است.
- OA1.5 و OA1.6 رفتارهای فعال‌اند و در S7-T015 / S7-T016 پیاده می‌شوند.
- قیمت بازار مفقود fail-closed؛ قیمت قدیمی‌تر با تاریخ جلالی واقعی گزارش می‌شود.
- **وضعیت:** PARTIAL (2026-10-31؛ اصلاح از DONE) — تصمیم‌های قرارداد مستند شده‌اند، اما D6 (Driverها/فرمول‌های sector-specific) deferred و حل‌نشده است.
- **ممنوع:** اختراع فرمول، آستانه، نام/معنای هشدار یا نگاشت صنعت.

**031 · S7-T009 — مسیر یکپارچهٔ واقعی و معماری Stage 9**
- **Audit 2026-10-31:** هیچ entrypoint تولیدی end-to-end در سورس‌های بررسی‌شده یافت نشد. سرویس‌های Stage 5/7/8/9 مرز کتابخانه‌ای‌اند؛ Session و نتایج Stage 3/5/8 از caller تأمین می‌شوند. تنها callers اثبات‌شده در تست‌ها هستند. هیچ persistence خروجی Stage 9 وجود ندارد.
- شکاف‌های ثبت‌شده: نبود orchestrator/entrypoint تولیدی؛ تعریف‌نشده بودن Session ownership در production؛ نیاز به caller واقعی قبل از E2E.
- **وضعیت:** DONE به‌عنوان audit کامل (مسیر تولیدی هنوز وجود ندارد).
- **ممنوع:** ساخت orchestrator مصنوعی، اتصال ظاهری یا مدل persistence حدسی.

**032 · S7-T010 — تست یکپارچهٔ واقعی بین مراحل**
- وابسته به S7-T009 و تغییرات اجرایی تأییدشده است.
- **پذیرش:** اگر مسیر واقعی وجود دارد، تست E2E باید از همان مسیر و قراردادهای واقعی استفاده کند و از unit/mock و service integration جدا باشد. اگر پیش‌نیاز وجود ندارد، BLOCKED و شواهد لازم ثبت شوند.
- تست را ایجنت اجرا نمی‌کند؛ فقط فرمان دقیق برای اجرای کاربر ارائه می‌شود.

**033 · S7-T011 — بازنگری نهایی src/valuation/engine.py**
- این Task آخرین کار فنی Stage 7 است و به S7-T007 تا S7-T010 و S7-T013 تا S7-T018 وابسته است.
- مسئولیت‌ها، مصرف پارامترها، PIT، اعتبارسنجی ورودی، قرارداد خروجی، مدیریت خطا و قابلیت آزمون بازنگری شوند.
- **پذیرش:** سیاست‌های OA1 در engine منعکس شده باشند؛ فقط اصلاح مبتنی بر شواهد انجام شود و فرمول‌های مصوب حفظ شوند.
- تا رفع یا تعیین تکلیف وابستگی‌ها، BLOCKED بماند؛ بازطراحی زودهنگام engine مجاز نیست.

**034 · S7-T012 — تأیید نهایی معیارهای پایان Stage 7**
- تمام معیارهای خروج بخش E همین Master Packet، از جمله OA1، باید با PASS، دلیل BLOCKED یا کار OPEN و شواهد متناظر ثبت شوند.
- خروجی واقعی تست‌های اجراشده توسط کاربر لحاظ شود؛ تست اجرا‌نشده موفق محسوب نشود.
- Stage 7 فقط با شواهد کافی و تعیین تکلیف موانع حیاتی بسته شود.

### F4. قالب اجباری گزارش اجرای هر Prompt

هر گزارش باید حداقل این موارد را پوشش دهد:
- **Prompt ID / Task IDs:** شمارهٔ ترتیبی و شناسهٔ ثابت هر Task، عیناً مطابق Master Packet.
- **نوع کار:** AUDIT / DOCS / CODE / TEST.
- **فایل‌های بررسی‌شده.**
- **فایل‌های تغییرکرده و دلیل هر تغییر.**
- **معیارهای پذیرش و شواهد قابل بررسی.**
- **نتایج واقعی تست:** فقط خروجی‌ای که کاربر اجرا و ارائه کرده است؛ در غیر این صورت صریحاً «اجرا نشده توسط ایجنت/کاربر» ثبت شود.
- **تغییر وضعیت Taskها:** برای تک‌تک شناسه‌ها وضعیت قبل، وضعیت بعد و دلیل تغییر.
- **موانع و تصمیم/مدرک موردنیاز.**
- **کارهای خارج از محدوده که انجام نشدند.**

### F5. کنترل پیش از ساخت Prompt و جلوگیری از دوباره‌کاری

- پیش از هر Prompt، WORKFLOW_RULES.md و همین Master Packet بررسی شوند؛ فایل‌های فنی لازم برای همان Task نیز باید صریحاً در فهرست فایل‌های Agent بیایند. temp_report2.md فقط در صورت نیاز به سابقهٔ تاریخی و بدون اتکا برای تعیین وضعیت قابل مراجعه است.
- شواهد قبلی برای جلوگیری از اجرای دوبارهٔ کار تکمیل‌شده بررسی شوند؛ Task فقط با شاهد جدید، تغییر سورس یا رگرسیون مشخص بازگشایی شود.
- هر Prompt باید به یک یا چند Task فعال همین Master Packet متصل باشد. اگر Task تازه‌ای لازم شد، ابتدا همین Master Packet با دلیل، وابستگی و معیار پذیرش به‌روز شود و سپس Prompt نوشته شود.
- مستندسازی تصمیم مالک از پیاده‌سازی جداست؛ به‌روزرسانی docs هیچ Task اجرایی را DONE نمی‌کند.
- شناسهٔ Taskهای بسته‌شده، حذف‌شده یا CANCELLED دوباره استفاده نشود؛ شمارهٔ ترتیبی نیز بازیافت نشود.
- تست‌ها را کاربر اجرا می‌کند؛ ایجنت فقط تغییرات مجاز و فرمان دقیق تست را تحویل می‌دهد.

## F6. تکمیل قواعد نقشهٔ اجرایی

- EPS ورودی Stage 5 در Stage 7 دوباره محاسبه نشود.
- تست‌ها برای سبزشدن ظاهری تضعیف یا حذف نشوند.
- ایجنت تست، برنامه، فرمان دیتابیس یا فرمان Git اجرا نکند؛ فقط تغییرات مجاز و فرمان دقیق پیشنهادی را تحویل دهد. اجرای تست بر عهدهٔ کاربر است.
- تست واحد، mock یا service integration به‌تنهایی اثبات مسیر واقعی end-to-end نیست؛ دادهٔ مصنوعی یا orchestrator ساختگی برای اثبات اتصال واقعی ایجاد نشود.
- سرویس‌های valuation و decision وجود دارند، اما entrypoint تولیدی و زنجیرهٔ کامل Stage 3/5/7/8/9 اثبات نشده است.
- سازوکار انتخاب پارامترهای نسخه‌بندی‌شده و fail-closed در نبود نسخهٔ لازم در کد موجود است و سیاست معماری D9 (کد-registry، no invent/backdate، no undated-genesis-as-history، fail-closed) مستند شد؛ اما vintages تاریخی مصوب و تصویب عددی Genesis (R5) همچنان حل‌نشده‌اند (تصمیم معماری R8 ثبت شده، اما مقادیر عددی را تأیید نمی‌کند) و مانع تکمیل S7-T007 باقی می‌مانند.
- cutoff در Forecast به‌تنهایی PIT کامل را ثابت نمی‌کند؛ publication/availability بازار و provenance زمانی historical Forward P/E برای ادعای full PIT لازم‌اند.
- D1 تا D5 تا تصویب تعریف مالی و آستانه‌ها deferred هستند. D6 در وضعیت مستندشده فقط EPS و TARGET_PE را پوشش می‌دهد؛ نگاشت صنعت یا فرمول جدید بدون قرارداد مصوب اضافه نشود. D7/D8 بدون بررسی شواهد اصلی دوباره تفسیر یا فعال نشوند.
- نتایج تست فقط همان فرمان و خروجی کاربر را اثبات می‌کنند، نه کل مجموعه یا E2E.

## F7. ترتیب اجرایی مرجع

1. **006 · S7-DOC-006**؛ تکمیل اصلاحات مستنداتی باز، بدون DONE کردن Task پیاده‌سازی.
2. **053 · S7-T025 — DONE**؛ OA1.7 در `07_Stage7_Valuation.md` با قرارداد فعال Stage 5 تطبیق داده شد؛ تعارض اجرایی Forecast persistence در Taskهای 054–057 پیگیری می‌شد.
3. **054 · S7-T026 — DONE**؛ closure evidence در انتهای این بسته ثبت شده است. **056 · S7-T028 DONE**؛ **055 · S7-T027** با Migrationهای 18/19 DONE است و **057 · S7-T029 DONE** است. داده‌های ورودی نباید حذف شوند.
4. **022 تا 027 · S7-T013 تا S7-T018**؛ اجرای بستهٔ OA1 با رعایت وابستگی‌ها. بخش مستقل T013 قابل اقدام است؛ PIT کامل تا رفع مانع T007 ادعا نشود.
5. **029 تا 032 · S7-T007 تا S7-T010**؛ تعیین تکلیف قراردادها و مسیر واقعی؛ موارد فاقد تصمیم/منبع/مسیر معتبر BLOCKED می‌مانند.
6. **033 · S7-T011**؛ آخرین کار فنی، فقط پس از تکمیل یا تعیین تکلیف وابستگی‌ها.
7. **058 تا 059 · Supplementary Audit — DONE:** ممیزی timestamp با حفظ naive UTC و dependency اجباری `openpyxl` تکمیل شد؛ **060 · S7-AUD-011** به‌دلیل بازنشستگی رسمی PDF، CANCELLED است. **061 · S7-RECONCILE-001 — DONE:** تطبیق شواهد و Packet در Closure Evidence انتهای سند ثبت شده است.
8. **034 · S7-T012** و **040 تا 047 · S7-EXIT-001 تا S7-EXIT-008**؛ ممیزی نهایی همهٔ معیارها با شواهد و خروجی واقعی تست کاربر.

این ترتیب، مجوز اجرای Taskهای BLOCKED یا نادیده‌گرفتن پیش‌نیازها نیست.


---

## Closure evidence — Task 053 · S7-T025 — 2026-12-09

- **وضعیت نهایی:** DONE؛ تنها عملیات باز 053-10 با شواهد فعلی بسته شد.
- **Stage 7:** در `07_Stage7_Valuation.md`، OA1.7 می‌گوید قرارداد فعال Stage 5 با منع persistence هم‌راستا است و former Forecast-version history طراحی تاریخی/superseded است.
- **Stage 5:** در `05_Stage5_Forecast_Engine.md`، بخش 24 نسخه‌بندی ذخیره‌شده را HISTORICAL / SUPERSEDED معرفی می‌کند؛ Forecast runtime تولید و مصرف می‌شود و جداول DB برنامه فقط ورودی‌ها و داده‌های منبع را نگه می‌دارند. بخش 28 صریحاً Runtime Output Contract است، نه رکورد دیتابیس؛ بخش 29 نیز provenance خروجی را runtime می‌داند.
- **تفکیک حیاتی:** در زمان ثبت این Closure، remediation اجرایی مدل‌ها، جداول، repositoryها و write pathهای Forecast در **054–057 · S7-T026 تا S7-T029** باز بود. Task 054 بعداً با شواهد کد و تست ثبت‌شده بسته شد؛ حذف schema، بازطراحی تست‌ها و audit runtime مصرف‌کنندگان همچنان در **055–057 · S7-T027 تا S7-T029** پیگیری می‌شوند.
- **محدوده:** فقط بازخوانی و ثبت وضعیت مستنداتی انجام شد؛ هیچ کد، مدل، migration، تست یا دیتابیس تغییر نکرد و هیچ تستی اجرا نشد.


---

## Closure Evidence — Task 054 · S7-T026 — 2026-12-09

- **تصمیم:** DONE؛ چهار معیار پذیرش Task 054 با بررسی مستقیم کد و نتایج تستی که کاربر اجرا و در `reply.md` ثبت کرده تأیید شدند. تست جدیدی اجرا نشد.
- **نبود write path تولیدی:** جست‌وجوی کد در کل `src` برای `ForecastRecordRepository`, `ForecastVersion`, `ForecastInputRefModel`, `CompanyForecastResult`, `ForecastRecord`, `generate_forecast`, `forecast_versions`, `forecast_input_refs`, `save_forecast` و `persist_forecast` به‌علاوهٔ جست‌وجوی patternهای save/persist/insert مربوط به Forecast هیچ repository، API/helper ذخیره، factory/DI wiring یا production call site ذخیره‌کننده‌ای نیافت. `src/forecast/__init__.py` API عمومی را به schema نتیجه، engine، driver و `generate_forecast` محدود می‌کند. `src/forecast/service.py:316` ورودی‌ها را می‌خواند و در `:461` engine را اجرا می‌کند؛ تابع نتیجه را برمی‌گرداند و هیچ Session write، repository یا commit ندارد.
- **API و defaultها:** `CompanyForecastResult` و `ForecastRecord` در `src/forecast/schema.py:34,194` dataclass هستند. `to_record()` در `:53` و `records()` در `:97` فقط snapshotهای in-memory می‌سازند؛ پارامتر legacy `forecast_id` نادیده گرفته می‌شود و ForecastRecord شناسهٔ دیتابیس/version ندارد. هیچ save option یا persistence configuration در API عمومی یا تابع تولیدی وجود ندارد. مدل‌های legacy در مسیر production مصرف یا wire نشده‌اند؛ جست‌وجو فقط تعریف‌های `src/models/forecast.py` و import/create/drop تاریخی در `src/migrations/runner.py` را یافت.
- **حفظ خروجی و مصرف‌کنندگان:** `src/evaluation/pipeline.py:134` رکوردهای runtime را به‌صورت read-only ورودی می‌گیرد؛ `src/evaluation/observation.py:114,287` از ForecastRecord برای مشاهده/evaluation استفاده می‌کند. `src/valuation/service.py:18` CompanyForecastResult را می‌گیرد و به engine می‌دهد؛ `src/decision/service.py:26,60` همان نتیجه را به valuation و سپس تصمیم Stage 9 می‌رساند. این قراردادها Forecast ID یا lookup از جدول خروجی نمی‌خواهند. caller تولیدی `generate_forecast` در سورس پیدا نشد؛ بنابراین انتقال end-to-end از Stage 5 در یک application caller واقعی اثبات نشده و مسیر مصنوعی ساخته نشده است.
- **مدل/migration تاریخی:** `ForecastVersion` و `ForecastInputRefModel` در `src/models/forecast.py` روی `LegacyForecastBase` جدا از metadata فعال تعریف شده‌اند. `src/migrations/runner.py` Migration 7 را برای بازسازی تاریخی جدول‌ها و Migration 8 را برای حذفشان نگه می‌دارد. این آثار تاریخی خارج از Task 054 و در Task 055 باقی می‌مانند؛ هیچ جدول یا دادهٔ ورودی/source provenance تغییر نکرد.
- **تست‌های کاربر:** `python -m pytest src/tests/test_stage5_forecast.py src/tests/test_stage6_production_pipeline.py` — **349 passed in 2.78s**؛ `python -m pytest src/tests/test_stage789_service_interface.py` — **4 passed in 1.40s**. این نتایج اجرای کاربر هستند، نه اجرای این Task.
- **وضعیت مستقل:** Taskهای **055 · S7-T027**، **056 · S7-T028** و **057 · S7-T029** DONE هستند. closure مربوط به Task 054 فقط نبود write path تولیدی را پوشش می‌داد؛ محدودیت نبود caller واقعی Stage 5 همچنان جداگانه ثبت است.


---

## بازبینی سخت‌گیرانهٔ وضعیت همهٔ Taskهای [x] — 2026-10-31

قاعدهٔ وضعیت‌ها از این تاریخ:
- **[x] DONE:** دامنهٔ خود Task کاملاً تمام شده و هیچ اقدام یا شرط باز در همان Task باقی نمانده است.
- **[~] PARTIAL:** کار شروع یا تا حدی انجام شده، اما در دامنهٔ همان Task هنوز چیزی باقی است.
- **[ ] OPEN:** هنوز انجام نشده است.
- **[!] BLOCKED:** پیش‌نیاز یا تصمیم لازم مانع اجراست.

تمام Taskهایی که پیش از این بازبینی [x] داشتند، یک‌به‌یک بر اساس دامنه و خروجی مورد انتظار خود بررسی شدند:

| Taskها | نتیجهٔ بازبینی | دلیل |
|---|---|---|
| 001 و 003 تا 006 · S7-DOC-001 و S7-DOC-003 تا S7-DOC-006 | [x] حفظ شد | سیاست OA1 و اصلاحات Industry در سند فعلی قابل مشاهده‌اند؛ تفکیک PIT و Ready claims نیز در سند Stage 7 فعلی وجود دارد؛ تعارض persistence ثبت شده است. |\n| 002 · S7-DOC-002 | [x] DONE | بازبینی مجدد نسخه‌های تاریخی هر دو فایل و تطبیق محتوای آن‌ها با Master Packet انجام شد؛ `WORKFLOW_RULES.md` نیز Master Packet را تنها مرجع وضعیت و برنامه معرفی می‌کند. شواهد دقیق در یادداشت «002 Closure Evidence» انتهای فایل ثبت شده است. |
| 007 تا 016 · S7-AUD-001 تا S7-AUD-010 | [x] حفظ شد | خروجی مورد انتظار این Taskها ممیزی و ثبت یافته‌ها بوده است. اثبات‌نشدن E2E، PIT یا وجود تعارض، یافتهٔ ممیزی است نه کار ناقص ممیزی؛ اصلاح/تصمیم‌های بعدی در Taskهای مستقل باز یا BLOCKED ثبت شده‌اند. |
| 017 · S7-TEST-001 | [x] حفظ شد | فرمان متمرکز توسط کاربر اجرا شده و نتیجهٔ 857 passed ثبت شده است؛ دامنهٔ این Task اجرای همان مجموعه بوده است. |
| 018 · S7-TEST-002 | [x] حفظ شد | اجرای مجموعهٔ کامل ثبت شده است: 1898 passed و 2 skipped. علت Skipها در زمان اجرای این مجموعه هنوز بررسی نشده بود؛ پیگیری مستقل بعداً در **019 · S7-TEST-003** انجام و بسته شد، که مانع بسته‌شدن Task اجرای تست نیست. |
| 028 · S7-T019 | [x] حفظ شد | ممیزی report-only و شناسایی مسیرهای persistence تکمیل شده؛ حذف write path، schema و بازطراحی تست‌ها در Taskهای مستقل 054 تا 057 قرار دارند. |
| 053 · S7-T025 | [x] DONE حفظ شد؛ یادداشت تاریخی قبلی superseded است | این ردیف وضعیت میانی بازبینی اولیه را نگه می‌دارد. بازخوانی جاری `07_Stage7_Valuation.md` بخش OA1.7 و Stage 5 هم‌راستایی اسناد را تأیید می‌کند؛ 053-10 در closure evidence بسته شده است. remediationهای اجرایی 054–057 جداگانه DONE هستند؛ caller واقعی/E2E محدودیت مستقل است. |

**نتیجهٔ بازبینی مجدد اولیه:** در آن مرحله، Taskهای **002** و **053** از [x] به [~] تنزل یافتند. علت اولیهٔ 002، نامشخص‌بودن انتقال/بازنشستگی دو سند قدیمی بود؛ این موضوع بعداً با بازیابی و تطبیق نسخه‌های تاریخی، تأیید تجمیع محتوا در Master Packet و به‌روزرسانی `WORKFLOW_RULES.md` حل شد. بنابراین **002 اکنون [x] DONE است**؛ شواهد تکمیلی در بخش «002 Closure Evidence» ثبت شده‌اند. برای 053 نیز 053-10 بعداً با تطبیق OA1.7 دو سند بسته شد و وضعیت رسمی **053 اکنون [x] DONE است**؛ ثبت اولیهٔ PARTIAL در ردیف تاریخی جدول بالا superseded شده است. Taskهای 001 و 003 تا 018 و 028 در محدودهٔ مستقل خود با شواهد ثبت‌شده تطبیق داده شدند. این تأیید به معنی بسته‌شدن کارهای بعدی یا اثبات PIT/E2E نیست. از این پس هر Task که حتی یک اقدام یا شرط باز در دامنهٔ خودش داشته باشد باید [~] بگیرد، نه [x].


**Closure record for Task 053 · S7-T025 (053-10):** این بخش، متن اقدام تاریخی را برای جلوگیری از برداشت نادرست به‌عنوان کار جاری supersede می‌کند. OA1.7 در `07_Stage7_Valuation.md` با قرارداد فعال Stage 5 در `05_Stage5_Forecast_Engine.md` هم‌راستاست؛ 053-10 و Task 053 DONE هستند. وضعیت remediationهای اجرایی را Taskهای مستقل 054–057 تعیین می‌کنند و Master آن‌ها را جداگانه DONE ثبت کرده است. نبود caller تولیدی Stage 5 و E2E همچنان محدودیت جداگانه است.


## 002 Closure Evidence — S7-DOC-002

**Final status: [x] DONE**

A strict re-verification was completed after the repository's workflow rules were updated.

### Historical source evidence

- Deletion commit: `869eb741db31a6e47719554d2075d01720289345` (message: `removed files`; parent: `9cfca6dc11d8f0112da8936a4199c6ebe54f1795`).
- Historical `stepsForStage7.md`: blob `28e119ef53cd904a98b7faedf83ac7777255307a`.
- Historical `tasksToDo.md`: blob `fd5fc24df399b10551a23aa189d3cad40f49b99d`.

### Consolidation verification

- The historical `tasksToDo.md` explicitly defined the relationship between the roadmap and Task Register, task status semantics, active task packages, dependencies, acceptance criteria and prompt reporting. The current Master Packet consolidates these responsibilities; section F explicitly identifies itself as merged from `tasksToDo.md`, while sections A/B/C hold the active register and status dashboard and sections D/E hold governing rules and exit criteria.
- The historical `stepsForStage7.md` contained the Stage 7 OPEN declaration, non-negotiable rules, AMENDMENT-OA1 policies, findings, remaining execution packages and exit criteria. These subjects are represented in the current Master Packet's rules, findings/task register, Rule Register and exit criteria. No historical OPEN implementation work was treated as completed merely by documentation consolidation.
- Current `WORKFLOW_RULES.md` identifies `STAGE7_MASTER_WORKING_PACKET.md` as the sole authoritative Stage 7 task/status reference. The concise `temp_report2.md` is historical and non-authoritative; the temporary conversation-report workflow has been retired.
- The retired historical files remain recoverable at the parent commit identified above. They were not recreated.

### Closure decision

The acceptance condition for Task 002 is satisfied: both historical documents' active planning/register content is consolidated into the Master Packet, and the current workflow rules establish the replacement documents. The absence of the old paths on the current branch is intentional retirement, not missing work.

This closure applies only to **002 · S7-DOC-002**. It does not close any implementation, PIT, E2E, Forecast-persistence remediation, or Stage 7 exit task.


---

## Closure Evidence — Task 057 · S7-T029 — 2026-12-09

- **Status: [x] DONE**؛ دامنهٔ ممیزی runtime consumer در گزارش Prompt `S7-AUDIT-057` در `reply.md` تکمیل و به Master Packet منتقل شد.
- **Stage 5:** `generate_forecast` ورودی‌های منبع را از Session می‌خواند، ForecastEngine را اجرا می‌کند و `CompanyForecastResult` را در حافظه برمی‌گرداند؛ write/commit خروجی Forecast در مسیر بررسی‌شده مشاهده نشد.
- **Runtime contract:** `CompanyForecastResult.to_record()` و `records()`، `ForecastRecord`های in-memory می‌سازند. شناسه‌های legacy ورودی فقط برای سازگاری پذیرفته و نادیده گرفته می‌شوند؛ ForecastRecord شناسهٔ DB ندارد.
- **Stage 6:** `run_evaluation_pipeline` رکوردهای Forecast و Actualهای caller-supplied را read-only می‌گیرد؛ observation/evaluation همان هویت و provenance runtime را حمل می‌کند.
- **Stage 7/9:** سرویس Valuation، `CompanyForecastResult` را مستقیم می‌گیرد؛ Decision wrapper همان نتیجه را به Valuation و سپس DecisionEngine تحویل می‌دهد. مصرف‌کنندگان بررسی‌شده به Forecast persistence یا lookup جدول خروجی وابسته نیستند.
- **تفکیک تست‌ها:** تست‌های Stage 5/6/7→9 ورودی runtime را در test setup می‌سازند؛ این‌ها اثبات caller تولیدی نیستند.
- **محدودیت ثبت‌شده:** caller واقعی برنامه‌ای که `generate_forecast` را اجرا و خروجی را به مصرف‌کنندگان پایین‌دست منتقل کند، در محدودهٔ بررسی‌شده یافت/اثبات نشد. بنابراین E2E همچنان اثبات‌نشده است و به Taskهای مستقل مسیر واقعی/E2E مربوط می‌ماند.
- **تغییر کد/تست:** هیچ‌کدام؛ تستی اجرا نشد. این Task فقط ممیزی بود و با ثبت محدودیت‌ها در همین Task بسته می‌شود.
- **Taskهای مرتبط:** 055 · S7-T027، 056 · S7-T028 و این Task 057 · S7-T029 اکنون DONE هستند؛ محدودیت caller واقعی و E2E مستقل باقی می‌ماند.


---

## Closure Evidence — Task 056 · S7-T028 — 2026-12-10

- **وضعیت نهایی: [x] DONE.** بررسی مستقیم تست‌ها نشان داد معیارهای Task پوشش دارند؛ نتیجهٔ `397 passed in 13.59s` گزارش مالک است و توسط این ایجنت اجرا نشده است.
- **فایل‌های بررسی‌شده:** `src/tests/test_stage5_forecast.py`، `src/tests/test_stage6_production_pipeline.py`، `src/tests/test_stage1_database_integrity.py`، `src/tests/test_migration_12_constraints.py`؛ برای تطبیق گزارش نیز `reply.md` بررسی شد. runtime و migration فقط به‌اندازهٔ توضیح قراردادهای آزموده‌شده مرور شدند.
- **Runtime و تبدیل:** تست‌های Stage 5، `CompanyForecastResult`، تبدیل به سه رکورد runtime BEAR/BASE/BULL، تطبیق مقدارهای BASE با chain و نبود شناسهٔ persistence را می‌سنجند. تست مسیر production، تولید runtime Forecast از داده‌های Stage 1 را بررسی می‌کند.
- **عدم persistence و schema نهایی:** تست مسیر واقعی تولید SQL write را رد می‌کند. تست clean lineage پس از migration نهایی و تست legacy-v9 lineage پس از migration نهایی نبود `forecast_versions` و `forecast_input_refs` را بررسی می‌کنند.
- **حفظ داده و provenance:** تست‌های clean v17→18 و legacy-v9 v18→19 sentinelهای raw و normalized را پس از حذف جدول‌های خروجی دوباره می‌خوانند. تست‌های Stage 5/6، PIT cutoff، قرنطینهٔ ورودی آینده، provenance و مصرف runtime پایین‌دستی را نگه می‌دارند.
- **Task 055:** `src/tests/test_migration_12_constraints.py` بررسی شد؛ تست‌های Migration 12 برای constraintها، fail-closed، idempotence و حفظ داده/ساختار حذف نشده یا تضعیف نشده‌اند.
- **محدودیت:** caller تولیدی واقعی که Stage 5 را به مراحل بعد متصل کند همچنان اثبات نشده است؛ تست سرویس Stage 7→9 به‌تنهایی E2E برنامه را ثابت نمی‌کند و این Task آن را ادعا نمی‌کند.
- **نتیجهٔ مالک:** `397 passed in 13.59s`، گزارش‌شده در `reply.md`. فرمان پیشنهادی مالک برای اجرای مجدد: `pytest src/tests/test_stage5_forecast.py src/tests/test_stage6_production_pipeline.py src/tests/test_stage789_service_interface.py src/tests/test_stage1_database_integrity.py src/tests/test_migration_12_constraints.py`.

## Reconciliation Evidence — Task 061 · S7-RECONCILE-001 — 2026-12-10

- **وضعیت نهایی: [x] DONE.** شواهد Taskهای 056، 058 و 059 با تست‌ها و ثبت‌های Packet تطبیق داده شدند؛ وضعیت‌های تکراری و داشبورد به‌روز شدند. این کار صرفاً مستندسازی و بازبینی بود؛ هیچ تستی اجرا نشد.
- **Task 058:** فایل‌های بررسی‌شده: `src/tests/test_stage1_rules.py`، `src/tests/test_stage2_kpis.py` و `src/tests/test_stage4_trend.py`. ساعت ثابت ingestion و naive-UTC بودن timestamp، پوشش هر ۲۱ خروجی KPI با ساعت ثابت، و timestamp ثابت به‌همراه مقادیر سه افق Trend در تست‌ها دیده می‌شود. گزارش مالک: `134 passed in 1.30s`؛ نه اجرای ایجنت. اختلاف شناسهٔ Prompt (`058 · S7-T030`) با Task ثبت‌شده و گزارش مالک (`058 · S7-REMED-001`) حفظ شد؛ شناسهٔ پایدار Packet تغییر نکرد.
- **Task 059:** فایل‌های بررسی‌شده: `src/tests/test_ingestion_fx.py`، `requirements.txt`، `.github/workflows/tests.yml` و گزارش `reply.md`. نبود خود `openpyxl` با خطای صریح و راهنمای نصب گزارش می‌شود؛ `ModuleNotFoundError` برای dependency دیگر بازپرتاب می‌شود؛ مسیر واقعی XLSX و assertionهایش حفظ‌اند؛ CI requirements را نصب می‌کند. گزارش مالک: `8 passed in 5.49s`؛ نه اجرای ایجنت.
- **Task 056:** شواهد تفصیلی در Closure Evidence پیشین همین سند آمده است. گزارش‌های `reply.md` وضعیت پیشنهادی DONE و نتیجهٔ مالک را می‌دهند و با پوشش فعلی تست‌های بررسی‌شده ناسازگاری فنی پیدا نشد؛ E2E واقعی همچنان محدودیت صریح است.
- **تعارض شمارهٔ Task:** Prompt این کار را `060 · S7-RECONCILE-001` معرفی می‌کند، اما `060 · S7-AUD-011` از قبل در Packet ثبت و به‌سبب بازنشستگی PDF، CANCELLED است. طبق قاعدهٔ منع استفادهٔ مجدد، کار تطبیق با شمارهٔ آزاد بعدی، **061 · S7-RECONCILE-001**، ثبت شد. Task 060 تغییر نکرده و دوباره‌شماری نشده است.
- **داشبورد:** بازهٔ قبلی ۵۲ Task بود؛ با بسته‌شدن 056 و ثبت همین Task جدید، مخرج ۵۳ شد. شمارش جدید ۳۶ DONE، ۳ PARTIAL، ۵ OPEN و ۹ BLOCKED است؛ Taskهای خروج 040–047 همچنان خارج از مخرج‌اند. محاسبه: `(36 + 0.5 × 3) / 53 × 100 = 70.75%`، گرد شده **۷۱٪**. Stage 7 کامل اعلام نشده است.
- **فرمان‌های پیشنهادی مالک، در صورت نیاز به اجرای مجدد:** `python -m pytest src/tests/test_stage1_rules.py src/tests/test_stage2_kpis.py src/tests/test_stage4_trend.py`؛ `python -m pytest src/tests/test_ingestion_fx.py`؛ و فرمان Task 056 در بخش بالا.
- **حدود اجرا:** هیچ pytest، script، migration، application، lint، benchmark، فرمان Git یا دسترسی/تغییری در دیتابیس عملیاتی انجام نشد.


## Owner Verification — Task 030 D7 Runtime Provenance Contract — 2026-12-10

- **نتیجهٔ مالک:** مجموعهٔ متمرکز Valuation و Stage 7→9 با نتیجهٔ **124 passed in 2.04s** اجرا شد. این تأیید پس از اصلاح golden digest مربوط به رفتار immutable Genesis ثبت می‌شود.
- **دامنهٔ تأیید:** regressionهای forecast_input_provenance، اعتبارسنجی referenceهای اعلام‌شده و وضعیت‌های محدودیت coverage در کنار تست‌های Valuation/سرویس Stage 7→9.
- **اثر بر معیارمحور Task 030:** معیار D7 برای قرارداد runtime محدود، machine-readable و بدون ادعای coverage کامل بسته شد؛ پیشرفت از **5/8 (63%)** به **6/8 (75%)** رسید.
- **محدودیت‌های پابرجا:** این نتیجه full PIT، پوشش همهٔ ورودی‌های واقعاً مصرف‌شده، provenance تاریخی Benchmark P/E یا vintages اصیل را اثبات نمی‌کند. این موارد در **029 · S7-T007** و **052 · S7-T024** همچنان PARTIAL/BLOCKED هستند. OA1.5 در **024 · S7-T015** نیز همچنان BLOCKED است؛ D6 sector-specific تا تعاریف مالی معتبر و شواهد deferred می‌ماند.
- **وضعیت رسمی Task 030:** PARTIAL؛ شمارش کل Stage 7 تغییری نمی‌کند و هیچ معیار خروج Stage 7 بسته نشده است.
- **حدود اجرا:** تست را مالک اجرا کرده است؛ این به‌روزرسانی صرفاً شواهد را ثبت می‌کند. هیچ تست، migration یا دیتابیس عملیاتی توسط ایجنت اجرا نشده است.


## OA1.5 Cross-Stage Feasibility Refinement — 2026-12-10

- **Source evidence:** `load_financial_fact_periods` returns PIT-filtered period candidates, ordered oldest to newest, with per-period fact values and provenance. `generate_forecast` passes the complete ordered collection into `_stage1_derived_context`, but current forecast context is built from the latest period; earlier periods are used for prior revenue/opening equity and historical series, not as alternate complete forecast snapshots.
- **Architecture correction:** the earlier suggestion to place the OA1.5 selector at the Stage 5 period-selection boundary was too broad and is superseded by the scope correction above. OA1.5 for historical P/E must select a complete *EPS + market-price observation set* at the Stage 7 historical-P/E calculation boundary; Stage 5's period ordering is not a substitute for that set.
- **No unsafe fallback:** a newer EPS period cannot be paired with an arbitrary older market observation or a price observed before the EPS became available. A selected set must preserve company identity, EPS period, report version/publication evidence, market observation date/source, and analysis cutoff. Missing one member means that candidate is incomplete; no cross-period or cross-company stitching is allowed.
- **Next implementation prerequisite:** Task 023 must establish the approved EPS fact identity, period basis and query contract. Then Task 024 can implement a coherent candidate enumerator/selector and tests for newer-incomplete → earlier-complete fallback, exact missing inputs, and no-complete-set fail-closed behavior. Stage 5 branch completeness is a separate concern and must not be silently substituted for this OA1.5 contract.
- **Status:** Task 024 remains BLOCKED; this audit refinement does not claim OA1.5 implemented and does not change the Stage 7 dashboard or task percentages. No code, tests, migrations, or operational database were changed/run.


### Progress reconciliation — owner test confirmation and OA1.5 source review (2026-12-10)

- **Task 030 · S7-T008:** 6/8 criteria = **75%**. The 124-pass owner run closes the limited D7 runtime contract criterion; D6 sector-specific definitions and OA1.5 remain open. Formal status stays PARTIAL.
- **Task 029 · S7-T007:** 3/8 = **38%**; no new evidence closes its remaining dated-parameter enforcement, authentic vintages, calibration/validation, or benchmark provenance criteria.
- **Task 038 · S7-PLAN-004:** 4/5 = **80%**; final review still depends on the unresolved upstream dependencies.
- **Stage 7 dashboard:** remains **36 DONE / 3 PARTIAL / 5 OPEN / 9 BLOCKED = 53 tasks**, weighted **70.75% ≈ 71%**. The owner run changes one criterion inside an already-PARTIAL task; it does not change a task's formal status or the dashboard numerator. The OA1.5 source review is an implementation-locus refinement, not a completed implementation.
- **Integrity note:** do not count the 124-pass run as full PIT, complete input coverage, or OA1.5 completion. Those remain explicitly unproven.


## OA1.5 Scope Correction — Historical P/E Candidate Boundary — 2026-12-10

The earlier cross-stage note correctly observed that Stage 5 has PIT-filtered period candidates, but it incorrectly suggested that OA1.5's historical-P/E selector might be implemented merely at Stage 5's period-selection boundary. This is corrected: **OA1.5 for Historical P/E selects a coherent EPS + market-price observation set in the Stage 7 historical-P/E path.** Stage 5 period selection is not a substitute and does not produce historical forecast vintages.

The active code boundary currently has three distinct behaviors: (1) Stage 7 `ValuationEngine` accepts a plain numeric `historical_pe_values` sequence and uses its median; (2) the Stage 7 service selects one latest eligible market price for the current analysis date; (3) no query joins approved EPS facts to market observations with the source/publication/availability and cutoff evidence needed to construct historical P/E candidates. The seeded `EPS` metric code alone is not sufficient proof that normalized EPS facts are approved, period-compatible, or temporally pairable.

**Implementation dependency:** Task 023 must define/verify the approved EPS fact mapping and period basis. Task 024 then owns the complete candidate set, latest-complete selector, exact missing-input report, earlier-complete fallback and fail-closed behavior. Do not infer availability from financial period end, and do not pair an EPS observation with a price that predates its availability. No code or tests were changed/run in this scope correction.


## EPS Source Contract Evidence — Tasks 023/024 Dependency — 2026-12-10

A repository-level cross-check confirms that the seeded FinancialMetric(metric_code="EPS") in src/scripts/seed_data.py is **not by itself an approved source mapping** for Historical TTM P/E:

- database/reports/DB_DES_016_PARSIAN_T01_INCOME_STATEMENT_MAPPING_PROOF.md identifies source row A41 as a per-share measure candidate, explicitly says the exact metric definition still requires metric-dictionary confirmation, and states that these source-label paths are candidates rather than approved FinancialMetric codes.
- The same report's §6.3 requires the EPS metric definition and per-share unit handling to be approved independently of the general monetary scaling rule; it explicitly prohibits scaling EPS by one million.
- database/reports/DB_DES_019_SEMANTIC_MAPPING_OWNER_DECISION_BRIEF.md confirms EPS is a non-monetary per-share measure, but this general unit policy does not approve a specific source Header/row-to-EPS metric mapping.
- The legacy NormalizedFinancialFact.mapping_decision_id is nullable in src/models/normalized.py; the presence of a normalized row or the seeded EPS code therefore cannot be treated as proof that its source mapping is approved.

**Decision for Stage 7:** do not implement the Historical TTM EPS query by selecting metric_code='EPS' alone, and do not assume a period basis (annual, TTM, YTD, or standalone) from the metric name. Task **023 · S7-T014** remains BLOCKED until the EPS source definition, approval state and period semantics are evidenced. Task **024 · S7-T015** remains BLOCKED behind that contract; its candidate selector must pair a valid EPS observation with a market-price observation that is temporally compatible and source-traceable. This is a concrete source-contract blocker, not a generic absence of Stage 5 period candidates.

**Independent implementation defect remains visible:** src/valuation/engine.py still accepts plain historical_pe_values floats and uses their median as the active Target P/E basis. This is not compliant with OA1.1–OA1.3. It must be retired or fail-closed as part of the replacement source-backed historical valuation path; it must not be preserved as a silent fallback. No code or tests were changed/run in this evidence pass.

**S2 superseding source status (2026-12-14):** The preceding defect statement is a historical snapshot from 2026-12-10 and is superseded by the S2 reconciliation above: the legacy numeric series no longer feeds authoritative valuation results. The source-backed historical P/E calculation and its EPS/temporal contract remain unavailable; Task 027 remains BLOCKED.


## Proposed EPS Mapping Boundary — Technical Disposition — 2026-12-10

Based on DB_DES_016, source row A41 is the only evidenced candidate in the reviewed Parsian T01 sample for **basic EPS / net profit per share**, with an explicit Rial-per-share label. The safe technical disposition is:

1. Treat A41 only as a **candidate reported basic-EPS observation**, not as an approved generic EPS or TTM EPS metric.
2. Preserve the source value in Rial/share; never apply the million-Rial monetary scaling rule.
3. Do not derive TTM EPS by summing reported quarterly/YTD per-share values. Changes in weighted-average shares and the unresolved YTD-versus-standalone period identity can make that sum incorrect.
4. For Historical TTM P/E, accept either (a) a source-approved, explicitly identified TTM EPS observation, or (b) an independently approved derivation contract based on attributable net profit and the appropriate weighted-average share denominator over the trailing twelve months. Neither contract is currently evidenced.
5. Keep basic/diluted identity, period basis, audit/restatement selection, and publication availability as explicit mapping/selection dimensions; do not collapse them into a generic EPS label.

**Implementation consequence:** no production EPS query or OA1.5 fallback selector should be merged until one of those TTM EPS contracts is approved and test fixtures can represent it without synthetic assumptions. This does not prevent implementing independent structural validation and a fail-closed response for missing/unapproved EPS evidence, but it does prevent a numeric Historical TTM P/E from being produced.

## S7-IMPLEMENT-064 — Task 029/030 implementation disposition — 2026-12-11

- **029 · S7-T007 — PARTIAL, 3/8 (38%) unchanged.** `ParameterRecord` and `ParameterSetVersion` are frozen and `ParameterRegistry` rejects duplicate version keys, but dated versions still have no traceable effective-date evidence or rule that can prove the date was available when effective. No genuine historical vintages or calibration evidence exist. Adding an evidence schema without an owner-approved source contract would manufacture that contract; no criterion is closed.
- **030 · S7-T008 — PARTIAL, 6/8 (75%) unchanged.** The active V1 driver path and existing regression cover only `EPS` and `TARGET_PE`; sector-specific drivers remain undefined. The Stage 7 benchmark disclosure now reports that numeric historical/industry P/E arrays lack verifiable company, period, source-version, observation-date, and publication/availability linkage, and explicitly sets `point_in_time_claim=false`. Regression coverage was extended to all three arrays and to the no-target fail-closed case. **The legacy numeric historical-P/E values are still consumed as the active Target P/E basis when supplied**, so this disclosure neither retires that path nor implements OA1.2/OA1.3/OA1.5 or makes the series source-backed.
- **OA1.5 dependency:** the persisted market-history observation exposes company, Jalali date and source, but no publication/availability timestamp; the Stage 7 path has no approved historical EPS source mapping or period basis. Tasks 023/024 must supply those contracts before a coherent, temporally compatible EPS+price candidate selector and fallback can be implemented. No EPS mapping or historical observation was fabricated.
- **031 · S7-T009 — DONE (audit) retained.** No production entrypoint or caller evidence was introduced.
- **Dashboard:** remains 36 DONE / 3 PARTIAL / 5 OPEN / 9 BLOCKED across 53 tasks (70.75%, rounded 71%); no task-level status or criterion count changed.
- **Verification:** no tests were run in this batch. The earlier owner-reported `124 passed` and `4 passed` results predate the latest test assertion extension and do not verify it. Owner commands are listed in `reply.md`.


## S7-IMPLEMENT-065 — Task 029/030 Closure Engineering & Task 031 Audit — 2026-12-11

### Implementation and evidence

- **030 · S7-T008:** `ValuationEngine.calculate_valuation` now rejects every non-`None` value supplied through the legacy `historical_pe_values` argument before parameter selection or calculation. The error states that the source-backed EPS + market-price observation contract is unavailable. This prevents unproven numeric values from choosing the active Target P/E. An empty sequence or a sequence containing only `None` remains a missing-benchmark case and does not invent a replacement. Industry Forward/TTM arrays remain disclosure-only for target selection; no new benchmark is inferred.
- Regression coverage was added for a plain numeric value, a mixed missing/numeric sequence, a malformed value, and NaN. These tests have been added but were not executed. The old owner-reported 124 + 4 results predate this guard and are not evidence for the new code. Existing calculation tests that pass numeric Historical P/E fixtures must be reviewed and migrated to a supported source-backed contract or isolated arithmetic-only tests before claiming suite compatibility; assertions must not be weakened.
- **Approved semantics and upstream dependency:** OA1.2/OA1.3 disallow treating a precomputed numeric P/E as the historical calculation source. OA1.5 still lacks Task 023's approved EPS identity/period basis and Task 024's temporal EPS+price candidate contract. Market history lacks publication/availability evidence. Therefore no source-backed computation, fallback selector, or PIT claim was added.
- **029 · S7-T007:** inspection confirms frozen parameter records/versions, duplicate-key protection, and fail-closed as-of resolution, but no evidence-bearing effective-date contract, genuine historical parameter vintages, calibration/validation records, or reproducible historical availability. No speculative schema was introduced; 3/8 remains supported and the other five remain open/blocked by missing approved contract or real evidence.
- **031 · S7-T009:** the audit evidence is retained in this Master Packet and its linked source/test evidence. It states that the library handoff is not a production end-to-end entrypoint and records unresolved caller/session lifecycle. The new fail-closed guard introduces no contradiction. DONE is retained for completion of the audit deliverable, not as a claim that production orchestration exists.

### Criterion disposition

| Task | Criterion group | Evidence/change | Disposition |
|---|---|---|---|
| 029 | Registry immutability and unique version identity | Frozen records/versions and duplicate version-key rejection exist | Closed evidence retained |
| 029 | As-of selection with no undated historical substitution | Dated versions selected as-of; absent version fails closed; Genesis is not historical | Closed evidence retained |
| 029 | Effective-date authenticity / anti-backdating evidence | No approved evidence fields or source-verification contract | Open |
| 029 | Immutable model version for every material parameter change | Policy recorded; runtime enforcement not demonstrated | Open |
| 029 | Authentic historical parameter vintages | None available | Open, real evidence required |
| 029 | Calibration and validation provenance | No approved records available | Open, real evidence required |
| 029 | Historical retrieval reproduces values genuinely available at decision time | Availability time and authentic vintage chain absent | Open |
| 029 | Historical benchmark provenance and temporal validation | Legacy numeric Historical P/E is now rejected; replacement candidate contract and real observations remain absent | Open pending OA1.5 and evidence |
| 030 | D1–D5 V1 scope | Deferred/inactive scope documented | Closed evidence retained |
| 030 | D6 supported drivers and sector-specific definitions | EPS/TARGET_PE retained; no approved sector formulas | Partial/open evidence retained |
| 030 | D7 provenance disclosure and non-PIT honesty | Explicit non-PIT/coverage metadata exists; historic benchmark provenance remains unavailable | Closed limited contract retained; no full-PIT claim |
| 030 | D8 alert vocabulary | Existing engine vocabulary is canonical | Closed evidence retained |
| 030 | OA1.6 market-price date behavior | Existing owner-verified behavior and reported test evidence remain historical | Closed evidence retained |
| 030 | Limited runtime provenance contract | Owner-reported 124-pass evidence predates this implementation batch | Closed prior criterion retained, without extending test claim |
| 030 | Reject unsupported legacy Historical P/E consumption | Guard and focused regression coverage are present; owner verified the focused Valuation and Stage 7→9 suites on 2026-12-11 | Verified for the tested boundary; remaining D6 sector-specific definitions and OA1.5 keep the Task PARTIAL |
| 030 | OA1.5 latest-complete EPS+price candidate/fallback | Tasks 023/024 contracts and market availability timestamps absent | Open/blocked |

**Status/dashboard:** Task 029 remains PARTIAL (3/8); Task 030 remains PARTIAL (6/8); Task 031 remains DONE. Dashboard unchanged at 36 DONE / 3 PARTIAL / 5 OPEN / 9 BLOCKED = 53 tasks, weighted 70.75% (about 71%). The owner verification below confirms only the two named focused suites; it does not close D6 sector-specific definitions or OA1.5 and does not establish full PIT.

**Verification boundary for the original S7-IMPLEMENT-065 batch:** No pytest, migration, application, lint, database, or Git command was run by the agent. The subsequent owner-run verification is recorded in the addendum below.

## Historical Owner Verification Addendum — S7-IMPLEMENT-064 — 2026-12-11

After the initial S7-IMPLEMENT-064 handoff and addition of regression assertions, the owner ran the following targeted suites and recorded the results at the end of `reply.md`:

- `python -m pytest src/tests/test_stage7_valuation.py -q` — **124 passed in 1.14s**.
- `python -m pytest src/tests/test_stage789_service_interface.py -q` — **4 passed in 0.75s**.

These owner-run results covered the then-existing assertions for disclosing the lack of PIT proof across all three P/E arrays, the absence of Historical P/E/Target P/E, and Stage 7→9 service-boundary regressions. They predate S7-IMPLEMENT-065 and do not verify its new guard or regression tests. In S7-IMPLEMENT-064, a supplied legacy numeric Historical P/E could still determine the active Target P/E; S7-IMPLEMENT-065 now rejects that input.

**Task status: unchanged.** Task 029 remains PARTIAL (3/8), Task 030 remains PARTIAL (6/8), and Task 031 remains DONE for the architecture audit. These test results do not establish benchmark provenance, Full PIT, a historical EPS contract, or OA1.5. No other task or criterion was closed, and no operational code, migration, or database was changed as part of recording this historical evidence.


## Owner Verification Addendum — S7-IMPLEMENT-065 / S7-TEST-REFACTOR-066 — 2026-12-11

The owner synchronized the latest `master` changes and executed both focused suites:

- `python -m pytest src/tests/test_stage7_valuation.py -q` — **128 passed in 1.31s**.
- `python -m pytest src/tests/test_stage789_service_interface.py -q` — **5 passed in 0.70s**.

### What this verifies

- The Stage 7 valuation regression suite is compatible with the current fail-closed benchmark boundary.
- The Stage 7→9 service-interface suite passes with the current valuation contract.
- The P6 production-boundary regression confirms that unverified numeric Industry Forward/TTM P/E arrays do not create an eligible Target P/E, an Industry TTM median, or a valid peer count. Their observed numeric counts remain audit/provenance information only.
- The test-only Target P/E seam remains confined to downstream arithmetic/behavior tests; it is not evidence that a production benchmark source exists.

### Status and limits

- **030 · S7-T008 remains PARTIAL, 6/8 (75%).** The verified regression boundary does not resolve the two remaining areas: approved D6 sector-specific driver definitions/formulas (if owner-approved evidence is supplied), and OA1.5's complete, temporally compatible EPS+market-price candidate selection/fallback. The latter remains dependent on **023 · S7-T014** (approved EPS identity and period basis), **024 · S7-T015** (candidate enumeration/selection), and **052 · S7-T024** (temporal benchmark provenance/availability evidence).
- **029 · S7-T007 remains PARTIAL, 3/8 (38%)**; no new parameter effective-date evidence, authentic historical vintages, or calibration/validation records were supplied.
- **031 · S7-T009 remains DONE** as completion of the architecture audit only; no production E2E entrypoint is thereby established.
- The Stage 7 dashboard remains **36 DONE / 3 PARTIAL / 5 OPEN / 9 BLOCKED across 53 tasks**, weighted **70.75% ≈ 71%**. The focused test results do not change task status or the dashboard.
- These two targeted suites are not a full-repository test run. They do not establish full PIT, historical benchmark provenance, OA1.5 completion, sector-specific D6 formulas, or production E2E.

**Execution ownership:** Both test commands were run by the owner and their output was supplied on 2026-12-11. No test, migration, application, lint, Git command, or database operation was run by the agent while recording this addendum.


## S7-IMPLEMENT-068 — Parameter Version Identity Runtime Hardening — 2026-12-11

- **Implementation:** `ParameterSetVersion` now rejects blank `model_version` / `version_key` identities and rejects non-`ParameterRecord` entries at construction. `consume_parameter_set` now verifies that the consumed `MODEL_VERSION` record equals the enclosing version's `model_version`. This closes a concrete metadata-integrity gap: a parameter payload can no longer be labelled as one model version while carrying another model version in its consumed records.
- **Regression coverage added:** blank model identity, blank version key, invalid record type, and mismatched embedded/enclosing model version.
- **Scope boundary:** this is runtime identity consistency only. It does not establish effective-date authenticity, anti-backdating evidence, authentic historical vintages, calibration/validation provenance, or historical availability. No effective-date evidence schema or financial policy was invented.
- **Verification:** tests were added but not run by the agent. Owner should run `python -m pytest src/tests/test_stage7_valuation.py -q` after syncing `master`.
- **Formal status:** Task 029 / S7-T007 remains PARTIAL (3/8) pending execution evidence and the remaining independent evidence requirements. No task status, criterion count, or dashboard percentage is changed by this implementation batch.


## S7-IMPLEMENT-068 correction — 2026-12-11

Owner-provided `zErrors.md` exposed four regressions from an overstrict check added in the initial parameter identity hardening: consumed `MODEL_VERSION` was incorrectly required to equal the enclosing `ParameterSetVersion.model_version`. Existing P35/D9 fixtures establish that these fields are intentionally independent. The equality check and its invalid regression test have been removed; the non-empty identity checks and ParameterRecord type validation remain. Error log resolution is recorded in `zErrors.md`. Post-fix test execution is pending owner verification; do not treat the previous 126-pass/4-fail run as post-fix evidence. Formal Task 029 status remains unchanged.


## Owner Verification Addendum — S7-IMPLEMENT-068 correction — 2026-12-11

The owner synchronized the corrected changes and reported executing:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
```

**Owner-reported result: `129 passed in 1.38s`.** This is post-fix verification for the focused Stage 7 valuation test file. It supersedes the earlier pre-fix `126 passed, 4 failed` result as the current verification outcome; the earlier failure output remains historical evidence of the regression and its diagnosis.

The correction removed the invalid equality requirement between the consumed `MODEL_VERSION` parameter record and the enclosing `ParameterSetVersion.model_version`. Non-empty identity validation and `ParameterRecord` type validation remain.

**Verification boundary:** this result covers only `src/tests/test_stage7_valuation.py`. It does not establish a full-repository pass, full PIT, authentic historical parameter vintages, effective-date evidence/anti-backdating, calibration/validation provenance, OA1.5, or production E2E. No additional test suite is claimed.

**Formal disposition unchanged:** Task 029 / S7-T007 remains PARTIAL (3/8, 38%). No criterion, task status, dashboard count, or progress percentage is changed by this test result. This addendum records owner-supplied verification only; no tests were run by the documentation editor.


## Owner Verification Addendum — S7-IMPLEMENT-068 correction — 2026-12-11

The latest owner report in `reply.md` confirms that the correction to S7-IMPLEMENT-068 was synchronized and the owner reran:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
```

**Owner-reported result: 129 passed in 1.38s.**

This verifies the focused Stage 7 valuation test file after removal of the invalid equality constraint between the consumed `MODEL_VERSION` parameter record and the enclosing `ParameterSetVersion.model_version`. The correction retains non-empty `model_version` / `version_key` identity checks and rejects entries that are not `ParameterRecord` instances.

**Formal disposition:** Task 029 · S7-T007 remains PARTIAL (3/8, 38%). The passing focused suite is implementation regression evidence; it does not provide the missing approved effective-date evidence contract, anti-backdating/source-authenticity rules, genuine historical parameter vintages, calibration/validation provenance, or historical availability evidence. No criterion is newly closed.

**Dashboard:** unchanged at 36 DONE / 3 PARTIAL / 5 OPEN / 9 BLOCKED across 53 tasks; weighted progress remains 70.75% (about 71%). The owner result is limited to `src/tests/test_stage7_valuation.py`; no full-repository or E2E pass is claimed. No tests were run by the documentation editor.

## Resolver Failure Review — 2026-12-12

- Owner-provided output in `zErrors.md` reports 22 failed / 109 passed in the focused valuation suite. Failures arise where P35/D9/T4 tests expect successful temporal selection from synthetic `TEST/*` `effective_from` values. The resolver intentionally rejects all dated registry candidates because no approved, traceable effective-date evidence contract is present.
- Two P33 tests in the current working tree now assert fail-closed behavior for synthetic dates; the recorded test output predates those edits. Other affected tests remain inconsistent with the approved fail-closed requirement and need a carefully scoped redesign that preserves independent calculation, snapshot, immutability, and provenance coverage without claiming historical validity.
- A broad test rewrite and a test-only injected resolver were rejected by automatic review because they weakened the end-to-end guarantees and could make the suite pass through a selector that does not validate real evidence. Neither proposal was applied. No production code change is justified absent the missing evidence contract.
- **Task 029 / S7-T007 remains PARTIAL (3/8, 38%).** No criterion, task status, dashboard count, or progress percentage changes. The reported result is owner-supplied and was not rerun in this review. Required owner evidence remains the approved effective-date evidence contract and traceable authentic version evidence; only then can positive historical selection and its boundary tests be implemented.
- Recommended verification after the test redesign: `python -m pytest src/tests/test_stage7_valuation.py -q`. No tests, migrations, Git commands, database operations, or operational code changes were performed in this review.

### Owner rerun after P33 test corrections — 2026-12-12

The latest `zErrors.md` reports **20 failed / 111 passed in 5.47s**, replacing the prior 22/109 owner result. The remaining failures still expect historical selection, precedence, overlap, or boundary outcomes from synthetic dates. No approved effective-date evidence contract has been identified, so the resolver's fail-closed behavior remains required. Task 029 / S7-T007 stays PARTIAL (3/8, 38%); this test output does not close any acceptance criterion. A test redesign must preserve separate calculation/snapshot/immutability coverage while removing unsupported historical-validity claims. No Stage 7 source or test changes were made in response to this latest report; no tests were run by this agent. Database and operational scope remains untouched.

## Owner Verification Addendum — Explicit Parameter Version Selection / P35-T4 — 2026-12-13

### Implementation recorded

The owner-reported P35/T4 implementation adds an explicit parameter-version identity path:

- `ValuationEngine.calculate_valuation` accepts `parameter_version_key` and passes it into parameter selection.
- `select_parameter_set_for_valuation` resolves that exact key through `resolve_parameter_set`; an unknown key fails with `KeyError` and does not fall back to another version.
- Explicit-key selection is identified in metadata as `EXPLICIT_VERSION_KEY`. The metadata keeps `point_in_time_selection_applied=False`; exact identity selection is not represented as historical/PIT validation.
- Supplying `parameter_version_key` together with `parameter_as_of` is rejected with `ValueError`; the two selection modes are mutually exclusive.
- Date-based `parameter_as_of` selection remains fail-closed because the approved, traceable Effective-Date Evidence contract is still unavailable.

### Regression coverage and owner verification

The updated focused valuation tests cover Engine-level consumption of the explicit key, calculation/classification/alert/scenario-weight effects, unknown keys, conflicting selection inputs, snapshot independence, immutability, determinism, and the non-PIT provenance boundary.

The owner reports the following command and result:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
```

**Owner-reported result: 131 passed.** This result supersedes the earlier pre-repair baseline of 6 failed / 125 passed for this focused test file. The tests were run by the owner; the documentation editor did not execute pytest.

### Evidence boundary and remaining limitations

- Exact explicit-version selection proves that the requested version key is consumed; it does not prove that the version was genuinely available at a historical decision time.
- No approved effective-date evidence contract, anti-backdating/source-authenticity proof, authentic historical parameter vintages, calibration/validation provenance, or historical-availability evidence was added.
- The test-only `_install_test_only_target_pe` seam used by some downstream behavior tests injects a test Target P/E. Those tests are not evidence of a production benchmark selector or OA1.5 implementation.
- Date-based historical selection remains fail-closed until the required evidence contract and authentic evidence exist.

### Formal disposition

**029 · S7-T007 remains PARTIAL (3/8, 38%).** No acceptance criterion is newly closed by this implementation/test result. The five remaining evidence requirements remain open: runtime effective-date evidence and anti-backdating enforcement; immutable model-version enforcement for material parameter changes; authentic historical vintages; calibration/validation provenance; and historical benchmark provenance/temporal validation.

The Stage 7 dashboard is unchanged at **36 DONE / 3 PARTIAL / 5 OPEN / 9 BLOCKED across 53 tasks**, weighted progress **70.75% (about 71%)**. No task status, criterion count, or dashboard percentage changes.

**Verification ownership:** the 131-pass result is owner-reported and limited to `src/tests/test_stage7_valuation.py`. It is not a full-repository test result and does not establish full PIT, historical availability, or OA1.5 completion.


### S1 / Task 029 version-enforcement reconciliation — 2026-12-15

The owner supplied the final result from `src/tests/test_stage7_valuation.py`: **148 passed in 3.31s** after the `FrozenDict` backing store was hardened with `MappingProxyType`; the regression explicitly verifies that direct mutation through `value._data` raises `TypeError`. Static review of the current implementation confirms that the material identity includes parameter value, unit, formula, bounds/constraints, source, extraction method, semantic context and effective interval; same-key changes to material content are rejected, identical registration is a no-op, descriptive-only changes produce an audit event without changing the material fingerprint, and Engine provenance identifies the selected version key and fingerprint. The regression tests cover the material-field matrix, model/effective-interval changes, metadata-only update, canonical identity ordering, unknown identity types, Engine provenance, fail-closed as-of selection, and deep immutability including direct `_data` mutation.

The Task 029 criterion for immutable version enforcement of material changes is therefore reconciled as MET: Task 029 advances from 3/8 to **4/8 (50%)** and remains PARTIAL. The registry remains in-memory; durable cross-process version storage/audit is not claimed. The other four criteria remain open: runtime effective-date evidence/anti-backdating, authentic historical vintages, calibration/validation evidence, and temporal Benchmark P/E provenance/linkage. No other Task status or Stage 7 dashboard count changes.


### S3-A / OD-01 evidence refresh — 2026-12-15

Owner clarification in the repository confirms that `excel/parsian_periodic.xlsx` is the corrected Parsian workbook and the only available revision, and designates this exact artifact as the authoritative available sample for S3-A analysis. Its Git blob is `df550e399c86d597665e2d0b17255d9254b218a4`, size 34,450 bytes, and SHA-256 `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`. The structural review's expected SHA-256 (`95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0`) and earlier report-3 SHA (`69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06`) are retained as historical hash inconsistencies, not active reasons to reject the owner-confirmed artifact or request a replacement. `database/reports/DB_DES_016_PARSIAN_T01_INCOME_STATEMENT_MAPPING_PROOF.md` records A41 (`سود (زیان) خالص هر سهم– ریال`) and B41/D41 as candidate basic-EPS observations, not approved mappings; the exact metric definition requires metric-dictionary confirmation. B's header is period ending 1403/06/31 and unaudited; D's is restated 1402/12/29 and audited. DURATION basis, exact interval, EPS metric approval, unit/scale treatment and canonical ReportVersion/publication provenance remain unresolved. `database/reports/PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md` says report 3 is an earlier package, not a second-period workbook; its structural findings remain historical evidence, and the corrected artifact identity is now owner-confirmed. `src/scripts/seed_data.py` seeds only a generic `EPS` metric with `PER_SHARE_IRR` / income-statement FLOW; this does not resolve attributable versus consolidated profit, basic versus diluted EPS, source mapping, weighted-average-share basis, or comparative/restatement policy. `database/reports/DB_DES_011_CANONICAL_BANK_STAGE5_INPUT_CONTRACT_DRAFT.md` likewise says the generic NET_PROFIT/A34 evidence does not establish attributable profit.

`src/models/canonical.py` can store report/version publication and restatement metadata, period identity, dimensions, duration basis, and source provenance; these are schema capabilities, not evidence that approved EPS records exist. `src/forecast/canonical_adapter.py` limits Stage 5 canonical bindings to REVENUE, OPERATING_PROFIT, NET_PROFIT and TOTAL_EQUITY, excluding EPS. Stage 5 forecast EPS attribution guards and cutoff/restatement tests (for example `src/tests/test_stage5_forecast.py`) concern forecast construction and do not establish Stage 7's historical EPS mapping. `07_Stage7_Valuation.md` requires Point-in-Time TTM EPS for Historical P/E. No approved source-reported TTM EPS or derivation contract, nor approved comparative/restatement/as-of ranking rule, was found. The previously supplied local SQLite inventory reported the canonical report/version/fact/provenance tables empty; that inventory was not re-queried in this read-only repository review, so it is not presented as a fresh environment check.

**Gate result: B — PARTIALLY READY.** Owner confirmation resolves which workbook is authoritative for analysis, and the existing A41 proof provides a concrete candidate basic-EPS observation. It does not establish an approved EPS contract or production lineage. OD-01 remains NOT READY FOR OWNER BUSINESS APPROVAL; S3-A remains BLOCKED from implementation. Remaining evidence: (1) source report identity and publication/version linkage to the extent available; (2) owner-approved A41/source mapping, attributable/consolidated basis and basic/diluted basis where applicable; (3) approved period contract distinguishing annual, YTD, standalone and any reported TTM values; (4) approved per-share unit and comparative/restatement/historical-as-of selection rules; (5) either an approved source-reported TTM EPS identity or a derivation contract specifying attributable numerator and the appropriate weighted-average share denominator/window; and (6) if deployment population is an acceptance condition, a fresh read-only target-environment inventory showing schema lineage and populated source-backed facts. The inconsistent historical hashes remain provenance history and must not be silently rewritten. No EPS mapping, TTM formula, selection preference or runtime implementation is inferred. No tests or migrations were run.

### S3-A / OD-01 — بازیابی یادداشت شواهد — 2026-12-15

مالک تأیید کرده است که `excel/parsian_periodic.xlsx` نسخهٔ اصلاح‌شده و تنها نمونهٔ موجود برای تحلیل S3-A است. اندازهٔ ثبت‌شدهٔ آن ۳۴٬۴۵۰ بایت و SHA-256 آن `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85` است. اختلاف hashهای تاریخی به‌عنوان سابقه نگه داشته می‌شود؛ این اختلاف دلیل درخواست workbook دیگری نیست.

سند `DB_DES_016_PARSIAN_T01_INCOME_STATEMENT_MAPPING_PROOF.md` ردیف A41 را candidate سود/زیان خالص هر سهم می‌داند، نه mapping تأییدشده. تعریف دقیق metric به تأیید metric dictionary نیاز دارد. اطلاعات دوره، DURATION بودن، بازهٔ کامل، واحد و مقیاس، انتساب سود، و اتصال به شناسه و زمان انتشار ReportVersion هنوز تأیید نشده‌اند.

`src/scripts/seed_data.py` فقط metric عمومی EPS را ثبت می‌کند و معنای attributable در برابر consolidated یا basic در برابر diluted را تعیین نمی‌کند. مدل‌های `src/models/canonical.py` قابلیت نگهداری اطلاعات دوره، انتشار، تجدیدارائه و provenance را دارند؛ این قابلیت به‌تنهایی وجود دادهٔ EPS مصوب را ثابت نمی‌کند. `src/forecast/canonical_adapter.py` نیز EPS را در bindingهای Stage 5 قرار نداده است. قرارداد Stage 7 به TTM EPS از نوع Point-in-Time نیاز دارد، اما TTM گزارش‌شده یا قرارداد مصوبی برای محاسبهٔ آن یافت نشده است.

**نتیجه:** OD-01 همچنان PARTIALLY READY و پیاده‌سازی S3-A همچنان BLOCKED است. هویت workbook برای تحلیل مشخص است، اما تأیید معنای EPS، قرارداد دوره و TTM، provenance انتشار/نسخه و قواعد مقایسه و تجدیدارائه باقی است. هیچ معنای مالی، فرمول TTM یا قاعدهٔ انتخاب تاریخی استنباط نشده است.



| Field | Proposed value | Evidence | Confidence | Status |
|---|---|---|---|---|
| Metric identity | Candidate per-share measure; possible net profit/loss per share | A41 label and the existing T01 mapping proof identify a per-share candidate; exact metric definition requires metric-dictionary confirmation | Strong candidate interpretation; not an approved metric | CANDIDATE ONLY |
| EPS type | Basic EPS candidate | A35 is labeled basic EPS; the A41 row path includes the basic-EPS label | Strong candidate interpretation; exact definition remains subject to confirmation | CANDIDATE ONLY |
| Attribution / consolidation | Unresolved | A41/A35 and workbook properties do not establish attributable versus consolidated basis | — | UNRESOLVED |
| Per-share unit | Rial per share candidate | A41 row label explicitly states Rial; EPS must not inherit the general monetary scale | Candidate; metric/unit approval required | UNRESOLVED |
| Monetary scale applicability | Do not apply the million scale to EPS | A9's general amount-scale note does not override A41's per-share unit | — | NOT APPLICABLE |
| Temporal type | DURATION / per-period EPS candidate | A41 is in the income statement; the T01 mapping proof treats the measure as a duration candidate | Candidate; approval required | CANDIDATE ONLY |
| Duration basis | YTD versus standalone unresolved | The recorded headers do not establish the interval start or whether the value is YTD or standalone | — | UNRESOLVED |
| Period end | B: 1403/06/31; D: 1402/12/29; C: excluded | Historical mapping proof records B and D headers; it records C as black/excluded. Corrected workbook values were not revalidated in that proof | Historical evidence only; confirm against the corrected artifact before use | PARTIAL |
| Full period interval | Unresolved; no start date established | The recorded T01 header evidence provides period-ending dates but no supported start date | — | UNRESOLVED |
| Audit status | B: unaudited; D: audited | Historical mapping proof records B11 and D11 audit qualifiers | Historical evidence; retain with source/version provenance | PARTIAL |
| Restatement status | D is labeled restated; B is not so labeled in the recorded evidence | D10 explicitly says “restated”; header text alone does not establish ReportVersion identity | Historical evidence only | PARTIAL |
| Source identity | Owner-confirmed workbook artifact; report/system identity unresolved | Workbook name and owner confirmation identify the artifact; no CODAL/report identifier is established in the recorded headers or properties | Artifact identity does not establish source lineage | UNRESOLVED |
| ReportVersion / publication identity | Unresolved | Workbook properties do not establish report version or publication time; file timestamps are not publication timestamps | — | UNRESOLVED |
| TTM treatment | No approved reported TTM fact or derivation contract | The available evidence does not establish TTM EPS or an approved derivation from attributable profit and weighted-average shares | Preserve dated candidate observations; do not infer or derive TTM | UNRESOLVED |

**Recorded-value caveat:** The existing mapping proof lists historical candidate values B41 = -161 and D41 = -58. It explicitly says these values were not revalidated against the corrected workbook and are not approved for persistence. The mapping proof identifies C as excluded; do not record a C41 value from the damaged table.

**OD-01: PARTIALLY READY; S3-A implementation BLOCKED.** Owner confirmation resolves which workbook is available for analysis. It does not approve A41's accounting meaning or establish source/report-version/publication linkage, attribution, duration basis and interval, unit policy, comparative/restatement/as-of selection, or TTM treatment. No EPS mapping, TTM formula, selection preference, migration, or ingestion behavior is inferred.



---

### Consolidated S4/S5 execution audit — 2026-12-15

#### Task 029 / S7-T007 — evidence criteria reviewed

**Status before/after: PARTIAL, 4/8; unchanged.** The four remaining criteria in the current Task summary were checked independently:

1. **Effective-date evidence and anti-backdating:** `src/valuation/parameters.py::resolve_parameter_set_as_of` rejects historical selection when dated versions exist because no approved, traceable effective-date evidence contract exists. Structural datetime and interval checks do not authenticate the date, establish when evidence became available, or prevent backdating. **Not evidenced.**
2. **Authentic historical vintages:** the repository/tests do not provide owner-approved historical parameter versions with traceable source and effective-date evidence. Synthetic dates in tests exercise fail-closed guards; they are not historical evidence. **Not evidenced.**
3. **Calibration/validation evidence:** no approved, reproducible calibration or validation artefact for historical parameter vintages was identified in the reviewed code or contracts. **Not evidenced.**
4. **Temporal Benchmark P/E provenance/linkage:** `src/valuation/engine.py::_benchmark_input_provenance` labels numeric-only benchmark arrays unverifiable, with no verifiable company/period/source-version/observation/publication linkage, `point_in_time_claim=False`, and `valuation_eligible=False`. The arrays do not affect authoritative target or valuation outputs in the current calculation path. Regression coverage in `src/tests/test_stage7_valuation.py` verifies disclosure and non-eligibility. This is a guard, not source-backed temporal benchmark evidence. **Criterion remains open.**

The separately closed immutable-version criterion remains closed under S1/OD-06. No other criterion or Task status changed. OD-03 remains PENDING; the missing evidence/contract must not be invented.

#### S5 — production path to Stage 9

**Statuses before/after, unchanged:** 020 · S7-TEST-004 BLOCKED; 032 · S7-T010 BLOCKED; 036 · S7-PLAN-002 BLOCKED; 043 · S7-EXIT-004 OPEN; OD-05 PENDING.

- `src/ui/application.py` is the `python -m src.ui` desktop entrypoint. It wires company registration, fiscal-calendar management, and share-history screens; it does not orchestrate analytics.
- `src/forecast/service.py::generate_forecast` and `src/market/service.py::analyze_market_as_of_jalali` receive a caller-owned SQLAlchemy Session. No production caller connecting these services to the UI or a coordinator was found.
- `src/decision/service.py::calculate_decision_as_of_jalali` receives precomputed Forecast, Fundamental, and Market results, runs Valuation and Decision, then returns the result. No production caller consuming that Stage 9 result was found.
- `src/tests/test_stage789_service_interface.py` exercises the real market-price query, ValuationEngine, and DecisionEngine against in-memory SQLite. Its `_forecast`, `_fundamental`, and `_market` helpers construct upstream results; therefore it proves the Stage 7→9 service boundary, not a Stage 3/4/5/8 production E2E path. It does not establish a production Session/transaction lifecycle.

**Gap and impact:** no evidenced production coordinator/caller connects Stage 3/4/5/7/8 through Stage 9, owns the shared execution Session/transaction lifecycle, or consumes the Stage 9 result. An E2E command cannot be specified from the current production path. OD-05 requires the owner's decision on the production orchestration path or the disposition of this architectural gap. Recording the gap alone does not close the independent E2E Tasks.

#### Carry-forward status check

Statuses remain as recorded in the Master Packet: 021 OPEN; 022/023/024/027 BLOCKED; 025/026 DONE and not reopened; 030 PARTIAL; 033 BLOCKED; 038 PARTIAL. Task 031's prior architecture audit was not repeated. OD-01 remains PARTIALLY READY with S3-A implementation BLOCKED; OD-02, OD-03, and OD-05 remain PENDING. No EPS or historical P/E implementation was introduced.

**Changes and verification:** documentation-only evidence addendum. No code or test files changed. No pytest, migration, database connection/write, or Git command was run.
