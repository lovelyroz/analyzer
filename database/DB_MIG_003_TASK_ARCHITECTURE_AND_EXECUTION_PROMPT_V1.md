# DB-MIG-003 — Task Architecture and Execution Contract V1

**Date:** 2026-12-13  
**Status:** ACCEPTANCE MET — Task 013 / DB-MIG-003 DONE (owner-verified 2026-12-17).

## 1. Outcome

Deliver Database Integrity Parity: ORM metadata, clean-install migrations, historical-v9 continuation, and database-enforced direct-SQL behavior must agree for the approved integrity scope. Any incompatibility that cannot safely be resolved under current migration policy must remain an explicit owner decision, not be hidden by a workaround. Source edits, migration version changes, or test authoring alone do not constitute acceptance.

## 2. Authority

1. Owner-approved decisions and normative Database Architecture.
2. This Task Architecture for Task 013 scope and acceptance.
3. DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md for official status.
4. DATABASE_CURRENT_STATE.md for navigation.
5. Audit reports and reply_db.md as supporting evidence.
6. DB_WORK_LOG.md as execution history.

Conflicts stop only the affected workstream until the owner resolves them. Audit observations do not create new contracts.

## 3. Scope

### F-01 — Migration-2 foreign keys (owner-approved forward retrofit)

Three legacy columns are declared as ORM foreign keys but Migration 2's legacy ALTER path does not establish actual FK metadata/enforcement:

- financial_metrics.parent_metric_id → financial_metrics.metric_id, ON DELETE SET NULL
- normalized_financial_facts.raw_fact_id → raw_financial_facts.raw_fact_id
- normalized_financial_facts.mapping_decision_id → mapping_decisions.mapping_decision_id

Migration 2 is immutable. The owner explicitly approved option 1 on 2026-12-17: implement the forward-only SQLite retrofit exactly as specified in §10. The implementation adds clean v20 and historical-v9 v21, rebuilds only the two affected tables, rejects all three orphan classes before DDL, preserves table definitions/rows/indexes/triggers/views, and verifies the actual FK metadata and `PRAGMA foreign_key_check`. No operational database may be opened or changed.

### F-02 — NULL / SQL-UNKNOWN integrity

Prove direct-SQL INSERT and UPDATE rejection for all six invalid combinations:
1. INSTANT with months_length=NULL.
2. DURATION with duration_basis=NULL.
3. ZERO_FALLBACK with value_integer=NULL.
4. INDUSTRY scope with industry_code=NULL.
5. APPROVED with approved_by=NULL.
6. RETIRED with retired_by=NULL.

Cover valid controls and metadata-created, clean-migration, and historical-v9-migration schemas. If existing CHECK constraints cannot safely be amended, use forward-only guards consistent with established patterns. Preflight must fail before guard installation if existing rows violate the invariant. No row rewriting/deletion/normalization. Replays must be idempotent.

### F-03 — CanonicalApproval server-default parity

Metadata and migration schema must agree on server defaults: is_active=1 and scope_json='{}'. Preserve ORM client-side defaults and existing migration behavior. Compare raw SQL inserts omitting both fields across metadata-created and migration-created schemas; verify values and ordinary ORM writes. Add no migration if migration schema is already correct.

### F-04 — Jalali parity

Do not presume a defect. Inspect Migration 12 and its historical-v9 counterpart and resulting triggers. Add direct-SQL behavioral tests for market_daily and fx_rates in both final lineages: incomplete tuple, impossible date, leap-year boundary, invalid INSERT and invalid UPDATE. Compare behavior. Add a migration only if tests/source demonstrate a real gap.

### Lineage contract

- Clean lineage: 1–20; v19 nullable_check_integrity_guards; v20 migration_2_foreign_key_retrofit.
- Historical-v9 continuation: 10–21; v19 forecast_output_persistence_removed_final_after_legacy_v9; v20 nullable_check_integrity_guards_after_legacy_v9; v21 migration_2_foreign_key_retrofit_after_legacy_v9.

These are distinct source-defined paths and do not prove any installed database version. Keep migration names, ledger assertions, and documentation aligned.

## 4. Acceptance criteria

| ID | Acceptance | Evidence |
|---|---|---|
| AC1 / F-01 | Actual FK parity implemented through the owner-approved forward-only retrofit in both lineages. | Clean v20 and historical-v9 v21; PRAGMA FK metadata, orphan fail-closed, preservation, and delete-action tests. |
| AC2 / F-02 | All six NULL variants rejected on INSERT/UPDATE; valid controls accepted. | Direct-SQL matrix for metadata and both final lineages; preflight/idempotency tests. |
| AC3 / F-03 | Server defaults match between ORM metadata and migration schema. | Omitted-column SQL insert comparison and ORM regression. |
| AC4 / F-04 | Jalali behavior equivalent across both lineages. | Direct-SQL invalid/valid INSERT/UPDATE and leap-year boundary tests. |
| AC5 | Both ledgers, names, endpoints and docs align. | Exact ledger assertions and Architecture §15. |
| AC6 | Evidence and owner-run verification are accurately reported. | Focused owner test result and criterion reconciliation; no unsupported PASS. |

"Implemented" is not "tested"; "test authored" is not "test passed". PASS requires reviewed evidence. F-01 may remain BLOCKED without blocking independent criteria.

## 5. Dependencies and constraints

- F-01 implementation is owner-approved; source/test acceptance remains pending owner verification.
- F-02–F-04 proceed independently.
- New migrations must be justified by a demonstrated gap, forward-only, lineage-specific, preflighted, idempotent, and at most one additional version per affected lineage unless owner approves a revised design.
- Never edit immutable historical migrations.
- No operational/local persistent/backup/staging/recovery DB access; no tehran_stock.db access; no operational migration or database operation.
- Disposable SQLite test fixtures only. Agent does not run pytest or migrations; owner runs tests.
- No destructive rebuild, data rewrite/deletion, silent orphan repair, weakened assertions, or unrelated edits.
- Preserve user changes; inspect branch/HEAD/worktree before local implementation.
- No push/merge. Repository edits/commits require explicit owner authorization. This authorization does not authorize database operations or test execution.
- Do not edit/clear zErrors.md unless a new current unresolved error warrants it.

## 6. Execution sequence

1. Inspect branch, HEAD, worktree, authority docs and current source; preserve user changes.
2. Reconcile each F-01–F-04 finding; distinguish defects from coverage gaps.
3. Keep F-01 gated; complete independent safe work.
4. Create src/tests/test_schema_integrity_parity.py with the complete F-02–F-04 matrix.
5. Align all affected ledger/version assertions and architecture references.
6. Review preflight atomicity, idempotency, valid controls and both lineages.
7. Agent performs source review only; does not run pytest or migrations.
8. Give owner one exact focused command and explicitly state tests were not run by agent.
9. After owner returns results, reconcile AC1–AC6 in Master Packet/Work Log. Task stays PARTIAL while any criterion is unverified or blocked.

## 7. Owner verification command

Use only after the named module exists:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task013_integrity src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py
```

This is a proposed focused command, not evidence of execution or success.

## 8. Reusable execution-prompt contract

Every Task 013 execution prompt must include, without weakening:
- Mission: deliver Database Integrity Parity; continue independent actionable work, not audit-only.
- Authority: read this document, Architecture §15, Master Packet Task 013, Current State and relevant audit reports.
- Initial state: inspect branch/HEAD/worktree; preserve all existing changes; identify files before editing.
- F-01 gate: no Migration 2 edits, rebuild, trigger-as-FK substitute, or retrofit without separate owner approval.
- F-02: six exact NULL cases; direct SQL INSERT/UPDATE; valid controls; preflight; no data rewrite.
- F-03: metadata/migration server-default parity.
- F-04: behavioral Jalali parity in both lineages; no migration absent demonstrated gap.
- Lineages: clean 1–19 and historical-v9 10–20; preserve names and ledger; do not infer installed DB state.
- Tests: author consolidated parity module; do not weaken assertions; agent runs no pytest/migration; owner receives exact command.
- Safety: no operational or persistent DB access; disposable fixtures only; no push/merge; no destructive/unrelated changes.
- Documentation: keep source lineage references aligned; never advance official criteria/status without evidence.
- Final report: changed files; AC1–AC6 as PASS/PARTIAL/BLOCKED/NOT VERIFIED with evidence; migration changes; tests written vs run; owner decisions; exact command; state "Tests were not run by the agent. Owner execution is pending." when applicable.

## 9. Baseline at approval

- F-01 BLOCKED; owner decision required.
- F-02 initial source implementation exists; consolidated direct-SQL proof incomplete.
- F-03 server-default metadata change exists; parity test evidence absent.
- F-04 shared Jalali helper exists; historical-v9 behavioral coverage incomplete.
- AC5 source endpoints are clean v19 / historical-v9 v20; the stale historical ledger assertion and Architecture §15 snapshot are corrected alongside this spec.
- AC6 owner execution pending; test_schema_integrity_parity.py absent at review time.

**Task 013 remains PARTIAL.** This specification accepts no technical criterion. No pytest, migration, SQLite or operational database was run/opened during this design update.

## 10. F-01 forward-only retrofit decision package — 2026-12-17

This section records the approved design for the three Migration-2 FK gaps. The owner selected option 1 in the conversation on 2026-12-17, authorizing source-level implementation and disposable-fixture tests only. It does not authorize an operational database migration.

### 10.1 Proposed target constraints

| Table.column | Referenced key | Required FK action |
|---|---|---|
| financial_metrics.parent_metric_id | financial_metrics.metric_id | ON DELETE SET NULL |
| normalized_financial_facts.raw_fact_id | raw_financial_facts.raw_fact_id | NO ACTION (SQLite default; reject parent deletion while referenced) |
| normalized_financial_facts.mapping_decision_id | mapping_decisions.mapping_decision_id | NO ACTION (SQLite default) |

These actions match the current ORM declarations. No trigger substitute is acceptable because it does not create SQLite FK metadata or equivalent PRAGMA enforcement.

### 10.2 Proposed migration shape

- Keep Migration 2 immutable.
- Add one forward-only migration to each supported source lineage: clean v20 and historical-v9 v21, with lineage-specific immutable names and the same logical operation.
- Before any rebuild, execute read-only preflight queries for all three orphan classes. Any orphan, missing target table/column, unexpected schema shape, or uninspectable dependent object aborts before the first DDL statement. Never set an orphan FK to NULL, delete a row, or infer a replacement parent.
- Rebuild only the two affected tables (financial_metrics, normalized_financial_facts) inside one SQLite migration transaction with foreign-key enforcement disabled before transaction start and restored afterwards. Use an explicit column mapping and INSERT…SELECT; preserve every existing row and primary key.
- Snapshot and preserve all pre-existing table SQL, column names (including extension columns), row counts, custom indexes/triggers and SQLite AUTOINCREMENT sequence values; verify restored column names, row counts, index/trigger SQL and sequence values. Existing table constraints and inbound/outbound FK definitions remain in their original table definitions; run a database-wide foreign_key_check. Abort rather than silently discard or reinterpret an object.
- Run PRAGMA foreign_key_check before committing and require zero violations. Verify PRAGMA foreign_key_list contains the exact three expected relationships and actions afterwards.
- Keep the migration ledger insert in the same transaction as DDL. A failure must leave both schema and ledger at the pre-migration state.
- Test both complete lineages, populated and empty fixtures, orphan fail-closed cases for each FK, parent-delete behavior, self-reference and ON DELETE SET NULL, preservation of IDs/data/indexes/triggers/extension columns, interruption/rollback, exact ledger names, and idempotent runner behavior.

### 10.3 Safety decision

**Decision: APPROVED for source-level implementation and disposable SQLite tests.** The approval does not authorize opening, backing up, restoring, migrating, or writing to any persistent or operational database. Migration 2 remains immutable; any orphan causes a fail-closed error without repair.

### 10.4 Owner decision record

**Decision: option 1 approved on 2026-12-17.** Implement the clean-v20 / historical-v9-v21 retrofit exactly as specified above, with fail-closed orphan handling and preservation checks. No further design approval is required.


## 11. Final owner verification and AC reconciliation — 2026-12-17

The owner executed the complete eight-module W1 regression command after all F-01 corrections and reported **198 passed, 0 failed in 1037.62s**. The rollback interruption test also passed independently (**1 passed in 0.68s**) immediately before the consolidated run. This is owner-run evidence; the agent did not execute pytest or a migration.

| AC | Final disposition | Verified evidence |
|---|---|---|
| AC1 / F-01 | **PASS** | Clean v20 and historical-v9 v21 forward retrofit; exact PRAGMA FK relationships/actions; all three orphan preflights; row/schema/index/trigger/view/sequence preservation; delete behavior; atomic rollback and ledger behavior. Relevant retrofit and lineage tests are included in the 198-pass batch. |
| AC2 / F-02 | **PASS** | Six NULL/SQL-UNKNOWN invalid variants rejected on INSERT/UPDATE with valid controls and preflight/idempotency coverage across metadata and both migration lineages. |
| AC3 / F-03 | **PASS** | CanonicalApproval server-default parity and ORM client-default behavior covered across metadata and migration-created schemas. |
| AC4 / F-04 | **PASS** | Direct-SQL Jalali behavior for market_daily and fx_rates verified across both lineages, including invalid/incomplete values and leap-boundary controls. |
| AC5 | **PASS** | Clean v1–v20 and historical-v9 v1–v21 endpoints, names, exact ledgers and test assertions are aligned. |
| AC6 | **PASS** | Exact owner command and result recorded; agent did not claim to run tests. |

F-01 option 1 was explicitly approved by the owner on 2026-12-17. Its source implementation and disposable-SQLite tests are complete and owner-verified. Migration 2 remains immutable. No operational/persistent database was opened, modified, backed up, restored, or migrated.

**Task 013 disposition: DONE.** This closes the last acceptance criterion; no further Task 013 test run is requested.


## Subsequent terminal migration appended by W2 — 2026-12-17

The clean v20 / historical-v9 v21 versions above are the immutable F-01 retrofit identities and remain unchanged. A later W2 Task 003 change appends the Industry seed-history migration after F-01: clean v21 `industry_catalog_seed_history`, historical-v9 v22 `industry_catalog_seed_history_after_legacy_v9`. Therefore the current full registered lineage heads are clean v1–v21 and historical-v9 v1–v22. This later migration is outside F-01 and does not renumber or modify the approved retrofit.

The updated current-head assertions are in `src/tests/test_task017_model_constraints.py` and are included in W2 Part 1 owner verification. The prior 198-pass W1 result remains evidence for the source revision it tested, not for the subsequent W2 migration. No operational database or migration was run.
