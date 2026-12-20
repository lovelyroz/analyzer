# DB-DES-040 — Recovery Lineage Registry V1

تاریخ: 2026-12-10  
وضعیت: DESIGN REGISTRY — EVIDENCE-GATED; NOT APPROVED FOR AUTOMATIC RECOVERY  
دامنه: شناسه‌ها و شواهد lineage برای Recovery Manifest V1  
مراجع اصلی: DB-DES-032، DB-DES-033، DB-DES-034، DB-DES-035، DB-DES-039

## 1. هدف و مرز اعتبار

این سند Registry طراحی برای مقادیر مجاز `target_lineage` در DB-DES-039 است. وجود یک entry در این سند به‌تنهایی به معنی وجود Manifest امضاشده، snapshot معتبر، تطبیق schema، تأیید مالک یا مجوز Recovery نیست.

Registry سه مفهوم را جدا نگه می‌دارد:

1. **Lineage identity:** نام‌گذاری پایدار یک مسیر تاریخی مشخص.
2. **Evidence completeness:** میزان اثبات‌پذیری زوج‌های version/name و منشأ آن‌ها.
3. **Operational eligibility:** اجازهٔ ورود به matching یا recovery؛ فقط پس از تمام کنترل‌های DB-DES-034 و DB-DES-039.

هیچ lineage بر اساس `MAX(version)`، شباهت schema، نام جدول، یک marker منفرد یا محتوای snapshot ناشناخته انتخاب نمی‌شود.

## 2. Registry envelope

هر entry رجیستری در انتشارهای بعدی باید این فیلدها را داشته باشد:

| Field | Type | Rule |
|---|---|---|
| `lineage_id` | string | یکتا، immutable، case-sensitive |
| `registry_version` | string | نسخهٔ مستقل Registry |
| `lineage_kind` | enum | `CLEAN`, `LEGACY_CONTINUATION`, `CONTROLLED_RECOVERY` |
| `evidence_status` | enum | `COMPLETE`, `PARTIAL`, `UNPROVEN`, `RETIRED` |
| `matching_eligibility` | enum | `ELIGIBLE_AFTER_APPROVAL`, `BLOCKED`, `NOT_A_LINEAGE` |
| `history_entries[]` | ordered array | زوج دقیق version/name؛ ترتیب معنایی و اجباری |
| `required_evidence[]` | ordered array | نوع و الزامات provenance هر evidence |
| `source_references[]` | ordered array | سند/commit/blob دقیق |
| `continuation_version` | integer/null | فقط شمارهٔ بعدی که از نظر lineage مستند است |
| `limitations[]` | ordered array | ابهام‌ها و ممنوعیت‌های پذیرش |
| `supersedes` | string/null | نسخه یا entry قبلی؛ بدون حذف سابقه |

این جدول قرارداد مفهومی Registry است؛ هنوز JSON Schema اجرایی یا فایل دادهٔ قابل مصرف در runtime نیست.

## 3. Registered lineage entries

### 3.1 CLEAN_V1

| Property | Value |
|---|---|
| `lineage_id` | `CLEAN_V1` |
| `lineage_kind` | `CLEAN` |
| `evidence_status` | `COMPLETE` در محدودهٔ manifest سورس ثبت‌شده در DB-DES-032 |
| `matching_eligibility` | `ELIGIBLE_AFTER_APPROVAL`؛ نه approval خودکار |
| `known_history` | نسخه‌های 1 تا 17 مطابق جدول زیر |
| `next_continuation_version` | 18، فقط به‌عنوان شمارهٔ بعدی برنامه‌ریزی‌شده؛ نه migration موجود/تأییدشده |

| Version | Exact migration name |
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

**Evidence basis:**
- DB-DES-032 §3.1، فهرست کامل زوج‌های 1–17 را به‌عنوان clean install lineage ثبت می‌کند.
- DB-DES-032 ثبت کرده که نسخهٔ Runner بررسی‌شده blob برابر `d131ab913d2e88dfed4eae95479ed54715d0c9d2` بوده است.
- DB-DES-033 §2.1 تاریخچهٔ Git مسیر Runner را بررسی و توسعهٔ clean list را از v1/v2 به v5 و سپس v7/v8/v9 مستند می‌کند.
- DB-DES-032 و DB-DES-033 اسناد طراحی/تحلیل‌اند؛ برای یک Recovery واقعی، evidence مستقل منبع و snapshot و تطبیق دقیق object inventory همچنان الزامی است.

**Acceptance rule:** فقط prefix کامل و مرتب version/name از 1 تا N، بدون gap، duplicate، نام متفاوت یا entry اضافه، می‌تواند با Manifest این lineage مقایسه شود. تطبیق history به‌تنهایی برای `EXACT_MATCH` کافی نیست؛ schema inventory و سایر کنترل‌ها نیز لازم‌اند.

### 3.2 LEGACY_V9_V1

| Property | Value |
|---|---|
| `lineage_id` | `LEGACY_V9_V1` |
| `lineage_kind` | `LEGACY_CONTINUATION` |
| `evidence_status` | `PARTIAL` |
| `matching_eligibility` | `BLOCKED` تا بازیابی و تأیید evidence واقعی v1–v8 |
| `known_marker` | v9 = `codal_excel_source_metadata` |
| `known_continuation` | نسخه‌های 10 تا 18 در جدول زیر |
| `next_continuation_version` | 19، فقط شمارهٔ بعدی برنامه‌ریزی‌شده پس از v18 |

| Version | Exact migration name |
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

**Known but insufficient evidence:**
- DB-DES-032 §3.2 نام marker نسخهٔ 9 و continuation نسخه‌های 10–18 را مستند می‌کند.
- DB-DES-033 §2.2 commit `3c76860cd8d27a87c4441ddcec70b23c4629793b` را به‌عنوان commit اضافه‌کنندهٔ تابع `_legacy_v9_recovery_migration_list` معرفی می‌کند.
- این evidence، زوج‌های version/name نسخه‌های 1–8 را اثبات نمی‌کند.

**Required evidence to change status to COMPLETE:**
حداقل یک منبع تاریخی واقعی از انواع زیر، با locator دقیق، SHA-256، provenance و chain-of-custody:
1. نسخهٔ قدیمی Runner که نام‌های واقعی v1–v8 را ثبت کرده باشد؛ یا
2. فایل/snapshot واقعی history از پایگاه متعلق به همین lineage، با provenance قابل ردیابی؛ یا
3. release artifact/backup معتبر حاوی migration source و ترتیب اجرای تاریخی؛ یا
4. fixture تاریخی مخزن که منشأ آن یک اجرای واقعی و قابل ردیابی باشد.

منبع بازیابی‌شده باید با سایر evidenceها و ساختار schema مورد انتظار cross-check شود. صرف نام v9، continuation v10–v18، سند معماری، fixture تازه‌ساخته یا schema similarity کافی نیست.

**Fail-closed rule:** تا تکمیل evidence، هیچ Manifest مثبت و هیچ positive fixture برای این lineage صادر نمی‌شود. prefix clean v1–v8 هرگز به این lineage کپی نمی‌شود.

### 3.3 ADOPTED_BASELINE — not a registered upgrade lineage

| Property | Value |
|---|---|
| observed marker | v1 = `legacy_baseline` |
| `lineage_kind` | `CONTROLLED_RECOVERY` candidate only |
| `evidence_status` | `UNPROVEN` |
| `matching_eligibility` | `NOT_A_LINEAGE` for automatic migration upgrade |
| automatic continuation | ممنوع |

این وضعیت رفتار قدیمی Runner را توصیف می‌کند: schema برنامه وجود داشته ولی history غایب/خالی بوده و Runner می‌توانسته `(1, legacy_baseline)` درج کند. این رفتار، clean migration v1 را اجرا نکرده و منشأ یا completeness schema قبلی را اثبات نمی‌کند.

سیاست Registry:
- `ADOPTED_BASELINE` یک مقدار مجاز برای target_lineage در Manifest قابل upgrade نیست.
- وجود marker آن باید به classification و مسیر Recovery کنترل‌شده منتهی شود؛ نه به پذیرش خودکار lineage.
- اگر recovery مستقل با evidence و approval معتبر انجام شود، شناسهٔ جدید `CONTROLLED_RECOVERY_<stable-id>` ایجاد می‌شود. شناسه باید یکتا، immutable و به Recovery artifact/provenance bind باشد.
- controlled recovery هرگز به `CLEAN_V1` یا `LEGACY_V9_V1` rename نمی‌شود.
- DB-DES-033 §4 تصمیم طراحی Runner آینده را fail-closed می‌داند؛ این سند هیچ تغییر کدی را مجاز نمی‌کند.

### 3.4 UNKNOWN_OR_MIXED

هر history که:
- با هیچ entry کامل و مجاز Registry منطبق نباشد؛
- gap، duplicate، نام اشتباه، نسخهٔ اضافه یا ترتیب ناسازگار داشته باشد؛
- از چند lineage ترکیب شده باشد؛
- history آن absent/partial/malformed باشد؛
- یا evidence لازم برای تشخیص lineage را نداشته باشد؛

به `UNKNOWN_SCHEMA` یا `HISTORY_PARTIAL_OR_MALFORMED` طبقه‌بندی می‌شود. این مقدار یک target lineage نیست و هیچ Manifest مثبت برای آن ساخته نمی‌شود. نتیجه fail-closed است.

## 4. Matching contract

1. History query باید همهٔ ردیف‌ها را با `ORDER BY version` بخواند؛ raw observation نیز طبق DB-DES-039 حفظ می‌شود.
2. نسخه باید integer مثبت و unique باشد؛ تمام prefix از 1 تا N بدون gap لازم است.
3. هر زوج version/name باید exact match باشد؛ trim، case-fold، rename یا alias ممنوع است.
4. lineage قبل از هر DDL/DML انتخاب می‌شود؛ انتخاب بر اساس MAX(version) ممنوع است.
5. هیچ history row به‌صورت خودکار درج، حذف، اصلاح، بازشماری یا deduplicate نمی‌شود.
6. یک history match فقط یکی از ورودی‌های Preflight است؛ تطبیق schema inventory، integrity، snapshot stability، limitations و data invariants پشتیبانی‌شده جداگانه لازم‌اند.
7. نبود evidence به‌معنی عدم وجود تاریخی آن نیست؛ اما تا ارائهٔ evidence، وضعیت اثبات‌نشده باقی می‌ماند.

## 5. Registry evidence references

| Reference | Identity | Supported claim | Limitation |
|---|---|---|---|
| DB-DES-032 | commit ایجاد سند: `dd2db2c75fddde70b1bb60afdc68b462ec0a368e`; blob هنگام بازبینی: `9c51ee7581a3338f2e258cb5c894e50379894317` | exact clean 1–17; legacy marker/continuation 10–18; adopted baseline distinction | سند طراحی، نه artifact اجرایی یا snapshot واقعی |
| DB-DES-033 | blob هنگام بازبینی: `a27304dc15b9160058461b91e9ffacfa5b907e6d` | Git archaeology؛ recovery v9 marker؛ عدم یافتن prefix legacy v1–v8 در شواهد بررسی‌شده | عدم یافتن در شواهد بررسی‌شده، اثبات عدم وجود در clone/release/backup خارجی نیست |
| Runner source snapshot | blob: `d131ab913d2e88dfed4eae95479ed54715d0c9d2` | source snapshot مورد استناد DB-DES-032 | فقط همان snapshot؛ برای current runtime verification کافی نیست |
| Legacy recovery branch introduction | commit: `3c76860cd8d27a87c4441ddcec70b23c4629793b` | introduction of v9 recovery marker and continuation function per DB-DES-033 | v1–v8 را اثبات نمی‌کند |

## 6. Open evidence gates

| Gate | Status | Closure condition |
|---|---|---|
| G1-CLEAN | DESIGN-COMPLETE; runtime evidence pending | مستقل‌سازی source evidence و تأیید Manifest دقیق/نسخه‌دار برای matching واقعی |
| G1-LEGACY-PREFIX | SOURCE-VERIFIED / CLOSED (Addendum 9) | commit تاریخی `5c0608e5e06dd6934c4fdb2196160ccfc39faa87` و Runner واقعی؛ merge-base با recovery commit تأیید شده است |
| G1-ADOPTED | DESIGN-DECIDED; implementation not authorized | هر تغییر Runner آینده نیازمند Task و مجوز مستقل؛ Recovery موردی نیز evidence/approval خودش را می‌خواهد |
| G1-CONTROLLED-RECOVERY | PER-RECOVERY | stable ID و provenance پس از Recovery مشخص و تأییدشده |

G1-LEGACY-PREFIX با Addendum 9 بسته شده است؛ اما G1 کلی همچنان به سایر شواهد مستقل Preflight و approval/evidence عملیاتی نیاز دارد و به‌طور کامل بسته نیست.

## 7. ممنوعیت‌ها و عدم مجوز

- این Registry هیچ CLEAN یا LEGACY_V9 Manifest عملیاتی را تصویب نمی‌کند.
- هیچ legacy prefix مفقودی بازسازی یا حدس زده نمی‌شود.
- هیچ source code، MigrationRunner، migration، ORM، schema، test، fixture اجرایی یا database تغییر نمی‌کند.
- هیچ test، script، command یا application اجرا نمی‌شود.
- Milestone A فقط structural validation را انجام می‌دهد و نمی‌تواند lineage یا هویت مورد اعتماد را authenticate کند.
- DB-DES-034 همچنان مرجع policy و Recovery workflow است؛ DB-DES-035 envelope serialization را تعریف می‌کند؛ DB-DES-039 nested schema و decision gates را تکمیل می‌کند.

## 8. Approval history

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0-draft | 2026-12-10 | Initial evidence-gated lineage registry | Not approved |



## 9. Addendum — وضعیت جدید G1-LEGACY-PREFIX (2026-12-21)

**Status: SOURCE-VERIFIED / PREFIX EVIDENCE CLOSED.**

Artifact دقیق: commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`، فایل `src/migrations/runner.py`، blob `ac30993810182898b0333ab9eb744bc43b520149`. این Runner هشت زوج version/name واقعی را تعریف می‌کند و commit مذکور merge-base دقیق commit recovery `3c76860cd8d27a87c4441ddcec70b23c4629793b` است (996 commit ahead). ماژول frozen schema در parent recovery نیز همین commit را به‌عنوان `HISTORICAL_COMMIT` pin کرده است.

هر هشت زوج v1–v8 با ledger ارائه‌شده از دیتابیس عملیاتی و backup تطبیق دقیق دارند. بنابراین شرط source artifact برای prefix برآورده شده است؛ prefix CLEAN به‌صورت حدسی کپی نشده، بلکه از منبع تاریخی lineage بازیابی شده است.

**مرز:** این closure فقط G1-LEGACY-PREFIX را می‌بندد. آن را با G1 کلی، Phase B، schema/data preflight، snapshot qualification یا authorization نهایی یکی نگیرید. هیچ manifest اجرایی یا مجوز migration صادر نشده است. G1-CLEAN، G1-ADOPTED و G1-CONTROLLED-RECOVERY طبق وضعیت‌های مستقل خود باقی می‌مانند.
