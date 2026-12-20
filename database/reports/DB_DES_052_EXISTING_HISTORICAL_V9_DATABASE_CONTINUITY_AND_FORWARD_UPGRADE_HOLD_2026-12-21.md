# DB-DES-052 — Existing Historical-v9 Database: Continuity Classification and Forward-Upgrade Hold

**Date:** 2026-12-21  
**Status:** TECHNICAL POLICY PROPOSAL — NO RUNNER OR DATABASE CHANGE  
**Scope:** Reconcile the current source validator, the historical-v9 evidence gap, and the owner-reported local database at version 28.

## 1. Purpose

DB-DES-050 identified that the current Runner validates the historical-v9 prefix v1–v8 using the CLEAN lineage names. DB-DES-033 established that the available Git archaeology does not prove those names for the historical-v9 lineage. This document defines a safe interim treatment for an already-existing database without rewriting its history or treating successful prior execution as historical proof.

## 2. Facts and evidence boundary

1. The owner reported that the local `tehran_stock.db` was upgraded successfully to schema version 28 using the module-form migration command and subsequently verified that the 13 company registrations were persisted.
2. Current source defines CLEAN versions 1–27. Its next clean version, if later authorized, would be 28.
3. Current source defines the historical-v9 continuation at versions 10–28. Its current head is 28; the next continuation version, if later authorized, would be 29.
4. The current `_validate_migration_history_prefix` constructs historical-v9 expected names by borrowing CLEAN names for versions 1–8, then using the historical marker at v9 and the historical continuation names thereafter.
5. DB-DES-033 found no sufficient historical artifact in the accessible Git evidence to establish the actual historical-v9 v1–v8 version/name pairs.
6. On 2026-12-21, the owner supplied the exact terminal output of a read-only query against `schema_migrations` (recorded in DB-DES-053). The owner did not state whether the query was run against the operational database or a stable backup/disposable copy; database-copy hash, capture timestamp metadata, SQLite version, and provenance are therefore not yet established.

The successful v28 upgrade is evidence that the current Runner accepted and applied its defined path in the owner's environment. It is not independent proof that the v1–v8 historical names are historically authentic.

## 3. Interim classification

For project tracking, the owner-reported database is classified as:

`OWNER_REPORTED_HISTORICAL_V9_V28 — EXISTING_SCHEMA_CONTINUITY — PREFIX_EVIDENCE_UNVERIFIED`

This is a continuity classification, not a new lineage identity, not a recovery manifest, and not an approval to claim the historical prefix as proven.

The existing database and its recorded history are preserved exactly as they are. No row is renamed, inserted, deleted, reordered, or backfilled by this policy.

## 4. Forward-upgrade hold

Until the historical-v9 prefix evidence is recovered or a separately approved, evidence-backed continuity policy is established:

- Do not run another schema upgrade against the owner database.
- Do not allocate or implement historical-v9 v29.
- Do not reinterpret the existing database as CLEAN.
- Do not rewrite or normalize its existing `schema_migrations` ledger.
- Do not use a schema fingerprint or successful prior upgrade as a substitute for missing historical migration identities.
- Do not block ordinary application use or company/report data operations solely because the prefix evidence is incomplete; this hold concerns future schema upgrades and recovery claims only.
- Any test or investigation must use a disposable copy/fixture, never the owner's operational database.

This is an operational policy hold only. The current Runner has not yet been changed to enforce it, so the code still contains the behavior documented in DB-DES-050. A separate implementation task and explicit authorization are required to make the hold fail-closed in code.

## 5. Evidence needed to lift the hold

Priority order:

1. Recover a genuine historical Runner/source artifact that contains the actual v1–v8 version/name pairs, with immutable locator, blob/commit identity, SHA-256, and provenance.
2. Alternatively, recover an authentic historical `schema_migrations` snapshot from a database of the same lineage, with provenance and a defensible chain of custody.
3. Compare the recovered evidence against a read-only export of the owner's exact ledger rows, captured from a stable backup/copy.
4. Reconcile all versions 1–28 as exact ordered pairs; separately confirm schema/object/data postconditions on a disposable snapshot.
5. Only after independent review may a versioned historical-v9 manifest be considered. A positive manifest cannot be created by copying the current Runner's guessed prefix.

If the original v1–v8 evidence cannot be recovered, the project must retain the limitation and decide a separately versioned continuity/recovery route. That route must not relabel the old database as CLEAN or manufacture historical names.

## 6. Required read-only evidence capture

The next evidence collection should be performed against a stable backup or disposable copy. The minimum ledger query is:

```sql
SELECT version, name, applied_at
FROM schema_migrations
ORDER BY version;
```

The capture must retain the exact raw output, database-copy SHA-256, capture timestamp, SQLite version, and provenance. The operational database must not be modified. This query alone cannot prove the historical prefix; it only establishes what the current database records.

## 7. Relationship to existing design

- DB-DES-033 remains authoritative for the absence of sufficient Git evidence and the no-auto-adoption policy.
- DB-DES-034 remains authoritative for controlled preflight/recovery; no recovery is authorized by this document.
- DB-DES-040 continues to mark the historical-v9 prefix evidence as BLOCKED.
- DB-DES-047 continues to mark G1 and operational recovery readiness as BLOCKED.
- DB-DES-050 remains the current source audit; its findings are not superseded.
- DB-DES-051 transaction hardening remains independent and its five new tests passed, while full CI remains failed.

## 8. Non-actions

No source code, migration identity, migration number, ORM, schema, trigger, fixture, test, database, ledger row, operational data, approval, Task status, Gate status, or progress percentage was changed. No local database was opened. No tests or scripts were executed.

## 9. Decision required before implementation

This document recommends preserving the existing database and holding only forward schema upgrades while historical-v9 prefix evidence remains unproven. Enforcing this hold in `MigrationRunner` is a separate code change and must not be mixed with any history rewrite or recovery execution.


## 10. Addendum — owner-supplied ledger output (2026-12-21)

The owner supplied the ordered rows from a read-only query. The 28 recorded pairs are:

| Version | Recorded migration name |
|---:|---|
| 1 | `baseline_schema` |
| 2 | `mapping_and_derived_schema` |
| 3 | `normalized_fact_multi_source_provenance` |
| 4 | `one_current_report_version` |
| 5 | `market_daily_jalali_components` |
| 6 | `fx_rates_jalali_components` |
| 7 | `forecast_version_repository` |
| 8 | `remove_forecast_output_persistence` |
| 9 | `codal_excel_source_metadata` |
| 10 | `canonical_jalali_excel_writer_after_legacy_v9` |
| 11 | `market_fx_approval_scope_schema_after_legacy_v9` |
| 12 | `canonical_share_history_after_legacy_v9` |
| 13 | `valid_jalali_and_derived_input_guards_after_legacy_v9` |
| 14 | `company_report_template_catalog_after_legacy_v9` |
| 15 | `template_catalog_guard_hardening_after_legacy_v9` |
| 16 | `template_catalog_mutation_hardening_after_legacy_v9` |
| 17 | `canonical_value_conversion_policy_after_legacy_v9` |
| 18 | `shared_bank_template_scope_after_legacy_v9` |
| 19 | `forecast_output_persistence_removed_final_after_legacy_v9` |
| 20 | `nullable_check_integrity_guards_after_legacy_v9` |
| 21 | `migration_2_foreign_key_retrofit_after_legacy_v9` |
| 22 | `industry_catalog_seed_history_after_legacy_v9` |
| 23 | `manual_share_observation_audit_after_legacy_v9` |
| 24 | `versioned_feed_profile_catalog_after_legacy_v9` |
| 25 | `market_csv_source_columns_after_legacy_v9` |
| 26 | `market_daily_correction_workflow_after_legacy_v9` |
| 27 | `application_user_authentication_after_legacy_v9` |
| 28 | `historical_share_effective_dates_before_onboarding_after_legacy_v9` |

The rows are contiguous from 1 through 28. Their names match the current Runner's expected historical-v9 prefix and continuation: CLEAN names at v1–v8, the historical marker at v9, and the `_after_legacy_v9` continuation at v10–v28. This establishes **recorded-ledger/source-validator consistency** for the supplied output.

It does not independently establish that the v1–v8 names are historically authentic for the original database lineage. The source-control archaeology limitation in DB-DES-033 therefore remains. The output's capture origin is not yet attested as a stable backup/copy, so it must not be treated as a chain-of-custody artifact or used alone to lift the forward-upgrade hold.

No ledger rows were changed. No source code, schema, migration, or operational database was changed. No tests were run.


## 11. Addendum — clarification of capture source and precautionary backup (2026-12-21)

The owner clarified that a separate copy of `tehran_stock.db` was created elsewhere before executing the read-only query. The command supplied earlier used the relative database path `tehran_stock.db` from PowerShell's project directory `D:\\winprojects\\analyzer`; therefore the returned ledger output came from the project-working-directory operational database, not from the separate backup copy.

This establishes the source of the owner-supplied ledger output. The existence of a separate precautionary backup is also owner-reported, but its exact path, hash, SQLite version, and capture metadata have not been supplied. DB-DES-053 has been updated accordingly. The output remains a valid record of the ledger currently stored in the operational database; it is not independent evidence of the original historical source code for v1–v8.

No additional database access or query was performed by the assistant. No schema, ledger row, or operational data was changed. The historical authenticity limitation and forward schema-upgrade hold remain unchanged.


## 12. Addendum — backup ledger equality confirmed (2026-12-21)

The owner supplied a second read-only ledger capture from `D:\\winprojects\\analyzer\\tehran_stock_backup.db`. The backup file SHA-256, calculated locally by the owner, is `C74089CBCB3A73AA4720C7F02943356BC7146D103C6ED049983A5EF788B84EEF`.

The ordered `schema_migrations` output from this backup matches the previously supplied operational database output exactly across all 28 rows, including `version`, `name`, and `applied_at`. Thus the backup and operational database have matching recorded migration ledgers. This is not a byte-for-byte file comparison and does not prove historical authenticity of v1–v8. The hash is owner-supplied; the assistant did not access the local file.

This strengthens confidence that the backup preserves the same recorded migration history as the operational database. It does not resolve the DB-DES-033 source archaeology gap. Accordingly, the continuity classification and forward schema-upgrade hold remain unchanged. No v29 is authorized or allocated by this evidence.


## 13. Addendum — رفع ابهام منبع تاریخی prefix و بازتعریف علت hold (2026-12-21)

در commit تاریخی `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`، Runner اصلی با blob `ac30993810182898b0333ab9eb744bc43b520149` هشت زوج version/name v1–v8 را تعریف می‌کند. Git compare ثابت کرد این commit، merge-base commit معرفی‌کنندهٔ recovery `3c76860cd8d27a87c4441ddcec70b23c4629793b` است؛ بنابراین artifact به همان lineage تعلق دارد. فایل frozen schema و DB-AUD-019 نیز در parent recovery، همین commit را pin کرده‌اند. هر هشت زوج با ledger عملیاتی و backup مالک تطبیق دقیق دارند.

**به‌روزرسانی classification:**
`OWNER_REPORTED_HISTORICAL_V9_V28 — EXISTING_SCHEMA_CONTINUITY — PREFIX_SOURCE_VERIFIED`.

محدودیت قبلی `PREFIX_EVIDENCE_UNVERIFIED` رفع شد. بنابراین علت تاریخیِ hold دیگر فقدان منبع v1–v8 نیست. بااین‌حال، hold اجرای forward migration فعلاً برقرار می‌ماند، اما اکنون به دلیل مستقل بودن سایر شروط پذیرش عملیاتی است: Phase B هنوز طبق DB-DES-047 آماده نیست؛ schema snapshot qualification، data invariant coverage، runtime capability profile و authorization gates تکمیل/تأیید نشده‌اند. یافتن source prefix، هیچ‌یک از این شروط را جایگزین نمی‌کند.

هیچ v29 تخصیص یا اجرا نمی‌شود تا Preflight و authorization مستقل طبق Registry/Recovery policy کامل و مالک صریحاً اجرای آن را مجاز کند. استفاده عادی از برنامه و داده‌های ثبت‌شده همچنان مسدود نیست.
