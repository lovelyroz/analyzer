# DB-DES-050 — Current MigrationRunner Phase-0 Reconciliation

**Date:** 2026-12-21  
**Status:** READ-ONLY SOURCE AUDIT — no implementation or operational database authorization.  
**Scope:** Current `src/migrations/runner.py`, both migration lineages, connection transaction executor, exact-prefix validation and implications for the next Semantic Mapping migration.

## 1. Purpose

Earlier DB-DES-028/029/030/031/032 records describe earlier snapshots of the migration runner. The current master source has advanced materially since those snapshots. This note reconciles the actual current source so that the next Semantic Mapping design does not allocate migration numbers from a stale baseline or claim incomplete transaction guarantees.

Source reviewed: current master `src/migrations/runner.py` and `src/tests/test_migration_connection_transactions.py`. This was a GitHub source inspection only. No local test, migration, SQLite database, backup, or runtime was executed by the assistant.

## 2. Current physical migration heads

The current source defines these exact lineages:

### 2.1 Clean-install lineage

- Physical versions: **1–27**.
- Terminal migration: v27 `historical_share_effective_dates_before_onboarding`.
- First unused physical version: **28**.

### 2.2 Historical-v9 recovery lineage

- v9 marker: `codal_excel_source_metadata`.
- Physical versions: **1–28**, with the legacy-v9 continuation beginning at v10.
- Terminal migration: v28 `historical_share_effective_dates_before_onboarding_after_legacy_v9`.
- First unused physical version: **29**.

The owner-reported operational database is on the historical-v9 lineage and the owner confirmed that the local runner completed at v28. This report does not independently inspect that local database.

**Allocation consequence:** any future shared logical migration must be assigned clean v28 / historical-v9 v29, not clean v20 / historical-v9 v21 as stated in the older DB-DES-028 estimate. No new migration number is allocated by this audit.

## 3. Connection-native conversion status

Every migration returned by both current source functions — `_migration_list()` and `_legacy_v9_recovery_migration_list()` — supplies `apply_connection`. Current lists contain no Engine-only migration callback. The current source therefore supersedes the older DB-DES-029 §10 statement that clean v9–19 and historical-v9 v10–20 remain Engine-bound.

The current `Migration` dataclass still retains the optional legacy `apply: Callable[[Engine], None]` field, and `MigrationRunner.upgrade()` still contains an Engine-callback fallback branch. That fallback is not used by the current two migration lists, but it remains part of the runner surface and should be removed or explicitly fenced when the logical registry is introduced.

## 4. Current transaction executor — remaining issues

The current `_execute_connection_migration()`:
- checks out one SQLAlchemy Connection;
- captures the DBAPI connection;
- for PRAGMA-sensitive migrations, reads and sets `PRAGMA foreign_keys` before transaction start;
- creates a SQLAlchemy transaction, then issues SQLite `BEGIN IMMEDIATE`;
- invokes the connection-native migration callback;
- inserts the matching `schema_migrations` row using that same Connection;
- commits the transaction once;
- restores the original FK PRAGMA in `finally`.

This is a significant improvement over the older Engine-owned callback path. However, source inspection does **not** close the full transaction contract:

1. **Transaction-start compatibility:** the combination of SQLAlchemy `connection.begin()` and explicit `BEGIN IMMEDIATE` is not proven across the project's supported Python/sqlite3/SQLAlchemy runtime matrix. The existing test module does not instrument the physical BEGIN count or SQLAlchemy/DBAPI state transition.
2. **PRAGMA restore failure:** if restoration in `finally` raises after a successful commit, the executor does not explicitly invalidate/discard the DBAPI connection or return a typed committed-but-cleanup-failed state. A caller could receive an exception even though the migration and ledger row have committed.
3. **PRAGMA verification:** the executor sets the original value back but does not read it back and assert equality.
4. **Failure precedence:** a PRAGMA restoration error can mask the original migration exception. The original exception and cleanup failure should both remain observable.
5. **Adversarial coverage:** the current `test_migration_connection_transactions.py` contains two synthetic tests: rollback after injected DDL failure, and successful DDL+ledger insertion on one checkout. It does not cover failure after history insertion, exact BEGIN behavior, FK PRAGMA success/failure/restore, connection invalidation, pool reuse, or ambiguous commit handling.

Accordingly, do not describe the transaction executor as fully hardened or the full DB-DES-029 acceptance matrix as passed.

## 5. Exact-prefix validation and lineage-policy mismatch

The current `_validate_migration_history_prefix()` checks:
- contiguous version numbers from 1 through MAX;
- exact version/name pairs against the selected branch;
- the special `legacy_baseline` marker only when a pre-existing schema is detected.

This supersedes the old claim that the validator only checked present post-v9 names.

A remaining mismatch exists between current code and DB-DES-033:
- for historical-v9, the validator builds expected v1–v8 names from the clean-install migration list;
- DB-DES-033 explicitly says historical-v9 v1–v8 names are not proven by current source-control archaeology and must not be copied from clean lineage or guessed;
- current code therefore validates a legacy-v9 prefix more permissively than the later recovery policy allows.

This audit does not retroactively invalidate the owner's already completed v28 migration or assert that the local ledger is corrupt. It identifies a future-upgrade policy gap. Before another migration is added to the historical-v9 path, the project must either supply a genuine historical v1–v8 artifact/manifest or define a separately approved, evidence-backed adoption/recovery contract for the existing deployed lineage. Do not silently rewrite the owner's migration history.

The automatic `legacy_baseline` adoption branch also remains in `upgrade()`, although DB-DES-033's later policy says ordinary upgrade should stop on schema-without-history and use controlled recovery instead. This path requires explicit reconciliation before being considered safe.

## 6. Logical migration registry and next version mapping

No stable logical migration registry is present. The two physical lists duplicate names and callbacks with different version numbers and suffixes. The next design should map a single immutable logical identity to:
- clean physical version 28 and its exact clean name;
- historical-v9 physical version 29 and its exact legacy name.

The registry must not renumber or rewrite any existing history. It should reject missing/duplicate branch mappings and prove that the selected physical migration is the next exact prefix extension.

## 7. Recommended bounded next work

Before implementing Semantic Mapping tables or rebuilding HeaderBinding/ColumnSlot:

1. Resolve the legacy-v9 prefix evidence/policy and the automatic legacy-baseline adoption conflict.
2. Harden the transaction executor: one documented transaction-start mechanism, PRAGMA readback, connection invalidation on restore failure, and explicit committed/unknown outcome handling.
3. Add disposable-SQLite tests for failure after DDL, after data copy, after ledger insert, PRAGMA restore failure, pool reuse, and exact DBAPI connection/transaction identity.
4. Add the stable logical migration registry with clean v28 / historical-v9 v29 mapping.
5. Only then freeze the first Semantic Mapping migration dependency order and table rebuild plan.

All test fixtures must use temporary SQLite files. Do not use `tehran_stock.db`, the owner's operational DB, or any copied production data in automated tests.

## 8. Non-actions and evidence boundary

- No source code, ORM, migration, trigger, DDL, catalog, approval, data or database was changed.
- No tests or scripts were run by the assistant.
- No local operational database was opened, inspected, backed up or modified.
- No Task status, acceptance percentage, or workbook-ingestion readiness was changed.
- Stage 7 remains outside scope and untouched.

## 9. Source references

- `src/migrations/runner.py` — `_migration_list`, `_legacy_v9_recovery_migration_list`, `_validate_migration_history_prefix`, `_execute_connection_migration`, `MigrationRunner.upgrade`.
- `src/tests/test_migration_connection_transactions.py` — current two synthetic transaction tests.
- DB-DES-028 through DB-DES-033 — prior implementation estimate, transaction contract, lineage archaeology and recovery policy.
