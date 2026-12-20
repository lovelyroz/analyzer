# DB-DES-051 — Migration Transaction Executor Hardening

**Date:** 2026-12-21  
**Status:** IMPLEMENTATION COMMITTED — CI RESULT PENDING AT DOCUMENT CREATION  
**Scope:** `src/migrations/runner.py::_execute_connection_migration` and disposable-SQLite tests in `src/tests/test_migration_connection_transactions.py`.

## 1. Scope and safety boundary

This implementation follows the bounded authorization to harden the connection-native transaction executor and its tests. It does not change migration identities, migration numbers, the history validator, the historical-v9 prefix policy, the `legacy_baseline` adoption branch, ORM models, schema definitions, operational databases, or financial data.

The unresolved DB-DES-050/DB-DES-033 lineage-policy conflict remains open. In particular, no existing `schema_migrations` row is rewritten, and no claim is made that the historical-v9 v1–v8 prefix has been independently proven.

## 2. Executor changes

The executor now:

1. documents the SQLAlchemy logical transaction boundary and the single physical SQLite `BEGIN IMMEDIATE` start;
2. verifies that SQLite reports an active DBAPI transaction after `BEGIN IMMEDIATE`;
3. retains one checked-out SQLAlchemy/DBAPI connection for the migration callback and matching ledger insert;
4. distinguishes a commit exception as `MIGRATION_COMMIT_OUTCOME_UNKNOWN`, invalidates the connection, and instructs the operator to inspect `schema_migrations` before retrying;
5. reads the original `PRAGMA foreign_keys`, disables it outside the transaction when requested, and verifies that the disabled state took effect;
6. restores the original foreign-key setting after the transaction and reads it back to verify restoration;
7. invalidates the DBAPI connection if restoration cannot be completed or verified, preventing a connection with uncertain PRAGMA state from returning to the pool;
8. preserves the primary migration exception when rollback/PRAGMA cleanup also fails, adding cleanup details rather than silently replacing the primary error;
9. reports a distinct `MIGRATION_COMMITTED_CLEANUP_FAILED` condition when the migration and ledger have committed but PRAGMA restoration failed. This is intentionally not reported as a rollback.

## 3. Added disposable-SQLite coverage

The transaction test module adds coverage for:

- failure of the ledger insert after migration DDL, asserting that both DDL and ledger effects roll back;
- exactly one observed `BEGIN IMMEDIATE` and active DBAPI transaction state inside the callback;
- foreign keys disabled during a migration and restored after successful commit;
- foreign keys restored after callback failure and transaction rollback;
- failed PRAGMA restoration after commit, asserting connection invalidation, committed DDL/ledger state, and a fresh pooled connection with foreign keys enabled.

All tests use temporary SQLite files under pytest's `tmp_path`. No `tehran_stock.db`, production backup, or copied operational data is used.

## 4. Verification boundary

The commits were pushed to `master`. GitHub Actions workflow `Tests` was observed running the repository's full `pytest src/tests -v` suite at the time this document was authored. Its final conclusion was not yet available at document creation; this document must be amended with the observed result before treating CI verification as complete.

No local test suite or owner database was executed by the assistant. The owner should still pull the commits and run the project's normal local suite in their own environment if they require local-environment confirmation.

## 5. Explicit non-actions

- No migration number was allocated and no new migration was added.
- No logical migration registry was introduced.
- No lineage history or baseline-adoption policy was changed.
- No ORM, schema, trigger, catalog, approval, operational data, or operational database was changed.
- No Stage 7 task/status or acceptance percentage was changed.

## 6. Commits

- Runner hardening: `48f86ac0d5c06da8b176b1e75dd0b513199e73bf`.
- Adversarial transaction tests: `7ee729c7b6897af36e88af798ce44f41a15633af`.

## 7. CI result — full suite

GitHub Actions run `50680315250` (workflow run 3891, commit `7ee729c7b6897af36e88af798ce44f41a15633af`) completed with conclusion **failure**:

```text
43 failed, 2733 passed, 45 errors in 46.18s
```

All five tests added in this changeset passed in that full run:

- `test_connection_migration_rolls_back_when_ledger_insert_fails`
- `test_sqlite_migration_uses_one_begin_immediate_and_active_dbapi_transaction`
- `test_foreign_keys_are_disabled_for_migration_and_restored_after_commit`
- `test_foreign_keys_are_restored_after_callback_failure`
- `test_foreign_key_restore_failure_invalidates_connection_after_commit`

The wider suite failure is not a clean pass. The observed failure groups include numerous stale migration-head assertions expecting clean v26 / historical-v9 v27 while current source returns clean v27 / historical-v9 v28, plus company-registration/readiness fixture failures in tests outside the changed files. Because no baseline run of the parent commit was executed, these are classified as **out-of-scope failures observed in CI**, not formally proven pre-existing failures. The transaction-focused tests themselves passed in the full run.

The next validation should be a baseline comparison or separately targeted run once CI supports selecting the transaction test module. Do not mark the repository's full CI green based on this result.

