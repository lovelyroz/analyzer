# مأموریت جامع: تکمیل BANK Periodic Semantic Mapping، اتصال به Template Catalog و بستن Taskهای قابل‌بستن

## هدف اصلی

در پروژه `lovelyroz/analyzer`، وضعیت واقعی Taskهای باز مرتبط با مسیر گزارش مالی دوره‌ای بانک‌ها را بررسی و تا حد ممکن از نظر کد، قرارداد، تست و مستندات تکمیل کن.

مبنای کار، تصمیم‌های قبلاً مصوب مالک و فایل اکسل فعلی Parsian است. طراحی‌های مصوب را دوباره باز نکن. هدف تولید خروجی فنی قابل‌اتکا و قابل‌آزمون است، نه صرفاً گزارش‌نویسی یا تغییر ظاهری وضعیت Taskها.

## 1. قواعد غیرقابل‌مذاکره

1. دامنهٔ فعال فقط `BANK` است. برای صنایع دیگر طراحی یا پیاده‌سازی نکن.
2. برای همه بانک‌ها یک Template مشترک مصوب به‌ازای نوع گزارش وجود خواهد داشت؛ Template جداگانه برای هر بانک نساز.
3. الگوی رنگی و قواعد استخراج مصوب را بازطراحی، بازبینی تکراری یا برای هر بانک تکرار نکن.
4. اگر ساختار یک Workbook با الگوی مشترک سازگار نیست، mismatch دقیق را ثبت کن و تغییر Template را به تأیید مالک موکول کن.
5. گزارش فعالیت ماهانه و گزارش مالی دوره‌ای دو استاندارد مستقل‌اند. Taxonomy شش‌گانهٔ ماهانه را به گزارش دوره‌ای تعمیم نده.
6. تمام مبالغ پولی گزارش‌ها بر حسب **میلیون ریال** هستند؛ حتی مبالغی که از ارز خارجی به معادل ریالی تبدیل شده‌اند. EPS ریال به‌ازای هر سهم، درصد، نرخ، نسبت، تعداد و تاریخ پول محسوب نمی‌شوند و نباید با مقیاس مبلغ پولی تبدیل شوند.
7. بانک‌ها فیلد فروش ندارند؛ هیچ واحد فروش یا منطق فروش برای بانک ایجاد نکن.
8. داده‌های گزارش‌شده ذخیره می‌شوند؛ خروجی محاسباتی، KPI، Forecast محاسبه‌شده و تحلیل برنامه در DB ذخیره نمی‌شود.
9. عدد اعشاری در DB لازم نیست. قرارداد عددی مصوب و تبدیل Decimal/ROUND_HALF_UP را تغییر نده.
10. مقدار خالی سلول خاکستری طبق تصمیم مصوب صفر resolve می‌شود؛ شواهد خام blank باید حفظ شود.
11. هیچ Metric ID، Dimension یا رابطهٔ اقتصادی را حدس نزن. مورد نامطمئن باید `UNCLASSIFIED` یا صریحاً unresolved بماند.
12. هیچ تصمیم مصوب قبلی را دوباره از مالک نپرس.
13. هیچ migration، دیتابیس عملیاتی، ingestion واقعی، اجرای اپلیکیشن یا تغییر Workbook انجام نده.
14. تست اجرا نکن. مالک تست‌ها را در محیط محلی اجرا می‌کند.
15. Commit یا Push نکن. فایل‌های تغییرکرده را در همان مسیرهای پروژه نگه دار و در گزارش نهایی فهرست دقیق آن‌ها را بده.

## 2. فایل‌های مرجع الزامی

قبل از تغییر کد، این فایل‌ها را بخوان و با هم تطبیق بده:

### شواهد Workbook و نگاشت

- `excel/parsian_periodic.xlsx`
- `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_STRUCTURAL_CATALOG_MAPPING.md`
- `database/reports/DB_ING_005_PARSIAN_CURRENT_WORKBOOK_CELL_EXTRACTION.md`
- `database/reports/parsian_current_workbook_cell_extraction.json`
- `database/reports/DB_ING_006_PARSIAN_BANK_PERIODIC_TEMPLATE_DEFINITION.md`
- `database/reports/parsian_bank_periodic_template_definition_candidate.json`
- `database/reports/DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md`
- `database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json`
- `database/reports/DB_ING_009_PARSIAN_CURRENT_WORKBOOK_ROW_SEMANTIC_MAPPING_PROPOSAL.md`
- `database/dictionaries/header_dictionary.json`
- `database/reports/BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md`

### وضعیت پیاده‌سازی و قرارداد

- `database/reports/DB_ING_003_EXCEL_ADAPTER_READINESS.md`
- `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_IMPLEMENTATION_GAP_REPORT.md`
- `database/reports/DB_DES_013_DETERMINISTIC_EXCEL_TEMPLATE_MATCHING_CONTRACT.md`
- `database/reports/DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`، فقط برای خواندن و تطبیق وضعیت Taskها و تصمیم‌های ثبت‌شده.

### کد و تست‌های مرتبط

- `src/models/template_catalog.py`
- `src/ingestion/excel/template_catalog.py`
- `src/ingestion/excel/template_repository.py`
- `src/ingestion/excel/template_lifecycle.py`
- `src/ingestion/excel/deterministic_matcher.py`
- `src/ingestion/excel/adapter.py`
- `src/ingestion/excel/approval_gate.py`
- `src/ingestion/excel/canonical_input.py`
- `src/ingestion/excel/dto.py`
- `src/ingestion/excel/reader.py`
- `src/tests/test_template_catalog_repository.py`
- `src/tests/test_excel_template_catalog.py`
- `src/tests/test_excel_template_matching.py`
- `src/tests/test_excel_adapter.py`
- `src/tests/test_excel_canonical_ingestion_integration.py`
- `src/tests/test_excel_canonical_input.py`
- `src/tests/test_excel_observation_dto.py`
- `src/tests/test_canonical_ingestion_admission.py`
- `src/tests/test_canonical_writer.py`

فقط در صورت نیاز واقعی، فایل‌های دیگری را باز کن و دلیل نیاز را در گزارش ثبت کن. فایل‌های بالا را بی‌دلیل در گزارش تکرار نکن.

## 3. کنترل هویت منبع و شواهد

نسخهٔ مرجع Workbook فعلی:

- مسیر: `excel/parsian_periodic.xlsx`
- SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- Worksheet: `Recovered_Sheet1`
- 17 جدول، 15 زیرجدول
- 459 سلول خاکستری متعلق به دقیقاً یک مالک، فشرده‌شده در 60 بازه
- 218 برچسب ردیف، 49 سلول یادداشت واحد/اندازه‌گیری
- 89 سلول خاکستری خالی که raw blank آن‌ها باید حفظ شود
- تمام 15 زیرجدول دارای header inheritance از نوع `PARENT` هستند.

قبل از هر استفاده از شواهد، SHA-256 را با گزارش‌ها و Candidate تطبیق بده. Workbook را فقط read-only بخوان و هرگز ذخیره یا اصلاح نکن.

از مقادیر تاریخی DB_DES_015 و DB_DES_016 برای اثبات محتوای Workbook فعلی استفاده نکن؛ hash آن‌ها متفاوت است.

## 4. تکمیل نگاشت معنایی

گزارش DB-ING-009 یک semantic pass اولیه برای هر 17 جدول دارد. آن را با JSON سلول‌به‌سلول DB-ING-007 تطبیق بده.

کارهای لازم:

### 4.1 نگاشت ستون‌ها

برای هر یک از 459 سلول خاکستری:

- شناسه جدول و زیرجدول
- مختصات سلول
- برچسب خام ردیف
- مسیر کامل Header ستون پس از حذف تکرارهای یکسان merged anchor
- نوع مقدار: AMOUNT / EPS / RATE / RATIO / QUANTITY / DATE / TEXT یا نوع دقیق‌تر مستند
- واحد و ارز، فقط در صورت وجود شواهد
- نقش زمانی: INSTANT / DURATION / نامشخص
- مبنای زمانی: YTD / STANDALONE / نامشخص، فقط در صورت اثبات
- نقش مقدار: ACTUAL / COMPARATIVE / FORECAST / PLAN، فقط در صورت اثبات
- نقش ردیف: DETAIL / SUBTOTAL / TOTAL / OPENING / MOVEMENT / CLOSING / SECTION / OTHER
- وضعیت نگاشت: MAPPED / UNCLASSIFIED / AMBIGUOUS
- دلیل و منبع تصمیم

این ماتریس باید قابل بازتولید و machine-readable باشد. اگر لازم است JSON مستقل بساز؛ JSON موجود DB-ING-007 را دستکاری نکن.

### 4.2 موارد حساس

موارد زیر را حتماً با شواهد سلولی و Header بررسی کن:

- T01: تفکیک درآمد/هزینه، جمع‌ها، سود خالص، عملیات متوقف‌شده، EPS و سرمایه.
- T03: مانده دارایی، بدهی و حقوق مالکانه؛ جمع‌ها با اجزا دوباره‌شماری نشوند.
- T04: ماتریس تغییرات حقوق مالکانه؛ ستون‌ها و تاریخ‌های افتتاحیه، تعدیل، حرکت و اختتامیه.
- T05: جریان عملیاتی، سرمایه‌گذاری و تأمین مالی در برابر مانده اول/پایان وجه نقد و اثر نرخ ارز.
- T06: مانده ناخالص، کسورات، مانده خالص، وثیقه، پایه ذخیره، نرخ ذخیره و مبلغ ذخیره؛ رابطه‌ها را بدون شواهد محاسبه نکن.
- T07: مانده سپرده در برابر نرخ متوسط و متن پیش‌بینی.
- T08: ماهیت تعهدات خارج از ترازنامه؛ آن‌ها را به دارایی/بدهی تبدیل نکن.
- T09: مبلغ، نرخ حق‌الوکاله و نسبت کفایت سرمایه.
- T10: درآمد انواع تسهیلات و سپرده‌گذاری؛ با خلاصه‌های T01 دوباره‌شماری نشود.
- T11 و T12: تفاوت سود سرمایه‌گذاری، بهای تمام‌شده، درآمد شرکت سرمایه‌پذیر و درصد مالکیت.
- T13/T14/T15/T16: هم‌پوشانی درآمد و هزینه با T01 و یکدیگر.
- T17: مقدار غیرعادی متنی/عددی A405 یعنی `-44764295` را بررسی کن؛ آن را Metric یا برچسب معنایی فرض نکن.

### 4.3 خروجی معنایی

خروجی باید دو سطح را تفکیک کند:

1. **Row semantic mapping:** معنای ردیف و نقش آن.
2. **Column/value semantic mapping:** معنای دقیق ستون، واحد، دوره و نوع مقدار.

نگاشت ساختاری عنوان 17 جدول به Standard Headerها را دوباره انجام نده؛ آن کار در DB-ING-006 و DB-ING-004 ثبت شده است.

اگر معنای ستون یا رابطه اقتصادی اثبات نشد، `UNCLASSIFIED` بماند. برای این موارد Metric ID نساز.

## 5. اتصال نگاشت به Template Catalog و مسیر Ingestion

پس از تکمیل تحلیل، کد جاری را بررسی و فقط شکاف‌های واقعی را پیاده‌سازی کن.

موارد مورد بررسی:

1. آیا Template Catalog واقعاً با scope مشترک `INDUSTRY/BANK` کار می‌کند؟
2. آیا برای هر BANK report type فقط یک TemplateVersion مشترک قابل resolve است؟
3. آیا Resolver هیچ fallback ناخواسته‌ای به Template شرکت‌محور ندارد؟
4. آیا approval دقیقاً به BANK + report type + template + version + definition hash محدود است؟
5. آیا Template candidate فقط پس از تأیید مالک قابل تبدیل به DRAFT/APPROVED و استفاده در ingestion است؟
6. آیا 60 Extraction Span دقیق و بدون گسترش مستطیلی به node و column slot صحیح متصل می‌شوند؟
7. آیا PARENT inherited slots در parent بدون ownership مستقیم نیز درست کار می‌کنند؟
8. آیا Matcher فقط fingerprint مصوب و deterministic را کنترل می‌کند و از رنگ/Border برای استخراج runtime استفاده نمی‌کند؟
9. آیا 101 merged range که در evidence ثبت شده‌اند، در قرارداد matcher تعیین تکلیف شده‌اند؟ اگر matcher آن‌ها را کنترل نمی‌کند، این محدودیت را صریح ثبت کن؛ enforcement را بدون تصمیم/قرارداد جدید مالکانه اضافه نکن.
10. آیا Adapter، Admission و Canonical Writer، فقط facts دارای mapping قطعی را می‌پذیرند و ابهام را به توقف کل گزارش تبدیل می‌کنند؟
11. آیا unit conversion، period identity، comparative، YTD و forecast/plan در سطح هر Fact نگهداری می‌شوند، نه با فرض یک دوره برای کل گزارش؟
12. آیا هیچ خروجی مشتق‌شده یا محاسبه‌شده‌ای به DB نوشته نمی‌شود؟

هیچ Templateی را در دیتابیس عملیاتی ثبت نکن. Candidate فعلی همچنان `CANDIDATE_ONLY_NOT_APPROVED` است. هیچ approval واقعی ایجاد نکن.

اگر برای کامل‌کردن یک مسیر نیاز به تغییر کد است، آن را همراه regression test بنویس؛ اما تست را اجرا نکن.

## 6. وضعیت Taskها و معیار بستن

ابتدا Taskهای مرتبط را از Master Packet و گزارش‌های جاری استخراج کن و وضعیت واقعی آن‌ها را با کد و شواهد تطبیق بده. حداقل این Taskها را بررسی کن:

- Task 007 / DB-DES-002: Metric/Dimension و semantic mapping گزارش دوره‌ای بانک.
- Task 008 / DB-DES-003: دوره‌ها، YTD، STANDALONE، INSTANT، comparative و PIT.
- Task 014 / DB-ING-001: Excel Reader.
- Task 015 / DB-ING-002: Observation DTO و source metadata.
- Task 016 / DB-ING-003: Excel Adapter و اتصال به مسیر Catalog/Canonical ingestion.
- Task 033 / DB-ING-006: تعریف و اتصال Template مشترک BANK و پذیرش ساختاری Parsian.

برای هر Task یک جدول ارائه کن:

| Task | وضعیت فعلی مستند | شواهد کد/تست | کار انجام‌شده در این مأموریت | مانع واقعی باقی‌مانده | وضعیت پیشنهادی |
|---|---|---|---|---|---|

قواعد:

- فقط وقتی Task را DONE پیشنهاد بده که تمام معیارهای پذیرش آن با کد، تست مالک و شواهد لازم پوشش داده شده باشند.
- مستندسازی به‌تنهایی دلیل DONE نیست.
- اگر تست مالک هنوز اجرا نشده، وضعیت را به‌دلیل نبود شاهد تست DONE نکن.
- اگر approval مالک یا Workbook مستقل لازم است، آن را به‌عنوان external gate مشخص کن؛ این مانع را با کد یا حدس دور نزن.
- Taskهای غیرمرتبط را برای افزایش تعداد بسته‌شده‌ها وارد دامنه نکن.
- وضعیت Master Packet و داشبورد را خودسرانه تغییر نده؛ در پایان پیشنهاد دقیق تغییر وضعیت و متن مستندات لازم را ارائه کن.

## 7. تست‌ها و شواهد

تست اجرا نکن. هیچ دستور pytest، migration، script، app یا DB اجرا نکن.

فقط تست‌های لازم را اضافه یا اصلاح کن و نام دقیق آن‌ها را گزارش بده تا مالک اجرا کند.

توجه ویژه به regression قبلی:

- `test_template_catalog_repository.py` آخرین بار توسط مالک با نتیجه **25 passed in 8.74s** اجرا شده است.
- این نتیجه فقط برای وضعیت کد/تست همان زمان معتبر است.
- تست‌ها را دوباره اجرا نکن و نتیجهٔ قبلی را به تغییرات جدید تعمیم نده.
- تست‌های تاریخی v9، guardهای SQL، fingerprint، inherited parent slots و lifecycle approval نباید تضعیف یا حذف شوند.

## 8. محدودیت فایل‌ها و تغییرات

- فایل‌های تصمیم مصوب، Workbook، DB، Migration و Candidate تأییدنشده را تغییر نده.
- Master Packet، WORKFLOW_RULES.md، index.md، reply.md و zErrors.md را ویرایش نکن.
- فایل‌های JSON/MD موجود DB-ING-005/006/007 را بازنویسی نکن.
- فایل جدید برای خروجی معنایی یا گزارش شکاف مجاز است.
- تغییر کد فقط در صورت وجود شکاف واقعی و با تست رگرسیون مجاز است.
- فایل‌های تغییرکرده را در همان مسیر اصلی پروژه نگه دار.
- Commit/Push نکن.

## 9. گزارش نهایی اجباری

در پایان فقط یک گزارش جامع و دقیق ارائه کن که شامل این موارد باشد:

1. SHA-256 منبع و تأیید تطبیق آن.
2. تعداد ردیف‌ها، ستون‌ها و سلول‌های نگاشت‌شده، MAPPED، UNCLASSIFIED و AMBIGUOUS.
3. فهرست دقیق فایل‌های ایجادشده/تغییریافته با مسیر کامل.
4. خلاصه تغییرات کد و علت هر تغییر.
5. تست‌های اضافه/تغییریافته، بدون اجرای آن‌ها.
6. وضعیت جداگانه Taskهای 007، 008، 014، 015، 016 و 033.
7. موانع واقعی باقی‌مانده که به تصمیم یا مدرک بیرونی نیاز دارند.
8. دستورات PowerShell ساده و دقیق برای اجرای تست‌های لازم توسط مالک؛ از python -c و دستورهای دارای quoting پیچیده استفاده نکن.
9. مشخص کن کدام Taskها واقعاً آمادهٔ بستن هستند و کدام‌ها هنوز PARTIAL می‌مانند؛ هیچ ادعای تأیید Template یا آمادگی Production نکن مگر شواهد کامل وجود داشته باشد.

**اولویت نهایی:** تکمیل واقعی مسیر فنی و حذف شکاف‌های قابل‌حل؛ نه تغییر صوری وضعیت Taskها و نه تکرار تصمیم‌های قبلی مالک.