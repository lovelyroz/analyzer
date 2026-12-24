# N1 — Period, PIT and Migration Safety Foundation

> **Current reconciliation (2026-12-24):** The initial status and residual table below are historical kickoff notes. The source review, Task crosswalk, current lineage, owner gates and subsequent owner-run verification update supersede those notes. The owner supplied 636 passing tests after the inspector fixture correction. Formal Task statuses remain unchanged and the Wave remains NOT BASELINED pending AC/owner-evidence reconciliation.

**State:** NOT BASELINED — discovery consolidation required before delivery  
**Members:** 002, 004, 005, 008, 010, 011, 012  
**Count:** 7 Tasks  
**Authority:** Master Packet Task Outcomes/ACs; Consolidated Wave Execution Plan V2.

## Objective
Close foundational Report/ReportVersion, FinancialPeriod, per-Fact period, PIT and transaction-boundary gaps while proving migration readiness against exact configured targets and both supported SQLite lineages. This is not authorization to run migrations.

## Task residual map

| Task | Existing residual to resolve |
|---|---|
| 002 | Legacy Report-level period coupling; canonical period/fiscal-calendar evidence; approved real multi-period source evidence and remaining caller inventory. |
| 004 | Sanitized owner-approved real Report/ReportVersion identity, publication, audit/restatement, correction/replay and supersession evidence; remaining PIT caller inventory. |
| 005 | Read-only inventory for every actually configured environment and live application-connection identity; do not repeat the already supplied inventory for the same local target. |
| 008 | Legacy/canonical period contract reconciliation, Jalali direct-SQL enforcement boundary, approved multi-period source evidence and remaining consumer inventory. |
| 010 | Reconcile ingestion audit/count/retry and transaction ownership across CODAL, Market/FX and canonical Excel; retain the settled manual ShareHistory policy. |
| 011 | Target-specific forward migration plan, full lineage and preservation/disposition gates, especially migration 17/18 rebuild and migration 18/19 forecast-table removal. |
| 012 | Isolated, exact-revision rehearsal and verification for clean and historical-v9 migration paths beyond the owner-evidenced v13 target; no deployment inferred. |

## Dependencies
- 002 and 008 share period identity and fiscal-calendar semantics.
- 004 depends on ReportVersion identity and period/PIT rules.
- 010 crosses CODAL, Market/FX and canonical Excel transaction boundaries; keep this Wave's work to shared lifecycle/ownership contracts, leaving Feed-specific implementation to N2.
- 005 inventory gates target-specific 011 planning; 011 planning/preservation approval gates any 012 rollout/rehearsal.
- N2 may perform read-only discovery earlier, but no implementation may assume an unverified installed schema.

## Owner-only evidence
Sanitized real Report/ReportVersion identity and publication/replay relationships; approved multi-period workbook/revision and evidence-backed period groups; read-only inventory for any additional configured environment or changed target; explicit data disposition and target-specific preservation/rehearsal evidence for rebuild/destructive migrations.

## Safety boundary
No migration execution, operational/backup/recovery DB access, production data rewrite, schema deployment or deletion is authorized. Migration work is source review, disposable isolated rehearsal and owner evidence preparation unless the owner explicitly authorizes a specific target/action.

## Current source reconciliation — 2026-12-24

**Base source revision inspected:** `4fb80edbe725a2fd1fef02ccfb66e4ab16ee179a` (`master`). This review found a stale lineage map in the read-only inventory tool; the current working tree now has an uncommitted correction to that tool and its regression coverage. A pre-existing modification to `prompt.md` was preserved. No test, migration, application database, backup, recovery database, WAL or SHM file was opened or executed. No test was run. Existing owner-run evidence below is historical and is not presented as a result for the current modified working tree.

The Master Packet does not contain a complete authoritative numbered Task-level AC denominator for all seven members. The Wave remains **NOT BASELINED**; DB-DES-003 §12 and DB-DES-005 §11 remain linked contract criteria, not promoted Task ACs. No formal Task status changes are justified by this review.

### Task and AC crosswalk

| Task / AC | Existing contract and source evidence | Change in this pass | Regression coverage / evidence | Result and remaining gate |
|---|---|---|---|---|
| 002 / DB-AUD-002 — AC denominator NOT BASELINED | `FinancialPeriod` is the legacy Gregorian-date model; `Report.financial_period_id` remains required. Legacy `RawFinancialFact` accepts an explicit per-line `period_id` and validates company ownership, but the report retains one primary period. Canonical assignment resolves each value to an evidence-backed Jalali `CanonicalFinancialPeriod`. Legacy forecast period grouping sorts by actual end date, with ID only as a deterministic tie-breaker (`src/forecast/queries.py::load_financial_fact_periods`). | None. Changing the legacy report relationship or inventing a primary-period rule is not authorized by an approved physical contract. | Existing coverage: `test_period_assignment.py`, `test_stage5_forecast.py`, `test_canonical_queries.py`, `test_excel_canonical_ingestion_integration.py`. Historical N1/W3 owner evidence is not a pass for this SHA. | PARTIAL. Need approved redacted multi-period source/revision and temporal groups; authoritative Task AC source/clarification. Legacy report-level primary-period constraint remains explicit. |
| 004 / DB-AUD-004 — AC denominator NOT BASELINED | Legacy selector filters publication cutoff before selection and fails closed for unknown audit/restatement ordering or publication ties (`src/core/point_in_time.py`). Canonical reader filters by cutoff, ranks audit/restatement, validates supersession, and rejects non-boolean flags (`src/forecast/canonical_queries.py`). Evaluation's `select_actual` intentionally chooses the earliest valid publication as the first-known outcome, per the Stage 6 evaluation contract; that does not change analytical input selection. `ReportVersion` legacy storage does not persist audit status as a distinct field. | None. Existing readers are fail-closed; adding persistent UNKNOWN or changing schema would require an approved physical decision. | Existing coverage: `test_stage5_forecast.py`, `test_canonical_queries.py`, `test_canonical_writer.py`, `test_canonical_stage5_adapter.py`, and `test_stage6_evaluation.py`. Owner-supplied installed inventory is recorded in Master Packet §9.235 and §9.358/§9.364; it is not repeated here. | PARTIAL. Need sanitized owner-approved real Report/ReportVersion identity, publication, audit/restatement, correction/replay and supersession evidence; authoritative Task AC source/clarification. |
| 005 / DB-AUD-005 — AC denominator NOT BASELINED | The app URL remains relative SQLite (`sqlite:///./tehran_stock.db`) and target resolution depends on launch working directory. The owner inventory in Master Packet §9.235 and later ledger evidence covers the configured local target, reports no separate app development DB, and leaves live-process connection identity as a caveat. | Corrected the read-only inventory's expected lineage maps to clean v1–v28 and historical-v9 v1–v29; added verified v1–v8 names to both maps, based on the recovered historical Runner artifact recorded in Master Packet's 2026-12-21 Addendum 13, “رفع ابهام منبع تاریخی prefix و بازتعریف علت hold.” The diagnostic now checks the complete known prefix instead of silently skipping v1–v8. | Updated `src/tests/test_inspect_database_migration_state.py` for both current heads and added `test_inspector_checks_verified_pre_v9_prefix_names`. Test not run. | PARTIAL. The same owner inventory is reused; no duplicate request. Only new/changed configured environments or live-process connection proof would justify new inventory. |
| 008 / DB-DES-003 — AC denominator NOT BASELINED | Canonical period records use Jalali-native date components and Migration 12 guards valid dates/leap rules at SQL level. Per-fact duration basis and period assignment exist in the canonical Excel path. Legacy `FinancialPeriod` is Gregorian and retains its historical semantics. | None. No approved change to legacy schema or fiscal-calendar policy was found. | Existing coverage: `test_period_assignment.py`, `test_migration_12_constraints.py`, `test_canonical_writer.py`, `test_canonical_queries.py`. | PARTIAL. Approved company-calendar/source mapping and redacted multi-period source evidence remain owner gates. The legacy Gregorian model is not silently reinterpreted as Jalali. |
| 010 / DB-DES-005 — AC denominator NOT BASELINED | CODAL commits a durable STARTED Run, performs business writes and transitions that same Run on success/failure; canonical Excel has an explicit transaction wrapper; Market/FX use ingestion service transaction boundaries. Manual ShareHistory option A is settled; no active CorporateAction writer/caller was identified in current source search. | None. No new transaction-boundary defect was demonstrated. | Existing coverage: `test_codal_extraction.py`, `test_market_fx_atomic_ingestion.py`, `test_ingestion_ohlc.py`, `test_ingestion_fx.py`, `test_excel_canonical_ingestion_integration.py`, `test_canonical_writer.py`, `test_canonical_share_history.py`. Historical W3 evidence is not attributed to this SHA. | PARTIAL. Need owner identification/confirmation of the actual CorporateAction path (or confirmation no active path) and the boundary for any such writer; confirm the settled manual ShareHistory scope against authoritative Task ACs. |
| 011 / DB-MIG-001 — AC denominator NOT BASELINED | Current `src/migrations/runner.py` source defines clean v1–v28 and historical-v9 v10–v29. The v1–v8 prefix is backed by the recovered historical Runner artifact and its recovery-lineage provenance in Master Packet's 2026-12-21 Addendum 13. Architecture §15 and older plan counts are dated snapshots. Migration 17 clean / 18 historical rebuilds the shared template table; migration 18 clean / 19 historical removes Forecast tables. The owner-reported target lacks those Forecast tables. | No migration/schema change. Current source, preservation conditions and known owner gates were reconciled; no rollout authorization inferred. | Source/test files reviewed include `src/migrations/runner.py`, `src/scripts/rehearse_sqlite_migration_candidate.py`, `test_rehearse_sqlite_migration_candidate.py`, `test_migration_connection_transactions.py`, `test_migration_2_foreign_key_retrofit.py`, `test_migration_12_constraints.py`, `test_template_catalog_repository.py`, `test_sqlite_migration_safety.py`, and `test_stage1_database_integrity.py`. No tests were run. | PARTIAL. The historical-prefix evidence gate is closed by the recovered artifact; separate Phase B/schema snapshot, data-invariant, capability and explicit authorization gates remain. Target-specific preservation/disposition is still required before any operational action. |
| 012 / DB-MIG-002 — AC denominator NOT BASELINED | Runner has two distinct source lineages. Existing disposable tests cover clean full-head migration, historical-v9 v13→v29 candidate rehearsal, migration 17/18 boundaries, populated Forecast removal, external dependencies and recovery behavior. | No migration executed. No new migration test added; current test bundle includes the inspector regression introduced for Task 005. | Existing candidate, backup/restore and recovery-drill evidence is recorded in Master Packet §9.243–§9.247 and W4 report. Historical owner results remain bounded to their tested revisions. Current owner command includes all relevant fixture-backed tests. | PARTIAL. Owner must run and return the exact consolidated bundle against the modified working tree; this review does not claim a fresh full-head rehearsal or production migration. No owner target is used. |

### Cross-task reconciliation

- **002 ↔ 008:** canonical facts carry individual Jalali periods and temporal basis; legacy Report keeps one required primary period while legacy fact rows can identify a distinct period. No schema rewrite or guessed period assignment is authorized.
- **002 ↔ 004:** period describes a financial value; publication datetime controls when the containing ReportVersion becomes visible. The inspected selectors keep those identities separate.
- **004 ↔ 010:** ReportVersion identity/replay and ingestion audit identity are separate. Existing canonical writer and CODAL paths preserve their own lifecycle; sanitized real-source proof remains absent.
- **008 ↔ 010:** canonical period assignment occurs before persistence; legacy per-line period inputs are validated against company. No persisted evidence supports changing legacy callers.
- **005 ↔ 011:** reuse the owner inventory for the declared target. The inventory's lineage registry now matches the current source and checks the historically verified v1–v8 prefix. It does not prove live connection identity or every deployment override.
- **011 ↔ 012:** the historical-prefix evidence has been recovered; source plan and test helpers still do not prove current target state. Both lineages must be rehearsed on isolated temporary databases, with preservation gates and exact source revision recorded.
- **Runtime ↔ migrations:** current migration head is clean v28 / historical-v9 v29 in source; this is distinct from the owner-reported installed historical-v9 v28. No operational migration or target state is inferred.

### Migration evidence and verification boundary

The current source has two paths: clean v1–v28 and historical-v9 v1–v8 recovered prefix followed by v9–v29. The recovered v1–v8 names are source evidence recorded in Master Packet Addendum 13; the diagnostic regression now checks a mismatched pre-v9 name. The owner-reported installed historical-v9 v28 is separate from these current source definitions.

Existing tests provide bounded disposable-database evidence when the owner runs them: `test_stage1_database_integrity.py` exercises an empty clean database through the current head and checks idempotence; its populated-v17 preservation and Forecast-table removal cases cover the clean v17/v18 boundary. `test_rehearse_sqlite_migration_candidate.py` rehearses a synthetic historical-v13 candidate through v29 and checks source immutability, retained sentinels/source metadata, and candidate ledger head. Historical v19 Forecast removal is covered separately. These are test assertions only; none was executed in this pass, so no fresh migration output, FK check, integrity check, or data-preservation result is claimed.

### Consolidated owner-run verification command

The following focused bundle is prepared for owner execution. It uses the project's pytest configuration and existing disposable-fixture migration tests; it was **not run** in this assignment.

```powershell
.\.venv\Scripts\python.exe -m pytest -q `
  src\tests\test_period_assignment.py `
  src\tests\test_stage5_forecast.py `
  src\tests\test_canonical_queries.py `
  src\tests\test_canonical_writer.py `
  src\tests\test_canonical_stage5_adapter.py `
  src\tests\test_stage6_evaluation.py `
  src\tests\test_excel_canonical_ingestion_integration.py `
  src\tests\test_codal_extraction.py `
  src\tests\test_market_fx_atomic_ingestion.py `
  src\tests\test_ingestion_ohlc.py `
  src\tests\test_ingestion_fx.py `
  src\tests\test_canonical_share_history.py `
  src\tests\test_inspect_database_migration_state.py `
  src\tests\test_migration_connection_transactions.py `
  src\tests\test_migration_2_foreign_key_retrofit.py `
  src\tests\test_migration_12_constraints.py `
  src\tests\test_stage1_database_integrity.py `
  src\tests\test_template_catalog_repository.py `
  src\tests\test_historical_v9_recovery_lineage.py `
  src\tests\test_rehearse_sqlite_migration_candidate.py `
  src\tests\test_sqlite_migration_safety.py
```

This command is test verification only. It does not perform a migration against an application database and must not be described as resolving owner-only data, lineage-authority or production authorization gates. Exact output and tested revision remain to be supplied by the owner.

### Final disposition

All seven N1 Tasks were reconciled against current source and owner gates. Agent-actionable defects fixed: **1** (stale read-only migration-lineage map). Regression tests added: **1**; existing lineage fixtures updated: **2**. Tests executed in this pass: **0**. Source files changed: `src/scripts/inspect_database_migration_state.py`, `src/tests/test_inspect_database_migration_state.py`; a stale range comment was corrected in `src/scripts/rehearse_sqlite_migration_candidate.py`. Schema/migration source changed: **no**. Operational database accessed: **NO**. Migration executed against a real database: **NO**. All modifications remain uncommitted; no commit was created.

**Owner-supplied test feedback after this review:** `zErrors.md` records 17 passed / 1 failed across three modules. The failure was the new inspector regression fixture using the default tuple row format while `_print_ledger` reads named `sqlite3.Row` fields. The fixture now sets `connection.row_factory = sqlite3.Row`. The owner output predates this correction and supplied no tested SHA; the corrected test has not been rerun, so its result remains unverified.

## Delivery gate
Before a delivery prompt: reconcile every original AC for all seven Tasks, identify code/test/documentation changes, map each AC to source/contract/change/test/evidence/closure rule, and prepare one consolidated owner-run PowerShell command. No AC denominator or percentage is inferred.

## Exit condition
All agent-actionable gaps are addressed; owner-only evidence is precisely identified; migration plans and rehearsals are tied to exact source revision and lineage; no operational deployment or acceptance is claimed without owner evidence.


## Owner-run verification update — 2026-12-24 (supersedes prior pending-test note)

The owner explicitly confirmed that the test output appended to the repository-root `reply.md` is the authoritative result and was executed by the owner after correcting the new inspector regression fixture. The agent's narrative statements that zero tests were run are disregarded for this verification record; the terminal pytest output supplied by the owner is the evidence.

| Owner-run test group | Result |
|---|---:|
| `test_period_assignment.py`, `test_stage5_forecast.py`, `test_canonical_queries.py` | 331 passed in 4.90s |
| `test_canonical_writer.py`, `test_canonical_stage5_adapter.py`, `test_stage6_evaluation.py` | 87 passed in 17.43s |
| `test_excel_canonical_ingestion_integration.py`, `test_codal_extraction.py`, `test_market_fx_atomic_ingestion.py` | 49 passed in 17.45s |
| `test_ingestion_ohlc.py`, `test_ingestion_fx.py`, `test_canonical_share_history.py` | 52 passed in 4.75s |
| `test_migration_12_constraints.py`, `test_stage1_database_integrity.py`, `test_template_catalog_repository.py` | 79 passed in 14.89s |
| `test_historical_v9_recovery_lineage.py`, `test_rehearse_sqlite_migration_candidate.py`, `test_sqlite_migration_safety.py` | 20 passed in 2.86s |
| `test_inspect_database_migration_state.py`, `test_migration_connection_transactions.py`, `test_migration_2_foreign_key_retrofit.py` | 18 passed in 1.21s |
| **Total** | **636 passed; 0 failures reported** |

The last group explicitly includes the previously failing inspector regression test. The test file now sets `connection.row_factory = sqlite3.Row`, matching the named-column access used by `_print_ledger`. The 18-pass result is therefore the post-fix owner result and supersedes the earlier 17-pass/1-fail note.

**Revision qualification:** the supplied terminal output does not include a Git SHA for the tested local working tree. Record the results as owner-run on the post-fix local working tree, not as verified against a particular commit SHA. Do not request the same tests again merely to repeat this result. If subsequent source/test changes are made, request only the focused tests affected by those changes.

**Scope qualification:** these 636 tests validate the listed code and disposable-fixture scenarios. They do not, by themselves, supply real multi-period owner-approved source workbooks, real Report/ReportVersion lifecycle evidence, live application-connection identity, target-specific data-preservation disposition, migration authorization, or proof of a real-target migration. No operational database or real migration is authorized or implied.

Formal Task statuses remain PARTIAL and Wave acceptance remains NOT BASELINED because the authoritative Task-level AC denominator and the remaining owner-only evidence gates are not satisfied by test counts alone. This is a verification update, not a formal Task acceptance.
