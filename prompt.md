Continue DB-MIG-001 / DB-MIG-002A. The owner has verified the pre-cleanup backup and compared it with the current target. The technical decision is documented: do NOT restore `source_sheet` or `source_column_header`; preserve the backup unchanged. The current target is at migration ledger v8.

**Files to modify/add:**
1. `src/scripts/inspect_database_migration_state.py`
2. `src/scripts/compare_database_schema_v1_v8.py` (new)
3. `reply.md`
4. `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md` (only if needed to document the new tool and its exact owner command)

**Tasks:**

A. Ensure `src/scripts/inspect_database_migration_state.py`, which was already executed successfully by the owner, is actually present and tracked in the repository. Preserve its read-only behavior; do not unnecessarily rewrite it.

B. Implement `compare_database_schema_v1_v8.py` with strict safety:
- Resolve the actual target SQLite file using the same working-directory-relative URL as `src/core/database.py`.
- Open the target strictly read-only (`mode=ro`) and enable/verify `PRAGMA query_only=ON`.
- Never import or invoke `MigrationRunner.upgrade()` against the target.
- Create an in-memory SQLite database only.
- Import the current migration definitions and apply exactly migrations 1 through 8 to the in-memory database. Do not execute migrations 9, 10, or 11.
- Compare the in-memory expected schema with the actual target schema.
- Compare tables, columns and their types/nullability/PKs, foreign keys, indexes (including unique/partial properties), triggers, and views.
- Ignore SQLite-generated internal object-name differences only when semantically equivalent; do not suppress real schema differences.
- Report missing, extra, and changed objects with actionable detail.
- Include SQLite versions and target absolute path.
- No actual financial values or company records in output.
- No temporary files, backups, target writes, migrations, or data modifications.
- Fail safely if the target is missing, locked, malformed, or cannot be opened read-only.

C. Add the exact owner command to `reply.md`:
`.\.venv\Scripts\python.exe src/scripts/compare_database_schema_v1_v8.py`

D. Record in `reply.md` that the owner must run the script and return its output. Do not claim the schema comparison passed before owner execution.

**Strict restrictions:**
- Do NOT run tests.
- Do NOT run any migration against the real database or a staging copy.
- Do NOT execute cleanup scripts or use `--apply`.
- Do NOT alter any migration definitions, ORM models, or application code.
- Do NOT classify or delete the two `CODAL_XLSX_TEMP_TEST` reports.
- Do NOT modify `WORKFLOW_RULES.md`.
- Preserve unrelated files and existing user changes.

Return a concise report listing exact changed files, the safety properties of the new script, and the owner command. Do not mark DB-MIG-001 or DB-MIG-002 DONE.