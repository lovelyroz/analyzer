# DB-DES-053 — Owner-Supplied Historical-v9 Ledger Capture

**Date:** 2026-12-21  
**Status:** EVIDENCE CAPTURE — READ-ONLY QUERY OUTPUT; PROVENANCE INCOMPLETE  
**Scope:** Record the owner-supplied ordered `schema_migrations` rows and compare them with the current Runner's expected historical-v9 ledger.

## 1. Capture method reported in conversation

The owner executed a read-only SQLite query through Python:

```sql
SELECT version, name, applied_at
FROM schema_migrations
ORDER BY version;
```

The owner first supplied the operational database output, then separately queried `tehran_stock_backup.db` from `D:\\winprojects\\analyzer` using SQLite URI `mode=ro`. The owner also supplied the backup file's SHA-256. The backup ledger is identical to the operational ledger across all 28 rows, including each `version`, `name`, and `applied_at` value. The backup's hash is recorded in Addendum 7. The SQLite library version and exact backup creation timestamp were not supplied; the query was read-only.

## 2. Exact owner-supplied output

```text
version | name | applied_at
1 | baseline_schema | 2026-11-07 11:15:33.002433
2 | mapping_and_derived_schema | 2026-11-07 11:15:33.284333
3 | normalized_fact_multi_source_provenance | 2026-11-07 11:15:33.552182
4 | one_current_report_version | 2026-11-07 11:15:33.861452
5 | market_daily_jalali_components | 2026-11-07 11:15:34.147308
6 | fx_rates_jalali_components | 2026-11-07 11:15:34.434280
7 | forecast_version_repository | 2026-11-07 11:15:35.767386
8 | remove_forecast_output_persistence | 2026-11-07 11:15:36.573913
9 | codal_excel_source_metadata | 2026-11-07 11:15:36.865524
10 | canonical_jalali_excel_writer_after_legacy_v9 | 2026-12-01 15:37:50.862518
11 | market_fx_approval_scope_schema_after_legacy_v9 | 2026-12-01 15:37:51.926967
12 | canonical_share_history_after_legacy_v9 | 2026-12-01 15:37:55.579199
13 | valid_jalali_and_derived_input_guards_after_legacy_v9 | 2026-12-01 15:38:01.890965
14 | company_report_template_catalog_after_legacy_v9 | 2026-12-18 14:00:40.985410
15 | template_catalog_guard_hardening_after_legacy_v9 | 2026-12-18 14:00:41.121419
16 | template_catalog_mutation_hardening_after_legacy_v9 | 2026-12-18 14:00:41.205755
17 | canonical_value_conversion_policy_after_legacy_v9 | 2026-12-18 14:00:41.308508
18 | shared_bank_template_scope_after_legacy_v9 | 2026-12-18 14:00:41.406372
19 | forecast_output_persistence_removed_final_after_legacy_v9 | 2026-12-18 14:00:41.498698
20 | nullable_check_integrity_guards_after_legacy_v9 | 2026-12-18 14:00:41.589901
21 | migration_2_foreign_key_retrofit_after_legacy_v9 | 2026-12-18 14:00:41.676980
22 | industry_catalog_seed_history_after_legacy_v9 | 2026-12-18 14:00:41.767008
23 | manual_share_observation_audit_after_legacy_v9 | 2026-12-18 14:00:41.871852
24 | versioned_feed_profile_catalog_after_legacy_v9 | 2026-12-18 14:00:41.987024
25 | market_csv_source_columns_after_legacy_v9 | 2026-12-18 14:00:42.108716
26 | market_daily_correction_workflow_after_legacy_v9 | 2026-12-18 14:00:42.194402
27 | application_user_authentication_after_legacy_v9 | 2026-12-18 14:00:42.285523
28 | historical_share_effective_dates_before_onboarding_after_legacy_v9 | 2026-12-20 16:35:09.910813
```

## 3. Reconciliation against current Runner

- Versions 1–28 are contiguous; no gap or duplicate version is present in the supplied output.
- Versions 1–8 use the CLEAN names currently borrowed by the historical-v9 validator.
- Version 9 is exactly `codal_excel_source_metadata`, the historical-v9 marker.
- Versions 10–28 match the historical-v9 continuation names defined by current source, including the v28 migration already reported by the owner as successfully applied.
- Therefore, the supplied rows are consistent with the current Runner's expected historical-v9 prefix and continuation.

This is a finding of **recorded-ledger/source-validator consistency**, not proof of historical authenticity. DB-DES-033's source archaeology found no genuine historical artifact proving that v1–v8 were originally named this way for this lineage. A database ledger records what was applied/accepted by the software that wrote it; it does not by itself prove the historical source identity or provenance of those migration callbacks.

## 4. Continuity classification and safety

Retain the existing classification:

`OWNER_REPORTED_HISTORICAL_V9_V28 — EXISTING_SCHEMA_CONTINUITY — PREFIX_EVIDENCE_UNVERIFIED`

- Preserve all current schema and ledger rows.
- Do not rewrite, relabel, insert, delete, or reorder migration history.
- Do not infer that the database is corrupt; no such finding follows from this comparison.
- Do not lift the forward schema-upgrade hold solely on this terminal output.
- Ordinary application use and existing company data remain outside the scope of the schema-upgrade hold.
- No v29 is allocated or implemented by this evidence capture.

## 5. Remaining evidence needed

To strengthen provenance, owner should confirm whether the output was collected from a stable backup/disposable copy or from the operational database. If a separate stable copy is available, capture its SHA-256, SQLite version, capture timestamp, and exact ledger output. For historical authenticity, the priority remains a genuine historical Runner/source artifact or a same-lineage historical database snapshot with defensible provenance. A current database copy alone still cannot recreate missing original migration source evidence.

## 6. Non-actions

This report records supplied output and performs a source-contract comparison only. No local database was accessed by the assistant. No source code, migration, schema, trigger, fixture, test, ledger row, or operational data was changed. No tests or scripts were run.


## 7. Addendum — read-only backup ledger and hash comparison (2026-12-21)

The owner placed the backup at:

`D:\\winprojects\\analyzer\\tehran_stock_backup.db`

The owner ran `Get-FileHash .\\tehran_stock_backup.db -Algorithm SHA256` and supplied:

- Algorithm: `SHA256`
- Hash: `C74089CBCB3A73AA4720C7F02943356BC7146D103C6ED049983A5EF788B84EEF`

The owner then queried this exact backup via a SQLite read-only URI (`mode=ro`) and supplied the complete ordered `schema_migrations` output. Comparison against the earlier owner-supplied operational database output found an exact match for all 28 rows: identical version numbers, migration names, and `applied_at` timestamps. Versions 1–28 are contiguous in both captures.

**Finding:** the backup and operational database have identical recorded migration ledgers at the time of capture. This establishes ledger equality between the two supplied captures, not byte-for-byte equality of the database files and not historical authenticity of the v1–v8 migration identities. The SHA-256 identifies the backup file as hashed by the owner's local PowerShell command; the assistant did not access or hash the local file independently.

The historical source archaeology limitation in DB-DES-033 remains. The forward schema-upgrade hold is therefore unchanged; do not infer authorization for historical-v9 v29 or run a further schema upgrade on the operational database from this comparison alone.

No database was opened by the assistant. The owner performed the read-only backup query and hash calculation. No schema, ledger row, operational data, code, migration, or test was changed or executed by the assistant.


## 8. Addendum — تطبیق ledger با Runner تاریخی بازیابی‌شده (2026-12-21)

در بررسی Git، منبع تاریخی دقیق prefix پیدا شد: commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87` و فایل `src/migrations/runner.py` با blob `ac30993810182898b0333ab9eb744bc43b520149`. فهرست مهاجرت آن commit دقیقاً v1–v8 را با همان نام‌هایی تعریف می‌کند که در هر دو ledger مالک ثبت شده‌اند. commit مذکور merge-base commit recovery `3c76860cd8d27a87c4441ddcec70b23c4629793b` است؛ frozen schema و DB-AUD-019 در parent recovery نیز به همین commit اشاره می‌کنند.

نتیجه: تطبیق ledger دیگر صرفاً با validator فعلی نیست؛ زوج‌های v1–v8 با منبع تاریخی واقعی و ancestor همان recovery lineage تطبیق دارند. G1-LEGACY-PREFIX از نظر source evidence بسته می‌شود. این امر به‌تنهایی تطبیق schema فعلی، data invariants، Phase B یا مجوز migration را ثابت نمی‌کند. hold اجرای forward migration به علت سایر gateهای باز برقرار است.
