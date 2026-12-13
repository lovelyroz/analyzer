# DB-DES-003 — قرارداد منطقی Report / FinancialPeriod و داده‌های چنددوره‌ای

**وضعیت: PARTIAL — قرارداد منطقی یکپارچه شده؛ تطبیق کامل با شواهد و اجرای فیزیکی باقی است.**

## 1. هدف و مرز

این سند قرارداد منطقی دورهٔ مالی و اتصال آن به Report، ReportVersion و FinancialFact را یکپارچه می‌کند. مبنای آن:
- قرارداد FinancialPeriod و Report/ReportVersion در `12_Database_Architecture_V1.1.md`
- گزارش ممیزی ساختار زمانی چهار workbook در `database/reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md`
- تصمیم‌های ثبت‌شدهٔ مالک دربارهٔ تقویم جلالی، YTD، standalone، comparative، نسخه‌های اصلاحی و PIT.

این سند گزارش ممیزی را به‌عنوان منبع شواهد می‌خواند؛ ادعای دسترسی یا بازرسی مستقیم فعلی دستیار به فایل‌های XLSX ندارد. این قرارداد منطقی است و هیچ Physical Schema، ORM، migration، ingestion code یا داده‌ای را تغییر نمی‌دهد.

## 2. اصل محوری: دوره در سطح هر مقدار تعیین می‌شود

1. یک Report می‌تواند چند جدول مستقل و چند ساختار زمانی متفاوت داشته باشد.
2. یک ReportVersion می‌تواند مقادیر مربوط به چند FinancialPeriod را منتشر کند.
3. هر FinancialFact دقیقاً به دوره‌ای متصل می‌شود که همان مقدار واقعاً توصیف می‌کند؛ نه لزوماً دورهٔ اصلی گزارش.
4. عنوان گزارش، تاریخ انتشار، نام فایل، موقعیت ستون یا دورهٔ غالب workbook به‌تنهایی برای انتساب دوره کافی نیست.
5. Headerهای چندسطری/ادغام‌شده و سلسله‌مراتب جدول باید در سطح همان جدول و ستون تفسیر شوند. یک worksheet ممکن است هم‌زمان جدول مانده، جریان، نرخ، پیش‌بینی و مقایسه را در خود داشته باشد.
6. اگر دورهٔ یک مقدار موردنیاز یا معنای زمانی آن مبهم بماند، سیستم نباید حدس بزند؛ ابهام لازم برای پذیرش گزارش باید رفع شود و در غیر این صورت کل گزارش رد می‌شود.

## 3. هویت و ویژگی‌های FinancialPeriod

### 3.1 تقویم و تاریخ

- تقویم مرجع دوره‌های مالی CODAL در V1 جلالی است.
- تاریخ شروع و پایان با اجزای دقیق جلالی ثبت می‌شوند؛ SQL/Gregorian Date مرجع نهایی دوره نیست.
- تاریخ واقعی شروع سال مالی از منبع یا تقویم مالی معتبر همان شرکت تعیین می‌شود. شروع سال مالی را فروردین ۱ فرض نکنید.
- اگر عبارت منبع «از ابتدای سال مالی» است، تاریخ شروع فقط با تقویم مالی معتبر همان شرکت تعیین می‌شود.
- تاریخ پایان به‌تنهایی برای تعیین طول دوره یا YTD/standalone کافی نیست.

### 3.2 دورهٔ بازه‌ای در برابر نقطه‌ای

FinancialPeriod باید دو ماهیت زمانی را از هم متمایز کند:

| ماهیت | معنای زمانی | مثال | مقدارهای معمول |
|---|---|---|---|
| `DURATION` / دورهٔ بازه‌ای | بازه‌ای از تاریخ شروع تا تاریخ پایان | یک ماه، سه‌ماهه، شش‌ماهه، نه‌ماهه، سال مالی | درآمد، هزینه، جریان نقد، تولید/فروش طی دوره |
| `INSTANT` / دورهٔ نقطه‌ای | وضعیت در یک تاریخ مشخص | به تاریخ ۱۴۰۵/۰۶/۳۱ | دارایی، بدهی، حقوق مالکانه، مانده تسهیلات/سپرده، تعداد در یک تاریخ |

قواعد:
- برای `INSTANT`، تاریخ شروع و پایان هر دو همان تاریخ مشاهده‌اند؛ `months_length=0` است و FinancialFact متناظر فاقد `duration_basis` خواهد بود.
- برای `DURATION`، تاریخ شروع باید قبل یا مساوی تاریخ پایان باشد؛ `months_length` طول واقعی بازه را توصیف می‌کند؛ هر FinancialFact مربوط به DURATION که معنای تجمعی/مستقل برایش کاربرد دارد باید `duration_basis=YTD` یا `STANDALONE` داشته باشد.
- `period_type` باید ماهیت واقعی را نشان دهد؛ برای نقطهٔ زمانی `INSTANT` و برای بازه، طبقهٔ متناسب مانند `MONTH`, `QUARTER`, `SEMI_ANNUAL`, `NINE_MONTH`, `ANNUAL` یا طبقهٔ بازه‌ای کنترل‌شدهٔ دیگر.
- هویت منطقی دوره: شرکت + ماهیت دوره (`INSTANT` یا `DURATION`) + تاریخ دقیق شروع جلالی + تاریخ دقیق پایان جلالی.
- دو دوره با تاریخ پایان یکسان اما ماهیت/بازهٔ متفاوت، یک دوره محسوب نمی‌شوند.
- `fiscal_year` و `fiscal_quarter` بر اساس تقویم مالی همان شرکت تعیین می‌شوند؛ quarter فقط در صورت انتساب معتبر ۱ تا ۴ ثبت می‌شود.

### 3.3 Stock، Flow، Rate و Ratio

- اقلام مانده‌ای/وضعیتی (Stock) به دورهٔ `INSTANT` متصل می‌شوند، نه بازهٔ YTD.
- اقلام جریانی (Flow) به دورهٔ `DURATION` متصل می‌شوند.
- نرخ و نسبت (Rate/Ratio) می‌توانند بر اساس تعریف منبع نقطه‌ای یا بازه‌ای باشند؛ ماهیت آن‌ها از روی معنا و عنوان دقیق منبع تعیین می‌شود، نه حدس.
- جدول roll-forward ممکن است ماندهٔ افتتاحیه، تغییرات طی دوره و ماندهٔ اختتامیه داشته باشد: افتتاحیه و اختتامیه نقطه‌ای‌اند؛ تغییرات بازه‌ای است. عبارت‌های «ابتدای دوره/انتهای دوره» بدون تاریخ دقیق، به‌تنهایی برای ساخت دورهٔ دقیق کافی نیستند.
- `duration_basis` ویژگی هر FinancialFact بازه‌ای است، نه FinancialPeriod مشترک. برای INSTANT کاربرد ندارد. Rate/Ratio نیز طبق تعریف منبع temporal kind و basis خود را می‌گیرند.

## 4. YTD، standalone و TTM

1. YTD یعنی مقدار جریانی تجمعی از شروع واقعی سال مالی شرکت تا تاریخ پایان مشخص.
2. `duration_basis=YTD` فقط وقتی برای FinancialFact ثبت می‌شود که منبع یا ساختار معتبر دوره آن را پشتیبانی کند. از شمارهٔ فصل، عنوان «دوره منتهی به»، تاریخ انتشار یا ترتیب ستون‌ها به‌تنهایی YTD استنتاج نشود.
3. در الگوی رایج گزارش‌های تجمعی: Q1 سه‌ماهه، Q2 شش‌ماهه، Q3 نه‌ماهه و Q4 سالانه است؛ این الگو پیش‌فرض قطعی همهٔ شرکت‌ها نیست و باید با سال مالی و شواهد همان گزارش سازگار باشد.
4. اگر منبع مقدار مستقل یک فصل را صریحاً گزارش کند، آن مقدار یک ورودی منبع با دورهٔ همان فصل و `duration_basis=STANDALONE` است و می‌تواند ذخیره شود.
5. مقدار مستقل فصل که برنامه از تفاضل دو مقدار YTD محاسبه می‌کند، خروجی مشتق‌شده است و فقط در runtime تولید می‌شود؛ در DB ذخیره نمی‌شود.
6. تفاضل YTD فقط زمانی مجاز است که دوره‌ها در یک زنجیرهٔ مالی سازگار باشند: همان شرکت، سال مالی، Metric، واحد/مبنای اندازه‌گیری و Dimensionها؛ نسخه‌های گزارش نیز باید طبق سیاست انتخاب نسخه و PIT به‌طور سازگار انتخاب شده باشند. اگر هر کدام ناسازگار یا نامشخص باشد، مقدار مستقل محاسبه نمی‌شود.
7. `TTM) دورهٔ منبع نیست؛ پنجرهٔ تحلیلی مشتق‌شده است و فقط در runtime محاسبه می‌شود.
8. مقدار YTD منبع، مقدار مستقل منبع و مقدار مستقل محاسبه‌شده سه وضعیت متفاوت‌اند و نباید با هم مخلوط یا جایگزین یکدیگر شوند.

## 5. Report primary period و FinancialFact period

- هر Report یک دورهٔ اصلی اعلام‌شده دارد که دورهٔ گزارش/پرونده را معرفی می‌کند.
- این دورهٔ اصلی، جایگزین دورهٔ واقعی هر مقدار نیست.
- هر FinancialFact دقیقاً یک FinancialPeriod دارد. در یک گزارش شش‌ماهه، درآمد و هزینه ممکن است به دورهٔ شش‌ماهه متصل باشند و هرکدام `duration_basis=YTD` داشته باشند، درحالی‌که دارایی‌ها و بدهی‌ها به تاریخ پایان شش‌ماهه به‌صورت `INSTANT` متصل می‌شوند و basis ندارند.
- گزارش مقایسه‌ای ممکن است دوره‌های قبلی با طول متفاوت داشته باشد؛ هر ستون باید دورهٔ خودش را داشته باشد.
- برای هر مقدار، زمینهٔ منبع حداقل یکی از `PRIMARY`, `COMPARATIVE`, `UNKNOWN` است. `UNKNOWN) فقط به معنای نامشخص‌بودن نقش آن نسبت به دورهٔ اصلی است؛ هرگز جایگزین FinancialPeriod واقعی و حل‌نشده نمی‌شود.
- دورهٔ گزارش/مقدار از نام فایل، تاریخ انتشار، موقعیت ستون یا عنوان کلی workbook حدس زده نمی‌شود.

## 6. Comparative facts

1. مقدار مقایسه‌ای، داده‌ای است که ReportVersion فعلی منتشر کرده، حتی اگر دورهٔ مالی آن مربوط به سال قبل باشد.
2. هر مقدار مقایسه‌ای به همان ReportVersion منتشرکننده و FinancialPeriod واقعی که توصیف می‌کند متصل می‌شود.
3. دسترس‌پذیری PIT آن از تاریخ/زمان انتشار ReportVersion حاوی آن آغاز می‌شود، نه از تاریخ پایان دورهٔ مالی مقایسه‌ای.
4. مقدار مقایسه‌ای، مقدار primary گزارش قبلی را overwrite یا به‌صورت خودکار جایگزین نمی‌کند.
5. اگر دو مشاهدهٔ primary و comparative برای یک Metric و دوره وجود داشته باشند، دو مقدار اقتصادی قابل جمع نیستند؛ هر دو provenance جداگانه دارند.
6. مقایسه/تطبیق فقط وقتی مجاز است که Metric، واحد، ارز، Dimension، ماهیت زمانی (INSTANT/DURATION) و مبنای YTD/standalone سازگار باشند.
7. اختلاف دو مشاهده باید قابل ردیابی بماند؛ میانگین‌گیری، overwrite یا انتخاب بی‌سروصدای یکی ممنوع است.

## 7. اصلاحات و نسخه‌های گزارش

- اصلاحات/تجدید ارائهٔ یک گزارش، نسخهٔ جدید همان Report است؛ نه دورهٔ جدید و نه overwrite نسخهٔ قبلی.
- ستون/بخش «اصلاحات» به‌خودی‌خود دورهٔ مالی مستقل نیست. باید تشخیص داده شود که مقدار، delta اصلاحی است یا مقدار بازبیان‌شدهٔ کل دوره؛ این معنا به Mapping/ساختار جدول وابسته است.
- مقدار بازبیان‌شده برای همان دوره، همچنان به همان FinancialPeriod متصل است، اما ReportVersion منتشرکنندهٔ آن نسخهٔ جدید است.
- همهٔ نسخه‌ها immutable و حفظ می‌شوند؛ انتخاب نسخه فقط پس از اعمال PIT انجام می‌شود.

### 7.1 ترتیب انتخاب نسخه — قاعدهٔ مصوب مالک

ابتدا فقط نسخه‌هایی بررسی می‌شوند که زمان انتشار معتبر آن‌ها در یا پیش از PIT cutoff باشد. سپس رتبهٔ کیفیت به این ترتیب است:

1. حسابرسی‌شده و تجدید ارائه‌شده (`AUDITED + RESTATED`)
2. حسابرسی‌شده و اولیه (`AUDITED + ORIGINAL`)
3. حسابرسی‌نشده و تجدید ارائه‌شده (`UNAUDITED + RESTATED`)
4. حسابرسی‌نشده و اولیه (`UNAUDITED + ORIGINAL`)

- در رتبهٔ برابر، جدیدترین نسخه بر اساس تاریخ/زمان انتشار معتبر CODAL انتخاب می‌شود.
- تاریخ انتشار نامعتبر/مفقود با زمان ingestion یا download جایگزین نمی‌شود.
- وضعیت‌های حسابرسی و تجدید ارائه مستقل‌اند؛ هیچ‌کدام از روی جدیدتر بودن نسخه یا اختلاف مقدار حدس زده نمی‌شود.
- نسخه‌های دارای وضعیت `UNKNOWN) به‌صورت خودکار به یکی از چهار رتبه منتسب نمی‌شوند. اگر وضعیت نامعلوم مانع تعیین نسخهٔ برتر شود، انتخاب باید unresolved اعلام شود؛ سیستم نباید آن را به‌طور ضمنی کم‌اولویت یا پر‌اولویت فرض کند.
- اگر هیچ نسخه‌ای با رتبهٔ قابل تعیین وجود نداشته باشد، انتخاب خودکار متوقف می‌شود.
- همهٔ نسخه‌ها حفظ می‌شوند. انتخاب یک نسخه برای تحلیل، نسخه‌های دیگر را حذف یا بازنویسی نمی‌کند.

این ترتیب، تصمیم چهارمرحله‌ای مصوب مالک در 2026-11-11 را اجرا می‌کند و جایگزین هر متن قدیمی Architecture است که فقط AUDITED+RESTATED و UNAUDITED+ORIGINAL را به‌عنوان دو سطح تعریف کرده باشد.

## 8. PIT و زمان دسترس‌پذیری

- PIT cutoff قبل از رتبه‌بندی نسخه‌ها اعمال می‌شود.
- زمان انتشار ReportVersion، زمان دسترس‌پذیری هر Fact منتشرشده در آن نسخه است؛ تاریخ پایان FinancialPeriod زمان انتشار نیست.
- Comparative fact نیز فقط از تاریخ انتشار نسخه‌ای که آن را منتشر کرده در دسترس PIT است.
- نسخهٔ اصلاحی پس از cutoff نمی‌تواند در snapshot تاریخی پیش از انتشار وارد شود.
- زمان ingestion، زمان دانلود و تاریخ دورهٔ مالی جایگزین publication datetime نیستند.
- انتخاب نسخه باید برای هر Report به‌صورت یکپارچه انجام شود؛ نباید برای Metricهای مختلف یک Report نسخه‌های متفاوت همان Report انتخاب شوند.

## 9. شواهد ممیزی زمانی و محدودیت‌هایشان

گزارش `database/reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md` چهار workbook را توصیف می‌کند و این الگوهای مهم را ثبت کرده است:

- `fzar.xlsx`: یک جدول واحد شامل YTD قبلی، اصلاحات، YTD اصلاح‌شده، یک ماه، YTD جاری، YTD سال قبل و Forecast؛ گروه ستون‌ها و Measureها چندسطری‌اند.
- `fzar2.xlsx`: صورت سود و زیان با چند تاریخ مقایسه‌ای و صورت وضعیت مالی با تاریخ‌های نقطه‌ای؛ یک worksheet هم جریان و هم snapshot دارد.
- `samanBank.xlsx`: جفت تاریخ‌های مانده، دوره‌های شش‌ماهه، نرخ‌های متوسط، برآوردهای آینده و چندین جدول مستقل در یک worksheet.
- `cheshme.xlsx`: جدول‌های افتتاحیه/تغییرات/اختتامیه، مقادیر ماهانه و YTD، و برخی جدول‌ها با تاریخ‌های ناقص یا صرفاً context.

نتیجهٔ معماری: فرض «یک دوره برای کل Report/Workbook» نادرست است؛ تشخیص دوره باید محلی و در سطح جدول/ستون/مقدار باشد. این گزارش، شواهد طراحی است؛ مواردی که تاریخ شروع یا معنای دوره در منبع روشن نیست، با حدس تکمیل نمی‌شوند.

## 10. موارد ممنوع

- تبدیل تاریخ جلالی به Gregorian و استفاده از آن به‌عنوان مرجع دورهٔ مالی.
- فرض شروع همهٔ سال‌های مالی در فروردین ۱.
- فرض YTD یا standalone از روی Q1/Q2/Q3/Q4، «دوره منتهی به»، تاریخ انتشار یا موقعیت ستون بدون شواهد.
- تعمیم YTD به اقلام Stock/INSTANT.
- انتساب یک دوره به همهٔ جداول/ستون‌های یک Report.
- اتصال comparative fact به ReportVersion قدیمی‌تر به‌جای نسخه‌ای که واقعاً آن را منتشر کرده است.
- جایگزینی primary با comparative، یا جمع‌کردن primary و comparative.
- ذخیرهٔ standalone-quarter مشتق‌شده یا TTM به‌عنوان FinancialFact.
- انتخاب نسخهٔ گزارش بدون PIT، رتبهٔ مصوب و تاریخ انتشار معتبر.
- migration یا تبدیل خودکار تاریخ‌های موجود پیش از بررسی معنای آن‌ها.

## 11. اصلاحیه مالکیت temporal basis — 2026-11-18

تصمیم طراحی DB-DES-011 و ممیزی DB-AUD-016 اعمال شد: FinancialPeriod فقط تاریخ‌های واقعی جلالی، temporal kind و طبقه‌بندی دوره را نگهداری می‌کند. `is_ytd` از FinancialPeriod حذف شده است. هر FinancialFact از نوع DURATION که basis برایش کاربرد دارد، `duration_basis=YTD|STANDALONE` را در سطح خود نگهداری می‌کند؛ برای INSTANT این فیلد NULL/NOT_APPLICABLE است. این ویژگی بخشی از هویت FinancialPeriod نیست و نباید روی همه Factهای متصل به یک دوره تحمیل شود.

## 12. موارد باز و معیار بسته‌شدن DB-DES-003

1. DB-AUD-002 در Master Packet هنوز PARTIAL است؛ یافته‌های گزارش ممیزی باید در صورت نیاز با داده‌ها و مصرف‌کنندگان فعلی کد تطبیق داده شوند.
2. ساختار فیزیکی `FinancialPeriod` و قیدهای unique/check باید در مرحلهٔ Physical Schema بر اساس این قرارداد طراحی شوند؛ این سند نام قطعی جدول/ستون یا migration را تصویب نمی‌کند.
3. مدل عملیاتی نگهداری تقویم مالی شرکت‌ها و تغییر احتمالی آن در طول زمان باید پیش از پیاده‌سازی مشخص شود.
4. تشخیص دوره برای جدول‌هایی که فقط «ابتدای دوره/انتهای دوره» یا تاریخ ناقص دارند، باید با استاندارد منبع/پرسش از مالک حل شود؛ در غیر این صورت گزارش رد می‌شود.
5. رفتار نسخه‌های دارای audit/restatement status نامعلوم در حضور نسخه‌های رتبه‌بندی‌شده باید در selector اجرایی با حالت unresolved و دلیل قابل ممیزی پیاده شود.
6. تست‌های سازگاری YTD-differencing، comparative facts، PIT و Instant/Duration در DB-TEST-002/مرحلهٔ پیاده‌سازی طراحی و اجرا شوند.

**معیار پذیرش:** همهٔ قواعد منطقی این سند در Architecture منعکس شده باشند؛ تعارض چهارسطحی نسخه‌گزینی رفع شده باشد؛ گزارش‌های چندجدولی/چنددوره‌ای و تفاوت Stock/Flow قابل مدل‌سازی باشند؛ و هیچ مورد مبهمی با حدس حل نشود. با وجود اصلاح مالکیت temporal basis، سایر موارد باز این سند پابرجاست؛ تا زمان تطبیق کامل با DB-AUD-002 و تعیین قیدهای اجرایی، Task 008 PARTIAL باقی می‌ماند.

## منابع

- `12_Database_Architecture_V1.1.md` — قرارداد جاری FinancialPeriod، Report/ReportVersion، comparative و PIT.
- `database/reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md` — گزارش ممیزی ساختار زمانی چهار workbook.
- `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` — بخش‌های 3.2، 4.1، 4.2 و تصمیم مصوب نسخه‌گزینی.
- تصمیم مالک مورخ 2026-11-11 دربارهٔ ترتیب چهارسطحی حسابرسی/تجدید ارائه و رفع تساوی با جدیدترین زمان انتشار.

## 13. تطبیق نقش‌های زمانی در مسیرهای گزارش BANK — 2026-12-01

این تکمیل، قرارداد منطقی بالا را با شواهد گزارش فعالیت ماهانه و گزارش دوره‌ای بانک تطبیق می‌دهد؛ دامنهٔ BANK است و به صنایع دیگر تعمیم داده نمی‌شود.

| مفهوم منبع | Temporal kind و basis | Report/period context |
|---|---|---|
| درآمد/هزینه گزارش‌شده برای یک ماه مستقل | `DURATION` + `STANDALONE`، اگر بازهٔ همان ماه صریح باشد | هر مقدار به دورهٔ همان جدول/ستون متصل می‌شود. |
| جریان صریحاً تجمعی از شروع سال مالی تا تاریخ پایان | `DURATION` + `YTD` در همان Fact | شروع واقعی سال مالی از منبع/تقویم معتبر همان شرکت؛ نه شروع فرضی فروردین. |
| مبلغ/تعداد/مانده در تاریخ مشخص | `INSTANT` و بدون basis | تاریخ مشاهده همان‌قدر مهم است که عنوان Metric؛ برای هر تاریخ FinancialPeriod مناسب لازم است. |
| مقایسهٔ دورهٔ قبل در یک نسخهٔ جاری | temporal kind و basis واقعی دورهٔ مقایسه‌شده + context `COMPARATIVE` | Fact به ReportVersion منتشرکننده و دورهٔ مقایسه‌ای متصل است؛ انتشار نسخه، زمان آغاز دسترس‌پذیری PIT است. |
| Forecast/Plan عددی در بخش مجاز گزارش دوره‌ای | دوره/افق مستقل مندرج در header + نقش مقدار `FORECAST` یا `PLAN` | با Actual مخلوط نمی‌شود؛ متن پیش‌بینی بدون مقدار عددی، Fact نیست. |
| «ابتدای دوره»، «پایان دوره»، یا تاریخ ناقص | دوره فقط در صورت حل تاریخ دقیق از منبع معتبر | اگر لازم باشد و حل نشود، ingestion کل گزارش متوقف/رد می‌شود؛ UNKNOWN جای period واقعی را نمی‌گیرد. |

بنابراین یک ReportVersion مجاز است Facts با چند FinancialPeriod و چند temporal role داشته باشد: برای مثال INSTANT مانده‌های پایان دوره، DURATION/YTD جریان‌های تجمعی، Facts مقایسه‌ای منتشرشده در همان نسخه و Forecastهای دارای افق مشخص. Report primary period همچنان filing metadata است و به این Facts تحمیل نمی‌شود. Standalone quarter حاصل تفاضل YTD و TTM فقط runtime-derived می‌مانند.

تطبیق با شواهد BANK، قراردادهای مصوب YTD/INSTANT، comparative و PIT را از نظر منطقی پشتیبانی می‌کند؛ اما auditهای موجود بعضی ستون‌های Parsian را فقط بر مبنای ساختار Markdown یا annotation تفسیر می‌کنند و workbook در checkout فعلی موجود نیست. نگاشت خاصِ ستون‌های مبهم به دوره یا basis تصویب نمی‌شود.

**وضعیت DB-DES-003:** PARTIAL. منطق temporal نقش‌محور و چنددوره‌ای روشن است؛ remaining gateهای §12 (به‌خصوص کاربردکنندگان و قیود اجرایی، تقویم مالی، metadata ناقص، selector و آزمون پذیرش) همچنان لازم‌اند. این تکمیل هیچ ORM، schema، migration، کد، داده یا تستی را تغییر نمی‌دهد.

## 14. Current-source and physical-parity revalidation — 2026-12-13

The following crosswalk distinguishes the retained legacy period path from the newer canonical Excel path. It does not authorize legacy schema retirement.

### Period identity and assignment

- Legacy FinancialPeriod in src/models/period.py remains Gregorian-date based and is consumed by the legacy normalized-fact/Stage 5 reader in src/forecast/queries.py.
- Legacy Report.financial_period_id remains non-nullable. src/ingestion/service.py::ingest_codal_report accepts one period_id and assigns it to every RawFinancialFact in that call. This is still inconsistent with the approved per-Fact period contract for multi-period reports.
- The canonical path is separate: CanonicalReport / CanonicalReportVersion do not impose a single period on the report; each CanonicalFinancialFact has its own period_id, and the writer resolves/creates the corresponding CanonicalFinancialPeriod.
- src/ingestion/excel/period_assignment.py requires explicit Jalali period groups, evidence references, exact coverage of owned coordinates, and rejects overlap, omissions and out-of-scope coordinates. It does not infer a period from a worksheet title or column position.
- src/ingestion/canonical_writer.py::_get_or_create_period validates Jalali components and company fiscal-calendar alignment before persistence. src/forecast/canonical_queries.py reads the canonical Jalali period identity.

### Remaining physical integrity gap

CanonicalFinancialPeriod has a unique company/temporal-type/exact-Jalali-start/end identity and basic component/order/month-length CHECK constraints. The CHECK constraints only bound month to 1–12 and day to 1–31; they do not independently enforce month-specific day limits or Jalali leap-year validity for direct SQL writes. The canonical writer validates these components in application code, but direct-SQL schema enforcement is not established by that validation alone. DURATION rows may also have NULL months_length under the current CHECK expression. The physical contract and direct-SQL acceptance need an explicit crosswalk before Task 008 can close.

### PIT and evidence boundary

The current canonical query path applies publication cutoff before quality ranking and fails closed on an equal rank/time tie; the legacy ReportVersion/forecast readers retain older selection behavior and are covered separately in the current DB-AUD-004 addendum. The existing DB-AUD-002 workbook audit is dated 2026-11-08 and records four workbooks; no workbook was opened or reinterpreted for this addendum.

**Status:** Task 008 / DB-DES-003 remains PARTIAL. Logical per-Fact period semantics and a canonical application path are present, but legacy coexistence, direct-SQL Jalali constraints, fiscal-calendar evidence, PIT consumer parity and owner-run acceptance remain open. Static source review only; no code, ORM, schema, migration, database or test was changed or run.