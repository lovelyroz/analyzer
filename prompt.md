**Task: DB-MIG-002A — Read-only Database Inventory and Migration 9 Lineage Recovery**

Repository: `analyzer`

This is a diagnostic task. Do not implement or execute any database migration.

### Part A — Recover Migration 9 source history

Inspect the local repository and Git history for the exact migration named:

`codal_excel_source_metadata`

Search:
- Current and historical versions of `src/migrations/runner.py`
- Git commits and branches, including deleted historical versions of migration files
- Local source files and scripts referring to `codal_excel_source_metadata`
- Model imports and DDL associated with that migration

Use read-only Git operations only.

Report:
1. Whether the exact migration implementation was recovered.
2. Its source commit/hash and date, if available.
3. Exact tables, columns, indexes, triggers, constraints, and model imports it created or changed.
4. Whether the current `canonical_jalali_excel_writer` migration is related to, replaces, or is independent of that historical migration.
5. If it cannot be recovered, explicitly state that. Do not reconstruct it by guessing.

### Part B — Create a safe read-only inventory utility

Create:

`src/scripts/inspect_database_migration_state.py`

Requirements:
- Read the configured SQLite URL from `src/core/database.py`.
- Resolve a relative database path against the process working directory and print both the working directory and resolved absolute database path.
- Refuse to proceed if the expected database file does not already exist.
- Open SQLite strictly in read-only URI mode (`mode=ro`); never create a database.
- Enable `PRAGMA query_only=ON`.
- Do not import or invoke `MigrationRunner.upgrade()`.
- Do not create tables, backups, temporary files, or output files.
- Print results to stdout only.

Collect:
1. SQLite version, database path from `PRAGMA database_list`, journal mode, and file metadata.
2. Complete `schema_migrations` ledger ordered by version, including gaps and duplicate/version-name anomalies.
3. Full DDL for tables, indexes, triggers, and views from `sqlite_master`.
4. `PRAGMA table_info`, `foreign_key_list`, and `index_list` for every user table.
5. `PRAGMA foreign_key_check` and `PRAGMA integrity_check`.
6. Row counts for every user table.
7. Focused diagnostics:
   - Migration 9 ledger entry and `raw_financial_facts.source_sheet` / `source_column_header` presence and non-null counts.
   - Distinct `reports.report_type` values with counts.
   - Row counts for `forecast_versions` and `forecast_input_refs`, if present.
   - Existing canonical financial and share-history table presence and row counts.
   - Any migration 10/11-related indexes and triggers.

Do not print actual financial fact values, company-sensitive records, or complete business data rows.

The utility must fail safely if the database is missing, locked, malformed, or cannot be opened read-only.

### Part C — Documentation

Update:
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `reply.md`

Add a new §9.52 entry documenting:
- Migration 9 recovery findings.
- The inventory utility and its safety properties.
- Exact command for the owner to run it.
- Remaining blockers and evidence still required.

### Restrictions

- No database writes, migrations, backups, or data changes.
- No ORM/model/application changes.
- No edits to historical migration functions.
- Do not run tests.
- Do not edit `WORKFLOW_RULES.md`.
- Do not mark DB-MIG-001 or DB-MIG-002 DONE.
- Preserve all unrelated files and documentation.

### Owner command

Provide the exact PowerShell command using the project interpreter:

`.\.venv\Scripts\python.exe src/scripts/inspect_database_migration_state.py`

The owner must run it from the same working directory used to launch the application, then provide the complete output.

### Final handoff

Summarize Part A and Part B separately. List exact files changed, state whether Migration 9 was recovered, and identify any remaining ambiguity. Do not claim the target database has been inspected until the owner executes the utility and supplies its output.