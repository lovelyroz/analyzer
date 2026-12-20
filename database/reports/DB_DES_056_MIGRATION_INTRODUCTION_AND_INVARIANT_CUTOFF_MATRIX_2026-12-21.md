# DB-DES-056 — Migration Introduction and Invariant Cutoff Matrix

تاریخ: 2026-12-21  
وضعیت: SOURCE-REVIEWED MIGRATION MAP — G2 OPEN; LIVE SCHEMA UNVERIFIED  
دامنه: تطبیق candidateهای DB-DES-054/055 با migrationهای دو lineage موجود در master  
منبع اصلی: `src/migrations/runner.py` و DB-DES-027 source trigger audit

## 1. نتیجه اجرایی

تاریخچه migrationها نشان می‌دهد چند دسته constraint در زمان‌های متفاوت وارد schema شده‌اند. بنابراین:
- «در service جدید enforce می‌شود» معادل «از ابتدای عمر جدول در SQLite enforce شده» نیست.
- برای database تاریخی v9، شماره migration با مسیر clean offset دارد؛ جدول‌های این سند هر دو را جدا ثبت می‌کنند.
- این سند فقط migration introduction در source را مشخص می‌کند. اثبات وجود trigger/index در فایل عملیاتی یا backup مستلزم read-only snapshot inventory است.
- حتی وجود constraint در schema فعلی، سلامت ردیف‌های قدیمی را ثابت نمی‌کند؛ مخصوصاً برای داده‌هایی که قبل از introduction آن guard وارد شده‌اند یا از مسیر دیگری درج شده‌اند.

## 2. Migration crosswalk — two lineages

| Logical rule / migration | Clean lineage version | Historical-v9 lineage version | Source-level effect relevant to invariants |
|---|---:|---:|---|
| Baseline schema | 1 | historical prefix 1–8 | ساخت مدل پایه؛ جزئیات prefix تاریخی از historical ancestor source مستند است. |
| Mapping and derived schema | 2 | historical prefix 2 | جدول‌ها و روابط mapping/derived. |
| Normalized fact multi-source provenance | 3 | historical prefix 3 | ساختار provenance؛ وجود ساختار به معنی الزام حداقل یک provenance برای همه factهای تاریخی نیست. |
| One current report version | 4 | historical prefix 4 | partial unique index روی report_versions با شرط is_current_version=1؛ حداکثر یک current، نه حداقل یک. |
| Market Jalali components | 5 | historical prefix 5 | افزودن اجزای تاریخ جلالی؛ هنوز به‌تنهایی اعتبار تقویمی یا uniqueness کامل را ثابت نمی‌کند. |
| FX Jalali components | 6 | historical prefix 6 | افزودن اجزای تاریخ جلالی نرخ ارز. |
| Canonical Jalali Excel writer | 9 | 10 | canonical writer/schema و ورودی اکسل؛ application-level semantics باید جدا از DDL خوانده شود. |
| Market/FX approval scope + Jalali identity | 10 | 11 | partial unique Jalali natural-key indexes، complete-components triggers و FX rate_type rebuild/check؛ scope approval. |
| Canonical share history | 11 | 12 | share observation table و guards: onboarding immutability، no update/delete، initial observation guard، supersedes predecessor/successor checks. |
| Valid Jalali + derived input guards | 12 | 13 | Jalali date validation triggers برای market/FX/canonical periods/share observations؛ canonical period date order؛ derived-input source-role unique indexes و fact conversion guards. |
| Company/report/template catalog | 13 | 14 | report type، template catalog، lifecycle/approval/supersedes و layout structure guards. |
| Template guard hardening | 14 | 15 | mutation-time layout and extraction ownership guards. |
| Template mutation hardening | 15 | 16 | additional body/slot/span cross-node guards and immutable persisted extraction state. |
| Canonical value conversion policy | 16 | 17 | fact conversion-policy triggers. |
| Shared BANK template scope | 17 | 18 | rebuild scope-aware template root and final approval guard. |
| Final Forecast removal | 18 | 19 | removes retired Forecast output persistence; not a data quality invariant for active facts. |
| Nullable check integrity guards | 19 | 20 | SQLite CHECK NULL semantics hardening for selected tables; exact current DDL must be inventoried. |
| Migration-2 FK retrofit | 20 | 21 | retrofit FK constraints to legacy mapping/derived tables; actual FK enforcement still depends on PRAGMA and integrity checks. |
| Industry catalog seed history | 21 | 22 | catalog history/seed. |
| Manual share observation audit | 22 | 23 | share observation audit fields/guards. |
| Versioned feed profile catalog | 23 | 24 | feed profile schema/lifecycle. |
| Market CSV source columns | 24 | 25 | market source column expansion. |
| Market daily correction workflow | 25 | 26 | market correction workflow. |
| Application user authentication | 26 | 27 | application authentication schema. |
| Historical share effective dates before onboarding | 27 | 28 | replaces share insert guard to permit legitimate historical effective date before software-use start; this is the current owner-confirmed historical-v9 v28 state. |

**Lineage caution:** Historical-v9 v1–8 are the original source prefix, not clean-lineage migration implementations recreated at later versions. The table uses "historical prefix" for these entries because their exact historical names are verified by the historical ancestor commit and owner-supplied ledger.

## 3. Candidate-specific cutoff interpretation

| Candidate | First relevant source migration | Clean / historical-v9 | What this proves | What it does not prove |
|---|---|---|---|---|
| At most one current legacy report version | one_current_report_version | 4 / 4 | partial unique index is part of migration source from v4 | at least one current version; all historic reports have exactly one |
| Market Jalali identity uniqueness/completeness | market_fx_approval_scope_schema | 10 / 11 | partial unique natural key + insert/update completeness trigger source | all rows have valid Jalali values; trigger is present in live DB |
| FX Jalali identity uniqueness/completeness | market_fx_approval_scope_schema | 10 / 11 | corresponding FX unique index and component trigger | rate positivity or historic source provenance |
| FX rate_type domain | market_fx_approval_scope_schema | 10 / 11 | table rebuild/check source for rate_type domain | positive finite rate across all historical rows |
| Canonical share no-update/no-delete and supersedes guard | canonical_share_history | 11 / 12 | trigger source for mutation and correction-chain admission | historical acyclicity or complete one-root-per-company/date semantics |
| Jalali date validity for market/FX/share/canonical period | valid_jalali_and_derived_input_guards | 12 / 13 | date component validation triggers source | every historical date is valid unless separately scanned |
| Canonical period date ordering | valid_jalali_and_derived_input_guards | 12 / 13 | start/end ordering trigger source | company fiscal-calendar alignment or BANK cumulative period semantics |
| Derived input source-role uniqueness | valid_jalali_and_derived_input_guards | 12 / 13 | partial/unique indexes for source-role combinations | complete provenance cardinality for all fact records |
| Canonical fact conversion-policy enforcement | valid_jalali_and_derived_input_guards; later nullable hardening | 12 / 13; 19 / 20 | trigger family and later NULL-semantics hardening | that legacy facts were written under current policy |
| Template lifecycle/approval/supersedes/layout guards | company_report_template_catalog | 13 / 14 | trigger family source, subsequently hardened/replaced | live trigger body equals final source; full historical graph acyclicity |
| Template extraction span/body/slot mutation guards | template_catalog_guard_hardening + template_catalog_mutation_hardening | 14–15 / 15–16 | mutation-time guards and dependencies | existing operational DB has every final trigger after rebuild |
| Migration-2 foreign-key retrofit | migration_2_foreign_key_retrofit | 20 / 21 | source migration attempts FK retrofit | PRAGMA foreign_keys is ON for every connection; no historical FK violations |
| Share manual audit | manual_share_observation_audit | 22 / 23 | audit schema/guard source | every old row has complete audit fields absent backfill proof |
| Market correction workflow | market_daily_correction_workflow | 25 / 26 | correction workflow schema | all market observations have correction records; correction not mandatory absent policy |

## 4. Important distinction: write-path date vs SQLite date

The following source dates are separate and must not be collapsed:

1. **Service admission policy date:** when a service/writer started rejecting invalid new input.
2. **SQLite enforcement date:** when the migration that installs the trigger/index/check was applied to a lineage.
3. **Historical data creation date:** when a particular row was inserted/updated, which may be before either enforcement date.
4. **Snapshot state:** whether the operational DB currently has the exact expected trigger/index definitions and whether any later migration replaced them.

For the owner database, the supplied ledger establishes recorded migration names through historical-v9 v28. It does not by itself prove the live `sqlite_master` definitions or historical row compliance.

## 5. Query registry consequences

Before promoting any candidate to executable G2:
- identify its exact source introduction and any replacement migration;
- identify if the rule is enforced by SQLite, application service, or both;
- define a data cutoff and legacy exception policy;
- establish whether it is a current-state invariant or an admission invariant;
- design a read-only query that reports violations without modifying data;
- define expected result independently of the snapshot being tested.

Do not turn every write-path rejection into a retroactive historical invariant.

## 6. Next read-only preflight proposal

The next safe technical step is a schema-only read-only inventory against the owner's backup copy, not the operational DB:
- enumerate `sqlite_master` tables/indexes/triggers/views;
- capture normalized SQL for relevant trigger/index names;
- capture `PRAGMA table_info`, `index_list`, `index_info`, `foreign_key_list`;
- run `PRAGMA integrity_check` and `PRAGMA foreign_key_check`;
- compare observed inventory with lineage-specific source expectations.

This should be performed by the owner locally with the backup path, then the output can be supplied for analysis. No migration or write operation is part of this step.

## 7. Gate disposition

- G2: OPEN — migration introduction mapped; executable invariant registry not approved.
- G1 prefix source evidence remains closed; other G1/Phase B gates remain independent.
- Existing historical-v9 v28 forward-upgrade hold remains in force pending all preflight evidence and explicit authorization.
- No database or backup opened; no SQLite query run; no source code, ORM, migration, trigger, or schema changed; no tests run.
- Source-only review of master and prior lineage/trigger reports.
