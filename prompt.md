# N1 — Comprehensive Execution Prompt
## Period, PIT, Transaction Integrity & Migration Safety
### Tasks: 002, 004, 005, 008, 010, 011, 012

**Repository:** `lovelyroz/analyzer`  
**Branch:** `master`  
**Local workspace:** `D:\winprojects\analyzer`  
**Wave:** N1  
**Authority:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`  
**Execution plan:** `database/WAVE_EXECUTION_PLAN_V1.md`  
**Wave report:** `database/reports/waves/WAVE_N1_REPORT.md`  
**Architecture contract:** `12_Database_Architecture_V1.1.md` (current contract version must be verified before work).

---

# 1. Mission

Execute the maximum technically justified amount of work required to complete N1.

This is an implementation-oriented assignment, not a documentation-only audit.

You must inspect the current repository, identify the actual remaining gaps in all seven Tasks, implement all safe and authorized changes, add or correct regression tests, run permitted tests, and prepare the remaining owner-only actions as a small, precise list.

Do not stop after discovering issues. When a gap is actionable, fix it.

Do not spend the assignment repeatedly reviewing historical reports. Use the Master Packet and current source as the authority, consult historical reports only when they contain evidence necessary to resolve a specific question, and move directly to implementation.

## N1 Tasks

| Task | ID | Scope |
|---|---|---|
| 002 | DB-AUD-002 | FinancialPeriod and Report/Period audit |
| 004 | DB-AUD-004 | ReportVersion, publication, correction and PIT audit |
| 005 | DB-AUD-005 | Actual database environments and installed-state inventory |
| 008 | DB-DES-003 | Report/Period and multi-period logical contract |
| 010 | DB-DES-005 | IngestionRun, transaction ownership and atomicity |
| 011 | DB-MIG-001 | Forward migration and data compatibility plan |
| 012 | DB-MIG-002 | Approved migration implementation and isolated rehearsal |

All seven Tasks must be addressed. Do not silently omit a Task because it depends on owner evidence.

---

# 2. Binding authority and execution rules

Before changing anything:

1. Read the current Master Packet sections for Tasks 002, 004, 005, 008, 010, 011 and 012.
2. Read the N1 report and the N1 section of the current Wave Execution Plan.
3. Read the current Architecture contract, including all relevant amendments.
4. Inspect the actual source, ORM models, migration runner, migration files, services, repositories, callers and tests.
5. Identify the latest applicable decisions and amendments in the Master Packet. Later explicit owner decisions supersede older proposals.
6. Verify that every proposed change is consistent with the current architecture and existing approved decisions.

The Master Packet is the only formal authority for Task Outcomes, ACs, dependencies and status.

The Architecture is the normative technical contract.

The N1 report is an execution and evidence document, not an independent authority for creating new ACs.

Do not invent new formal ACs, change the meaning of existing ACs, or declare a Task complete merely because its code or tests look satisfactory.

If an existing AC is missing, ambiguous or has no formal denominator, explicitly record `NOT BASELINED`. Do not manufacture an acceptance percentage.

---

# 3. Execution model — do real work

Use this execution sequence:

**Phase A — Baseline and gap extraction**

- Extract every existing Outcome and AC for all seven Tasks.
- Map each AC to the current source implementation and existing tests.
- Identify exactly what remains incomplete.
- Separate:
  - implementation defects;
  - missing regression coverage;
  - missing source-level contracts;
  - missing installed-target evidence;
  - owner-only decisions or evidence;
  - historical findings that have already been superseded.
- Do not reopen already settled owner decisions.
- Do not repeat an inventory already completed for the same target unless a specific regression or changed environment justifies it.

**Phase B — Technical implementation**

Implement all changes that are:

- within the original Task scope;
- supported by an approved architectural decision;
- safe to perform in the local repository;
- independent of unavailable owner-only data or approvals.

This includes source code, ORM behavior, services, transaction boundaries, query logic, validation, migration source, tests and technical documentation when justified by the original Task Outcomes.

Do not leave an actionable defect as a recommendation when it can be safely fixed.

**Phase C — Regression and validation**

- Add tests for every material correction.
- Run focused tests where permitted.
- Use isolated temporary databases and synthetic fixtures for database and migration tests.
- Verify both clean-install and historical-v9 lineage behavior.
- Do not claim a test passed unless you actually ran it and have its output.

**Phase D — Evidence and reconciliation**

- Map every Task/AC to implementation, test, evidence and remaining blocker.
- Update the N1 report with actual results.
- Update the Master Packet only when the evidence supports a change.
- Prepare one consolidated PowerShell command for owner-reserved tests.
- Keep the remaining owner actions precise and minimal.

Do not turn this assignment into a multi-round audit. Perform the complete pass in one coherent execution.

---

# 4. Task 002 — DB-AUD-002
## FinancialPeriod and Report/Period audit

### Existing known state

The canonical Excel path already assigns a period to each `CanonicalFinancialFact` using explicit temporal evidence and validates company fiscal-calendar rules.

The legacy path still has a single-period limitation:

- `Report.financial_period_id` is required.
- Legacy RawFinancialFact ingestion associates facts with the report-level period.
- This is not equivalent to independently assigning a period to every financial value.
- Some existing consumer logic has relied on period IDs for chronological ordering.
- Jalali direct-SQL validation must be evaluated separately from application-level validation.

The earlier local inventory for the already-declared application target is recorded in the Master Packet. Do not repeat it without a concrete reason.

### Required work

1. Inspect every current period-related model and relationship.
2. Inspect all current writers and readers of:
   - `FinancialPeriod`;
   - `CanonicalFinancialPeriod`;
   - `Report.financial_period_id`;
   - `RawFinancialFact.period_id`;
   - `CanonicalFinancialFact.period_id`.
3. Search the entire repository for period creation, lookup, selection, ordering and serialization.
4. Identify remaining consumers outside the previously audited forecast, valuation, decision and TTM paths.
5. Inspect all period-related API/DTO/adapter contracts.
6. Verify chronological ordering uses actual temporal values, not numeric IDs or insertion order.
7. Verify that YTD and standalone semantics are not conflated.
8. Verify fiscal-year rules and Jalali calendar boundaries.
9. Verify that a multi-period workbook can preserve a distinct period for every relevant financial value.
10. Identify all paths that still force a single report-level period and determine whether they are:
    - valid legacy compatibility;
    - active defects;
    - safely replaceable under an existing approved contract.

### Implementation expectations

Fix actionable query and ordering defects when their correct behavior is already determined by approved decisions.

Add regression tests for chronological ordering, period association and consumer behavior.

Do not invent a primary-period rule or infer periods from column order, publication date, report title or numeric sequence.

If a schema or relationship change is necessary but not already authorized by an approved contract, document the exact required change and its consequences. Do not silently choose a new data model.

### Required result

A repository-wide period-consumer inventory, corrected actionable defects, regression tests and an explicit list of remaining legacy constraints.

---

# 5. Task 004 — DB-AUD-004
## ReportVersion, publication, correction and PIT

### Existing known state

The canonical Stage 5 path applies publication cutoff before version ranking and rejects invalid audit/restatement states.

Legacy selectors use shared selection helpers in the paths already reviewed.

However, real sanitized Report/ReportVersion evidence covering publication, correction, replay and supersession is incomplete.

The existing installed local target has known schema characteristics recorded in the Master Packet. Do not confuse an absent legacy column with a stored UNKNOWN value.

### Required work

1. Inspect all ReportVersion models and their constraints.
2. Inspect all creation, update, correction, replay and supersession paths.
3. Inspect every PIT selector and downstream query in the repository.
4. Identify all consumers that independently select the latest report or report version.
5. Verify publication datetime, availability cutoff and effective-time handling.
6. Verify audit/restatement/current/supersedes semantics.
7. Verify that a correction cannot silently overwrite a previously published version.
8. Verify that replay is idempotent and uses stable source identity.
9. Verify that supersession lineage is complete and unambiguous.
10. Verify that no PIT query selects a future publication relative to its cutoff.
11. Verify that a missing or ambiguous identity fails closed where the contract requires it.
12. Verify that period identity and ReportVersion identity are not incorrectly conflated.

### Implementation expectations

Fix defects in current selectors, writers, validation and tests when the required behavior is already approved.

Add regression coverage for:

- publication cutoff;
- correction and replay;
- supersession;
- duplicate or disconnected lineage;
- ambiguous version identity;
- PIT selection;
- future publication exclusion;
- missing required provenance.

Do not manufacture real ReportVersion identities or source publication evidence.

### Required result

A complete current-source PIT caller inventory, corrected actionable behavior and regression evidence. Missing real-source evidence must remain an explicit owner-only blocker.

---

# 6. Task 005 — DB-AUD-005
## Actual database environments and installed-state inventory

### Existing known state

The owner previously confirmed that there is one application database and that the main application is not used as a development database.

A read-only inventory of the declared local application target has already been supplied.

That evidence includes:

- resolved local SQLite file path;
- SQLite version;
- migration ledger through v13;
- historical-v9 lineage classification;
- integrity and foreign-key checks;
- selected table counts and installed structures;
- Forecast output tables absent in that inspected target.

It does not prove that the live application process necessarily uses that exact connection, nor does it prove every later migration has been installed.

### Required work

1. Inspect current database configuration and connection creation.
2. Identify all actual connection override mechanisms:
   - environment variables;
   - configuration files;
   - launcher arguments;
   - working-directory behavior;
   - runtime engine construction.
3. Determine whether the application can use a database URL different from the statically declared URL.
4. Inspect migration-state tooling and verify that lineage classification is correct.
5. Inspect whether read-only inventory tools fail closed on unknown or ambiguous lineage.
6. Verify that inventory scripts do not create a missing SQLite file accidentally.
7. Verify that all read-only inspection connections actually enable query-only behavior before inspection.
8. Verify that integrity, FK and migration-ledger checks are reported separately.
9. Do not repeat the already supplied inventory of the same local target.
10. Only request a new owner inventory if a new target, changed connection or genuine missing evidence is identified.

### Implementation expectations

Improve read-only inspection tooling if it has defects.

Tests must use disposable synthetic SQLite files.

Do not open, inspect or modify the operational application database yourself.

### Required result

A precise inventory of the actual configured application scope, known connection-identity limitations and reliable read-only tooling.

Do not claim all deployment environments are verified if the evidence only covers one local target.

---

# 7. Task 008 — DB-DES-003
## Report/Period and multi-period logical contract

### Existing known state

The Architecture and current design material already establish major concepts:

- Jalali fiscal-period semantics;
- INSTANT versus DURATION;
- temporal basis at the Fact level;
- YTD versus STANDALONE;
- comparative facts;
- PIT and immutable report versions;
- per-Fact period association in the canonical path.

The legacy Report-level period relationship remains a compatibility limitation.

Some physical enforcement and direct-SQL boundaries remain incomplete.

### Required work

1. Reconcile the current design document with the actual Architecture contract.
2. Inspect all temporal fields and relationships in the ORM.
3. Verify that every canonical fact has an unambiguous period identity.
4. Verify that the temporal basis is represented at the correct level.
5. Verify that YTD and standalone conversion rules are not inferred without evidence.
6. Verify fiscal-year boundaries and the approved 12-month fiscal-year rule.
7. Verify Jalali interval validation, including impossible day/month combinations and leap-year behavior.
8. Inspect direct-SQL enforcement separately from Python-level validation.
9. Inspect ReportVersion and period association for comparative and corrected reports.
10. Identify consumers that still depend on the legacy report-level period.
11. Verify compatibility between the period contract and Forecast/TTM consumers.
12. Reconcile the current contract with all applicable Architecture amendments.

### Implementation expectations

Fix contract violations that are already fully determined by the approved Architecture.

Add tests for temporal interval validation, period ownership, PIT compatibility and invalid direct-SQL cases where current approved schema rules support them.

Do not invent a new fiscal calendar, transition-year exception or YTD conversion rule.

If a physical schema change is necessary but requires an unresolved architectural decision, provide the exact proposed change, affected tables, migration implications and rollback/preservation requirements. Do not implement an unapproved design.

### Required result

A reconciled logical contract, a current implementation crosswalk and a complete list of remaining physical enforcement gaps.

---

# 8. Task 010 — DB-DES-005
## IngestionRun, transaction ownership and atomicity

### Existing known state

Several ingestion paths already have transactional behavior:

- Market/FX batch ingestion;
- canonical Excel Writer;
- CODAL legacy ingestion with durable STARTED and FAILED audit behavior.

The remaining concern is consistency across all actual ingestion entry points and callers.

### Required work

Inspect every ingestion entry point and every writer that persists business data.

At minimum, inspect:

- CODAL legacy ingestion;
- canonical Excel ingestion;
- Market ingestion;
- FX ingestion;
- ShareHistory paths, if any;
- CorporateAction paths, if any;
- shared run-tracking helpers;
- API and service callers;
- retry and replay paths.

For each path determine:

1. Who owns the transaction?
2. When is STARTED persisted?
3. Which business records are committed atomically?
4. What happens after a parser, validation or persistence failure?
5. Does rollback remove all partially written business data?
6. Is FAILED persisted durably after rollback?
7. Are error codes and diagnostic details consistent?
8. Are row counts and batch counts accurate?
9. Can retries create duplicate data?
10. Can concurrent submissions create conflicting records?
11. Is source identity or fingerprint persisted where the contract requires it?
12. Are corrections and late arrivals handled consistently?
13. Can an API caller accidentally commit part of a batch?
14. Is transaction ownership duplicated or ambiguous across service layers?

### Implementation expectations

Fix inconsistent transaction boundaries and failure handling when the correct behavior is already defined by the current contract.

Add tests for:

- successful batch;
- failure before persistence;
- failure during persistence;
- rollback of partial writes;
- durable FAILED audit;
- duplicate/replay;
- retry behavior;
- concurrency where supported;
- accurate run counts and failure metadata.

Preserve the settled manual ShareHistory policy.

Do not invent a CorporateAction operational writer if no approved ingestion path exists.

### Required result

A repository-wide transaction ownership matrix, consistent actionable behavior and focused regression coverage.

---

# 9. Task 011 — DB-MIG-001
## Forward migration and data compatibility plan

This Task must produce an executable, target-aware migration plan, not just a generic document.

### Known migration concerns

The current source contains two migration lineages:

- clean installation;
- historical-v9 continuation.

Current source extends beyond the owner-verified v13 recovery/restore evidence.

The migration history includes sensitive operations:

- Migration 17/18: specialized `company_table_template` rebuild.
- Migration 18/19: removal of `forecast_versions` and `forecast_input_refs`.

The Forecast tables are absent in the previously inspected sole application database, but that does not prove they are absent in every possible target or authorize deletion elsewhere.

### Required work

1. Inspect the complete migration runner.
2. Inspect every migration file in both lineages.
3. Build an exact version/name/dependency map.
4. Identify the current head of each lineage.
5. Verify the migration runner's handling of:
   - empty databases;
   - legacy databases with no ledger;
   - partial migration;
   - duplicate ledger entries;
   - unknown versions;
   - failed migration;
   - interrupted migration;
   - rollback limitations.
6. Inspect migration 17/18 rebuild behavior in detail.
7. Identify every source table, row, index, trigger, FK and custom schema object that must survive the rebuild.
8. Inspect migration 18/19 Forecast-table removal.
9. Identify all callers and dependencies of the Forecast tables.
10. Define the required preflight counts and preservation checks.
11. Define exact target-specific prerequisites for any future deployment.
12. Distinguish:
    - source-defined lineage;
    - installed target lineage;
    - owner-run recovery evidence;
    - isolated synthetic rehearsal.
13. Verify that the forward plan is consistent with the actual current migration code.
14. Review the existing migration plan and update it rather than creating duplicate planning documents.

### Required deliverable

A complete forward-only plan with:

- migration sequence;
- lineage-specific behavior;
- preflight requirements;
- source and target schema comparison;
- data preservation matrix;
- expected row counts;
- index/trigger/FK preservation;
- rollback and recovery limitations;
- exact owner approvals;
- verification criteria;
- explicit stop conditions.

### Hard rule

No destructive migration may proceed without explicit owner approval and evidence-based disposition of the affected data.

Do not remove or rewrite migration history to make the plan appear clean.

---

# 10. Task 012 — DB-MIG-002
## Approved migration implementation and isolated rehearsal

Task 012 must not be treated as complete merely because migration files exist or individual tests pass.

### Required work

1. Inspect all current migration implementations.
2. Identify every migration after the last owner-verified installed/recovery version.
3. Verify the clean lineage from its actual starting point to current head.
4. Verify the historical-v9 lineage from its actual supported starting point to current head.
5. Rehearse migrations using disposable temporary SQLite databases only.
6. Exercise the actual migration runner, not only helper functions.
7. Include representative pre-existing data and custom schema objects where relevant.
8. Verify preservation across Migration 17/18 rebuild.
9. Verify the Forecast-table removal boundary with:
   - empty Forecast tables;
   - populated Forecast tables;
   - linked input references;
   - custom indexes/triggers where applicable.
10. Verify foreign-key integrity after each relevant migration.
11. Verify exact migration ledger sequence and lineage classification.
12. Verify idempotent behavior or explicit refusal on repeated/partial execution, according to the existing contract.
13. Test interruption and failure behavior using disposable databases.
14. Capture exact source revision and test output.
15. Identify any current migration that cannot be safely rehearsed because its required owner decision or preservation evidence is missing.

### Implementation expectations

Fix migration defects and add regression tests when the required behavior is already authorized and unambiguous.

A migration test must use an isolated temporary database. It must never connect to the operational application DB.

Do not claim the operational DB has been migrated.

Do not treat a synthetic test as proof that an owner-approved production data disposition exists.

### Required result

A repeatable, evidence-backed rehearsal of both supported lineages to current source head, with explicit limitations and remaining owner-only gates.

---

# 11. Cross-task integration

The seven Tasks must not be implemented independently when they share the same contract.

Explicitly reconcile these relationships:

1. Task 002 ↔ Task 008: period identity, fiscal calendar and legacy/canonical period ownership.
2. Task 002 ↔ Task 004: period selection versus ReportVersion publication and PIT.
3. Task 004 ↔ Task 010: correction/replay and ingestion audit identity.
4. Task 008 ↔ Task 010: per-Fact temporal identity and transactional persistence.
5. Task 005 ↔ Task 011: actual installed-target inventory and migration planning.
6. Task 011 ↔ Task 012: forward plan, preservation gates and real isolated rehearsal.
7. Task 002/004/008/010 ↔ Task 012: migration changes must preserve the contracts implemented by the runtime.

Do not create duplicate abstractions for the same responsibility.

Prefer shared, deterministic helpers where the existing architecture supports them.

---

# 12. Safety and authorization boundaries

These boundaries are mandatory.

## Operational database

- Do not open or connect to the operational application database.
- Do not access its backups, recovery databases, WAL or SHM files.
- Do not run migration commands against any real application database.
- Do not write, delete, backfill, rewrite or tombstone operational data.
- Do not run scripts that may create a missing application SQLite file.
- Do not assume a database path is safe merely because it looks like a test path.

## Schema and migration

You may inspect and test existing migration source.

You may implement a schema or migration change only when it is directly required by an existing approved Task Outcome and the current Architecture contract.

If an unresolved owner decision, data-preservation question or destructive consequence exists, do not implement or execute that change. Prepare the complete technical proposal and stop at that gate.

Never execute a migration against an operational or owner-managed target.

## Data

- Use synthetic fixtures only.
- Preserve all existing data in test fixtures unless the test explicitly tests a destructive migration using disposable data.
- Never create fake owner approvals or real-source evidence.

## Source control

- Work on the existing local branch.
- Leave all modifications uncommitted.
- Do not create commits, push, merge or open pull requests.
- The repository owner is solely responsible for commits.
- Do not require a commit or commit message as an acceptance criterion.

## Tests

- Inspect the existing test policy before execution.
- Do not run tests explicitly reserved for owner execution.
- Do not claim success based on an old test result.
- Do not weaken, skip or delete tests to obtain a passing result.
- Do not change fixtures merely to hide a real contract violation.

---

# 13. Maximum useful implementation standard

Do not stop at the first blocker.

For every Task, divide the work into:

**A. Agent-actionable**

Work that can be implemented and verified using the repository, approved contracts and synthetic fixtures.

**B. Owner-only**

Work that genuinely requires an owner decision, private source artifact, approved production evidence or explicit operational authorization.

Complete A before reporting B.

For owner-only items, provide:

- the exact missing decision or evidence;
- why it is necessary;
- the exact minimum artifact or answer needed;
- which AC or exit condition it blocks;
- what can proceed independently.

Do not ask the owner to repeat decisions already recorded in the Master Packet.

Do not leave an owner-only blocker vague.

---

# 14. Test and verification strategy

First inspect the actual test layout and existing owner-run restrictions.

Then prepare:

1. Focused tests for each changed component.
2. Cross-task regression tests for period/PIT/atomicity interactions.
3. Migration tests for clean and historical-v9 lineages using temporary databases.
4. Integrity and FK verification.
5. A final consolidated owner-run PowerShell command.

Use the actual current project environment and existing test conventions.

Do not assume the old Python, SQLAlchemy, SQLite or pytest versions are still current. Verify the local environment before choosing commands.

Avoid repeatedly running the entire suite after every small edit.

Prefer one coherent focused regression bundle after implementation is complete.

The final owner-run command must be PowerShell-compatible and must include only the tests that genuinely need owner execution.

---

# 15. Required evidence and deliverables

Update the existing:

`database/reports/waves/WAVE_N1_REPORT.md`

Do not create multiple redundant audit or progress reports.

The updated report must contain:

## A. Task-level disposition

For each of the seven Tasks:

- original Outcome and AC references;
- initial status;
- actual residual gaps;
- files inspected;
- files changed;
- implementation completed;
- tests added;
- tests actually executed;
- exact results;
- remaining blockers;
- proposed disposition;
- whether the formal status can legitimately change.

## B. Implementation map

Use this structure:

| Task/AC | Existing contract | Source location | Change | Regression test | Evidence | Result |
|---|---|---|---|---|---|---|

Do not leave any Task without an explicit row or an explicit explanation of why no code change was appropriate.

## C. Migration evidence

Provide separate clean and historical-v9 results:

- starting revision and ledger;
- final revision and ledger;
- migration sequence;
- preserved schema/data evidence;
- FK and integrity results;
- test output;
- limitations.

## D. Owner-only blockers

List only genuine remaining owner actions.

Do not include already supplied evidence as a request.

## E. Final verification command

Provide one consolidated PowerShell command for the owner-reserved tests.

Do not ask the owner to run multiple overlapping test commands.

---

# 16. Master Packet reconciliation

After the work is complete:

1. Update only the N1-related portions of the Master Packet that are supported by new evidence.
2. Preserve all formal Task statuses unless their original Outcomes and ACs are demonstrably satisfied.
3. Do not promote a Task based solely on a successful test run.
4. Do not change acceptance denominators.
5. If an AC denominator is unavailable, retain `NOT BASELINED`.
6. Ensure the N1 report and Master Packet do not contradict each other.
7. Preserve historical decisions and evidence; do not delete old wave reports.

The current N1 Wave status must not be represented as accepted until all seven Tasks have been reconciled against their original Outcomes and ACs.

---

# 17. Final response and handoff

At the end:

- Update `reply.md` as the local handoff.
- Keep it concise but complete.
- Do not create extra temporary reports.
- Do not commit any changes.
- Do not claim an owner-only action has been performed.

The final handoff must state:

1. Whether all seven N1 Tasks were addressed.
2. How many agent-actionable gaps were fixed.
3. How many regression tests were added.
4. Exact tests actually executed and their results.
5. Which Task/AC items remain blocked and why.
6. Which source files changed.
7. Whether any schema or migration source changed, and why.
8. Whether any operational database was accessed (the expected answer is NO).
9. Whether any migration was executed against a real database (the expected answer is NO).
10. The exact owner-run PowerShell command.
11. The exact current source revision used for the work.
12. Confirmation that all modifications remain uncommitted.

**Do not end the assignment with a list of recommendations when implementation is possible. Execute the work, verify it, and report only the actual remaining blockers.**