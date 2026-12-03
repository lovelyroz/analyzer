## PROMPT 5 — Persistent BANK Excel Template Catalog and Lifecycle

Repository: `lovelyroz/analyzer`

### هدف
تکمیل DB-DES-008 و تبدیل Template Catalog فعلی از in-memory resolver به قرارداد پایدار ORM/schema/repository، با حفظ سازگاری پیاده‌سازی فعلی.

### Task scope
- Task 013 / DB-MIG-003 (فقط در بخش مرتبط با schema جدید)
- Task 016 / DB-ING-003
- Task 033 / DB-ING-006
- DB-DES-008

### تصمیم‌های اجرایی

1. دامنه فقط BANK است. برای صنایع دیگر Template یا Mapping نساز.
2. دو نوع گزارش رسمی فعلی عبارت‌اند از:
   - `MONTHLY_ACTIVITY`
   - `PERIODIC_FINANCIAL`
3. نوع گزارش باید شناسهٔ کنترل‌شده داشته باشد؛ رشتهٔ آزاد نباید مبنای هویت Template باشد.
4. هر Template دقیقاً به یک شرکت و یک نوع گزارش تعلق دارد.
5. نسخه‌های Template immutable هستند. تغییر Layout باید نسخهٔ جدید ایجاد کند.
6. Lifecycle شامل `DRAFT`، `APPROVED` و `RETIRED` است.
7. در هر محدودهٔ شرکت و نوع گزارش حداکثر یک نسخهٔ APPROVED فعال مجاز است.
8. نسخهٔ گزارش مالی canonical باید بتواند نسخهٔ دقیق Template مورد استفاده در استخراج را شناسایی کند تا provenance تاریخی از بین نرود.
9. زنجیرهٔ `supersedes` باید صریح، معتبر و بدون cycle باشد.
10. Resolver فعلی حفظ شود و به‌جای دریافت فهرست دلخواه در حافظه، از repository پایدار و قابل‌آزمون داده دریافت کند.
11. هیچ Template یا Mapping تأییدنشده‌ای نباید به وضعیت APPROVED منتقل شود.
12. Parsian همچنان `CANDIDATE_ONLY_NOT_APPROVED` باقی بماند.

### کارهای الزامی

**A. طراحی فیزیکی**

- DB-DES-008 را از PROPOSED به طرح فیزیکی دقیق و قابل پیاده‌سازی ارتقا بده.
- ساختار ReportType، Template، TemplateVersion و ارتباط با CanonicalReportVersion را تعیین کن.
- FKها، UNIQUEها، CHECKها، indexها، رفتار حذف و محدودیت نسخه‌های فعال را مشخص کن.
- سازگاری با SQLite و MigrationRunner موجود را رعایت کن.
- داده‌های legacy و جدول‌های legacy را بازنویسی یا حذف نکن.
- برای نگهداری نسخهٔ دقیق Template در provenance راه‌حل مشخص ارائه کن.

**B. ORM و Migration source**

- ORM مدل‌های جدید را اضافه کن.
- Migration افزایشی و forward-only طراحی و در source پیاده‌سازی کن.
- migration باید preflight، fail-closed و قابل rollback در صورت شکست تراکنش باشد.
- مسیر clean-install و historical-v9 continuation را هر دو پوشش بده.
- هیچ migration را اجرا نکن.

**C. Repository و Resolver**

- `template_catalog.py` را به repository پایدار متصل کن.
- resolver فقط نسخهٔ APPROVED و سازگار با company/report type را برگرداند.
- انتخاب مبهم، نبود نسخه، نسخهٔ RETIRED، approval نامعتبر و supersession نامعتبر باید fail-closed باشند.
- Adapter و writer باید از یک قرارداد واحد استفاده کنند.
- هویت Template استفاده‌شده باید در CanonicalReportVersion یا provenance قابل بازیابی باشد.
- هیچ fallback خودکار به Template شرکت دیگر یا نوع گزارش دیگر مجاز نیست.

**D. مدیریت چرخهٔ تأیید**

- ایجاد DRAFT، ایجاد نسخهٔ جدید، APPROVE و RETIRE را با قواعد روشن پیاده‌سازی کن.
- تغییر نسخهٔ APPROVED ممنوع باشد.
- تأیید نسخهٔ جدید باید وضعیت نسخهٔ قبلی را به‌صورت کنترل‌شده تعیین تکلیف کند.
- actor، زمان تأیید و مرجع تأیید قابل ردیابی باشند.
- اگر زیرساخت احراز هویت یا UI موجود نیست، آن را اختراع نکن؛ قرارداد service/API را آماده کن و محدودیت را مستند کن.

**E. آزمون‌ها**

تست‌های زیر را اضافه یا اصلاح کن:
- uniqueness شرکت + نوع گزارش
- uniqueness شماره نسخه
- حداکثر یک APPROVED در هر scope
- immutable بودن نسخه تأییدشده
- FK و referential integrity
- approval و retirement lifecycle
- supersession chain و cycle rejection
- exact template version provenance
- جلوگیری از cross-company و cross-report-type resolution
- clean-install migration lineage
- historical-v9 continuation lineage
- rollback و حفظ داده در migration failure

### محدودیت‌های غیرقابل‌تخطی

- هیچ تستی اجرا نکن؛ فقط تست‌ها را بنویس.
- هیچ دیتابیسی را باز، migrate، اصلاح، restore یا جایگزین نکن؛ حتی recovery یا staging.
- هیچ workbook واقعی را تغییر نده.
- هیچ Parsian bound یا mapping را تأیید نکن.
- قرارداد CSV مالی را حدس نزن یا پیاده‌سازی نکن.
- هیچ فایل `reply.md`، `zErrors.md`، `temp.md` یا `WORKFLOW_RULES.md` را تغییر نده.
- هیچ Git commit، push یا upload انجام نده.
- فقط BANK را توسعه بده.

### خروجی نهایی

1. فهرست دقیق فایل‌های تغییرکرده.
2. شرح تصمیم‌های فیزیکی و دلیل انتخاب‌ها.
3. وضعیت جداگانهٔ Taskهای 013، 016 و 033.
4. Migration lineage و پیش‌شرط‌های اجرای آینده.
5. فرمان‌های دقیق PowerShell برای تست‌های متمرکز و regression کامل، با `--basetemp`های یکتا.
6. فهرست موانع باقی‌مانده برای اتصال UI.
7. تأیید صریح اینکه هیچ تست یا عملیات دیتابیس اجرا نشده است.

هیچ Taskی را صرفاً به دلیل تکمیل ORM یا تولید تست DONE اعلام نکن. معیار پذیرش هر Task باید کامل باشد.