# Task: Prepare a Safe, Owner-Executed Staging Migration Rehearsal (Migrations 9–11)

Repository: `D:\winprojects\analyzer`

## Objective

Prepare a standalone, safety-enforced Python script that allows the repository owner to execute the current migrations 9, 10, and 11 against an independently verified staging copy of the SQLite database.

The agent MUST NOT execute the script or run any migrations.

## 1. Mandatory initial inspection

Inspect:

- `src/migrations/runner.py`
- Migration implementations 9, 10, and 11
- `src/core/database.py`
- `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

Understand the exact migration APIs, transaction behavior, migration ledger, and database connection configuration before writing the script.

Do not assume that changing the working directory or setting an environment variable redirects the existing migration runner.

## 2. Script requirements

Create:

`src/scripts/run_staging_migrations_9_11.py`

The script must:

1. Require an explicit staging database path argument.
2. Reject the repository's production database path and the verified backup path.
3. Never create, modify, or migrate the production database.
4. Never modify the verified backup.
5. Refuse to run if the staging database is inside the repository.
6. Verify that the staging file is an independent copy of the expected source database.
7. Verify SQLite integrity, foreign keys, migration ledger, schema fingerprint, and important table row counts before execution.
8. Verify the source database and backup hashes before and after execution if their paths are available.
9. Use an explicit database connection to the staging file. Do not rely on a relative SQLite URL or implicit process working directory.
10. Execute migrations 9, 10, and 11 individually, in order, with verification after each migration.
11. Verify ledger state, schema changes, indexes, triggers, foreign keys, integrity, and retained data after each migration.
12. Compare stable table counts and key/value checksums before and after each migration.
13. Stop immediately on any unexpected schema change, data change, checksum mismatch, integrity failure, foreign-key violation, or ambiguous migration state.
14. Preserve the staging database and logs on failure. Never automatically repair, roll back manually, or retry.
15. Print a clear PASS/FAIL result for each migration and the final staging database path.

If the existing migration implementation cannot safely accept an explicit staging connection, do not modify the production migration runner merely to make the script work. Explain the limitation and propose the smallest safe architectural change instead.

## 3. Strict prohibitions

- Do NOT execute the script.
- Do NOT execute migrations.
- Do NOT run tests.
- Do NOT run `cleanup_incomplete_migration_9.py`.
- Do NOT edit or migrate the production database.
- Do NOT edit the verified backup.
- Do NOT seed canonical financial facts or share observations.
- Do NOT classify or delete the two `CODAL_XLSX_TEMP_TEST` reports.
- Do NOT invent historical migration 9 lineage.
- Do NOT modify `WORKFLOW_RULES.md`, `reply.md`, `zErrors.md`, or `temp.md`.
- Do NOT commit, push, upload, or make any GitHub changes.

## 4. Documentation

Update the migration report and Master Packet with:

- The script's intended operation and safety boundaries.
- Exact owner execution command.
- Required preconditions and expected source database state.
- What the script verifies before, during, and after migration.
- Known limitations and unresolved historical v9 lineage.
- Explicit statement that no migration has yet been executed.

Do not change task statuses or claim migration completion.

## 5. Deliverables

Return:

1. The standalone script.
2. Updated migration report.
3. Updated Master Packet.
4. A concise explanation of the execution flow.
5. Exact PowerShell command for the owner to run.
6. A list of files changed.

Do not execute anything. Wait for the owner to review and explicitly run the script.