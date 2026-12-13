# Execution Prompt — Task 013 / DB-MIG-003
## Outcome: Database Integrity Parity — Corrected Pilot

You are working in the `lovelyroz/analyzer` repository, Database project.

Complete the independently achievable parts of this outcome in one pass. Do not split the work into micro-tasks, do not ask routine questions, and do not stop after inspection.

The goal is to correct real ORM/database integrity mismatches, add direct-SQL regression coverage, and report any issue that cannot safely be resolved under the existing migration policy.

## 1. Repository and safety rules

1. Work only inside the `analyzer` repository.
2. First inspect the current branch, HEAD and working-tree status. Preserve all existing user changes.
3. Never commit, push, merge, reset, or discard files.
4. Never open, inspect, migrate, modify, or connect to:
   - `tehran_stock.db`
   - Any production, local operational, backup, staging, or recovery database.
5. Use only disposable SQLite databases created by test fixtures (`tmp_path` or in-memory).
6. Do not run pytest or execute migrations. The owner will run the tests manually.
7. Do not change official Task statuses, dashboard percentages, the Master Packet, or `WORKFLOW_RULES.md`.
8. Do not create additional planning or audit documents.
9. Do not weaken existing assertions to make tests pass.

## 2. Authority and current migration versions

Read these sources before implementation:

- `12_Database_Architecture_V1.1.md`, especially §15 Migration Policy.
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, Task 013.
- `database/DATABASE_CURRENT_STATE.md`.
- `database/reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md`
- `database/reports/DB_AUD_001_TEST_COVERAGE_RISK_MATRIX_V1.md`
- `database/reports/DB_AUD_001_FINAL_CONSOLIDATION_AND_CLOSURE_DECISION_V1.md`
- `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`

The source-defined current lineages are:

- Clean lineage: versions 1–18.
- Historical-v9 continuation: versions 10–19.

If a new migration is genuinely required, the next versions are:

- Clean: 19.
- Historical-v9: 20.

Do not assume that these source versions establish the version of any installed database.

Existing migration identifiers and already-applied migration behavior must remain immutable. New schema changes must be forward-only and additive.

## 3. Finding F-01 — Missing foreign keys in Migration 2

The audit identifies three legacy columns added by Migration 2 without the foreign keys declared in ORM metadata:

- `financial_metrics.parent_metric_id` → `financial_metrics.metric_id`, `ON DELETE SET NULL`
- `normalized_financial_facts.raw_fact_id` → `raw_financial_facts.raw_fact_id`
- `normalized_financial_facts.mapping_decision_id` → `mapping_decisions.mapping_decision_id`

### Required disposition

Do not modify Migration 2.

Do not pretend that triggers are equivalent to actual foreign keys. The required behavior includes actual SQLite foreign-key metadata and enforcement.

SQLite cannot add a real foreign key to an existing column using ordinary `ALTER TABLE ADD COLUMN`; a table rebuild is required.

A new migration applied to current databases would also affect databases that already passed Migration 2. The original pilot explicitly excludes retrofitting those databases.

Therefore:

- Verify the exact limitation against the current migration runner and SQLite implementation.
- Do not rebuild tables or rewrite data.
- Do not edit Migration 2.
- Do not introduce a new migration that silently retrofits already-migrated databases.
- Mark F-01 as `BLOCKED — OWNER DECISION REQUIRED` if no solution satisfies the existing migration policy and scope.
- Explain precisely what future owner decision or separately approved migration design would be required.

Do not let F-01 prevent completion of the independent work below.

## 4. Finding F-02 — NULL bypasses in CHECK constraints

The audit identifies five CHECK categories covering six invalid NULL variants:

1. `INSTANT` with `months_length = NULL`.
2. `DURATION` with `duration_basis = NULL`.
3. `ZERO_FALLBACK` with `value_integer = NULL`.
4. `INDUSTRY` scope with `industry_code = NULL`.
5. `APPROVED` with `approved_by = NULL`.
6. `RETIRED` with `retired_by = NULL`.

SQLite CHECK expressions that evaluate to NULL/UNKNOWN may pass. Verify every case against the actual model declarations and migration-created schema. Do not assume the audit report is automatically correct.

### Required implementation

- Correct ORM metadata CHECK expressions so invalid NULL combinations are explicitly rejected.
- Preserve valid existing semantics.
- For migration-created schemas, use additive database guards (prefer triggers following the existing Migration 12 pattern) if the existing CHECK constraints cannot be changed safely.
- If a new migration is needed, add no more than one forward-only migration per lineage: clean 19 and historical-v9 20.
- Reuse a common implementation where appropriate, but register the correct lineage-specific migration names.
- Before installing guards, check existing rows for violations.
- If violations exist, fail closed before installing any guard. Do not rewrite, delete, or silently normalize rows.
- Ensure repeated migration execution is idempotent.

### Required tests

Create direct-SQL INSERT and UPDATE tests for all six NULL variants.

For UPDATE, start with an otherwise valid row and change only the targeted operand to NULL.

Verify that rejection comes from the intended database guard, not an unrelated NOT NULL, FK, or other constraint.

Test:
- Clean final lineage.
- Historical-v9 final lineage.
- Metadata-created schema wherever the relevant table is created from ORM metadata.

Also verify valid controls, including:

- INSTANT with zero months.
- DURATION with each allowed basis.
- ZERO_FALLBACK with integer zero.
- REPORTED_NULL with NULL value.
- Valid COMPANY and BANK/INDUSTRY scopes.
- APPROVED and RETIRED rows with valid actors.

## 5. Finding F-03 — `canonical_approvals` server defaults

The current source indicates:

- Migration-created `canonical_approvals` has server defaults:
  - `is_active = 1`
  - `scope_json = '{}'`
- ORM metadata currently uses client-side defaults without matching server defaults.

### Required implementation

Align ORM metadata with the existing migration contract.

Preserve the client-side defaults needed by normal ORM inserts, but also declare matching SQLAlchemy `server_default` values.

Do not change the established migration defaults.

### Required tests

Compare metadata-created and migration-created schemas.

Using raw SQL INSERT statements that omit `is_active` and `scope_json`, verify that both schema paths produce identical values.

Verify that existing rows are unaffected and ordinary ORM writes continue to behave correctly.

Do not add a migration if the existing migration-created schema already has the correct server defaults.

## 6. Finding F-04 — Historical-v9 Jalali direct-SQL parity

The previous pilot described this as a missing historical-lineage guard.

The audit evidence indicates that Migration 12 and its historical-v9 counterpart may already install the required Jalali triggers. Therefore, do not assume that an implementation defect exists.

### Required work

Inspect the actual clean and historical-v9 migration functions and their resulting trigger definitions.

Add behavioral direct-SQL tests for the historical-v9 final schema covering both `market_daily` and `fx_rates`:

- Incomplete Jalali tuple.
- Impossible Jalali date.
- Leap-year boundary.
- Invalid INSERT.
- Invalid UPDATE.

Compare the rejection behavior with the clean lineage.

If the existing historical triggers already provide equivalent enforcement, add the missing behavioral tests without creating another migration.

Only add a migration if a real enforcement gap is demonstrated by source and tests.

## 7. Migration and regression requirements

- Preserve all existing migration identifiers and previously applied migration behavior.
- Never perform destructive table rebuilds for this pilot.
- Do not rewrite or delete existing data.
- If F-02 requires new migrations, keep them additive and forward-only.
- Update `12_Database_Architecture_V1.1.md` §15 only if a new migration is actually added.
- Update stale migration-version assertions in relevant focused tests to match the actual source-defined final versions (clean 18 / historical 19, or 19 / 20 if new migrations are added).
- Do not weaken assertions or modify unrelated test behavior.
- Do not fix unrelated Stage 7 valuation failures or expand the task scope.

The latest GitHub Actions run on the reviewed master revision reported:

`2551 passed, 16 failed, 35 errors`

Several failures/errors concern stale migration-version assertions; six failures concern Stage 7 valuation parameter evidence. Treat this as pre-existing baseline evidence. Do not claim these failures were introduced or fixed by this task.

Relevant existing test modules include:

- `src/tests/test_migration_12_constraints.py`
- `src/tests/test_historical_v9_recovery_lineage.py`
- `src/tests/test_stage1_database_integrity.py`
- `src/tests/test_task017_model_constraints.py`
- `src/tests/test_canonical_writer.py`
- `src/tests/test_template_catalog_repository.py`

Inspect and update only assertions that are genuinely stale because of the current migration lineage versions.

## 8. New test module and owner command

Put the new consolidated direct-SQL tests in one focused module:

`src/tests/test_schema_integrity_parity.py`

Reuse existing fixtures where possible. Avoid duplicating large fixture implementations.

Do not execute pytest.

Provide this exact owner command, adjusted only if additional focused modules are strictly necessary:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task013_integrity src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py
```

## 9. Final acceptance report

Return one concise report with:

### A. Acceptance matrix

| Criterion | Required disposition |
|---|---|
| AC1 / F-01 | DONE only if genuinely solved within policy; otherwise BLOCKED with exact technical reason |
| AC2 / F-02 | Implementation and test coverage status for all six NULL variants |
| AC3 / F-03 | Metadata and migration default parity evidence |
| AC4 / F-04 | Historical-v9 behavioral parity evidence |
| AC5 | Migration lineage integrity and regression-test changes |
| AC6 | Final evidence-based disposition of F-01 through F-04 |

Do not mark tests as passed because they were not executed.

### B. Changed files

List every changed file and briefly explain its purpose.

Confirm that no files outside the authorized scope were changed.

### C. Migration details

If migrations were added, state their exact names, versions, lineage and purpose.

If no migration was added, state why.

### D. Owner verification

Provide the exact pytest command and explicitly state:

`Tests were not run by the agent. Owner execution is pending.`

### E. Remaining blocker

If F-01 remains blocked, explain the minimum separate owner decision required to proceed safely.

Do not change Task 013's official PARTIAL status. This pilot is an implementation outcome within Task 013, not formal closure of the parent task.

Complete all independently achievable work in this pass. Do not manufacture a solution for a blocked requirement.