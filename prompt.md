# Task: Record Successful Staging Rehearsal for Migrations 9–11

Repository: `analyzer`

## Objective

Update the two authoritative database documents using the actual owner-run evidence in:

`migration-staging/migration_rehearsal.log`

The log has already been reviewed and reports:

- `MIGRATION_9_PASS=1`
- `MIGRATION_10_PASS=1`
- `MIGRATION_11_PASS=1`
- `REHEARSAL_RESULT=PASS`
- `ORIGINAL_AND_BACKUP_UNCHANGED=1`

## Files allowed to change

1. `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`
2. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

Do not modify any other file.

## Required documentation changes

### A. Migration report

Add a dated addendum after the existing latest section.

Record:

- Staging database path:
  `D:\migration-staging\analyzer_migration_rehearsal_20261201_124354.db`
- Source SHA256 before and after:
  `0587f13ebfc5634cf0a4fcdbec9eb49117783e3081cf1ed8f331d6e0e8689818`
- Backup SHA256 before and after:
  `3c0c1480685f6874ae4a5c2d2ee625f51a370c0e89bffa5978607eb50ff86cfd`
- SQLite version: `3.45.3`
- Migration 9: `canonical_jalali_excel_writer` — PASS
- Migration 10: `market_fx_approval_scope_schema` — PASS
- Migration 11: `canonical_share_history` — PASS
- Final ledger contains versions 1–11 with the expected names.
- Final schema SHA256:
  `2ce26a84d51a1bfc22feb72cd2411f66289ebd524291afa3a8aa11456555a237`
- All three retained-data checksums were emitted successfully in the log. Preserve their exact values:
  - v9: `5acd62b9377da29cdd74a863ab9eed979708a94b0aaaf357f7c584bdb6878f48`
  - v10: `32c112170026619a1381aa7fb7a3dcab15bbc6bfe26450685`
  - v11: `69b312c18283c6f4b99494edbfb278ac9498881b0dea425d43ac18fcc03efdb6`
  **Important:** copy the v10 checksum exactly from the log; do not use the abbreviated value above if it differs.
- `ORIGINAL_AND_BACKUP_UNCHANGED=1`
- `REHEARSAL_RESULT=PASS`

Explain explicitly that:
- This proves only that the current source migrations 9–11 ran successfully on an independently verified staging copy made from the v1–v8 target.
- It does not recover the historical `codal_excel_source_metadata` v9 implementation.
- It does not classify or modify the two `CODAL_XLSX_TEMP_TEST` reports.
- It does not establish absence of external consumers or deployment-side custom objects.
- No production/live database migration was performed.
- No source or backup data was changed.

Update any outdated statements in the report that say no staging rehearsal has occurred, but preserve the historical context of earlier sections. Add a clear superseding note rather than rewriting historical evidence.

### B. Master Packet

Add a new dated evidence subsection after the latest existing audit subsection.

Update Task 011 (DB-MIG-001) evidence to record that the current-source v9–v11 staging rehearsal passed.

Do not mark Task 011 DONE. Keep it PARTIAL because remaining acceptance/deployment decisions are unresolved.

Keep Task 012 (DB-MIG-002) OPEN. A staging rehearsal is not a production migration.

Keep Task 013 (DB-MIG-003) PARTIAL.

Do not change the overall dashboard percentages or task counts unless the existing scoring rules and acceptance criteria explicitly require it. This rehearsal alone does not close a task.

## Strict restrictions

- Do not execute migrations or tests.
- Do not access, modify, copy over, or replace the live database or backup.
- Do not rerun the staging rehearsal.
- Do not delete or modify the staging database or its log.
- Do not modify `reply.md`, `zErrors.md`, `temp.md`, or `WORKFLOW_RULES.md`.
- Do not run Git commands.
- Do not commit, push, or publish anything to GitHub.
- Do not change source code, migration code, scripts, models, or tests.

## Final response

Report:
1. Which two documents were updated.
2. The new section numbers.
3. Exact task statuses retained.
4. Confirmation that no other files were changed and no tests/migrations/Git operations were run.

If any evidence or checksum is inconsistent, stop and report the discrepancy instead of guessing.