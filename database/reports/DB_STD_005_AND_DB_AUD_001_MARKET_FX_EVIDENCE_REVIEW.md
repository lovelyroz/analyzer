> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-STD-005 / DB-AUD-001 — مرور شواهد ورودی‌های غیرصورت‌مالی و شکاف‌های ممیزی

**تاریخ:** 2026-11-15  
**وضعیت DB-STD-005:** PARTIAL — قرارداد معنایی Market/FX تثبیت شده است؛ Feed profile بازار و FREE_MARKET و تصمیم ورودی ShareCountHistory/CorporateAction هنوز کامل نیست.  
**وضعیت بخش Market/FX از DB-AUD-001:** PARTIAL — یافته‌های اولیهٔ مدل و مسیرهای ingestion در Master Packet ثبت شده‌اند؛ این سند آن‌ها را یکپارچه می‌کند و ادعای ممیزی تازهٔ کد ندارد.  
**مبنای این گزارش:** اسناد Markdown موجود در مخزن، به‌ویژه Master Working Packet، Architecture و DB-DES-004. هیچ فایل XLSX/CSV منبعی در این مرحله باز یا بررسی نشده است.

## 1. نتیجهٔ اجرایی

قرارداد دامنه‌ای ورودی‌های غیرصورت‌مالی اکنون به‌اندازه‌ای روشن است که بتوان مرزهای معنایی و قواعد پذیرش را تثبیت کرد؛ اما شواهد موجود برای تصویب schema واقعی فایل‌ها کافی نیست.

سه سطح باید از هم جدا بمانند:

1. **قرارداد دامنه‌ای مصوب:** چه نوع داده‌ای پذیرفته می‌شود و معنای هر فیلد چیست.
2. **پروفایل Feed/فایل:** نام و ترتیب ستون‌ها، قالب تاریخ/عدد، encoding، واحد و قواعد اعتبارسنجی هر منبع.
3. **قرارداد persistence و runtime:** کلید یکتا، provenance، revision، PIT و انتخاب نرخ.

سطح اول در تصمیم‌های ثبت‌شده و DB-DES-004 پوشش دارد. سطح دوم هنوز فاقد شواهد کافی است. سطح سوم در سطح منطقی تعریف شده، ولی با ORM و مصرف‌کنندگان موجود تطبیق کامل نشده است.

## 2. شواهد قابل اتکا از اسناد فعلی

### 2.1 MarketDaily

دامنهٔ بازار در Master Packet و DB-DES-004 شامل دادهٔ روزانهٔ زیر است:

- Open، High، Low، Close؛
- قیمت پایانی خام؛
- قیمت پایانی تعدیل‌شدهٔ گزارش‌شده توسط منبع؛
- حجم معاملات؛
- ارزش معاملات.

این موارد فهرست مفهومی فیلدها هستند، نه اثبات نام یا ترتیب ستون‌های یک CSV مشخص. قرارداد فعلی می‌گوید قیمت تعدیل‌شده ورودی مستقل منبع است؛ برنامه نباید آن را از قیمت خام یا CorporateAction بازسازی کند. واحد، مقیاس و basis هر فیلد باید از پروفایل منبع معلوم باشد و تبدیل خودکار برای دادهٔ بازار مجاز نیست.

**هویت منطقی مصوب:** شرکت + تاریخ جلالی معامله.

### 2.2 FXRate

تصمیم‌های ثبت‌شده در Master Packet و Architecture:

- فقط دو نوع `FREE_MARKET` و `EXCHANGE_CENTER`؛
- یک نرخ canonical برای هر روز جلالی و هر نوع؛
- بدون تفکیک خرید/فروش در مدل canonical؛ برای فایل مرکز مبادله، مالک صریحاً ستون **فروش (ریال)** را انتخاب کرده است؛ ستون خرید در `FXRate` ذخیره نمی‌شود؛
- `EXCHANGE_CENTER`: مقدار منبع ریال به‌ازای USD است و بدون تبدیل در واحد canonical ریال ذخیره می‌شود؛
- `FREE_MARKET`: مقدار منبع تومان به‌ازای USD است و برای canonical ریال در ۱۰ ضرب می‌شود؛
- تبدیل FREE_MARKET با Decimal و یک‌بار `ROUND_HALF_UP` انجام می‌شود؛
- مقدار و واحد اصلی منبع برای provenance حفظ می‌شود.

**هویت منطقی مصوب:** تاریخ جلالی + نوع نرخ.

کدهای پایدار نوع نرخ `EXCHANGE_CENTER` و `FREE_MARKET` هستند. نمونهٔ موجود `dollar-history.xlsx` به تأیید مالک متعلق به EXCHANGE_CENTER است؛ تاریخ/خرید/فروش در آن ثبت شده و واحد خرید و فروش ریال است. مالک ستون فروش را برای نرخ canonical انتخاب کرده است. فایل نمونهٔ FREE_MARKET در دسترس نیست؛ بنابراین قرارداد واحد آن (تومان ورودی، ریال canonical) تصویب شده، اما شکل واقعی فایل آن ممیزی نشده است. قالب اعشار و جداکنندهٔ هزارگان باید از Feed واقعی تأیید شوند.

### 2.3 ShareCountHistory و CorporateAction

این دو حوزه از MarketDaily جدا هستند. تعداد سهام یک مشاهدهٔ stock با تاریخ اثر/as-of و مبنای شمارش است. CorporateAction یک رویداد مستقل با تاریخ‌های اعلام/تصویب/اثر در صورت وجود است. هیچ‌کدام نباید از دیگری یا از قیمت/حجم استنتاج شوند.

در اسناد Markdown فعلی، نمونهٔ واقعی فایل ورودی یا feed برای این دو حوزه ثبت نشده است. بنابراین قرارداد دامنه‌ای DB-DES-004 قابل استفاده است، اما استاندارد فایل/منبع برای آن‌ها هنوز تعریف نشده است.

### 2.4 شواهد نامرتبط که نباید بیش‌تفسیر شوند

گزارش DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md ساختار زمانی workbookهای مالی CODAL را بررسی می‌کند. این گزارش نشان می‌دهد یک worksheet مالی ممکن است چند جدول و چند معنای زمانی داشته باشد؛ اما مدرکی دربارهٔ schema فایل CSV بازار یا فایل نرخ ارز نیست. از آن نباید نام ستون، ترتیب ستون، واحد یا قالب فایل بازار/FX استخراج کرد.

## 3. ماتریس وضعیت استاندارد ورودی

| حوزه | قرارداد دامنه‌ای | هویت منطقی | الزامات پروفایل منبع که هنوز باید اثبات شوند |
|---|---|---|---|
| MarketDaily | OHLC، خام/تعدیل‌شده، حجم، ارزش | شرکت + تاریخ معاملهٔ جلالی | نام و ترتیب ستون‌ها؛ تاریخ؛ واحد و scale هر فیلد؛ nullable بودن هر فیلد؛ encoding/delimiter؛ منبع و revision |
| FXRate | دو نوع روزانه، Toman/USD و canonical Rial/USD | تاریخ جلالی + نوع نرخ | ستون تاریخ/نرخ/نوع؛ نحوهٔ تشخیص دو نوع؛ قالب عددی؛ واحد منبع؛ منبع و زمان انتشار |
| ShareCountHistory | تعداد سهام با تاریخ اثر و basis | شرکت + تاریخ اثر + basis | نام ستون تعداد؛ تعریف دقیق basis؛ تاریخ اثر در برابر تاریخ انتشار؛ واحد شمارش؛ revision |
| CorporateAction | رویداد مستقل با تاریخ‌های معنایی | شناسهٔ منبع یا هویت رویداد قابل اثبات | کد/نوع رویداد؛ شناسه پایدار؛ تاریخ‌های اعلام/تصویب/اثر؛ شرایط و واحدها؛ status/revision |

**تفسیر:** ستون‌های لازم برای هر Feed را نمی‌توان فقط از فهرست دامنه‌ای بالا تصویب کرد. حتی اگر یک CSV نمونه دارای نام‌هایی مانند date، open یا close باشد، تا زمانی که منبع، تقویم، واحد و معنای آن‌ها مستند نشود، mapping معتبر نیست.

## 4. قواعد پذیرش سطح دامنه که همین حالا قابل تثبیت‌اند

1. شرکت بازار باید قبل از ingestion به company_id پایدار resolve شود؛ ticker به‌تنهایی شناسهٔ canonical نیست.
2. تاریخ‌های ایرانی باید با تقویم جلالی و بدون حدس دربارهٔ تقویم فایل parse شوند.
3. برای MarketDaily، تاریخ معامله؛ برای ShareCountHistory، تاریخ اثر/as-of؛ و برای CorporateAction، تاریخ اثر رویداد باید از زمان انتشار/اعلام جدا باشد.
4. واحد، scale و basis هر ستون باید در پروفایل Feed مشخص باشد. نبود این اطلاعات به معنی رد/توقف ورودی است، نه حدس یا تبدیل.
5. همهٔ اعداد canonical با Decimal و یک‌بار ROUND_HALF_UP به SQLite INTEGER تبدیل می‌شوند؛ برای FX ابتدا ضرب در ۱۰ و سپس گردکردن انجام می‌شود.
6. صفر واقعی از NULL/مفقود جداست. interpolation، carry-forward یا پرکردن مقدار مفقود در ingestion مجاز نیست.
7. تکرار همان ورودی idempotent است. تعارض برای هویت منطقی واحد بدون قاعدهٔ revision یا تقدم منبع مصوب، رد می‌شود.
8. در صورت وجود چند منبع بازار، انتخاب منبع بر اساس ترتیب فایل یا آخرین ingestion ممنوع است؛ باید سیاست تقدم منبع تصویب شود.
9. publication/availability time منبع با ingestion time متفاوت است. نبود زمان منبع، استفادهٔ تاریخی PIT را ناممکن می‌کند.
10. CSV/XLSX قالب adapter هستند؛ فایل خام لازم نیست به‌عنوان دادهٔ canonical ذخیره شود.

## 5. یافته‌های ممیزی فعلی مدل و مسیرها — برگرفته از Master Packet

این بخش بازنویسی/تجمیع یافته‌های ثبت‌شده در بخش‌های 4.3 و 4.5 Master Working Packet است؛ بازبینی مستقیم کد در این مرحله انجام نشده است.

### 5.1 MarketDaily

- جدول ORM فعال: market_daily؛ مدل: MarketDaily.
- مسیر نوشتن ثبت‌شده: src/ingestion/market/ingestion.py::ingest_ohlc_csv.
- upsert ثبت‌شده از طریق find_market_daily_existing در src/ingestion/common/identity.py.
- مسیر خواندن ثبت‌شده: src/ingestion/market/queries.py.
- شرکت در مسیر فعلی با ticker جست‌وجو می‌شود.
- تاریخ ورودی CSV در اجزای Jalali ذخیره می‌شود و trade_date=None است.
- unique constraint گزارش‌شدهٔ فعلی (company_id, trade_date) است؛ چون trade_date در مسیر جلالی NULL می‌ماند، این قید به‌تنهایی یکتایی روزانهٔ جلالی را تضمین نمی‌کند.
- نیاز به بررسی unique constraint مبتنی بر Jalali components و رفتار upsert در برابر آن ثبت شده است.

**ریسک:** یکتایی منطقی قرارداد DB-DES-004 و یکتایی فیزیکی گزارش‌شده در ممیزی فعلی هنوز هم‌راستا اثبات نشده‌اند.

### 5.2 FXRate

- جدول ORM فعال: fx_rates؛ مدل: FXRate.
- مسیر نوشتن ثبت‌شده: src/ingestion/service.py::ingest_fx_rates و facade در src/ingestion/fx/ingestion.py.
- upsert ثبت‌شده از طریق find_fx_existing.
- تاریخ جلالی به‌صورت سه جزء ذخیره می‌شود و rate_date=None است.
- unique constraint گزارش‌شدهٔ فعلی (rate_date, currency_from, currency_to, rate_type) است؛ در نتیجه وقتی rate_date NULL است، این قید لزوماً یکتایی منطقی روز/نوع را تضمین نمی‌کند.
- مسیرهای خواندن FX هنوز در ممیزی قبلی کامل فهرست نشده‌اند.

**ریسک:** باید کلید یکتا و upsert بر پایهٔ اجزای جلالی و rate_type با یکدیگر و با داده‌های موجود تطبیق داده شوند.

### 5.3 ShareCountHistory و CorporateAction

- جدول‌های ORM فعال: share_count_history و corporate_actions.
- ممیزی قبلی writer فعال در مسیرهای ingestion بررسی‌شده پیدا نکرده است.
- مدل‌ها هنوز از SQL Date استفاده می‌کنند؛ معنا و مهاجرت تاریخ‌ها باید با قرارداد Jalali و تفکیک effective date از publication time تطبیق داده شود.
- مصرف‌کنندگان downstream به‌طور کامل فهرست نشده‌اند.
- Master Packet یک مصرف‌کنندهٔ forecast را ثبت می‌کند که تاریخ‌های ShareCountHistory و CorporateAction را با normalize_datetime(cutoff).date() مقایسه می‌کند؛ این مسیر نیازمند تطبیق با قرارداد تقویم و PIT است.

**ریسک:** وجود جدول، به‌تنهایی وجود مسیر ingestion معتبر یا سازگاری مصرف‌کننده را اثبات نمی‌کند.

### 5.4 Migration و تست

- migration شمارهٔ ۵ سه جزء Jalali را به market_daily اضافه می‌کند.
- migration شمارهٔ ۶ سه جزء Jalali را به fx_rates اضافه می‌کند.
- تست‌های Market/FX و Jalali در tree گزارش شده‌اند، اما ماتریس پوشش و انطباق آن‌ها با قرارداد جدید در گزارش فعلی اثبات نشده است.
- تست‌های migration موجود در SQLite in-memory به‌تنهایی وضعیت نصب‌های واقعی یا داده‌های legacy را اثبات نمی‌کنند.
- هیچ migration یا تستی در این بررسی اجرا نشده است.

## 6. شواهد لازم برای تکمیل DB-STD-005

برای هر Feed باید یک نمونهٔ واقعی و قابل انتساب به منبع در اختیار ممیزی قرار گیرد؛ حداقل:

### Market CSV
- یک فایل نمونهٔ واقعی و نام/نسخهٔ منبع آن؛
- header دقیق و چند ردیف دادهٔ نماینده، شامل مقادیر خالی/صفر در صورت وجود؛
- تعریف واحد و scale برای OHLC، close خام/تعدیل‌شده، volume و value؛
- تقویم و قالب دقیق تاریخ؛
- timezone/زمان انتشار یا توضیح صریح اینکه منبع چنین زمانی ارائه نمی‌کند؛
- تعریف رفتار فایل تکراری و اصلاحیهٔ منبع.

### FX input
- یک نمونه برای هر یک از FREE_MARKET و EXCHANGE_CENTER؛
- تعریف صریح اینکه نوع نرخ در ستون است یا از منبع/فایل مشخص می‌شود؛
- قالب عددی و واحد Toman/USD؛
- تاریخ جلالی و زمان انتشار/دسترس‌پذیری؛
- رفتار اصلاحیه و duplicate.

### Share count و CorporateAction
- نمونهٔ منبع واقعی یا تصریح اینکه در V1 فعلاً ورودی دستی/منبع دیگری دارند؛
- تعریف تاریخ اثر در برابر تاریخ انتشار؛
- مبنای شمارش سهم؛
- شناسهٔ رویداد، نوع رویداد و تاریخ‌های آن در صورت وجود.

بدون این شواهد، نباید نام ستون، نوع دادهٔ ورودی، required/optional بودن فیلدها یا source priority را نهایی کرد.

## 7. اقدامات بعدی و معیار بستن

| اقدام | خروجی مورد انتظار | وضعیت |
|---|---|---|
| دریافت نمونهٔ واقعی Market CSV و مشخصات منبع | Feed profile بازار با header، تاریخ، واحد و validation | BLOCKED — نمونه/مشخصات در اسناد فعلی موجود نیست |
| دریافت نمونهٔ FX برای هر دو نوع | Feed profile FX و mapping قطعی نوع نرخ | BLOCKED — نمونه/مشخصات در اسناد فعلی موجود نیست |
| تعیین منبع و قالب ShareCount/CorporateAction | تصمیم ورودی V1 و معنای تاریخ‌ها | OPEN |
| تطبیق کلید یکتا و upsert Market/FX | تصمیم سازگار با Jalali components و دادهٔ legacy | OPEN — نیازمند ممیزی کد/schema |
| فهرست‌کردن readerها و writerهای Share/Action و FX | call-site map کامل | OPEN |
| تطبیق consumerهای Share/Action با Jalali/PIT | قرارداد cutoff و تاریخ معتبر | OPEN |
| بررسی migrationهای 5 و 6 و داده‌های موجود | طرح migration امن و گزارش موارد مبهم | OPEN |

**نتیجه DB-STD-005:** PARTIAL. قرارداد دامنه و قواعد عمومی پذیرش روشن است، ولی استاندارد فایل واقعی قابل تصویب نیست تا نمونه‌های واقعی و مشخصات منبع فراهم شوند.

**نتیجه بخش Market/FX از DB-AUD-001:** PARTIAL. دو شکاف روشن در unique constraintهای فعلی MarketDaily و FXRate و چند شکاف در مسیرهای Share/CorporateAction ثبت شده‌اند. این گزارش جایگزین ممیزی مستقیم کد و schema نیست.

هیچ XLSX/CSV منبعی بازبینی نشد. هیچ کد، ORM، schema، migration، داده یا تستی تغییر نکرد و هیچ تستی اجرا نشد.


## 8. تکمیل ممیزی مستقیم کد — 2026-11-15

**دامنهٔ بررسی مستقیم:** مدل‌های ORM و مسیرهای فعال زیر در شاخهٔ جاری خوانده شدند:
- `src/models/market.py`, `src/models/fx.py`, `src/models/share_action.py`
- `src/ingestion/market/adapter.py`, `src/ingestion/market/ingestion.py`, `src/ingestion/market/queries.py`
- `src/ingestion/fx/adapter.py`, `src/ingestion/fx/ingestion.py`, بخش `ingest_fx_rates` در `src/ingestion/service.py`
- `src/ingestion/common/identity.py`, `src/ingestion/common/validation.py`, `src/ingestion/common/parsing.py`
- `src/forecast/queries.py::load_share_history`

این مرور، کدهای فوق را مستقیماً بررسی می‌کند؛ اما هنوز inventory همهٔ migrationها، همهٔ call-siteها، queryهای FX و تمام تست‌ها نیست. هیچ تستی اجرا نشد.

### 8.1 یافته‌های قطعی مدل‌ها و قیود

| دامنه | وضعیت فعلی مشاهده‌شده | مغایرت/ریسک نسبت به قرارداد |
|---|---|---|
| MarketDaily | `trade_date` nullable؛ سه جزء Jalali nullable؛ unique فقط روی `(company_id, trade_date)` | برای رکوردهای Jalali با trade_date=NULL یکتایی روز/شرکت enforce نمی‌شود؛ اجزای تاریخ نیز constraint کامل/اجباری ندارند |
| MarketDaily numeric | قیمت‌ها و value از نوع Numeric؛ volume و trade_count از نوع Integer | با قرارداد persistence عددی INTEGER برای همهٔ ورودی‌های عددی هم‌راستا نیست |
| FXRate | `rate_date` nullable؛ Jalali components nullable؛ unique روی `(rate_date,currency_from,currency_to,rate_type)` | برای نرخ‌های Jalali با rate_date=NULL یکتایی روز/نوع/جفت ارز enforce نمی‌شود |
| FXRate rate types | CheckConstraint شامل FREE_MARKET و چهار نوع قدیمی دیگر است | EXCHANGE_CENTER در constraint مدل وجود ندارد و انواع خارج از قرارداد V1 هنوز مجازند |
| FXRate numeric/provenance | `rate` از نوع Numeric؛ فقط source label ذخیره می‌شود | INTEGER canonical و نگهداری مقدار/واحد Toman منبع و publication/availability metadata در مدل دیده نمی‌شود |
| ShareCountHistory | effective_date از نوع SQL Date؛ unique روی company_id/effective_date؛ shares_outstanding Integer و capital Numeric | تقویم/معنای تاریخ با قرارداد Jalali تطبیق ندارد؛ basis شمارش در هویت/مدل نیست؛ provenance و publication time موجود نیست |
| CorporateAction | announcement_date/effective_date از نوع SQL Date؛ unique روی company_id/effective_date/action_type | شناسهٔ پایدار منبع، approval date، revision/status و publication/availability metadata در مدل دیده نمی‌شود؛ دو رویداد هم‌نوع در یک تاریخ ممکن است به‌اشتباه یکی فرض شوند |

### 8.2 Market adapter و writer

1. `load_ohlc_csv_rows` فقط وجود ستون تاریخ و ticker را الزامی می‌کند؛ واحد، scale و basis ستون‌های عددی در adapter احراز نمی‌شود.
2. ستون تعدیل‌شدهٔ منبع با aliasهایی مانند `final`/`adjclose` خوانده می‌شود؛ اگر مقدار آن خالی باشد، adapter مقدار `close` را به‌عنوان `adjusted_close` کپی می‌کند. این fallback، دو ورودی مستقل را مخلوط می‌کند و با قرارداد منبع‌محور adjusted close ناسازگار است.
3. `to_int` مقدار Decimal را با `int(...)` تبدیل می‌کند؛ بخش اعشاری truncate می‌شود، نه اینکه ROUND_HALF_UP مصوب اعمال شود.
4. writer شرکت را با ticker جست‌وجو می‌کند و در رکورد موجود، تمام مقادیر و source را بی‌قیدوشرط overwrite می‌کند. منبع متفاوت، revision، publication time و conflict بررسی نمی‌شوند؛ این رفتار last-write-wins است.
5. فایل دارای خطاهای ردیفی می‌تواند با رکوردهای معتبر دیگر commit شود؛ بنابراین writer فعلی برای یک batch mixed-validity رفتار all-or-nothing ندارد.
6. writer یک IngestionRun را STARTED می‌کند و در exception rollback کرده و یک FAILED run تازه ثبت می‌کند؛ این الگو از باقی‌ماندن canonical writes در exception جلوگیری می‌کند، اما خطاهای ردیفیِ جمع‌آوری‌شده مانع commit بقیهٔ ردیف‌ها نیستند.

### 8.3 FX adapter و writer

1. adapter فعلی ورودی XLSX دو ستونی (تاریخ و نرخ) است؛ این با قرارداد سطح دامنه‌ای CSV/XLSX قابل‌تعویض تعارض ندارد، اما Feed profile واقعی هنوز اثبات نشده است.
2. `rates_in_toman=True` مقدار نرخ را در adapter در ۱۰ ضرب می‌کند؛ DTO فقط `rate` canonical را حمل می‌کند و مقدار خام Toman/واحد آن را جداگانه حفظ نمی‌کند. بنابراین provenance تبدیل طبق قرارداد جدید کامل نیست.
3. FX DTO و adapter فقط rate_type را از whitelist فعلی می‌پذیرند؛ whitelist فعلی FREE_MARKET، OPERATIONAL، OFFICIAL، ESTIMATED و MANUAL_OPERATOR است و EXCHANGE_CENTER را نمی‌پذیرد. این با دو نوع مصوب V1 وارونه/ناسازگار است.
4. writer برای Jalali components یا Gregorian rate_date هویت می‌سازد، اما تاریخ Gregorian را برای Jalali row NULL می‌گذارد؛ این با unique constraint فعلی مشکل بند 5.2 را ایجاد می‌کند.
5. در صورت یافتن رکورد موجود، rate و source بدون بررسی مقدار متعارض، منبع یا revision overwrite می‌شوند؛ رفتار last-write-wins است.
6. آیتم‌های نامعتبر به failed count افزوده می‌شوند، ولی سایر آیتم‌ها commit می‌شوند؛ batch all-or-nothing نیست.
7. FXConversionRule model نیز rate_typeهای قدیمی را در CheckConstraint مجاز می‌داند و EXCHANGE_CENTER را در فهرست ندارد.
8. زمان انتشار/دسترس‌پذیری منبع و مقدار خام Toman در مدل/DTO بررسی‌شده مشاهده نشد.

### 8.4 Share / CorporateAction و مصرف‌کننده

1. در مدل‌های بررسی‌شده، ShareCountHistory و CorporateAction تعریف شده‌اند؛ در مسیرهای ingestion بررسی‌شده writer فعال برای آن‌ها مشاهده نشد. این نتیجه محدود به مسیرهای بررسی‌شده است و ادعای نبود writer در کل repository نیست.
2. `load_share_history` در `src/forecast/queries.py` تاریخ cutoff را با `normalize_datetime(cutoff).date()` به Gregorian date تبدیل می‌کند و با `effective_date` و `announcement_date` مقایسه می‌کند.
3. فیلتر CorporateAction از `coalesce(announcement_date, cutoff_date) <= cutoff_date` استفاده می‌کند؛ وقتی announcement_date NULL است، شرط عملاً آن رویداد را صرفاً بر اساس effective_date عبور می‌دهد. این رفتار با قاعدهٔ PIT قرارداد DB-DES-004 که زمان انتشار/دسترس‌پذیری نامعلوم را برای historical PIT غیرواجد شرایط می‌داند، سازگار نیست.
4. این consumer هنوز بر SQL Date تکیه دارد؛ تا تعیین طرح تاریخ Jalali و publication-time، تبدیل یا مهاجرت دادهٔ موجود نباید حدس زده شود.

### 8.5 شکاف‌های اولویت‌دار برای طراحی/اصلاح بعدی

| اولویت | شکاف | تصمیم/کار لازم |
|---|---|---|
| P0 | کلید یکتای Jalali در MarketDaily و FXRate | طراحی constraint/index و تطبیق با NULLها و legacy rows در DB-MIG-001؛ پیش از آن upsert قابل اتکا نیست |
| P0 | overwrite تعارض در Market و FX | قرارداد revision/source precedence و conflict handling؛ ممنوعیت last-write-wins |
| P0 | FX type catalog ناسازگار | هم‌راستاسازی constraint، validator، DTO و adapter با FREE_MARKET و EXCHANGE_CENTER |
| P0 | adjusted_close fallback به close | حذف fallback معنایی؛ NULL مستقل بماند مگر منبع adjusted close داده باشد |
| P1 | عددهای Numeric و truncation | پیاده‌سازی INTEGER + Decimal + ROUND_HALF_UP در مرز persistence و طرح migration |
| P1 | نبود provenance منبع FX و publication time | DTO/model contract برای source amount/unit و availability time |
| P1 | Share/Action تاریخ Gregorian و نبود PIT metadata | تعیین ورودی/تقویم/زمان انتشار و سپس طراحی migration و consumer |
| P1 | batch partial commit در Market/FX | هماهنگی transaction boundary و atomicity در DB-DES-005 |
| P2 | coverage کامل readerها/writerها/migrations/tests | ادامهٔ inventory repository و مقایسهٔ schema migration با ORM |

**نتیجهٔ به‌روزشدهٔ بخش Market/FX از DB-AUD-001:** PARTIAL. این گزارش اکنون یافته‌های مستقیم مدل‌ها و مسیرهای فوق را ثبت می‌کند؛ inventory کامل migrationها، همهٔ call-siteها، queryهای FX، schema واقعی DB و تست‌ها هنوز انجام نشده است.

**نتیجه DB-STD-005:** PARTIAL/BLOCKED در سطح Feed profile باقی می‌ماند؛ کد فعلی adapterها، نمونهٔ واقعی feed یا سند منبع محسوب نمی‌شود و header/واحد/scale را برای منبع ناشناخته تصویب نمی‌کند.

هیچ فایل XLSX/CSV منبعی بازبینی نشد. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 9. ممیزی مستقیم Migration Runner و مرزهای تراکنش — 2026-11-15

**دامنهٔ بررسی مستقیم:** `src/migrations/runner.py`، `src/core/database.py`، `src/models/audit.py`، `src/ingestion/common/run_tracker.py`، `src/ingestion/codal/ingestion.py`، `src/ingestion/codal/pipeline.py`، مسیرهای CODAL و FX در `src/ingestion/service.py` و `src/ingestion/market/ingestion.py` خوانده شدند. این بررسی، inventory کامل تمام 128 فایل Python یا تمام callerهای Session نیست؛ فقط call-siteهای صریحاً بررسی‌شده در زیر مبنای نتیجه‌اند. هیچ migration یا تستی اجرا نشد.

### 9.1 Migration Runner — نسخه‌های 1 تا 8

Migrationها به‌صورت توابع Python در یک فایل `src/migrations/runner.py` تعریف شده‌اند؛ فایل مستقل migration برای هر نسخه در tree جاری دیده نشد. فهرست اجرایی:

| Version | Name | رفتار مشاهده‌شده |
|---|---|---|
| 1 | `baseline_schema` | `Base.metadata.create_all(bind=engine)` |
| 2 | `mapping_and_derived_schema` | چند `ALTER TABLE` از طریق helperهای جداگانه و سپس `create_all` برای چهار جدول |
| 3 | `normalized_fact_multi_source_provenance` | `create_all` برای جدول provenance |
| 4 | `one_current_report_version` | بررسی duplicate در connection و سپس ساخت partial unique index در `engine.begin()` |
| 5 | `market_daily_jalali_components` | افزودن سه ستون Jalali به‌صورت additive |
| 6 | `fx_rates_jalali_components` | افزودن سه ستون Jalali به‌صورت additive |
| 7 | `forecast_version_repository` | ساخت دو جدول legacy forecast |
| 8 | `remove_forecast_output_persistence` | حذف دو جدول forecast با `DROP TABLE IF EXISTS` |

**یافته‌های تراکنشی مهم:**

1. `MigrationRunner.upgrade()` هر migration را اجرا می‌کند و پس از بازگشت تابع `apply`، رکورد `schema_migrations` را در یک `engine.begin()` جداگانه درج می‌کند. بنابراین تغییر schema و ثبت شمارهٔ migration یک تراکنش واحد نیستند. اگر DDL موفق شود ولی درج version marker شکست بخورد، اجرای بعدی ممکن است migration را دوباره اجرا کند؛ idempotency برخی عملیات این خطر را کاهش می‌دهد، اما atomicity کلی را تضمین نمی‌کند.
2. Migration 2 چند عملیات مستقل دارد: هر `_add_column_if_missing` در تراکنش جداگانه اجرا می‌شود و سپس `create_all` انجام می‌شود. شکست میانی می‌تواند schema نیمه‌اعمال‌شده باقی بگذارد، درحالی‌که version هنوز ثبت نشده است.
3. Migration 4 بررسی duplicate را خارج از تراکنش ساخت index انجام می‌دهد. این جدایی، فاصله‌ای میان precondition check و enforce شدن قید ایجاد می‌کند.
4. Migration 1 و برخی `create_all`ها در سطح فراخوانی `engine.begin()` واحد با درج version marker قرار ندارند.
5. Migration 8 حذف جدول انجام می‌دهد؛ این تغییر از نظر داده برگشت‌پذیر نیست مگر backup/restore یا بازسازی داده از منبع موجود باشد. وجود آن در تاریخچه، نیاز به backup/rollback strategy پیش از اجرای محیط واقعی را برجسته می‌کند.
6. Runner نسخه‌ها را به‌ترتیب اجرا می‌کند و در پایان شمارهٔ آخر را برمی‌گرداند؛ اما سازوکار ثبت checksum، قفل اجرای هم‌زمان migration، downgrade یا rollback عملیاتی در فایل بررسی‌شده مشاهده نشد. نبود آن‌ها در این فایل به‌تنهایی اثبات نبود در کل سامانه نیست.

### 9.2 Session و IngestionRun

- `SessionLocal` با `autocommit=False` و `autoflush=False` ساخته شده است؛ در فایل `src/core/database.py` وابستگی/مدیریت چرخهٔ عمر Session یا context manager مخصوص ingestion دیده نشد.
- مدل `IngestionRun` فقط `source`، زمان شروع/پایان، status، شمارنده‌های found/inserted/updated/failed و `error_log` را دارد. fingerprint منبع، source revision، adapter/profile/standard version، شمارندهٔ unchanged/out_of_scope/rejected و ساختار خطا در مدل مشاهده نشد.
- `start_run()` در `run_tracker.py` فقط add و flush می‌کند و commit نمی‌کند؛ `complete_run()` فقط فیلدها را تغییر می‌دهد و commit نمی‌کند؛ اما `fail_run()` خودش commit می‌کند. این APIها مرز تراکنش یکنواختی ندارند.
- مقدار `finished_at` در برخی مسیرها با `datetime.utcnow()` و در مسیرهای دیگر با UTC-aware سپس حذف timezone ساخته می‌شود؛ قرارداد زمانی و convention باید یکسان شود.

### 9.3 Call-siteهای تراکنش که مستقیماً مشاهده شدند

| مسیر | رفتار مشاهده‌شده | مغایرت با DB-DES-005 |
|---|---|---|
| `service.py::ingest_codal_report` | STARTED با flush؛ ساخت Report/ReportVersion/Facts؛ COMPL​ETED و canonical writes با یک commit؛ در exception rollback و سپس FAILED در commit جداگانه | الگوی کلی به atomicity نزدیک است؛ اما Run شروع‌شده در rollback از بین می‌رود و به‌جای update همان Run، رکورد FAILED جدید ساخته می‌شود. مسیر idempotent موجود بر اساس tracking ID و publication datetime، payload را مقایسه نمی‌کند و در صورت یافتن نسخه، شمارنده را در `records_updated` ثبت می‌کند |
| `service.py::ingest_fx_rates` | STARTED با flush؛ ردیف‌های نامعتبر فقط به شمارنده اضافه و از حلقه عبور می‌کنند؛ ردیف‌های معتبر upsert می‌شوند؛ در پایان COM​PLETED با commit؛ exception باعث rollback و درج FAILED جداگانه می‌شود | batch دارای ردیف نامعتبر همچنان با status=COMPLETED و بخشی از داده commit می‌شود؛ برخلاف رد کامل Ingestion Unit. تعارض موجود نیز overwrite می‌شود |
| `market/ingestion.py::ingest_ohlc_csv` | STARTED با flush؛ خطاهای parse/validation/company به شمارنده افزوده و ادامه می‌یابد؛ رکوردهای موجود overwrite می‌شوند؛ در پایان COMPLETED و داده با هم commit می‌شوند؛ exception rollback و FAILED جدید | پذیرش جزئی در حضور خطای ردیف؛ overwrite بدون revision/conflict؛ خطای empty/invalid CSV نیز FAILED را commit می‌کند ولی `records_failed=0` ثبت می‌شود |
| `codal/ingestion.py::ingest_codal_pdf` و `codal/pipeline.py` | در خطای acquisition/extraction/validation، rollback و سپس درج FAILED و commit؛ مسیر PDF legacy است | audit شکست مستقل است، اما مسیر جاری V1 نیست و نباید مبنای قرارداد Excel تلقی شود |

**نتیجه:** مسیر CODAL service از نظر یک commit برای Report/Version/Facts و FAILED audit جداگانه، به الگوی منطقی نزدیک‌تر است؛ اما lifecycle و idempotency آن کامل نیست. مسیرهای FX و Market صریحاً پذیرش جزئی و overwrite دارند و با DB-DES-005 ناسازگارند. این ناسازگاری‌ها فعلاً یافتهٔ ممیزی‌اند، نه مجوز اصلاح خودکار کد.

### 9.4 شکاف‌های مهم برای بستن ممیزی

1. تکمیل inventory تمام callerهای Session و همهٔ `commit()`/`rollback()` در کل `src/`، به‌ویژه seed، scripts، forecast و سایر سرویس‌های مصرف‌کننده.
2. تطبیق تمام مدل‌ها و ORM metadata با migration history و schema واقعی دیتابیس‌های موجود؛ این مرحله به دسترسی و snapshot از DB واقعی نیاز دارد و با خواندن کد جایگزین نمی‌شود.
3. تعیین راهبرد atomicity برای خود migrationها: transaction-per-migration شامل DDL و version marker در حد پشتیبانی SQLite، قفل اجرای هم‌زمان، تشخیص migration نیمه‌اعمال‌شده و backup/restore.
4. بازطراحی IngestionRun و tracker برای lifecycle واحد STARTED→COMPLETED/FAILED، حفظ audit شکست بدون partial canonical writes و ثبت metadata لازم.
5. حذف row-level partial acceptance در Market/FX و پیاده‌سازی duplicate/conflict/revision مطابق DB-DES-005.
6. بررسی تست‌های موجود به‌صورت ایستا و تدوین ماتریس تست؛ تست‌ها اجرا نشدند.

**وضعیت DB-AUD-001:** PARTIAL. Migration runner نسخه‌های 1–8 و چند مرز تراکنش مهم مستقیماً بررسی شدند؛ اما inventory کامل call-siteها، schema واقعی پایگاه‌های موجود، تمام readerها و تست‌ها هنوز بسته نشده‌اند. هیچ XLSX/CSV منبعی بررسی نشد. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 10. مرور ایستای call-siteهای تکمیلی و تست‌های موجود — 2026-11-15

### 10.1 Session lifecycle و write entry points تکمیلی

- `src/scripts/seed_data.py` تنها مصرف مستقیم `SessionLocal` در فایل‌های اجرایی تکمیلیِ این مرحله بود: یک Session می‌سازد، صنایع و Metricهای پایه را با check-before-insert اضافه می‌کند، در پایان یک `commit()` دارد، در exception یک `rollback()` انجام می‌دهد و در `finally` می‌بندد. این الگو برای seed یک batch واحد است، اما مدیریت خطا exception را پس از rollback جذب و فقط چاپ می‌کند؛ بنابراین caller ممکن است از شکست seed با exit status موفق مطلع نشود.
- `src/scripts/init_db.py` از نظر call-site صریح commit/rollback ندارد؛ migration را از مسیر runner انجام می‌دهد.
- `src/scripts/migrate_db.py` صرفاً `MigrationRunner.upgrade()` را فراخوانی می‌کند و transaction دیگری در خود script ندارد.
- در فایل‌های `forecast/queries.py`، readهای مستقیم با `session.execute()` برای queryهای history/share/action مشاهده شدند؛ این مسیرها read-only هستند و transaction write در آن‌ها مشاهده نشد. وجود read call-siteهای دیگر در تمام forecast/market/valuation و سایر 128 فایل هنوز به‌صورت exhaustively خط‌به‌خط بسته نشده است.
- فایل‌های `src/ingestion/fx/ingestion.py` و `src/ingestion/market/queries.py` در بررسی صریح این مرحله commit/rollback نداشتند؛ writer FX در `src/ingestion/service.py` و writer Market در `src/ingestion/market/ingestion.py` قرار دارند.
- helperهای `src/ingestion/common/idempotency.py` و `identity.py` در نسخه‌های بررسی‌شده transaction boundary ندارند؛ identity helpers queryهای موجود را پیدا می‌کنند و خودشان commit نمی‌کنند.

### 10.2 شواهد تستیِ ناسازگار با قرارداد جدید

تست‌ها اجرا نشدند؛ فقط source آن‌ها خوانده شد.

| تست/فایل | رفتاری که تست فعلی تثبیت می‌کند | ارزیابی در برابر DB-DES-005 |
|---|---|---|
| `test_ingestion_fx.py::test_fx_idempotent_upsert_jalali` | ارسال دوبارهٔ همان هویت با نرخ متفاوت باید رکورد قبلی را overwrite کند و `records_updated=1` شود | این رفتار last-write-wins است و با duplicate/conflict و immutable revision ناسازگار است |
| `test_ingestion_fx.py::test_invalid_rate_type_and_non_positive_rate_fail_explicitly` | از چهار ردیف، سه ردیف نامعتبر می‌شوند اما یک ردیف معتبر commit می‌شود؛ status همچنان COMPLETED است | صریحاً partial acceptance را به‌عنوان رفتار مورد انتظار تثبیت می‌کند؛ باید در بازطراحی تست به رد کل batch تبدیل شود |
| `test_ingestion_ohlc.py::test_ingest_ohlc_idempotent` | اجرای دوبارهٔ همان CSV رکوردها را update می‌کند؛ تعداد ردیف ثابت می‌ماند | idempotency با overwrite پیاده شده، نه unchanged/no-op برای payload یکسان و conflict برای payload متفاوت |
| `test_codal_extraction.py` | acquisition/extraction failure بدون Report/RawFinancialFact را می‌سنجد؛ نسخهٔ دوم با publication date متفاوت، ReportVersion جدید می‌سازد | پوشش PDF legacy است؛ fingerprint/replay یک source revision یکسان با payload متفاوت، atomicity چند fact در failure میانی و حفظ همان Run در FAILED را کامل نمی‌آزماید |
| `test_stage1_database_integrity.py` | migration از صفر به نسخهٔ 8 و اجرای مجدد بدون تغییر نسخه را بررسی می‌کند؛ Migration 8 جدول‌های legacy forecast را حذف می‌کند و برخی داده‌های دیگر را حفظ می‌کند | happy-path/idempotent upgrade را پوشش می‌دهد؛ crash بین DDL و version marker، migration نیمه‌اعمال‌شده، اجرای هم‌زمان و recovery/backup آزموده نشده‌اند |
| `test_stage1_database_architecture.py` | ساخت دادهٔ normalized و روابط provenance را با commit مستقیم در تست انجام می‌دهد | تست integrity دامنه‌ای است، نه آزمون transaction boundary سرویس ingestion |

**نتیجهٔ تستی:** بخشی از تست‌های فعلی نه‌فقط فاقد پوشش قرارداد جدیدند، بلکه رفتارهای قدیمیِ partial acceptance و overwrite را به‌عنوان انتظار صحیح ثبت کرده‌اند. این تست‌ها هنگام اجرای مرحلهٔ implementation باید بازنویسی شوند؛ در این مرحله هیچ تستی تغییر یا اجرا نشد.

### 10.3 ماتریس مغایرت اجراییِ فعلی با DB-DES-005

| الزام قرارداد | وضعیت مشاهده‌شده | اولویت پیگیری |
|---|---|---|
| یک Ingestion Unit اتمیک؛ hard error کل batch را رد کند | Market و FX ردیف‌های نامعتبر را کنار می‌گذارند و بقیه را commit می‌کنند | بحرانی |
| identical identity + identical payload = no-op | Market/FX در اجرای مجدد شمارندهٔ updated دارند؛ FX تست مقدار را overwrite می‌کند | بحرانی |
| identical identity + different payload = conflict؛ بدون overwrite | Market/FX مقدار موجود را بازنویسی می‌کنند | بحرانی |
| audit STARTED/COMPLETED/FAILED برای همان Run | مسیرهای اصلی در rollback رکورد STARTED را از دست می‌دهند و FAILED جدید می‌سازند؛ tracker نیز fail_run را جداگانه commit می‌کند | بالا |
| audit metadata شامل source fingerprint/revision و standard/adapter version | مدل فعلی این فیلدها را ندارد | بالا |
| شمارنده‌های دقیق inserted/updated/unchanged/rejected/out_of_scope | مدل فعلی فقط found/inserted/updated/failed دارد؛ معنای updated در CODAL نیز برای replay به‌کار رفته است | متوسط |
| migration و version marker با recovery امن | migration runner این دو را در تراکنش واحد تضمین نمی‌کند؛ crash recovery و concurrency coverage وجود ندارد | بالا |
| caller واحد مالک transaction باشد | writerها خودشان commit/rollback می‌کنند؛ helperهای audit مرز یکنواخت ندارند | بالا |
| تست‌های failure injection، rollback و retry | در تست‌های بررسی‌شده پوشش کافی مشاهده نشد؛ تست‌ها اجرا نشده‌اند | بالا |

### 10.4 حدود نتیجه‌گیری و موارد باز

این مرحله یک مرور هدفمند از فایل‌های اجرایی و تست‌های مرتبط با DB/ingestion بود، نه ادعای اثبات نبود هر commit یا query در کل مخزن. GitHub tree شامل 128 فایل Python در `src/` است؛ همهٔ آن‌ها از نظر تمام read/write call-siteها خط‌به‌خط ممیزی نشده‌اند. همچنین هیچ فایل DB واقعی، XLSX یا CSV منبع بررسی نشده است. برای تکمیل قطعی inventory باید همهٔ مسیرهای فراخوانی Session در سرویس‌ها و مصرف‌کنندگان و schema واقعی DBهای عملیاتی جداگانه بررسی شوند.

**وضعیت DB-AUD-001:** PARTIAL. مرور هدفمند transaction entry points، seed script، readerهای مشخص و تست‌های مرتبط اضافه شد. شکاف‌های مهم قرارداد با تست‌های فعلی شناسایی و اولویت‌بندی شدند؛ اما inventory کامل تمام 128 فایل، تمام readerها و schema واقعی DB هنوز باز است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.



## 11. مرور هدفمند مصرف‌کنندگان downstream و انتخاب PIT — 2026-11-15

### 11.1 مسیرهای خواندن مالی و انتخاب نسخه

فایل‌های `src/forecast/queries.py`، `src/core/point_in_time.py`، مدل‌های `report.py`، `normalized.py` و `period.py` مستقیماً خوانده شدند.

1. **PIT مالی در Forecast:** تابع `_period_rows()` در `forecast/queries.py` شرط `ReportVersion.publication_datetime <= cutoff` را پیش از گروه‌بندی اعمال می‌کند؛ بنابراین در همین query نسخه‌های منتشرشده بعد از cutoff وارد نمی‌شوند. این نکته مثبت است، اما ترتیب انتخاب نسخه با قرارداد چهارسطحی DB-DES-001 منطبق نیست.
2. **اولویت نسخه:** `_latest_per_metric()` برای هر Metric و Period صرفاً بیشترین `publication_datetime` را انتخاب می‌کند. `ReportVersion` دارای `is_restated` است، اما مدل مشاهده‌شده فیلد وضعیت حسابرسی ندارد؛ query نیز هیچ رتبه‌بندی AUDITED/UNAUDITED و RESTATED/ORIGINAL انجام نمی‌دهد. در نتیجه «جدیدترین انتشار» ممکن است بر نسخه‌ای با اولویت قراردادی پایین‌تر غلبه کند. این مغایرت در انتخاب نسخهٔ Forecast مشاهده شد؛ رفتار نهایی باید با چهار سطح مصوب و قواعد tie-break همسو شود.
3. **ترتیب Period:** `load_financial_fact_periods()` دوره‌ها را با `sorted(period_id)` مرتب می‌کند و `load_financial_facts()` آخرین عضو فهرست را به‌عنوان آخرین دوره برمی‌دارد. قرارداد DB-DES-003 ترتیب واقعی زمانی/تقویم مالی شرکت را می‌خواهد؛ شناسهٔ افزایشی به‌تنهایی شاهد ترتیب زمانی نیست. باید ترتیب بر اساس تاریخ پایان واقعی و قواعد دورهٔ شرکت باشد و ابهام/تعارض دوره‌ها fail-closed شود.
4. **انتخاب عمومی ReportVersion:** `src/core/point_in_time.py::select_report_version()` نسخه‌ها را فقط با `publication_datetime DESC` و سپس `version_number DESC` مرتب می‌کند؛ چهار سطح اولویت مصوب را اعمال نمی‌کند. این helper در فایل‌های بررسی‌شده call-site downstream مشخصی نداشت؛ وجود helper به‌تنهایی اثبات استفاده در همهٔ مسیرها نیست.
5. **دامنهٔ Fact:** query Forecast از `NormalizedFinancialFact.company_id` و `ReportVersion` استفاده می‌کند، اما در این query سازگاری company گزارش/نسخه با company fact و period با شرکت/گزارش به‌صورت join condition یا assertion مستقل بررسی نمی‌شود. این invariant باید در schema/service/query enforce شود؛ این مرور فقط نبود کنترل صریح در همین مسیر را ثبت می‌کند.

### 11.2 Share/CorporateAction و PIT

- `load_share_history()` cutoff را با `normalize_datetime(cutoff).date()` به تاریخ Gregorian تبدیل می‌کند و آن را با `effective_date` در مدل‌های Share/Action مقایسه می‌کند؛ این با قرارداد Jalali-native DB-DES-003/004 سازگار نیست، مگر آنکه قرارداد مستقل و معتبر برای همین ستون‌ها اثبات شود.
- مدل‌های `ShareCountHistory` و `CorporateAction` که خوانده شدند، `effective_date` دارند اما timestamp انتشار/اعلان قابل اتکای PIT و revision metadata ندارند. در CorporateAction، `announcement_date` از نوع Date و nullable است، نه publication timestamp.
- شرط `coalesce(CorporateAction.announcement_date, cutoff_date) <= cutoff_date` مقدار announcement_date تهی را به cutoff جاری تبدیل می‌کند؛ در نتیجه ردیفی با زمان اعلان نامعلوم از فیلتر زمانی عبور می‌کند. این دقیقاً fail-closed نیست و می‌تواند اطلاعاتی را که زمان در دسترس‌شدنش معلوم نیست در محاسبه وارد کند.
- Share history نیز فقط بر اساس effective_date فیلتر می‌شود؛ تاریخ اثر اقتصادی، زمان انتشار/قابل‌دسترس‌شدن اطلاعات را اثبات نمی‌کند. بدون publication/availability metadata، PIT تاریخی قابل تضمین نیست.

### 11.3 Market، Valuation و Decision

- `ingestion/market/queries.py` قیمت و تاریخچه را با اجزای Jalali و شرط on-or-before انتخاب می‌کند؛ duplicate Jalali date را صریحاً رد می‌کند و adjusted close را در صورت وجود بر close ترجیح می‌دهد. این read-side با تقویم Jalali سازگار است.
- بااین‌حال، `MarketDaily` در مدل بررسی‌شده timestamp انتشار/قابل‌دسترس‌شدن منبع یا revision ندارد. انتخاب Market بر اساس تاریخ معامله/مشاهدهٔ Jalali است، نه زمان انتشار داده؛ بنابراین انتخاب تاریخیِ «آنچه در cutoff واقعاً در دسترس بوده» هنوز قابل اثبات نیست. این محدودیت جدا از شرط trade-date <= as-of است.
- `valuation/service.py` از `select_market_price_as_of()` استفاده می‌کند و Jalali as-of/source date و price basis را در metadata خروجی نگه می‌دارد؛ ولی helper بازار، مطابق قرارداد موجود، آخرین قیمت dated on-or-before را برمی‌گزیند و publication-time PIT ندارد.
- `decision/service.py` تطابق company و period بین Forecast و FundamentalScore و تطابق company در MarketResult را بررسی می‌کند؛ اما timestamp/cutoff و as-of Jalali مشترک میان MarketResult، Forecast، Score و Valuation را در این boundary تطبیق نمی‌دهد. این orchestration boundary به‌تنهایی تضمین نمی‌کند ورودی‌هایش از یک PIT snapshot مشترک آمده باشند.

### 11.4 ماژول‌های محاسباتی pure/in-memory

- `trend/engine.py` تصریح می‌کند که caller باید سری دادهٔ PIT-filtered را تحویل دهد؛ engine خود query یا فیلتر انتشار انجام نمی‌دهد.
- `scoring/engine.py` و `market/engine.py` موتورهای محاسباتی‌اند و persistence ندارند. `market/service.py` تاریخچه را از query Jalali می‌گیرد و آن را به engine می‌دهد.
- `evaluation/pipeline.py` داده‌های Forecast/Actual را از ورودی‌های از پیش آماده‌شده دریافت می‌کند و منطق selection/validation داخلی Stage 6 خودش را دارد؛ این مسیر جایگزین ReportVersion selector مالی DB-DES-001 نیست و نباید قواعد outcome publication آن با PIT ورودی‌های Forecast یکی فرض شود.
- در فایل‌های مصرف‌کنندهٔ بررسی‌شده write/commit دیتابیسی مشاهده نشد؛ این نتیجه محدود به همین فایل‌هاست، نه تمام 128 فایل Python.

### 11.5 جمع‌بندی مغایرت‌ها و اقدام بعدی

| موضوع | شاهد مستقیم | اثر/ریسک | اقدام لازم |
|---|---|---|---|
| رتبه‌بندی نسخهٔ مالی | `_latest_per_metric()` و `select_report_version()` فقط جدیدترین publication را می‌گیرند | عدم رعایت چهار سطح AUDITED/RESTATED | تعریف یک selector مشترک، fail-closed برای status نامعلوم و tie-break مصوب |
| وضعیت حسابرسی | `ReportVersion` فیلد `is_restated` دارد اما audit status مشاهده نشد | اجرای اولویت چهارگانه با مدل فعلی کامل نیست | تعیین منبع/فیلد وضعیت حسابرسی در مدل هدف؛ بدون حدس از نبود فیلد |
| آخرین Period | مرتب‌سازی `period_id` | انتخاب اشتباه آخرین دوره در صورت عدم تطابق ID و chronology | مرتب‌سازی بر تاریخ/تقویم واقعی و enforce هویت دوره |
| PIT سهام/اقدام شرکتی | Gregorian cutoff در برابر Dateهای مدل؛ announcement تهی با coalesce پذیرفته می‌شود | look-ahead یا تقویم ناسازگار | Jalali-native effective dates و publication/availability timestamp اجباری؛ missing = ineligible |
| PIT بازار | MarketDaily فاقد publication timestamp در مدل بررسی‌شده | تاریخ معامله، زمان دسترسی تاریخی را ثابت نمی‌کند | ثبت source availability/publication metadata یا محدودکردن صریح ادعای PIT |
| هم‌ترازی Stage 9 | کنترل identity دارد، نه cutoff/as-of مشترک | ترکیب خروجی‌های متعلق به زمان‌های متفاوت | قرارداد snapshot/cutoff مشترک در boundary |
| Trend/Scoring engines | caller-owned PIT filtering | امکان ورودی ناسازگار در caller | audit call-siteهای باقی‌مانده و تست مرزی در implementation |

**محدودیت دامنه:** این بخش مرور هدفمند 9 فایل downstream و مدل‌های مرتبط است؛ نه inventory کامل تمام queryها، call-siteها یا تمام 128 فایل Python. فایل‌های XLSX/CSV منبع و دیتابیس عملیاتی بررسی نشده‌اند. در نتیجه دربارهٔ داده‌های واقعی، وضعیت تاریخی نسخه‌ها یا صحت مقادیر منبع ادعایی نمی‌شود.

**وضعیت DB-AUD-001:** PARTIAL. این مرحله مصرف‌کنندگان اصلی Forecast/Market/Valuation/Decision و helper PIT را در سطح فایل‌های مشخص بررسی کرد و چند مغایرت مهم با DB-DES-001/003/004 ثبت شد. هنوز inventory کامل همهٔ readerها و writerها، تطبیق schema واقعی DB، و بررسی تمام call-siteهای Session باقی است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.



## 12. مرور تکمیلی Stage 2 KPI، Stage 5 Share PIT و مرزهای runtime — 2026-11-15

### 12.1 Forecast و دادهٔ سهام: مغایرت PIT تأییدشده در query، builder و تست

فایل‌های `src/forecast/queries.py`، `src/forecast/builder.py`، `src/forecast/service.py` و بخش‌های مرتبط `src/tests/test_stage5_forecast.py` بررسی شدند.

1. `load_share_history()` تاریخ cutoff را با `normalize_datetime(cutoff).date()` به Gregorian تبدیل می‌کند و برای `ShareCountHistory` فقط `effective_date <= cutoff_date` را اعمال می‌کند. هیچ publication/availability timestamp برای ShareCountHistory در این مدل/فیلتر دیده نشد؛ تاریخ اثر، زمان آگاهی از داده را ثابت نمی‌کند.
2. برای CorporateAction، query از `coalesce(announcement_date, cutoff_date) <= cutoff_date` استفاده می‌کند؛ مقدار اعلان تهی عملاً با خود cutoff جایگزین و واجد شرایط می‌شود.
3. `build_weighted_average_shares()` نیز فقط وقتی اقدام را رد می‌کند که `announcement_date` یک `date` باشد و بعد از cutoff قرار گیرد. مقدار None رد نمی‌شود.
4. نکتهٔ مهم‌تر: تست `test_null_announcement_action_is_treated_as_knowable_in_production_path` این رفتار را صریحاً تأیید می‌کند و انتظار دارد اقدام شرکتی بدون announcement date در EPS اعمال شود. این تست صرفاً پوشش ناکافی نیست؛ رفتار مغایر با اصل PIT fail-closed را به‌عنوان رفتار مطلوب تثبیت کرده است.
5. این رفتار با قرارداد مصوب DB-DES-001/003 و قاعدهٔ DB-DES-004 که زمان انتشار/قابل‌دسترس‌شدن نامعلوم را برای PIT تاریخی غیرواجدشرایط می‌داند، ناسازگار است. تا زمانی که مالک قاعدهٔ معتبر دیگری تصویب نکند، missing announcement/publication باید از PIT تاریخی حذف شود؛ نباید تاریخ cutoff به‌عنوان زمان انتشار فرض شود.
6. `build_weighted_average_shares()` تاریخ‌های `date` را به‌صورت عمومی می‌پذیرد و معنای تقویم را در type/argument مشخص نمی‌کند. اتصال آن به مدل‌های Share/Action فعلی که Gregorian Date دارند با قرارداد Jalali-native هدف نیازمند تعیین تکلیف صریح است.

### 12.2 Stage 2 KPI و محاسبات دوره‌ای

- `src/kpi/engine.py`، `industry.py` و `schema.py` در مسیر بررسی‌شده موتورهای pure هستند: دادهٔ مالی و `period_id` را از caller می‌گیرند؛ Session یا query ندارند و persistence مشاهده نشد. بنابراین اعتبار زمانی/نسخه‌ای دادهٔ ورودی مسئولیت caller است و از خود KPI engine تضمین نمی‌شود.
- `KPIResult` فقط `company_id`، `period_id`، کد، مقدار، واحد، quality و calculation timestamp دارد؛ cutoff، report_version provenance، دورهٔ دقیق یا temporal basis در خود نتیجه دیده نشد.
- `src/kpi/period_utils.py::calculate_ttm()` صرفاً چهار مقدار آخر فهرست را جمع می‌کند و نوع دوره، پیوستگی فصل‌ها، YTD در برابر standalone، تاریخ پایان، یا duplicate/missing quarter را کنترل نمی‌کند. این تابع با قرارداد TTM runtime-only تناقضی از نظر persistence ندارد، اما ورودی‌های آن باید از caller به‌صورت چهار جریان فصلی مستقل و معتبر آماده شوند؛ استفادهٔ مستقیم از چهار YTD یا چهار مقدار غیرمتوالی نتیجهٔ نادرست می‌دهد.
- در فایل‌های KPI بررسی‌شده، اتصال مستقیم به FinancialFact/ReportVersion یا selector PIT یافت نشد. این امر به معنی نبود چنین اتصال در کل repository نیست؛ تنها مسیرهای خوانده‌شده pure و caller-fed هستند.
- زمان محاسبهٔ KPI در `industry.py` با UTC تولید و timezone آن حذف می‌شود. این timestamp محاسبه است، نه publication/availability time داده و نباید جای cutoff یا provenance منبع استفاده شود.

### 12.3 مرز سرویس و persistence خروجی‌ها

- `forecast/service.py` صریحاً Session را از caller می‌گیرد و commit نمی‌کند؛ queryها خواندنی‌اند و ForecastResult در runtime برگردانده می‌شود.
- `valuation/service.py` قیمت را از MarketDaily می‌خواند، نتیجهٔ Valuation را در حافظه می‌سازد و provenance قیمت را در metadata خروجی می‌گذارد؛ write/commit مشاهده نشد.
- `market/service.py` تاریخچهٔ Jalali را به MarketEngine می‌دهد و persistence ندارد.
- `decision/service.py` Forecast، FundamentalScore و MarketSignal را orchestrate می‌کند؛ identity شرکت/دوره را برای برخی ورودی‌ها کنترل می‌کند، اما هیچ cutoff یا availability timestamp مشترک را در خود اشیای ورودی تطبیق نمی‌دهد.
- `models/forecast.py` هنوز مدل‌های جداگانهٔ LegacyForecast را در `LegacyForecastBase` تعریف می‌کند، درحالی‌که migrationهای بررسی‌شده جدول‌های forecast legacy را در نسخهٔ 8 حذف می‌کنند. در مسیرهای سرویس Stage 5 که اینجا بررسی شدند، استفاده از این مدل legacy مشاهده نشد؛ inventory import/reference کل repository برای تعیین اینکه آیا کد مرده یا وابستگی پنهان باقی مانده، هنوز کامل نیست.

### 12.4 شواهد تست و اقدام‌های ضروری

| موضوع | شاهد | نتیجهٔ ممیزی | اقدام لازم |
|---|---|---|---|
| Announcement تهی | query coalesce + builder شرطی + تست `test_null_announcement_action_is_treated_as_knowable_in_production_path` | رفتار صریحاً PIT را با فرض دسترس‌پذیری نامعلوم نقض می‌کند | تغییر سیاست به fail-closed؛ بازنگری تست و مدل metadata |
| PIT ShareCountHistory | فقط effective_date فیلتر می‌شود | دادهٔ backdated می‌تواند look-ahead ایجاد کند | publication/availability timestamp اجباری و فیلتر پیش از انتخاب |
| تقویم Share/Action | Gregorian Date و `date()` cutoff | با Jalali-native هدف ناهم‌راستا | تعیین مدل تاریخ canonical و migration strategy؛ بدون تبدیل ضمنی |
| TTM | جمع چهار عدد آخر بدون temporal metadata | خطر جمع YTD، فصل نامتوالی یا دوره‌های نامتجانس | ورودی چهارتایی با quarter identity/standalone basis معتبر یا helper سخت‌گیرتر |
| KPI provenance | خروجی فقط period_id و calculation timestamp دارد | قابلیت بازسازی PIT از KPIResult به‌تنهایی کافی نیست | انتقال provenance/cutoff در runtime result یا قرارداد صریح caller |
| Legacy Forecast ORM | `LegacyForecastBase` در برابر migration حذف جدول | احتمال مدل بلااستفاده یا reference باقی‌مانده | inventory تمام importها و references پیش از حذف/تغییر |

**محدودیت دامنه:** این مرحله فقط فایل‌های مشخص‌شده و تست مرتبط Stage 5 را مرور کرد؛ تستی اجرا نشد. هیچ XLSX/CSV منبع، دیتابیس عملیاتی، یا تمام import/referenceهای repository بررسی نشده است. بنابراین دربارهٔ داده‌های واقعی یا نبود قطعی استفاده از LegacyForecast در کل برنامه ادعایی نمی‌شود.

**وضعیت DB-AUD-001:** PARTIAL. این مرحله مغایرت PIT در اقدام شرکتی بدون تاریخ اعلان را با شاهد query، builder و تست مشخص کرد و محدودیت‌های دوره‌ای KPI/TTM را ثبت کرد. inventory کامل read/write و importها، schema واقعی DB، و مسیر migration ایمن همچنان باز است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 13. ردیابی مدل‌های نرمال‌شده، مسیر CODAL و مدل‌های Legacy Forecast — 2026-11-15

### 13.1 مسیر واقعی CODAL در برابر مصرف‌کنندهٔ Stage 5

فایل‌های `src/ingestion/service.py`، `src/forecast/queries.py`، `src/models/normalized.py` و تست معماری Stage 1 بررسی شدند.

1. مسیر خواندن Stage 5 در `forecast/queries.py` مستقیماً از `NormalizedFinancialFact` به‌همراه `FinancialMetric`، `FinancialPeriod` و `ReportVersion` می‌خواند؛ فیلتر `publication_datetime <= cutoff` پیش از انتخاب اعمال می‌شود. این مسیر به `RawFinancialFact` متصل نیست.
2. مسیر CODAL در `ingestion/service.py::ingest_codal_report` (تابع persistence گزارش CODAL) یک `ReportVersion` و مجموعه‌ای از `RawFinancialFact` ایجاد می‌کند. در همین تابع، ایجاد `MappingDecision`، ساخت `NormalizedFinancialFact` یا ایجاد bridgeهای `NormalizedFinancialFactInput` مشاهده نشد.
3. بنابراین در مسیر بررسی‌شده، خروجی ingestion مستقیماً به ورودی Stage 5 تبدیل نمی‌شود. تست `test_stage1_database_architecture.py` ساخت دستی Raw facts، MappingDecision و Normalized fact را برای آزمون مدل نشان می‌دهد؛ این تست مسیر production end-to-end را اثبات نمی‌کند.
4. تابع CODAL برای tracking ID و publication datetime یکسان، وجود ReportVersion را بررسی می‌کند و سپس شمارش RawFinancialFactهای آن را در `records_updated` می‌گذارد و COMPLETED برمی‌گرداند؛ مقایسهٔ payload ورودی با payload ذخیره‌شده در این شاخه دیده نشد. این رفتار با DB-DES-001/005 که identical replay را unchanged/no-op و payload متعارض را reject می‌کند، هم‌راستا نیست.
5. همین تابع پس از exception، transaction را rollback و یک IngestionRun جدید FAILED می‌سازد؛ بنابراین STARTED audit اولیه حفظ نمی‌شود. این مورد با یافته‌های بخش 9 دربارهٔ lifecycle ناسازگار Run سازگار است.

### 13.2 تعارض مدل‌های ORM با قرارداد منطقی

- `RawFinancialFact` ستون‌های raw label، unit، currency و حتی source_row/source_column را در مدل دائمی نگه می‌دارد. قرارداد منطقی فعلی DB-DES-001/002 می‌گوید raw Excel rows و locatorهای دقیق جزو canonical persistence نیستند. باید روشن شود این جدول legacy/موقت است یا هنوز بخشی از طرح فعال؛ این ممیزی به‌تنهایی حذف فیزیکی آن را تجویز نمی‌کند.
- `NormalizedFinancialFact` مقدار را در `Numeric(30,4)` با نام `value_irr` ذخیره می‌کند، درحالی‌که قرارداد جدید canonical input بر SQLite INTEGER، حفظ unit/basis منبع و هویت کلید شامل ReportVersion + period + metric + approved dimensions تأکید دارد. مدل فعلی unique key شامل company/period/metric/source version است و هیچ approved dimension identity در آن دیده نشد؛ precision و naming نیز با قرارداد جدید هم‌راستا نیست.
- `DerivedFinancialFact` و `DerivedFinancialFactInput` جداول persistence برای خروجی محاسبه و lineage مشتق دارند؛ این با تصمیم runtime-only بودن محاسبات/خروجی‌ها تعارض دارد. پیش از migration باید مصرف‌کنندگان و دادهٔ موجود مشخص شوند؛ این گزارش وضعیت DB واقعی را بررسی نکرده است.
- `MappingRule` و `MappingDecision` نسخه و وضعیت review دارند، اما مدل نشان‌داده‌شده به‌تنهایی تضمین نمی‌کند هر Fact به نسخهٔ دقیق IndustryStandard/ExtractionStandard متصل باشد. `normalization_rule_id` نیز Integer nullable بدون FK قابل مشاهده است.
- `ReportVersion` publication datetime و is_restated دارد، اما audit status موردنیاز اولویت چهارگانه در مدل بررسی‌شده وجود ندارد؛ بخش 11 این محدودیت انتخاب PIT را نیز ثبت کرده است.
- `FinancialPeriod` از Gregorian SQL Date و انواع MONTH/QUARTER/SEMI_ANNUAL/NINE_MONTH/ANNUAL/TTM استفاده می‌کند؛ با DB-DES-003 که Jalali-native، INSTANT/DURATION و TTM runtime-only را می‌خواهد، نیازمند بازطراحی/مهاجرت است. این مشاهده مدل ORM است، نه بررسی مقادیر واقعی DB.

### 13.3 مدل‌های Forecast قدیمی

- `src/models/forecast.py`، `ForecastVersion` و `ForecastInputRefModel` را در `LegacyForecastBase` مجزا تعریف می‌کند و docstring می‌گوید این metadata برای اجرای migration تاریخی 7 است؛ migration 8 جداول forecast را حذف می‌کند.
- در مسیرهای Stage 5 service بررسی‌شده، import یا query این ORMها مشاهده نشد. اما inventory کامل تمام importها/references در کل repository در این مرحله انجام نشده؛ بنابراین حکم حذف قطعی یا dead code صادر نمی‌شود.

### 13.4 ماتریس شکاف و اقدام لازم

| شکاف | شاهد مستقیم | پیامد | اقدام بعدی |
|---|---|---|---|
| CODAL فقط Raw می‌نویسد | `ingest_codal_report` و Stage 5 query | Stage 5 مصرف‌کنندهٔ مستقیم خروجی CODAL نیست | طراحی/پیاده‌سازی pipeline استخراج، mapping و canonical validation مطابق DB-DES-001/002 |
| replay CODAL به‌عنوان update | شاخهٔ existing ReportVersion | مغایر idempotency و conflict policy | fingerprint/payload identity و source revision؛ duplicate unchanged، conflict reject |
| raw rows دائمی | RawFinancialFact ORM و writer | تعارض با حداقل canonical persistence | تعیین نقش legacy/staging و طرح گذار؛ بدون حذف شتاب‌زده |
| normalized fact schema | Numeric value_irr و unique key فاقد dimensions | عدم انطباق با INTEGER، unit/basis و uniqueness contract | طراحی physical schema/migration پس از تکمیل استانداردها |
| derived facts persisted | DerivedFinancialFact tables | تعارض با runtime-only outputs | inventory مصرف‌کننده و migration/deprecation plan |
| FinancialPeriod و ReportVersion | Gregorian dates، TTM type، نبود audit status | عدم انطباق زمانی و version ranking | physical design منطبق با DB-DES-001/003 |
| LegacyForecast ORM | isolated metadata و migration 7/8 | احتمال import/reference باقی‌مانده | inventory کامل import/reference قبل از پاک‌سازی |

**محدودیت دامنه:** این مرحله مسیر CODAL، Stage 5 query، مدل‌های ORM منتخب و یک تست معماری را بررسی کرد. تمام import/referenceهای repository، migrationهای اجرایی روی DB واقعی، محتوای دیتابیس عملیاتی و فایل‌های XLSX/CSV بررسی نشده‌اند. هیچ نتیجه‌ای دربارهٔ نبود قطعی استفاده از LegacyForecast یا وضعیت داده‌های موجود اعلام نمی‌شود.

**وضعیت DB-AUD-001:** PARTIAL. یک شکاف اتصال مهم بین CODAL raw persistence و Stage 5 normalized reader، به‌علاوهٔ تعارض‌های مدل ORM با قراردادهای جدید ثبت شد. inventory کامل read/write/importها، تطبیق schema واقعی، و طرح migration هنوز باز است. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.



## 14. Inventory سراسری referenceهای مدل‌های FinancialFact و LegacyForecast — 2026-11-15

### 14.1 دامنه و روش

- Tree شاخهٔ master شامل 128 فایل Python زیر src/ و دو فایل Python در ریشهٔ repository بود؛ هر 130 فایل برای symbolهای RawFinancialFact، NormalizedFinancialFact، DerivedFinancialFact، DerivedFinancialFactInput، NormalizedFinancialFactInput، FinancialMetric، MappingRule، MappingDecision، LegacyForecastBase، ForecastVersion و ForecastInputRefModel اسکن شد.
- این inventory جست‌وجوی literal symbolها در Python است؛ reflection، import پویا، aliasهای ناشناخته، کد خارج از Python، runtime database و migrationهای اجراشده روی DB واقعی را پوشش نمی‌دهد. «مصرف‌کننده‌ای یافت نشد» فقط به همین دامنهٔ اسکن اشاره دارد.

### 14.2 ماتریس reference و مصرف

| مدل/خانواده | تعریف/ثبت schema | مصرف production مشاهده‌شده | تست‌ها/مصرف غیرproduction | نتیجه |
|---|---|---|---|---|
| RawFinancialFact | تعریف در models/normalized.py؛ import در migration runner و init_db.py | writer و lookup شمارشی در ingestion/service.py؛ reader تحلیلی دیگری در اسکن پیدا نشد | CODAL extraction/PDF extraction، Stage 1 architecture/rules، Stage 5 fixtures؛ docstring در CODAL ingestion/pipeline | جدول raw هنوز مسیر فعال CODAL است؛ Stage 5 آن را نمی‌خواند |
| NormalizedFinancialFact | تعریف در models/normalized.py؛ import در migration runner و init_db.py | reader اصلی در forecast/queries.py | Stage 1 architecture/rules و Stage 5 tests آن را به‌عنوان fixture می‌سازند؛ integrity test import/schema را بررسی می‌کند | مصرف production خواندنی پیدا شد؛ writer production در اسکن پیدا نشد |
| DerivedFinancialFact و DerivedFinancialFactInput | تعریف در models/normalized.py؛ import برای metadata در migration runner و init_db.py | writer یا reader production در اسکن پیدا نشد | import در Stage 1 architecture/integrity/rules؛ assertion عملیاتی مصرف در این فایل‌ها محدود است | مدل/schema ثبت‌شده بدون مسیر مصرف production مشاهده‌شده |
| NormalizedFinancialFactInput | تعریف در models/normalized_provenance.py؛ import در migration runner و init_db.py | writer/reader production در اسکن پیدا نشد | Stage 1 architecture test دو provenance link می‌سازد و query می‌کند | مدل provenance فعلاً در مسیر تست/metadata دیده شد، نه pipeline ingestion |
| FinancialMetric | تعریف در models/normalized.py؛ ثبت در migration و init | seed در scripts/seed_data.py؛ reader در forecast/queries.py | Stage 1 و Stage 5 tests fixture می‌سازند | مصرف production دوطرفهٔ روشن (seed/read) دارد |
| MappingRule و MappingDecision | تعریف در models/normalized.py؛ import در migration و init | writer/reader production در اسکن پیدا نشد | Stage 1 architecture/rules tests رکورد نمونه می‌سازند | زیرساخت mapping در ORM وجود دارد، اما به CODAL production path متصل نیست |
| LegacyForecastBase، ForecastVersion، ForecastInputRefModel | تعریف در models/forecast.py؛ migration runner آن‌ها را import می‌کند | migration 7 دو جدول را ایجاد می‌کند؛ migration 8 هر دو جدول را drop می‌کند؛ مصرف runtime در service/query پیدا نشد | Stage 1 database integrity test، metadata را create_all می‌کند | مدل‌ها برای migration تاریخی نگه داشته شده‌اند؛ تست می‌تواند جداول legacy را دوباره در DB تستی بسازد |

### 14.3 یافته‌های تکمیلی از migration و initialization

1. src/migrations/runner.py مدل‌های Raw/Normalized/Derived، metric/mapping و provenance را import می‌کند تا metadata برای migrationها در دسترس باشد؛ این import به‌تنهایی اثبات نمی‌کند برای هر مدل جدول فعال یا مسیر production وجود دارد.
2. src/scripts/init_db.py همین مدل‌ها را import می‌کند و سپس Base.metadata.create_all را اجرا می‌کند. جدول‌هایی که هنوز در Base فعال تعریف شده‌اند می‌توانند در initialization تازه ایجاد شوند؛ این مسیر باید با migrationهای versioned جداگانه بررسی شود.
3. Migration 7 جدول‌های forecast_versions و forecast_input_refs را از LegacyForecastBase ایجاد می‌کند؛ migration 8 هر دو را حذف می‌کند. بااین‌حال test_stage1_database_integrity.py از LegacyForecastBase.metadata.create_all استفاده می‌کند و در محیط تست می‌تواند schema قدیمی را مجدداً بسازد. این رفتار با فعال بودن runtime legacy در production یکی نیست.
4. دو فایل Python ریشهٔ repository (debug_alerts.py و normalize_persian_test.py) هیچ‌یک از symbolهای اسکن‌شده را ارجاع نمی‌دهند.

### 14.4 نقشهٔ وابستگی و ترتیب امن اقدام

- مسیر ورودی: CODAL ingestion → RawFinancialFact (فعلی) → هنوز mapping/normalization production bridge شناسایی نشده است.
- مسیر مصرف: NormalizedFinancialFact → forecast/queries.py → Forecast Stage 5.
- گسست اصلی: writer فعلی و reader فعلی روی دو مدل متفاوت قرار دارند؛ تست‌های Stage 5 با ساخت مستقیم Normalized facts این گسست را پنهان می‌کنند و اثبات end-to-end محسوب نمی‌شوند.
- MappingRule/Decision، NormalizedFinancialFactInput و DerivedFinancialFact/Input در ORM و metadata وجود دارند اما writer/reader production در اسکن symbolهای Python پیدا نشد.
- Legacy Forecast فقط از طریق migration و تست integrity ظاهر شد؛ پیش از حذف کلاس‌ها باید importهای خارج از literal scan، مسیرهای migration و اثر تست‌ها بازبینی شود. همچنین create_all تست نباید ناخواسته schema حذف‌شده را احیا کند.

ترتیب منطقی بعدی:
1. تثبیت قرارداد pipeline واقعی CODAL از source adapter تا mapping/versioned standard و canonical fact؛ بدون افزودن writer جدید تا مشخص شدن قرارداد فیزیکی DB-DES-001/002.
2. تعیین تکلیف RawFinancialFact: staging موقت، operational audit محدود، یا حذف از persistence؛ این تصمیم باید با ممنوعیت ذخیرهٔ raw rows در DB-DES-001 سازگار باشد.
3. طراحی writer canonical برای NormalizedFinancialFact و provenance، با INTEGER، approved dimensions، exact standard version، atomicity و idempotency DB-DES-005.
4. تصمیم رسمی دربارهٔ deprecation یا حذف DerivedFinancialFact/Input و NormalizedFinancialFactInputهای بدون consumer، پس از بررسی data migration واقعی.
5. جداکردن LegacyForecast ORM از initialization/test metadata و اطمینان از عدم بازسازی جدول‌های حذف‌شده.

**محدودیت:** این inventory کامل literal references در 130 فایل Python است، نه اثبات نبود مصرف پویا یا خارج از Python. XLSX/CSV، دیتابیس عملیاتی و اجرای تست‌ها بررسی/اجرا نشدند. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد.

**وضعیت DB-AUD-001:** PARTIAL. inventory literal references تکمیل شد و شکاف مسیر CODAL→Raw در برابر Stage 5→Normalized به نقشهٔ وابستگی تبدیل شد. بررسی alias/dynamic imports، schema واقعی DB، و migration plan همچنان باز است.


## 9. Reconciliation of available sample files — 2026-11-19

A recursive inventory of the tracked `master` repository tree found no tracked `.csv`, `.xlsx`, or `.xls` source files. A Library search for actual MarketDaily CSV, both FX-rate samples, ShareCountHistory and CorporateAction source files returned no relevant source sample; returned items were unrelated project notes/reports. This does not prove that no local files exist on the owner's computer, but it confirms that the current repository evidence cannot establish real Feed headers, units, scales, date/number formats, or revision metadata.

Therefore the following evidence requests remain exact and unchanged:
- one authentic MarketDaily CSV with source identity and representative rows;
- one authentic daily FX sample for FREE_MARKET and one for EXCHANGE_CENTER (or one source file containing both with an explicit discriminator);
- an owner decision whether ShareCountHistory and CorporateAction are V1 file imports, manually entered records, or deferred.

No parser, code, ORM, schema, migration, database, or test was changed/run. This section closes only the repository/library sample-availability check; it does not close DB-STD-005.


## 10. ممیزی نمونه‌های محلی CSV بازار و XLSX نرخ ارز — 2026-11-19

### 10.1 منشأ و تمامیت فایل‌ها

این بخش در زمان ثبت اولیه بر پایه ممیزی محلی فایل‌ها نوشته شد. inventory تاریخ‌دار در §9 مربوط به 2026-11-19 ساعت 02:10 +03:30 است. متن اولیه این بخش که می‌گفت فایل‌ها tracked نبوده‌اند و محتوای باینری مستقلاً بازبینی نشده، با وضعیت اکنون مخالف است: commit 4d5f7bb در 2026-11-19 ساعت 12:37 +03:30 هر دو artifact را به master افزود. ممیزی جاری آن‌ها را مستقیم از checkout خوانده و hash‌ها را مستقلاً تأیید کرده است. این تصحیح در رجیستر نهایی §19 ثبت شده و هیچ محتوای فایل اصلی تغییر نیافته است.

| دامنه | فایل | اندازه | SHA-256 | رکورد |
|---|---|---:|---|---:|
| MarketDaily candidate | `saman_price_history.csv` | 2,400 bytes | `d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413` | 21 |
| FX candidate | `dollar-history.xlsx` | 14,349 bytes | `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf` | 19 |

### 10.2 MarketDaily — آنچه از فایل اثبات شده است

- CSV دارای UTF-8 BOM، delimiter کاما، CRLF، یک header دوازده‌ستونی و ۲۱ ردیف داده است؛ دو ردیف خالی انتهایی داده محسوب نمی‌شوند.
- Headerها عیناً: `J-Date, Open, High, Low, Close, Final, Volume, Value, No, Ticker, Name, Market`.
- تاریخ‌ها در قالب متنی `YYYY-MM-DD`، صعودی و بدون تکرار/مقدار نامعتبر گزارش شده‌اند؛ عنوان `J-Date` شاهد مستقیم تقویم جلالی است. بازهٔ مشاهده‌شده 1402-01-08 تا 1402-02-12 است.
- ۲۱ ردیف برای همهٔ ۱۲ ستون مقدار دارند. اعداد صحیح متنی ASCII و بدون اعشار/جداکننده‌اند.
- کنترل‌های گزارش‌شدهٔ OHLC معتبرند: High کمتر از Low و Open/Close/Final خارج از بازهٔ Low..High مشاهده نشد.
- `Close` و `Final` در ۱۶ ردیف متفاوت و در ۵ ردیف برابرند. مالک تأیید کرد `Close` همان آخرین قیمت بازار است؛ بنابراین این ستون برای استخراج انتخاب می‌شود. ستون `Final` برای V1 لازم نیست و نباید استخراج یا ذخیره شود.
- `Volume` معنای حجم معاملات و `No` معنای تعداد معاملات دارد؛ هر دو برای استخراج V1 انتخاب می‌شوند. `Value` برای نیاز V1 لازم نیست و استخراج/ذخیره نمی‌شود. واحد قیمت و حجم در §15 با تأیید مالک تعیین شده‌اند: `Close` ریال/سهم و `Volume` سهم است؛ `No` نیز تعداد معامله است. مقادیر پرت آماری گزارش‌شده در 1402-01-15 صرفاً هشدار بررسی‌اند و خطای داده را اثبات نمی‌کنند.
- `Ticker=سامان` و `Name=بانک سامان` شواهد متنی هویت‌اند، اما جایگزین resolve شدن به `company_id` و تأیید صنعت نیستند. `Market=پایه زرد` هنوز به catalog بازار canonical نگاشت نشده است.
- منبع/ناشر Feed، روش استخراج، نسخه/اصلاحیه، زمان انتشار/دسترس‌پذیری، واحد و scale قیمت‌ها، و سیاست duplicate/conflict در فایل اثبات نشده‌اند.

**نتیجهٔ mapping پس از تأیید مالک:** V1 فقط یک قیمت روزانهٔ canonical به نام `market_price` نگه می‌دارد. مقدار آن از ستون `Close` گرفته می‌شود؛ مالک تأیید کرده که این ستون آخرین قیمت بازار است. ستون `Final` و نیز `Open`، `High` و `Low` برای نیاز فعلی V1 استخراج یا ذخیره نمی‌شوند. این داده قیمت لحظه‌ای نیست؛ یک مشاهدهٔ روزانه برای تحلیل‌های بعدی است. واحد/scale قیمت و هویت منبع/روش استخراج همچنان نامشخص‌اند؛ Feed profile تا رفع این موارد و سایر الزامات منبع فعال نمی‌شود.

### 10.3 FX — شواهد فایل و تصمیم مالک

- Workbook یک Worksheet قابل مشاهده با نام `Sheet` دارد؛ دادهٔ واقعی در `Sheet!A4:C22` و شامل ۱۹ ردیف است. عنوان در A1 «دلار امريکا» و Headerها در ردیف ۳ «تاریخ»، «خرید (ریال)»، «فروش (ریال)» هستند.
- تاریخ‌ها متن `YYYY-MM-DD`، نزولی و بدون تکرار گزارش شده‌اند؛ بازهٔ فایل 1405-08-28 تا 1405-08-10 است. تقویم این ستون در گزارش محلی UNKNOWN مانده و باید در پیاده‌سازی Feed صریحاً تأیید شود.
- هر ۱۹ ردیف برای هر سه ستون مقدار دارد. خرید و فروش اعداد صحیح متنی‌اند؛ Header واحد «ریال» را صریحاً درج می‌کند.
- مالک صریحاً تأیید کرده که این فایل نرخ مرکز مبادله (`EXCHANGE_CENTER`) است و نرخ‌های خرید/فروش به ریال هستند.
- مالک انتخاب کرده است که ستون «فروش (ریال)» تنها مقدار canonical روزانه برای `EXCHANGE_CENTER` باشد؛ ستون «خرید (ریال)» در `FXRate` وارد نمی‌شود.
- کد نوع نرخ در قرارداد `EXCHANGE_CENTER` است؛ این کد به نماد ساختگی یا نام فایل وابسته نیست.
- نام ناشر/Feed، زمان انتشار/دسترس‌پذیری و revision هنوز از خود workbook اثبات نشده‌اند.

**نتیجهٔ mapping:** از نظر نوع نرخ، واحد و انتخاب ستون، تصمیم دامنه‌ای کامل است: `EXCHANGE_CENTER` ← `فروش (ریال)`، بدون ضریب تبدیل. این تصمیم به‌تنهایی به معنی تأیید Feed profile عملیاتی یا مجوز ingestion نیست؛ تقویم و provenance منبع باید در پروفایل Feed تعیین شوند.

### 10.4 مقایسه و اثر بر Taskها

| نیاز DB-STD-005 | شاهد تازه | نتیجه |
|---|---|---|
| یک نمونهٔ واقعی MarketDaily | یک CSV با ۲۱ ردیف و Header مشخص | نمونهٔ ساختاری دریافت شد؛ مشخصات معنایی/منبع ناقص است |
| نمونهٔ FREE_MARKET | فایل نمونه در دسترس نیست؛ مالک واحد ورودی را تومان اعلام کرده است | قرارداد معنایی/واحد تصویب شد؛ Feed profile و ممیزی فایل باز |
| نمونهٔ EXCHANGE_CENTER | `dollar-history.xlsx`؛ نوع و واحد با تأیید مالک | قرارداد معنایی تصویب شد؛ فروش ریالی انتخاب شد؛ Feed profile به تکمیل تقویم و provenance نیاز دارد |
| ShareCountHistory / CorporateAction | در این دو فایل داده‌ای ارائه نشده | روش ورود V1 هنوز نیازمند تصمیم مالک است |
| source/revision/publication metadata | در فایل‌ها مشاهده نشده | پروفایل PIT و revision ناقص است |

بنابراین، موجودی قبلی §9 دربارهٔ نبود فایل‌های tracked در Git/Library همچنان درست در همان دامنه است، اما اکنون با دو نمونهٔ محلی تکمیل شده و دیگر نباید گفته شود هیچ نمونهٔ محلی در دسترس نیست. DB-STD-005 از «نبود نمونه» به «وجود نمونه‌های ساختاری با blockerهای معنایی/منبع» پیشرفت کرده است؛ وضعیت همچنان PARTIAL است. DB-STD-001/Task 021 نیز به همین دلیل PARTIAL باقی می‌ماند.

**اقدام بعدی محدود و مشخص:** (۱) تعیین واحد/scale قیمت و حجم معاملات؛ (۲) شناسایی هویت منبع و روش استخراج CSV؛ (۳) تعیین تقویم و provenance/revision فایل‌های FX در Feed؛ و (۴) تصمیم ورود V1 برای ShareCountHistory و CorporateAction. معنای `Close` تأیید شده و `Final` از ورودی V1 حذف شده است. تا رفع blockerهای باقی‌مانده هیچ Feed profile فعال یا ingestion مجاز نیست.

هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 11. تصمیم نهایی مالک دربارهٔ قرارداد FX — 2026-11-19

مالک تأیید کرد که فایل `dollar-history.xlsx` نرخ مرکز مبادله است، مقادیر آن ریالی‌اند و ستون «فروش (ریال)» باید به‌عنوان نرخ canonical انتخاب شود. بر این اساس:

1. `EXCHANGE_CENTER` با واحد ورودی Rial/USD و بدون تبدیل ثبت می‌شود.
2. فقط ستون فروش در `FXRate` ذخیره می‌شود؛ ستون خرید خارج از قرارداد canonical فعلی است.
3. `FREE_MARKET` با واحد ورودی Toman/USD تعریف می‌شود و مقدار canonical آن با ضریب دقیق ۱۰ به Rial/USD تبدیل می‌شود. فایل نمونهٔ آزاد موجود نیست؛ این تصمیم قرارداد واحد را می‌بندد، نه ممیزی Feed را.
4. شناسه‌های نوع نرخ `EXCHANGE_CENTER` و `FREE_MARKET` هستند.
5. قرارداد معنایی FX در این سطح بسته شد. Feed profile اجرایی همچنان به اثبات تقویم و provenance منبع نیاز دارد؛ DB-STD-005 نیز به‌دلیل موارد مستقل MarketDaily و ShareCountHistory/CorporateAction همچنان PARTIAL است.

این تغییر فقط مستندات تصمیم را ثبت کرد؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 12. تصمیم مالک دربارهٔ ستون‌های Close و Final در MarketDaily — 2026-11-19

مالک تأیید کرد که در `saman_price_history.csv` ستون `Close` همان «آخرین قیمت بازار» است و برای استخراج انتخاب می‌شود. ستون `Final` برای نیاز V1 لازم نیست؛ بنابراین نباید استخراج یا در DB ذخیره شود. اختلاف مقادیر این دو ستون در نمونه، دیگر blocker معنایی نیست و نباید باعث استفاده از `Final` به‌عنوان adjusted close یا fallback شود. این تصمیم فقط معنای `Close` و حذف `Final` را تعیین می‌کند؛ واحد/معنای فیلدها بعداً در §15 با تأیید مالک نهایی شد. هویت منبع و روش استخراج CSV همچنان باز هستند. همچنین تا زمانی که نگاشت «آخرین قیمت بازار» به فیلد canonical با معنای عمومی MarketDaily تطبیق داده نشده، نباید آن را بی‌قیدوشرط raw closing price نامید.

این اصلاح فقط مستندات را به‌روزرسانی می‌کند؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرده و هیچ تستی اجرا نشده است.


## 13. تصمیم مالک دربارهٔ تک‌قیمت روزانهٔ بازار — 2026-11-19

هدف MarketDaily در V1 ثبت یک قیمت روزانه برای تحلیل‌های آتی است، نه معاملات لحظه‌ای یا بازسازی کامل تابلوی معاملات. بنابراین فقط یک مقدار canonical با مفهوم `market_price` نگهداری می‌شود. در Feed نمونهٔ `saman_price_history.csv` این مقدار از ستون `Close` گرفته می‌شود؛ ستون‌های `Final`، `Open`، `High` و `Low` استخراج یا ذخیره نمی‌شوند. هر رکورد با تاریخ معاملاتی جلالی خود ثبت می‌شود. واحد/scale قیمت بعداً در §15 با تأیید مالک ریال/سهم تعیین شد؛ هویت ناشر CSV و provenance/revision همچنان باید پیش از فعال‌سازی Feed روشن شوند. تصمیم حاضر فقط مستندات را تغییر می‌دهد و مجوز تغییر ORM/schema/migration یا ingestion نیست.


## 14. تصمیم مالک دربارهٔ فیلدهای حجم و تعداد معاملات — 2026-11-19

مالک تأیید کرد `Volume` به معنای حجم معاملات و `No` به معنای تعداد معاملات است؛ هر دو در دامنهٔ استخراج V1 باقی می‌مانند. ستون `Value` برای نیاز V1 لازم نیست و نباید استخراج یا ذخیره شود. بنابراین ورودی روزانهٔ بازار در V1 از نظر داده‌های عددی به یک قیمت (`market_price` از `Close`)، حجم معاملات (`Volume`) و تعداد معاملات (`No`) محدود است. واحد قیمت و حجم در §15 با تأیید مالک تعیین شدند: `Close` ریال/سهم و `Volume` سهم است؛ `No` نیز تعداد معامله است. هویت منبع و روش استخراج CSV همچنان باز است.

این تصمیم فقط مستندات را تغییر می‌دهد؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرده و هیچ تستی اجرا نشده است.


## 9.08 تصمیم مالک دربارهٔ کانال دریافت MarketDaily — 2026-11-19

مالک روشن کرد که فایل تاریخچهٔ قیمت بازار را کاربر از طریق اپلیکیشن بارگذاری می‌کند و برای هر شرکت فایل مختص همان شرکت دریافت می‌شود؛ مشابه دریافت سایر گزارش‌های شرکت. بنابراین روش ورود فایل به اپلیکیشن دیگر مجهول نیست و V1 به اتصال مستقیم به وب‌سایت یا API تأمین‌کنندهٔ بیرونی نیاز ندارد.

این تصمیم، «کانال دریافت در اپلیکیشن» را مشخص می‌کند، نه لزوماً «منبع اولیهٔ دادهٔ بازار» را. سایت/نرم‌افزاری که کاربر فایل را از آن تهیه می‌کند، هنوز شناسایی نشده و نباید از header فایل استنتاج شود. همچنین واحد و scale قیمت و حجم، تقویم و معنای دقیق قالب تاریخ، زمان انتشار/دسترس‌پذیری داده و شناسه/رفتار revision یا اصلاحیه همچنان اثبات نشده‌اند. پس این تصمیم blocker مربوط به روش تحویل فایل را می‌بندد، اما برای فعال‌سازی Feed profile کافی نیست.

قواعد دریافت V1:
- هر بارگذاری MarketDaily باید به یک شرکت مشخص متصل باشد؛ فایل مربوط به همان شرکت است.
- company_id انتخاب‌شده باید یکتا resolve شود و با ticker/name داخل فایل، هرگاه موجود است، سازگاری داشته باشد؛ تعارض یا ابهام هویت، کل فایل را متوقف می‌کند.
- mapping ستون‌های نمونهٔ سامان به سایر شرکت‌ها تعمیم خودکار ندارد؛ هر قالب باید با Feed profile معتبر پوشش داده شود.
- بارگذاری کاربر و زمان ingestion باید در provenance/audit ثبت شوند؛ این زمان جایگزین زمان انتشار منبع داده نیست.

این تصمیم در DB-DES-004 §3.9 و DB-STD-004 §10 نیز ثبت شد. فقط مستندات تغییر کردند؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 15. تصمیم نهایی مالک دربارهٔ واحد و معنای MarketDaily — 2026-11-19

مالک تصریح کرد تمام قیمت‌های گزارش‌شده در فایل‌های بازار ریال هستند و سپس معنای حجم را روشن کرد: حجم، تعداد سهام معامله‌شده است؛ نه ارزش ریالی معاملات و نه تعداد دفعات معامله. قرارداد معنایی نمونهٔ `saman_price_history.csv` به‌صورت زیر نهایی می‌شود:

| ستون منبع | معنای پذیرفته‌شده | واحد | تصمیم V1 |
|---|---|---|---|
| `Close` | آخرین قیمت بازار | ریال/سهم | استخراج به `market_price`؛ بدون تبدیل ×۱۰ |
| `Volume` | مجموع تعداد سهام معامله‌شده | سهم | استخراج به فیلد حجم معاملات |
| `No` | تعداد دفعات انجام معامله | معامله | استخراج به فیلد تعداد معاملات |
| `Value` | ارزش کل معاملات روزانه | ریال | استخراج و ذخیره در V1 |

تمایز ابعادی مهم است: `Volume` تعداد سهم است؛ `Value` ارزش ریالی کل معاملات است و از جمع حاصل‌ضرب تعداد سهام هر معامله در قیمت همان معامله به دست می‌آید. `No` شمار معامله‌ها/دفعات اجرا را نشان می‌دهد و با تعداد سهم یکی نیست. `Value` باید همان مقدار گزارش‌شدهٔ منبع باشد؛ از ضرب `Volume` در `Close` بازسازی نشود، زیرا `Close` قیمت پایانی/آخرین قیمت است و الزاماً قیمت تک‌تک معاملات نیست. هیچ‌یک از این فیلدها نباید از دیگری بازسازی یا جایگزین شود.

این تصمیم، ابهام معنایی و واحدی `Close` و `Volume` در نمونهٔ سامان را می‌بندد. بااین‌حال منبع اولیهٔ CSV، تقویم و قالب تاریخ در سطح Feed، هویت ناشر/روش استخراج، زمان انتشار/دسترس‌پذیری و revision همچنان باید پیش از فعال‌سازی Feed profile اثبات شوند. این mapping به فایل‌ها/Feedهای دیگر بدون بررسی مستقل تعمیم داده نمی‌شود.

این مرحله فقط مستندات را تغییر داد؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و هیچ تستی اجرا نشد.


## 16. تصمیم تکمیلی مالک دربارهٔ ذخیرهٔ Value در MarketDaily — 2026-11-19

مالک اجازه داد ستون `Value` نیز در V1 استخراج و ذخیره شود. بنابراین مجموعهٔ داده‌های عددی نمونهٔ `saman_price_history.csv` برای MarketDaily عبارت است از: `Close` → `market_price` (ریال/سهم)، `Volume` → حجم معاملات (سهم)، `No` → تعداد معاملات (معامله) و `Value` → ارزش کل معاملات روزانه (ریال). `Value` مقدار مستقل گزارش‌شدهٔ منبع است و نباید با ضرب `Volume` در `Close` بازسازی شود؛ `Close` قیمت پایانی/آخرین قیمت است و الزاماً قیمت تک‌تک معاملات تشکیل‌دهندهٔ ارزش روزانه نیست.

`Final`، `Open`، `High` و `Low` همچنان خارج از V1 هستند. تصمیم ذخیرهٔ `Value` فقط برای Feed نمونهٔ سامان ثبت می‌شود و به قالب‌های دیگر بدون ممیزی تعمیم نمی‌یابد. تقویم/قالب تاریخ، منبع اولیه، publication/availability و revision همچنان blocker فعال‌سازی Feed هستند. فقط مستندات تغییر کردند؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 16. تثبیت منبع MarketDaily بر اساس تأیید مالک — 2026-11-19

مالک تأیید کرد که داده‌های مورد استفاده برای `saman_price_history.csv` از طریق سایت کدال (`codal.ir`) و با اسکریپت اختصاصی او دریافت می‌شوند و منبع را معتبر می‌داند. این تأیید به‌عنوان شواهد مالک ثبت می‌شود؛ هویت منبع و روش دریافت دیگر blocker نیستند و نیازی به درخواست اثبات مجدد اعتبار از مالک وجود ندارد.

- منبع اولیه: `CODAL` (`codal.ir`)
- روش دریافت: اسکریپت اختصاصی مالک
- اعتبار منبع: مورد تأیید مالک
- موارد مستقل باقی‌مانده: تقویم و قالب دقیق `J-Date`، زمان انتشار/دسترس‌پذیری، و رفتار revision/اصلاحیه.

جزئیات فنی اسکریپت فقط در صورت نیاز به طراحی adapter یا بررسی سازگاری فنی لازم می‌شود؛ این نیاز به معنی تردید در اعتبار منبع نیست. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 17. تأیید تقویم و قالب تاریخ MarketDaily — 2026-11-19

مالک تأیید کرد که `J-Date` در `saman_price_history.csv` تاریخ شمسی/جلالی است. قالب متنی مقدارها `YYYY-MM-DD` است؛ نمونه: `1402-01-08`. بنابراین parser این Feed باید اجزای تاریخ را جلالی تفسیر کند و نباید آن‌ها را میلادی فرض کند یا به تاریخ میلادی تبدیل و به‌عنوان تاریخ canonical ذخیره کند.

با این تأیید، blocker تقویم و قالب تاریخ برای نمونهٔ سامان بسته شد. این قرارداد مختص همین Feed است و به سایر منابع تعمیم خودکار ندارد. زمان انتشار/دسترس‌پذیری و رفتار revision/اصلاحیه همچنان بازند. هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


## 18. تطبیق ممیزی محلی جدید با تصمیم‌های قبلی مالک — 2026-11-19

گزارش محلی تازه در `reply.md` (ممیزی CSV و XLSX؛ تاریخ گزارش ۱۹ نوامبر ۲۰۲۶) برای بعضی فیلدها «UNKNOWN» درج کرده است. این وضعیت صرفاً بیانگر آن است که معنا از خود فایل به‌تنهایی قابل استنتاج نیست؛ این گزارش مشاهده‌ای جدید، تصمیم‌های صریح و قبلی مالک را لغو یا باز نمی‌کند. در ارزیابی آمادگی Feed باید قراردادهای تأییدشدهٔ زیر مقدم باشند:

- MarketDaily نمونهٔ سامان: منبع CODAL و روش دریافت با اسکریپت اختصاصی مالک؛ `J-Date` جلالی با قالب `YYYY-MM-DD`؛ `Close` برابر market_price با واحد ریال/سهم؛ `Volume` برابر تعداد سهام معامله‌شده با واحد سهم؛ `No` برابر تعداد معاملات؛ `Value` برابر ارزش کل معاملات روزانه با واحد ریال و مقدار مستقل منبع. `Final`، `Open`، `High` و `Low` خارج از V1 هستند. این تصمیم‌ها در §14–17 همین سند ثبت شده‌اند.
- بنابراین موارد «منبع اولیه»، «تقویم J-Date»، «واحد/معنای Close و Volume و No و Value» در جدول UNKNOWN گزارش محلی، blockerهای باز این Feed نیستند. مشاهدهٔ اختلاف Close و Final نیز قرارداد انتخاب Close را تغییر نمی‌دهد.
- گزارش تازه برای CSV همان اندازهٔ ۲۴۰۰ بایت و SHA-256 قبلی `d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413` را ثبت می‌کند؛ در نتیجه این ممیزی از نظر هویت محتوای CSV با نمونهٔ قبلاً بررسی‌شده سازگار است.
- FX: قرارداد قبلاً تأییدشدهٔ `EXCHANGE_CENTER` ورودی Rial/USD، ذخیرهٔ ستون فروش به‌تنهایی و عدم تبدیل است؛ تاریخ canonical جلالی است. گزارش تازهٔ فایل `dollar-history.xlsx` ساختار یک شیت/۱۹ ردیف و headerهای خرید و فروش ریالی را ثبت می‌کند، اما از خود فایل نمی‌تواند نوع نرخ یا منبع را تعیین کند. این UNKNOWNها نباید به‌عنوان رد تصمیم قبلی تلقی شوند. بااین‌حال اتصال قطعی همین artifact به پروفایل EXCHANGE_CENTER و metadata انتشار/دسترس‌پذیری باید در provenance آن ثبت/تطبیق شود. SHA-256 مشاهده‌شده برای این XLSX برابر `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf` است.
- موارد مستقلِ واقعاً باز: publication/availability و revision/correction برای MarketDaily؛ provenance و زمان انتشار/دسترس‌پذیری artifact FX؛ نمونه و پروفایل FREE_MARKET؛ و سیاست تکرار/اصلاحیه و تطبیق پیاده‌سازی با قراردادها.

نکتهٔ کیفیت داده: گزارش محلی CSV یک رکورد آماری پرت در Volume/Value/No برای 1402-01-15 علامت زده است، اما خود گزارش نیز تأکید می‌کند این علامت Tukey اثبات خطای منبع نیست. هیچ اصلاح، حذف یا winsorization مجاز نیست؛ مقدار منبع باید بدون دستکاری حفظ شود و این مورد صرفاً diagnostic است. همچنین تاریخ‌های FX در فایل جدید به‌صورت نزولی‌اند و رشتهٔ تاریخ به‌تنهایی تقویم را اثبات نمی‌کند؛ تقویم از قرارداد مالک اخذ می‌شود، نه از استنتاج فایل.

این اصلاحیه صرفاً تعارض وضعیت ممیزی مشاهده‌ای و تصمیم‌های مالک را رفع می‌کند. هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و تستی اجرا نشد.

## 19. ممیزی سازگاری اسناد و ثبت وضعیت شواهد — 2026-11-20

### 19.1 دامنه، نسخه‌ها و مبنای حقیقت

این تطبیق روی شاخه master در commit مبنای 1ed15d122983ead7bb819060c200b6beceb87809 انجام شد؛ git fetch origin master موفق بود و origin/master همان commit را نشان داد. سه سند تعیین‌شده بررسی شدند: DB-DES-005 §§11–13.9، Master Working Packet §§9.28–9.29، و همین گزارش §§9–18. دو artifact بازار و FX در ریشهٔ repository موجود و tracked هستند. SHA-256 بایت‌های فعلی مستقل محاسبه شد و با hashهای ثبت‌شده برابر است.

ترتیب شواهد: تصمیم صریح مالک برای semantics/mapping؛ مشاهدهٔ مستقل artifact برای خواص فایل؛ سپس UNVERIFIED/BLOCKED برای هر چیزی که این دو اثبات نمی‌کنند. تکرار یک تصمیم در چند سند، شاهد مستقل جدید ایجاد نمی‌کند.

### 19.2 ماتریس تطبیق source of truth

| ID | تصمیم/واقعیت | مقدار جاری | نوع شاهد | اسناد/بخش‌ها | سازگاری و اصلاح |
|---|---|---|---|---|---|
| S01 | منبع MarketDaily | CODAL؛ دریافت با اسکریپت مالک | OWNER-APPROVED؛ artifact نیز مشاهده شد | این گزارش §§16,18؛ DES §13.9؛ Master §9.28 | همسو؛ این تأیید منبع به‌تنهایی زمان انتشار و revision را اثبات نمی‌کند. |
| S02 | CSV و دامنه | ۲۱ رکورد، 1402-01-08 تا 1402-02-12؛ hash d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 | ARTIFACT-OBSERVED؛ hash مستقلاً VERIFIED | این گزارش §§10,18,19؛ Master §§9.28,9.30 | hash فعلی match است. |
| S03 | Mapping بازار | Close: قیمت روزانهٔ ریال/سهم؛ Volume: سهم؛ No: تعداد معامله؛ Value: ارزش کل منبع به ریال و مستقل از Close×Volume؛ Final/Open/High/Low خارج V1 | OWNER-APPROVED | این گزارش §§12–18؛ Master §§9.28,9.30 | همسو؛ تصمیم متأخر §16 دربارهٔ Value بر §14 تاریخی مقدم است. |
| S04 | تاریخ بازار | J-Date جلالی، YYYY-MM-DD | OWNER-APPROVED و ARTIFACT-OBSERVED | این گزارش §§17–18؛ DES §13.9؛ Master §9.28 | همسو؛ تاریخ ردیف جای source_published_at نیست. |
| S05 | FX source/type | EXCHANGE_CENTER | OWNER-APPROVED | این گزارش §§11,18؛ Master §§9.28–9.29 | همسو؛ Header به‌تنهایی منبع/type را اثبات نمی‌کند. |
| S06 | FX artifact/mapping | dollar-history.xlsx؛ فقط ستون فروش؛ Rial/USD؛ بدون تبدیل | تصمیم mapping OWNER-APPROVED؛ artifact مشاهده‌شده؛ اتصال artifact به profile UNVERIFIED | این گزارش §§10–11,18,19؛ Master §9.28؛ DES §13.9 | hash eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf برابر است؛ linkage هنوز لازم است. |
| S07 | FREE_MARKET | ورودی Toman/USD × 10 برای Rial/USD؛ نمونه و audit منبع موجود نیست | تبدیل OWNER-APPROVED؛ artifact/profile BLOCKED | این گزارش §11؛ DES §13.9؛ Master §9.29 | همسو؛ تصمیم واحد مجوز فعال‌سازی یا کپی mapping مرکز مبادله نیست. |
| S08 | سه timestamp provenance | source_published_at، source_available_at و ingested_at مستقل؛ upload/mtime/row date جایگزین دو timestamp منبع نیست | OWNER-APPROVED / guardrail ثبت‌شده | DES §13.9؛ Master §9.29 | همسو؛ مقدار واقعی دو timestamp منبع هنوز اثبات نشده است. |
| S09 | محدودیت hash | SHA-256 برابری بایت را اثبات می‌کند، نه ناشر، profile یا revision | ARTIFACT-OBSERVED limitation / documented | DES §13.9؛ Master §9.29؛ این گزارش §18 | همسو. |
| S10 | Economic keys | Market: Company + تاریخ جلالی؛ FX: تاریخ جلالی + currency pair + rate_type | تصمیم مصوب و مستند | DES §§6,13.7,13.9؛ Master §9.29 | همسو؛ کلید اقتصادی revision ID نیست. |
| S11 | Duplicate/conflict | payload متفاوت روی کلید موجود بدون revision معتبر، conflict/review؛ overwrite و last-arrival-wins ممنوع | guardrail مصوب؛ جزئیات implementation/fingerprint هنوز باز | DES §§13.7–13.9؛ Master §9.29 | همسو؛ final winner/fingerprint scope تصویب نشده. |
| S12 | Revision/correction | evidence معتبر revision و chronology لازم؛ arrival order جانشین نیست | UNVERIFIED / unresolved | DES §§13.7,13.9؛ Master §9.29؛ این گزارش §18 | همسو؛ شناسه یا ranking policy اختراع نشده. |
| S13 | Activation | هیچ Feed صرفاً با سند یا hash، VERIFIED/فعال نمی‌شود | BLOCKED/PARTIAL | این گزارش §18؛ Master §§9.28–9.29؛ DES §13.9 | همسو؛ mapping مصوب معادل production readiness نیست. |
| S14 | Acceptance criteria | DES §11 معیار قرارداد است؛ §13.8 پیشنهاد آزمون است و اجرا نشده؛ §13.7/13.9 الگوریتم revision/fingerprint نهایی نمی‌کنند | متن اسناد مشاهده شد؛ implementation NOT VERIFIED | DES §§11,13.7–13.9؛ Master §9.29 | همسو؛ DES/STD همچنان PARTIAL. |
| S15 | Cross-reference | Master §9.28 به این گزارش §18 و §9.29 به DES §13.9 ارجاع می‌دهد | ARTIFACT-OBSERVED | Master §§9.28–9.29؛ این گزارش §18 | §19 با Master §9.30 و DES §13.10 ارجاع می‌گیرد. |

### 19.3 رفع ناهماهنگی سابقهٔ artifact

§9 گزارش یک inventory تاریخی در 2026-11-19 ساعت 02:10 +03:30 است؛ در آن زمان فایل‌های نمونه tracked نبودند. سپس commit 4d5f7bb46036d393bb3ca5f907e7401889a009e6 در 2026-11-19 ساعت 12:37 +03:30 هر دو artifact را به master افزود. Snapshot §9 حفظ می‌شود. بااین‌حال، گزارهٔ §10.1 که فایل‌ها را در وضعیت فعلی repository ثبت‌نشده می‌خواند کهنه/ناسازگار شده بود. در ممیزی حاضر فایل‌ها از checkout مستقیماً خوانده و hash شدند؛ §10.1 با این نتیجه اصلاح می‌شود. منبع فایل تغییر نکرده است.

| Artifact | مسیر checkout | اندازه | hash مورد انتظار | hash واقعی | نتیجه |
|---|---|---:|---|---|---|
| CODAL MarketDaily | D:\winprojects\analyzer\saman_price_history.csv | 2,400 bytes | d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 | d94f27405f257b4010e1d2b7db4a554311484a6dde2b35a9c81c548f381c1413 | VERIFIED (hash equality only)؛ publisher/revision metadata اثبات نشده |
| EXCHANGE_CENTER workbook | D:\winprojects\analyzer\dollar-history.xlsx | 14,349 bytes | eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf | eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf | VERIFIED (hash equality only)؛ profile linkage و publisher/revision اثبات نشده |
| FREE_MARKET sample | در checkout موجود نیست | — | — | — | BLOCKED؛ جایگزین انتخاب نشد |

### 19.4 رجیستر نهایی audit و closure

VERIFIED فقط برای چیزی به‌کار می‌رود که مستقلاً مشاهده/محاسبه شده؛ OWNER-APPROVED، ARTIFACT-OBSERVED و UNVERIFIED وضعیت‌های جدا هستند.

| ID | Subject | Evidence/status | Verified result | Remaining gap | Closure condition |
|---|---|---|---|---|---|
| A01 | CODAL source and mapping | OWNER-APPROVED + ARTIFACT-OBSERVED؛ hash VERIFIED | منبع و mapping Close/Volume/No/Value با واحدهای مصوب؛ CSV ۲۱ ردیف و hash برابر | publisher linkage و provenance زمانی | مدرک قابل ردیابی خروجی اسکریپت به CODAL و metadata همان انتشار |
| A02 | CODAL publication/availability | BLOCKED / UNVERIFIED | timestamp منبع در artifact نیست | زمان انتشار رسمی و نخستین availability همان خروجی | مدرک رسمی/قابل استناد و دو timestamp مجزا یا ثبت صریح عدم ارائه |
| A03 | CODAL revision/correction | BLOCKED / UNVERIFIED | revision identity/history در CSV نیست | رفتار اصلاح و بازنشر | evidence دربارهٔ شناسه/chronology اصلاحیه یا تصریح نبود آن؛ conflictها تا آن زمان review |
| A04 | EXCHANGE_CENTER source/artifact linkage | PARTIAL: source OWNER-APPROVED، bytes VERIFIED (hash equality only)، linkage UNVERIFIED | مالک source type را تأیید کرده؛ hash artifact تطبیق شد؛ mapping فقط Sell به Rial/USD | پیوند قابل ردیابی artifact به profile | provenance record/profile reference که همین hash را به profile و source وصل کند |
| A05 | EXCHANGE_CENTER publication/availability | BLOCKED / UNVERIFIED | زمان منبع در workbook نیست | publication و first availability | evidence منبع/ثبت قابل اثبات برای هر دو timestamp؛ mtime/upload/row-date پذیرفته نیست |
| A06 | EXCHANGE_CENTER revision/correction | BLOCKED / UNVERIFIED | workbook revision identity ندارد | رفتار اصلاح/بازنشر | revision evidence/sequence یا تصریح نبود آن؛ payload متعارض review |
| A07 | FREE_MARKET artifact/source audit | BLOCKED | نمونهٔ واقعی در checkout نیست؛ فقط تبدیل Toman/USD ×10 مصوب است | artifact، source، headers، calendar، provenance، revision | نمونهٔ اصلی قابل انتساب و audit مستقل؛ هیچ mappingی از EXCHANGE_CENTER کپی نشود |
| A08 | Provenance timestamp policy | OWNER-APPROVED / documented guardrail | سه timestamp مجزا؛ hash/mtime/upload/row-date جانشین زمان منبع نیست | evidence واقعی timestampهای هر artifact | evidence reference یا UNKNOWN صریح برای هر timestamp؛ implementation verification جدا |
| A09 | Economic-key/conflict policy | PARTIAL | کلیدهای مستند؛ payload متفاوت بدون revision معتبر conflict و overwrite ممنوع | fingerprint scope، duplicate preflight/constraints، revision ranking/winner | تصمیم نسخه‌دار و preflight داده؛ winner حدس زده نشود |
| A10 | Feed activation | BLOCKED / not production-ready | mappingهای معنایی مصوب و دو artifact hash-verified؛ به‌تنهایی activation نیستند | CODAL provenance/revision؛ FX linkage/time/revision؛ FREE_MARKET sample/profile؛ implementation alignment | بستن gateهای Feed و مجوز activation؛ تا آن زمان فعال اعلام نشود |

این رجیستر پیاده‌سازی یا پذیرش Feed را تأیید نمی‌کند. DB-DES-005، DB-STD-005 و بخش مربوط DB-AUD-001 همچنان PARTIAL هستند. هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و تستی اجرا نشد.

## 20. Current Feed implementation crosswalk — 2026-12-13

- MarketDaily source mapping is now reflected in the current adapter: only J-Date, Ticker, Close, Volume, No and Value are parsed; Open/High/Low/Final are excluded. Close, Volume, No and Value retain their owner-approved meanings/units; Value remains an independent source value and is not reconstructed from Close × Volume.
- MarketDaily and FXRate Jalali unique partial indexes and EXCHANGE_CENTER schema support are present in current models and clean Migration 10 / historical-v9 Migration 11. Owner §9.59 restoration through historical-v9 v13 includes that migration by lineage; the agent did not inspect the database and other environments remain unverified.
- FX XLSX adapter is limited to FREE_MARKET and EXCHANGE_CENTER, selects the sell column, applies ×10 only to FREE_MARKET and keeps source value/unit. The generic ingest_fx_rates service still accepts OPERATIONAL, OFFICIAL, ESTIMATED and MANUAL_OPERATOR through VALID_FX_RATE_TYPES, which exceeds the owner-approved V1 input list. This direct service path requires an explicit Feed-profile guard or a documented owner decision.
- Existing source evidence remains incomplete: MarketDaily publication/availability and revision/correction metadata; source-to-profile linkage and source timestamps for the EXCHANGE_CENTER workbook; authenticated FREE_MARKET artifact/profile; and ShareCountHistory/CorporateAction entry method, effective/announcement dates and provenance.
- The observed EXCHANGE_CENTER workbook hash and owner-approved mapping do not prove publication/availability or revision identity. FREE_MARKET sample remains absent. No Feed is declared VERIFIED or active by this crosswalk.

**Status:** Task 021 / DB-STD-001 and Task 025 / DB-STD-005 remain PARTIAL. This addendum updates implementation evidence only; no Feed activation, code, ORM, schema, migration, database or data change is authorized or performed. No workbook was opened and no tests were run.