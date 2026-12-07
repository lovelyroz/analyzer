# مأموریت: استخراج مستقل و فقط‌خواندنی محتوای Workbook فعلی Parsian

## هدف
از روی فایل واقعی `excel/parsian_periodic.xlsx`، متن و ساختار سلول‌ها را استخراج کن تا بتوانیم تعریف کامل و قابل‌ثبت Template مشترک BANK را بسازیم. گزارش‌های تاریخی و proofهای متصل به hashهای قدیمی را منبع تأیید محتوا قرار نده.

## فایل‌های ورودی
1. `excel/parsian_periodic.xlsx`
2. `database/reports/parsian_template_candidate_register.json`
3. `database/reports/parsian_template_candidate_audit_current.json`
4. `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_STRUCTURAL_CATALOG_MAPPING.md`
5. `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_IMPLEMENTATION_GAP_REPORT.md`
6. `src/ingestion/excel/deterministic_matcher.py`
7. `src/ingestion/excel/template_repository.py`
8. `src/models/template_catalog.py`

## مجوز و محدودیت اجرا
- مجاز هستی با Python و `openpyxl`، خود فایل XLSX را مستقیماً و فقط‌خواندنی باز کنی.
- مجاز هستی SHA-256 فایل را محاسبه و با مقدار مورد انتظار مقایسه کنی.
- مجاز هستی اطلاعات سلول‌ها، فرمول‌ها، نوع داده، رنگ، محدوده‌های ادغام‌شده و ساختار Header را استخراج کنی.
- فایل XLSX را تحت هیچ شرایطی ذخیره یا تغییر نده.
- اسکریپت `src/scripts/excel_template_annotation_audit.py` را اجرا نکن.
- هیچ تست، برنامهٔ پروژه، migration، عملیات دیتابیس یا ingestion اجرا نکن.
- هیچ فایل کد، مدل، قرارداد، Candidate Register یا Candidate Audit را تغییر نده.
- تصمیم مصوب واحد پولی پروژه «میلیون ریال» است؛ آن را دوباره بررسی یا سؤال نکن.
- همه بانک‌ها از یک Template مشترک استفاده می‌کنند؛ Template جداگانه برای Parsian نساز.

## مراحل دقیق

### 1. تأیید هویت فایل
- SHA-256 و اندازهٔ فایل را محاسبه کن.
- باید SHA-256 دقیقاً برابر باشد با:
  `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- نام و ordinal تمام Worksheetها، used range و تمام merged ranges را استخراج کن.
- اگر hash متفاوت بود، ادامه را متوقف و اختلاف را گزارش کن.

### 2. استخراج ۱۷ جدول
برای هر T01 تا T17:
- عنوان واقعی و مقدار سلول title را از خود Workbook بخوان.
- مختصات title cell و مقدار خام، مقدار نمایشی، فرمول و data type را ثبت کن.
- کل محدودهٔ header candidate را سلول‌به‌سلول استخراج کن؛ فقط سلول‌های آبی را گزارش نکن.
- متن دقیق تمام سلول‌های آبی ثبت‌شده در Candidate Audit را استخراج کن.
- برای هر ستون، مسیر Header از سطح بالاتر تا پایین‌ترین سطح را مشخص کن.
- سلول‌های ادغام‌شده و ارتباط آن‌ها با Headerها را مشخص کن.
- سلول خالی، سلول ادغام‌شدهٔ وابسته و سلول دارای متن را از هم تفکیک کن.
- هیچ Header یا عنوانی را حدس نزن.

### 3. استخراج ۱۵ زیرجدول
برای هر partition:
- marker cell و متن واقعی آن را از Workbook بخوان.
- محدوده و والد آن را کنترل کن.
- Header مورد استفاده را با شواهد واقعی تعیین کن.
- اگر Header از والد به ارث می‌رسد، دلیل ساختاری آن را ثبت کن.
- اگر استقلال Header محتمل است ولی اثبات نمی‌شود، آن را unresolved ثبت کن.

### 4. کنترل مالکیت سلول‌های استخراج
- فهرست ۴۵۹ سلول gray-positive و owner هر سلول را از Audit بخوان.
- همان مختصات را در Workbook فعلی کنترل کن.
- مقدار، فرمول، نوع داده و رنگ واقعی هر سلول را ثبت کن.
- ۶۰ بازهٔ پیوستهٔ ثبت‌شده در گزارش DB-ING-004 را با مختصات تک‌تک سلول‌ها تطبیق بده.
- هر اختلاف رنگ، مختصات، مالکیت، مقدار یا فرمول را دقیق گزارش کن.
- محدودهٔ بزرگ‌تر از سلول‌های واقعاً مالکیت‌دار تولید نکن.

### 5. موارد استثنا
مواردی مانند Headerهای تکراری، Headerهای خارج از محدوده، merged cellهای غیرمعمول، متن‌های توضیحی، ردیف‌های بدون داده و سلول‌های خاکستری خالی را جداگانه ثبت کن.
هیچ استثنایی را خودسرانه حذف یا اصلاح نکن.

### 6. خروجی‌ها
دو فایل جدید ایجاد کن:

1. `database/reports/DB_ING_005_PARSIAN_CURRENT_WORKBOOK_CELL_EXTRACTION.md`
2. `database/reports/parsian_current_workbook_cell_extraction.json`

JSON باید دادهٔ ساختاری ماشین‌خوان داشته باشد و حداقل شامل این موارد باشد:
- source SHA-256 و size
- worksheet identity و merged ranges
- title cells و مقادیر واقعی
- header candidateها و متن واقعی سلول‌ها
- ordered header paths به تفکیک ستون
- partition markerها و Header inheritance evidence
- ۴۵۹ سلول مالکیت‌دار، owner و مقدار واقعی هر سلول
- ۶۰ بازهٔ پیوسته و نتیجهٔ تطبیق آن‌ها
- unresolved items و exceptions

## معیار پایان
- تمام اطلاعات باید به hash فعلی متصل باشند.
- اطلاعات تاریخی hashهای `95f94e...` و `69186f...` را به‌عنوان دادهٔ فعلی وارد نکن.
- هیچ تعریف نهایی TemplateVersion یا approval تولید نکن.
- اگر هر موردی قابل اثبات نیست، صریحاً unresolved اعلام کن.
- Tasks 016 و 033 همچنان PARTIAL باقی بمانند.
- در پایان فقط گزارش را در `reply.md` خلاصه کن و دو فایل خروجی را در همان مسیرهای بالا تحویل بده.
- هیچ commit یا push انجام نده.