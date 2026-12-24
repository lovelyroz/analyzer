

# N2 — Semantic Standards and Market/FX/Share Feeds
## Comprehensive Implementation, Verification and Delivery Prompt

**Repository:** `lovelyroz/analyzer`  
**Branch:** `master`  
**Local workspace:** `D:\winprojects\analyzer`  
**Wave:** N2  
**Tasks:** 007, 009, 021, 022, 023, 025, 035, 037  
**Execution mode:** One comprehensive delivery pass  
**Commit policy:** Do not commit. Leave all changes uncommitted for the repository owner.

---

# 1. Mission

N2 را به‌صورت یک بستهٔ فنی یکپارچه تکمیل کن؛ نه یک بازبینی مستندات و نه مجموعه‌ای از گزارش‌های توصیفی.

باید کد جاری، مدل‌ها، سرویس‌ها، Adapterها، Writerها، APIها، UI، Migration source، تست‌ها و قراردادهای معماری را مستقیماً بررسی کنی؛ سپس تمام نقص‌های قابل‌رفع در محدودهٔ هشت Task را اصلاح و تست‌های regression لازم را اضافه یا اصلاح کنی.

هدف نهایی:

1. تعیین هویت و معنای Metric و Dimension برای داده‌های مالی BANK بدون حدس یا اختلاط با Headerهای ساختاری.
2. تکمیل قراردادهای گزارش فعالیت ماهانه و گزارش مالی دوره‌ای BANK.
3. تکمیل قراردادهای ورودی MarketDaily، FXRate، ShareHistory و CorporateAction.
4. رفع نقص‌های قابل‌رفع مسیر atomic ingestion بازار و ارز.
5. تکمیل پیاده‌سازی canonical تاریخچهٔ تعداد سهام و اتصال صحیح آن به Stage 5.
6. تعیین تکلیف دقیق تمام وابستگی‌های بین Taskهای N2 و N3.
7. تحویل یک وضعیت فنی منسجم با تست‌های قابل‌اجرای مالک و فهرست دقیق گیت‌های باقی‌مانده.

**صرفاً خواندن و خلاصه‌کردن اسناد، ارائهٔ پیشنهاد، یا ثبت یک نقص در گزارش، تکمیل Task محسوب نمی‌شود.** هر نقصی که با کد و تست و بدون عبور از مرزهای مالک قابل‌رفع است باید در همین اجرا اصلاح شود.

---

# 2. Authoritative documents and scope

قبل از تغییر کد، این اسناد را از آخرین نسخهٔ `master` بخوان:

1. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
2. `database/WAVE_EXECUTION_PLAN_V1.md`
3. `database/DB_WORK_LOG.md`
4. `12_Database_Architecture_V1.1.md`

ترتیب اعتبار:

- Master Packet: مرجع رسمی Task ID، Outcome، AC، تصمیم‌های مالک، وضعیت رسمی و شواهد.
- Architecture: قرارداد فنی و معنایی.
- Wave Execution Plan: ترتیب، وابستگی و قواعد تحویل N1–N3.
- DB Work Log: تاریخچهٔ اقدامات و نتایج واقعی؛ نه مرجع مستقل پذیرش.

فقط همین سه فایل در پوشهٔ `database/` مجازند. **هیچ گزارش موج، فایل Prompt، Checklist، فایل Migration مستقل، JSON کمکی، یا سند جدیدی نساز.**

اطلاعات مفید جدید باید در همین سه سند جذب شود.

محتوای قدیمی گزارش‌های حذف‌شده را فقط در صورت نیاز و با بررسی Git history بازیابی کن. وجود یک گزارش قدیمی به‌تنهایی دلیل صحت آن نیست. کد و تست جاری بر روایت گزارش‌ها تقدم دارند.

## محدودهٔ دقیق

| Task | شناسه | موضوع |
|---|---|---|
| 007 | DB-DES-002 | هویت Metric/Dimension و Mapping |
| 009 | DB-DES-004 | قرارداد Market/FX/Share |
| 021 | DB-STD-001 | استاندارد انواع ورودی دیتابیس |
| 022 | DB-STD-002 | استاندارد گزارش فعالیت ماهانه BANK |
| 023 | DB-STD-003 | استاندارد گزارش مالی دوره‌ای BANK |
| 025 | DB-STD-005 | استاندارد Feedهای غیرصورت‌مالی |
| 035 | DB-ING-008 | Atomic Market/FX ingestion |
| 037 | DB-IMPL-003 | Canonical ShareHistory و اتصال Stage 5 |

هیچ Task دیگری را به N2 اضافه نکن. اگر نقصی در N1 یا N3 مشاهده شد، فقط وابستگی آن را مشخص کن و خارج از محدودهٔ N2 تغییر نده؛ مگر آنکه اصلاح کوچک و ضروری برای یکپارچگی مستقیم یکی از هشت Task باشد و تغییر مستقل دیگری ایجاد نکند.

---

# 3. Execution rules

## 3.1 یک اجرای جامع

کار را به چند Prompt کوچک تقسیم نکن. تمام بررسی‌ها و اصلاحات مستقل و مرتبط را در همین اجرای جامع انجام بده.

ترتیب کار:

1. Discovery و استخراج دقیق Outcome/ACهای موجود.
2. بررسی مستقیم Source و Test.
3. تطبیق قراردادها و تصمیم‌های مالک.
4. طراحی نهایی تغییرات موردنیاز.
5. اجرای همهٔ اصلاحات مجاز در یک بسته.
6. افزودن یا اصلاح Regression Tests.
7. بررسی کامل Diff و وابستگی‌ها.
8. آماده‌سازی یک بستهٔ تست برای اجرای مالک.
9. به‌روزرسانی سه سند مجاز.
10. ثبت handoff نهایی در `reply.md`.

در میانهٔ کار برای هر نقص کوچک Prompt جداگانه تولید نکن.

## 3.2 Source-first

برای هر ادعا ابتدا کد جاری را پیدا کن و بخوان.

حداقل موارد زیر باید بررسی شوند:

- تمام مدل‌های مرتبط و روابط/FKها.
- تمام سرویس‌ها و repositoryها.
- تمام Adapterها و parserها.
- تمام Writerها و transaction boundaryها.
- تمام Queryها و مصرف‌کنندگان Stage 5/6.
- API routeها و validationهای ورودی.
- UI و مسیرهای واقعی دسترسی به قابلیت‌ها.
- Migration source و migration testها.
- تمام callerها، importها، dependency injection و مسیرهای اجرایی مرتبط.
- تست‌های موجود، fixtureها و assertionها.

با جست‌وجوی چند نام فایل یا خواندن گزارش‌ها، بررسی را تمام‌شده فرض نکن. برای هر مسیر ورودی و خروجی، caller و مصرف‌کنندهٔ واقعی را تا انتها دنبال کن.

هر یافتهٔ قدیمی را با source جاری دوباره اعتبارسنجی کن. اگر یک نقص قبلاً رفع شده، آن را دوباره پیاده‌سازی نکن.

## 3.3 تصمیم‌گیری فنی

تصمیم‌های فنی داخل دامنه را خودت اتخاذ کن. برای مواردی که قرارداد و شواهد کافی دارند، منتظر تأیید مجدد مالک نمان.

اما هیچ مقدار، هویت، منبع، Mapping، Approval، تقویم یا رفتار تجاری را حدس نزن.

اگر تکمیل یک معیار واقعاً به تصمیم یا مدرک مالک نیاز دارد:

- کار مستقل و قابل‌انجام را ادامه بده.
- دقیقاً مشخص کن چه تصمیم یا مدرکی کم است.
- اثر نبود آن بر رفتار سیستم را تعیین کن.
- از پیاده‌سازی حدسی یا فعال‌سازی ناقص جلوگیری کن.
- آن مورد را به‌عنوان Owner Gate ثبت کن.

---

# 4. Global safety and ownership boundaries

این موارد غیرقابل‌مذاکره‌اند:

1. هیچ اتصال یا دسترسی به دیتابیس عملیاتی، پشتیبان، Recovery، Snapshot، WAL یا SHM انجام نده.
2. هیچ migration را اجرا نکن؛ نه روی دیتابیس واقعی و نه روی فایل‌های موجود کاربر.
3. هیچ دادهٔ واقعی را درج، حذف، اصلاح، Backfill یا بازنویسی نکن.
4. هیچ Migration history یا ledger واقعی را تغییر نده.
5. هیچ Feed واقعی را فعال نکن.
6. هیچ Metric، Dimension، Mapping یا Approval تولیدی را صرفاً بر اساس برداشت خودت تأیید نکن.
7. هیچ فایل ورودی اصلی مالک را تغییر نده.
8. هیچ دادهٔ synthetic را به‌عنوان شاهد واقعی معرفی نکن.
9. از `git reset --hard`، `git clean`، حذف تغییرات محلی یا overwrite کردن فایل‌های موجود خودداری کن.
10. تغییرات موجود و uncommitted مالک را حفظ کن.

### Schema و Migration

اصلاح کد، تست و قراردادهای موجود در محدودهٔ N2 مجاز است.

اما ایجاد تغییر جدید در ORM Schema، Migration، DDL یا قرارداد فیزیکی دیتابیس که قبلاً به‌طور مشخص مجاز نشده، بدون تأیید مالک ممنوع است.

اگر یک نقص فقط با تغییر Schema یا Migration قابل‌رفع است:

- آن را دقیقاً اثبات کن.
- علت ناکافی‌بودن راهکار application-level را توضیح بده.
- Migration موردنیاز را صرفاً به‌عنوان پیشنهاد فنی ثبت کن.
- هیچ Migration جدیدی را بدون مجوز صریح ایجاد یا اجرا نکن.
- سایر اصلاحات مستقل N2 را متوقف نکن.

### Git

- هیچ Commit نساز.
- هیچ PR یا Review Approval مطالبه نکن.
- هیچ Commit Message تولید نکن.
- تغییرات را برای بازبینی و Commit توسط مالک باقی بگذار.

---

# 5. Task 007 — DB-DES-002
## Financial Metric, Dimension and Mapping Identity

### هدف

هویت معنایی Metric و Dimension باید مستقل، دقیق، نسخه‌دار و قابل‌استفاده در Canonical ingestion باشد.

تفکیک زیر الزامی است:

`Raw Source Header → Standard Header → Label/Category → FinancialMetric → MappingRule`

همچنین Dimension، Dimension Member، Binding، Mapping Decision و Approval باید هویت مستقل داشته باشند.

### بررسی و تکمیل

1. قرارداد Architecture §7.2 و §7.3 را با مدل‌های جاری تطبیق بده.
2. مدل‌های `FinancialMetric`، `MappingRule`، `MappingDecision`، `CanonicalDimensionSet`، `CanonicalDimensionMember`، Binding و scoped Approval را بررسی کن.
3. مسیر واقعی Resolution از Excel Adapter تا Admission و Writer را دنبال کن.
4. بررسی کن که Mapping معنایی فقط از هویت‌های معتبر و Approvalهای لازم استفاده می‌کند.
5. هویت Metric نباید از نام Header یا شباهت متنی به‌صورت خودکار استنتاج شود.
6. یک Standard Header می‌تواند شامل چند Metric باشد.
7. یک Metric می‌تواند در چند ساختار منبع با Labelهای متفاوت ظاهر شود.
8. Summary، Detail، Total، Subtotal، Adjustment و Control row نباید موجب Double Counting شوند.
9. واحد، Currency، Scale، Sign، TemporalType، Duration Basis و Dimension باید بخشی از قرارداد معنایی باشند.
10. Mapping باید versioned و قابل audit باشد.
11. Approval باید به Scope و هویت واقعی Mapping/Metric متصل باشد.
12. Ambiguity، Mapping conflict، Dimension mismatch یا Approval نامعتبر باید fail-closed شود.
13. Candidate نباید به‌صورت خودکار به Approved تبدیل شود.

### مرز مهم

دیکشنری ۱۷ عنوان BANK periodic در Master Packet §9.379 یک دیکشنری ساختاری است؛ این عناوین ۱۷ Metric نیستند.

۱۸ Metric و ۷ Dimension گزارش فعالیت ماهانه و گروه‌بندی‌های periodic نیز صرفاً Candidate هستند تا زمانی که شواهد و قواعد معنایی هر مورد کامل شوند.

### خروجی لازم

- هویت‌های معنایی موجود و کمبودهای واقعی آن‌ها.
- تطبیق Candidate و Approved بدون اختلاط.
- قواعد دقیق Row/Column/Context mapping.
- Mapping و Approval lifecycle قابل‌اجرا.
- تست‌های جلوگیری از fuzzy mapping، ambiguity، duplicate identity و double counting.
- تعیین دقیق آنچه برای N3 قابل‌مصرف است و آنچه هنوز owner-approved نیست.

هیچ Metric ID یا Dimension ID تولیدی را بدون مبنای معتبر ایجاد یا تأیید نکن.

---

# 6. Task 022 — DB-STD-002
## BANK Monthly Activity Report Standard

### دامنهٔ مصوب

این Task فقط استاندارد گزارش فعالیت ماهانهٔ BANK را تکمیل می‌کند. Taxonomy شش‌دسته‌ای مادر قبلاً توسط مالک تأیید شده است.

نمونه‌های سامان، ملت و صادرات بررسی شده‌اند. دفتر ۱۸ Metric و ۷ Dimension موجود، Candidate است و نباید Approved فرض شود.

### بررسی کامل معنایی

تمام موارد زیر را بررسی و تعیین تکلیف کن:

1. هویت اقتصادی هر Metric.
2. تفکیک Metricهای هم‌نام با معنای اقتصادی متفاوت.
3. تفکیک ردیف‌های جزئیات، جمع، کنترل و Adjustment.
4. انتخاب مقدار صحیح بین نسخه‌های اصلاحی و مقادیر تکراری.
5. حفظ Sign و معنای سود/زیان.
6. تفاوت NULL، Blank، Explicit Zero و Missing.
7. تشخیص ردیف بی‌برچسب یا چندمعنا.
8. جلوگیری از Double Counting.
9. تفاوت مقدار ماهانهٔ Standalone و مقدار تجمعی YTD.
10. تفکیک INSTANT و DURATION.
11. تشخیص Temporal Basis فقط بر اساس شواهد منبع.
12. تطبیق دوره و سال مالی شرکت.
13. مقادیر مقایسه‌ای و نسخه‌های اصلاحی.
14. واحد و Scale و Currency هر Metric.

### موارد باز که باید مشخصاً رسیدگی شوند

- A28 و A29.
- تفکیک هزینه مالی عملیاتی و غیرعملیاتی.
- Sign و Dual Nature سود/زیان.
- FX income در برابر Net Open Position و Rate Date.
- Net Change در برابر Gross Turnover.
- Implicit Adjustments.
- Coverage نمونه‌های موجود.
- Reconciliation نهایی Metric و Dimension.

این موارد را صرفاً به‌دلیل قدیمی‌بودن گزارش باز فرض نکن؛ ابتدا شواهد و تصمیم‌های جدیدتر را پیدا کن.

### محدودیت‌ها

- Taxonomy گزارش ماهانه را به گزارش مالی دوره‌ای تعمیم نده.
- هیچ Metric یا Dimension را بر اساس انتظار حسابداری یا نام ستون حدس نزن.
- دادهٔ خام نامشخص را به صفر تبدیل نکن.
- مقادیر مشتق‌شده را به‌عنوان دادهٔ منبع ذخیره نکن.
- اگر منبع برای تشخیص Sign یا Temporal Basis کافی نیست، آن را unresolved نگه دار.

### خروجی لازم

یک قرارداد معنایی قابل‌اجرا برای تمام Metricهای واقعاً قابل‌تأیید، Candidateهای دارای دلیل و موارد unresolved با دلیل دقیق.

هر Mapping قابل‌تأیید باید با تست و مسیر واقعی مصرف‌کننده تطبیق داشته باشد.

---

# 7. Task 023 — DB-STD-003
## BANK Periodic Financial Report Standard

### دامنهٔ مصوب

استاندارد گزارش‌های دوره‌ای BANK شامل خانواده‌های ۳، ۶، ۹ و ۱۲ماهه است.

دیکشنری BANK periodic نسخهٔ 1.1 شامل ۱۷ Standard Header ساختاری است. این ۱۷ عنوان Metric نیستند.

گزارش‌های Parsian نسخه‌های ۱، ۲ و ۳، سه Workbook مستقل محسوب نمی‌شوند؛ آن‌ها نسخه‌های بازبینی یک Workbook هستند.

### بررسی ساختار و معنا

1. تمام ۱۷ Standard Header و Raw Headerهای متناظر را بررسی کن.
2. Headerهای ساختاری را از Metricهای معنایی جدا نگه دار.
3. جدول‌ها، زیرجدول‌ها، Row/Column، Measure، Qualifier و Context را تفکیک کن.
4. هندسهٔ Workbook و Hashهای فعلی را از خود Artifact بررسی کن، اگر Artifact در مخزن موجود است.
5. هیچ مختصات یا Geometry تاریخی را بدون اعتبارسنجی جاری قطعی فرض نکن.
6. دوره‌های ۳/۶/۹/۱۲ماهه را از نظر معنای YTD، Standalone، INSTANT و DURATION بررسی کن.
7. مقادیر مقایسه‌ای، نسخه‌های اصلاحی و Restatement را از هم تفکیک کن.
8. ساختار Supplementary و Multi-level را بررسی کن.
9. Summary/Detail/Total و رابطهٔ بین جدول‌ها را بررسی کن.
10. قرارداد Value، Unit، Currency، Sign و Scale را بررسی کن.
11. خروجی Comprehensive Income و defect گزارش‌شده را در صورت وجود شواهد بازتولید کن.
12. هویت منبع Postbank را بررسی کن و در نبود مدرک authenticated آن را unresolved نگه دار.

### Candidate matrix

ماتریس DB-ING-010 دارای ۴۵۹ سلول مالکیت‌یافته است:

- ۲۲۷ سلول قبلاً در سطح Measure/Row/Temporal طبقه‌بندی شده‌اند.
- ۲۳۲ سلول Candidate یا Unresolved هستند.
- تعداد Canonical Metric IDهای ثبت‌شده در آن صفر بوده است.

این اعداد را به‌عنوان baseline تاریخی بررسی کن، نه اینکه بدون مقایسه با نسخهٔ فعلی فایل‌ها دوباره همان اعداد را تأیید کنی.

DB-ING-011/012، شواهد زمانی و JSONهای Candidate را با هم تطبیق بده.

موارد مشخص:

- ۹ Temporal Classification که قبلاً در گزارش توصیف شده اما در JSON اصلی persist نشده‌اند.
- D211 که در JSON مقدار `RATE_OR_RATIO` داشته ولی گزارش بازبینی آن را `AMOUNT` تشخیص داده است.
- Geometry و Hash اصلاح‌شدهٔ Parsian.
- Restatement Bridge.
- ساختار Supplementary/Multi-level.
- Comprehensive Income output defect.
- Postbank identity.

### کنترل فایل‌های Candidate

- فایل Candidate را بدون شواهد و مجوز overwrite نکن.
- اختلاف گزارش و JSON را به‌عنوان اختلاف واقعی ثبت کن.
- هر تغییر Candidate باید قابل ردیابی و دارای دلیل باشد.
- هیچ Candidate را صرفاً برای افزایش درصد تکمیل، Approved نکن.

### استقلال نمونه‌ها

برای پذیرش ساختار یک دوره، نمونهٔ مستقل همان دوره لازم است. چند نسخه از یک Workbook، نمونهٔ مستقل محسوب نمی‌شوند.

اگر Workbookهای مستقل ۳/۹/۱۲ماهه یا شواهد دیگر در دسترس نیستند، دقیقاً مشخص کن چه موردی از طریق کد و تست قابل‌تکمیل است و چه موردی فقط به مالک وابسته است.

### خروجی لازم

یک Standard ساختاری و معنایی تفکیک‌شده، ماتریس دقیق Candidate/Resolved/Approved، و شواهد سازگار با Template/Adapterهای N3.

---

# 8. Task 009 — DB-DES-004
## Market / FX / Share / CorporateAction Contract

این Task قرارداد منطقی همهٔ ورودی‌های غیرصورت‌مالی را تکمیل می‌کند.

### MarketDaily

قرارداد مصوب نمونهٔ سامان:

| Field | Meaning | Unit |
|---|---|---|
| J-Date | تاریخ جلالی | YYYY-MM-DD |
| Ticker | نماد | هویت شرکت |
| Close | آخرین قیمت بازار | ریال/سهم |
| Volume | حجم معاملات | سهم |
| No | تعداد معاملات | تعداد |
| Value | ارزش کل معاملات | ریال |

قواعد:

- `Value` مستقل از `Volume × Close` است.
- `Final`، `Market` و فیلدهای خارج از allowlist وارد V1 نمی‌شوند.
- `Open/High/Low` نیز نباید بدون تصمیم مصوب به دادهٔ canonical اضافه شوند.
- Ticker باید با Company identity معتبر تطبیق داشته باشد.
- J-Date جلالی است.
- قیمت‌ها و حجم و ارزش نباید در ingestion تعدیل یا از هم مشتق شوند.

### موارد لازم برای Market

- هویت Company/Ticker/Market.
- Calendar و تاریخ اقتصادی.
- Source و artifact provenance.
- Publication/Availability در صورت وجود.
- Revision/Correction semantics.
- Exact duplicate و conflicting payload.
- Late arrival و correction.
- Idempotency و concurrency.
- PIT visibility.
- مرز فایل ورودی و Feed Profile.

فایل استاندارد مالک `saman_price_history.csv` است. فایل XLSX اصلی نباید دستکاری شود.

### FXRate

فقط دو نوع V1 معتبرند:

1. `EXCHANGE_CENTER`
2. `FREE_MARKET`

قواعد قطعی:

- `EXCHANGE_CENTER`: نرخ فروش ریالی؛ تبدیل ندارد.
- `FREE_MARKET`: نرخ ورودی تومان؛ تبدیل دقیق ×۱۰ به ریال.
- فقط نرخ فروش استفاده می‌شود.
- نرخ خرید وارد قرارداد canonical نمی‌شود.
- Currency Pair، Rate Type، Unit، Scale، J-Date و Source identity باید صریح باشند.
- نرخ ثبت‌شده در واحد canonical ریال است.
- هیچ تبدیل دوباره‌ای روی نرخ Exchange Center انجام نشود.
- هیچ نوع اضافی یا legacy بدون profile معتبر وارد V1 نشود.

### ShareCountHistory و CorporateAction

قرارداد عمومی را با تصمیم نهایی canonical manual ShareHistory تطبیق بده.

تصمیم مصوب V1:

- فقط Total Shares کل شرکت نگهداری می‌شود.
- کاربر تعداد سهام جدید را دستی ثبت می‌کند.
- Effective Date جلالی است.
- ثبت‌های قبلی حفظ می‌شوند.
- هیچ Share Class breakdown وجود ندارد.
- هیچ CorporateAction feed/table در V1 ایجاد نمی‌شود.
- تعداد سهام از گزارش CODAL Excel/CSV استخراج نمی‌شود.
- هیچ تاریخچه‌ای پیش از شروع استفادهٔ شرکت از نرم‌افزار Backfill نمی‌شود.
- تغییر تعداد سهام با ثبت مقدار Total جدید انجام می‌شود.
- Correction باید صریح و قابل‌ردیابی باشد.

CorporateAction در قرارداد عمومی DB-DES-004 باید با تصمیم فوق سازگار بماند؛ وجود مدل یا Reader قدیمی دلیل فعال‌کردن Feed نیست.

### FXConversionRule

قواعد تبدیل FX باید مستقل از ورودی‌های Market و Share باشند.

- نرخ منبع و نرخ canonical را اشتباه نگیر.
- تبدیل ×۱۰ فقط مربوط به FREE_MARKET است.
- تبدیل ارز برای مقادیر مالی گزارش‌شدهٔ صورت‌های مالی را با تبدیل نرخ FX مخلوط نکن.
- نرخ تاریخی باید با تاریخ اقتصادی و PIT صحیح انتخاب شود.

### خروجی لازم

قراردادهای منطقی و اجرایی سازگار، با تفکیک روشن:

- Economic Date
- Publication/Availability Time
- Recorded At
- Source Revision
- Artifact Identity
- Correction/Supersession
- PIT Visibility
- Unit/Scale/Conversion
- Company/Feed Scope

---

# 9. Task 021 — DB-STD-001
## Database Input Type Standard

فهرست انواع ورودی و اطلاعات پایهٔ مشترک را با ورودی‌های واقعی سیستم تطبیق بده.

### دامنه

- اطلاعات پایهٔ مشترک شرکت‌ها.
- دو ReportType مشترک CODAL:
  - گزارش فعالیت ماهانه.
  - گزارش مالی دوره‌ای.
- MarketDaily.
- FXRate.
- ShareCountHistory.
- CorporateAction.

قرارداد DB-STD-004 مربوط به انتخاب نوع ورودی و Admission تکمیل شده است؛ آن را دوباره طراحی نکن مگر نقص واقعی در اتصال یا implementation پیدا شود.

### موارد باز

- Publication/Availability و Revision/Correction برای MarketDaily.
- Calendar و Provenance برای FX.
- نمونه و شواهد FREE_MARKET.
- روش ورود ShareCountHistory.
- مرز CorporateAction و تصمیم نهایی manual share count.
- اتصال Feed identity به Company/Ticker/Market.

### کارهای لازم

1. فهرست انواع ورودی را با تمام APIها، Adapterها، UI و سرویس‌های جاری تطبیق بده.
2. انواع ورودی پشتیبانی‌نشده یا بدون profile را پیدا کن.
3. مسیر انتخاب ورودی و server-side validation را بررسی کن.
4. هیچ Feed فاقد قرارداد معتبر را قابل‌ارسال نکن.
5. نوع ورودی، منبع و Scope را از دادهٔ ارسالی client به‌صورت کورکورانه نپذیر.
6. هیچ نوع جدیدی را صرفاً به دلیل وجود مدل یا تابع عمومی وارد V1 نکن.

---

# 10. Task 025 — DB-STD-005
## Non-Financial Feed Input Standard

این Task مکمل Taskهای 009 و 021 است؛ نه نسخهٔ تکراری آن‌ها.

### بررسی‌های اجباری

- MarketDaily Feed profile و allowlist.
- FX Feed profile و rate type.
- ShareHistory input و lifecycle.
- CorporateAction legacy boundary.
- Source identity و artifact provenance.
- Revision/Correction policy.
- Publication/Availability timestamp.
- Calendar و timezone.
- Company/Ticker binding.
- Unit/Scale/Conversion.
- Duplicate/Conflict.
- Idempotency و concurrency.
- Server-side Admission.

### Feed Profile

در قرارداد طراحی قبلی، پیشنهاد شده بود که FeedProfile و FeedProfileVersion از الگوی immutable Template Catalog استفاده کنند و IngestionRun به نسخهٔ دقیق Profile متصل شود.

این موضوع هنوز نباید به‌عنوان قابلیت پیاده‌سازی‌شده فرض شود.

بررسی کن:

1. آیا Feed Profile در source فعلی واقعاً وجود دارد؟
2. آیا catalog و lifecycle آن کامل است؟
3. آیا IngestionRun هویت و نسخهٔ Profile را نگهداری می‌کند؟
4. آیا API و service از profile معتبر server-side استفاده می‌کنند؟
5. آیا client می‌تواند با ارسال Type/Unit/Company/Conversion نامعتبر قرارداد را دور بزند؟
6. آیا تغییر Profile باعث تغییر تفسیر دادهٔ قبلی می‌شود؟
7. آیا artifact hash با business revision اشتباه گرفته شده است؟

اگر پیاده‌سازی نیازمند انتخاب مالک برای catalog scope، زمان انتشار یا correction policy است، آن را Owner Gate کن؛ ولی نقص‌های قابل‌رفع در validation و مرزهای موجود را اصلاح کن.

### تصمیم‌های مالک که نباید دوباره پرسیده شوند

- منبع Market نمونهٔ سامان CODAL است.
- روش دریافت آن اسکریپت اختصاصی مالک است.
- `J-Date` جلالی با قالب `YYYY-MM-DD` است.
- `Close` آخرین قیمت بازار است.
- `Final` و `Market` وارد V1 نمی‌شوند.
- چهار فیلد `Close`، `Volume`، `No` و `Value` معنا و واحد مصوب دارند.
- `Value` مستقل از `Volume × Close` است.
- Exchange Center فقط نرخ فروش ریالی دارد.
- Free Market نرخ تومان دارد و ×۱۰ به ریال تبدیل می‌شود.
- هیچ XLSX اصلی نباید تبدیل یا بازنویسی شود؛ مسیر اپلیکیشن از CSV استاندارد استفاده می‌کند.

### خروجی لازم

یک Feed contract دقیق و قابل‌اجرا برای هر نوع ورودی، همراه با مرز روشن قابلیت‌های پیاده‌سازی‌شده، Candidate و Owner Gate.

---

# 11. Task 035 — DB-ING-008
## Atomic Market / FX Ingestion

این Task باید با Taskهای 009، 021 و 025 به‌صورت یکپارچه بررسی و اصلاح شود.

### مسیرهای واقعی را دنبال کن

حداقل:

- `src/ingestion/market/adapter.py`
- `src/ingestion/market/ingestion.py`
- `src/ingestion/service.py`
- `src/ingestion/common/atomic.py`
- FX Adapter و parserهای جاری
- Market/FX models
- API routes و callerها
- Migration source مربوط به Market/FX
- تمام تست‌های atomic ingestion، adapter و preflight

مسیرهای واقعی را با جست‌وجوی repository پیدا کن؛ فهرست بالا محدودکننده نیست.

### Atomicity

برای هر واحد ورودی:

1. یک IngestionRun پایدار با وضعیت STARTED ثبت شود.
2. کل batch پیش از persistence اعتبارسنجی شود.
3. هیچ بخشی از batch در صورت وجود خطای hard پذیرفته نشود.
4. تمام business writes و وضعیت COMPLETED در یک transaction باشند.
5. در شکست، تمام business writes rollback شوند.
6. همان Run به FAILED تبدیل شود؛ failure audit باید در transaction جداگانه پایدار بماند.
7. اطلاعات حساس یا raw payload غیرضروری در error log ذخیره نشود.
8. تعداد duplicate/invalid/accepted باید دقیق و قابل‌ردیابی باشد.
9. exact replay نباید دادهٔ تکراری ایجاد کند.
10. conflicting payload نباید دادهٔ موجود را overwrite کند.
11. رفتار concurrent ingestion باید با constraint واقعی یا تضمین قابل‌اثبات محافظت شود؛ preflight application-only برای ادعای concurrency safety کافی نیست.

### MarketDaily

- هویت کلید طبیعی را بررسی کن.
- Jalali key uniqueness را با مدل و migration source تطبیق بده.
- NULL/incomplete date tupleها را بررسی کن.
- duplicate و correction را از هم تفکیک کن.
- Close/Volume/No/Value را مستقل نگه دار.
- هیچ field خارج از allowlist را persist نکن.
- company/ticker mismatch باید fail-closed باشد.

### FXRate

- `EXCHANGE_CENTER` و `FREE_MARKET` باید در model، validator، adapter و migration contract سازگار باشند.
- نرخ Exchange Center نباید ×۱۰ شود.
- نرخ Free Market دقیقاً یک‌بار ×۱۰ شود.
- generic `ingest_fx_rates` را بررسی کن؛ اگر انواع legacy نظیر OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR را می‌پذیرد، این موضوع را با مرز V1 و مسیرهای سازگاری موجود تطبیق بده.
- برای جلوگیری از شکستن callerهای legacy، تابع generic را بی‌دلیل حذف یا محدود نکن.
- یک V1 facade یا admission guard باید ورودی‌های جدید را به دو نوع مجاز محدود کند.
- تغییر schema برای پشتیبانی Exchange Center را دوباره انجام نده اگر Migration 10/11 جاری آن را پوشش می‌دهد.

### Migration boundary

Clean Migration 10 و Historical-v9 Migration 11 طبق مستندات جاری، EXCHANGE_CENTER و Jalali unique partial indexes را پوشش می‌دهند.

این موضوع فقط Source lineage است؛ نصب‌شدن آن روی تمام دیتابیس‌ها را فرض نکن.

هیچ migration اجرا نکن و هیچ schema جدیدی بدون مجوز نساز.

### Regression Tests

حداقل رفتارهای زیر باید پوشش داده شوند:

- موفقیت کامل batch.
- STARTED پایدار پیش از persistence.
- شکست validation کل batch.
- rollback کامل در شکست persistence.
- FAILED audit در transaction مستقل.
- exact replay.
- conflicting replay.
- duplicate درون یک فایل.
- duplicate بین دو Session.
- concurrency و unique-key race.
- Jalali date identity.
- incomplete date tuple.
- Exchange Center Rial.
- Free Market Toman ×10.
- جلوگیری از conversion دوباره.
- جلوگیری از پذیرش نوع غیرمجاز در V1.
- عدم overwrite دادهٔ قبلی.
- گزارش دقیق شمارنده‌ها.
- عدم افشای raw payload در error audit.
- سازگاری callerهای legacy که خارج از V1 باقی می‌مانند.

اگر concurrency safety یا بخشی از contract بدون تغییر Schema قابل تضمین نیست، آن را دقیقاً به‌عنوان Schema Owner Gate مشخص کن و ادعای تضمین نکن.

---

# 12. Task 037 — DB-IMPL-003
## Canonical Manual Share History and Stage 5 Integration

این Task باید با کد جاری بررسی شود؛ گزارش تاریخی 2026-11-29 به‌تنهایی وضعیت فعلی را اثبات نمی‌کند.

### قرارداد مصوب V1

- فقط Total Shares کل شرکت.
- ثبت دستی توسط کاربر.
- Effective Date جلالی.
- Recorded At تولیدشده توسط سرور و UTC.
- حفظ تمام Observationهای قبلی.
- Correction با Supersession صریح.
- Scope کل شرکت.
- عدم Backfill پیش از شروع استفادهٔ نرم‌افزار.
- عدم استخراج از CODAL.
- عدم Share Class breakdown.
- عدم CorporateAction feed/table.
- Weighted Average فقط runtime.
- استفاده از Jalali elapsed-day weighting.
- پوشش کامل بازه برای محاسبهٔ معتبر.
- عدم projection اولین Observation به گذشته.
- Stage 5 canonical نباید به ShareCountHistory یا CorporateAction legacy fallback کند.

### بررسی مدل و Migration source

بررسی کن:

- `CanonicalShareObservation`
- `CompanySoftwareLifecycle`
- Append-only constraints/triggers
- Supersession constraints
- Jalali effective-date validity
- Recorded-at PIT
- Company ownership
- Correction chain validation
- Migration lineage
- Foreign keys و indexes
- Direct SQL protection

Migration 11 در clean lineage و Migration 12 در historical-v9 lineage قبلاً برای canonical share history ثبت شده‌اند. این lineage را دوباره اختراع نکن و migration اجرا نکن.

### Service و transaction

مسیر ثبت دستی را از UI/API تا service دنبال کن.

بررسی کن:

- transaction owner مشخص باشد.
- Service ناخواسته transaction caller را commit/rollback نکند.
- pre-existing pending SQLAlchemy state باعث flush ناخواسته نشود.
- savepoint و nested transaction درست استفاده شوند.
- خطا در correction chain باعث persistence ناقص نشود.
- ثبت Observation جدید و Supersession به‌صورت سازگار انجام شود.
- callerهای API/UI رفتار transaction یکسان و قابل‌پیش‌بینی داشته باشند.

### PIT Query

`load_canonical_share_history()` را از نظر موارد زیر بررسی کن:

- cutoff زمانی.
- `recorded_at`.
- Effective Jalali date.
- timezone `Asia/Tehran`.
- Correction visibility.
- Supersession chain.
- invalid chain و ambiguity.
- Company isolation.
- آینده‌نگری ممنوع.
- عدم projection به قبل از اولین Observation.

### Weighted Average

`load_canonical_weighted_shares()` و مسیر مصرف Stage 5 را بررسی کن.

باید:

1. بازهٔ هدف صریح باشد.
2. محاسبه بر اساس روزهای جلالی و بازهٔ half-open باشد.
3. ابتدای بازه پوشش داده شده باشد.
4. Observationها برای تمام بازه معتبر باشند.
5. Missing و invalid history با Zero اشتباه نشوند.
6. صفر واقعی قابل‌قبول باقی بماند.
7. نتیجه صرفاً runtime باشد.
8. provenance محاسبه شامل Observation IDها و زمان‌های لازم باشد.
9. هیچ Legacy fallback در Canonical mode وجود نداشته باشد.
10. رفتار Legacy mode بدون تغییر حفظ شود.

### UI و Application host

در تاریخچهٔ قبلی، `register_share_history_menu_action()` به‌عنوان integration موقت ثبت شده و host واقعی در آن زمان پیدا نشده بود.

این فرض را بدون بررسی دوباره تکرار نکن.

با توجه به تغییرات بعدی UI/API، repository-wide بررسی کن:

- آیا application shell یا navigation host اکنون وجود دارد؟
- آیا مسیر ثبت دستی واقعاً از UI قابل‌دسترسی است؟
- آیا API route مناسب وجود دارد؟
- آیا Company scope از session معتبر به دست می‌آید؟
- آیا کاربر می‌تواند شرکت دیگری را با دستکاری request انتخاب کند؟
- آیا validation ورودی و نمایش تاریخ جلالی درست است؟
- آیا Correction flow قابل‌استفاده است؟
- آیا وضعیت Observationهای قبلی قابل‌مشاهده است؟

اگر host واقعی وجود دارد، integration واقعی را تکمیل کن.

اگر host وجود ندارد، فقط دقیقاً همان محدودیت را ثبت کن؛ یک event loop یا UI مستقل و غیرقابل‌دسترسی نساز.

### Stage 5

تمام مسیرهای Stage 5 را بررسی کن:

- canonical adapter.
- weighted-share loader.
- forecast service.
- EPS calculation.
- provenance/audit.
- canonical mode.
- Legacy mode.

اثبات کن که در Canonical mode فقط CanonicalShareObservation استفاده می‌شود و در Legacy mode رفتار قبلی حفظ شده است.

این Task باید قبل از پذیرش weighted-share behavior در N3 / Task 019 تعیین تکلیف شود.

### Regression Tests

موارد زیر باید پوشش داده شوند:

- ثبت Observation دستی.
- Company isolation.
- Effective Date معتبر و نامعتبر.
- Recorded At و PIT cutoff.
- Observation جدید.
- Correction و Supersession.
- correction chain معتبر و نامعتبر.
- append-only behavior.
- عدم Backfill.
- lifecycle boundary.
- Jalali day weighting.
- complete-period coverage.
- incomplete beginning coverage.
- pre-use-start window.
- zero واقعی در برابر missing.
- invalid history.
- عدم fallback به legacy در Canonical mode.
- حفظ رفتار Legacy mode.
- عدم persistence مقدار weighted average.
- Stage 5 provenance.
- API/UI integration در صورت وجود host.
- caller-owned transaction و pending-state flush isolation.

نتیجهٔ قبلی 405 passed در 2026-11-29 فقط baseline تاریخی است. هر تغییری که پس از آن در این مسیر انجام شده باید با تست متمرکز مربوط به خودش پوشش داده شود.

---

# 13. Cross-Task integration — mandatory

این بخش شرط اصلی تحویل N2 است. هشت Task را جداگانه ببندی ولی قراردادهایشان ناسازگار بماند، N2 کامل نیست.

## 13.1 Semantic chain

`Task 007 ↔ Task 022 ↔ Task 023`

- هویت Metric و Dimension باید برای هر دو استاندارد ماهانه و دوره‌ای یکسان و مستقل از ساختار Header باشد.
- قواعد ماهانه نباید به periodic تعمیم داده شوند.
- Metricهای مشترک فقط در صورت اثبات معنای اقتصادی یکسان، هویت مشترک بگیرند.
- Temporal semantics و unit/sign rules باید قابل‌تطبیق باشند.
- Template ساختاری نباید به‌جای Semantic Mapping استفاده شود.

## 13.2 Feed contract chain

`Task 009 ↔ Task 021 ↔ Task 025`

- نوع ورودی، profile، source identity، Company/Ticker binding، Unit و Calendar باید یک قرارداد سازگار داشته باشند.
- دو نوع FX مجاز V1 در تمام مسیرها یکسان باشند.
- ShareHistory manual policy بر قرارداد عمومی Share/CorporateAction مقدم است.
- ورودی بدون profile معتبر نباید وارد persistence شود.

## 13.3 Atomic ingestion

`Task 009 ↔ Task 025 ↔ Task 035`

- Adapter، preflight، admission، service، transaction و audit باید یک رفتار واحد داشته باشند.
- Revision/correction و duplicate/conflict نباید متناقض تعریف شوند.
- هیچ correctionی نباید به شکل overwrite پنهان انجام شود.
- Feed provenance و IngestionRun باید با ورودی واقعی سازگار باشند.

## 13.4 Canonical ShareHistory

`Task 009 ↔ Task 025 ↔ Task 037`

- قرارداد دستی ShareHistory باید از legacy CorporateAction جدا باشد.
- PIT، timezone، Effective Date و Recorded At باید یکسان تفسیر شوند.
- Stage 5 نباید Legacy fallback داشته باشد.
- Weighted average نباید در DB persist شود.

## 13.5 N1 dependency

N1 delivery قبلاً بسته شده، اما owner gates و formal acceptance آن همچنان وجود دارند.

- migration lineage را از نصب‌شدن Migration جدا نگه دار.
- از تست‌های owner-run N1 که بدون تغییر معتبرند دوباره استفاده کن.
- دیتابیس عملیاتی را برای رفع نقص N2 باز نکن.
- هیچ owner gate مربوط به N1 را به‌صورت خودکار بسته فرض نکن.

## 13.6 N3 dependency

خروجی N2 باید برای N3 قابل‌مصرف باشد:

- Task 016 و 033 به قراردادهای 007/022/023 وابسته‌اند.
- Task 019 برای weighted shares به Task 037 وابسته است.
- Task 026 به Semantic Mapping و Feed/period contract وابستگی دارد.
- Task 020 در پایان N3 ارزیابی می‌شود و نباید در N2 بسته شود.

هر API یا قرارداد مصرفی که N3 نیاز دارد باید دقیق، مستند و قابل‌آزمون باشد؛ اما N2 نباید پیاده‌سازی مستقل N3 را شروع کند.

---

# 14. Test policy and owner verification

مالک تست‌های نهایی را اجرا می‌کند.

بنابراین:

- تست‌های owner-reserved را اجرا نکن.
- هیچ خروجی تستی را جعل یا از روی کد استنتاج نکن.
- نتایج قدیمی را بدون بررسی scope و revision به تغییر جدید نسبت نده.
- نتیجهٔ 636 تست N1 را تکرار نکن؛ آن مجموعه برای N2 معیار بازاجرای خودکار نیست.
- اگر کد یا تست N2 تغییر کرد، فقط تست‌های مرتبط با همان تغییر را در بستهٔ نهایی قرار بده.

### بررسی پوشش تست

برای هر Task یک Test Map تهیه کن:

`Task / Contract → Source Path → Existing Test → Missing Regression → Owner Command`

تمام تست‌های لازم را به‌صورت یک بستهٔ منسجم فهرست کن.

اگر تعداد تست‌ها زیاد است:

- ابتدا وابستگی fixtureها، DBها، فایل‌ها و environment را بررسی کن.
- فقط اگر استقلال ثابت شد، حداکثر سه Partition غیرهم‌پوشان بساز.
- هر Partition باید `--basetemp` مستقل داشته باشد.
- اجتماع Partitionها باید دقیقاً تمام تست‌های موردنیاز N2 باشد؛ نه بیشتر و نه کمتر.
- در غیر این صورت یک فرمان Serial ارائه کن.

### خروجی تست

برای هر فرمان دقیقاً مشخص کن:

- PowerShell command.
- مسیر Interpreter پروژه.
- Test modules.
- دلیل شمول هر ماژول.
- نتیجهٔ موردانتظار.
- ارتباط با Task و تغییرات انجام‌شده.

فرمان‌ها باید در PowerShell ویندوز قابل‌اجرا باشند.

هیچ تست تکراری صرفاً برای تولید SHA مطالبه نکن. اگر SHA در خروجی مالک نیست، همان را `UNKNOWN` ثبت کن.

---

# 15. Documentation reconciliation

فقط سه فایل زیر را به‌روزرسانی کن:

## A. Master Working Packet

`database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

- وضعیت فنی جاری هر هشت Task را با شواهد Source و Test تطبیق بده.
- Outcome و ACهای موجود را عیناً حفظ کن.
- اگر AC رسمی ناقص است، `NOT BASELINED` بماند.
- هیچ denominator یا درصدی اختراع نکن.
- تصمیم‌های قدیمی superseded را صریحاً مشخص کن.
- وضعیت Candidate/Approved/Owner Gate را جدا کن.
- خروجی واقعی owner test را فقط پس از دریافت ثبت کن.
- N2 delivery disposition را ثبت کن.
- هیچ Task را بدون شواهد کافی DONE نکن.

## B. Wave Execution Plan

`database/WAVE_EXECUTION_PLAN_V1.md`

فقط در صورت نیاز به رفع تناقض واقعی، قواعد یا وضعیت N2 را به‌روزرسانی کن.

- ترتیب N1 → N2 → N3 حفظ شود.
- وابستگی‌های N2 به N3 دقیق بمانند.
- N2 را به‌عنوان یک بستهٔ تحویل یکپارچه نگه دار.
- هیچ گزارش مستقل Wave نساز.

## C. DB Work Log

`database/DB_WORK_LOG.md`

یک ثبت فشرده و واحد از اقدامات واقعی N2 اضافه کن:

- source changes.
- test changes.
- migration/schema status.
- owner test evidence.
- unresolved owner gates.
- delivery disposition.

Work Log نباید به گزارش فنی تکراری تبدیل شود.

---

# 16. Required final review

قبل از تحویل، خودت یک بار تمام تغییرات را از ابتدا تا انتها کنترل کن.

### Source review

- آیا تمام مسیرهای واقعی هر هشت Task بررسی شده‌اند؟
- آیا callerهای قدیمی و جدید بررسی شده‌اند؟
- آیا مسیرهای UI/API واقعی بررسی شده‌اند؟
- آیا هیچ کد مرده یا adapter disconnected به‌عنوان قابلیت فعال معرفی نشده است؟
- آیا رفتار Legacy ناخواسته شکسته نشده است؟
- آیا هیچ mapping یا approval حدسی ایجاد نشده است؟
- آیا هیچ migration یا DB واقعی اجرا نشده است؟

### Contract review

- آیا ۱۷ Header ساختاری از Metric جدا هستند؟
- آیا Monthly و Periodic taxonomy مستقل مانده‌اند؟
- آیا Metric/Dimension هویت پایدار دارند؟
- آیا FX تبدیل دقیق و یک‌باره دارد؟
- آیا Market Value مستقل است؟
- آیا Feed identity و provenance قابل‌ردیابی‌اند؟
- آیا correction و replay از هم جدا هستند؟
- آیا ShareHistory کاملاً canonical و append-only است؟
- آیا Stage 5 در Canonical mode هیچ Legacy fallback ندارد؟

### Test review

- آیا هر تغییر تست regression دارد؟
- آیا تست‌های قدیمی مرتبط با تغییر جدید همچنان معتبرند؟
- آیا تست‌های جدید رفتار واقعی را می‌سنجند، نه صرفاً implementation detail را؟
- آیا فرمان‌های مالک کامل و بدون omission هستند؟
- آیا نتیجهٔ اجراشده و اجرا‌نشده تفکیک شده‌اند؟

### Scope review

- آیا هیچ Task خارج از N2 بی‌دلیل تغییر کرده است؟
- آیا هیچ سند چهارمی داخل `database/` ایجاد شده است؟
- آیا هیچ Commit ساخته شده است؟
- آیا تمام تغییرات مالک حفظ شده‌اند؟

هر موردی که پاسخ آن منفی است باید قبل از تحویل اصلاح شود یا با دلیل فنی دقیق به Owner Gate تبدیل شود.

---

# 17. N2 closure criteria

N2 از نظر Delivery فقط زمانی بسته می‌شود که:

1. تمام هشت Task در برابر Outcome و ACهای موجود بررسی شده باشند.
2. تمام نقص‌های قابل‌رفع و داخل اختیار Agent اصلاح شده باشند.
3. تست‌های regression لازم نوشته یا اصلاح شده باشند.
4. قراردادهای بین Taskها سازگار باشند.
5. وابستگی‌های N1 و N3 دقیقاً رعایت شده باشند.
6. Candidateها به‌جای Approved جا زده نشده باشند.
7. Owner Gateها دقیق، محدود و قابل‌اقدام باشند.
8. هیچ تغییر خارج از مجوز یا دسترسی به دیتابیس واقعی رخ نداده باشد.
9. تغییرات Source/Test و اسناد موجود یکپارچه و قابل‌بازبینی باشند.
10. فرمان نهایی تست مالک آماده باشد.

### وضعیت تحویل

اگر همهٔ کارهای قابل‌انجام Agent تمام شده و فقط گیت‌های واقعی مالک باقی مانده باشند:

`N2 DELIVERY CLOSED — OWNER GATES REMAIN`

اگر نقص قابل‌رفع داخل دامنه باقی مانده باشد، N2 را باز اعلام کن و دقیقاً همان نقص‌ها را اصلاح کن؛ صرفاً با برچسب PARTIAL آن‌ها را رها نکن.

**Formal Task Status و Formal Wave Acceptance مستقل‌اند.** اگر AC denominator رسمی کامل نیست:

`N2 FORMAL ACCEPTANCE: NOT BASELINED`

و Taskهای PARTIAL را بدون شواهد لازم DONE نکن.

---

# 18. Final handoff — reply.md

خروجی نهایی را در `reply.md` بنویس. فایل دیگری نساز.

گزارش نهایی باید دقیقاً این ساختار را داشته باشد:

## 1. Delivery disposition
- N2 delivery status.
- Formal acceptance status.
- Source revision بررسی‌شده.
- تأیید uncommitted بودن تغییرات.

## 2. Task-by-task matrix

برای هر هشت Task:

| Task | Outcome | Source reviewed | Changes made | Tests added/updated | Remaining owner gates | Delivery status |
|---|---|---|---|---|---|---|

## 3. Actual code changes
- فایل‌های تغییرکرده.
- تغییر فنی هر فایل.
- دلیل هر تغییر.
- رفتار قبل و بعد.
- تأثیر بر callerها و مصرف‌کنندگان.

## 4. Contract reconciliation
- Metric/Dimension.
- BANK Monthly.
- BANK Periodic.
- MarketDaily.
- FXRate.
- Feed Profiles.
- ShareHistory.
- Atomic ingestion.
- Stage 5.

## 5. Test evidence
- تست‌های موجود که دوباره استفاده شده‌اند.
- تست‌های جدید.
- تست‌هایی که Agent اجرا نکرده است.
- فرمان‌های نهایی PowerShell برای مالک.
- هیچ نتیجهٔ اجرا‌نشده‌ای را PASS اعلام نکن.

## 6. Owner gates
هر مورد با این قالب:

`Gate ID | Task | Exact missing evidence/decision | Why owner-only | What action is required | What remains blocked`

گیت مبهمی مثل «نیاز به بررسی مالک» قابل‌قبول نیست.

## 7. N3 handoff
فقط قراردادها و قابلیت‌های واقعاً آمادهٔ مصرف N3 را معرفی کن؛ Candidate یا Approval ناقص را آماده معرفی نکن.

## 8. Safety and scope confirmation
صریحاً تأیید کن:

- هیچ operational DB باز نشده است.
- هیچ migration اجرا نشده است.
- هیچ دادهٔ واقعی تغییر نکرده است.
- هیچ Commit ساخته نشده است.
- هیچ تغییر خارج از Scope اعمال نشده است.
- تغییرات محلی مالک حفظ شده‌اند.

---

# Final instruction

کار را با بررسی مستقیم کد و تست آغاز کن، نه با تولید گزارش جدید.

تا جای ممکن همهٔ اصلاحات مستقل N2 را در همین یک اجرای جامع انجام بده.

هر نقص قابل‌رفع را اصلاح کن؛ هر نقص وابسته به مالک را دقیق و محدود تعریف کن؛ هیچ کار انجام‌نشده‌ای را تکمیل‌شده معرفی نکن.

**معیار موفقیت، کد و تست و قرارداد سازگار است؛ نه حجم گزارش یا تعداد فایل‌های مستندات.**

