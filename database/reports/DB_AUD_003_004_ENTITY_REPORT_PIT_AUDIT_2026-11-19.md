> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-AUD-003 / DB-AUD-004 — Entity, ReportVersion and PIT implementation audit

**Date:** 2026-11-19  
**Branch:** `master`  
**Scope:** Read-only inspection of current tracked implementation. No ORM, schema, migration, data, code, or test changes. Tests were not run.

## Executive result

- **DB-AUD-003 — PARTIAL:** the current ORM materially exceeds or differs from the approved V1 Company/Industry contract. Industry parent-child support remains in the model; Company contains several fields excluded from the V1 fixed-identity list. The migration runner bootstraps current metadata but has no inspected dedicated Entity reconciliation/catalog-seed migration. Runtime catalog/data state was not accessible.
- **DB-AUD-004 — PARTIAL:** Report and ReportVersion have basic version numbering, publication timestamp, restatement flag, supersession pointer, and a one-current-version-per-report partial unique index. However, Report still owns a mandatory single FinancialPeriod; identity/idempotency is incomplete when CODAL tracking ID is absent; version ingestion makes the latest-ingested version current without comparing publication chronology; and no compliant PIT selector was evidenced in the inspected paths.

## Evidence inspected

1. `src/models/entity.py`
2. `src/models/report.py`
3. `src/migrations/runner.py`
4. `src/ingestion/service.py`
5. `src/ingestion/codal/adapter.py`
6. `src/ingestion/codal/ingestion.py`
7. `database/reports/DB_DES_003_REPORT_PERIOD_CONTRACT.md`
8. Master Packet §3.1, §3.3, §4.1–4.2 and Task definitions.

## DB-AUD-003 — Entity / Industry

### Observed implementation

- `Industry`: `industry_id`, unique non-null `industry_code`, non-null `industry_name`, and nullable self-FK `parent_industry_id` with `ON DELETE SET NULL`.
- `Company`: `company_id`, nullable unique `national_id`, non-null `ticker`, non-null `company_name`, non-null FK `industry_id`, nullable `codal_symbol`, nullable `fiscal_year_end`, non-null `status` defaulting to ACTIVE, non-null `is_active` defaulting true, and `created_at`.
- The approved V1 fixed Company identity is exactly `company_id`, `company_name`, `ticker`, and `industry_id`. The current model therefore has extra fields and overlapping status concepts (`status` and `is_active`); `national_id` and `codal_symbol` are not part of the approved fixed list.
- Industry's self-reference permits parent/sub-industry hierarchy even though parent/sub-industry is out of V1 scope.
- The model has no industry active/status field, despite the logical catalog description including a status attribute. This is a contract-to-model discrepancy to resolve in physical design; it is not permission to add a column.
- No uniqueness constraint on Company ticker was observed. The approved contract does not state that ticker itself is a stable company key; `company_id` is the stable identity.
- `src/migrations/runner.py` imports both models and baseline migration creates `Base.metadata`; the inspected migration list contains no explicit industry catalog seeding or Entity-contract reconciliation migration.
- The inspected CODAL persistence service accepts `company_id` and relies on a FinancialPeriod company match plus database FK behavior. No explicit pre-admission validation of an approved industry catalog or exact Company V1 identity was evidenced in this path.

### Impact / required follow-up

1. Decide how to reconcile legacy extra Company fields and Industry parent relation with the strict V1 contract without destructive deletion.
2. Confirm the authoritative seven-industry catalog seed and whether existing DBs contain unrecognized codes.
3. Inspect all Company/Industry readers, writers, imports, API/DTOs and existing database rows before proposing migration.
4. Verify that every ingestion entry point rejects missing/invalid Company and Industry, not only the CODAL persistence path inspected here.

### Data limitation

No live SQLite file, configured environment, schema snapshot, or row sample was available through this read-only GitHub file inspection. Existing parent rows, Company field population, duplicate tickers, invalid industry references, and actual catalog coverage remain unknown.

## DB-AUD-004 — Report / ReportVersion / PIT

### Observed implementation

- `Report` has `company_id`, free-text `report_type`, optional unique `codal_tracking_id`, title, mandatory `financial_period_id`, source URL, optional self-reference `original_report_id`, `is_correction`, and creation timestamp.
- The mandatory Report-level `financial_period_id` conflicts with the approved multi-period contract: a single ReportVersion can publish multiple FinancialPeriods and each FinancialFact must attach to its own actual period. The Report primary period may remain descriptive only if separately reconciled; it cannot substitute for per-fact period identity.
- `ReportVersion` has `report_id`, `version_number`, non-null `publication_datetime`, `is_current_version`, `is_restated`, optional `supersedes_version_id`, and creation timestamp.
- A unique constraint exists on `(report_id, version_number)`; a partial unique index enforces at most one current version per report.
- Migration 4 checks for multiple current versions and fails rather than silently resolving them, then creates the partial unique index. This is a useful fail-closed migration guard.
- In `ingest_codal_report`, report lookup is by `codal_tracking_id` only when that ID is supplied. Without it, each call creates a new Report; no alternate logical identity/deduplication is applied in the inspected code.
- Existing-version replay detection requires a tracking ID and matches publication datetime; it does not compare a source payload fingerprint/content hash.
- When a new version is ingested, the previous current version is demoted and the newly ingested version is marked current. The code does not compare publication datetime against existing versions before changing current status. A late-arriving older publication can therefore become current.
- `supersedes_version_id` is assigned to the last version by version_number, not based on an explicit source correction/supersession identity check. `is_restated` is a caller-supplied boolean; the inspected adapter accepts it as metadata.
- The inspected paths did not establish a PIT query that first filters by `publication_datetime <= cutoff`, then applies the approved audit/restatement rank and publication-time tie-breaker, while selecting one coherent version per Report. No claim is made that no such query exists elsewhere; full repository call-site discovery remains open.
- `src/ingestion/codal/adapter.py` remains PDF-oriented and passes report metadata into the persistence facade; this audit does not alter the separate Excel-pivot work.

### Impact / required follow-up

1. Reconcile Report's primary-period field with the approved per-Fact FinancialPeriod contract.
2. Define and enforce stable logical Report identity when CODAL tracking ID is absent, and replay identity using source fingerprint/revision evidence.
3. Make current-version semantics independent from ingestion arrival order; preserve late-arriving historical versions without incorrectly replacing the current publication.
4. Audit all PIT/read/query consumers and prove cutoff-first filtering, quality ranking, publication tie-break, unknown-status handling, and coherent per-Report version selection.
5. Inspect existing report/version rows before any migration; retain all historical versions.

## Owner decisions required — consolidated batch

مالک در 2026-11-19 به موارد زیر پاسخ داده است؛ تصمیم‌ها در ادامه به‌عنوان قرارداد مالک ثبت می‌شوند.

1. **Company V1 strictness — DECIDED:** در کنار چهار فیلد هویتی ثابت (`company_id`, `company_name`, `ticker`, `industry_id`)، فقط `codal_symbol` و `fiscal_year_end` از فیلدهای اضافهٔ فعلی برای V1 حفظ شوند. `national_id`, `status`, `is_active`, `created_at` جزو قرارداد هدف V1 نیستند. این تصمیم مجوز حذف فوری داده/ستون نیست؛ پیش از هر migration باید مصرف‌کنندگان و دادهٔ موجود بررسی و برنامهٔ سازگاری/انتقال جداگانه تصویب شود.
2. **Industry catalog lifecycle — DECIDED:** seed نسخه‌دار و idempotent برای هفت کد اولیه تأیید شد؛ Industry فیلد active/status جداگانه نخواهد داشت. کدهای seed پس از استفاده نباید بی‌سروصدا تغییر معنا دهند.
3. **Company ticker uniqueness — DECIDED:** چون `company_id` کلید پایدار شرکت است و قرارداد V1 برای ticker تاریخچه/دامنهٔ بازار تعریف نکرده، طبق تأیید مالک، نمادهای بورسی کاملاً یکتا هستند؛ بنابراین `Company.ticker` باید در کل سامانه قید UNIQUE سراسری داشته باشد. `company_id` همچنان کلید اصلی/پایدار داخلی باقی می‌ماند، اما تکرار ticker برای دو Company مجاز نیست.
4. **Report primary period — DECIDED:** `Report.financial_period_id` در مدل هدف فقط به‌صورت اشاره‌گر اختیاری/توصیفی به دورهٔ اصلی گزارش باقی می‌ماند؛ دورهٔ هر مقدار فقط از FinancialFact/RawFact مربوط به همان مقدار تعیین می‌شود. این فیلد مرجع همهٔ Factهای گزارش نیست.
5. **Missing CODAL tracking ID — DECIDED BY TECHNICAL OWNER:** برای جلوگیری از ادغام اشتباه دو گزارش یا ساخت نسخهٔ تکراری، `codal_tracking_id` یا شناسهٔ یکتای پایدار و مستند منبع شرط پذیرش و replay خودکار است. اگر وجود نداشته باشد، سیستم نباید از عنوان/تاریخ/شرکت یک کلید ترکیبی حدسی بسازد؛ گزارش برای تعیین هویت متوقف و به صف بررسی/رفع نقص metadata هدایت می‌شود. پس از شناسایی شناسهٔ پایدار، replay باید علاوه بر شناسه و publication identity، fingerprint محتوای ورودی را نیز مقایسه کند تا payload متفاوت با replay یکسان اشتباه نشود.
6. **Late-arriving publication — DECIDED:** بله؛ نسخهٔ قدیمی‌تر که دیرتر دریافت شده حفظ می‌شود، اما صرفاً به‌دلیل زمان ingestion نباید current شود. انتخاب جاری/PIT بر اساس publication معتبر و رتبه‌بندی مصوب انجام می‌شود.
7. **Unknown audit/restatement metadata — DECIDED:** بله؛ اگر وضعیت نامعلوم بتواند نتیجهٔ رتبه‌بندی را تغییر دهد، انتخاب خودکار unresolved می‌ماند و حدس مجاز نیست.

## Completion criteria

DB-AUD-003 and DB-AUD-004 remain PARTIAL until repository-wide call-site/read-write inventory, actual DB/schema/data inspection, and PIT selector evidence are complete. No code, ORM, schema, migration, data, or test changes were made; tests were not run.


## Owner decision addendum — 2026-11-19

تصمیم‌های بالا از سوی مالک دریافت و نهایی شد. خلاصهٔ اجرایی:

- Company: فیلدهای ثابت هویتی چهارگانه به‌علاوهٔ فقط codal_symbol و fiscal_year_end در V1؛ سایر فیلدهای اضافهٔ فعلی جزو قرارداد هدف نیستند، اما حذف فیزیکی بدون inventory و migration plan مجاز نیست.
- Industry: seed نسخه‌دار/idempotent برای هفت کد تأیید؛ active/status جداگانه لازم نیست.
- Ticker: طبق تأیید مالک، نمادهای بورسی کاملاً یکتا هستند و ticker باید در سطح کل سامانه UNIQUE باشد؛ company_id کلید اصلی داخلی باقی می‌ماند.
- Report: primary period اختیاری و صرفاً توصیفی است؛ هر Fact دورهٔ مستقل خودش را دارد.
- Report identity: شناسهٔ پایدار منبع لازم است؛ در نبود آن fail-closed، بدون composite key حدسی. Replay باید fingerprint محتوا را نیز مقایسه کند.
- نسخهٔ دیررس: حفظ تاریخی، بدون ارتقای خودکار به current صرفاً بر مبنای زمان ورود.
- audit/restatement نامعلوم: در صورت اثرگذاری بر برنده، انتخاب unresolved.

این تصمیم‌ها قرارداد مستنداتی را می‌بندند، نه ممیزی پیاده‌سازی را. DB-AUD-003/004 تا تکمیل inventory تمام call-siteها، بررسی DB واقعی و اثبات PIT selector همچنان PARTIAL می‌مانند. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و تستی اجرا نشد.


## Owner clarification — ticker uniqueness

مالک تصریح کرد نمادهای بورسی کاملاً یکتا هستند. این تصمیم، بند قبلی دربارهٔ عدم یکتایی سراسری ticker را صریحاً supersede می‌کند: قرارداد هدف Company باید یکتایی سراسری `ticker` را enforce کند. پیش از افزودن قید به دیتابیس موجود، باید رکوردهای فعلی برای NULL/blank و duplicate بررسی شوند؛ در صورت تعارض، migration باید fail-closed شود و هیچ رکوردی خودکار ادغام یا حذف نشود. این ثبت مستنداتی است و قید ORM/schema/migration هنوز تغییر نکرده است.


## PIT selector and production-consumer follow-up — 2026-11-19

A focused follow-up inspected `src/core/point_in_time.py`, `src/forecast/queries.py`, `src/ingestion/service.py`, and the Stage 6 cutoff/selection test files.

### Confirmed PIT paths

1. `src/core/point_in_time.py::select_report_version` exists. It filters `report_id` and `publication_datetime <= cutoff`, then orders by publication descending and `version_number` descending. It does not read `is_restated`, any audit-status/rank field, or a content/source identity. A tracked call-site to this helper has not yet been established.
2. The production forecast reader in `src/forecast/queries.py::_period_rows` filters normalized facts by company, requested metric codes, and `ReportVersion.publication_datetime <= cutoff`. It returns each candidate fact with its source ReportVersion and publication time.
3. `_latest_per_metric` then chooses the strictly latest publication per metric within each period. It does not select a report-version winner using audit/restatement rank. Equal publication timestamps are not resolved explicitly: the comparison uses only `>`, and the SQL query has no ordering, so equal-time candidates can be decided by row-return order. This is not a deterministic approved tie-break.
4. The Stage 6 tests `test_stage6_p25_selection.py` and `test_stage6_p25_adversarial.py` exercise evaluation-actual selection and restatement cases. They are not proof that the database PIT reader applies the owner-approved ReportVersion rank.
5. `ReportVersion.is_restated` is a non-null Boolean with default false, so the current ORM cannot distinguish an explicitly confirmed non-restated version from unknown restatement metadata. The owner has decided unknown rank-affecting metadata must remain unresolved; this needs a representable state and fail-closed selection before the contract can be considered implemented.

### Confirmed write-path gaps

The current `ingest_codal_report` still:
- accepts `codal_tracking_id=None` and creates a new Report when no tracking ID is supplied, contrary to the owner-approved stable-source-ID requirement for automated ingestion;
- treats a matching tracking ID + publication datetime as replay without comparing content fingerprint;
- demotes the existing current version and marks the newly ingested version current without comparing publication chronology, so a late-arriving older publication can replace the current flag;
- assigns the supplied single `period_id` to every RawFinancialFact in the call.

### Entity implementation gap

The latest owner decision requires global uniqueness for `Company.ticker`. The current `src/models/entity.py` still declares `ticker = Column(String(50), nullable=False)` without `unique=True` or a table-level unique constraint. No migration enforcing it is present in the inspected migration runner. This is a confirmed contract-to-ORM gap, not an instruction to add the constraint before checking existing duplicate/blank data.

### Status

DB-AUD-004 remains PARTIAL. A cutoff filter is confirmed in the forecast reader, but rank-aware, deterministic, unknown-safe version selection is not implemented by the inspected path. DB-AUD-003 remains PARTIAL; the ticker uniqueness requirement is now unambiguous, but the model/migration and full Company/Industry reader-writer/data inventory remain open. No code, ORM, schema, migration, database, or test was changed or run.


## Entity catalog and market-identity follow-up — 2026-11-19

Additional focused inspection covered `src/scripts/seed_data.py`, CODAL ingestion facades, and MarketDaily persistence.

- `LOCKED_V1_INDUSTRIES` contains the seven approved codes: BANK, INVESTMENT, PETROCHEMICAL, METALS, CEMENT, FOOD, PHARMACEUTICAL.
- `seed_initial_data()` is insert-if-missing by `industry_code`, so reruns do not create duplicate code rows. It is not yet a versioned seed: no seed version/history is stored, and an existing code with a changed `industry_name` is silently left as-is rather than checked against an immutable approved definition. The function catches exceptions, rolls back, and prints an error without re-raising, so automation may not receive a failing process status.
- The inspected migration runner has no dedicated industry catalog seed migration. Thus the seven codes exist in a script, but migration-controlled/versioned catalog state is not established.
- MarketDaily ingestion resolves each incoming CSV ticker with `Company.ticker` and `.one_or_none()`; unknown ticker produces a row error. This makes the owner's global ticker uniqueness decision operationally important: without a DB UNIQUE constraint, duplicate Company tickers can make resolution fail with a multiple-row exception rather than a controlled identity error.
- The inspected CODAL facades accept `company_id` and a single `period_id`; the lower-level persistence service validates that the FinancialPeriod belongs to the supplied company. The inspected paths do not establish a shared admission service that verifies Company existence, approved Industry membership, and ticker uniqueness before every ingestion type.

### Remaining DB-AUD-003 gates

The seven-code list and insert-if-missing behavior are evidenced. Versioned/immutable seed semantics, fail-visible seed execution, Company ticker constraint plus legacy-data preflight, and complete API/DTO/reader/writer/data inventory remain open. No code, ORM, schema, migration, database, or tests changed or ran.

## Current canonical-versus-legacy PIT revalidation — 2026-12-13

The 2026-11-19 findings above remain accurate for the legacy Report/ReportVersion and NormalizedFinancialFact path. A separate canonical Excel path has since been implemented and must not be conflated with the legacy path.

### Canonical path now present

- CanonicalReportVersion stores publication_datetime, is_audited, is_restated, append-only version number, supersedes link, source_identity, revision_identity, source artifact SHA-256 and extraction/template provenance.
- src/ingestion/canonical_writer.py::ingest_excel_source requires explicit source/revision and report metadata, runs approval/admission, then calls the transactional canonical writer.
- src/forecast/canonical_queries.py::load_canonical_financial_facts filters by publication cutoff before ranking. Its tuple (is_audited, is_restated, publication_datetime) implements the four approved quality levels and newest-publication tie-break; an equal business rank/time tie raises CANONICAL_VERSION_AMBIGUOUS.
- src/tests/test_canonical_writer.py contains owner-run synthetic coverage for audited/restated quality ordering, PIT publication selection, append-only correction, and unresolved ties. Owner evidence is limited to temporary SQLite fixtures and the recorded test revision.

### Remaining PIT gaps and questions

- Legacy src/core/point_in_time.py::select_report_version still orders only by publication_datetime and version_number; it does not apply audit/restatement quality rank.
- Legacy src/forecast/queries.py::_latest_per_metric still selects latest publication per metric, does not apply audit/restatement rank, and leaves equal-publication ties dependent on unordered row-return order.
- Legacy src/ingestion/service.py::ingest_codal_report still accepts a missing tracking ID, has no content-fingerprint replay comparison, and makes the latest-ingested version current even when its publication time is older. It also assigns one period to every raw fact in the report.
- The canonical version model stores audit/restatement as non-null booleans. The writer's metadata contract therefore requires explicit booleans; the model does not persist an UNKNOWN state. Admission must remain fail-closed when source status is unknown; the review did not find a persisted unresolved-status representation.
- The canonical query's fact grouping key is (report_type, scenario, metric, Jalali period, dimensions) rather than an explicit canonical_report_id. Because DB-DES-003 requires coherent version selection per Report, behavior when two distinct reports of the same type contain the same fact identity should be verified before treating this selector as fully conformant.
- src/forecast/queries.py::load_share_history currently uses coalesce(CorporateAction.announcement_date, cutoff_date) <= cutoff_date; a NULL announcement date is therefore treated as visible at the cutoff. This is inconsistent with the owner-approved fail-closed treatment of unknown rank-affecting/availability metadata and requires separate correction/evidence.
- The legacy Report model still has mandatory financial_period_id, despite the owner decision that primary period is optional descriptive metadata. The canonical Report path avoids imposing one period on all facts, but no migration/retirement of the legacy field is authorized here.

**Status:** DB-AUD-004 remains PARTIAL. The canonical path closes part of the new Excel version/PIT workflow, but legacy consumer parity, coherent per-Report grouping, unknown metadata handling and owner-run operational evidence remain open. DB-AUD-003 remains PARTIAL for the separate entity/catalog gaps. Static source review only; no code, ORM, schema, migration, database or test was changed or run.

## Current-source correction addendum — Company indexes and Industry seed (2026-12-17)

This addendum supersedes only the affected historical implementation observations above; the original audit snapshot and its date are retained.

### Company symbol uniqueness

Migration 9 already creates the globally unique `uq_company_ticker` index and partial unique `uq_company_codal_symbol` index (`codal_symbol IS NOT NULL`) after duplicate preflight. The earlier statement that the ticker UNIQUE constraint was absent was too broad when describing current physical migration enforcement. The actual metadata parity gap was that `src/models/entity.py` did not declare these migration-managed indexes. The ORM now declares both exact indexes, and `src/tests/test_stage1_database_architecture.py` contains an assertion for uniqueness and the CODAL partial predicate. Owner verification is pending.

### Industry seed behavior

`src/scripts/seed_data.py` now declares code-level `INDUSTRY_CATALOG_SEED_VERSION = 1`. Existing approved code/name pairs are preflighted before any inserts; name drift raises `INDUSTRY_CATALOG_SEED_DRIFT`, missing approved codes are inserted idempotently, and failures are rolled back and re-raised rather than swallowed after printing. `src/tests/test_industry_seed.py` adds disposable SQLite coverage for repeat-run idempotency and fail-closed drift.

**Residual:** the seed version is currently a code-level identifier only. Persistent seed-version history and registration through both clean and historical-v9 migration lineages remain unimplemented. This does not satisfy the full owner-approved versioned-seed lifecycle. Legacy Company fields, Industry parent hierarchy, repository-wide callers and owner-supplied catalog/data state remain open.

No pytest, migration, operational database access or data mutation was performed for this addendum.


## Superseding persistent seed-history implementation addendum — 2026-12-17

The earlier addendum above correctly described the first code-level seed guard but its residual statement that persistent seed-version history was unimplemented is now superseded.

Current source adds `IndustryCatalogSeedHistory` and forward-only migrations at clean v21 / historical-v9 v22. The table stores the seed version, catalog name, SHA-256 definition fingerprint and applied timestamp. Migration DDL validates the table's required columns, primary key and version/hash CHECK constraints, and validates all three SQLite trigger definitions. The triggers reject UPDATE, DELETE and non-monotonic INSERT; seed preflight independently requires a contiguous history beginning at version 1.

The seed rejects database history ahead of code, gaps, current-version hash/catalog mismatch, existing approved-code name drift and any Industry code outside the approved seven-code V1 set. Missing approved rows are inserted idempotently; no existing Industry row is deleted, renamed or merged. The history row and catalog/Metric seed writes commit atomically. Exceptions roll back and propagate.

Expanded disposable SQLite tests cover persisted version/hash, idempotency, immutable history, monotonic inserts, version-ahead, gap, hash drift, approved-name drift and unapproved-code rejection. Updated clean/historical-v9 lineage tests cover v21/v22. Owner test verification is pending after Sync; no pytest or migration was run by the assistant. Task 003 remains PARTIAL because catalog-state evidence, caller/API/DTO inventory and legacy field/hierarchy disposition remain open.
