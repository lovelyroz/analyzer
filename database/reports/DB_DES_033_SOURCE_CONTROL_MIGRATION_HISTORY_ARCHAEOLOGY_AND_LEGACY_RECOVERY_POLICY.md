# DB-DES-033 — Source-Control Archaeology و تصمیم پشتیبانی از Legacy-v9 و Adopted Baseline

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: بازیابی شواهد Git برای تاریخچهٔ Migration، تعیین حد اعتبار manifest و سیاست recovery  
مراجع: DB-DES-024 تا DB-DES-032؛ تاریخچهٔ Git فایل `src/migrations/runner.py`

## 1. هدف و نتیجهٔ اصلی

DB-DES-032 دو مانع را باز گذاشت: نام‌های v1–v8 در lineage تاریخی‌ای که v9 آن `codal_excel_source_metadata` بوده، و سیاست مسیر `legacy_baseline`.

این سند تاریخچهٔ قابل‌دسترسی Git را بررسی می‌کند و مرز شواهد را مشخص می‌سازد. نتیجهٔ مهم این است که در تاریخچهٔ قابل بازیابی فایل فعلی، مدرک کافی برای بازسازی نام‌های v1–v8 مربوط به legacy-v9 پیدا نشد. نام‌های clean lineage نباید به‌عنوان جانشین آن‌ها استفاده شوند.

تصمیم طراحی برای مسیر adopted baseline نیز تثبیت می‌شود: **adoption خودکار schema فاقد history در مسیر upgrade آینده پشتیبانی نشود**. چنین پایگاهی باید از مسیر recovery کنترل‌شده، مستقل و صریح عبور کند؛ نه اینکه Runner آن را با درج یک ردیف `legacy_baseline` به‌طور ضمنی معتبر اعلام کند.

این سند فقط تحلیل تاریخچهٔ Git و تصمیم طراحی است. هیچ کد، Migration، تست، ORM، دیتابیس یا داده‌ای تغییر نکرده و هیچ تست یا فرمانی اجرا نشده است.

## 2. شواهد Git بررسی‌شده

### 2.1 تاریخچهٔ فایل فعلی

Git history برای مسیر `src/migrations/runner.py` تا commitهای قابل‌دسترسی مخزن بررسی شد. قدیمی‌ترین نقطهٔ قابل مشاهدهٔ این مسیر در تاریخچهٔ فعلی به بازهٔ ایجاد Stage 1 Database Architecture در 2026-09-16 می‌رسد.

- Commit ایجاد معماری Stage 1: `e411464f7b2177450b909e507a82c3bdfff3daca`.
- Parent آن: `6cf4d7152efdc8afb477c4174df1c5d208262c01`.
- در tree مربوط به parent، مسیر `src/migrations/runner.py` وجود نداشت.
- در نسخهٔ Runner قابل بازیابی از commit `e411464f7b2177450b909e507a82c3bdfff3daca`، فقط Migrationهای v1 و v2 در فهرست فعلی آن نسخه دیده می‌شوند.
- در commit `07dab699195b008a7e030a695a657b0de6b32b02`، فهرست Runner تا v5 گسترش یافته و همچنان شامل clean names است.
- در commitهای بعدی، مسیر clean به v7، سپس v8 و v9 توسعه یافته است؛ این تاریخچه، مسیر clean فعلی را توضیح می‌دهد، نه prefix تاریخی legacy-v9 را.

### 2.2 شواهد مسیر recovery

Commit `3c76860cd8d27a87c4441ddcec70b23c4629793b` تابع `_legacy_v9_recovery_migration_list` را اضافه می‌کند. Diff آن نشان می‌دهد:

- Runner، نام v9 برابر `codal_excel_source_metadata` را به‌عنوان یکی از دو نام مجاز v9 تشخیص می‌دهد.
- برای این مسیر، continuation مستقل از v10 آغاز می‌شود.
- نام‌های v10 به بعد با suffix مشخص `_after_legacy_v9` ثبت می‌شوند.
- این تغییر، v1–v8 قدیمی را تعریف یا بازسازی نمی‌کند.

در سورس فعلی نیز فقط continuation v10–v18 legacy-v9 تعریف شده است. بنابراین v9 marker و continuation آن قابل اثبات‌اند، اما prefix v1–v8 این lineage از شواهد فعلی به دست نمی‌آید.

### 2.3 محدودیت نتیجهٔ جست‌وجو

جست‌وجوی تاریخچهٔ مسیر فعلی و جست‌وجوی مخزن، منبع قطعی برای نام‌های قدیمی v1–v8 آشکار نکرد. این نتیجه به معنی اثبات عدم وجود آن نام‌ها در تمام cloneها، branchهای حذف‌شده، release artifactها یا backupهای خارج از مخزن نیست. فقط می‌گوید در شواهد Git قابل دسترسی و بررسی‌شده، manifest معتبر آن prefix وجود ندارد.

بنابراین هیچ نامی برای v1–v8 حدس زده نمی‌شود و نام‌های clean v1–v8 به legacy-v9 نسبت داده نمی‌شوند.

## 3. Manifest نهایی قابل‌پذیرش

| Lineage | بخش قابل اثبات | بخش غیرقابل اثبات | سیاست پذیرش |
|---|---|---|---|
| CLEAN | v1–v17 با زوج‌های دقیق version/name در DB-DES-032 | ندارد در محدودهٔ سورس فعلی | پذیرش prefix کامل و مرتب؛ ادامهٔ آینده از v18 |
| LEGACY_V9 | marker دقیق v9 و continuation v10–v18 | نام و هویت v1–v8 | تا بازیابی artifact معتبر، هیچ history دارای این prefix به‌صورت خودکار پذیرفته نشود؛ continuation فقط با preflight و مدرک مستقل prefix |
| ADOPTED_BASELINE | رفتار فعلی Runner که در schema موجود و history غایب، `(1, legacy_baseline)` درج می‌کند | منشأ، نسخه، completeness و سازگاری schema قبلی | حذف از مسیر upgrade خودکار آینده؛ فقط recovery کنترل‌شده |
| UNKNOWN / MIXED | هیچ | هر تاریخچهٔ خارج از manifest | hard stop |

### شرط بازیابی LEGACY_V9

برای فعال‌شدن پذیرش خودکار این lineage، یکی از منابع زیر باید با شناسه و hash دقیق ارائه و با ساختار schema تطبیق داده شود:

1. نسخهٔ قدیمی Runner که واقعاً نام v1–v8 را ثبت کرده باشد؛
2. فایل یا snapshot واقعی `schema_migrations` از پایگاه متعلق به همین lineage، همراه با provenance و زنجیرهٔ نسخه؛
3. release artifact یا backup معتبر که migration source و ترتیب اجرا را نگه داشته باشد؛
4. fixture تاریخی حفظ‌شده در مخزن که از یک اجرای واقعی و قابل ردیابی مشتق شده باشد.

یک فایل تست تازه که نام‌ها را حدس زده باشد، سند معماری، یا تطبیق ظاهری schema برای اثبات نام history کافی نیست.

## 4. تصمیم طراحی برای ADOPTED_BASELINE

مسیر فعلی `legacy_baseline` برای دیتابیسی است که جدول‌های برنامه را دارد ولی history ندارد. صرف وجود جدول‌ها، نام جدول‌ها یا شباهت ظاهری schema، اثبات نمی‌کند تمام Migrationهای لازم اجرا شده‌اند.

**تصمیم:** Runner آینده نباید در مسیر upgrade عادی چنین پایگاهی را خودکار adopt کند یا history مصنوعی بسازد.

رفتار مورد انتظار:
1. اگر schema غیرخالی و history غایب/خالی باشد، Runner پیش از هر DDL/DML متوقف شود.
2. خطا باید روشن کند که پایگاه به recovery کنترل‌شده نیاز دارد و هیچ history به‌طور خودکار درج نشده است.
3. ابزار recovery مستقل باید ابتدا backup و inventory فقط‌خواندنی schema را مطالبه کند.
4. پذیرش recovery باید بر اساس manifest نسخه‌دار و دقیق شامل table/column/index/trigger/FK و postconditionهای ضروری باشد؛ صرف fingerprint متنی یا نام جدول کافی نیست.
5. هر baseline recovery باید شناسهٔ مستقل، provenance، گزارش preflight و تأیید صریح مالک داشته باشد؛ نباید به `baseline_schema` یا clean lineage تبدیل‌نام شود.
6. اگر schema با هیچ manifest بازیابی‌شده منطبق نباشد، recovery نیز fail-closed است؛ اصلاح دستی history یا حدس نسخه مجاز نیست.

این تصمیم، رفتار فعلی را توصیف نمی‌کند و مجوز تغییر آن نیست؛ قرارداد هدف برای Runner آینده است.

## 5. اثر بر History Validator و Fixtureها

- CLEAN fixtureها باید از manifest دقیق v1–v17 ساخته شوند و prefixهای ناقص، gap، نام اشتباه و نسخهٔ اضافه را رد کنند.
- LEGACY_V9 fixture مثبت تا زمان بازیابی artifact معتبر v1–v8 ساخته نشود. fixtureهای منفی می‌توانند نشان دهند prefix ناقص/opaque رد می‌شود.
- ADOPTED_BASELINE fixture باید ثابت کند schema غیرخالی بدون history قبل از هر تغییر متوقف می‌شود؛ fixture مثبت adoption خودکار وجود نداشته باشد.
- History validator نباید از v9 marker به‌تنهایی برای تأیید v1–v8 استفاده کند.
- هیچ fixture مصنوعی نباید به‌عنوان شاهد تاریخچهٔ واقعی نصب قدیمی معرفی شود.
- پس از بازیابی artifact معتبر، manifest legacy-v9 باید جداگانه و با hash منبع ثبت شود؛ سپس می‌توان آزمون positive lineage را طراحی کرد.

## 6. تغییرات لازم در اسناد قبلی

DB-DES-032 همچنان برای manifest clean و continuationهای v10+ معتبر است. این سند فقط دو تصمیم را تکمیل می‌کند:
- Legacy-v9 تا زمان بازیابی prefix واقعی v1–v8، برای upgrade خودکار fail-closed می‌ماند.
- Adopted legacy baseline از مسیر upgrade خودکار آینده خارج و به recovery مستقل منتقل می‌شود.

DB-DES-031 ماتریس fixtureها را همچنان به‌عنوان قرارداد آزمون حفظ می‌کند؛ برای Legacy-v9 باید positive fixture به evidence gate وابسته شود، نه به نام‌های ساختگی.

## 7. وضعیت و مرزبندی

- DB-DES-033 فقط source-control archaeology و تصمیم طراحی است.
- هیچ Runner، Migration، ORM، Trigger، تست، schema، seed، approval، داده یا دیتابیس عملیاتی تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و پیشرفت وزنی Database همچنان 65% است؛ این سند معیار Workbook acceptance را نمی‌بندد.
- Milestone C هنوز مجوز پیاده‌سازی ندارد. گام بعدی می‌تواند تعریف قرارداد دقیق preflight و recovery manifest برای پایگاه‌های فاقد history باشد؛ اما اجرای آن نیازمند مجوز اجرایی مستقل است.

## 8. تأیید GitHub

- Commit ایجاد سند: `dd2db2c75fddde70b1bb60afdc68b462ec0a368e`.


## 9. Addendum — بازیابی منبع تاریخی واقعی برای prefix نسخه‌های ۱ تا ۸ (2026-12-21)

یافتهٔ جدید، نتیجهٔ محدودیت §2.3 و شرط §3 را به‌روزرسانی می‌کند:

- commit منبع تاریخی: `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`.
- فایل واقعی `src/migrations/runner.py` در همان commit، تابع `_migration_list()` و زوج‌های دقیق version/name برای v1 تا v8 را تعریف می‌کند.
- blob فایل Runner در آن commit: `ac30993810182898b0333ab9eb744bc43b520149`.
- نام‌های ثبت‌شده در این Runner دقیقاً عبارت‌اند از: `baseline_schema`, `mapping_and_derived_schema`, `normalized_fact_multi_source_provenance`, `one_current_report_version`, `market_daily_jalali_components`, `fx_rates_jalali_components`, `forecast_version_repository`, `remove_forecast_output_persistence`.
- Git compare بین commit تاریخی و commit معرفی‌کنندهٔ recovery یعنی `3c76860cd8d27a87c4441ddcec70b23c4629793b)، همان commit تاریخی را به‌عنوان merge-base نشان می‌دهد؛ recovery commit با 996 commit جلوتر در همان زنجیره قرار دارد. پس artifact تاریخی، جدّ واقعی مسیر recovery است، نه یک فایل موازی یا حدسی.
- در commit recovery، parent برابر `baaf0f14fb23c12c180e2712d48b6de56fed9a3e` است و tree آن، فایل `src/migrations/historical_v1_v8_schema.py` و گزارش `DB_AUD_019_HISTORICAL_V1_V8_SCHEMA_BASELINE.md` را نیز در بر دارد. ماژول frozen schema، همان commit تاریخی را در `HISTORICAL_COMMIT` pin کرده است.
- ledger عملیاتی و backup که مالک ارائه کرده، هر هشت زوج v1–v8 را دقیقاً با همین Runner تاریخی منطبق می‌کند؛ v9 marker و v10+ continuation نیز جداگانه با recovery lineage منطبق‌اند.

**Disposition:** شکاف شواهد منبع برای نام‌های legacy-v9 v1–v8 بسته شد؛ prefix اکنون SOURCE-VERIFIED است. این نتیجه به‌تنهایی schema inventory، data invariants، snapshot qualification، runtime capabilities یا مجوز اجرای migration را تأیید نمی‌کند. بنابراین فقط evidence gate مربوط به اصالت prefix بسته می‌شود؛ مجوز upgrade یا recovery صادر نمی‌شود.

DB-DES-040 و DB-DES-052 باید بر همین مبنا خوانده شوند. بندهای قدیمی این سند که بازیابی artifact v1–v8 را هنوز شرط آینده می‌دانند، با این Addendum superseded هستند.
