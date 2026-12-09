# DB-DES-030 — SQLAlchemy/SQLite Transaction API Reconciliation for the Migration Runner

**Status:** READ-ONLY SOURCE RECONCILIATION / DESIGN DECISION  
**Date:** 2026-12-09  
**Depends on:** DB-DES-024 through DB-DES-029  
**Scope:** `src/migrations/runner.py`, SQLAlchemy Connection/Engine transaction boundaries, sqlite3 PRAGMA behavior, and a safe refactor sequence.

## 1. Purpose

DB-DES-029 established the target contract for atomic migrations and controlled SQLite rebuilds. This addendum reconciles that contract with the current source implementation and identifies which parts are directly supported by SQLAlchemy/SQLite semantics, which are current implementation defects, and which require a version-pinned integration test before implementation.

This is a source-level design review. No test, Python command, migration, SQLite database, or application was executed.

## 2. Exact current API surface in `runner.py`

The current source declares:

```python
@dataclass(frozen=True)
class Migration:
    version: int
    name: str
    apply: Callable[[Engine], None]
```

The runner invokes `migration.apply(self.engine)`; only after that function returns does it open a new `engine.begin()` block and insert the `schema_migrations` row. Thus the migration operation and its history insertion are structurally separate.

The current functions also have materially different transaction behavior:

| Function / family | Current connection behavior | Atomicity implication |
|---|---|---|
| `_apply_baseline` | `Base.metadata.create_all(bind=engine)` | Uses Engine-level connection management; not Runner-owned transaction. |
| `_add_column_if_missing` | Inspects Engine, then opens its own `engine.begin()` for ALTER | Cannot participate in an outer Runner transaction; a migration can partially commit additive changes. |
| `_apply_mapping_and_derived_schema` | Calls helper repeatedly, then metadata create_all on Engine | Several independent transaction/connection boundaries. |
| `_apply_report_current_version_index` | Read via `engine.connect()`, then index creation in `engine.begin()` | Preflight and DDL are not protected by one write transaction. |
| `_apply_canonical_jalali_excel_schema` | Multiple independent connects/begins plus metadata create_all | Not a single atomic migration unit. |
| `_apply_market_fx_approval_scope_schema` | `engine.begin()`, then FX rebuild and additive DDL/triggers | FX rebuild shares this connection; however Runner history remains separate. |
| `_apply_canonical_share_history` | metadata create_all on Engine, then separate `engine.begin()` | Multiple boundaries. |
| `_apply_valid_jalali_and_derived_input_guards` | Preflight via Engine inspector; then `engine.begin()` for validation/indexes/triggers | Preflight can race with schema/data changes; Runner history separate. |
| `_apply_template_catalog_guard_hardening` | `engine.begin()`, then executes raw `BEGIN IMMEDIATE` as first SQL statement | Relies on SQLite driver transaction mode and SQLAlchemy begin-event behavior; not a portable nested-transaction pattern. |
| `_apply_template_catalog_mutation_hardening` | Same `engine.begin()` + first-statement `BEGIN IMMEDIATE` pattern | Same qualification. |
| `_apply_canonical_value_conversion_policy` | Calls `_add_column_if_missing` before a separate trigger transaction | Column addition may commit even if later trigger creation/history insertion fails. |
| `_apply_shared_bank_template_scope` | `engine.raw_connection()`; raw cursor, FK OFF, `BEGIN IMMEDIATE`, internal commit/rollback, own PRAGMA restoration | Bypasses SQLAlchemy Connection ownership and commits schema independently of Runner history. |

The above differences mean the migration API cannot be converted safely by changing only `Callable[[Engine], None]` to `Callable[[Connection], None]`. Each migration must be adapted so every schema inspection, validation, DDL statement, data copy, trigger operation, and metadata operation is bound to the supplied Connection.

## 3. Important qualification: SQLAlchemy transaction state vs SQLite BEGIN

SQLAlchemy 2.x tracks a logical `Connection` transaction. The SQLite DBAPI driver may, depending on Python/sqlite3 transaction-control mode and SQLAlchemy dialect configuration, defer emitting a physical `BEGIN` for some statement classes.

Consequently, two statements that look similar at the Python layer are not equivalent in every configuration:

- Entering `with engine.begin() as connection` creates SQLAlchemy transaction scope.
- Executing literal `BEGIN IMMEDIATE` through that Connection may or may not be the first physical BEGIN, depending on driver transaction mode and whether an earlier statement already caused a DBAPI transaction to start.

The current two Template Catalog functions execute `BEGIN IMMEDIATE` as their first SQL statement inside `engine.begin()`. This source shape is not enough to prove it fails, nor enough to certify it across supported Python/sqlite3/SQLAlchemy versions. The design must not label it a definite nested-BEGIN bug without a version-specific reproduction. It is an undocumented dependency that must be replaced by one deliberate transaction-start mechanism and tested.

The current code's environment notes report Python 3.12.9 and SQLAlchemy 2.0.54. Those are the only version facts available in project context; they are not a substitute for checking the actual local runtime at implementation time. The repository dependency manifest was not available at the expected `pyproject.toml` / `requirements.txt` paths during this source review, so no supported version range can be asserted from those files.

## 4. Recommended transaction-start architecture

### 4.1 Use a Runner-owned SQLAlchemy Connection

The new migration signature should accept a SQLAlchemy `Connection` plus immutable context, not an Engine:

```python
MigrationApply = Callable[[Connection, MigrationContext], None]
```

The Runner should acquire one dedicated Connection for each migration. All operations for that migration must use it. No migration helper may call `engine.connect()`, `engine.begin()`, `engine.raw_connection()`, or Engine-bound `metadata.create_all()` for part of the same migration.

### 4.2 Use a tested SQLite begin-event strategy, not ad hoc BEGIN statements

The preferred SQLAlchemy-documented pattern to evaluate is explicit sqlite3 transaction control:

- configure the DBAPI connection so sqlite3 does not independently emit implicit BEGIN statements;
- configure the SQLAlchemy `begin` event to emit the chosen BEGIN statement (for this migration connection, `BEGIN IMMEDIATE`);
- let SQLAlchemy's `Connection.begin()` / `Engine.begin()` own the transaction lifecycle and commit/rollback;
- do not issue a second literal BEGIN from inside a migration.

This pattern must be implemented with a migration-scoped Engine/Connection configuration or a carefully scoped event strategy. Do not attach a global begin listener to the application's shared Engine without evaluating the effect on ordinary application transactions and read/write concurrency. A migration-specific Engine using the same URL/pool configuration, or an explicitly isolated connection configuration, is a candidate; the implementation must document pool and connection disposal behavior.

An alternative direct DBAPI transaction controller is possible but would make SQLAlchemy's transaction state harder to reason about. It should not be selected unless a version-pinned proof demonstrates correct rollback, invalidation, and pool behavior.

### 4.3 Why not mix `Connection.begin()` and manual BEGIN

Do not call `connection.begin()` and then issue `BEGIN IMMEDIATE` from a migration. Do not issue manual `BEGIN IMMEDIATE` after any SQL that could have started a physical transaction. The transaction-start statement belongs in one central, tested hook.

### 4.4 DDL and transactional behavior

SQLite supports transactional DDL for ordinary table/index/trigger changes when they are executed inside a transaction. The implementation must still test the actual supported driver mode and avoid statements or operations that implicitly commit. No current source-level evidence establishes that all existing migration operations share one such transaction.

## 5. PRAGMA foreign_keys protocol mapped to the existing code

The current shared BANK migration has a useful SQLite-specific property: it obtains one raw DBAPI connection, reads `PRAGMA foreign_keys`, disables it before `BEGIN IMMEDIATE`, performs the rebuild, commits, restores the setting, and returns that raw connection.

However, it violates the new Runner ownership/atomic-history contract because:
- it obtains a connection outside the Runner's SQLAlchemy Connection;
- it commits internally;
- the history insert occurs later on another connection;
- restoration errors are swallowed in the exception path, so the caller cannot know that the pooled connection's FK state was restored;
- the post-rebuild comparison only checks that no new FK violation tuple appears, which is a migration-specific preservation rule, not a general proof that all inbound references remain semantically correct.

The future API should expose a narrowly scoped connection-level rebuild context. It must use the same DBAPI connection underlying the Runner-owned SQLAlchemy Connection. The FK mode must be selected before the transaction begins. If FK restoration must occur after commit/rollback, the runner's connection lifecycle must keep that connection checked out until restoration is verified; otherwise it must invalidate/discard the connection.

A failed PRAGMA restoration must be surfaced as a migration/connection failure, not swallowed. The Runner must not return a connection with unknown FK enforcement state to the pool.

## 6. New concrete atomicity defects exposed by this reconciliation

Beyond the history insertion gap already recorded in DB-DES-029, the current source shows intra-migration partial-commit risks:

1. `_add_column_if_missing` opens its own transaction. Any migration calling it and then performing later work can leave the column committed while later work fails.
2. `_apply_canonical_value_conversion_policy` adds `value_conversion_policy` through that helper before creating its triggers in a separate transaction. A trigger failure can leave the column without the intended guards and without a history row.
3. `_apply_mapping_and_derived_schema` calls the additive helper repeatedly; a later failure can leave only a subset of the intended columns added.
4. `_apply_canonical_jalali_excel_schema` performs preflight, indexes, approval table creation, and metadata creation through multiple connections/transactions.
5. `_apply_canonical_share_history` creates tables before opening the transaction that installs triggers.
6. `_apply_valid_jalali_and_derived_input_guards` runs schema inspection before its transaction; the preflight and subsequent DDL do not have a single connection/transaction boundary.
7. `_apply_baseline` and metadata `create_all` calls need a connection-bound form if they are to participate in Runner-owned atomicity. The future implementation should use the same Connection as the bind, and prove behavior for the supported SQLAlchemy version.

These findings strengthen the case for a migration-by-migration refactor. They do not justify retroactively rewriting existing migration history or editing old databases.

## 7. Lineage/history validation: exact current limitation

The current `upgrade()` does not validate the entire ordered history:

- It calculates `current` using `MAX(version)`.
- It identifies the lineage by the version-9 name.
- For `current >= 10`, it reads only rows with `version >= 10` and checks each recorded name against the selected manifest.
- It does not prove that all expected earlier versions exist, that the history is contiguous, or that the full ordered prefix exactly matches the selected lineage.
- It also does not reject a missing intermediate version when a later version exists if all remaining recorded pairs happen to match.

The future validator should compare the complete ordered history against an explicitly permitted prefix for the selected lineage. The `legacy_baseline` adoption path is a special case and must be represented as an explicit alternate prefix, not treated as a generic missing-v1 exception. No history repair is allowed.

## 8. Recommended implementation sequence

### Gate A — test the transaction mechanism in isolation

Before changing production Runner code, add disposable SQLite integration tests for the exact supported versions/configuration:

- SQLAlchemy logical transaction state and physical sqlite3 transaction state before/after begin;
- one `BEGIN IMMEDIATE` emitted exactly once;
- DDL, DML and trigger creation rolled back together after injected failures;
- transaction commit/rollback updates SQLAlchemy state correctly;
- connection invalidation and pool checkout after FK PRAGMA restoration failure;
- FK setting changed only outside transaction and restored on same DBAPI connection;
- concurrent writer behavior and busy timeout under `BEGIN IMMEDIATE`.

The test harness must use disposable databases only. Do not point it at the active application DB.

### Gate B — introduce Connection-based migration API

Add the new type/context and a Runner path that can execute a small isolated test migration with one Connection and one history insert. Do not convert all old migrations in the same change.

### Gate C — full history validator

Implement exact lineage manifests and complete-prefix validation with fixtures for:
- clean lineage;
- legacy-v9 lineage;
- legacy-baseline adoption;
- missing versions;
- unknown names;
- mixed lineage;
- out-of-order rows;
- schema/history disagreement.

### Gate D — adapt old migrations in batches

Refactor every helper and migration to accept the same Connection. For metadata operations, bind metadata creation to the supplied Connection. Remove hidden Engine acquisition from migration call paths. Preserve each historical migration's logical effect and exact names/versions.

### Gate E — move history insertion into the migration transaction

Only after all operations in a migration use the same Connection can the history insert be moved inside that transaction. A partial conversion must not be advertised as atomic.

### Gate F — rebuild executor

Implement the explicit manifest executor only after the runner transaction and history gates pass. Then apply DB-DES-028's two table-specific rebuild manifests.

## 9. Acceptance criteria added by DB-DES-030

| ID | Acceptance condition | Evidence |
|---|---|---|
| M30-01 | Supported versions pinned | Repository dependency metadata and runtime CI matrix explicitly identify SQLAlchemy, Python, and SQLite versions |
| M30-02 | One transaction-start strategy | Exactly one physical `BEGIN IMMEDIATE`; SQLAlchemy transaction state agrees with DBAPI state |
| M30-03 | One connection per migration | Connection identity instrumentation covers inspector, DDL, copy, triggers, FK checks and history insert |
| M30-04 | No hidden Engine use | Static/runtime audit finds no independent Engine connection or transaction in migrated functions/helpers |
| M30-05 | Intra-migration rollback | Injected failure after each schema/data phase restores pre-migration schema, data and absent history row |
| M30-06 | Atomic history | DDL and `schema_migrations` row commit or rollback together |
| M30-07 | PRAGMA lifecycle | FK mode changed before transaction, verified after change, restored after completion, failed restoration invalidates connection |
| M30-08 | Full history prefix | Every row is checked in order against exact clean/legacy/legacy-baseline manifest |
| M30-09 | Existing migration compatibility | Both lineages upgrade correctly on disposable fixtures; historical names/versions unchanged |
| M30-10 | No active DB use | All acceptance tests use isolated temporary SQLite databases |

## 10. Explicit conclusions and boundaries

- The current runner is not transaction-atomic at either the migration/history boundary or several intra-migration boundaries.
- The current `_apply_shared_bank_template_scope` is a raw-DBAPI, internally committing special case and cannot be placed inside a Runner-owned transaction without refactoring.
- The current `engine.begin()` + first-statement `BEGIN IMMEDIATE` pattern is version/driver-mode-sensitive. This review does not label it definitely broken; it requires a pinned integration test and one centralized transaction-start mechanism.
- The project environment notes identify Python 3.12.9 and SQLAlchemy 2.0.54, but repository dependency manifest/version policy was not confirmed from the expected root paths.
- The current lineage validator checks recorded post-v9 names but not the complete ordered prefix.
- No code, migration, ORM, trigger, test, data, or operational database was changed. No command or test was executed.
- Stage 7 remains untouched.
- Database Task 033 remains 6/8 (75%); weighted Database progress remains 65%. This work does not close workbook acceptance.
- Next authorized design step: define the smallest independently testable Runner refactor contract and exact test fixture matrix. Implementation still requires separate authorization.
