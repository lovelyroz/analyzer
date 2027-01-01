# Operational Logging Coverage Audit

**Repository:** `lovelyroz/analyzer`  
**Baseline:** `master` at `0b2d6217fb6987a95e6f91db8da7bb1c28d7d2a0`  
**Audit date:** 2026-12-28  
**Status:** Initial source-level audit; not a completion claim.

## Executive finding

The centralized logging foundation merged in PR #17 is active, but application-wide operational logging is **not complete**. Current coverage is concentrated at process startup/shutdown, API request boundaries, API-client transport boundaries, and a few selected error paths. The main business/service, route-handler, UI-action, and database transaction layers still contain substantial uninstrumented behavior.

This audit is the first Stage 0 deliverable under §9.396 of the Database Configuration Master Working Packet. It records concrete observations from source inspection and defines the next implementation slices. It does not authorize database changes or production access.

## Current foundation observed

| Area | Current implementation | Limitation |
|---|---|---|
| Logging bootstrap | `src/core/logging_config.py` configures the `analyzer` logger, UTF-8 rotating files, UTC timestamps, and a best-effort stderr fallback. | Redaction is pattern-based and cannot guarantee removal of every secret or sensitive value. |
| Process exception hooks | Main-thread and worker-thread uncaught exception hooks are installed. | Caught exceptions and failures handled inside business functions are not covered by these hooks. |
| API request boundary | `src/api/app.py` records API request start, completion/status, duration, and request ID; excludes query strings, headers, and bodies. | A handled exception appears only as an HTTP status unless the handler/service separately logs its cause. |
| API client | `src/api/client.py` logs outbound request start, transport failure, and completion. | Does not establish service-level operation coverage or explain every non-success business response. |
| API process lifecycle | `src/api/server.py` and `src/api/lifecycle.py` log startup, readiness, stop, and selected failures. | Does not cover all internal work performed after readiness. |
| Desktop shell | `src/ui/application.py` logs startup/shutdown, runtime failures, Tk callback exceptions, and logout failure. | Most individual UI actions and their handled errors are not logged. |
| Ingestion audit write | `src/ingestion/common/atomic.py` logs selected failures when creating ingestion audit records. | This is a narrow special case, not a general transaction/error logging policy. |
| Log discovery | Files are written under the repository log directory. | No in-application log search/viewer or export workflow was found in the inspected UI modules. |

## Evidence from the initial module sample

The following observations are based on direct source inspection at the baseline commit above. “No logger calls” means no direct `logger.*` or `logging.*` calls were found in that file; it does not by itself prove that every path is silent, because a caller or framework may log at a higher boundary.

### API route handlers

The inspected route modules contain exception-to-HTTP mappings but no direct logger calls:

- `src/api/routes/companies.py`: 12 `except` clauses; 0 direct logger calls.
- `src/api/routes/users.py`: 8 `except` clauses; 0 direct logger calls.
- `src/api/routes/shares.py`: 2 `except` clauses; 0 direct logger calls.
- `src/api/routes/codal.py`: 12 `except` clauses; 0 direct logger calls.
- `src/api/routes/ingestion.py`: catches generic and validation errors; no route-level event logger.
- `src/api/routes/market_extraction.py`: catches validation and generic exceptions; no route-level event logger.
- `src/api/routes/auth.py`: handles authentication/permission exceptions and transaction rollback; no direct logger calls.
- `src/api/routes/backup.py`: maps backup errors to API responses; no direct logger calls.

The request middleware can record a resulting 4xx/5xx status, but that is not a substitute for a safe error event with operation context and exception type at the handler boundary.

### Business and service layer

No direct logger calls were found in the inspected modules:

- `src/companies/service.py`, `profile_service.py`, `lifecycle_service.py`, and `fiscal_calendar_service.py`.
- `src/ingestion/market/acquisition.py` and `src/ingestion/market/correction.py`.
- `src/ingestion/market/ingestion.py`, `src/ingestion/fx/ingestion.py`, and `src/ingestion/codal/ingestion.py` contain exception/rollback paths but no general operation logger.
- `src/forecast/service.py` and `src/market/service.py` have no direct logger calls in the inspected versions.
- `src/backup/service.py` maps selected errors but has no operational event logger.

### Desktop UI

The inspected feature modules contain handled API and input/file exceptions without direct logger calls:

- `src/ui/market_fx_import.py`
- `src/ui/login.py`
- `src/ui/user_management.py`
- `src/ui/company_management.py`
- `src/ui/company_registration.py`
- `src/ui/report_import.py`
- `src/ui/share_history.py`
- `src/ui/account_settings.py`

The shell-level Tk callback hook does not observe exceptions that feature code catches and converts into a message box or status label.

### Database boundary

`src/core/database.py` creates the SQLAlchemy engine/session factory but contains no SQLAlchemy event instrumentation or general transaction logging. Transaction commits and rollbacks are currently performed across business/service and route modules. Instrumentation must be designed at deliberate boundaries; indiscriminate SQL statement/parameter logging is prohibited.

## Coverage matrix — initial state

| Subsystem | Start/outcome events | Caught errors | Traceback/cause | Correlation | Audit trail |
|---|---|---|---|---|---|
| Desktop process | Partial | Partial | Uncaught/callback only | Partial | Not established globally |
| UI feature actions | Sparse | Not systematic | Not systematic | Partial via API calls | Not established globally |
| API request boundary | Yes | HTTP status only for handled errors | Unhandled only | Yes, request ID | No |
| API route handlers | Middleware boundary only | Not systematic | Not systematic | Request ID available | Domain-specific only |
| Business services | Not systematic | Not systematic | Not systematic | Not systematic | Domain-specific only |
| Ingestion/extraction | Existing audit records plus selected diagnostics | Partial | Partial | Not end-to-end | Existing ingestion audit mechanisms |
| Database transactions | Not systematic | Not systematic | Not systematic | Not systematic | Separate domain audit where implemented |
| Background work | Not inventoried exhaustively | Not established | Exception hook only for uncaught threads | Not established | Not established |
| Log administration UI | Not found in inspected UI modules | N/A | N/A | N/A | N/A |

“Partial” and “not systematic” are intentionally conservative classifications. A full path-by-path inventory and runtime fault-injection pass remain required.

## Design risks to resolve before broad instrumentation

1. **Redaction must be centralized and tested against structured fields, exception text, nested causes, and traceback rendering.** Regex replacement is defense in depth, not a guarantee. Prefer allow-listed event fields and safe exception summaries; never log request bodies, credentials, SQL parameters, or uploaded data.
2. **Caught exceptions need explicit reporting.** Process hooks and request middleware cannot observe exceptions already caught and converted into ordinary results.
3. **Operation correlation must cross UI → API → service → database/audit operations.** The API request ID exists today, but is not yet a universal operation context.
4. **Transaction events need semantic boundaries.** Record operation name, transaction outcome, safe DB error class/vendor code, and correlation ID; do not emit SQL or bound values.
5. **Logging failure must not mask the original application failure.** The emergency stderr fallback needs explicit tests for unwritable directories, handler failures, disk-full behavior, and process shutdown.
6. **Rotation and retention need operational verification.** Per-process files avoid concurrent rotation of one file, but multi-process aggregation, file permissions, disk bounds, and log discovery need a documented support contract.
7. **Operational logs and business audit records remain separate.** Do not treat text logs as a replacement for actor/action/target audit records.

## Implementation sequence

### Stage 0 — finish inventory
- Enumerate every application module, public operation, API endpoint, UI action, worker/thread/task, transaction boundary, and existing audit model.
- Classify each operation as covered, partially covered, or uncovered with a source reference.
- Identify swallowed exceptions and broad catches; distinguish expected validation outcomes from unexpected failures.
- Verify runtime log paths, process topology, permissions, rotation, and fallback behavior.

### Stage 1 — harden the logging contract
- Define a structured event API with allow-listed fields, operation context, correlation propagation, and safe exception capture.
- Add context propagation from desktop action through API and service calls.
- Add tests for redaction, nested exceptions, log sink failure, rotation, concurrent processes, and flush/close behavior.
- Document retention, access, export, and support procedures.

### Stage 2 — instrument operation boundaries
- Instrument API routes and service entry/exit with operation name, safe target identifiers, outcome, duration, and request/operation ID.
- Instrument UI actions and caught failures without recording sensitive form/file content.
- Instrument ingestion, extraction, backup, authentication, company administration, reporting, and other user-visible workflows.
- Ensure every error that changes an operation to failed/degraded is recorded once with causal context; avoid duplicate stack traces at every layer.

### Stage 3 — instrument persistence and background work
- Add safe SQLAlchemy/session transaction boundary events and database exception classification.
- Add worker/task lifecycle and failure reporting.
- Link operational events to existing domain audit records where possible without conflating the two systems.

### Stage 4 — log viewer and acceptance
- Add an administrator-only log viewer/search/export interface with date, severity, component, event, and correlation filters.
- Enforce authorization and safe display; do not expose secrets or raw payloads.
- Run fault-injection and end-to-end acceptance tests across every operation family.

## Acceptance gates

Logging is not complete until all of the following are demonstrated by automated tests and a documented runtime validation:

- Every meaningful user/system operation has start and terminal outcome records, including cancellation/partial failure where applicable.
- Every caught error that fails or degrades an operation is recorded with safe exception identity and causal traceback/context.
- Unhandled exceptions, API errors, UI callback errors, worker failures, and database transaction failures are captured.
- A single correlation ID can trace a multi-layer operation end-to-end.
- Secrets, credentials, private payloads, and SQL parameters are absent from logs under positive and adversarial redaction tests.
- Log output is durable, bounded, rotated, UTF-8, UTC-stamped, and discoverable after restart.
- Logging sink failure is surfaced without recursive failure or masking the original exception.
- Audit events for security-sensitive and data-changing actions remain durable and separate from operational logs.
- Authorized administrators can search and export logs without gaining access to credentials or sensitive payloads.
- CI includes coverage/fault-injection tests and passes before any logging PR is accepted.

## Scope and safety

- This audit is documentation only.
- No database, migration, production data, or runtime application state was changed.
- The outstanding CSV/extraction incident remains paused until the logging acceptance gates are met.
- This document is an initial evidence-based inventory, not a claim that all 314 Python files have been individually reviewed.


## Follow-up inventory — command-line scripts (2026-12-28)

A targeted source review of `src/scripts/*.py` found 28 Python scripts on the inspected branch. This is a source-level inventory only; no script was executed and no database or application state was opened or changed by this review.

### Coverage classification

- **Explicit centralized operational logging found:** `manage_users.py` on the service-telemetry branch (PR #23 latest head at review time). It initializes a dedicated CLI log, installs uncaught-exception hooks, and wraps the bootstrap operation with a stable operation ID. This is not yet merged.
- **Read-only audits/inspection tools:** `audit_codal_fiscal_year_metadata.py`, `audit_historical_v9_recovery_candidate.py`, `audit_legacy_numeric_storage.py`, `audit_legacy_raw_fact_links.py`, `audit_legacy_raw_fact_provenance.py`, `audit_migration_9_column_usage.py`, `audit_migration_9_database_state.py`, `audit_migration_9_source.py`, `audit_normalized_derived_fact_links.py`, `compare_database_schema_v1_v8.py`, `inspect_company_industry_state.py`, `inspect_database_migration_state.py`, and `inspect_legacy_fractional_fact_semantics.py`. These primarily use direct console output; some write audit reports. They do not consistently initialize the central logger or emit stable start/completion/failure operation events.
- **Preflight, fixture, and exploratory utilities:** `excel_reader_feature_spike.py`, `excel_template_annotation_audit.py`, `inventory_synthetic_sqlite_schema.py`, and `market_fx_preflight.py`. Logging coverage and side-effect boundaries need individual review before these can be marked complete.
- **Additional schema/seed mutation paths:** `seed_data.py` opens `SessionLocal`, inserts approved industry and metric seed rows, commits, and rolls back on failure, but does not initialize central logging or emit a stable operation outcome. `init_db.py` calls SQLAlchemy `create_all()`, and `migrate_db.py` runs `MigrationRunner.upgrade()`; both are persistence-changing entry points with console-only progress output.
- **Schema/database lifecycle and recovery tools:** `cleanup_incomplete_migration_9.py`, `init_db.py`, `migrate_db.py`, `recover_historical_v9_database.py`, `rehearse_sqlite_migration_candidate.py`, `restore_audited_recovery_candidate.py`, `run_staging_migrations_9_11.py`, and `run_staging_migrations_9_12.py`. These have material persistence or filesystem effects (some are explicitly staging-only or gated by `--apply`). Their current progress/error reporting is largely console-based, not structured operational logging. They must never be executed as part of a logging audit, and their safety guards must remain intact.

### Specific gaps and risks observed

1. **No common CLI lifecycle contract.** Most inspected entry points use `print()` and do not emit a stable operation ID, start event, terminal outcome, duration, or component/process context to the central rotating log.
2. **Failure details can escape the safe logging policy.** Some tools print exception values or detailed diagnostic state directly to stderr/stdout. This is not necessarily a credential leak, but it bypasses the central redaction and access/retention contract and may expose paths, schema details, hashes, or record diagnostics.
3. **Destructive/recovery paths need especially careful treatment.** The cleanup utility has a dry-run default and explicit `--apply`; the recovery utility creates a separate candidate only with `--apply`; the restore utility promotes a pinned candidate to the application DB. These are high-impact operations and must record safe intent, precondition result, backup/candidate identity, terminal result, and failure class—without logging row values or raw exception messages. No change to their execution behavior is proposed in this audit.
4. **Engine-level operations are distinct from ORM transactions.** Migration runners and SQLite utilities frequently use `engine.begin()`, `engine.connect()`, or `sqlite3.Connection` directly. Session transaction listeners do not cover these operations. Engine/Pool telemetry and explicit migration-operation events are required; PR #24 covers pool lifecycle, not the semantic outcome of every migration.
5. **Console output is not a substitute for durable logs.** A successful terminal print or nonzero process exit does not establish that the operation was durably recorded in the central log.

### Required follow-up

- Add a small shared CLI operation wrapper using the central logging configuration and stable, allow-listed operation IDs.
- Instrument each executable script at its actual entry point, distinguishing read-only inspection, staging rehearsal, destructive cleanup, migration, and restore operations.
- Record terminal outcome and safe failure metadata once; do not print raw exception text from failure handlers.
- Add tests proving that CLI failures omit exception messages, credentials, database row values, and command arguments that may contain sensitive data.
- Keep production database migration/restore scripts unexecuted during this work. Any operational run requires separate explicit authorization.
- Reconcile direct SQLite and SQLAlchemy Core transaction events with PR #24, and avoid duplicate events when PR #20 session instrumentation is combined.

This follow-up does not mark the CLI/script layer complete. It narrows the next implementation unit and records the remaining uncovered paths.


### Additional confirmed persistence entry points

A second-pass inspection confirmed three more executable mutation paths:

- `seed_data.py`: database session lifecycle and commit/rollback are explicit, but the script has no central logging setup, no operation ID, and no safe failure event. Its exception is re-raised without a CLI exception hook being installed by this script.
- `init_db.py`: creates tables through `Base.metadata.create_all()`; reports progress only with `print()`.
- `migrate_db.py`: invokes `MigrationRunner(engine).upgrade()`; reports the final version only with `print()`.

These scripts were inspected as source only. None was executed, and no database was modified. They must be included in the CLI instrumentation workstream and remain subject to the existing no-migration/no-production-write restriction.
