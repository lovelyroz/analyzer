# Task 026 — بستن شکاف یکپارچگی Canonical Forecast و بررسی مرز دوره سهام (G9 + G6)

## هدف مأموریت

در پروژه `D:\winprojects\analyzer` دو کار را پیش ببر:

**اولویت اول — G9:** ایجاد تست یکپارچه واقعی که مسیر زیر را با Queryهای واقعی دیتابیس آزمایش کند:

`Canonical SQL Query → Canonical Adapter → Forecast Service`

**اولویت دوم — G6:** بررسی کامل وابستگی محاسبه سهام وزنی Canonical به `FinancialPeriod` قدیمی و تعیین اینکه آیا این وابستگی با قرارداد فعلی قابل قبول است یا به اصلاح نیاز دارد.

این مأموریت ادامه مستقیم Task 022 و Task 023/024 است. اصلاحات قبلی را دوباره انجام نده.

## وضعیت قطعی و تصمیم‌های قبلی

این تصمیم‌ها تثبیت‌شده هستند و نباید دوباره طراحی یا زیر سؤال برده شوند:

1. دامنه فعلی فقط صنعت `BANK` است.
2. مسیر Canonical در Forecast اختیاری است و مسیر Legacy باید به‌عنوان پیش‌فرض باقی بماند.
3. Canonical-to-Legacy dual-write ممنوع است.
4. Canonical integer value، Jalali period، `INSTANT/DURATION` و شناسه مستقل report version دارد.
5. تبدیل واحد، ارز و مقیاس به IRR فقط با mapping تأییدشده مجاز است؛ هیچ ضریب یا نگاشت مالی را حدس نزن.
6. `ZERO_FALLBACK` تا زمان تصویب سیاست مشخص باید fail-closed بماند.
7. مشتق‌سازی runtime-only از YTD به quarter فقط در زنجیره صریحاً مجاز `ADDITIVE_YTD` و دوره‌های پشتیبانی‌شده مجاز است؛ مقدار مشتق‌شده در دیتابیس ذخیره نمی‌شود.
8. گزارش‌های قدیمی ممکن است از کد عقب باشند. کد و تست‌های فعلی معیار اصلی هستند.
9. تست‌ها را مالک پروژه اجرا می‌کند؛ تو حق اجرای تست یا اسکریپت نداری.

## اسناد و فایل‌های اولیه

ابتدا این فایل‌ها را از نسخه فعلی workspace بررسی کن:

1. `database/reports/DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md`
2. `database/reports/DB_TEST_003_CANONICAL_FORECAST_READ_CONTRACT.md`
3. `database/reports/DB_TEST_003_EXCEL_DOWNSTREAM_INTEGRATION.md`
4. `src/forecast/canonical_queries.py`
5. `src/forecast/canonical_adapter.py`
6. `src/forecast/service.py`
7. `src/forecast/schema.py`
8. `src/forecast/queries.py`
9. `src/models/canonical.py`
10. `src/models/period.py`
11. `src/models/report.py`
12. `src/tests/test_canonical_queries.py`
13. `src/tests/test_canonical_stage5_adapter.py`
14. `src/tests/test_stage5_forecast.py`
15. تست‌های موجود مربوط به Canonical Share History و Weighted Shares.

اگر فایل دیگری لازم است، فقط پس از اعلام مسیر دقیق و دلیل فنی آن را بررسی کن. از جست‌وجوی گسترده و بی‌هدف در کل مخزن خودداری کن.

---

# بخش A — G9: تست یکپارچه واقعی Canonical Query تا Forecast Service

## هدف

تست‌های فعلی بخشی از Adapter و Service را پوشش می‌دهند، اما هنوز یک تست واحد و مستقل نداریم که Query واقعی دیتابیس، Adapter واقعی و dispatch واقعی Forecast Service را به هم متصل کند.

این تست باید در دیتابیس موقت و با داده‌های مصنوعی اجراشدنی باشد و هیچ وابستگی به دیتابیس واقعی پروژه نداشته باشد.

## الزامات فنی

### A1. بررسی مسیر واقعی

قبل از کدنویسی، این مسیرها را از روی کد فعلی مشخص کن:

1. نقطه ورود `generate_forecast()`.
2. شرط dispatch به مسیر Canonical.
3. تابع واقعی خواندن Canonical facts.
4. منطق فیلتر Point-in-Time.
5. منطق اولویت نسخه‌ها و fail-closed tie.
6. ساخت DTO و انتقال آن به Adapter.
7. ساخت `ForecastInputRef` و provenance.
8. مسیر خواندن Canonical weighted shares.
9. هر وابستگی واقعی به `FinancialPeriod` قدیمی.
10. نقطه‌ای که داده نهایی به Forecast Engine تحویل می‌شود.

هیچ‌کدام از Queryهای اصلی Canonical یا Adapter را در تست mock نکن.

### A2. دیتابیس تست

یک fixture مستقل با دیتابیس موقت بساز:

- استفاده از SQLite موقت یا in-memory مطابق الگوی موجود پروژه.
- ساخت جدول‌های لازم با روش fixture موجود پروژه.
- استفاده از داده‌های مصنوعی و محدود به همان تست.
- هیچ اتصال یا دسترسی به `tehran_stock.db` یا دیتابیس عملیاتی انجام نشود.
- هیچ Migration روی دیتابیس واقعی یا staging اجرا نشود.
- اگر fixture موجود پروژه از روش دیگری استفاده می‌کند، همان روش را حفظ کن.

### A3. تست اصلی End-to-End

یک سناریوی موفق ایجاد کن که:

1. داده Canonical مالی را واقعاً در جدول‌های مربوطه درج کند.
2. داده report version و publication datetime معتبر داشته باشد.
3. حداقل چند دوره مالی معتبر داشته باشد تا ترتیب زمانی و PIT قابل بررسی باشد.
4. Metric binding را به‌صورت صریح و با مقادیر fixture کنترل‌شده فراهم کند.
5. `generate_forecast()` واقعی را با canonical bindings فراخوانی کند.
6. Queryهای واقعی Canonical اجرا شوند.
7. Adapter واقعی DTO را بسازد.
8. Service واقعی مسیر Canonical را طی کند.
9. خروجی و `input_refs` نهایی در مرز تحویل به Forecast Engine قابل مشاهده و بررسی باشند.

برای جلوگیری از وابستگی غیرضروری به الگوریتم‌های محاسباتی Forecast Engine، می‌توانی فقط خود `ForecastEngine.generate_forecast` را در مرز نهایی stub کنی و آرگومان‌های ورودی آن را ثبت کنی.

اما این موارد نباید mock شوند:

- `load_stage5_input`
- Canonical SQL Query
- Canonical fact selection
- Adapter
- Service dispatch

### A4. تست Point-in-Time

حداقل این موارد را اثبات کن:

- نسخه منتشرشده بعد از cutoff وارد خروجی نشود.
- نسخه منتشرشده تا cutoff قابل انتخاب باشد.
- اولویت audit/restatement مطابق قرارداد فعلی رعایت شود.
- tie حل‌نشده به‌صورت fail-closed رد شود.
- هیچ نسخه آینده‌ای از طریق Adapter یا Service به Forecast نرسد.

### A5. تست provenance

اثبات کن:

- منابع مالی Canonical با `canonical_financial_facts` مشخص شوند.
- منابع مشتق‌شده Canonical با `derived_from_canonical_financial_facts` مشخص شوند.
- شناسه نسخه Canonical به‌اشتباه به‌عنوان شناسه Legacy گزارش نشود.
- publication datetime و lineage قابل ردیابی باقی بمانند.
- `canonical_share_history` از منابع مالی تفکیک شود.
- هیچ provenance مربوط به Legacy به‌اشتباه به داده Canonical نسبت داده نشود.

### A6. تست عدم fallback به Legacy

در مسیر Canonical، خواندن مالی از این مسیرها باید در تست غیرممکن و قابل اثبات باشد:

- `load_financial_facts`
- `load_financial_fact_periods`
- سایر مسیرهای Legacy که واقعاً داده مالی را برای Stage 5 می‌خوانند.

در تست، این توابع را به failure تبدیل کن تا هرگونه fallback ناخواسته آشکار شود.

مسیر Legacy پیش‌فرض را هم با یک regression assertion حفظ کن؛ این کار نباید رفتار قدیمی را خراب کند.

### A7. تست خطا و fail-closed

حداقل موارد زیر را پوشش بده:

- نبود Canonical fact.
- نبود binding لازم.
- company mismatch.
- version tie حل‌نشده.
- انتشار پس از cutoff.
- `ZERO_FALLBACK`.
- provenance ناقص یا ناسازگار، در صورت وجود چنین guardی در قرارداد.
- خطا در خواندن Canonical نباید به Legacy fallback منجر شود.

تست‌ها باید رفتار واقعی قرارداد را اثبات کنند؛ assertionها را برای سبزشدن مصنوعی ضعیف یا حذف نکن.

---

# بخش B — G6: بررسی وابستگی Weighted Shares به FinancialPeriod قدیمی

## هدف

در مسیر Canonical، داده‌های مالی و share history از مدل‌های Canonical خوانده می‌شوند، اما تعیین target-period window برای محاسبه weighted shares هنوز به یک `FinancialPeriod` قدیمی وابسته است.

قبل از هر تغییر، مشخص کن آیا این وابستگی یک قرارداد معتبر بین caller و service است یا یک ناسازگاری پنهان میان دو مدل دوره‌ای.

## بررسی‌های الزامی

1. تمام callerهای `generate_forecast()` را شناسایی کن.
2. مشخص کن `financial_period_id` یا ورودی مشابه از کجا تأمین می‌شود.
3. بررسی کن caller در حالت Canonical چه تضمینی درباره تطابق دوره Legacy با دوره Canonical دارد.
4. بررسی کن آیا Legacy `FinancialPeriod` ممکن است وجود نداشته باشد، قدیمی باشد یا با Jalali period Canonical اختلاف داشته باشد.
5. بررسی کن window محاسبه weighted shares دقیقاً بر اساس چه تاریخ‌هایی ساخته می‌شود.
6. بررسی کن مرز ابتدا و انتهای دوره، fiscal year start، leap/Jalali calendar و روزهای دوره چگونه مدیریت می‌شوند.
7. مشخص کن اگر target period در Legacy وجود نداشته باشد یا اشتباه باشد، نتیجه چه خواهد شد.
8. بررسی کن آیا استفاده از `FinancialPeriod` در این بخش فقط یک ورودی compatibility است یا به‌طور پنهان semantics دوره Canonical را تعیین می‌کند.

## تصمیم اجرایی

اگر کد و callerها ثابت می‌کنند که Legacy `FinancialPeriod` در همه مسیرهای معتبر یک ورودی تضمین‌شده و سازگار است، فعلاً API را تغییر نده؛ این تضمین را با تست روشن و دقیق ثبت کن.

اگر چنین تضمینی وجود ندارد:

- یک طراحی حداقلی پیشنهاد کن که target period از ورودی صریح Canonical/Jalali قابل تعیین باشد.
- سازگاری callerهای Legacy حفظ شود.
- هیچ تبدیل تقویمی دست‌ساز یا مقایسه مستقیم Gregorian و Jalali انجام نشود.
- از utility مشترک `src/core/jalali.py` استفاده شود.
- هیچ تغییر schema یا migration انجام نشود مگر اینکه ضرورت آن با شواهد کد ثابت شود.

**مهم:** اگر برای تصمیم نهایی به mapping یا سیاست تأییدنشده مالی نیاز است، پیاده‌سازی را متوقف کن و دقیقاً همان تصمیم را گزارش بده. چیزی را حدس نزن.

---

# بخش C — محدوده تغییرات مجاز

تغییرات مجاز در این مأموریت:

- افزودن تست یکپارچه جدید در `src/tests/`.
- اصلاح fixtureهای تست در صورت ضرورت.
- اصلاح کوچک و دقیق production code فقط اگر تست یکپارچه یک نقص قطعی و مستقل از تصمیم‌های مالی G1/G2 را ثابت کند.
- اصلاحات کوچک G6 فقط در صورت اثبات ناسازگاری و داشتن راه‌حل سازگار با تمام callerهای موجود.

تغییر production code باید:
- کوچک و محدود باشد.
- رفتار Legacy را حفظ کند.
- رفتار Canonical را بدون approval جدید توسعه ندهد.
- به هیچ mapping یا ضریب تبدیل جدید متکی نباشد.
- با تست regression مناسب همراه باشد.

اگر نقصی به G1 یا G2 یا تصمیم تجاری/مالی وابسته است، آن را پیاده‌سازی نکن؛ دقیق گزارش کن.

## فایل‌های احتمالی

فقط در صورت ضرورت واقعی:

- `src/forecast/canonical_queries.py`
- `src/forecast/canonical_adapter.py`
- `src/forecast/service.py`
- `src/forecast/schema.py`
- `src/forecast/queries.py`
- `src/tests/test_canonical_queries.py`
- `src/tests/test_canonical_stage5_adapter.py`
- `src/tests/test_stage5_forecast.py`
- یک فایل تست یکپارچه جدید مانند `src/tests/test_canonical_forecast_service_integration.py`
- fixtureهای موجود Canonical و Share History

برای هر فایل خارج از این فهرست، قبل از تغییر، مسیر و دلیل دقیق نیاز را در گزارش نهایی اعلام کن.

---

# محدودیت‌های قطعی

1. هیچ تستی اجرا نکن؛ حتی تست جدید.
2. هیچ اسکریپت، برنامه، lint، benchmark یا فرمان تست اجرا نکن.
3. هیچ دیتابیس واقعی یا staging را باز، بازرسی یا تغییر نده.
4. هیچ Migration نساز یا اجرا نکن.
5. هیچ schema یا ORM تغییر نده مگر ضرورت آن ثابت شود و قبل از آن در گزارش اعلام کنی؛ به‌صورت پیش‌فرض این کار خارج از مأموریت است.
6. هیچ Git command یا عملیات GitHub انجام نده.
7. هیچ commit، push، pull یا branch operation انجام نده.
8. هیچ task status یا dashboard را تغییر نده.
9. این فایل‌ها را تغییر نده:
   - `WORKFLOW_RULES.md`
   - `index.md`
   - `reply.md`
   - `zErrors.md`
   - `temp.md`
   - `STAGE7_MASTER_WORKING_PACKET.md`
   - `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
   - هر گزارش قراردادی Task 022/023/024
10. هیچ mapping مالی، تبدیل واحد، Metric ID، EPS attribution یا approval را اختراع نکن.
11. هیچ رفتار تستی را با حذف assertion یا mock کردن Query اصلی پنهان نکن.
12. مسیر Legacy را حذف یا به‌صورت پیش‌فرض تغییر نده.
13. کد یا فایل غیرمرتبط را برای پاک‌سازی یا refactor تغییر نده.

---

# نحوه انجام کار

- ابتدا وضعیت واقعی workspace را بررسی کن.
- تغییرات Task 023/024 را حفظ کن؛ آن‌ها را revert یا بازنویسی نکن.
- ابتدا A1 و B را بررسی کن، سپس تست یکپارچه G9 را بساز.
- G6 را با بررسی callerها و تست‌های مرتبط تحلیل کن.
- اگر برای تکمیل G9 مانع فنی غیرمنتظره‌ای وجود دارد، کارهای مستقل را ادامه بده و مانع را دقیق ثبت کن.
- هیچ تستی اجرا نکن؛ مالک پروژه آن را اجرا خواهد کرد.
- از تغییرات کوچک و متمرکز استفاده کن.

## خروجی نهایی الزامی

در پایان گزارش بده:

### 1. G9
- مسیر واقعی Query → Adapter → Service.
- تست‌های جدید و سناریوهای پوشش داده‌شده.
- کدام اجزا واقعی‌اند و کدام مرزها stub شده‌اند.
- اثبات اجرای Query واقعی و عدم fallback به Legacy.
- هر نقصی که در کد کشف شده و اصلاح شده است.

### 2. G6
- تمام callerهای بررسی‌شده.
- منبع target-period.
- تضمین یا عدم تضمین سازگاری Legacy و Canonical.
- تصمیم فنی و دلیل آن.
- تغییر انجام‌شده یا دلیل توقف تغییر.

### 3. فایل‌های تغییرکرده
مسیر دقیق تمام فایل‌های تغییرکرده و علت هر تغییر را فهرست کن.

### 4. تست‌های اجرا نشده
نام دقیق تمام تست‌هایی را که مالک باید اجرا کند، مشخص کن. ادعا نکن تستی pass شده است.

### 5. موانع باقی‌مانده
G1 و G2 را جداگانه مشخص کن و هیچ‌کدام را با فرض یا مقدار ساختگی حل‌شده اعلام نکن.

### 6. کنترل محدودیت‌ها
صریحاً تأیید کن:
- هیچ تستی اجرا نکردی.
- هیچ دیتابیس عملیاتی را باز یا تغییر ندادی.
- هیچ Migration اجرا نکردی.
- هیچ Git operation انجام ندادی.
- هیچ فایل محافظت‌شده یا master packet را تغییر ندادی.

فایل‌های اصلاح‌شده را مستقیماً در همان مسیرهای workspace ذخیره کن. فایل‌های جدید را نیز در مسیر مناسب پروژه بساز. نیازی به تغییر GitHub یا ایجاد commit نیست؛ مالک پروژه تغییرات را بررسی و از طریق GitHub Desktop مدیریت می‌کند.