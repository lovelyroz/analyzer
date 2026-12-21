# وضعیت فعلی پروژهٔ Database

**آخرین بازبینی مستندات:** 2026-12-21  
**نقش این سند:** خلاصهٔ مدیریتی و نقطهٔ شروع مطالعه؛ این سند جایگزین قرارداد معماری یا مرجع رسمی وضعیت Taskها نیست.

## 1. از کجا شروع کنیم؟

برای فهم وضعیت پروژه فقط این چهار مرجع را به‌ترتیب بخوانید:

1. [این سند — وضعیت فعلی Database](DATABASE_CURRENT_STATE.md): چه چیزی ساخته یا تصمیم‌گیری شده، چه چیزی باقی مانده و از کجا باید ادامه داد.
2. [Database Architecture](../12_Database_Architecture_V1.1.md): قراردادها و تصمیم‌های معماری مصوب.
3. [Master Working Packet](DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md): مرجع رسمی شناسه، دامنه، معیار پذیرش و وضعیت هر Task.
4. [DB Work Log](reports/DB_WORK_LOG.md): تاریخچهٔ اجرا و شواهد پیشرفت؛ نه مرجع مستقل وضعیت.

**قاعده:** اگر این خلاصه با Architecture یا Master Packet اختلاف داشت، Architecture برای قرارداد مصوب و Master Packet برای وضعیت رسمی Taskها مرجع است. گزارش‌های دیگر فقط شواهد تخصصی‌اند.

## 2. تصویر کلی وضعیت

آخرین داشبورد رسمی Master Packet در 2026-12-21:

- 41 Task رسمی
- 14 DONE
- 26 PARTIAL
- 1 OPEN
- امتیاز وضعیت‌وزنی: 65.85% (تقریباً 66%)

روش محاسبه: DONE = 100، PARTIAL = 50 و OPEN/BLOCKED/STALLED = صفر. این شاخص درصد تکمیل واقعی پروژه یا درصد پذیرش Waveها نیست. Task 039 و Task 040 در دامنهٔ محدود خود DONE هستند؛ Task 041 / DB-IMPL-005 در وضعیت OPEN · 7/8 AC قرار دارد.

**تطبیق نهایی شمارش (2026-12-13):** دو شناسهٔ 036 و 037 در فهرست شماره‌دار اولیه جا افتاده بودند، اما دو workstream اجرایی متناظر در Master Packet وجود داشتند: Task 036 = DB-IMPL-001 (§9.45–§9.49؛ canonical database و Excel Writer) و Task 037 = DB-IMPL-003 (§9.50؛ canonical share history). هر دو به‌عنوان PARTIAL در فهرست رسمی و Waveهای W8/W7 ثبت شدند. داشبورد 12 DONE / 26 PARTIAL / 0 OPEN از 38 Task بدون تغییر ماند؛ DB-DES-036/037 همچنان فقط شناسهٔ سند طراحی‌اند.

## 3. چه چیزهایی تا امروز به دست آمده‌اند؟

### 3.1 قراردادها و تصمیم‌های پایه
- قرارداد منطقی canonical financial input در DB-DES-001 تدوین و در Architecture تثبیت شده است.
- تمایز Source Header، Standard Header، Label/Category، Metric و Mapping Rule تعریف شده است.
- قرارداد دورهٔ مالی شامل تقویم جلالی، INSTANT/DURATION، YTD/STANDALONE، دورهٔ اختصاصی هر Fact، comparative و PIT مستند شده است.
- قراردادهای Market، FX، Share و CorporateAction و قواعد واحد/تبدیل ارز تدوین شده‌اند.
- قرارداد اتمیک بودن ingestion، چرخهٔ IngestionRun، idempotency و رفتار failure/retry تعریف شده است.
- مسیر هدف Excel/CSV تا canonical FinancialFact، همراه با مرزهای structural، semantic، temporal، value validation، provenance و admission تعریف شده است.
- دامنهٔ جاری ورودی صورت‌های مالی روی Excel/CSV است؛ مسیر PDF بازنشسته شده است.

### 3.2 پیاده‌سازی و اعتبارسنجی انجام‌شده
- DTO مشاهدهٔ Excel و Reader مبتنی بر openpyxl پیاده‌سازی شده‌اند؛ متن literal و مقدار عددی native حفظ می‌شوند و formula رد می‌شود.
- مرز Candidate، parsing، کنترل period و approval/catalog در مسیرهای مرتبط پیاده‌سازی شده‌اند.
- canonical ORM و Writer تراکنشی، persistence نسخه/دوره/fact/provenance و rollback/audit مسیر canonical پیاده‌سازی شده‌اند.
- مسیرهای migration فعلی در source شامل lineage نصب پاک v1–v19 و continuation تاریخی با حفظ v9 و migrationهای v10–v20 هستند؛ این دو lineage یکسان یا قابل ادغام فرض نمی‌شوند. شواهد owner-run recovery/restore در §9.59 فقط تا historical-v9 v13 را اثبات می‌کند؛ وضعیت نصب‌شدهٔ فعلی و اعمال v14–v20 هنوز با inventory کامل مالک تأیید نشده است.
- کاتالوگ پایدار Template مشترک BANK و ساختار candidate پارسیان پیاده‌سازی/بررسی شده‌اند؛ candidate ساختاری هنوز به معنی approval معنایی یا پذیرش workbook مستقل نیست.
- Task 038 (Recovery Artifact V1 Milestone A، فقط artifact validator) با 8/8 معیار DONE شده است؛ این نتیجه مجوز SQLite، Recovery یا Phase B نیست.

### 3.3 پیشرفت‌های معیارمحور مهم
- Task 016: چهار معیار از هفت معیار (4/7)؛ Template واقعی approved، semantic/temporal mapping، قرارداد مالی CSV و پذیرش workbook مستقل باقی است.
- Task 033: شش معیار از هشت معیار (6/8)؛ semantic mapping/approval و پذیرش workbook مستقل دورهٔ بعد باقی است.
- Task 038: هشت معیار از هشت معیار؛ DONE.
- سایر وضعیت‌ها فقط از Master Packet خوانده شوند؛ این سند فهرست موازی Taskها ایجاد نمی‌کند.

## 4. کارهای مهم باقی‌مانده

این موارد خلاصهٔ محورهای باز هستند، نه Task ID یا معیار پذیرش جدید:

1. **تکمیل ممیزی وضعیت واقعی و مسیرهای مصرف:** تکمیل inventory قیود/ایندکس/FK و تطبیق دو lineage، نقشهٔ کامل read/write/caller/downstream و تفکیک شواهد source از schema نصب‌شده. Task 001 / DB-AUD-001 همچنان PARTIAL است.
2. **تثبیت رابطهٔ Report، ReportVersion، FinancialPeriod و Fact:** قرارداد منطقی وجود دارد، اما تطبیق کامل مدل، adapter، writer، query و مصرف‌کننده‌ها باز است.
3. **تکمیل استانداردهای واقعی BANK:** رفع ابهام Metric/Dimension، نهایی‌سازی استاندارد ماهانه و دوره‌ای، تأیید semantic mapping و پذیرش workbook مستقل.
4. **تکمیل physical schema و migration acceptance:** اختلاف‌های ORM و migration باید با اصلاحات مجاز و تست‌های واقعی در هر دو lineage تعیین تکلیف شوند؛ گزارش ممیزی به‌تنهایی این کار را انجام نمی‌دهد.
5. **تکمیل end-to-end و downstream:** پذیرش Excel/CSV واقعی و اثبات حفظ معنا، دوره، واحد، provenance، PIT و atomicity در مصرف‌کننده‌ها.
6. **دریافت شواهد محیط نصب‌شده از مالک:** هر ادعای مربوط به دیتابیس محلی/عملیاتی باید بر خروجی read-only مالک متکی باشد؛ از روی GitHub source قابل اثبات نیست.

## 5. مهم‌ترین مرزهای فنی و اجرایی

- دامنهٔ صورت‌های مالی فعلی BANK است؛ برای صنایع دیگر استاندارد واقعی جداگانه لازم است.
- ورودی‌های جاری Excel/CSV هستند؛ PDF در دامنهٔ فعال نیست.
- دادهٔ گزارش‌شده باید به‌عنوان منبع حفظ شود؛ خروجی تحلیل مشتق‌شده در دیتابیس ذخیره نمی‌شود.
- هیچ migration مخرب، حذف جدول/ستون یا بازنویسی داده بدون بررسی سازگاری و مجوز صریح مالک انجام نمی‌شود.
- تست‌ها را مالک اجرا می‌کند؛ گزارش pass فقط با خروجی واقعی مالک ثبت می‌شود.
- وجود مدل یا adapter در source به‌تنهایی اثبات استفادهٔ production یا مهاجرت همهٔ مصرف‌کننده‌ها نیست.
- هیچ فایل گزارش قدیمی به‌تنهایی وضعیت رسمی Task را تعیین نمی‌کند.

## 6. سامان‌دهی مستندات

### مرجع‌های جاری
| فایل | نقش |
|---|---|
| `12_Database_Architecture_V1.1.md` | قرارداد معماری مصوب |
| `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` | وضعیت و پذیرش رسمی Taskها |
| `database/DATABASE_CURRENT_STATE.md` | خلاصهٔ قابل‌فهم وضعیت فعلی |
| `database/reports/DB_WORK_LOG.md` | تاریخچهٔ عملیات و شواهد پیشرفت |
| `database/dictionaries/header_dictionary.json` | دیکشنری ساختاری Header |

### گزارش‌های تخصصی که باید حفظ شوند
گزارش‌های DB-AUD، DB-DES، DB-ING، DB-MIG، DB-TEST و خروجی‌های نمونهٔ Excel شواهد تخصصی‌اند. آن‌ها ممکن است قدیمی، provisional یا صرفاً تاریخی باشند؛ این وضعیت باید از متن هر گزارش خوانده شود. صرف قدیمی بودن، دلیل حذف شاهد فنی نیست.

### اسناد تاریخی
- `database/archive/` برای معماری‌های جایگزین‌شده و تاریخی است.
- `DB_WORK_LOG_ARCHIVE_2026-12-12_CYCLE_01.md` سابقهٔ ثبت‌شده است و نباید با Work Log جاری ادغام یا حذف شود.
- گزارش بازنشستگی PDF و ممیزی‌های مرتبط صرفاً سابقهٔ تصمیم‌اند؛ PDF دیگر پیش‌نیاز کار جاری نیست.

### اسناد کنترلی منسوخ‌شده
دو فایل موقتِ طراحی/کنترل اجرای Task 001 که باعث دوگانگی بین «بسته‌های ممیزی» و «بسته‌های تکمیل Task» شده بودند، پس از انتقال نتیجهٔ معتبرشان به گزارش‌های نهایی و این خلاصه حذف شدند:
- `DB_OUTCOME_FIRST_REMAINING_TASK_REDESIGN_V1.md`
- `DB_AUD_001_EXECUTION_PACKAGES_V1.md`

گزارش‌های اصلی parity، coverage/risk و closure decision حفظ شده‌اند؛ بنابراین شواهد فنی حذف نشده‌اند.

## 7. روش ادامهٔ کار از این نقطه

1. قبل از شروع هر کار، Outcome و معیار پذیرش همان Task از Master Packet استخراج شود.
2. اگر معیار پایان قابل اثبات نیست یا دامنه باز است، ابتدا همان Task بازطراحی شود؛ بسته‌های اجرایی قبل از تثبیت Outcome ساخته نشوند.
3. کارهای مستقلِ کشف‌شده به Task مستقل ارجاع شوند و به‌صورت خودکار دامنهٔ Task جاری را گسترش ندهند.
4. گزارش‌ها فقط در صورت داشتن نتیجه یا شاهد جدید به‌روزرسانی شوند؛ فایل موازی برای وضعیت Task ایجاد نشود.
5. پس از هر بستهٔ بزرگ، Master Packet و Work Log در یک reconciliation واحد به‌روز شوند.

**نقطهٔ شروع اجرایی فعلی (بازبینی 2026-12-21):** گیت جاری Task 041 / DB-IMPL-005 است. قرارداد DB-DES-068 با query version 1.0.0-draft.4 و synthetic harness برای C01–C14 ثبت شده‌اند. Master Packet و Checklist Register وضعیت OPEN · 7/8 AC را نشان می‌دهند. AC8 به independent reviewer sign-off نیاز دارد. اصلاح C14 برای بازگرداندن BLOCKED envelope در source ثبت شده، اما اجرای focused/full tests و CI روی commit اصلاحی هنوز در اسناد وضعیت جاری اثبات نشده است؛ نتایج اجرای قبلی را به commit جدید نسبت ندهید. گام بعدی، ثبت نتیجهٔ تست و CI روی head اصلاح‌شده و سپس تکمیل independent review است. G2 باز، Registry admission تأییدنشده، Phase B آماده‌نشده و ارتقای historical-v9 v28 همچنان HOLD است. Taskهای 039–041 workstreamهای مستقل‌اند و نباید به‌زور داخل درصد W0–W8 ادغام شوند.
## 8. کنترل سراسری اجرا با Wave و Task Checklist

چارچوب اجرایی سراسری در [PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md](PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md) ثبت شده است. [TASK_CHECKLIST_REGISTER.md](TASK_CHECKLIST_REGISTER.md) چک‌لیست Taskها را نگه می‌دارد و [reports/waves/README.md](reports/waves/README.md) فهرست گزارش‌های زندهٔ W0–W8 است. گزارش‌های Wave منبع اجرایی شواهد برای به‌روزرسانی Checklist Register هستند؛ پس از reconciliation، وضعیت رسمی فقط در Master Packet تعیین می‌شود. آخرین داشبورد رسمی شامل 41 Task است؛ Waveهای W1–W5 و W7–W8 NOT BASELINED هستند و W6 برابر 10/15 AC (66.7%) است. Taskهای 039–041 جداگانه گزارش می‌شوند. درصد Wave تا زمان تکمیل baseline تمام ACهای اعضای آن به‌صورت NOT BASELINED نمایش داده می‌شود و عدد حدسی تولید نمی‌شود.

موج‌بندی W0–W8 پس از تطبیق Task 036/037 تثبیت شد. Task 037 / DB-IMPL-003 در W7 و Task 036 / DB-IMPL-001 در W8 قرار دارند؛ Outcome/status آن‌ها از workstreamهای موجود در Master Packet §§9.45–§9.50 و گزارش‌های اجرایی متناظر ثبت شده‌اند. درصد Waveها همچنان فقط با denominator رسمی و قابل‌ردیابی محاسبه می‌شود.

**ثبت استاندارد دائمی Wave (2026-12-14):** `PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md` برای همهٔ Waveهای باقی‌ماندهٔ Database مرجع اجرایی لازم است. پیش از هر Delivery باید ماتریس کامل AC→منبع→تغییر→تست→شاهد→قاعدهٔ بستن و فرمان واحد مالک آماده باشد؛ نقص در baseline یعنی NOT READY / NOT BASELINED و آغازنکردن Delivery. وضعیت جاری: W2 owner-run verification با 324 passed / 0 failed تکمیل شده؛ W3 تحویل و تست مالک را با 582 passed / 0 failed ثبت کرده است، اما شواهد محیط/تصمیم‌های مالک و baseline پذیرش آن بازند. W4 نیز تحویل فنی کامل دارد و هفت ماژول تست آن از اجرای موفق W2 قابل reuse است؛ بنابراین تست تکراری لازم نیست. inventory فقط‌خواندنی دیتابیس محلی پیکربندی‌شده دریافت شد: SQLite 3.45.3، lineage تاریخی v9 تا v13، بدون FK violation و با integrity_check=ok؛ جدول‌های canonical خالی و دادهٔ legacy شامل 505 RawFinancialFact است. دو جدول forecast مورد بحث در همین DB غایب‌اند. هشدارهای نام migration در اسکریپت inspection ناشی از بررسی صرفاً clean lineage است و با lineage معتبر تاریخی v9 اشتباه گرفته شده. گیت‌های باقی‌مانده W4، اثبات هویت connection زنده/سایر محیط‌ها، شواهد preservation برای rebuild و rehearsal نسخه‌های v14–v20/v14–v19 هستند؛ هیچ migration عملیاتی مجاز نیست.


**W4 Migration 17/18 preservation follow-up (2026-12-15):** بازبینی مستقیم کد نشان داد rebuild جدول `company_table_template` در clean v17 / historical-v9 v18 ایندکس‌ها و تریگرهای سفارشی متصل به جدول را حذف می‌کرد. کد `src/migrations/runner.py` اکنون این SQL objectها را snapshot و restore می‌کند، تمام فیلدهای legacy کپی‌شده را ردیف‌به‌ردیف تطبیق می‌دهد، تعریف FKهای مقصد را تطبیق می‌دهد و در برابر ستون/قید/FK پشتیبانی‌نشده یا برخورد نام objectها fail-closed است. تست جدید در `src/tests/test_template_catalog_repository.py` ماندگاری ایندکس سفارشی و اجرای واقعی تریگر سفارشی پس از rebuild را بررسی می‌کند. Commit کد: `7f4de583df20aada2fe1e2e1cdace156a57a0789`؛ commit تست: `7a438d703077b270aea91e78b0b7cc7749b0ad93`. فایل‌ها پس از ثبت دوباره fetch و تطبیق دقیق شده‌اند؛ اجرای تست توسط مالک هنوز انجام نشده و هیچ نتیجهٔ موفقی ادعا نمی‌شود. این تغییر نه migration rehearsal است و نه مجوز اجرای migration روی DB عملیاتی. W4 باز، Tasks 005/011/012 در وضعیت PARTIAL و پذیرش NOT BASELINED باقی می‌ماند.
