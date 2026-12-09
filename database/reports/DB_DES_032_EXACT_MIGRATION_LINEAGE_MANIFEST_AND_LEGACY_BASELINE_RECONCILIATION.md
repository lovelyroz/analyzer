# DB-DES-032 — قرارداد دقیق Manifest تاریخچهٔ Migration و تفکیک Legacy Baseline

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: MigrationRunner، manifest تاریخچه، انتخاب lineage و سازگاری نصب‌های قدیمی  
مراجع: DB-DES-024 تا DB-DES-031؛ سورس فعلی `src/migrations/runner.py`

## 1. هدف

DB-DES-031 قرارداد کلی validator را تعریف کرد، اما پیش از Milestone C باید مشخص باشد validator دقیقاً چه تاریخچه‌هایی را معتبر می‌شناسد. این سند نام و شمارهٔ Migrationهای قابل اثبات از سورس را تثبیت می‌کند و یک ابهام مهم را جدا می‌سازد: مسیر فعلی `legacy_baseline` با clean baseline یک lineage یکسان نیست.

این سند فقط تحلیل سورس و قرارداد طراحی است. هیچ کد، Migration، تست، ORM، دیتابیس یا داده‌ای تغییر نکرده و هیچ فرمان یا تستی اجرا نشده است.

## 2. شواهد مستقیم از Runner

نسخهٔ بررسی‌شدهٔ `src/migrations/runner.py` همان blob ثبت‌شده در DB-DES-030/031 است: `d131ab913d2e88dfed4eae95479ed54715d0c9d2`.

Runner فعلی:
- `current_version()` از `MAX(version)` استفاده می‌کند.
- lineage را با نام Migration شمارهٔ 9 انتخاب می‌کند.
- برای نسخه‌های 10 به بعد فقط ردیف‌های موجود را با نام مورد انتظار مقایسه می‌کند؛ وجود تمام نسخه‌های میانی، ترتیب کامل، نام‌های نسخه‌های 1 تا 9 و prefix معتبر را اثبات نمی‌کند.
- در دیتابیس غیرخالی فاقد جدول history، یک ردیف `(1, legacy_baseline)` درج می‌کند.
- برای clean install، Migration شمارهٔ 1 با نام `baseline_schema` اجرا می‌شود.
- درج history هر Migration پس از اجرای آن و در transaction جداگانه انجام می‌شود.

## 3. Manifestهای قابل اثبات

### 3.1 Clean install lineage

| نسخه | نام دقیق ثبت‌شده |
|---:|---|
| 1 | `baseline_schema` |
| 2 | `mapping_and_derived_schema` |
| 3 | `normalized_fact_multi_source_provenance` |
| 4 | `one_current_report_version` |
| 5 | `market_daily_jalali_components` |
| 6 | `fx_rates_jalali_components` |
| 7 | `forecast_version_repository` |
| 8 | `remove_forecast_output_persistence` |
| 9 | `canonical_jalali_excel_writer` |
| 10 | `market_fx_approval_scope_schema` |
| 11 | `canonical_share_history` |
| 12 | `valid_jalali_and_derived_input_guards` |
| 13 | `company_report_template_catalog` |
| 14 | `template_catalog_guard_hardening` |
| 15 | `template_catalog_mutation_hardening` |
| 16 | `canonical_value_conversion_policy` |
| 17 | `shared_bank_template_scope` |

Continuation بعدی این lineage، در صورت تصویب طراحی مهاجرت آینده، شمارهٔ فیزیکی 18 خواهد بود.

### 3.2 Legacy-v9 recovery lineage

نام‌های ثبت‌شده برای continuation از نسخهٔ 10:

| نسخه | نام دقیق ثبت‌شده |
|---:|---|
| 10 | `canonical_jalali_excel_writer_after_legacy_v9` |
| 11 | `market_fx_approval_scope_schema_after_legacy_v9` |
| 12 | `canonical_share_history_after_legacy_v9` |
| 13 | `valid_jalali_and_derived_input_guards_after_legacy_v9` |
| 14 | `company_report_template_catalog_after_legacy_v9` |
| 15 | `template_catalog_guard_hardening_after_legacy_v9` |
| 16 | `template_catalog_mutation_hardening_after_legacy_v9` |
| 17 | `canonical_value_conversion_policy_after_legacy_v9` |
| 18 | `shared_bank_template_scope_after_legacy_v9` |

نشانگر انتخاب این مسیر در سورس فعلی، نام v9 برابر `codal_excel_source_metadata` است. ادامهٔ فیزیکی بعدی آن v19 خواهد بود.

**محدودیت شواهد:** سورس فعلی نام دقیق نسخه‌های 1 تا 8 این تاریخچهٔ تاریخی را در این تابع تعریف نمی‌کند. بنابراین این سند برای آن نسخه‌ها نامی جعل یا از clean lineage کپی نمی‌کند. این prefix تا زمان بازیابی مستند تاریخچهٔ واقعی، یک بخش تاریخیِ opaque است که فقط با شواهد منبع معتبر قابل پذیرش خواهد بود.

### 3.3 Adopted legacy baseline — مسیر جداگانه

اگر جدول‌های برنامه از قبل وجود داشته باشند ولی `schema_migrations` خالی یا غایب باشد، Runner فعلی می‌تواند `(1, legacy_baseline)` درج کند و سپس Migrationهای بعدی clean list را از v2 ادامه دهد.

این مسیر نباید با clean install یکی گرفته شود:
- v1 برابر `legacy_baseline` است، نه `baseline_schema`.
- Migration 1 در این مسیر اجرا نشده؛ Runner فقط وجود schema قبلی را تشخیص داده و آن را adopt کرده است.
- پذیرش این مسیر بدون اثبات ساختار schema موجود، خطر ثبت history نادرست را دارد.
- اگر این مسیر حفظ شود، باید lineage مستقل با preflight schema fingerprint/structural contract و معیارهای قابل اثبات داشته باشد؛ در غیر این صورت باید fail-closed شود و adoption دستی/مستند جداگانه لازم باشد.

## 4. ماتریس تصمیم lineage برای Validator آینده

| شناسهٔ مسیر | شرط شناسایی | prefix قابل‌پذیرش | ادامهٔ فیزیکی | وضعیت طراحی |
|---|---|---|---:|---|
| CLEAN | تاریخچه از v1 با `baseline_schema` و نام‌های دقیق جدول 3.1 | تمام زوج‌های version/name از 1 تا N، بدون gap | 18 | قابل manifest |
| LEGACY_V9 | v9 دقیقاً `codal_excel_source_metadata` به‌علاوهٔ شواهد معتبر prefix تاریخی v1–v8 | v1–v8 فقط با manifest تاریخی بازیابی‌شده؛ v10+ دقیقاً مطابق جدول 3.2 | 19 | prefix تاریخی هنوز نیازمند evidence |
| ADOPTED_BASELINE | v1 دقیقاً `legacy_baseline` و schema موجود پیش از adoption | فقط با preflight مستقل و نسخه‌بندی‌شده؛ نه با فرض clean | باید جداگانه تعیین شود | باز؛ fail-closed تا تعریف |
| UNKNOWN / MIXED | هر نام/نسخه/ترتیب یا ترکیب خارج از manifest | هیچ | ندارد | رد قطعی |

نکته: جدول 3.2 نام‌های v10–v18 را مشخص می‌کند، اما به‌تنهایی اثبات‌کنندهٔ اعتبار v1–v8 نیست. صرف مشاهدهٔ نام v9 نباید برای پذیرش تمام prefix قبلی کافی تلقی شود.

## 5. قرارداد دقیق مقایسهٔ History

Validator آینده باید تمام ردیف‌ها را با `ORDER BY version` بخواند و موارد زیر را کنترل کند:

1. version عدد صحیح مثبت و یکتا باشد؛ کلید اصلی فعلی uniqueness را پشتیبانی می‌کند، ولی validator باید دادهٔ واقعی را نیز کنترل کند.
2. هیچ نسخهٔ مفقود یا gap در prefix پذیرفته‌شده وجود نداشته باشد.
3. برای هر نسخهٔ شناخته‌شده، نام دقیق مطابق manifest همان lineage باشد.
4. هیچ نسخهٔ اضافه، آینده، خارج از ترتیب یا متعلق به lineage دیگر وجود نداشته باشد.
5. هیچ lineage بر اساس `MAX(version)` به‌تنهایی انتخاب نشود.
6. انتخاب lineage باید قبل از هر DDL/DML و بدون تغییر history انجام شود.
7. prefix تاریخی opaque فقط در صورت وجود manifest بازیابی‌شده و تأییدشده پذیرفته شود؛ در غیر این صورت hard stop.
8. `legacy_baseline` نباید با تغییر نام یا normalize کردن رشته به `baseline_schema` تبدیل شود.
9. history ثبت‌شده نباید به‌صورت خودکار patch، حذف یا بازشماری شود.

## 6. پیامد برای DB-DES-031 و Milestone C

پیش از پیاده‌سازی validator:
- manifest clean v1–v17 می‌تواند به‌صورت صریح و کامل تعریف شود.
- manifest legacy-v9 برای v10–v18 روشن است، ولی prefix v1–v8 باید از تاریخچهٔ مستند قبلی یا fixture واقعیِ معتبر بازیابی شود.
- مسیر `legacy_baseline` باید تصمیم صریح داشته باشد: lineage مستقل با preflight قابل اثبات، یا رد و نیاز به recovery کنترل‌شده.
- fixtureهای F02/F03/F04/F05/F06/F07/F08 در DB-DES-031 باید برای هر lineage به‌صورت prefix واقعی و کامل ساخته شوند؛ ساختن fixture legacy با جعل نام‌های نسخه‌های 1–8 ممنوع است.
- F20 (idempotency) باید برای هر lineage معتبر جداگانه آزموده شود.
- اگر شواهد کافی برای prefix تاریخی وجود نداشته باشد، رفتار صحیح validator «رد» است، نه حدس.

## 7. تصمیم‌های باز، بدون فرض پنهان

1. آیا مسیر `legacy_baseline` باید در نسخهٔ آینده پشتیبانی شود یا به recovery دستی و مستند منتقل گردد؟
2. منبع معتبر نام‌های v1–v8 در legacy-v9 چیست؟ نسخهٔ قدیمی Runner، فایل تاریخچهٔ migration، fixture نگهداری‌شده یا artifact release؟
3. آیا نصب‌های موجود با history ناقص/غایب باید فقط با ابزار recovery جداگانه پذیرفته شوند؟
4. برای adoption یک schema بدون history، کدام fingerprint ساختاری و کدام نسخهٔ مدل باید مبنای پذیرش باشد؟

این موارد صرفاً تصمیم‌های طراحی/بازیابی هستند و از سورس فعلی قابل استنتاج قطعی نیستند. تا پاسخ مستند، validator باید fail-closed باشد.

## 8. مرزبندی و نتیجه

- DB-DES-032 صرفاً سند طراحی و reconciliation سورس است.
- هیچ فایل کد، Migration، ORM، Trigger، تست، schema، داده یا دیتابیس عملیاتی تغییر نکرد.
- هیچ تست، اسکریپت یا فرمانی اجرا نشد.
- هیچ history واقعی یا عملیاتی خوانده یا تغییر داده نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ این سند معیار Workbook acceptance را نمی‌بندد.
- Milestone C هنوز مجوز پیاده‌سازی ندارد؛ گام بعدی پس از این سند، بازیابی شواهد تاریخی legacy v1–v8 و تعیین تکلیف `legacy_baseline` است، نه نوشتن validator بر پایهٔ حدس.

## 9. تأیید GitHub

- Commit نهایی سند پس از تکمیل metadata: `e3997a9040d72b12d77e3d12354a11126147da46`.
- SHA محتوای نهایی تأییدشده: `3b766b2c6e5b5064bddce9128e48f5dc670ef0b3`.
