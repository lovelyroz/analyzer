# Project Decisions — Analyzer

**Status:** Active working baseline  
**Recorded:** 2026-12-25  
**Repository:** `lovelyroz/analyzer`  
**Branch:** `master`

This document records the current product and operational decisions agreed with the project owner. New decisions should be appended here so implementation continues from one consistent baseline.

## 1. Product direction

- Prioritize fixing actual defects and completing user-visible product capabilities.
- Review real source code, execution paths, and observable application behavior.
- Treat tests as supporting evidence, not as the product's completion criterion.
- Avoid spending time on reports, wave/task management, or documentation that does not directly advance the product.
- The current working assumption is that the core database structure is already in place; focus is on product functionality and defects.

## 2. Company management

### Current observed gaps

- Company registration through the application/API works.
- The API already exposes industry and active-company lists.
- The main UI does not currently provide a complete company list and edit workflow.
- There is no company edit or delete menu.
- A newly registered company is not yet surfaced in an industry-grouped list with an immediate UI refresh.

### Agreed product behavior

Add an integrated **Company Management** area under the existing **Management** menu:

1. List companies grouped by industry.
2. Search by company name and ticker.
3. Select a company and view its current details.
4. Edit permitted company attributes.
5. Validate uniqueness of ticker, national ID, and CODAL symbol.
6. Refresh the relevant list immediately after registration or editing.
7. Allow a company to be deactivated without deleting its historical records.

The company list used for general management must remain distinct from specialized CODAL report-import selection. The latter currently has its own eligibility rules (active bank companies that pass report-readiness checks); those rules must be preserved.

## 3. Editing versus replacing a company

These cases must not be conflated:

- **Correction to the same legal entity:** edit the existing company record, subject to uniqueness checks and preservation of historical identity links.
- **Replacement by a different legal entity:** create a separate company record. Do not turn the old company into the new legal entity merely by changing its name or ticker. Deactivate the old company when appropriate.

Changes to identity attributes (such as ticker, national ID, CODAL symbol, or industry) require dependency checks. Existing financial, report, share, and other historical records must not silently become attributed to a different legal entity.

## 4. Deletion and deactivation policy

- Physical company deletion is not currently available in the UI/API and is not the default lifecycle operation.
- Prefer deactivation for companies that should no longer be used in new workflows.
- Preserve historical records and relationships.
- Do not perform a physical deletion unless the owner explicitly authorizes it and a complete dependency review establishes that it is safe.
- Do not silently cascade-delete financial, canonical, normalized, market, share, forecast, or other dependent data.

## 5. Backup capability

Add a **Create Backup** action under the **Management** menu.

Agreed initial scope:

- Create a consistent backup of the application's operational SQLite database without modifying the source database.
- Use SQLite's supported online backup mechanism (or an equivalently safe approach); do not rely on a naive file copy while the database may be active, especially when WAL mode is involved.
- Save the backup to a clearly defined, configurable backup directory.
- Use a timestamped filename so multiple backups can coexist.
- Show a clear success or failure message and the resulting backup location.
- Do not overwrite an existing backup silently.
- Verify the backup artifact (at minimum, ensure it exists and is non-empty; integrity validation should be included where practical).
- Do not include transient files or unrelated application files unless explicitly designed as part of a separate backup scope.

**Restore is out of scope for the first iteration.** Backup creation and backup restoration must be treated as separate capabilities. Do not add a restore action until its safety, target selection, validation, and confirmation workflow are designed and approved.

Retention policy, automatic/scheduled backups, and backup encryption are not yet decided; do not assume defaults for these without review.

## 6. Technical safeguards and operational boundaries

- Company registration may create related records in addition to the `companies` row, including CODAL identity links, internal approvals, fiscal-calendar data, software-use-start data, and initial share-history records. Editing and lifecycle operations must account for these dependencies.
- Keep UI, API, and service-layer rules consistent. Hiding an inactive company in a list is not sufficient if write endpoints still accept it.
- Do not change the operational database, database files, backups, or production data without explicit owner authorization.
- Do not introduce schema changes or migrations without explicit approval.
- Do not delete or overwrite data without explicit approval.
- Keep code changes separate from operational data changes.

## 7. Implementation order

1. Inspect the existing company registration service and all company identity/dependency relationships.
2. Implement safe company-list and edit APIs, including uniqueness and lifecycle checks.
3. Add the industry-grouped company list and edit UI under Management.
4. Connect registration and editing to immediate list refresh.
5. Implement safe deactivation and preserve historical records.
6. Implement the SQLite-consistent backup service and Management-menu action.
7. Validate the real application flows and fix observed defects; keep testing proportional to the changed behavior.

## 8. Acceptance criteria

Company management is complete when a user can list companies by industry, find and edit a company safely, register a company and immediately see it in the correct industry, and deactivate a replaced company without losing historical data.

The backup capability is complete when a user can trigger a backup from the application, receive a clear result and file location, and the produced database backup is consistent and independently verifiable. Restore is not part of this acceptance scope.

## Guiding principle

**Advance the working product while preserving data integrity. Do not substitute reports or process overhead for implemented, usable functionality.**


## 9. Separate development and production databases

- The existing `tehran_stock.db` remains the development/test database; it must not be copied over, cleared, renamed, or repurposed as production.
- Runtime database selection is controlled by `ANALYZER_ENV` and `ANALYZER_DATABASE_URL`, resolved before the API engine is created.
- The default environment is `development`, retaining the existing `sqlite:///./tehran_stock.db` behavior for compatibility.
- The `test` environment must use an explicitly supplied database URL when an isolated test database is needed.
- The `production` environment must explicitly supply both `ANALYZER_DATABASE_URL` and `ANALYZER_BACKUP_DIR`. It must fail closed rather than fall back to the development database or shared default backup folder.
- Database URLs are currently restricted to SQLite URLs; introducing another database backend requires a separate implementation and review.
- This configuration change does not create, migrate, copy, or write to a production database. Production provisioning and first initialization are separate owner-approved steps.
- The desktop launcher starts the API as a child process; environment variables inherited by the launcher are therefore the source of truth for both API and desktop operations.
- Before first production use, add an explicit environment indicator/database identity display to the UI and verify that the resolved runtime database path matches the intended production file.


## 10. Production database provisioning workflow

- Production provisioning is an explicit operator action, never part of ordinary application startup.
- `provision_production.ps1` creates the expected data and backup directories, sets process-scoped production environment variables, and invokes the guarded provisioning command with an explicit confirmation flag.
- `src.scripts.init_production_db` requires production mode, an absolute new SQLite path, and an existing writable backup directory. It refuses to overwrite an existing database file.
- The schema is built in a temporary SQLite file using the registered migration runner. The initial ADMIN account is created interactively; the password is never placed in command-line arguments or committed configuration.
- Before publication, provisioning verifies the migration ledger and SQLite integrity. The finished file is moved into place only after successful validation; a failed attempt removes its temporary artifact.
- `run_production.ps1` launches the desktop application with the same explicit production database and backup directory. The regular launcher remains on the development default unless its environment is explicitly configured.
- The owner must run provisioning deliberately and retain the initial administrator credentials securely. No production database is created as part of code changes or CI.
