# W3 — Owner Evidence Reconciliation & Design-Gate Completion

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Governing protocol: `database/PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md`  
Wave report: `database/reports/waves/WAVE_W3_REPORT.md`  
Member Tasks: 002, 004, 008, 010

## Mission

Complete the W3 post-owner-run reconciliation and resolve every agent-actionable deficiency in its pre-execution design gate and acceptance-criteria baseline.

This is one coordinated reconciliation/design task. Do not start a new implementation wave, do not create a new implementation prompt, and do not modify production code, ORM models, schemas, migrations, or database data.

The owner has reported the following results in `reply.md`:

- Partition 1: 104 passed; 6 test modules.
- Partition 2: 93 passed; 6 test modules.
- Partition 3: 385 passed; 6 test modules.
- Total: 582 passed, zero failures, 18 distinct test modules.

Record the exact commands, test module lists, reported durations and results from `reply.md`. Attribute these results to the owner and to the revision actually tested only if that revision can be established. Do not infer a local Git SHA from the report.

## Mandatory rules

1. Read the current Master Packet, architecture contract, W3 report, all four member Task records, DB-DES-003, DB-DES-005, DB-AUD-002, DB-AUD-003/004, DB-TEST-002, current source and the governing execution protocol.
2. Preserve the original Task Outcomes and all existing authoritative AC wording. Do not invent, weaken, silently split, merge or remove acceptance criteria.
3. Do not mark a Task or Wave DONE merely because 582 tests passed.
4. Do not claim production database, installed-schema, concurrency, real-workbook or operational acceptance from temporary test fixtures.
5. Do not run pytest, migrations, database commands or operational database access. These are owner-reserved.
6. Do not reopen completed Tasks or settled owner decisions unless reproducible evidence demonstrates a regression.
7. Do not leave independently resolvable work as PARTIAL/BLOCKED merely to defer it. Complete all agent-actionable work in this task.
8. No push or merge. Do not alter unrelated W2 work or its current owner verification.

## Phase A — Verify owner evidence

Inspect `reply.md` and the exact W3 test partition definitions in `WAVE_W3_REPORT.md`.

Verify that:
- all 18 contracted test modules appear exactly once across the three partitions;
- there are no omissions or duplicate modules;
- each partition uses its own `--basetemp`;
- the reported results sum to 582 passed and zero failed;
- the report does not overstate what those tests establish.

Inspect relevant fixtures and test setup to determine whether parallel execution is actually isolated with respect to shared databases, files, ports, environment variables, caches and other mutable resources. Separate basetemp directories alone are not proof of isolation.

If source inspection cannot establish isolation, record that limitation explicitly. Do not retroactively invalidate the reported test results; distinguish successful execution from proven parallel isolation.

## Phase B — Complete the authoritative AC inventory

For Tasks 002, 004, 008 and 010:

1. Extract each Task's official Outcome and all existing authoritative acceptance requirements from the Master Packet and linked normative contracts.
2. Distinguish:
   - formal existing Task ACs;
   - linked architecture/contract requirements;
   - audit scope and implementation observations;
   - execution and owner-verification gates.
3. Do not convert narrative scope into invented formal ACs without an explicit, traceable task-design reconciliation.
4. Resolve the current `NOT BASELINED` condition wherever the authoritative documents provide enough information.
5. Where the authoritative source genuinely lacks a criterion or owner decision, identify the exact missing item, its authority, why it cannot be inferred, and the minimum owner action needed.
6. Keep blocked criteria in the denominator. Never improve progress by excluding unresolved criteria.
7. If a Task cannot be baselined without a new owner decision, preserve `NOT BASELINED` and explain the exact decision required.

Produce a complete traceability matrix:

`Task / AC → Authoritative source → Current implementation/source files → Required outcome or gap → Existing/new test evidence → Owner evidence → Closure rule`

Every row must be traceable to an existing authoritative requirement or be explicitly labeled as a proposed task-design clarification awaiting approval. Do not present proposals as approved ACs.

## Phase C — Full current-source and caller crosswalk

Complete the remaining agent-actionable source inventory for all four Tasks.

### Task 002 — DB-AUD-002
Inspect all period-related:
- models and ORM relationships;
- repositories, queries and services;
- DTOs and adapters;
- ingestion entry points and callers;
- forecast, valuation and decision consumers;
- tests and schema constraints.

Separate canonical Excel period assignment from the legacy CODAL/RawFinancialFact path. Identify all callers still relying on one Report-level period or Gregorian period fields. Record the exact source locations and the consequence for the original Task Outcome.

### Task 004 — DB-AUD-004
Inventory all report/version/PIT readers and writers, including:
- legacy Report and ReportVersion selection;
- canonical ReportVersion selection;
- forecast and other downstream query consumers;
- publication cutoff handling;
- audited/restated/UNKNOWN metadata;
- per-Report version coherence;
- tie behavior;
- replay, correction and late-arrival behavior.

Identify which gaps are implementation defects, which are contract/design decisions, and which require real owner evidence.

### Task 008 — DB-DES-003
Cross-check the complete logical period contract against:
- canonical FinancialPeriod and FinancialFact persistence;
- direct-SQL constraints;
- Jalali calendar validation;
- Company fiscal-calendar model and services;
- legacy period coexistence;
- consumer behavior and period selectors.

Do not design or implement a migration. Do not assume that Gregorian date fields or SQLite tests satisfy Jalali direct-SQL acceptance.

### Task 010 — DB-DES-005
Inventory every ingestion unit and writer/caller relevant to:
- STARTED/COMPLETED/FAILED durability;
- transaction ownership and rollback;
- idempotency and replay fingerprints;
- revision and late-arrival behavior;
- batch atomicity;
- retry and concurrency;
- ShareHistory and CorporateAction ingestion boundaries.

Explicitly distinguish the proven Market/FX and canonical Excel paths from the remaining legacy CODAL and Share/CorporateAction gaps.

## Phase D — Owner Request Package

Consolidate every remaining owner-only action into one W3 package. For each item specify:

- exact Task and AC blocked;
- exact read-only command or evidence requested;
- required environment and inputs;
- expected output format;
- acceptance threshold;
- how the result will be verified;
- whether the action requires a policy/design decision rather than evidence.

At minimum, reassess the following known requests:

1. Tasks 002/008: installed-schema and read-only evidence for legacy/canonical period tables, Company fiscal-calendar rows and relevant counts; representative approved multi-period workbook and revision evidence.
2. Task 004: sanitized Report/ReportVersion identity inventory with publication time, audit/restatement status, stable source IDs and fingerprints.
3. Task 010: explicit owner disposition of whether manual ShareHistory is an IngestionRun unit, and evidence of the actual CorporateAction ingestion path and batch boundary.

Do not request sensitive raw financial rows. Do not ask the owner to repeat evidence already present and valid in the repository.

For any owner decision, state the exact alternatives and their technical consequences without choosing on the owner's behalf.

## Phase E — Reconciliation and documentation

Update the existing W3 report and the relevant authoritative/index documents only where new verified evidence or a necessary design clarification justifies a change.

Required outputs:
- exact owner test results and commands;
- the verified 18-module partition union;
- parallel-isolation assessment and limitations;
- complete AC inventory and traceability matrix, or exact unresolved baseline gaps;
- current-source/caller crosswalk;
- consolidated Owner Request Package;
- objective W3 exit criteria;
- explicit separation of delivery, test verification, installed-environment evidence, Task closure and Wave closure.

Reconcile the Task Checklist Register and Master Packet without changing formal Task statuses unless the original Outcome/AC and all required verification evidence genuinely support the change.

Append one consolidated Work Log entry. Avoid duplicate or conflicting entries. Do not create parallel status documents.

## Required final report

Report:

1. Files inspected and changed.
2. Owner test evidence: 582 passed / zero failed, with exact partition reconciliation.
3. AC baseline status for each of Tasks 002, 004, 008 and 010.
4. Traceability matrix completeness.
5. Agent-actionable gaps resolved in this run.
6. Exact remaining owner-only evidence and decisions.
7. W3 status and why it is or is not eligible for closure.
8. Whether a future implementation prompt is now justified.

Do not issue a new implementation prompt as part of this task. If the design gate is still incomplete, identify the exact unresolved authority or owner decision. If it is complete, provide the evidence that makes W3 eligible for its next authorized step.

Before finishing, inspect the complete diff for scope violations, contradictory status statements, invented ACs, duplicated evidence and unsupported closure claims.