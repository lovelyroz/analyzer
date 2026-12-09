# DB-DES-029 — SQLite Rebuild Engine and Migration Atomicity Contract

**Status:** DESIGN ONLY — NOT IMPLEMENTATION AUTHORIZATION  
**Date:** 2026-12-09  
**Scope:** SQLite schema migrations, controlled table rebuilds, migration-history integrity, and restart/failure behavior.  
**Depends on:** DB-DES-024, DB-DES-025, DB-DES-026, DB-DES-027, DB-DES-028.

## 1. Purpose and non-goals

This contract defines the minimum architecture required before a reusable SQLite table-rebuild facility or the semantic-mapping forward migrations may be implemented.

It addresses two coupled hazards:

1. A table rebuild can alter or lose dependent schema objects and referential relationships even when copied rows appear correct.
2. The current runner applies a migration and records its `schema_migrations` row in separate transactions. A process failure between those operations can leave schema changes committed while history still says the migration is pending.

The target is a migration execution unit in which the selected lineage, schema/data transformation, dependent-object reconstruction, postconditions, and migration-history insertion have one unambiguous commit outcome.

This document does **not** authorize changes to ORM models, migration code, triggers, data, or any operational database. It does not claim that the current runner already satisfies this contract. It does not prescribe a universal SQL generator that guesses arbitrary table definitions or dependencies.

## 2. Source-grounded current-state findings

The current `src/migrations/runner.py` establishes the following:

- `Migration.apply` is typed as `Callable[[Engine], None]`; migrations receive an Engine rather than a Runner-owned Connection.
- `MigrationRunner.upgrade()` calls `migration.apply(self.engine)` and then inserts the history row in a separate `engine.begin()` block. The schema operation and history record are therefore not one transaction.
- The runner selects clean-install versus legacy-v9 recovery by the recorded v9 name. It checks names of already-applied migrations from version 10 onward against the selected list, but does not yet validate the entire ordered history, all gaps, duplicates, or every pre-v9 name against a complete lineage manifest.
- `_sqlite_rebuild_rate_type_check` is deliberately limited to `fx_rates` and `fx_conversion_rules`; it refuses any other table that references the target. It copies the table columns, drops the original, renames the replacement, and recreates only captured explicit index/trigger SQL. It is not a general inbound-FK rebuild.
- `_apply_shared_bank_template_scope` uses a dedicated raw DBAPI connection, turns `PRAGMA foreign_keys` off before `BEGIN IMMEDIATE`, rebuilds one known root table, manually recreates known indexes/triggers, compares the post-rebuild FK violation set against the baseline, commits, and restores the original FK setting. This is a specialized migration implementation, not a reusable general facility.
- Several migration functions open their own `engine.begin()` blocks. Some also issue `BEGIN IMMEDIATE` inside those blocks. A connection-owned transaction API therefore requires a deliberate migration-interface refactor; simply wrapping existing Engine-based functions in another transaction is unsafe and may create nested/independent transaction behavior.

These are source observations, not live-database findings. No operational database was inspected.

## 3. Design principles

1. **Runner owns the connection and transaction.** A migration must not independently open another Engine connection for schema/data work.
2. **History is part of the migration transaction.** A migration is either wholly committed with its history row or wholly rolled back without it.
3. **Lineage is explicit.** Physical version integers are meaningful only together with the exact lineage identity and migration name.
4. **Rebuild is manifest-driven.** Every table rebuild declares its source/target schema, copy mapping, dependencies, and acceptance checks. No generic inference from ORM metadata alone.
5. **Fail closed.** Unknown schema, unknown history, unexpected objects, unclassified FK violations, or failed postconditions stop before commit.
6. **Preserve user data and historical meaning.** No silent coercion, inferred values, deletion of unknown rows, or rewriting of old migration history.
7. **No blind retry after ambiguous outcomes.** A database that cannot be proven to be at a known pre- or post-migration state is quarantined for explicit recovery.
8. **SQLite-specific mechanics are explicit.** Connection-scoped PRAGMAs, transaction start, DDL behavior, and FK validation are part of the contract, not incidental implementation details.

## 4. Migration identity and complete history validation

### 4.1 Logical identity

Every migration must have a stable logical identifier independent of its physical integer, for example:

- `template_binding_column_slot_worksheet_scope_v1`
- `semantic_mapping_catalog_v1`

The logical identifier is a design requirement for future runner metadata or a deterministic lineage manifest. Existing `schema_migrations(version, name, applied_at)` rows must not be rewritten to retrofit identifiers.

### 4.2 Known physical lineages

The currently documented lineages remain distinct:

| Logical operation | Clean-install | Legacy-v9 recovery |
|---|---:|---:|
| Template Catalog | 13 | 14 |
| Catalog guard hardening | 14 | 15 |
| Catalog mutation hardening | 15 | 16 |
| Canonical value-conversion policy | 16 | 17 |
| Shared BANK template scope | 17 | 18 |
| First future continuation | 18 | 19 |

The next semantic-mapping migrations must use the physical continuation appropriate to the selected lineage. A version number alone must never select a migration.

### 4.3 Required validation before any new migration

The Runner must read the complete history ordered by version and validate:

- exactly one row per version (the PK should enforce this, but preflight still verifies schema compatibility);
- versions form the exact permitted sequence for the selected lineage, with only explicitly documented legacy baseline exceptions;
- every recorded `(version,name)` pair matches the selected manifest;
- no unexpected version, duplicate logical operation, unknown name, mixed-lineage name, gap, or out-of-order legacy condition exists;
- the v9 identity is recognized before selecting a post-v9 lineage;
- the current schema fingerprint/inventory is compatible with the last recorded migration boundary.

Do not use `MAX(version)` as a substitute for validating all rows. Do not infer a lineage from whichever migration name happens to be largest. Do not repair a history gap by inserting a guessed row.

The known `legacy_baseline` adoption case must remain an explicit, narrowly scoped exception with its own schema preconditions; it must not become a general mechanism for accepting missing history.

## 5. Runner-owned atomic migration unit

### 5.1 Required execution shape

The target API is conceptually:

- `Migration.apply(connection, context)`
- `MigrationRunner` owns the Connection, lineage selection, transaction, and history insertion.
- `context` carries immutable migration identity and declared execution capabilities; it does not permit a migration to open an independent connection.

For a normal transactional migration, the required unit is:

1. Acquire one dedicated connection.
2. Validate lineage/history and migration preconditions.
3. Begin one explicit write transaction (the SQLite implementation must use a deliberate `BEGIN IMMEDIATE` strategy where required).
4. Execute all DDL, data transformations, index/trigger creation, and migration postconditions through that same connection.
5. Insert the exact `schema_migrations` row through that same connection.
6. Commit once.
7. Release the connection.

Any exception before commit rolls back both schema/data changes and the history insertion.

### 5.2 No independent Engine transactions inside migrations

A migration in the new API must not call:

- `engine.begin()`;
- `engine.connect()` to perform part of the same migration;
- `engine.raw_connection()` to create a second connection;
- a helper that silently opens its own connection.

Connection-scoped helpers receive the caller's Connection or the same DBAPI connection explicitly. A migration may use read-only metadata helpers only if they are bound to that same connection and do not start independent transactions.

The existing migrations are not compatible with this contract merely by changing the function annotation. Their transaction boundaries must be individually refactored and reviewed. No such refactor is authorized by this design document.

### 5.3 Transaction API and SQLAlchemy boundary

The implementation must choose and document one supported SQLAlchemy/SQLite transaction-control pattern. It must not mix an already-active SQLAlchemy transaction with a second raw `BEGIN` statement.

In particular, issuing `BEGIN IMMEDIATE` after an SQLAlchemy transaction has already emitted a DBAPI BEGIN can fail with a nested-transaction error. Conversely, relying on implicit/legacy sqlite3 transaction behavior without a tested contract is unacceptable.

The implementation design must specify:

- how the SQLAlchemy Connection is acquired;
- how `BEGIN IMMEDIATE` is issued exactly once;
- how SQLAlchemy's transaction state tracks the DBAPI transaction;
- how commit/rollback is performed;
- how connection invalidation and process interruption are handled;
- which SQLAlchemy and sqlite3 versions are supported.

Do not claim that the current `with engine.begin()` plus `BEGIN IMMEDIATE` pattern is universally safe. It requires an explicit, version-tested transaction-control design.

### 5.4 Atomicity boundary

For the supported transactional migrations, all of the following belong to the same transaction:

- target table creation;
- source data copy/backfill;
- source table replacement/drop;
- index creation;
- trigger drop/recreation;
- migration-specific validation;
- final FK check;
- history-row insertion.

A migration must not commit internally. A migration that cannot meet this atomicity boundary must be classified as a separately designed exceptional protocol and must not be run through the ordinary migration path.

## 6. SQLite foreign-key PRAGMA protocol

### 6.1 Connection scope

`PRAGMA foreign_keys` is connection-scoped. It must be read, changed, and restored on the exact DBAPI connection used for the rebuild. Setting it on one pooled connection and performing DDL on another is invalid.

### 6.2 Timing

SQLite does not allow changing `PRAGMA foreign_keys` while a transaction is active; an attempted change does not provide the intended enforcement transition. Therefore:

- read the original setting before starting the migration transaction;
- if the declared rebuild plan requires FK enforcement to be disabled, set it before beginning the transaction;
- verify the resulting setting before proceeding;
- begin the transaction on that same connection;
- never toggle it mid-transaction;
- after commit or rollback, restore the original setting on the same connection and verify restoration before returning the connection to the pool.

If restoration fails, invalidate/discard the connection rather than returning a connection with unknown FK behavior to the pool.

### 6.3 Prefer FK-on rebuilds where feasible

A rebuild plan must first assess whether it can be performed with foreign-key enforcement enabled. Do not disable FKs by default.

If inbound references or SQLite's table-replacement mechanics make FK-off necessary, the migration manifest must declare why, identify all affected references, and include explicit pre/post FK validation. `PRAGMA defer_foreign_keys` is not a general substitute for this protocol and must not be assumed to make arbitrary DROP/rename sequences safe.

### 6.4 Baseline and post-rebuild FK violations

Capture a deterministic baseline `PRAGMA foreign_key_check` result before structural changes, represented with enough information to compare table, rowid, parent table, and FK identifier. After reconstruction, run the same check.

For a database with historical violations, the migration may proceed only if:
- the baseline is captured and classified;
- no new violation appears;
- no baseline violation disappears or changes identity unexpectedly unless the migration explicitly repairs it under a separately approved data policy;
- all references affected by the target rebuild are independently validated.

Set subtraction of raw tuples is necessary but not sufficient if table renames change reported table names or rowids. The manifest must define stable comparison semantics for the specific rebuild. Unknown or unclassifiable differences are a hard stop.

A clean database must end with an empty FK-check result.

## 7. Rebuild manifest: required per-table declaration

The facility is reusable at the mechanics level, but every rebuild remains explicitly specified. A rebuild manifest must contain:

1. **Identity:** migration logical ID, lineage(s), target table, source schema fingerprint, expected target schema fingerprint, and reserved shadow name.
2. **Preconditions:** required source columns, table SQL, expected PK/unique keys, row-count bounds if applicable, and data invariants.
3. **Inbound references:** every table and FK that references the target, including composite columns, actions, and deferred status.
4. **Outbound references:** every FK declared by the target and its parent keys/actions.
5. **Schema objects:** explicit indexes, partial indexes, triggers attached to the target, triggers on other tables that reference it, and views or other schema SQL that depend on it.
6. **Copy mapping:** ordered destination columns and explicit source expressions/defaults for every destination column. No `SELECT *` and no implicit reliance on column order.
7. **Data semantics:** deterministic backfill rules, NULL policy, default policy, type conversion policy, and explicit handling of rows that cannot be mapped.
8. **Sequence behavior:** whether the table uses AUTOINCREMENT and the expected `sqlite_sequence` behavior.
9. **Reconstruction plan:** exact create/copy/validate/swap sequence and ordered recreation of dependent objects.
10. **Postconditions:** row/key equality or approved transformation proof, FK checks, uniqueness checks, trigger inventory equality, schema fingerprint, and migration-history row.
11. **Failure policy:** rollback expectations, reserved-name collision behavior, and recovery/stop instructions.

A generic engine may validate and execute this manifest. It must not synthesize missing pieces by guessing.

## 8. Schema-object dependency inventory

Before a rebuild, inspect the actual database schema on the migration connection, not only ORM metadata or source migration text.

At minimum inventory:

- `sqlite_master` table/index/trigger/view entries and their SQL;
- `PRAGMA table_xinfo` (not only table_info) for columns, including hidden/generated columns where supported;
- `PRAGMA index_list` and `PRAGMA index_xinfo`;
- `PRAGMA foreign_key_list` for the target and every table that references it;
- `PRAGMA table_list` where supported, to identify virtual/shadow table situations;
- `sqlite_sequence` when AUTOINCREMENT applies;
- views and triggers whose SQL refers to the target or to objects being replaced.

The inventory must distinguish:
- objects attached to the target table;
- objects attached elsewhere but referencing the target;
- objects with explicit dependencies on other objects being rebuilt;
- application-level dependencies not represented in SQLite schema SQL.

SQLite does not expose a complete dependency graph for arbitrary SQL expressions. Text search of SQL definitions is only a candidate discovery aid, not proof of dependency absence. If a view, trigger, virtual table, generated expression, or extension dependency cannot be classified safely, stop and require an explicit migration-specific treatment.

Preserve caller-created indexes/triggers only when their SQL and semantics are compatible with the target schema. If a caller-created object cannot be recreated unchanged, do not silently drop or rewrite it; stop for an explicit compatibility decision.

## 9. Deterministic table rebuild sequence

The following is a required planning sequence, not a universal executable recipe. Exact ordering must be validated against the target's inbound FK graph and SQLite version.

### Phase A — preflight, before destructive DDL

1. Confirm selected lineage and exact pending migration identity.
2. Verify the source table's normalized DDL against the expected source contract.
3. Inventory all inbound/outbound FKs and schema objects.
4. Confirm the reserved shadow name is absent from all relevant SQLite namespaces.
5. Validate source data against the destination constraints before copying.
6. Record row count, primary-key set, unique-key sets, AUTOINCREMENT sequence, schema-object definitions, and FK baseline.
7. Verify all dependent trigger/view definitions can be reconstructed.
8. Confirm backup/recovery policy for the operational deployment; the migration itself must not silently create an unmanaged backup file.

### Phase B — transactional reconstruction

1. Apply the declared connection-level FK mode before transaction start.
2. Begin the single migration transaction.
3. Drop only the explicitly listed dependent triggers/views that must be removed to avoid invalid intermediate references. Record their exact definitions in the migration manifest/source, not as an opaque runtime cache alone.
4. Create the shadow table using explicit target DDL, including column types, nullability, defaults, CHECK constraints, collations, generated-column semantics where supported, PK/UNIQUE constraints, and outbound FKs.
5. Copy rows with an explicit ordered column list and explicit expressions.
6. Validate copied row count and key/value equivalence before touching the original table.
7. Reconcile AUTOINCREMENT state where required; never assume copying max IDs alone preserves the prior sequence high-water mark.
8. Perform the declared swap using the migration-specific FK-safe sequence. The implementation must account for SQLite's ALTER TABLE rename behavior and how inbound FK declarations are rewritten. Do not assume that renaming the old table aside and renaming the shadow table into place is equivalent to dropping/replacing the original.
9. Recreate indexes and triggers in dependency order, including cross-table triggers. Recreate views only after all referenced objects exist.
10. Run all postconditions and FK checks.
11. Insert the migration-history row.
12. Commit once.

### Phase C — after transaction

1. Restore the connection's original FK PRAGMA setting and verify it.
2. Return the connection to the pool only if its transaction and PRAGMA state are known.
3. Emit a concise migration result including logical identity, physical lineage/version, and verified postconditions.

If any phase before commit fails, rollback must restore the pre-migration schema/data/history state. If a failure occurs after commit but before the caller receives success, the next invocation must inspect and validate the complete history and post-schema state; it must not blindly reapply the migration.

## 10. Data and schema preservation requirements

For every rebuild, prove preservation or an explicitly approved transformation for:

- every primary key and composite key;
- every row, including rows with NULLs and unusual but valid values;
- all non-target columns and their exact values;
- type affinity and declared type;
- NOT NULL, DEFAULT, CHECK, UNIQUE and collation semantics;
- PK ordering and AUTOINCREMENT behavior;
- outbound FK targets, columns, ON UPDATE/DELETE actions and deferrability;
- inbound FK references and their parent-column targets;
- partial and expression indexes;
- attached and cross-table triggers;
- dependent views;
- any table-specific SQLite features in use.

Use explicit canonical serialization/hashing outside SQLite when a cryptographic digest is required. Core SQLite does not provide a guaranteed built-in SHA-256 function. A hash is supplementary evidence, not a replacement for key-set, row-count, constraint, and semantic validation.

Do not rely solely on row counts: a delete plus duplicate insert can preserve count. Do not rely solely on a digest without a stable serialization definition. For small/medium migration tables, exact ordered key/value comparison may be preferable; for larger tables, use deterministic chunked comparison with documented ordering and serialization.

## 11. Failure, restart, and recovery states

### 11.1 Supported ordinary outcomes

- **Preflight rejected:** no schema/data/history mutation occurred.
- **Transactional failure before commit:** transaction rolled back; old schema/data and absent history row remain.
- **Committed success:** new schema/data and exact history row are both present.
- **Commit outcome uncertain to caller:** reopen a fresh connection and validate complete lineage history plus migration-specific postconditions. If both prove committed, report already applied; if both prove not applied and the old schema is intact, a controlled retry may be considered. Any mixed/ambiguous state is a hard stop.

### 11.2 Forbidden recovery behavior

- Blindly rerunning a migration after a schema-applied/history-missing state.
- Manually inserting a missing `schema_migrations` row to silence the runner.
- Deleting or editing historical migration rows.
- Treating `IF NOT EXISTS` as proof that a partially applied migration is safe to resume.
- Dropping an unexpected shadow table or object without proving its ownership and state.
- Continuing when schema and history disagree.

### 11.3 Exceptional non-transactional work

If a future migration includes an operation that SQLite cannot roll back transactionally, it must not be mixed into the ordinary atomic migration path. It requires a separately approved journaled protocol with durable phases, idempotent phase markers, backup/restore evidence, crash injection acceptance, and operator recovery instructions. No such exception is currently authorized.

## 12. Runner refactor requirements

Before the semantic-mapping migrations are implemented, the runner must be refactored to:

1. Represent both physical lineages explicitly and validate the complete ordered history.
2. Introduce stable logical migration identities without rewriting historical rows.
3. Pass a Runner-owned Connection and immutable migration context to each new migration.
4. Ensure each migration performs no independent connection/transaction work.
5. Insert the migration history row within the same transaction as schema/data work.
6. Provide a dedicated, documented SQLite transaction-start strategy compatible with SQLAlchemy's transaction state and `BEGIN IMMEDIATE`.
7. Provide connection-scoped FK PRAGMA handling, restoration, and pool invalidation on restoration failure.
8. Support migration-specific preflight/postcondition hooks within the same connection.
9. Fail closed on unknown history, schema drift, unexpected shadow names, unclassified schema objects, or incomplete postconditions.
10. Keep legacy migration behavior frozen; any conversion to the new API must preserve the exact existing lineage semantics and be separately reviewed.

The refactor itself should be split into an independently testable runner change before introducing the semantic-mapping table rebuilds. Do not combine runner architecture changes and a large semantic data migration into one opaque release.

## 13. Application to DB-DES-028

For the planned `TemplateHeaderBinding` and `TemplateColumnSlot` rebuilds:

- the two target tables must have separate explicit manifests, even if a single logical migration coordinates them;
- `worksheet_id` backfill must derive only from the owning `TemplateLayoutNode` and must prove exactly one owner row for every source row;
- HeaderBinding owner and source-node relationships must be validated against the same worksheet and template version, including direct-parent semantics for INHERIT;
- ColumnSlot's new composite candidate key and FK must be validated without altering existing node-scoped uniqueness;
- all attached triggers and the cross-table dependent triggers identified in DB-DES-028 must be dropped/recreated in a declared order;
- `TemplateNodeRange`, `TemplateHeaderCell`, and `TemplateExtractionSpan` must not gain redundant worksheet columns under the current V1 decision;
- existing trigger SQL must be captured from the actual database and compared with the expected source definition before replacement;
- pre/post row/key equality, exact worksheet ownership, FK baseline comparison, and trigger inventory must all pass before history insertion.

The migration must not begin if the live schema's trigger inventory differs from the known migration lineage in a way that cannot be explained. Source-code inventory alone is not sufficient evidence of the operational database state.

## 14. Acceptance matrix for future implementation

| ID | Acceptance condition | Required evidence |
|---|---|---|
| M29-01 | Full history validation | clean and legacy lineage fixtures; unknown name, gap, mixed lineage, duplicate and out-of-order cases rejected |
| M29-02 | Atomic schema + history | forced failure after DDL, after copy, after trigger recreation, and before history insert leaves old schema/data/history intact |
| M29-03 | Commit uncertainty handling | reopen-and-verify distinguishes committed from rolled-back state; ambiguous state hard-stops |
| M29-04 | Connection ownership | instrumentation proves one DBAPI connection for PRAGMA, DDL, copy, checks and history |
| M29-05 | FK PRAGMA discipline | FK setting changed only before transaction; restored after commit/rollback; failed restoration invalidates connection |
| M29-06 | Inbound/outbound FK preservation | composite and action-specific fixtures pass; no new violations; clean DB ends with none |
| M29-07 | Schema-object preservation | indexes, partial/expression indexes, triggers and views match declared expected inventory |
| M29-08 | Data preservation | exact key/value comparison, row count, sequence and approved transformation checks |
| M29-09 | Shadow collision safety | unexpected reserved object causes stop without deletion |
| M29-10 | Existing specialized migrations | FX and shared BANK migrations retain their behavior and historical lineage on supported fixtures |
| M29-11 | DB-DES-028 target rebuild | worksheet ownership, OWN/INHERIT, spans and all dependent trigger guards preserved |
| M29-12 | No operational side effects | migration tests use disposable fixtures; production/active DB is never used for acceptance testing |

Tests for this matrix must include process/crash simulation where feasible, not only Python exceptions. The implementation agent must not claim crash safety solely from unit tests that raise an exception in-process.

## 15. Implementation sequence and stop gates

1. **Read-only preflight specification:** finalize lineage fixtures and schema-object inventory format.
2. **Runner transaction architecture:** implement and test connection ownership, history atomicity, and failure handling independently of semantic mapping.
3. **Migration API adaptation:** refactor migrations in controlled batches; verify each lineage on disposable databases.
4. **Reusable rebuild executor:** implement only the mechanics described by explicit manifests; do not add heuristic schema inference.
5. **DB-DES-028 migration:** implement HeaderBinding/ColumnSlot rebuild only after live preflight, trigger inventory, and runner gates pass.
6. **Semantic mapping migrations:** proceed in DB-DES-024's staged order only after the preceding gates are closed.

A failure at any gate blocks downstream migrations. No schema or operational database change is authorized by DB-DES-029.

## 16. Explicit status and boundaries

- DB-DES-029 is a design contract only.
- No ORM, Python migration, runner, trigger, schema, seed, approval, source data, or operational database was changed.
- No tests, scripts, database commands, or migrations were executed.
- No cryptographic digest was computed for operational data.
- Stage 7 files and tasks were not touched.
- Database Task 033 remains 6/8 (75%); weighted Database progress remains 65%. This design work does not satisfy the pending workbook fingerprint/reference-workbook acceptance criteria.
- Next step: a read-only reconciliation of this contract against the exact SQLAlchemy/SQLite transaction APIs and the current migration functions, followed by a separately scoped authorization before any runner implementation.
