# DB-DES-029 — Migration transaction contract and per-migration connection audit

Date: 2026-12-16  
Status: IMPLEMENTATION DESIGN / SOURCE AUDIT — NOT EXECUTED

## 1. Purpose

Define the safe transaction boundary required before adding the next semantic-mapping migrations. The required invariant is:

> For each physical migration, its schema/data changes and exactly one matching `schema_migrations` row are committed on the same database connection and in the same recoverable transaction. If the migration fails before commit, neither the schema changes nor its ledger row may remain committed.

This is a source-level design. No operational database was opened, no migration was executed, and no tests were run in this work.

## 2. Current runner behavior

Current source: `src/migrations/runner.py`.

`Migration.apply` is typed as `Callable[[Engine], None]`. `MigrationRunner.upgrade()` calls `migration.apply(self.engine)` and only afterwards opens a separate `engine.begin()` to insert the history row. That is not an atomic unit.

The migration functions do not share a single connection contract. They use a mixture of:
- `Base.metadata.create_all(bind=engine)` and `LegacyForecastBase.metadata.create_all(bind=engine)`;
- one or more independent `engine.connect()` / `engine.begin()` scopes;
- helpers such as `_add_column_if_missing(engine, ...)` that open their own transactions;
- raw DBAPI access through `engine.raw_connection()`;
- SQLite `BEGIN IMMEDIATE` inside selected migration-owned transactions.

Wrapping the existing call in an outer `engine.begin()` would not solve this: inner Engine operations may check out other physical connections, while nested `begin()` on a Connection is not a general replacement for those Engine scopes.

## 3. Source inventory by migration

| Clean physical version | Historical-v9 physical version | Logical migration | Current transaction pattern | Required conversion |
|---:|---:|---|---|---|
| 1 | pre-existing v1–8 prefix | baseline_schema | Metadata create_all bound to Engine | Bind all DDL to runner-owned Connection |
| 2 | pre-existing v1–8 prefix | mapping_and_derived_schema | Repeated helper-owned transactions plus metadata create_all | Connection-aware column helper and create_all |
| 3 | pre-existing v1–8 prefix | normalized_fact_multi_source_provenance | Metadata create_all bound to Engine | Bind to runner-owned Connection |
| 4 | pre-existing v1–8 prefix | one_current_report_version | Separate read connection and write transaction | Preflight and index creation on same Connection |
| 5 | pre-existing v1–8 prefix | market_daily_jalali_components | Per-column helper transactions | Connection-aware helper |
| 6 | pre-existing v1–8 prefix | fx_rates_jalali_components | Per-column helper transactions | Connection-aware helper |
| 7 | pre-existing v1–8 prefix | forecast_version_repository | Legacy metadata create_all bound to Engine | Bind to runner-owned Connection |
| 8 | pre-existing v1–8 prefix | remove_forecast_output_persistence | Migration-owned transaction | Use runner-owned Connection; remove inner transaction |
| 9 | 10 | canonical_jalali_excel_writer | Multiple read/write connections, helper transactions, metadata create_all | Consolidate all preflight, DDL and data work on one Connection |
| 10 | 11 | market_fx_approval_scope_schema | One Engine transaction with explicit BEGIN IMMEDIATE | Use runner-owned Connection and preserve early write lock |
| 11 | 12 | canonical_share_history | Metadata create_all then a separate trigger transaction | Consolidate create_all and triggers |
| 12 | 13 | valid_jalali_and_derived_input_guards | Engine inspection then separate write transaction | Run preflight and DDL on runner-owned Connection |
| 13 | 14 | company_report_template_catalog | Explicit BEGIN IMMEDIATE inside Engine transaction | Move DDL and seed/preflight to runner-owned Connection |
| 14 | 15 | template_catalog_guard_hardening | Explicit BEGIN IMMEDIATE inside Engine transaction | Move to runner-owned Connection |
| 15 | 16 | template_catalog_mutation_hardening | Explicit BEGIN IMMEDIATE inside Engine transaction | Move to runner-owned Connection |
| 16 | 17 | canonical_value_conversion_policy | Column helper transaction then trigger transaction | Consolidate on runner-owned Connection |
| 17 | 18 | shared_bank_template_scope | Raw DBAPI connection, PRAGMA foreign_keys OFF, BEGIN IMMEDIATE, custom commit/rollback/restore | Dedicated PRAGMA-aware runner protocol; see §5 |
| 18 | 19 | forecast_output_persistence_removed_final | Dedicated connection, explicit BEGIN IMMEDIATE and custom commit/rollback | Reuse runner-owned Connection; no local commit |
| 19 | 20 | nullable_check_integrity_guards | Preflight plus trigger creation in Engine transaction | Move to runner-owned Connection |

The two lineages share logical migration identity but retain their existing physical version/name pairs. No historical version is renumbered.

## 4. Required API and transaction ownership

Target contract:

- `Migration.apply` accepts a SQLAlchemy `Connection`, not an `Engine`.
- `MigrationRunner.upgrade()` checks out one connection for one migration.
- The runner owns transaction begin, history insertion, commit and rollback.
- Migration functions and helpers must not call `Engine.connect()`, `Engine.begin()`, `Engine.raw_connection()`, `Connection.commit()` or `Connection.rollback()` to create independent transaction boundaries.
- All SQLAlchemy inspection and metadata DDL must be bound to that same Connection: `inspect(connection)`, `metadata.create_all(bind=connection, ...)`.
- The matching history row is inserted through that same Connection only after migration apply and postconditions succeed.
- Any exception before commit rolls back both migration effects and the history insert.
- The runner must not auto-repair a schema-ahead/ledger-behind state. It must stop and preserve evidence; recovery remains a separate explicit process.

For SQLite, the transaction must acquire its write reservation before migration preflight that could otherwise race with a writer. Where required, use a physical `BEGIN IMMEDIATE` on the checked-out DBAPI connection and coordinate SQLAlchemy transaction state explicitly; do not issue a second BEGIN from inside an already active transaction.

## 5. PRAGMA-sensitive migration 17/18

`_apply_shared_bank_template_scope()` is the exceptional migration. It rebuilds `company_table_template` while temporarily disabling SQLite foreign-key enforcement. SQLite does not allow changing `PRAGMA foreign_keys` in the middle of a transaction.

The final protocol must therefore be:

1. Check out the exact Connection that will execute the migration and insert the ledger row.
2. Read and record the original `PRAGMA foreign_keys` value before beginning a transaction.
3. Set `PRAGMA foreign_keys=OFF` on that same DBAPI connection, outside a transaction; verify it is OFF.
4. Start the physical `BEGIN IMMEDIATE` on that connection.
5. Execute the complete rebuild, object preservation, row equality checks, FK-delta check, and all migration postconditions on that connection.
6. Insert the exact historical-v9 or clean physical ledger row on that same connection, still inside the transaction.
7. Commit once.
8. Restore the original FK PRAGMA outside the transaction and verify the restored value.
9. Re-run read-only FK/integrity and ledger postconditions after restore.
10. If any step before commit fails, roll back and restore the original PRAGMA. If commit succeeds but PRAGMA restoration or post-commit verification fails, do not claim rollback: preserve the database and enter explicit recovery/stop handling. A committed migration plus failed connection cleanup is not safely reversible by pretending the transaction rolled back.

The runner must distinguish a transaction that has not committed from a post-commit connection-restoration failure. It must never insert a second history row or automatically retry this migration after an ambiguous commit outcome.

## 6. SQLite transaction semantics and connection setup

- A SQLAlchemy `Connection.begin()` alone is not sufficient evidence that the SQLite driver emitted a physical BEGIN before DDL under sqlite3 legacy transaction control.
- The implementation must explicitly control the physical transaction boundary for SQLite and test it using the actual DBAPI connection.
- PRAGMA-sensitive setup must occur before the physical transaction. Do not toggle `foreign_keys` after BEGIN.
- `foreign_key_check` is a diagnostic query and does not replace enabling FK enforcement for subsequent writes.
- Preserve the original per-connection FK setting, including when it was already OFF; do not assume it is always ON.
- Any connection event or engine-level FK initialization must be reconciled with migration 17's temporary OFF state. Do not introduce an event hook that silently re-enables FKs while the rebuild is in progress.
- The implementation must not change the configured application database URL, discover or switch database files, or open the owner's operational DB.

## 7. Required test matrix before considering the contract implemented

All tests use disposable SQLite files and are source additions only; the owner runs them locally.

1. For both Clean and Historical-v9, a migration that performs DDL and then raises leaves neither its schema effects nor its history row.
2. A successful migration commits its DDL and exact matching ledger row together.
3. A simulated failure immediately before commit rolls back both.
4. A simulated connection interruption/ambiguous commit is detected and does not trigger blind replay.
5. The runner uses one physical DBAPI connection for apply and ledger insert.
6. SQLite DDL is demonstrably inside the intended physical transaction, not merely a SQLAlchemy logical transaction.
7. Migration 17/18 restores FK PRAGMA to its original ON and OFF states in success and pre-commit failure cases.
8. Migration 17/18 preserves caller-created indexes/triggers, exact row values, and the pre-existing FK violation set; no new FK violations are introduced.
9. Existing migration 18/19 Forecast dependency checks remain on the same connection and rollback correctly.
10. Repeated `upgrade()` remains idempotent after a fully committed migration.
11. Exact-prefix validation rejects gaps, wrong names and mixed lineages before any schema change.
12. No test references the configured operational DB path; all use `tmp_path` disposable databases.

## 8. Implementation sequence

1. Introduce a runner-owned transaction executor and connection-based Migration type without changing migration behavior yet.
2. Convert connection-independent migrations and metadata helpers first (v1–8, 11, 13–16, 19/20).
3. Convert multi-connection preflight migrations (v4, v9, v10, v12, v16) and remove helper-owned transactions.
4. Convert the Forecast-removal migration to caller-owned transaction without local commit.
5. Implement the special FK-PRAGMA protocol for shared BANK scope rebuild last, with explicit state handling.
6. Add logical migration registry entries for each shared logical identity and its clean/historical physical pair.
7. Run the new transaction matrix and the existing lineage/integrity/rebuild suites locally by owner.
8. Only after owner evidence, append the exact trigger manifest and continue to HeaderBinding/ColumnSlot rebuild design.

Do not attempt a mechanical global replacement of `engine.begin()` with `connection.begin()`; it would create nested transaction errors and would not solve the raw-connection/PRAGMA boundary.

## 9. Current implementation state and non-actions

- Exact full-history prefix validation is implemented in `src/migrations/runner.py`; the owner reported `test_historical_v9_recovery_lineage.py`: 4 passed in 2.53s.
- The connection-owned atomic DDL/history contract described here is NOT implemented.
- Stable logical migration registry is NOT implemented.
- No migration, migration rehearsal, operational DB read/write, backup or restore was executed.
- No tests were run by the assistant. The only test evidence in this document is the owner-reported four-test result above.
- No Task acceptance status or percentage is changed by this design.
## 10. First implementation slice — connection-owned migrations 1–8 (2026-12-16)

The Clean lineage migrations 1–8 now use a connection-native callback contract:

- `Migration.apply_connection` accepts a SQLAlchemy `Connection`.
- The runner checks out one connection, begins a transaction, and on SQLite issues `BEGIN IMMEDIATE` so DDL participates in a physical transaction under sqlite3 legacy transaction control.
- The migration callback and matching `schema_migrations` insert execute on that same connection before one commit.
- Failures before commit roll back the transaction.
- Migrations 1–8 were converted: baseline schema, mapping/derived schema, normalized provenance, current ReportVersion index, Market Jalali components, FX Jalali components, Forecast repository, and removal of retired Forecast output persistence.
- A new test module covers rollback of DDL after an injected failure and commit of DDL plus ledger on one physical checkout.

Source commit: `723416009e66fab9c23081d41b1eb7fe27772fac`.  
Test source commit: `e6ecd432c70facc2ebe7ef355e3f9178181ffdec`; connection identity assertion correction: `a287b554698331e8e5353831b9a1988f1327b2b5`.

This is deliberately incremental. Clean migrations 9–19 and Historical-v9 migrations 10–20 still use the legacy Engine-owned callback and separate ledger transaction. The special shared BANK rebuild, Forecast removal finalization, and remaining preflight/DDL migrations have not been converted. The new tests have NOT been run by the assistant or owner yet.

