# Multi-Task Execution Batch — Database Migration, ORM Alignment, and Canonical Integration

Repository: `analyzer`  
Branch: `master`  
Master Packet: `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

## General execution rules

Execute the work packages below in one coordinated batch. Do not stop after completing only one package.

Before making changes:
1. Read the current Master Packet and all directly relevant implementation reports.
2. Inspect the actual current source files and Git state.
3. Treat the latest committed repository state as authoritative.
4. Reuse existing decisions and evidence. Do not repeat completed investigations.
5. Do not modify `WORKFLOW_RULES.md`.

Strict restrictions:
- Do not run pytest or any other test suite. The owner runs tests.
- Do not upload, commit, push, or otherwise publish files to GitHub. The owner handles GitHub Desktop.
- Do not execute migrations, call `upgrade()`, modify any database, or seed production data.
- Do not run cleanup scripts or destructive commands.
- Do not modify the live database or backup files.
- Do not invent production mappings, approvals, business rules, or owner decisions.
- Do not restore `source_sheet` or `source_column_header` to the active schema or ORM.
- Do not modify `reply.md`, `zErrors.md`, or `temp.md`.
- Do not create a separate/disconnected GUI application merely to demonstrate integration.
- Do not make broad refactors unrelated to the tasks below.

You may inspect source code, migration definitions, tests, reports, Git history, and existing documentation. You may add or modify code only when the correction is unambiguous, consistent with approved decisions, and does not require a database migration or owner decision.

---

# Work Package A — DB-MIG-001 / DB-MIG-002A
## Complete the remaining repository-level migration safety investigation

Relevant files:
- `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `src/migrations/runner.py`
- `src/models/`
- `src/core/database.py`
- `src/scripts/`
- Relevant services, repositories, SQL queries, and application entry points.

Existing confirmed evidence:
- The actual target database is `D:\Winprojects\analyzer\tehran_stock.db`.
- Its ledger is at versions 1–8.
- The owner verified the pre-cleanup backup.
- The backup contains the historical v9 ledger name `codal_excel_source_metadata`.
- The current target schema matches the frozen historical v1–v8 schema baseline from commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`.
- The comparison was owner-run, read-only, and returned `status: MATCH`.
- The exact historical implementation of `codal_excel_source_metadata` remains unrecovered.
- Do not equate that historical migration with the current source's `canonical_jalali_excel_writer`.
- The two reports with type `CODAL_XLSX_TEMP_TEST` still require an explicit owner disposition.
- No migration has been authorized.

### A1. Repository consumer and dependency audit

Search the entire repository for:
- Direct SQL and ORM references to legacy financial tables.
- References to `RawFinancialFact`, `NormalizedFinancialFact`, `FinancialPeriod`, `ReportVersion`, legacy share history, Market/FX models, and forecast persistence.
- Dynamic table/column references, raw SQL strings, reflection, and runtime-generated queries.
- Services, scripts, UI actions, scheduled jobs, and external-facing interfaces that may depend on the current schema.
- Any references that would break if migrations 9, 10, or 11 were applied.

Produce a structured dependency matrix containing:
- Referenced table/model/column.
- Exact file and function/class.
- Type of dependency (ORM, SQL, dynamic, UI, script, etc.).
- Whether it is production-reachable, test-only, or uncertain.
- Migration versions that could affect it.
- Required action or remaining uncertainty.

Do not claim that repository search proves the absence of external consumers. Clearly distinguish repository evidence from external deployment evidence.

### A2. Temporary report disposition investigation

Inspect the report registration, report-type resolution, ingestion code, and tests related to `CODAL_XLSX_TEMP_TEST`.

Determine:
- Whether this type is still accepted by current production code.
- Whether it is a temporary fixture/test classification or a valid operational report type.
- Which code paths depend on it.
- Whether a safe deterministic reclassification is possible from existing evidence.

Do not change the two existing database records and do not invent their intended report type.

If the records cannot be classified conclusively, prepare a precise owner decision request and explain the consequences of each valid option.

### A3. Migration-9 lineage gap

Review Git history and the current migration implementation once more, but avoid repeating previous searches without new evidence.

Document:
- What is known about the historical migration.
- What is not recoverable.
- Whether any source artifact, model, test, or schema evidence provides a reliable reconstruction.
- Whether the current target's verified v8 state permits a safe staging-copy rehearsal of current migrations without pretending that the old v9 source has been recovered.

Do not reconstruct or fabricate the historical migration.

### A4. Update migration documentation

Update the migration report and Master Packet with:
- The dependency audit.
- The report-type findings.
- The remaining Migration-9 lineage limitation.
- A precise list of open gates.
- A clear distinction between repository-level evidence and owner/deployment evidence.

Keep DB-MIG-001 PARTIAL and DB-MIG-002 OPEN unless their actual acceptance criteria are fully met. Do not promote statuses merely because a report was written.

---

# Work Package B — DB-MIG-003
## ORM, migration, and schema-contract alignment audit

Relevant files:
- `src/models/`
- `src/migrations/runner.py`
- All migration modules and helper functions.
- `src/core/database.py`
- Existing model and migration tests.
- Architecture and database design reports.

Perform a systematic, version-aware audit of the current ORM and migration implementation.

Inspect:
1. Table and column definitions.
2. SQL types and nullability.
3. Primary keys and foreign keys.
4. `ON DELETE` and `ON UPDATE` behavior.
5. Unique and partial indexes.
6. Check constraints.
7. Triggers and views.
8. Relationships and ORM cascade behavior.
9. Integer and SQLite signed 64-bit value handling.
10. Jalali date constraints and temporal identity.
11. Canonical versus legacy persistence boundaries.
12. Prohibited persistence of calculated/derived outputs.

For every discrepancy, classify it as:
- Confirmed defect.
- Intentional legacy compatibility.
- Historical migration artifact.
- Documentation mismatch.
- Unresolved design decision.
- Requires owner approval.

For each confirmed defect, identify the exact affected files, migration version, impact, and a safe correction strategy.

Important:
- Do not change historical migration definitions.
- Do not create a new migration.
- Do not change the real database.
- Do not silently change the target physical design to match a proposal that has not been approved.
- Do not treat current ORM metadata as proof of the historical v1–v8 schema.
- Do not conflate proposed DB-DES physical designs with the implemented `canonical_*` schema.

You may fix clear code/documentation defects that do not change persistence schema or require an owner decision.

Deliver:
- A new focused audit report under `database/reports/`.
- A concise discrepancy matrix.
- Exact remaining implementation work required to close DB-MIG-003.
- Any safe code corrections made in this batch.

---

# Work Package C — DB-IMPL-002
## Complete the real Stage 5 / Stage 6 caller and mapping readiness audit

Relevant files:
- `src/forecast/canonical_adapter.py`
- `src/forecast/canonical_queries.py`
- `src/forecast/service.py`
- `src/forecast/queries.py`
- `src/kpi/canonical_adapter.py`
- `src/kpi/engine.py`
- All actual application callers of forecast and KPI services.
- `database/reports/DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md`

Existing contract:
- Canonical mode is opt-in and fail-closed.
- Legacy behavior must remain unchanged.
- Stage 5 is restricted to BANK / PERIODIC_FINANCIAL.
- Stage 6 accepts exactly five explicit keys: `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl`.
- No inferred metric/unit/currency/scale/dimension equivalence is permitted.
- Missing remains distinct from zero.
- No production mapping or approval may be invented.
- Existing owner regression result: 370 passed.

Tasks:

### C1. Trace all real callers

Find every actual caller of:
- `generate_forecast()`
- Stage 5 forecast services
- Stage 6 KPI engine
- Canonical adapters and query functions.

For each caller, document:
- File and function.
- Whether it invokes legacy or canonical mode.
- How the mode is selected.
- Whether canonical mappings are supplied.
- Whether a real UI or production workflow can reach it.
- Missing integration steps.

### C2. Audit production mapping readiness

Determine whether the repository contains actual approved BANK production mappings or only synthetic/test mappings.

For each of the four Stage 5 required metrics and five Stage 6 KPI inputs, report:
- Required canonical metric.
- Available mapping definitions.
- Source evidence.
- Approval state.
- Whether a real production caller supplies the mapping.
- Exact missing information.

Do not create production mappings from guesses or test fixtures.

### C3. Close any safe integration gaps

If a real caller exists and the required mapping is already approved, complete the integration without changing formulas or legacy behavior.

If the repository lacks a real caller or approved mapping, do not create a fake workflow. Document the exact blocker and the minimum owner input needed.

Update the DB-IMPL-002 report and Master Packet with the findings.

---

# Work Package D — DB-IMPL-003
## Verify the actual Share History UI integration path

Relevant files:
- `src/models/canonical_share.py`
- `src/ingestion/share_history.py`
- `src/ui/share_history.py`
- `src/ui/__init__.py`
- `src/forecast/canonical_queries.py`
- `src/forecast/canonical_adapter.py`
- `src/forecast/service.py`
- `src/migrations/runner.py`
- `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`

Existing implementation:
- Migration 11 is implemented but not executed against the real database.
- Canonical share observations are append-only.
- The service supports manual entry and explicit corrections.
- Stage 5 reads canonical share history without legacy fallback.
- Owner regression result: 405 passed.
- There is no confirmed application entry point or navigation host in the previously inspected checkout.
- `register_share_history_menu_action(menu, parent)` exists as a possible host integration hook.

Tasks:

### D1. Verify application host existence

Search the entire repository, including configuration and packaging files, for:
- Application entry points.
- Main windows and navigation builders.
- Menu registration.
- UI initialization and lifecycle.
- Existing screens that could host Share History.

If a real host exists, integrate the Share History action into its existing navigation using the existing registration function.

If no host exists:
- Do not create a new standalone application.
- Do not add another Tk root or event loop.
- Document the exact missing host component and the minimum integration contract required from the future application shell.

### D2. Audit the manual share-history workflow

Verify:
- Company selection and company isolation.
- Effective Jalali date validation.
- Software-use start boundary.
- Append-only behavior.
- Correction/supersession workflow.
- User-facing error handling.
- Prevention of accidental duplicate or invalid observations.
- Whether the UI can actually invoke the service through a reachable application action.

Fix only clear defects that do not require schema changes or owner decisions.

### D3. Update implementation evidence

Update the DB-IMPL-003 report and Master Packet with:
- Actual UI integration result.
- Remaining host dependency, if any.
- Any code fixes.
- Confirmation that no real database migration or production observation was performed.

Keep DB-IMPL-003 PARTIAL if the application host is still absent.

---

# Final consolidation requirements

After all four work packages:

1. Update the relevant reports and Master Packet.
2. Update task statuses only where acceptance criteria are genuinely met.
3. Recalculate the progress dashboard using its existing scoring rules.
4. Do not add duplicate tasks or inflate the task count.
5. Add a concise execution summary to the relevant permanent reports.
6. List every modified/created file.
7. List all confirmed defects and their disposition.
8. List owner decisions still required, using exact questions.
9. List tests that the owner must run, with exact PowerShell commands.
10. Clearly state that no tests were executed by the agent.
11. Clearly state that no real database or backup was modified.
12. Do not ask the owner to repeat evidence already present in the repository.

## Required final response format

Return one consolidated report with these sections:

1. Work packages completed.
2. Work packages partially completed and exact blockers.
3. Files modified and created.
4. Confirmed code defects fixed.
5. Owner decisions required.
6. Exact owner test commands.
7. Updated task statuses and dashboard percentage.
8. Database safety statement.
9. GitHub publication statement.

Do not finish with a vague recommendation to continue investigating. Complete every safe, repository-level action in this batch and identify only the genuinely unavoidable external or owner-dependent blockers.