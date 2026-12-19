# Stage 7 — Package 5: Valuation Boundary Hardening

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Package date: 2026-12-19  
Official parent Task: **038 · S7-PLAN-004 — Final Valuation Engine Review (PARTIAL)**  
Supporting test Task: **021 · S7-TEST-005 — OA1 tests (OPEN; do not change status)**

## مأموریت

این بار فقط ممیزی و توقف مستنداتی نمی‌خواهم. یک بستهٔ فنی واقعی برای ادامهٔ Task 038 اجرا کن: مرزهای ورودی/خروجی Valuation و handoff موجود Stage 7→9 را به‌صورت adversarial بررسی کن، نقص‌های اجرایی مستقل و قابل اثبات را اصلاح کن و برای هر اصلاح regression test اضافه کن.

هدف، سخت‌سازی correctness و fail-closed behavior در قراردادهای موجود است؛ نه طراحی قابلیت جدید. Task 038 پس از این بسته همچنان PARTIAL می‌ماند مگر اینکه تمام dependencyهای رسمی آن با شواهد مستقل رفع شده باشند. این بسته مجوز بستن Task 038، Task 021 یا هیچ Task دیگری نیست.

## مرجع‌های الزامی

ابتدا این اسناد را بخوان:

1. `WORKFLOW_RULES.md`
2. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
3. `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
4. `stage7/STAGE7_WAVE_REPORT.md`
5. `07_Stage7_Valuation.md`

Master Packet مرجع یگانهٔ Task/AC/dependency/status است. اگر بین این prompt و Master Packet تعارضی دیدی، Master Packet و Rule Register مقدم‌اند؛ مورد تعارض را گزارش کن و از محدودهٔ ممنوع عبور نکن.

## محدودهٔ فنی مجاز

فایل‌های زیر را بررسی کن؛ در صورت نیاز به فایل دیگری، قبل از بازکردن آن، مسیر و دلیل را در ابتدای `reply.md` ثبت کن:

**Core**
- `src/valuation/engine.py`
- `src/valuation/service.py`
- `src/valuation/schema.py`
- `src/valuation/models.py`
- `src/valuation/parameters.py`
- `src/forecast/schema.py`
- `src/decision/service.py`
- `src/decision/engine.py`

**Regression**
- `src/tests/test_stage7_valuation.py`
- `src/tests/test_stage789_service_interface.py`
- تست‌های مستقیم valuation/decision که با همین قراردادها مرتبط‌اند؛ فقط پس از ثبت مسیر و دلیل.

## Workstream A — ValuationEngine input contract

تمام ورودی‌های عمومی `ValuationEngine.calculate_valuation` را از نظر این موارد بررسی کن:

- identity شرکت و دورهٔ Forecast و سازگاری آن با درخواست؛
- نوع، دامنه و رفتار ورودی‌های عددی، None، NaN، ±inf و مقادیر خارج از محدودهٔ float؛
- رفتار collectionها و mappingهای اختیاری و دادهٔ malformed؛
- probability evidence و scenario multiple adjustment؛
- forecast input refs، availability timestamp و cutoff؛
- parameter registry، explicit version و as-of selection؛
- عدم نشت یا alias شدن mutable data به خروجی/metadata؛
- خروجی‌های finite، deterministic و قابل serialize در قرارداد موجود.

برای هر مورد، سه حالت را تفکیک کن: رفتار صحیح و پوشش‌داده‌شده، رفتار صحیح ولی فاقد regression، و نقص واقعی. صرف نبود تست را bug تلقی نکن.

## Workstream B — Stage 7 service / Stage 9 handoff

مرزهای موجود را بررسی کن، نه یک coordinator جدید:

- انتخاب قیمت مجاز تا تاریخ جلالی تحلیل و گزارش تاریخ واقعی مشاهده؛
- رد قیمت آینده یا نبود قیمت eligible؛
- propagation هویت شرکت/دوره و cutoff؛
- انتقال نتیجهٔ واقعی Valuation به Decision؛
- رفتار در برابر Fundamental/Market با identity ناسازگار یا evidence ناکافی؛
- خطاها و جلوگیری از اجرای downstream در نبود ورودی لازم؛
- حفظ Rule R-05: هیچ خروجی محاسباتی/تحلیلی در جداول DB persist نشود.

تست‌های موجود `test_stage789_service_interface.py` مسیر تولیدی کامل Stage 3/4/5/8 را اثبات نمی‌کنند. در گزارش هیچ‌وقت این تست‌ها را E2E واقعی کل برنامه ننام.

## Workstream C — اصلاح و regression

- هر نقصی را اصلاح کن که از قرارداد مصوب فعلی و کد موجود به‌طور قطعی قابل اثبات باشد و برای رفعش به تصمیم مالک، دادهٔ واقعی، mapping جدید یا قرارداد جدید نیاز نباشد.
- برای هر fix حداقل یک regression test هدفمند اضافه کن که قبل از fix شکست می‌خورد و بعد از fix باید پاس شود.
- اگر تست موجود کافی است، تست تکراری نساز؛ به آن ارجاع بده.
- در صورت نیاز، تست‌های property/boundary را با ورودی‌های deterministic و مستقل اضافه کن؛ از fuzz تصادفی و flaky test استفاده نکن.
- تغییرات را به صورت یک بستهٔ منسجم انجام بده، نه فهرستی از refactorهای ظاهری.
- اگر هیچ نقص مستقلی پیدا نشد، کد را صرفاً برای نمایش فعالیت تغییر نده؛ در عوض ماتریس کامل پوشش و دقیق‌ترین blocker را تحویل بده.

## محدودیت‌های سخت — هیچ‌کدام قابل نقض نیست

1. **فرمول‌ها، آستانه‌ها، وزن‌ها، precision، قواعد گردکردن، Target P/E، benchmark policy و معانی خروجی را تغییر نده.**
2. Industry P/E را وارد مسیر فعال valuation/relative assessment نکن.
3. historical P/E عددی بدون provenance را معتبر نکن؛ ادعای PIT/full PIT نساز.
4. EPS را دوباره محاسبه یا از دادهٔ خام استخراج نکن؛ mapping یا period policy جدید نساز.
5. برای OA1.5، latest-complete fallback یا historical P/E selector پیاده‌سازی نکن؛ Taskهای 022/023/024/027 همچنان gate دارند.
6. برای OD-03، effective-date evidence، vintage یا calibration جعلی نساز و parameter date را backdate نکن.
7. برای OD-05، coordinator، UI flow یا Session/transaction owner جدید نساز؛ تصمیم مالک هنوز gate است.
8. Taskهای DONE را باز نکن و status/AC/dependency هیچ Taskی را تغییر نده.
9. Master Packet و `WORKFLOW_RULES.md` را ویرایش نکن.
10. migration یا تغییر schema/database انجام نده.
11. تست اجرا نکن؛ اجرای تست با مالک است. فقط تست‌های جدید و فرمان دقیق را تحویل بده.
12. Git command، commit، push، merge یا branch operation اجرا نکن.
13. از mock برای اثبات production E2E استفاده نکن.
14. فایل‌های خارج از محدوده را صرفاً برای جست‌وجوی گسترده باز نکن؛ دلیل هر فایل اضافی باید در report ثبت شود.

## مستندسازی

- کد و regression testها را مستقیم در working tree اصلاح کن.
- `reply.md` را با گزارش کامل این بسته جایگزین/به‌روز کن؛ گزارش S5-FU قبلی را در صورت نیاز به تاریخچه حفظ کن و آن را حذف نکن.
- اگر کد تغییر کرد، یک خلاصهٔ کوتاه و factual به انتهای بخش Completed Waves در `stage7/STAGE7_WAVE_REPORT.md` اضافه کن؛ آن را به‌عنوان **Package 5 / continuation of Task 038** ثبت کن، نه Wave ID یا Task جدید.
- Wave Plan را فقط اگر gate/ترتیب رسمی واقعاً تغییر کرده باشد اصلاح کن؛ در این بسته انتظار تغییر gate رسمی نداریم.
- Master Packet را تغییر نده؛ پس از دریافت گزارش و اجرای تست توسط مالک، ChatGPT شواهد را با Master Packet reconcile می‌کند.
- هیچ نتیجهٔ تستی را PASS اعلام نکن؛ چون تو تست اجرا نمی‌کنی.

## خروجی الزامی در reply.md

### 1. Scope and official status
- Task 038 و Task 021: وضعیت قبل/بعد؛ باید بدون تغییر بماند.
- dependencyهایی که مانع بسته‌شدن نهایی 038 هستند.
- فهرست دقیق فایل‌های بررسی‌شده و دلیل هر فایل اضافی.

### 2. Coverage matrix
برای هر گروه از Workstream A و B جدول بده:
- contract/invariant؛
- source function؛
- existing test(s)؛
- gap یا defect؛
- اقدام انجام‌شده یا دلیل عدم اقدام.

### 3. Code changes
برای هر فایل:
- نقص دقیق و شرایط بازتولید؛
- تغییر انجام‌شده؛
- چرا با قرارداد فعلی سازگار است؛
- AC/بخش Task 038 که پشتیبانی می‌کند؛
- دلیل اینکه فرمول یا رفتار مالی تغییر نکرده است.

### 4. Regression tests
- نام دقیق هر تست جدید/اصلاح‌شده؛
- رفتار قبل/بعد مورد انتظار؛
- تست‌های موجودی که پوشش را تکمیل می‌کنند؛
- فرمان‌های PowerShell دقیق برای اجرای مالک.

### 5. Residual blockers
OD-03، OD-05، Taskهای 022/023/024/027 و هر dependency حل‌نشده را فقط در حد اثر واقعی این بسته فهرست کن. آن‌ها را با hardening مستقل مخلوط نکن.

### 6. Change-control statement
صریحاً تأیید کن:
- هیچ Task/AC/status تغییر نکرد؛
- Master Packet و WORKFLOW_RULES تغییر نکرد؛
- هیچ تست، migration، DB یا Git command اجرا نشد؛
- هیچ فرمول/پارامتر/threshold/financial policy تغییر نکرد.

## معیار موفقیت این بسته

این بسته زمانی خروجی باارزش دارد که یا:
1. یک یا چند نقص مستقل واقعی را با fix و regression test اصلاح کرده باشد؛ یا
2. یک coverage matrix کامل و مستند تحویل دهد که نشان دهد چرا هیچ fix مستقلی باقی نمانده است.

گزارش کلی مثل «همه‌چیز بررسی شد و کاری ممکن نبود» قابل قبول نیست. باید هر invariant مهم را به تابع و تست مشخص وصل کنی. هیچ فعالیت ساختگی، refactor بی‌دلیل یا تغییر سیاست مالی پذیرفته نیست.

**نکتهٔ اجرایی:** این بسته ادامهٔ فنی Task 038 است؛ یک کار واقعی و محدود برای جلو بردن Stage 7، نه تلاشی برای دور زدن Gateهای OD-03/OD-05 یا بستن Stage 7.
