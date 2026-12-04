

**انجامشده در این اجرا**
- پیمایش کامل `src/migrations/runner.py` و ثبت دقیق رفتار مایگریشنهای ۹ تا ۱۳ (پریفلایت کاتالوگ، ایندکسهای یونیک جزئی `uq_derived_input_*`، بازسازی `trg_template_version_immutable`، الزام ۶ جدول کاتالوگ با کد `TEMPLATE_CATALOG_SCHEMA_INCOMPLETE`، `BEGIN IMMEDIATE`).
- خواندن قراردادهای `DB_DES_005` (بخش ۱۳: نقض اتمیک در `ingest_ohlc_csv` — کامیت COMPLETED با `failed>0` و بازنویسی last-write-wins بدون متادیتای نسخه) و `DB_MIG_001` / `DB_MIG_003` (خطوط نسب تاریخی v9 در برابر v10–13، هش دیتابیس بازیابیشده، ۱۹ جدول / ۵۰۵ فکت خام).
- بررسی محیط تست: نصب pytest انجام شد اما collection با `ModuleNotFoundError: No module named 'src.core'` شکست میخورد؛ یعنی استخراج فعلی ناقص است و **اجرای تست در این محیط ممکن نیست** — این محدودیت محیطی است، نه شکست کد.



**انجامشده — بازبینی کامل منبع**
- خط لوله BANK خوانده و تطبیق داده شد: `canonical_admission.py` (۶۱۰ خط) ↔ `canonical_writer.py` (۸۱۳ خط) ↔ `excel/adapter.py` ↔ `template_repository.py` / `template_catalog.py`.
- نقاط تطبیق کلیدی تأیید شد: مالکیت تراکنش (`REPORT_VERSION`/`WRITER`)، `resolve_plan_approvals` قبل از نوشتن، بازپخش (replay) از طریق `_matches_existing_facts`، قواعد `ZERO_FALLBACK` در مقابل صفر واقعی، شاخهٔ `OTHER_*` و `OTHER_APPROVAL_MISSING`، یکسانبودن کدهای خطا در admission و writer، و اینکه فقط نسخهٔ `APPROVED` قالب بارگذاری میشود.
- ناهمگونیهای مشخص شناسایی شد: تکرار لیست مجاز نوع گزارش در سه جا (`CONTROLLED_REPORT_TYPES`، `REPORT_TYPES`، تریگر SQL در `runner.py:447`) و نبود همترازی کامل بین اعتبارسنجیهای admission و `_validate_plan_envelope`.


هنوز تمام نشده. تا اینجا فقط **بازبینی کامل منبع** انجام شده و هیچ تغییری در کد یا خروجیها اعمال نشده است.

**انجامشده (فقط بررسی)**
- خواندن `index.md`، `WORKFLOW_RULES.md`، کل `PROMPT.md` (Taskهای 011–019 و مشخصات گزارش).
- بازبینی خطبهخط: `runner.py` (مایگریشن ۱–۱۳، preflight، ایندکسهای یکتای جزئی، تریگرهای `trg_canonical_report_type_insert/update` و `trg_template_identity_immutable`)، `canonical_writer.py`، `canonical_admission.py`، `excel/adapter.py`، `excel/dto.py`، `canonical_input.py`، `template_catalog.py`، `template_lifecycle.py`، `template_repository.py` و تستهای مرتبط.
- مدارک: `DB_MIG_001`، `DB_MIG_003`، `DB_DES_005`–`DB_DES_008`، Master Working Packet.

**یافتههای کلیدی (برای گزارش A–F)**
- لیست سفید نوع گزارش **سهبار تکرار** شده: `CONTROLLED_REPORT_TYPES` (template_catalog.py:56)، `REPORT_TYPES` (template_repository.py:25) و تریگر SQL در runner.py:447 — بهعلاوه چک هاردکد `report_type_id != "PERIODIC_FINANCIAL"` در canonical_writer.py:583.
- اعتبارسنجیهای `canonical_admission` با `_validate_plan_envelope` در writer کاملاً همراستا نیست (شکاف پوشش).
- مسیر resolve قالب fail-closed است و فقط نسخه `APPROVED` تعریف بار میشود؛ اما تطابق شرکت/نوع گزارش در چند لایه جدا اعمال میشود.
- اجرای تستها در این استخراج ممکن نیست (`No module named 'src.core'` — استخراج ناقص است، نه خطای کد).



**آنچه تا الان قطعی است (یافته‌های قابل استناد):**

- **خطیّت مایگریشن ۱–۱۳** در `src/migrations/runner.py` خوانده و تأیید شد: m9–m13 شامل preflight (`TEMPLATE_CATALOG_PREFLIGHT_UNSUPPORTED_REPORT_TYPE`)، درج `MONTHLY_ACTIVITY`/`PERIODIC_FINANCIAL`، FK `template_version_id`، تریگرهای `trg_canonical_report_type_insert/update` و `trg_template_identity_immutable`؛ همه SQLite-only با `BEGIN IMMEDIATE`.
- **سه‌گانه‌شدن whitelist نوع گزارش** تأیید شد (ناسازگاری واقعی):
  - `template_catalog.py:56` → `CONTROLLED_REPORT_TYPES`
  - `template_repository.py:25` → `REPORT_TYPES`
  - `runner.py:426/433/447` → تریگر SQL
  - به‌علاوه چک hard-coded `report_type_id != "PERIODIC_FINANCIAL"` در `canonical_writer.py:583`.
- **مرزهای تراکنش**: `canonical_admission.py` کاملاً خالص (بدون SQLAlchemy)، `atomicity_unit="REPORT_VERSION"`، `transaction_owner="WRITER"`؛ `template_repository` هرگز commit نمی‌کند؛ `ingest_excel_source` رکورد STARTED را جدا commit می‌کند.
- **fail-closed بودن مسیر قالب**: فقط نسخه `APPROVED` بارگذاری می‌شود؛ در غیر این صورت `TEMPLATE_VERSION_ID_REQUIRED` / `TEMPLATE_NOT_FOUND`؛ بدون fallback یا تطبیق فازی.
- **پوشش تست**: هیچ تستی برای whitelist نوع گزارش یا کدهای `AdmissionCode` وجود ندارد (grep بی‌نتیجه) — شکاف پوشش مستند شد.
- **محدودیت محیط**: `src/core/` در استخراج موجود نیست، پس `pytest` با `ModuleNotFoundError: No module named 'src.core'` در collection شکست می‌خورد. این نقص کد نیست؛ اجرای تست در این استخراج ممکن نیست و به همین دلیل هیچ ادعای «تست پاس شد» مطرح نمی‌شود.


کارهای سطح‌سورس این دور انجام شد؛ گزارش نهایی و بستهٔ تحویل باقی مانده است.

**تغییرات اعمال‌شده (۶ فایل + ۱ فایل تست جدید)**
- `src/ingestion/excel/report_types.py` (جدید): منبع یگانهٔ `MONTHLY_ACTIVITY` / `PERIODIC_FINANCIAL` + `CONTROLLED_REPORT_TYPES` + `is_controlled_report_type()` (تطابق دقیق، حساس به حروف، فقط `str`).
- `src/ingestion/excel/template_catalog.py`: ایمپورت از `report_types` و افزودن `__all__`.
- `src/ingestion/excel/template_repository.py`: `REPORT_TYPES = CONTROLLED_REPORT_TYPES` (حذف مجموعهٔ تکراری).
- `src/ingestion/canonical_writer.py`: گارد fail-closed با کد `REPORT_TYPE_UNSUPPORTED` در حلقهٔ fact.
- `src/ingestion/canonical_admission.py`: `AdmissionCode.REPORT_TYPE_UNSUPPORTED` + رد fact غیرمجاز در `_prepare_fact` (بدون نشت به plan).
- `src/tests/test_report_type_contract.py` (جدید): ۱۱ تست خالص/بدون DB در سه بخش — یگانگی شیء whitelist بین سه لایه، پذیرش/رد admission (از جمله batch مختلط)، و رد/پذیرش پاکت writer.

**وضعیت وظایف (بر پایهٔ شواهد سطح سورس)**
| Task | وضعیت |
|---|---|
| 011 — DB-MIG-001 | PARTIAL |
| 012 — DB-MIG-002 | PARTIAL (خط‌مشی‌ها تطبیق داده شد؛ بازبینی مخرب/تراکنش نیازمند تأیید مالک) |
| 013 — DB-MIG-003 | PARTIAL (پذیرش فیزیکی فقط با مالک) |
| 014 — DB-ING-001 | DONE در سطح سورس (Decimal/ROUND_HALF_UP/int64/fail-closed تأیید شد؛ تست اجرا نشد) |
| 015 — DB-ING-002 | DONE در سطح سورس (پarity قواعد admission↔writer برقرار شد) |
| 016 — DB-ING-003 | PARTIAL (Parsian همچنان `CANDIDATE_ONLY_NOT_APPROVED`) |
| 017/018/019 — DB-TEST-001/002/003 | PARTIAL (تعریف پوشش و شکاف‌ها ثبت شد؛ هیچ تستی اجرا نشد) |

هیچ تستی اجرا نشد، هیچ DB یا migration اجرا/تغییر نشد، و هیچ فایل شماره‌دار migration تغییر نکرد.

