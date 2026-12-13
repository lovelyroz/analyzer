# DB-DES-004 — قرارداد منطقی Market / FX / Share / CorporateAction

**شناسه Task:** 009  
**وضعیت:** PARTIAL — قرارداد منطقی دامنه و قواعد اصلی تثبیت شد؛ تطبیق با مدل‌ها، مصرف‌کنندگان، استاندارد فایل و قیود فیزیکی باز است.  
**تاریخ:** 2026-11-15  
**نوع خروجی:** طراحی منطقی؛ بدون تصویب Physical Schema یا تغییر پیاده‌سازی.

## 1. هدف و مرز دامنه

این قرارداد ورودی‌های غیرصورت‌مالی V1 را از FinancialFact و از یکدیگر جدا می‌کند:

1. MarketDaily: مشاهده روزانه بازار برای یک شرکت.
2. FXRate: نرخ روزانه USD برای یکی از دو نوع مصوب.
3. ShareCountHistory: مشاهده تعداد سهام با تاریخ اثر/اعتبار مستقل.
4. CorporateAction: رویداد سرمایه‌ای دارای منبع و تاریخ اثر.
5. FXConversionRule: قواعد نسخه‌دار انتخاب/کاربرد نرخ FX در محاسبات runtime.

همه در همان SQLite مشترک پروژه نگهداری می‌شوند؛ جداسازی مفهومی با دامنه/جدول مستقل است، نه فایل دیتابیس جدا. این Task قرارداد معنایی و پذیرش را مشخص می‌کند، نه نام نهایی ستون‌ها، ORM، migration یا قالب قطعی CSV/XLSX.

V1 فقط ورودی بازار و FX را از adapterهای فایل‌محور/قابل‌تعویض می‌پذیرد. CSV قالب دریافت است، نه مدل ذخیره‌سازی. فایل خام CSV الزاماً آرشیو نمی‌شود.

## 2. اصول مشترک

- تقویم مرجع تاریخ ورودی‌های ایرانی، جلالی است. تاریخ Gregorian از روی رشته یا اجزای جلالی محاسبه و جایگزین نمی‌شود.
- برای هر تاریخ، معنای زمانی باید مشخص باشد: تاریخ معامله/مشاهده، تاریخ اعلام/انتشار، تاریخ اثر یا تاریخ اعتبار. این‌ها قابل‌جایگزینی نیستند.
- مقدار منبع، علامت، واحد، ارز، مبنای قیمت‌گذاری/اندازه‌گیری و هویت منبع حفظ می‌شوند. هیچ تبدیل واحدی جز استثنای صریح FX مجاز نیست.
- همه ورودی‌های عددی ذخیره‌شده SQLite INTEGER هستند: متن عددی با Decimal parse می‌شود و فقط یک‌بار با ROUND_HALF_UP به نزدیک‌ترین عدد صحیح گرد می‌شود؛ tieها از صفر دور می‌شوند. از binary float استفاده نمی‌شود. مقادیر خارج از signed 64-bit رد می‌شوند.
- برای FX، ابتدا مقدار منبع Toman در ۱۰ ضرب و سپس فقط یک‌بار به Rial گرد می‌شود. ابتدا گردکردن تومان و سپس ضرب ممنوع است.
- NULL، صفر واقعی منبع و مقدار ناموجود/نامعتبر متمایزند. هیچ مقدار مفقودی با صفر، آخرین مقدار، interpolation یا محاسبه جایگزین نمی‌شود.
- مقدار مشتق‌شده، تعدیل‌شده توسط برنامه، یا سری بازسازی‌شده در DB ذخیره نمی‌شود.
- هر ورودی پذیرفته‌شده provenance حداقلی دارد: شناسه/نام منبع یا feed، مرجع/شناسهٔ ورودی در صورت وجود، تاریخ مشاهده/اثر مربوط، زمان انتشار/دسترس‌پذیری منبع در صورت ارائه، زمان ingestion و IngestionRun. locator دقیق سطر/سلول الزامی نیست.
- ورود مجدد یک ورودی یکسان باید idempotent باشد. ترتیب فایل، شماره سطر یا ترتیب دریافت، هویت اقتصادی رکورد نیست.
- conflict هرگز با last-write-wins، جمع‌زدن، میانگین‌گیری یا انتخاب تصادفی رفع نمی‌شود.

## 3. MarketDaily

### 3.1 معنای رکورد در V1

یک رکورد `MarketDaily` در V1 فقط یک مشاهدهٔ روزانه از بازار یک شرکت در یک تاریخ معاملاتی جلالی است. فیلدهای داده‌ای موردنیاز عبارت‌اند از یک قیمت بازار با نام منطقی `market_price`، حجم معاملات و تعداد معاملات. قیمت برای تحلیل‌های بعدی ثبت می‌شود و کاربرد آن معاملات لحظه‌ای یا اجرای سفارش نیست.

برای Feed نمونهٔ `saman_price_history.csv`، مقدار `market_price` از ستون `Close` خوانده می‌شود؛ این انتخاب بر اساس تأیید مالک است که `Close` آخرین قیمت بازار را نشان می‌دهد. حجم معاملات از `Volume` و تعداد معاملات از `No` خوانده می‌شوند. ستون‌های `Final`، `Open`، `High`، `Low` و `Value` در V1 استخراج و ذخیره نمی‌شوند. هیچ‌یک از ستون‌های حذف‌شده نباید fallback یا جایگزین فیلدهای canonical شود.

این قرارداد عمداً فقط یک قیمت را نگه می‌دارد؛ معنای آن «قیمت روزانهٔ بازار طبق ستون تأییدشدهٔ منبع» است و نباید بی‌دلیل به raw close، adjusted close یا قیمت لحظه‌ای تعبیر شود. طبق تصمیم مالک، واحد `Close` در Feed نمونهٔ سامان ریال به‌ازای هر سهم، واحد `Volume` تعداد سهم معامله‌شده و واحد `No` تعداد معامله است. بنابراین `market_price` از `Close` بدون تبدیل ×۱۰، حجم از `Volume` و تعداد معاملات از `No` گرفته می‌شوند. `Value` ارزش ریالی کل معاملات است و در V1 استخراج/ذخیره نمی‌شود. این واحدها فقط برای Feed نمونهٔ تأییدشده معتبرند؛ برای Feedهای دیگر باید جداگانه اثبات شوند. تقویم/قالب تاریخ، هویت منبع، publication/availability و revision همچنان پیش‌نیاز فعال‌سازی هستند.

### 3.2 هویت و یکتایی منطقی

هویت مشاهدهٔ روزانه در V1 برابر است با:

(company_id, jalali_year, jalali_month, jalali_day)

برای یک شرکت در یک روز معاملاتی، حداکثر یک مشاهدهٔ canonical پذیرفته می‌شود. ticker به‌تنهایی کلید هویت نیست؛ شرکت باید پیش از پذیرش به company_id پایدار resolve شده باشد.

trade_date Gregorian یا ستون سازگاری قدیمی، در صورت وجود، مرجع هویت دادهٔ جلالی نیست. اجزای جلالی باید کامل و معتبر باشند؛ ترکیب ناقص/نامعتبر یا تاریخ مبهم رد می‌شود.

### 3.3 منبع، تعارض و اصلاح

- منبع/feed و quote basis/واحد هر فیلد باید معلوم و با پروفایل ورودی تأییدشده سازگار باشد.
- تکرار عین همان مشاهده از همان منبع، ingestion تکراری محسوب می‌شود و نباید رکورد دوم بسازد.
- اگر دو منبع برای یک شرکت/روز مقادیر متفاوت بدهند، بدون قاعدهٔ تقدم منبعِ از پیش تصویب‌شده، رکورد قابل انتخاب نیست و conflict باید گزارش و متوقف شود. انتخاب بر اساس آخرین فایل یا ترتیب پردازش ممنوع است.
- اصلاحیهٔ صریح منبع باید به‌عنوان revision قابل‌شناسایی ثبت شود؛ سابقهٔ قبلی نباید بی‌صدا بازنویسی شود. اگر منبع شناسه/زمان revision ارائه نکند و تشخیص اصلاح از تعارض ممکن نباشد، پذیرش متوقف می‌شود.
- زمان انتشار/دسترس‌پذیری مشاهده، اگر منبع ارائه کند، جدا از تاریخ معامله نگهداری می‌شود. زمان ingestion جایگزین زمان انتشار نیست.

### 3.4 عدم تبدیل و محاسبه

قیمت‌ها، حجم و ارزش معاملات با واحد و مبنای منبع حفظ می‌شوند. هیچ تبدیل Toman/Rial، تغییر مقیاس، تبدیل lot/share، اصلاح split/dividend، ساخت OHLC از قیمت دیگر یا پرکردن فیلد مفقود مجاز نیست. معنای واحد هر ستون باید در پروفایل منبع روشن باشد؛ اگر روشن نیست، ورودی رد/متوقف می‌شود.

## 4. FXRate

### 4.1 دامنهٔ قطعی V1

فقط نرخ روزانهٔ دلار آمریکا به دو نوع زیر پذیرفته می‌شود:

- FREE_MARKET
- EXCHANGE_CENTER

برای هر روز جلالی و هر نوع، دقیقاً یک نرخ canonical وجود دارد. خرید/فروش جداگانه و نرخ‌های عمومی/رسمی/تخمینی/سایر دسته‌ها خارج از قرارداد V1 هستند. دو نوع مصوب مستقل‌اند و جایگزین یکدیگر نمی‌شوند. برای نمونهٔ EXCHANGE_CENTER، فقط ستون فروش انتخاب شده است؛ این تصمیم معنای یک نرخ یگانه در مدل را حفظ می‌کند.

### 4.2 هویت و واحد

هویت منطقی:

(jalali_year, jalali_month, jalali_day, rate_type)

واحد منبع به نوع نرخ وابسته است و یکسان فرض نمی‌شود:

- `EXCHANGE_CENTER`: نرخ منبع به Rial برای یک USD است. مقدار canonical همان مقدار منبع است و هیچ ضریب تبدیلی اعمال نمی‌شود.
- `FREE_MARKET`: نرخ منبع به Toman برای یک USD است. مقدار canonical با تبدیل دقیق زیر به Rial می‌رسد:

  `canonical_rial = ROUND_HALF_UP(Decimal(source_toman) × 10)`

مقدار و واحد اصلی منبع برای هر دو نوع باید در provenance حفظ شود. نرخ مرکز مبادله نباید ×10 شود و نرخ آزاد نیز نباید دوباره تبدیل شود. در فایل نمونهٔ مرکز مبادله، مالک ستون «فروش (ریال)» را به‌عنوان مقدار یگانهٔ canonical انتخاب کرده است؛ ستون خرید در مدل V1 وارد نمی‌شود.

### 4.3 تکرار و تعارض

- تکرار همان نرخ برای همان هویت، idempotent است.
- دو مقدار متفاوت برای یک روز و نوع نرخ conflict است؛ انتخاب خودکار یکی از آن‌ها مجاز نیست.
- اصلاح منبع فقط با شواهد revision/زمان انتشار یا قاعدهٔ منبع مصوب قابل ثبت است؛ تاریخچهٔ revisionهای قابل‌شناسایی نباید بی‌صدا حذف شود.
- تاریخ، نوع نرخ، واحد متناسب با نوع (`EXCHANGE_CENTER`=Rial و `FREE_MARKET`=Toman)، ارز پایه/مظنه یا مقدار نامعتبر/مبهم، مانع پذیرش است.

## 5. ShareCountHistory

### 5.1 معنای زمانی

این دامنه تعداد سهام منتشرشده/مبنای سهام را همان‌طور که منبع گزارش کرده نگهداری می‌کند. این مقدار یک stock/observation است، نه جریان روزانهٔ معامله.

حداقل معنای زمانی لازم:

- تاریخ اثر یا تاریخ as-of که تعداد سهام برای آن معتبر است؛
- زمان اعلام/انتشار منبع، اگر موجود باشد؛
- منبع و provenance؛
- مقدار و مبنای شمارش/واحد منبع.

تاریخ اثر با تاریخ انتشار یا تاریخ ingestion یکی نیست. تاریخ‌های منبع باید به اجزای جلالی تبدیل شوند، نه اینکه به‌صورت خودکار Gregorian فرض شوند.

### 5.2 هویت، اعتبار و تکرار

هویت منطقی مشاهده، شرکت + تاریخ اثر + مبنای شمارش مصوب منبع است. اگر مبنای شمارش در feedها متفاوت باشد یا قابل تشخیص نباشد، نمی‌توان دو مقدار را معادل فرض کرد.

برای یک هویت واحد، مقدار متناقض بدون revision/منبع معتبر conflict است. تاریخچهٔ مقادیر قبلی باید برای بازسازی وضعیت در زمان‌های گذشته قابل حفظ باشد. از تعداد سهام یک تاریخ برای تاریخ‌های دیگر رکورد مصنوعی ساخته نمی‌شود؛ carry-forward صرفاً یک انتخاب runtime با cutoff و قواعد صریح است، نه درج دادهٔ جدید.

تعداد سهام از روی قیمت، حجم، ارزش بازار یا CorporateAction محاسبه/حدس زده نمی‌شود.

## 6. CorporateAction

### 6.1 معنای رویداد

CorporateAction یک رویداد سرمایه‌ای گزارش‌شده توسط منبع است، نه یک قیمت یا تعداد سهام مشتق‌شده. رویداد باید دست‌کم شرکت، نوع/شرح رویدادِ شناخته‌شده، تاریخ اثر، شرایط/مقادیر عددی گزارش‌شده در صورت وجود، منبع و زمان اعلام/انتشار در صورت ارائه را داشته باشد.

کاتالوگ جامع انواع رویداد یا معنای شرایط عددی از پیش ساخته نمی‌شود. نوع یا term ناشناخته/مبهم تا زمان تعریف و تصویب معنایش پذیرفته نمی‌شود. تاریخ اعلام، تاریخ تصویب و تاریخ اثر، اگر هر سه در منبع باشند، جدا نگهداری می‌شوند.

### 6.2 هویت و revision

در صورت وجود شناسهٔ پایدار رویداد در منبع، همان شناسه همراه شرکت و منبع مبنای تشخیص رویداد است. در نبود آن، تنها زمانی می‌توان دو رکورد را یک رویداد دانست که منبع و مشخصات معنایی/تاریخی کافی و بدون ابهام باشند. شباهت مبلغ یا قرارگرفتن در یک تاریخ به‌تنهایی هویت رویداد را ثابت نمی‌کند.

تکرار همان رویداد idempotent است. اصلاح یا تغییر وضعیت رویداد باید به‌عنوان revision/status جدید و قابل‌ردیابی ثبت شود؛ رویدادهای متفاوت هرگز با هم جمع یا ادغام نمی‌شوند.

### 6.3 ممنوعیت مشتق‌سازی

در ingestion از CorporateAction برای تعدیل مجدد قیمت‌های بازار، بازنویسی تاریخچهٔ قیمت، ساخت تعداد سهام تاریخی/فعلی، محاسبهٔ سود نقدی تعدیل‌شده یا بازده، یا تولید هر خروجی تحلیلی دیگر استفاده نمی‌شود. این محاسبات، در صورت نیاز، runtime-only هستند. adjusted_close منبع همچنان مستقل و دست‌نخورده باقی می‌ماند.

## 7. Point-in-Time و زمان‌های مستقل

برای همهٔ دامنه‌ها باید تاریخ اقتصادی از زمان آگاهی سیستم جدا بماند:

| دامنه | تاریخ اقتصادی | زمان آگاهی/انتشار |
|---|---|---|
| MarketDaily | روز معامله | زمان انتشار/دسترس‌پذیری مشاهدهٔ بازار |
| FXRate | روز مشاهدهٔ نرخ | زمان انتشار/دسترس‌پذیری نرخ |
| ShareCountHistory | تاریخ اثر/as-of تعداد سهام | زمان اعلام/انتشار مقدار |
| CorporateAction | تاریخ اثر رویداد؛ و در صورت وجود تاریخ اعلام/تصویب جداگانه | زمان انتشار/دسترس‌پذیری اطلاعات رویداد |

برای PIT تاریخی، cutoff باید پیش از انتخاب revision یا مقدار اعمال شود. فقط اطلاعاتی eligible هستند که زمان انتشار/دسترس‌پذیری منبع آن‌ها در یا پیش از cutoff معلوم باشد. اگر زمان منبع مفقود یا مبهم باشد، رکورد برای بازسازی تاریخی PIT واجد شرایط نیست. ingested_at زمان ورود به سیستم است و هرگز جایگزین publication/availability time نمی‌شود.

برای دسترسی غیر-PIT به آخرین دادهٔ معتبر، می‌توان آخرین revision پذیرفته‌شده را مصرف کرد؛ اما این انتخاب نباید به‌عنوان وضعیت تاریخیِ قابل‌دانستن در گذشته معرفی شود.

## 8. FXConversionRule و مصرف FX

FXConversionRule metadata نسخه‌دار برای تعیین روش انتخاب نرخ است؛ خود نرخ یا مقدار تبدیل‌شده نیست. تغییر روش یا نرخ ترجیحی باید نسخهٔ جدید بسازد و معنای نسخهٔ قدیمی را تغییر ندهد.

روش‌های پایهٔ مصوب:

- FLOW: نرخ میانگین دوره؛
- STOCK: نرخ پایان دوره؛
- MARKET_VALUE: نرخ همان روز از FREE_MARKET.

قواعد اجرایی تکمیلی:
- نرخ‌های ورودی روزانه‌اند؛ میانگین FLOW در لایهٔ runtime از مشاهدات معتبر موجود در بازه ساخته می‌شود. روزهای فاقد نرخ با interpolation یا نرخ ساختگی پر نمی‌شوند.
- برای STOCK، تاریخ/مشاهدهٔ انتخابی باید طبق قاعدهٔ صریح و نسخه‌دار period-end تعیین شود؛ استفاده از نرخ روز دیگر یا carry-forward ضمنی مجاز نیست.
- MARKET_VALUE فقط از FREE_MARKET همان تاریخ استفاده می‌کند؛ EXCHANGE_CENTER جایگزین خودکار نیست.
- اگر روش مصوب نتواند نرخ معتبر و PIT-eligible تعیین کند، تبدیل انجام نمی‌شود و خروجی باید missing/unavailable باقی بماند؛ fallback خاموش ممنوع است.
- مبلغ تبدیل‌شده خروجی runtime است و در این دامنه به‌عنوان ورودی FX یا رکورد دائمی ذخیره نمی‌شود.

## 9. Ingestion، atomicity و audit

- هر فایل/بستهٔ ورودی با adapter مخصوص خود parse می‌شود و DTOهای canonical به مرز ingestion تحویل می‌دهد؛ لایهٔ persistence به پسوند فایل وابسته نیست.
- پروفایل منبع باید مشخص کند شرکت/نماد چگونه به company_id resolve می‌شود، تقویم/قالب تاریخ چیست، واحد و basis هر ستون چیست و کدام فیلدها برای آن feed لازم‌اند. این قرارداد به‌تنهایی schema دقیق فایل‌های واقعی را تعیین نمی‌کند؛ آن کار در DB-STD-005 است.
- اگر یک بستهٔ واحد شامل رکوردهای چندگانه است و یکی از رکوردهای الزامی آن ناشناخته، مبهم، ناسازگار یا متعارض باشد، بسته نباید به‌صورت نیمه‌پذیرفته ثبت شود. مرز دقیق بسته و transaction در DB-DES-005 تعیین می‌شود.
- IngestionRun باید source/feed، زمان شروع/پایان، وضعیت، تعداد خوانده/پذیرفته/ردشده/تکراری و خطاها/هشدارهای قابل‌اقدام را ثبت کند.
- خطای ingestion نباید partial canonical writes باقی بگذارد. audit شکست می‌تواند باقی بماند.
- تکرار همان ورودی و همان revision نباید رکورد تازه بسازد. جایگزینی یا اصلاح تنها با provenance و revision صریح مجاز است.

## 10. موارد خارج از قرارداد V1

- نگهداری فایل خام CSV/XLSX در دیتابیس یا آرشیو اجباری آن؛
- تبدیل خودکار واحد/مقیاس برای داده‌های بازار، حجم، ارزش معاملات یا تعداد سهام؛
- ساخت adjusted price توسط برنامه یا تعدیل مجدد قیمت منبع؛
- ساخت تعداد سهام از CorporateAction؛
- ساخت داده برای روزهای مفقود، نرخ‌های مفقود یا تاریخچهٔ تخمینی؛
- خرید/فروش جداگانه برای FX یا انواع FX فراتر از دو نوع مصوب؛
- حفظ raw rows/cells به‌عنوان آرشیو دائمی؛
- محاسبات تبدیل ارز، بازده، قیمت تعدیل‌شده، سهام تعدیل‌شده یا سایر خروجی‌های تحلیلی در DB؛
- طراحی فیزیکی جدول‌ها، نام/نوع نهایی ستون‌ها، ORM، index/constraint و migration؛
- تعیین قالب دقیق فایل‌های واقعی و فهرست الزامی ستون‌ها، تا زمان تکمیل DB-STD-005.

## 11. موارد باز و وابستگی‌ها

1. DB-STD-005: تکمیل Feed profileهای واقعی CSV/XLSX، schema ستون‌ها، delimiter/encoding، قالب عدد و تاریخ، تقویم و provenance؛ قرارداد معنایی FX و انتخاب ستون فروش EXCHANGE_CENTER در تصمیم مالک 2026-11-19 تثبیت شده است.
2. DB-AUD-001 / تکمیل ممیزی: تطبیق تمام writerها، readerها، queryها و constraintهای ORM/migration، به‌ویژه unique keyهای فعلی که بر Date تکیه دارند و مسیرهای share/action که writer فعالشان هنوز شناسایی نشده است.
3. DB-AUD-004: بررسی publication/availability metadata و revision/supersession در منابع بازار، FX، سهام و رویدادها.
4. DB-DES-005: تعیین مرز transaction، atomicity و رفتار batch/retry.
5. DB-MIG-001: تصمیم migration برای تاریخ‌های قدیمی SQL Date، NULLهای Jalali، نرخ‌ها/واحدهای قدیمی و داده‌های ناسازگار؛ هیچ تبدیل خودکاری از روی حدس مجاز نیست.
6. تصمیم منبع مرجع بازار: اگر چند feed معتبر برای یک شرکت/روز وجود داشته باشند، تقدم منبع باید پیش از ingestion چندمنبعی تصویب شود.
7. قاعدهٔ دقیق STOCK period-end: انتخاب تاریخ نرخ برای تعطیلات/روز فاقد نرخ باید در نسخهٔ FXConversionRule مشخص شود؛ تا آن زمان fallback ضمنی مجاز نیست.

## 12. معیارهای پذیرش منطقی

DB-DES-004 از نظر طراحی منطقی زمانی قابل‌بستن است که:
- چهار دامنهٔ ورودی و FXConversionRule از هم تفکیک شده باشند؛
- هویت و یکتایی منطقی هر دامنه و رفتار duplicate/conflict روشن باشد؛
- تاریخ اقتصادی، تاریخ اثر و زمان انتشار/دسترس‌پذیری از هم تفکیک شوند؛
- تقویم جلالی و قاعدهٔ INTEGER/ROUND_HALF_UP رعایت شود؛
- استثنای تبدیل FX و ممنوعیت تبدیل سایر ورودی‌ها روشن باشد؛
- PIT و revisionها بدون اتکا به ingestion time قابل تعریف باشند؛
- provenance حداقلی، audit، idempotency و عدم partial persistence تعریف شده باشد؛
- موارد نیازمند منبع یا پیاده‌سازی به Task وابسته ارجاع داده شده باشند.

**نتیجه:** این سند قرارداد منطقی دامنه را تثبیت می‌کند، اما DB-DES-004 را تا زمان تطبیق با کد/مدل‌ها، منابع واقعی و مصرف‌کنندگان در وضعیت PARTIAL نگه می‌دارد. هیچ کد، ORM، schema، migration، داده یا تستی در این Task تغییر نمی‌کند.


## 13. اصلاحیهٔ قرارداد FX بر اساس تصمیم مالک — 2026-11-19

این اصلاحیه بر هر عبارت قدیمی و کلیِ «همهٔ نرخ‌های منبع Toman هستند» در این سند مقدم است:

- `EXCHANGE_CENTER`: ورودی Rial/USD؛ مقدار canonical همان مقدار منبع؛ بدون تبدیل؛ فقط ستون فروش فایل نمونه انتخاب شده است.
- `FREE_MARKET`: ورودی Toman/USD؛ مقدار canonical Rial/USD با ضریب دقیق ۱۰.
- برای هر روز جلالی و هر نوع فقط یک مقدار canonical ذخیره می‌شود؛ ستون خرید نمونهٔ مرکز مبادله خارج از persistence V1 است.
- نبود نمونهٔ FREE_MARKET مانع تصویب معنای واحد نیست، اما Feed profile آن تا دریافت و بررسی نمونه/مشخصات منبع فعال نمی‌شود.

این اصلاحیه صرفاً مستندات قرارداد را هم‌راستا می‌کند؛ هیچ کد، ORM، schema، migration، داده یا تستی تغییر نکرد/اجرا نشد.


### 3.7 تصمیم تک‌قیمت برای Feed نمونه — 2026-11-19

در `saman_price_history.csv` تنها `Close` به‌عنوان منبع `market_price` انتخاب می‌شود. `Final`، `Open`، `High` و `Low` برای V1 استخراج یا ذخیره نمی‌شوند. این انتخاب مختص Feed تأییدشده است و به Feedهای دیگر بدون ممیزی تعمیم داده نمی‌شود. واحد/scale قیمت و هویت منبع همچنان باید پیش از فعال‌سازی Feed تعیین شوند.


### 3.8 انتخاب ستون‌های Volume و No و حذف Value — 2026-11-19

طبق تصمیم مالک، `Volume` به معنای حجم معاملات و `No` به معنای تعداد معاملات است و هر دو برای V1 استخراج می‌شوند. `Value` نیز طبق تصمیم تکمیلی مالک در V1 استخراج و ذخیره می‌شود. واحد حجم در این Feed طبق تأیید مالک «سهم» است؛ واحد `Close` نیز ریال/سهم و واحد `No` معامله است. `Value` ارزش کل معاملات به ریال است و خارج از V1 می‌ماند. این تصمیم مختص Feed نمونهٔ `saman_price_history.csv` است و بدون ممیزی به منابع دیگر تعمیم داده نمی‌شود.


### 3.9 مسیر دریافت فایل MarketDaily در V1 — 2026-11-19

طبق تصمیم مالک، فایل تاریخچهٔ قیمت بازار را خود کاربر از طریق اپلیکیشن بارگذاری می‌کند و برای هر شرکت فایل مربوط به همان شرکت دریافت می‌شود؛ این مسیر از نظر شیوهٔ دریافت، مشابه بارگذاری گزارش‌های دیگر شرکت است. بنابراین در V1 الزام به اتصال مستقیم به وب‌سایت یا API یک تأمین‌کنندهٔ بیرونی وجود ندارد و نباید از نام ستون‌ها یا محتوای نمونه، ارائه‌دهندهٔ خاصی استنتاج شود.

- نوع ورودی در سطح دامنه همچنان MARKET_DAILY است.
- کاربر شرکت را در اپلیکیشن مشخص می‌کند و فایل تاریخچهٔ قیمت همان شرکت را بارگذاری می‌کند؛ سیستم باید هویت شرکت را به company_id یکتا resolve و با هویت/نماد داخل فایل، در صورت وجود، سازگاری‌سنجی کند. تعارض هویت موجب توقف کامل پذیرش است.
- مسیر دریافت/provenance در V1 برابر بارگذاری کاربر در اپلیکیشن است. این موضوع به‌تنهایی منبع اولیهٔ داده‌ای که فایل از آن تهیه شده، تقویم، واحد/scale یا زمان انتشار دادهٔ بازار را اثبات نمی‌کند.
- فایل خام الزاماً در DB ذخیره نمی‌شود؛ metadata بارگذاری و IngestionRun باید مطابق قرارداد عمومی audit/provenance ثبت شوند.
- تصمیم‌های mapping نمونهٔ سامان (Close→market_price، Volume→حجم معاملات، No→تعداد معاملات) فقط به همان قالب/Feed نمونه محدودند و برای فایل شرکت‌های دیگر بدون انطباق با پروفایل معتبر تعمیم داده نمی‌شوند.

پس مسیر دریافت فایل مشخص شده است، اما Feed profile هنوز تا اثبات قالب تاریخ/تقویم، واحد و scale قیمت و حجم، هویت داخل فایل و رفتار نسخه/اصلاحیه قابل فعال‌سازی نیست. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، داده یا تستی تغییر نکرد/اجرا نشد.


### 3.10 تثبیت واحد و تمایز Volume / Value / No — 2026-11-19

طبق تأیید مالک، تمام قیمت‌های فایل گزارش‌شدهٔ بازار ریال‌اند. برای Feed نمونهٔ `saman_price_history.csv` قرارداد واحد و معنا چنین است:

- `Close` = آخرین قیمت بازار، با واحد ریال به‌ازای هر سهم؛ منبع `market_price` و بدون تبدیل ریال/تومان.
- `Volume` = مجموع تعداد سهام معامله‌شده در روز، با واحد سهم.
- `No` = تعداد دفعات انجام معامله، با واحد معامله.
- `Value` = ارزش کل معاملات روزانه، با واحد ریال؛ مقدار مستقل منبع و قابل استخراج/ذخیره در V1.

`Volume` را نباید با `Value` اشتباه گرفت: ارزش کل معاملات از مجموع تعداد سهام هر معامله ضربدر قیمت همان معامله حاصل می‌شود؛ تعداد سهام، حجم است. `No` نیز تعداد اجراهاست، نه تعداد سهم. این قرارداد مختص Feed نمونه است و به سایر Feedها تعمیم خودکار ندارد.

این تصمیم blocker واحد/معنای `Close` و `Volume` برای نمونهٔ سامان را می‌بندد؛ Feed profile همچنان به تقویم و قالب تاریخ، منبع/روش استخراج، publication/availability و revision نیاز دارد. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.11 تصمیم تکمیلی دربارهٔ ذخیرهٔ Value — 2026-11-19

مالک اجازه داد ستون `Value` نیز در V1 ذخیره شود. در نتیجه Feed نمونهٔ `saman_price_history.csv` چهار مقدار عددی را به دامنهٔ MarketDaily نگاشت می‌کند: `Close` به `market_price` با واحد ریال/سهم، `Volume` به حجم معاملات با واحد سهم، `No` به تعداد معاملات با واحد معامله و `Value` به ارزش کل معاملات روزانه با واحد ریال.

`Value` مقدار مستقل گزارش‌شدهٔ منبع است؛ از `Volume × Close` محاسبه یا جایگزین نشود، چون `Close` قیمت پایانی/آخرین قیمت روز است و الزاماً میانگین یا قیمت هر معامله نیست. ستون‌های `Final`، `Open`، `High` و `Low` همچنان خارج از V1 هستند. این تصمیم فقط برای Feed نمونه ثبت شده و به سایر قالب‌ها تعمیم خودکار ندارد. فقط مستندات تغییر کردند؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.12 منبع و روش دریافت MarketDaily — 2026-11-19

طبق تأیید مالک، دادهٔ `saman_price_history.csv` از طریق سایت کدال (`codal.ir`) و با اسکریپت اختصاصی مالک دریافت می‌شود. منبع و اعتبار آن مورد تأیید مالک است؛ بنابراین هویت منبع و روش دریافت در سطح قرارداد مستند شد و blocker محسوب نمی‌شود. جزئیات داخلی اسکریپت فقط در صورت نیاز عملی به adapter یا رفع ناسازگاری فنی بررسی می‌شود، نه برای بازبینی مجدد اعتبار منبع.

تقویم و قالب دقیق `J-Date` و نیز publication/availability و revision/اصلاحیه، قراردادهای مستقل‌اند و همچنان باید در Feed profile مشخص شوند. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.13 تقویم و قالب تاریخ MarketDaily — 2026-11-19

طبق تأیید مالک، تاریخ `J-Date` در فایل نمونهٔ `saman_price_history.csv` شمسی/جلالی و قالب متنی آن `YYYY-MM-DD` است. تاریخ باید با تقویم جلالی تفسیر شود؛ تفسیر میلادی یا تبدیل ناخواسته به میلادی مجاز نیست. این تصمیم فقط برای Feed نمونه ثبت می‌شود و به Feedهای دیگر تعمیم خودکار ندارد. زمان انتشار/دسترس‌پذیری و revision/اصلاحیه همچنان مستقل و باز هستند. این اصلاحیه صرفاً مستندات است؛ هیچ کد، ORM، schema، migration، دیتابیس یا تستی تغییر نکرد/اجرا نشد.


### 3.14 تقدم تصمیم‌های تکمیلی MarketDaily بر بندهای قدیمی‌تر — 2026-11-19

برای جلوگیری از برداشت متناقض هنگام پیاده‌سازی، تصمیم‌های متأخر و صریح مالک بر عبارت‌های قدیمی‌تر همین سند مقدم‌اند. به‌طور مشخص، هر عبارت در §3.8 یا بخش‌های پیشین که `Value` را خارج از V1 می‌داند، با تصمیم تکمیلی §3.11 نسخ شده است: `Value` باید در V1 استخراج و ذخیره شود. قرارداد نهایی نمونهٔ سامان عبارت است از:

- `Close` → `market_price`، ریال/سهم؛
- `Volume` → حجم سهام معامله‌شده، سهم؛
- `No` → تعداد معاملات؛
- `Value` → ارزش کل معاملات روزانه، ریال، عین مقدار مستقل منبع و بدون بازسازی از `Volume × Close`؛
- `Final`، `Open`، `High` و `Low` خارج از V1.

این mapping فقط برای Feed نمونهٔ سامان معتبر است و به قالب‌های دیگر تعمیم خودکار ندارد. همچنین تأیید بعدی مالک دربارهٔ CODAL/اسکریپت اختصاصی و جلالی بودن `J-Date` بر متن‌های قدیمی‌تر که منبع یا تقویم را UNKNOWN می‌دانستند مقدم است. موارد مستقل publication/availability و revision/correction همچنان باز هستند. این اصلاحیه فقط تقدم تصمیم‌های مصوب را روشن می‌کند؛ هیچ کد، ORM، schema، migration، دیتابیس یا داده‌ای تغییر نکرد و تستی اجرا نشد.


## 14. ممیزی قیود فیزیکی هویت جلالی و adapterها — 2026-11-19

**وضعیت: PARTIAL؛ هویت منطقی جلالی در DB enforce نشده است.** شواهد: `src/models/market.py`, `src/models/fx.py`, `src/ingestion/common/identity.py`, `src/ingestion/market/adapter.py`, `src/ingestion/fx/adapter.py`.

- MarketDaily قید یکتا را فقط روی `(company_id, trade_date)` دارد؛ ورودی‌های جلالی `trade_date=NULL` ذخیره می‌شوند. در SQLite، چند NULL در ستون کلید یکتا مجاز است؛ پس هویت مصوب `(company_id, jalali_year, jalali_month, jalali_day)` در DB enforce نمی‌شود.
- FXRate قید یکتا را فقط روی `(rate_date, currency_from, currency_to, rate_type)` دارد؛ ورودی جلالی `rate_date=NULL` دارد. هویت جلالی `(jy,jm,jd,currency_from,currency_to,rate_type)` در DB enforce نشده است.
- Lookup helperهای هر دو مسیر با همین اجزای جلالی `.one_or_none()` اجرا می‌کنند؛ اگر دادهٔ تکراری legacy وجود داشته باشد، lookup به‌جای reconcile کنترل‌شده می‌تواند MultipleResultsFound بدهد. در رقابت هم‌زمان نیز unique constraint فعلی از duplicateهای Jalali جلوگیری نمی‌کند.
- Market adapter خطاهای تاریخ/هویت را در `errors` می‌گذارد، اما service همچنان ردیف‌های parseشدهٔ معتبر را commit می‌کند؛ با قرارداد رد کل واحد مغایر است.
- FX adapter ردیف‌های دارای تاریخ خالی، مقدار خالی، تاریخ نامعتبر یا نرخ غیرقابل‌parse را بی‌صدا از DTO خروجی حذف می‌کند؛ `ingest_fx_rates` فقط DTOهای باقی‌مانده را می‌بیند، پس حتی failed count نیز این ورودی‌های حذف‌شده را بازتاب نمی‌دهد. سپس خطاهای اعتبارسنجی DTOها نیز به‌صورت partial skip انجام می‌شوند.
- مدل‌ها برای Jalali year/day قواعد تقویمی کامل (از جمله روز معتبر بر اساس ماه و سال کبیسه) enforce نمی‌کنند؛ کنترل‌های موجود صرفاً بازهٔ ماه 1..12 و روز 1..31 را می‌سنجند.

**نتیجه:** قرارداد منطقی identity، atomicity و diagnostics در سطح adapter/DB کامل نیست. پیش از migration باید duplicateهای فعلی بر اساس کلیدهای جلالی read-only شمارش و طبقه‌بندی شوند؛ هیچ merge/delete خودکار مجاز نیست. سپس طراحی باید قید یکتای Jalali و سازگاری legacy Gregorian را با توجه به SQLite و نسخهٔ migration مشخص کند. این گزارش مجوز اجرای migration یا اصلاح داده نیست.


## 15. پروتکل preflight خواندنی پیش از طراحی قید یکتای Jalali — 2026-11-19

**وضعیت: BLOCKED به دادهٔ محلی؛ queryها تعریف شده‌اند اما روی دیتابیس مالک اجرا نشده‌اند.** شواهد owner-provided ثبت‌شده در DB-AUD-010 §1 نسخهٔ SQLite برابر `3.45.3` را گزارش می‌کند؛ بنابراین نسخهٔ گزارش‌شده شناخته شده است. بااین‌حال، به‌علت URL نسبی برنامه (`sqlite:///./tehran_stock.db`) و مسیر hard-code شدهٔ اسکریپت ممیزی (`ROOT/tehran_stock.db`)، هنوز اثبات نشده این نسخه و شواهد ledger متعلق به همان فایل DB runtime است. تعداد duplicateها و رکوردهای ناقص نیز هنوز معلوم نیست.

پیش از هر migration، روی همان فایل SQLite که اپلیکیشن واقعاً باز می‌کند و با اتصال read-only، این موارد باید ثبت شوند:

```sql
PRAGMA database_list;
SELECT sqlite_version();
SELECT version, name, applied_at FROM schema_migrations ORDER BY version;

-- Duplicate Jalali identity candidates: MarketDaily
SELECT company_id, jalali_year, jalali_month, jalali_day,
       COUNT(*) AS row_count,
       GROUP_CONCAT(market_data_id) AS row_ids
FROM market_daily
WHERE jalali_year IS NOT NULL
  AND jalali_month IS NOT NULL
  AND jalali_day IS NOT NULL
GROUP BY company_id, jalali_year, jalali_month, jalali_day
HAVING COUNT(*) > 1;

-- Duplicate Jalali identity candidates: FXRate
SELECT jalali_year, jalali_month, jalali_day,
       currency_from, currency_to, rate_type,
       COUNT(*) AS row_count,
       GROUP_CONCAT(fx_rate_id) AS row_ids
FROM fx_rates
WHERE jalali_year IS NOT NULL
  AND jalali_month IS NOT NULL
  AND jalali_day IS NOT NULL
GROUP BY jalali_year, jalali_month, jalali_day,
         currency_from, currency_to, rate_type
HAVING COUNT(*) > 1;

-- Partial Jalali tuples: MarketDaily
SELECT market_data_id, company_id, trade_date,
       jalali_year, jalali_month, jalali_day
FROM market_daily
WHERE (jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL)
  AND (jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL);

-- Partial Jalali tuples: FXRate
SELECT fx_rate_id, rate_date, jalali_year, jalali_month, jalali_day,
       currency_from, currency_to, rate_type
FROM fx_rates
WHERE (jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL)
  AND (jalali_year IS NULL OR jalali_month IS NULL OR jalali_day IS NULL);
```

همچنین باید تعداد/شناسهٔ رکوردهای Gregorian-only (تاریخ Gregorian موجود و هر سه جزء Jalali تهی)، رکوردهای دارای هر دو نمایش تاریخ، و رکوردهای فاقد هر دو نمایش جداگانه گزارش شوند. دامنهٔ سال/ماه/روز خارج از بازه نیز با query مستقل شمارش شود؛ اعتبار کامل تقویم جلالی، از جمله روز معتبر ماه و سال کبیسه، باید با validator مشترک پروژه و به‌صورت read-only ارزیابی شود، نه صرفاً با CHECKهای فعلی SQL.

خروجی preflight باید فقط شامل شمارش و شناسهٔ رکوردهای مسئله‌دار باشد؛ هیچ مقدار مالی لازم نیست افشا شود. اگر duplicate وجود داشت، migration متوقف می‌ماند تا مالک سیاست رفع تعارض را تعیین کند. هیچ merge، حذف، انتخاب خودکار «رکورد برنده»، تغییر ORM/schema یا migration از این پروتکل مجاز نمی‌شود. طراحی قید نهایی باید هم‌زمان Jalali و legacy Gregorian را پوشش دهد و با نسخهٔ SQLite گزارش‌شدهٔ `3.45.3` پس از تأیید تطابق فایل، و زنجیرهٔ migration تأییدشده سازگار باشد.

این بخش فقط پروتکل audit را تعریف می‌کند؛ queryها اجرا نشده‌اند، هیچ داده/کد/مدل/schema/migration تغییر نکرده و تستی اجرا نشده است.


### 15.1 Queryهای تکمیلی برای طبقه‌بندی تاریخ‌ها

برای تفکیک وضعیت تاریخ در هر جدول، queryهای زیر شمارش‌های mutually exclusive ارائه می‌کنند. این queryها جایگزین validator تقویم جلالی نیستند و فقط completeness/range ساده را می‌سنجند.

```sql
-- MarketDaily: Gregorian/Jalali representation inventory
SELECT
  CASE
    WHEN trade_date IS NOT NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'GREGORIAN_ONLY'
    WHEN trade_date IS NOT NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'BOTH_COMPLETE'
    WHEN trade_date IS NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'JALALI_ONLY'
    WHEN trade_date IS NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'NO_DATE'
    ELSE 'PARTIAL_OR_MIXED'
  END AS date_state,
  COUNT(*) AS row_count
FROM market_daily
GROUP BY date_state
ORDER BY date_state;

-- MarketDaily: simple Jalali component range anomalies
SELECT market_data_id, company_id, jalali_year, jalali_month, jalali_day
FROM market_daily
WHERE (jalali_year IS NOT NULL AND jalali_year <= 0)
   OR (jalali_month IS NOT NULL AND (jalali_month < 1 OR jalali_month > 12))
   OR (jalali_day IS NOT NULL AND (jalali_day < 1 OR jalali_day > 31));

-- FXRate: Gregorian/Jalali representation inventory
SELECT
  CASE
    WHEN rate_date IS NOT NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'GREGORIAN_ONLY'
    WHEN rate_date IS NOT NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'BOTH_COMPLETE'
    WHEN rate_date IS NULL
     AND jalali_year IS NOT NULL AND jalali_month IS NOT NULL AND jalali_day IS NOT NULL
      THEN 'JALALI_ONLY'
    WHEN rate_date IS NULL
     AND jalali_year IS NULL AND jalali_month IS NULL AND jalali_day IS NULL
      THEN 'NO_DATE'
    ELSE 'PARTIAL_OR_MIXED'
  END AS date_state,
  COUNT(*) AS row_count
FROM fx_rates
GROUP BY date_state
ORDER BY date_state;

-- FXRate: simple Jalali component range anomalies
SELECT fx_rate_id, jalali_year, jalali_month, jalali_day
FROM fx_rates
WHERE (jalali_year IS NOT NULL AND jalali_year <= 0)
   OR (jalali_month IS NOT NULL AND (jalali_month < 1 OR jalali_month > 12))
   OR (jalali_day IS NOT NULL AND (jalali_day < 1 OR jalali_day > 31));
```

`PARTIAL_OR_MIXED` هر حالت ترکیبی ناقص را شامل می‌شود؛ برای هر ردیف این دسته، queryهای §15 برای نمایش شناسه و اجزای تاریخ استفاده شوند. مقدار سال فقط از نظر مثبت‌بودن بررسی شده است؛ دامنهٔ مجاز سال باید با قرارداد تقویم/دادهٔ پروژه تطبیق داده شود. هیچ‌یک از این queryها روز معتبر ماه یا leap-year جلالی را اثبات نمی‌کنند.

## 16. Current physical/source crosswalk — 2026-12-13

This addendum supersedes earlier source statements in this report that EXCHANGE_CENTER persistence and Jalali unique keys were absent from the implementation. It does not claim that every installed environment has the same schema.

- Clean Migration 10 / historical-v9 Migration 11 (market_fx_approval_scope_schema) rebuilds the FX tables with EXCHANGE_CENTER in the CheckConstraint, preflights duplicate/incomplete Jalali identities, adds unique partial Jalali indexes for MarketDaily and FXRate, and installs guards against incomplete Jalali tuples. Current models src/models/market.py and src/models/fx.py expose the same unique Jalali indexes and rate-type constraint.
- Owner-reported restore to historical-v9 v13 in Master Packet §9.59 is beyond historical Migration 11, so that one restored target's recorded lineage includes this schema change. The agent did not inspect the target database; other environments remain unverified until owner-run inventory.
- Current src/ingestion/market/adapter.py has a narrow allowlist for J-Date, Ticker, Close, Volume, No and Value; Open/High/Low/Final are ignored and the DTO sets those fields to NULL. This matches the approved V1 MarketDaily mapping. Market ingestion validates full Jalali components and rejects the whole batch on invalid/conflicting rows.
- Current src/ingestion/fx/adapter.py accepts only FREE_MARKET and EXCHANGE_CENTER, selects the sell column only, applies ×10 only for FREE_MARKET and preserves source/canonical values separately.
- A remaining API-scope mismatch exists: src/ingestion/service.py::ingest_fx_rates validates against VALID_FX_RATE_TYPES, which also includes OPERATIONAL, OFFICIAL, ESTIMATED and MANUAL_OPERATOR. The owner-approved V1 file/feed contract lists only FREE_MARKET and EXCHANGE_CENTER. Direct FxRateInput callers can therefore bypass the narrower XLSX adapter unless a Feed-profile boundary is enforced. No code change was made here.
- MarketDaily/FX physical Jalali uniqueness is now represented in source and Migration 10; the earlier 'no Jalali unique index' statement is historical. The exact installed schema and concurrent-session behavior still require owner-run target inventory/rehearsal.

**Status:** Task 009 / DB-DES-004 remains PARTIAL because Market/FX source publication/availability and revision/correction evidence, FREE_MARKET sample/profile, full Feed/caller crosswalk, and ShareCountHistory/CorporateAction input and provenance remain open. Static source/document review only; no tests, migration, SQLite/PRAGMA or database operation was run.