# Stage 7 Wave S0 — گزارش کشف تصمیم‌های مالک

**نسخه:** 1  
**تاریخ بررسی:** 2026-12-14  
**دامنه:** بررسی شواهد OD-01 تا OD-06؛ فقط خواندن و گزارش‌نویسی.  
**نتیجه:** بررسی S0 انجام شد و گزارش آمادهٔ بازبینی مالک است. هیچ تصمیمی از طرف مالک تصویب نشده و هیچ موج پیاده‌سازی آغاز نشده است.

برچسب‌ها: VERIFIED یعنی مستقیماً در فایل/کد دیده شد؛ PARTIALLY_VERIFIED یعنی شواهد فقط بخشی از ادعا را پوشش می‌دهد؛ NOT_FOUND یعنی در محدودهٔ جست‌وجوشده یافت نشد؛ NOT_VERIFIABLE یعنی مخزن برای نتیجه‌گیری کافی نیست؛ OWNER_DECISION_REQUIRED یعنی نیازمند تصویب صریح مالک.

## A. خلاصهٔ اجرایی

S0 از نظر جمع‌آوری شواهد تکمیل شد، اما همهٔ تصمیم‌ها آمادهٔ انتخاب نهایی نیستند. برای OD-03، OD-04 و OD-05 گزینه‌های محدود و قابل‌تصمیم وجود دارد؛ انتخاب policy به‌تنهایی وجود artefact، formula یا مسیر تولیدی را ثابت نمی‌کند. OD-01، OD-02 و OD-06 به شواهد تکمیلی نیاز دارند تا انتخاب مالک متکی به واقعیت‌های منبع و inventory باشد.

موانع مهم:

- برای EPS یک کد metric به نام EPS و یک قرارداد EPS در Stage 5 وجود دارد، اما قرارداد canonical انتخاب EPS تاریخی Stage 7 ــ شامل attributable/basic/diluted، مبنای دوره و معنای TTM ــ در شواهد بررسی‌شده تثبیت نشده است.
- قیمت بازار تاریخ مشاهدهٔ جلالی و source دارد؛ timestamp انتشار/دسترس‌پذیری در مدل market history دیده نشد. تاریخ بازار به‌تنهایی زمان آگاهی بازار را ثابت نمی‌کند.
- registry نسخهٔ پارامتر و fail-closed برای as-of وجود دارد، ولی effective dateهای اصیل، vintages تاریخی و artefactهای calibration/validation در شواهد این مخزن حاضر نیستند.
- Stage 7→9 یک handoff کتابخانه‌ای دارد. مسیر کامل caller/orchestrator از Stage 3/4/5/8 تا Stage 9 و lifecycle نشست پایگاه داده اثبات نشده است.
- Master Packet در بعضی یادداشت‌های تاریخی دربارهٔ مصرف historical_pe_values ناسازگار است. کد فعلی اثر این آرایه‌های بدون provenance را از محاسبه حذف می‌کند؛ یادداشت قدیمی‌تر می‌گوید هنوز به‌عنوان Target P/E مصرف می‌شد. گزارش این ناسازگاری را با شواهد نسخه‌دار ثبت می‌کند.

اقدام بعدی مناسب: مالک ابتدا OD-03/04/05 را با پذیرش محدودیت شواهد انتخاب کند؛ برای OD-01/02/06 اسناد منبع و inventory لازم فراهم شود. هیچ انتخابی نباید به‌عنوان اثبات runtime یا دادهٔ تاریخی ثبت شود.

## B. اعتبارسنجی baseline

### داشبورد رسمی

Master Packet در خط 13، آخرین محاسبه را 2026-12-11 اعلام می‌کند: **۵۳ Task: ۳۶ DONE، ۳ PARTIAL، ۵ OPEN، ۹ BLOCKED؛ امتیاز ۷۰٫۷۵٪ (نمایش ۷۱٪)**. دامنهٔ شمارش 001–039 و 048–061 است؛ 040–047 gateهای خروج‌اند و داخل مخرج نیستند. این تاریخ سه روز از تاریخ بررسی این گزارش قدیمی‌تر است؛ گزارش وضعیت رسمی جدیدتری در اسناد مرجع خوانده‌شده پیدا نشد، بنابراین اعداد صرفاً baseline ثبت‌شده در Master هستند، نه محاسبهٔ مستقل امروز.

### Taskهای رسمی مرتبط

| Task رسمی | وضعیت رسمی در Master | مبنا/اهمیت |
|---|---|---|
| 020 · S7-TEST-004 | BLOCKED | آزمون E2E واقعی تا Stage 9؛ entrypoint/caller تولیدی اثبات نشده است. |
| 021 · S7-TEST-005 | OPEN | اجرای تست‌های OA1 پس از پیاده‌سازی. |
| 022 · S7-T013 | BLOCKED | همان‌شرکت Historical Forward P/E؛ temporal provenance کامل وابسته به شواهد باز است. |
| 023 · S7-T014 | BLOCKED | EPS تاریخی از دادهٔ خام؛ mapping و period basis تأییدشده موجود نیست. |
| 024 · S7-T015 | BLOCKED | انتخاب latest complete EPS+price و fallback؛ قرارداد candidate و temporal pairing موجود نیست. |
| 027 · S7-T018 | BLOCKED | guard برای P/E پیش‌محاسبه‌شدهٔ بدون provenance. |
| 029 · S7-T007 | PARTIAL، 3/8 | registry و انتخاب محدود بسته؛ effective-date evidence، versioning material، vintage، calibration و benchmark provenance باقی‌اند. |
| 030 · S7-T008 | PARTIAL، 6/8 | D6 sector-specific و OA1.5 بازند؛ D7 محدود به شفافیت/اعتبارسنجی provenance ورودی است، نه full PIT. |
| 031 · S7-T009 | DONE | اتمام audit معماری؛ به معنی اثبات E2E تولیدی نیست. |
| 032 · S7-T010 | BLOCKED | تست E2E بین‌مرحله‌ای؛ تست موجود ورودی‌های مراحل را خودش می‌سازد. |
| 033 · S7-T011 | BLOCKED | بازبینی نهایی engine، وابسته به Taskهای باز. |
| 034 · S7-T012 | OPEN | تأیید نهایی Stage 7 پس از تعیین تکلیف خروج. |
| 036 · S7-PLAN-002 | BLOCKED | اثبات مسیر اجرایی واقعی و E2E. |
| 038 · S7-PLAN-004 | PARTIAL، 4/5 | بازبینی نهایی پس از وابستگی‌ها باقی است. |
| 043 · S7-EXIT-004 | Gate خروج، باز | مسیر واقعی E2E یا ثبت کامل شکاف، اثر و تصمیم لازم مالک. |
| 048–051 · S7-T020–T023 | ثبت تصمیم‌های R5–R8 | تصمیم‌های قبلی دربارهٔ عدم‌تأیید Genesis، scope نسخهٔ V1، registry کد-محور و نسخهٔ immutable؛ جزئیات در Master/Valuation است. |
| 052 · S7-T024 | BLOCKED | قرارداد مسئولیت D7 ثبت شده، اما شواهد availability واقعی و validation/linkage benchmark موجود نیست. |

منبع وضعیت‌ها: STAGE7_MASTER_WORKING_PACKET.md، به‌ویژه خطوط 13–47، 73–111، 136–190، 468–570 و 600–707. وضعیت رسمی را Master تعیین می‌کند.

### تفاوت‌ها و تناقض‌های برنامه‌ریزی/تاریخی

1. stage7/STAGE7_CURRENT_STATE.md و stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md baseline 53/36/3/5/9 را تکرار می‌کنند و خودشان الزام به refresh از Master را می‌گویند. اختلاف عددی مشاهده نشد؛ تاریخ baseline همچنان 2026-12-11 است.
2. Checklist Register می‌گوید status بعضی Taskها baseline قبلی‌اند و باید refresh شوند؛ هرجا با Master تعارض داشت، Master حاکم است.
3. عنوان قدیمی ابتدای Master («All missing tasks are marked as completed…») با فهرست فعلی همان سند که Taskهای BLOCKED/OPEN را نشان می‌دهد سازگار نیست و عبارت تاریخی/گمراه‌کننده به نظر می‌رسد. طبق prompt تغییر داده نشد.
4. شرح‌های قدیمی Tasks 022/023/027 در خطوط 80–89 دربارهٔ مصرف historical_pe_values با اصلاحات جدید S7-IMPLEMENT-065 و کد فعلی هم‌خوان نیستند. شرح S7-IMPLEMENT-065 در خطوط 545–570 رد استفادهٔ اثرگذار از ورودی عددی بی‌سند را اعلام می‌کند. کد src/valuation/engine.py آرایه‌ها را normalize می‌کند اما historical_values مؤثر را خالی می‌گذارد و target_pe_base را بدون آن‌ها انتخاب می‌کند؛ بنابراین مسیر فعلی ورودی را برای Target P/E مصرف نمی‌کند. این بررسی اجرای آزمون جدید نیست و ادعای status را عوض نمی‌کند.
5. بخش 85 قرارداد Valuation می‌گوید مرز calculate_valuation آرایه‌های P/E را به‌صورت float می‌پذیرد و provenance را validate نمی‌کند؛ این توصیف ورودی درست است، اما باید با عدم‌اثرگذاری فعلی آرایه‌ها و اصلاحیهٔ S7-IMPLEMENT-065 دقیق خوانده شود.

## C. ماتریس شواهد شش تصمیم

### OD-01 — هویت EPS و قرارداد دوره

| سؤال | شاهد تأییدشده | محل | وضعیت | شکاف باقی‌مانده |
|---|---|---|---|---|
| چه metricی با EPS مرتبط است؟ | کاتالوگ seed دارای metric_code=EPS با نوع PER_SHARE_IRR است. این فقط وجود کد را ثابت می‌کند؛ هویت EPS تاریخی مصوب را ثابت نمی‌کند. | src/scripts/seed_data.py:22؛ src/models/normalized.py:40–61 | VERIFIED | mapping تصویب‌شده، منبع و معنی نسبت به سود قابل‌انتساب/سهام لازم است. |
| آیا هویت canonical برای EPS تاریخی تعیین شده؟ | fact به metric_id، period و report-version وصل است؛ metric فقط کد/نام/نوع دارد. قرارداد نوع basic/diluted و EPS تاریخی در مسیر بررسی‌شده پیدا نشد. | src/models/canonical.py:74–100, 145–166؛ src/models/normalized.py:40–61؛ Master خطوط 82–86 و 514 | NOT_FOUND در مدل‌های بررسی‌شده | مالک/DB باید fact key، approval state، نوع EPS و mapping معتبر را ارائه کند. |
| چه period semantics وجود دارد؟ | CanonicalFinancialPeriod از INSTANT و DURATION و months_length استفاده می‌کند؛ Fact دوره‌ای duration basis را به YTD یا STANDALONE محدود می‌کند. | src/models/canonical.py:107–125, 145–166 | VERIFIED | اتصال به EPS و تعیین annual/quarterly/comparative/TTM و قاعدهٔ تجمیع مشخص نیست. |
| TTM، comparative و restatement چگونه بازنمایی می‌شوند؟ | نسخهٔ گزارش دارای version_number، is_restated، publication_datetime و supersedes_version_id است؛ این نسخه‌بندی گزارش را نشان می‌دهد، نه قرارداد TTM یا انتخاب comparative EPS. | src/models/canonical.py:74–98؛ src/forecast/canonical_queries.py:270–330 | PARTIALLY_VERIFIED | تعریف TTM، دوره‌های عضو، جلوگیری از اختلاط YTD/standalone، comparative و قاعدهٔ انتخاب نسخهٔ اصلاح‌شده لازم است. |
| زمان انتشار/دسترسی مالی وجود دارد؟ | canonical report version فیلد publication_datetime دارد و Stage 5 آن را به ForecastInputRef.available_at می‌رساند. | src/models/canonical.py:80؛ src/forecast/canonical_adapter.py:480–530؛ src/forecast/schema.py:163–190 | PARTIALLY_VERIFIED | منبع/اعتبار timestamp و تطبیق آن با EPS تاریخی منتخب باید ثابت شود. |
| قرارداد Stage 7 چه می‌گوید؟ | Historical P/E باید از دادهٔ زیربنایی محاسبه شود، P/E پیش‌محاسبه‌شده پذیرفته نشود و publication date با period date اشتباه نشود. | 07_Stage7_Valuation.md:336–377؛ Master خطوط 82–87 | VERIFIED | قرارداد ورودی canonical EPS هنوز برای اجرای policy کافی نیست. |

### OD-02 — انتشار و دسترس‌پذیری قیمت بازار

| سؤال | شاهد تأییدشده | محل | وضعیت | شکاف باقی‌مانده |
|---|---|---|---|---|
| مدل market چه چیزی ذخیره می‌کند؟ | MarketDaily شامل trade_date، اجزای تاریخ جلالی، قیمت‌ها و source است. فیلد published/available/observed timestamp ندارد. | src/models/market.py:5–43 | VERIFIED / NOT_FOUND در مدل بررسی‌شده | timestampهای provider/ingestion و lineage اصلاحات لازم است. |
| query قیمت به چه معناست؟ | select_market_price_as_of آخرین تاریخ جلالی معتبر و قیمت مثبت تا تاریخ analysis را انتخاب می‌کند؛ تاریخ واقعی، basis، source و row ID را برمی‌گرداند. | src/ingestion/market/queries.py:13–132؛ src/valuation/service.py:18–78 | VERIFIED | این selection براساس تاریخ مشاهده است، نه اثبات زمان انتشار یا قابل‌دسترس‌شدن. |
| timezone و calendar چطور مدیریت می‌شود؟ | market service تاریخ Jalali را validate و با مقایسهٔ اجزا استفاده می‌کند؛ تبدیل Gregorian انجام نمی‌دهد. timestamp بازار در مدل وجود ندارد تا timezone آن تعریف شود. | src/core/jalali.py؛ src/ingestion/market/queries.py:55–100؛ src/market/service.py:25–83 | PARTIALLY_VERIFIED | timezone و session calendar provider/بورس و زمان close/انتشار باید از قرارداد منبع بیاید. |
| اصلاحات، دادهٔ قدیمی و missing price چطورند؟ | query قیمت قدیمی‌تر را انتخاب و service اختلاف تاریخ را alert می‌کند؛ نبود قیمت fail-closed است. یکتایی company+Jalali date در مدل/query هست؛ قرارداد correction و حفظ revisionهای متعدد تاریخی در این مسیر دیده نشد. | src/valuation/service.py:42–78؛ src/ingestion/market/queries.py:55–132؛ src/models/market.py:26–43 | PARTIALLY_VERIFIED | stale threshold، revision/correction، missing semantics و رفتار بازار تعطیل باید تصویب/مستند شود. |
| آیا PIT تاریخی برقرار است؟ | قرارداد می‌گوید market-date به‌تنهایی full PIT نیست. benchmark historical arrays منبع/تاریخ/availability linkage ندارند و code metadata point_in_time_claim=false دارد. | 07_Stage7_Valuation.md:2222–2235؛ src/valuation/engine.py:380–400, 545–560؛ Master خط 111 | VERIFIED که PIT اثبات نشده | timestamp منبع و linkage EPS/price واقعی لازم است. |

### OD-03 — معیار پذیرش evidence تاریخی

| سؤال | شاهد تأییدشده | محل | وضعیت | شکاف باقی‌مانده |
|---|---|---|---|---|
| effective_from چه enforceی دارد؟ | ParameterRecord و ParameterSetVersion frozen هستند و نوع datetime را validate می‌کنند؛ این اعتبار منبع/تاریخ را ثابت نمی‌کند. resolver هر نسخهٔ تاریخ‌دار را fail-closed رد می‌کند چون evidence contract مصوب نیست. | src/valuation/parameters.py:255–310, 427–457 | VERIFIED | schema/artefact قابل‌ردیابی، anti-backdating و معیار مالک لازم است. |
| vintage تاریخی واقعی هست؟ | Genesis بدون تاریخ و صریحاً غیرتاریخی است؛ Master می‌گوید vintage اصیل در دسترس نیست. در scope مخزن بررسی‌شده vintage دارای source lineage/effective evidence پیدا نشد. | src/valuation/parameters.py:128–134, 318–378؛ Master خطوط 533–548 و 700–707 | NOT_FOUND در محدودهٔ مخزن | جست‌وجوی repository مدارک خارج از آن را پوشش نمی‌دهد؛ owner باید artefact منبع را ارائه کند. |
| calibration/validation و Benchmark P/E provenance وجود دارد؟ | Genesis recordها از constants ساخته می‌شوند؛ قرارداد valuation تأیید مالی Genesis را نمی‌دهد؛ معیارهای calibration و provenance تاریخی در Master بازند. | src/valuation/parameters.py:318–365؛ 07_Stage7_Valuation.md:1326–1338؛ Master خطوط 533–562 | NOT_FOUND / PARTIALLY_VERIFIED | artefact، نمونه داده، روش بازتولید، version/source و reviewer لازم است. |
| مالک چه چیزی را می‌تواند تصمیم بگیرد؟ | قرارداد OD-03 سه سطح پذیرش می‌دهد: فقط source-origin بازتولیدپذیر؛ ترکیب source-origin و داخلی auditشده با سطح اطمینان؛ یا deferred تا evidence قوی‌تر. | stage7/STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md:33–41 | OWNER_DECISION_REQUIRED | انتخاب معیار وجود vintage/calibration را ثابت نمی‌کند؛ inventory واقعی جدا لازم است. |

### OD-04 — Driverها و فرمول‌های sector-specific در D6

| سؤال | شاهد تأییدشده | محل | وضعیت | شکاف باقی‌مانده |
|---|---|---|---|---|
| D6 فعال چه چیزهایی دارد؟ | Master می‌گوید دو Driver حفظ‌شده EPS و TARGET_PE هستند؛ تفاوت decomposition برای Bank/Holding وجود ندارد و sector-specific formulaها deferred هستند. | 07_Stage7_Valuation.md:1205–1273؛ src/valuation/engine.py:795–810؛ Master خطوط 45 و 164 | VERIFIED | منبع معتبر، تعریف بخش مالی، sector mapping، فرمول و تست برای هر گزینه ارائه نشده است. |
| آیا فرمول sector-specific مصوب یافت شد؟ | در قرارداد و implementation بررسی‌شده فرمول تأییدشده برای Bank/Holding یافت نشد؛ قرارداد منع اختراع formula/mapping را تصریح می‌کند. | 07_Stage7_Valuation.md:1243–1273؛ stage7/STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md:43–51 | NOT_FOUND در scope بررسی‌شده | تصمیم‌گیری موردی نیازمند شواهد واقعی و تأیید مالک است. |
| گزینه‌های امن چیست؟ | حفظ deferred/inactive؛ تصویب موردی فقط با source/formula/scope/test؛ یا عدم ورود به V1 و ثبت scope آینده. | stage7/STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md:43–51 | OWNER_DECISION_REQUIRED | تصمیم مالک دربارهٔ scope؛ هیچ فرمولی در این گزارش پیشنهاد نشده است. |

### OD-05 — مسیر تولید تا Stage 9 و EXIT-004

| سؤال | شاهد تأییدشده | محل | وضعیت | شکاف باقی‌مانده |
|---|---|---|---|---|
| چه handoffهایی در کد هستند؟ | callableهای service برای Forecast/Market/Valuation/Decision وجود دارند؛ Decision service caller باید forecast_result، fundamental و market signal آماده را بدهد. | src/forecast/service.py؛ src/market/service.py:51؛ src/valuation/service.py:18؛ src/decision/service.py:26–80 | VERIFIED | این callableها به‌تنهایی orchestrator یا production entrypoint نیستند. |
| تست موجود E2E است؟ | test_stage789_service_interface.py helperهای test برای ساخت forecast/fundamental/market و سپس فراخوانی decision service دارد؛ Master آن را handoff service test می‌داند، نه تولید Stage 3/5/8. | src/tests/test_stage789_service_interface.py:80–170؛ Master خطوط 73, 102, 136 | VERIFIED | upstream caller، session owner و execution path واقعی لازم‌اند. |
| آیا coordinator/entrypoint واقعی هست؟ | در مسیرهای src/decision, src/valuation, src/forecast, src/market, src/ui و تست interface جست‌وجو شد؛ orchestrator تا Stage 9 پیدا نشد. UI main() و entrypointهای ابزار/اسکریپت وجود دارند اما این‌ها اثبات زنجیرهٔ production Stage3→9 نیستند. | src/decision/service.py؛ src/ui/application.py؛ Master خطوط 73, 136–166 | NOT_FOUND در محدودهٔ بررسی‌شده | معماری deployment یا caller خارج از repository قابل رد نیست؛ مالک/سامانهٔ اجرا باید مشخص شود. |
| EXIT-004 چه راه‌هایی می‌دهد؟ | یا مسیر واقعی با ورودی معتبر upstream و E2E اثبات شود، یا شکاف، اثر عملیاتی و تصمیم لازم مالک صریح ثبت شود؛ گزینهٔ دوم Tasks 020/032/036 را خودکار DONE نمی‌کند. | Master خط 190؛ stage7/STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md:53–61 | VERIFIED | owner باید بگوید کدام مسیر و چه محدودیت عملیاتی پذیرفته شود. |

### OD-06 — materiality پارامتر

| سؤال | شاهد تأییدشده | محل | وضعیت | شکاف باقی‌مانده |
|---|---|---|---|---|
| کدام پارامترها بر خروجی اثر دارند؟ | registry بخشی از constants مصرفی/thresholdها/weights/precision و توضیحات آن‌ها را snapshot می‌کند؛ engine نیز literals hardcoded دارد که در metadata کامل registry نیستند. موارد dead/unwired هم نشان‌گذاری شده‌اند. | src/valuation/parameters.py:40–100, 318–365, 470–530؛ src/valuation/engine.py | PARTIALLY_VERIFIED | ماتریس پارامتر→فرمول/خروجی و تفکیک محاسباتی از metadata-only کامل و owner-approved نیست. |
| چه enforcementی موجود است؟ | frozen dataclasses و freeze عمیق مقدارها، version-key یکتا، resolve دقیق key و انتخاب صریح parameter_version_key وجود دارد. as-of برای تاریخ‌دارها بدون evidence fail-closed است. | src/valuation/parameters.py:276–310, 383–457, 569–710؛ Master addendum 2026-12-13 | VERIFIED | runtime workflow که هر material mutation را مجبور به نسخهٔ تازه کند، نشان داده نشده است. |
| آیا Genesis تاریخچه/approval است؟ | Genesis از live constants هنگام import snapshot می‌شود و effective_from=None دارد؛ سیاست R5 عدم‌تأیید Genesis را ثبت کرده است. fingerprint تست تاریخچهٔ runtime نیست. | src/valuation/parameters.py:318–378؛ 07_Stage7_Valuation.md:1326–1338؛ Master 048–051 و خطوط 700–707 | VERIFIED | inventory و قرارداد تغییر/versioning لازم است. |
| آیا تعریف material قبلاً وجود دارد؟ | R8 می‌گوید تمام پارامترهای output-affecting باید در model version immutable باشند و تغییر material نسخهٔ جدید می‌خواهد؛ حکم کلی موجود است، اما taxonomy اجرایی و rule برای هر فیلد/metadata-only مشخص نیست. | 07_Stage7_Valuation.md:1731–1767؛ stage7/STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md:63–72 | PARTIALLY_VERIFIED | OD-06 باید تفسیر اجرایی R8 را تعیین کند، نه آن را بی‌دلیل بازنویسی کند؛ inventory لازم است. |

## D. پیشنهادهای تصمیم مالک

### OD-01

گزینه‌ها: A انتخاب mapping canonical واقعی پس از ارائهٔ شناسه/تعریف؛ B قرارداد تکمیلی برای نوع EPS، دوره، مبنای گزارش، comparative، TTM و restatement؛ C تعویق.

- اکنون قابل پشتیبانی: C، تا ارائهٔ mapping واقعی؛ یا تصمیم محدود B فقط اگر گزینه‌های واقعی و شواهد Database ارائه شود.
- بدون evidence انتخاب نشود: فرض EPS به‌تنهایی برابر TTM EPS معتبر، فرض annual/YTD/standalone، یا فرمول ساختگی TTM.
- پیشنهاد: ابتدا mapping مالک/Database و نمونهٔ گزارش واقعی آورده شود؛ سپس تصمیم A/B. این تصمیم مسیر S3-A و بعد S3-B را باز می‌کند، اما وجود داده را تضمین نمی‌کند.

### OD-02

گزینه‌ها: A استفاده از timestamp واقعی provider با تفکیک market date/available-at؛ B قرارداد تکمیلی براساس قابلیت واقعی provider/schema؛ C تعویق.

- اکنون قابل پشتیبانی: C؛ یا B مشروط به ارائهٔ قرارداد provider و timestamp.
- بدون evidence انتخاب نشود: استنتاج publication/availability از Jalali trade date، زمان بارگذاری فعلی، یا Gregorian date.
- پیامد: بدون available-at و رفتار correction/market session، historical PIT benchmark قابل اثبات نیست. S3-B و بخش زمانی S4 متوقف می‌مانند.

### OD-03

گزینه‌ها: A فقط source-origin با lineage و reproducibility؛ B ترکیب source-origin و داخلی auditشده با سطح اطمینان جدا؛ C عدم پذیرش ادعای historical evidence تا مدارک بهتر.

- اکنون قابل پشتیبانی: هر سه به‌عنوان policy قابل انتخاب‌اند؛ C محافظه‌کارانه‌ترین گزینه با شواهد فعلی است. A/B معیار پذیرش آینده را روشن می‌کنند.
- ریسک: انتخاب A/B وجود vintage/calibration را ایجاد یا ثابت نمی‌کند. آزمون با تاریخ ساختگی evidence تاریخی محسوب نمی‌شود.
- پیشنهاد: مالک سطح پذیرش را انتخاب کند و جداگانه تأیید شود که actual artefact inventory هنوز لازم است. S4 بدون artefact واقعی نتیجهٔ معیار را NOT EVIDENCED نگه می‌دارد.

### OD-04

گزینه‌ها: A حفظ deferred/inactive؛ B تصویب موردی sector/driver مشخص با source، formula، scope، تست و اثر؛ C خارج از V1 و ثبت scope آینده.

- اکنون قابل پشتیبانی: A یا C؛ B تا ارائهٔ evidence و تعریف دقیق driver قابل پشتیبانی نیست.
- ریسک: formula/industry mapping حدسی می‌تواند ارزش‌گذاری و مقایسهٔ Bank/Holding را تحریف کند.
- پیشنهاد: حفظ وضعیت deferred یا ثبت عدم ورود به V1، مگر آنکه مدارک مشخصی برای گزینهٔ B ارائه شود. D1–D8 و status Task 030 تغییر نمی‌کنند.

### OD-05

گزینه‌ها: A ساخت/اثبات coordinator و caller واقعی و سپس E2E؛ B ثبت دقیق شکاف و اثر و تصمیم/اقدام مالک؛ C تعویق discovery.

- اکنون قابل پشتیبانی: B برای تصمیم دربارهٔ محدودیت عملیاتی فعلی؛ A به‌عنوان انتخاب کار آتی با پذیرش هزینه/دامنه. شواهد فعلی gap را روشن می‌کند.
- ریسک: ثبت gap به معنی E2E، production readiness یا DONE شدن Taskهای 020/032/036 نیست.
- پیشنهاد: مالک گزینهٔ B را فقط اگر فعلاً زنجیرهٔ تولیدی در scope نیست انتخاب کند؛ اثر آن بر استفادهٔ عملیاتی روشن نوشته شود. اگر Stage 9 باید عملیاتی باشد، A و طراحی integration جداگانه لازم است.

### OD-06

گزینه‌ها: A taxonomy مصوب پارامتر به پارامتر؛ B هر تغییر مقداری/واحدی/فرمول/دامنه/منبع/اعتبار زمانی که خروجی را تغییر دهد یا بتواند بدهد؛ C همهٔ تغییرات شامل metadata؛ D تعویق تا inventory.

- اکنون قابل پشتیبانی: D تا inventory و اثرسنجی موجود شود؛ A/B را پس از تهیهٔ فهرست و mapping می‌توان دقیق عملیاتی کرد.
- بدون تصمیم و شواهد انتخاب نشود: فرض اینکه همهٔ رکوردها material هستند یا metadata-only بودن یک فیلد بدون ردیابی مصرف.
- زمینه: R8 از قبل تمام پارامترهای output-affecting را زیر نسخهٔ immutable می‌برد. OD-06 باید معیار اجرایی و metadata-only را روشن کند. fingerprint تست یا frozen record تضمین نمی‌کند هر تغییر material در runtime حتماً نسخهٔ تازه بسازد.

## E. وابستگی و آمادگی اجرا

| موج | آمادگی | علت/گیت |
|---|---|---|
| S1 — version enforcement برای Task 029 | آماده نیست؛ منتظر OD-06 و inventory | taxonomy material و فهرست parameter-to-output مشخص نیست. |
| S2 — reconciliation Taskهای 027/021 و شواهد جاری | می‌تواند به‌صورت discovery/reconciliation مستقل شروع شود | باید Master و شواهد جاری را مبنا بگیرد؛ Taskهای DONE بازگشایی نشوند. |
| S3-A — EPS identity/period، Task 023 | آماده نیست؛ منتظر OD-01 و mapping واقعی | EPS code و Stage 5 formula به‌تنهایی هویت canonical تاریخی و TTM basis نیست. |
| S3-B — candidate و temporal pairing، Taskهای 024/022/052 | آماده نیست؛ منتظر OD-01، OD-02 و خروجی S3-A | نیازمند EPS contract، available-at بازار، completeness/fallback و temporal linkage. |
| S3-C — P/E integration | آماده نیست | باید S3-B و contract/data معتبر پذیرفته شوند؛ OA1.5 فعال باقی است. |
| S4 — evidence تاریخی Task 029 | قرارداد پذیرش پس از OD-03 قابل تصمیم است؛ اثبات evidence آماده نیست | به OD-03 و artefact واقعی effective-date/vintage/calibration/benchmark نیاز دارد. |
| S5 — production path/architecture gap | تصمیم مسیر با OD-05 لازم است | یا caller واقعی و E2E، یا ثبت شکاف/اثر/تصمیم طبق EXIT-004. مسیر B وظایف E2E را DONE نمی‌کند. |
| S6 — final engine/exit و D6 | آماده نیست | به خروجی S3–S5 و تعیین تکلیف OD-04 وابسته است؛ Stage 7 باید OPEN بماند تا gateها اثبات شوند. |

نگاشت از stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md:20–46 و stage7/STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md:84–91 است؛ Master مرجع status رسمی باقی می‌ماند.

## F. پرسش‌های باز

### نیازمند مالک

- OD-01: انتخاب EPS identity/basis یا تصمیم برای تعویق.
- OD-02: سیاست availability/correction/missing/stale و انتخاب provider contract.
- OD-03: حداقل نوع evidence و سطح پذیرش ثبت داخلی.
- OD-04: deferred ماندن D6 یا تصویب موردی formula با شواهد.
- OD-05: اجرای integration واقعی یا پذیرش شکاف فعلی و محدودیت عملیاتی.
- OD-06: معیار اجرایی material و تفکیک metadata-only، پس از inventory.
- پذیرش اینکه Task 031 DONE فقط برای audit است، نه E2E.

### نیازمند داده/اسناد بیرونی

- mapping/approval EPS، اسناد source، نمونهٔ TTM/annual/quarterly و معنای comparative/restatement.
- market provider timestamp، timezone، trading session، correction/revision policy و stale/missing semantics.
- parameter source history و evidence زمانی هر vintage؛ artefactهای calibration/validation و روش بازتولید.
- منابع و تعریف مالی sector-specific D6، اگر مالک گزینهٔ B را می‌خواهد.
- inventory پارامترها با محل مصرف در فرمول و تحلیل اینکه تغییر مقدار/metadata روی خروجی اثر دارد یا خیر.
- production deployment/caller/session ownership و مسیر واقعی مراحل.

### نیازمند بررسی فنی جداگانه

- پس از OD-01/02، تعریف و اثبات candidate enumeration، completeness، newer-incomplete → earlier-complete fallback، گزارش دقیق ورودی‌های مفقود و fail-closed.
- تطبیق رفتار جاری آرایه‌های legacy P/E با متن قدیمی‌تر Master و اصلاح مستندات stale فقط در Wave مجاز آینده؛ این S0 هیچ سندی را اصلاح نمی‌کند.
- اثبات production E2E با همان caller/entrypoint برنامه؛ تست service با fixtures ساختگی کافی نیست.
- بررسی complete coverage پارامترهای registry در برابر hardcoded literals engine پیش از enforce کردن OD-06.

## G. طبقه‌بندی و توصیهٔ نهایی

| تصمیم | طبقه‌بندی | دلیل |
|---|---|---|
| OD-01 | NEEDS_MORE_EVIDENCE | کد EPS وجود دارد، اما approved identity، period basis و تعریف TTM/نسخه‌ها برای انتخاب امن موجود نیست. |
| OD-02 | NEEDS_MORE_EVIDENCE | market date/source وجود دارد؛ timestamp انتشار/availability و provider correction semantics نیامده است. |
| OD-03 | READY_FOR_OWNER_DECISION | مالک می‌تواند سطح پذیرش policy را انتخاب کند؛ actual historical evidence مستقل و اثبات‌نشده است. |
| OD-04 | READY_FOR_OWNER_DECISION | گزینهٔ امن deferred/inactive یا خارج از V1 قابل انتخاب است؛ تصویب formula مشخص تا evidence و source ندارد. |
| OD-05 | READY_FOR_OWNER_DECISION | شکاف تولیدی و دو مسیر EXIT-004 روشن‌اند؛ انتخاب مسیر به اولویت/دامنهٔ عملیاتی مالک مربوط است. |
| OD-06 | NEEDS_MORE_EVIDENCE | R8 قاعدهٔ کلی output-affecting را تثبیت می‌کند، اما inventory و taxonomy اجرایی برای material و metadata-only موجود نیست. |

«آمادهٔ تصمیم» فقط امکان انتخاب policy/scope را می‌رساند؛ نه پیاده‌سازی، وجود داده، تأیید مدل یا پذیرش Stage 7. هیچ status رسمی تغییر نکرده و هیچ تصمیم OD به‌جای مالک ثبت نشده است.

## محدوده و کنترل تغییر

فقط فایل stage7/STAGE7_S0_DISCOVERY_REPORT_V1.md در پاسخ به این prompt ایجاد شد. هیچ کد، تست، تنظیم، schema، migration، Master Packet یا status رسمی Task ویرایش نشد؛ هیچ تست/مهاجرت/برنامه‌ای اجرا نشد و هیچ پایگاه عملیاتی بررسی نشد. شاخه و HEAD مبنا در زمان شروع: master, 728fdd2baa59bb9cb15bcf68146b938746bb9e10؛ worktree از قبل prompt.md تغییریافته داشت و آن تغییر حفظ شد.


## Addendum — S3-A / OD-01 source and local-database evidence refresh (2026-12-15)

A targeted source review was performed after the owner supplied the read-only configured-local-database inventory in `temp.md`.

### EPS identity

- `src/scripts/seed_data.py::BASE_FINANCIAL_METRICS` contains a generic `EPS` metric with `value_type=PER_SHARE_IRR`, `category=INCOME_STATEMENT`, and `flow_or_stock=FLOW`. This is a seed/catalog candidate only. It does not define attributable vs consolidated profit, basic vs diluted EPS, weighted-average share basis, source mapping, approval state, or historical restatement/comparative selection.
- `src/models/canonical.py::CanonicalFinancialFact` can link a fact to `metric_id`, `period_id`, `report_version_id`, dimensions, `temporal_type`, and `duration_basis`. `CanonicalReportVersion` carries publication time, audited/restated flags, source/revision identity and supersession linkage. These structures provide generic storage and report-vintage metadata; they do not themselves approve the EPS semantic mapping.
- `src/forecast/canonical_adapter.py::STAGE5_METRIC_KEYS` includes only REVENUE, OPERATING_PROFIT, NET_PROFIT and TOTAL_EQUITY; EPS is not a bound Stage 5 canonical input. The generic canonical fact reader is not an EPS-specific selection/aggregation contract.
- The local configured SQLite inventory in `temp.md` reports zero rows in canonical report/version/fact/provenance tables. Thus there is no installed local canonical EPS observation, source mapping or period example to validate. The eight `financial_metrics` rows are not themselves proof that an EPS fact is populated or approved.
- The canonical period model supports Jalali INSTANT/DURATION periods; DURATION facts carry YTD or STANDALONE. The physical design states TTM is runtime-only, not a source-period row. No approved rule currently specifies how Stage 7 must build TTM from EPS facts, resolve comparative facts, or prevent mixing YTD and standalone values.

### S3-A disposition

OD-01 remains **NOT READY FOR DECISION** and S3-A remains **BLOCKED**. No EPS mapping, TTM formula, comparative policy, or restatement preference is inferred from the generic seed metric or schema capability. The minimum evidence needed to reopen S3-A is a real approved EPS mapping/source identity, a representative source-backed canonical fact or workbook with report-version/publication evidence, and an owner-approved semantic distinction for EPS type and period basis. If the owner cannot provide source-backed data, OD-01 option C (defer) is the only evidence-consistent outcome; do not fabricate a new contract or implement EPS selection against empty canonical tables.
