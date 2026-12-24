

# N1 FINAL CLOSURE — EXECUTION PROMPT

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Local workspace: `D:\winprojects\analyzer`  
Wave: N1 — Period, PIT and Migration Safety Foundation  
Tasks: **002, 004, 005, 008, 010, 011, 012**

## 1. Mission

Complete N1 in one comprehensive execution pass.

This is an implementation-and-closure assignment, not another documentation-only audit.

You must:

1. Reconcile all seven Tasks against their original Task Outcomes, Acceptance Criteria, Architecture and current Wave Plan.
2. Inspect the actual current source, tests, migration runner, migration scripts and relevant documentation.
3. Identify and fix every remaining agent-actionable defect within the approved scope.
4. Add missing regression coverage where existing coverage is insufficient.
5. Complete the forward migration plan and migration-rehearsal evidence to the maximum extent possible without touching any real database.
6. Reconcile all cross-Task dependencies and caller inventories.
7. Update the existing N1 report, Master Packet and work log with evidence-backed results.
8. Produce a final N1 delivery disposition with no vague, repeated or already-resolved blockers.

Do not stop after discovering issues. Fix what can safely be fixed.

Do not ask the owner to repeat information already present in the repository or this prompt.

## 2. Authoritative documents and precedence

Read the latest versions from the current repository before editing:

- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/WAVE_EXECUTION_PLAN_V1.md`
- `database/reports/waves/WAVE_N1_REPORT.md`
- `database/DB_WORK_LOG.md`
- `12_Database_Architecture_V1.1.md`
- `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`
- Relevant existing migration, period, PIT, ingestion and integrity reports.

Authority order:

1. Master Packet: formal Task identity, Outcome, ACs and status.
2. Architecture: normative logical and physical contracts.
3. Wave Execution Plan: execution scope, dependencies and exit rules.
4. Existing Task reports and N1 report: implementation evidence and historical decisions.
5. Source and tests: actual implementation evidence.

Do not promote narrative criteria into formal Task ACs. Do not invent missing ACs or denominators.

If a Task has no complete authoritative numbered AC inventory, preserve `NOT BASELINED`. Do not manufacture an acceptance percentage.

## 3. Mandatory owner-run test evidence

The owner has personally executed the following tests after correcting the migration-inspector regression fixture.

**This is authoritative test evidence. Use it. Do not disregard it because an earlier agent narrative says zero tests were run.**

| Test group | Owner result |
|---|---:|
| Period assignment, Stage 5 forecast, canonical queries | 331 passed |
| Canonical writer, Stage 5 adapter, Stage 6 evaluation | 87 passed |
| Excel canonical integration, CODAL extraction, Market-FX atomic ingestion | 49 passed |
| OHLC, FX, canonical ShareHistory | 52 passed |
| Migration 12 constraints, database integrity, template catalog | 79 passed |
| Historical-v9 recovery lineage, migration rehearsal, SQLite migration safety | 20 passed |
| Migration inspector, migration transactions, Migration 2 FK retrofit | 18 passed |
| **Total** | **636 passed, zero failures reported** |

The last group includes the previously failing inspector regression test. Its fixture now sets:

`connection.row_factory = sqlite3.Row`

The final 18-pass result is the post-fix owner result and supersedes the earlier 17-pass/1-fail result.

The tested local working-tree SHA was not supplied. Record it as unknown. Do not invent a SHA and do not demand another identical test run merely to obtain one.

**Do not rerun this unchanged 636-test bundle.** If you modify tested code or tests, identify the affected tests and provide only the necessary focused owner-run command.

The owner controls test execution where owner-run verification is reserved. Do not claim tests passed unless actual output exists.

## 4. Working-tree and change-control rules

- Inspect the actual local working tree before changing anything.
- Preserve all existing uncommitted owner changes.
- Do not reset, clean, discard, overwrite or silently revert unrelated changes.
- The owner is the sole repository owner and controls all commits.
- Do not create commits, branches, pull requests or commit-message requirements.
- Do not require a commit as a condition of acceptance.
- Do not change files outside N1 scope unless a direct dependency is demonstrated.
- Do not create additional audit reports, checklists or temporary documentation files.
- Use the existing N1 report and existing migration plan.
- Preserve `prompt.md` and other pre-existing local changes unless directly authorized.

## 5. Absolute safety boundaries

No access to:

- Operational application databases.
- Production databases.
- Backup, recovery, snapshot, WAL or SHM files.
- Any real configured database target for inspection or migration.

No:

- Real-target migration execution.
- Schema deployment.
- Data rewrite, deletion, backfill, tombstone or destructive cleanup.
- Migration-history rewriting.
- Unapproved nullability or constraint changes.
- Inferred data disposition for tables scheduled for removal.

You may inspect source code, ORM definitions, migration source, fixtures and tests.

You may add or improve isolated disposable-database fixtures and test code when required by an existing approved Task Outcome.

Do not turn a test fixture into evidence that an operational database has the same state.

If a code/schema/migration change would require a new owner decision, stop that specific change and document the exact decision required.

## 6. Task 002 — DB-AUD-002: FinancialPeriod and Report/Period audit

Perform a complete repository-wide audit.

### Required work

1. Inventory all reads and writes involving:
   - `FinancialPeriod`
   - `Report.financial_period_id`
   - `RawFinancialFact.period_id`
   - `NormalizedFinancialFact.period_id`
   - `CanonicalFinancialPeriod`
   - `CanonicalFinancialFact.period_id`
   - Fiscal-calendar models and services.
2. Search every query, repository, service, API, DTO, adapter and forecast consumer that uses period identity or ordering.
3. Trace the full call path for each consumer. Do not provide a list of filenames without explaining the behavior.
4. Verify that chronological selection is based on actual temporal evidence, not database IDs.
5. Check Gregorian and Jalali date usage separately.
6. Check YTD versus STANDALONE semantics, INSTANT versus DURATION and comparative periods.
7. Check whether a Report can contain multiple independently dated values and how legacy versus canonical paths represent that.
8. Check period ownership validation and company fiscal-calendar behavior.
9. Identify any remaining caller that assumes one period per Report or worksheet.
10. Add tests for any reproducible agent-actionable ordering, ownership or assignment defect.

### Constraints

The legacy `Report.financial_period_id` is required. Do not silently remove or reinterpret it.

Canonical facts already support evidence-backed per-Fact Jalali period assignment. Preserve that contract.

Do not invent a primary-period rule or infer periods from column order, publication date, arithmetic coincidence or report title.

No schema migration or nullability change without explicit authorization.

### Closure evidence

Provide a complete caller inventory, exact source references, tests and a clear separation between:

- Correct current behavior.
- Legacy compatibility limitations.
- Genuine defects.
- Evidence that only the owner can supply.

Do not request another copy of the same installed-target inventory.

## 7. Task 004 — DB-AUD-004: ReportVersion and Point-in-Time behavior

Audit every ReportVersion selector and every PIT-dependent consumer.

### Required work

Inspect and trace:

- Publication cutoff.
- Version ranking.
- Audit and restatement ordering.
- Current-version flags.
- Correction and replay behavior.
- Supersession links.
- Duplicate publication timestamps.
- Invalid or unknown audit/restatement states.
- Late-arriving reports.
- Historical PIT queries.
- Forecast actual selection.
- Stage 5 canonical readers.
- Stage 6 evaluation selectors.

Explicitly distinguish analytical PIT selection from Stage 6 first-known actual selection. Do not change one contract to imitate the other.

Search repository-wide for selectors and callers outside the already reviewed helpers.

Verify that cutoff filtering happens before ranking wherever required.

Verify that ambiguous or invalid ordering fails closed.

Add missing regression tests for demonstrable defects.

Do not introduce a persistent `UNKNOWN` field or change schema merely because a real-source example is unavailable.

### Owner evidence boundary

Real, sanitized and owner-approved Report/ReportVersion evidence remains a separate requirement if no such evidence exists in the repository.

Do not use synthetic rows as proof of real-source acceptance.

Do not ask the owner to repeat the existing installed inventory.

The final report must specify exactly which identity, publication, correction, replay and supersession fields are missing from the available real-source evidence.

## 8. Task 005 — DB-AUD-005: Installed database and environment inventory

Inspect the complete source configuration and migration-state inspector.

### Required work

1. Trace how `DATABASE_URL` is defined and resolved.
2. Identify all environment-specific overrides and application startup paths.
3. Identify how the actual application connection is created.
4. Determine whether the read-only inspector accurately describes the declared target.
5. Verify the clean and historical-v9 migration maps against the current migration runner.
6. Verify all known prefix names, not merely the migration suffix.
7. Check duplicate, missing, unexpected and ambiguous ledger entries.
8. Verify that unknown lineages fail closed.
9. Check that the inspector remains read-only and cannot create a missing database.
10. Add tests for any remaining inspector defects.

The current source migration heads are:

- Clean lineage: v1–v28.
- Historical-v9 lineage: v1–v8 verified historical prefix, then v9–v29.

The owner-reported installed target is historical-v9 v28. This is not proof that v29 is installed.

The previously supplied inventory for the same declared local target is already recorded in the Master Packet. Do not repeat it or ask for it again.

Do not open the actual database.

If live application-connection identity cannot be established from source alone, identify the minimum owner-only evidence needed. Do not pretend that static source inspection proves a live process connection.

## 9. Task 008 — DB-DES-003: Report/Period physical and logical contract

Reconcile the Architecture contract with the current ORM, database constraints, services, queries and canonical writer.

### Required work

Inspect:

- Jalali financial-period identity.
- Fiscal-calendar ownership.
- INSTANT/DURATION.
- YTD/STANDALONE.
- Per-Fact temporal basis.
- Comparative and restated periods.
- Report-level primary-period metadata.
- Canonical per-Fact period association.
- Legacy period compatibility.
- Direct-SQL date validity.
- Leap-year and invalid-day enforcement.
- Period selectors and consumers.
- Period assignment in Excel and CODAL paths.

Produce a complete logical-to-physical crosswalk.

Identify which guarantees are enforced by:

- Application validation.
- ORM constraints.
- Database constraints.
- Query/consumer logic.
- Owner-approved source evidence.

Do not claim a database constraint exists merely because the application validates the same rule.

Do not change schema or migrations without authorization.

If a direct-SQL enforcement gap requires a schema decision, produce a concrete technical proposal with the exact constraint, affected migrations, compatibility implications and regression cases. Do not implement an unapproved migration.

The owner-approved multi-period evidence must not be invented or replaced with synthetic evidence.

## 10. Task 010 — DB-DES-005: IngestionRun and transaction atomicity

Perform a repository-wide audit of ingestion entry points and transaction ownership.

Inspect at minimum:

- Legacy CODAL ingestion.
- Canonical Excel ingestion and writer.
- MarketDaily ingestion.
- FX ingestion.
- Manual ShareHistory.
- Any CorporateAction writer, repository, service or caller.
- API and service entry points.
- Retry and replay paths.
- Failure and rollback paths.
- IngestionRun creation and state transitions.
- Record counts and failure-code handling.

For every active path, establish:

1. Who opens the transaction.
2. Whether STARTED is durable when required.
3. Whether business writes are atomic.
4. Whether a failure rolls back business data.
5. Whether the same Run transitions to FAILED.
6. Whether successful runs record consistent counts and state.
7. Whether retries or replays can create duplicate business records.
8. Whether concurrent calls can violate identity or lifecycle invariants.

Do not confuse an audit transaction with the business transaction.

The settled manual ShareHistory policy is not open for reconsideration.

The current source review found no active CorporateAction writer/caller. Verify this with a repository-wide search, including imports, API routes, service registration and tests.

If no active path exists, document that fact with search evidence. Do not invent a writer merely to fill the gap.

If a path exists, fix demonstrable defects within the approved contract and add focused tests.

Separate in-repository facts from possible external deployment callers. Ask the owner only about the latter if source cannot resolve them.

Do not promote DB-DES-005 §11 into formal Task ACs unless the Master Packet explicitly authorizes that.

## 11. Task 011 — DB-MIG-001: Forward-only migration and data compatibility plan

This Task requires substantive reconciliation, not merely repeating that migrations are dangerous.

Inspect the actual current migration runner and every relevant migration source.

### Required work

1. Reconcile both lineages and their complete version/name histories.
2. Verify the recovered historical-v9 v1–v8 prefix.
3. Verify current source heads: clean v28 and historical-v9 v29.
4. Reconcile the detailed migration plan with actual source. Correct obsolete version counts and outdated migration references.
5. Build a forward-only migration matrix covering every remaining migration in each lineage.
6. For every migration, identify:
   - Preconditions.
   - Schema changes.
   - Data transformations.
   - Destructive operations.
   - Foreign-key and index implications.
   - Rollback or interruption behavior.
   - Idempotency behavior.
   - Preservation requirements.
   - Required owner decision, if any.
7. Give special treatment to:
   - Clean migration 17 / historical migration 18: specialized `company_table_template` rebuild.
   - Clean migration 18 / historical migration 19: removal of `forecast_versions` and `forecast_input_refs`.
8. Inspect all indexes, triggers, foreign keys, views and external dependencies that might be affected.
9. Build a preservation matrix for populated and empty cases.
10. Separate source-defined migration behavior from installed-target evidence.

The owner-reported target does not contain the Forecast tables. Do not generalize that fact to every possible target.

Do not infer that missing tables are safe to delete or that an owner has approved data disposition.

The historical prefix evidence gate is already closed. Do not ask for it again.

### Deliverable

Update the existing file:

`database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`

The plan must be consistent with current source, both lineages and the actual migration implementations.

Do not create a new parallel migration-plan document.

## 12. Task 012 — DB-MIG-002: Isolated migration implementation and rehearsal

Assess actual existing tests and migration rehearsal helpers against the current source revision and both lineages.

### Required coverage

- Clean lineage from its supported baseline through v28.
- Historical-v9 lineage from its verified prefix through v29.
- Correct migration order and exact migration names.
- Empty and populated schema states.
- Migration 17/18 template-table rebuild preservation.
- Migration 18/19 Forecast-table removal boundary.
- Empty and populated Forecast tables.
- Linked references and external dependencies.
- Custom indexes and triggers.
- Foreign-key integrity.
- SQLite integrity.
- Ledger correctness.
- Failure/interruption behavior.
- Idempotency.
- Source database immutability during candidate rehearsal.
- Exact source revision and lineage recorded in evidence.

Existing owner-run results include:

- 79 passed for Migration 12 constraints, database integrity and template catalog.
- 20 passed for historical-v9 recovery lineage, migration rehearsal and SQLite safety.

Do not rerun these unchanged tests solely to reproduce the same results.

However, passing tests is not enough if the test implementation does not actually exercise a required lineage or preservation boundary.

If a genuine coverage gap exists:

1. Add the missing disposable-fixture test.
2. Never use an operational or backup database.
3. Never claim a test exercised a path that it did not exercise.
4. Do not execute a real migration.
5. Provide the exact focused owner-run command for newly added or changed tests.

Do not claim a full-head rehearsal for both lineages unless the actual test evidence proves it.

## 13. Cross-Task integration

Resolve these dependencies as one coherent contract:

- 002 ↔ 008: Report period metadata versus per-Fact period identity.
- 002 ↔ 004: Financial period versus publication-time visibility.
- 004 ↔ 010: ReportVersion lifecycle versus ingestion audit lifecycle.
- 008 ↔ 010: Period assignment before persistence and transaction ownership.
- 005 ↔ 011: Installed-target evidence versus source-defined migration lineage.
- 011 ↔ 012: Migration plan and preservation requirements versus disposable rehearsal.
- Runtime ↔ migration runner: declared application target versus current source head.

Do not document the same unresolved issue independently in several places. Define it once, link the relevant Tasks and state the actual dependency.

## 14. Test strategy

The owner-run 636-pass result is accepted evidence for the supplied local working tree.

Do not repeat the entire bundle.

If code changes are made:

- Identify the exact affected tests.
- Add regression coverage where necessary.
- Do not claim success without actual output.
- Prepare one consolidated PowerShell command for the new/changed test scope.
- Do not request unrelated test reruns.

Do not claim that a test passed because it passed on an earlier source revision if you have changed the relevant code afterward.

## 15. Documentation update requirements

Update only existing documents:

1. `database/reports/waves/WAVE_N1_REPORT.md`
2. `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`
3. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
4. `database/DB_WORK_LOG.md`

Reconcile any obsolete statements that are contradicted by current source or the owner's 636-pass test output.

Preserve historical notes when needed for auditability, but explicitly mark them superseded.

Do not leave the N1 report saying the owner has not run tests.

Do not claim the tested SHA is known.

Do not change formal Task status or invent an AC denominator.

Do not create a second N1 report.

## 16. N1 closure criteria

The Wave Execution Plan explicitly permits a Wave to finish its delivery while individual Tasks remain PARTIAL, provided:

- Every agent-actionable gap has been addressed.
- Every Task is reconciled against its existing Outcome/AC.
- Remaining owner-only evidence is exact, necessary and genuinely unavailable to the agent.
- Migration planning and rehearsal evidence are tied to the correct lineage and source.
- No operational migration or unsupported acceptance is claimed.

Therefore, the target disposition is:

**N1 DELIVERY CLOSED — OWNER GATES REMAIN**, if and only if all agent-actionable work is actually complete.

The formal acceptance state may remain `NOT BASELINED`, and individual Tasks may remain `PARTIAL`. Do not falsify formal acceptance to make the Wave look closed.

Do not leave N1 open merely because an owner-only item cannot be supplied by a local agent.

Conversely, do not call N1 delivery closed if a source-level defect, incomplete caller inventory, missing disposable test, obsolete migration plan or other agent-actionable gap remains.

## 17. Final handoff

Write the final handoff in `reply.md`.

The handoff must contain:

1. Exact current source revision inspected.
2. All changed files.
3. Every source-code change and its technical reason.
4. Every test added or modified.
5. The existing owner-run 636-pass evidence, clearly attributed to the owner.
6. Any new tests requiring owner execution, with one consolidated PowerShell command.
7. A Task-by-Task closure matrix for 002, 004, 005, 008, 010, 011 and 012.
8. Cross-Task dependency disposition.
9. Exact owner-only evidence still required, with no duplicate requests.
10. Migration lineage and preservation disposition.
11. Explicit statement that no operational DB or real migration was accessed.
12. Recommended N1 Wave disposition: DELIVERY CLOSED or still OPEN, with evidence-based reasons.
13. Formal Task/Wave acceptance status, without invented AC percentages.
14. Explicit confirmation that all changes remain uncommitted.

Do not create a commit.

Do not clear or delete `reply.md`.

Do not stop at a list of recommendations. Complete all safe, agent-actionable work before handoff.

**Final quality rule:** Before submitting, review your own proposed closure against every original Task Outcome/AC, every N1 exit condition and every remaining owner gate. If any agent-actionable gap remains, fix it before writing the final handoff.

