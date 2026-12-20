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
6. The owner has not supplied a read-only export of the local database's exact `schema_migrations` rows in this review. Therefore, the exact row contents of the owner database are not asserted here.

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
