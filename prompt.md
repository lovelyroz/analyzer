# PROMPT 12 — BANK Canonical Pipeline & Database Acceptance Consolidation

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Project root: `analyzer`

## Mission

Perform one coordinated implementation and source-level acceptance pass across database migration/schema alignment and the BANK Excel-to-canonical ingestion pipeline.

The goal is to make the maximum verifiable progress across Tasks 011, 012, 013, 014, 015, 016, 017, 018 and 019 in one execution.

This is an implementation and test-definition task, not a report-only exercise.

Do not split the work into a sequence of new prompts. Inspect the complete authorized scope, identify direct dependencies, implement all safe and sufficiently specified improvements, add regression tests, and update the relevant technical reports in this execution.

Do not claim that owner-only or physical-database acceptance has been achieved without the required evidence.

---

# BLOCK A — AGENT INSTRUCTIONS

## 0. Mandatory operating rules

1. Read `index.md` first and `WORKFLOW_RULES.md` second.
2. Read the supplied Master Working Packet and the supplied task-specific contracts before changing code.
3. Treat the current Master Working Packet and approved owner decisions as authoritative.
4. Current implementation scope is BANK only.
5. Excel `.xlsx` and CSV are the supported input formats. PDF extraction must not be introduced or restored.
6. Do not persist derived analytical outputs as reported input facts.
7. Do not introduce raw uploaded-file archiving.
8. Do not reopen settled owner decisions or invent missing business rules.
9. Do not use fuzzy matching or silent fallback where an exact approved identity/mapping is required.
10. Do not perform repository-wide searches. Inspect only the supplied files and their direct dependencies.
11. Before opening any additional file, record its exact repository path and a concise technical reason in the designated task report or `reply.md`. This is read-only dependency discovery, not permission to expand the change scope.
12. Do not modify `WORKFLOW_RULES.md`, `STAGE7_MASTER_WORKING_PACKET.md`, `index.md`, `reply.md`, `zErrors.md`, or `temp.md`.
13. Do not run tests, benchmarks, scripts, migrations, database inspection, or database operations.
14. Do not perform Git operations, commits, pushes, branch changes, or repository configuration changes.
15. Do not modify any live, backup, staging, working, recovery, or user database.
16. Do not add dependencies.
17. Do not change an existing migration's behavior or identifier after it has been released. If a genuine schema defect requires correction, use a new forward-only migration with both supported lineage paths, after proving the need from source.
18. Do not mark any Master Packet Task DONE/PARTIAL/OPEN or change dashboard percentages. ChatGPT will reconcile status after reviewing your evidence and the owner's test results.

### Important database safeguards

The historical v9 lineage is distinct from the current clean-install lineage.

- Clean lineage currently ends at migration 15.
- Historical-v9 continuation currently ends at migration 16.
- Preserve both lineages and their migration names.
- Do not rewrite historical migration definitions.
- Do not infer or recreate the unrecovered historical `codal_excel_source_metadata` migration.
- Preserve legacy tables and data.
- Preserve all eight non-BANK fractional METALS raw rows: IDs 246, 264, 270, 288, 450, 454, 459 and 466. Do not convert, round, delete or rewrite them.
- Do not infer missing historical template IDs or backfill old canonical report versions with guessed template identities.

No migration execution or physical database acceptance is authorized in this prompt.

---

## 1. Task 013 — DB-MIG-003: complete source-level ORM/schema alignment

Review the current ORM models, migration runner, persistent template repository, lifecycle service and audit report against:

- `DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
- `DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md`
- the relevant approved canonical contracts.

The latest owner-run result is 20 passed in 6.99s for:

`src/tests/test_template_catalog_repository.py`  
`src/tests/test_historical_v9_recovery_lineage.py`

Do not repeat that result as new evidence and do not assume it establishes physical schema acceptance.

### Required work

1. Build a complete, explicit acceptance matrix for the persistent template catalog:
   - ORM table/column definitions
   - primary and foreign keys
   - uniqueness and partial indexes
   - CHECK constraints
   - migration-created indexes and triggers
   - direct-SQL INSERT/UPDATE/DELETE guards
   - lifecycle transitions
   - header inheritance
   - extraction-span ownership
   - BODY containment
   - effective column-slot resolution
   - clean-install and historical-v9 migration paths.

2. Compare ORM declarations against the actual migration DDL in source. Distinguish:
   - ORM-declared objects
   - migration-only objects
   - intentional differences
   - missing or contradictory enforcement.

3. Review whether the current tests exercise both migration lineages behaviorally, not merely by checking trigger existence.

4. Identify any remaining direct-SQL mutation route that could invalidate an already-approved template or an existing extraction span.

5. Check that repository-level validation and database-level trigger enforcement agree. Do not rely on repository validation alone.

6. Check that template version identity, company/report-type ownership, approval state and report-version reference cannot silently cross scopes.

7. Reconcile the implemented `canonical_*` entities with the approved logical and physical contracts. Do not create duplicate tables or redesign canonical facts merely to make names match.

8. Add regression tests for every concrete, source-proven defect found.

9. If a correction needs a new migration, add both clean and historical-v9 forward migration definitions, with correct sequencing and independent migration names. Do not change any previously numbered migration.

### Physical acceptance boundary

Physical ORM/schema comparison against persistent disposable databases remains owner-only.

If a useful read-only comparison utility or disposable-database acceptance test is missing, implement it or add its test definition, but do not execute it.

The final report must clearly distinguish source-level alignment from physical schema acceptance.

---

## 2. Task 011 — DB-MIG-001: consolidate migration and data-compatibility plan

Review the existing forward migration plan against the current source and owner-recorded evidence.

Update the plan only where current source or documented owner evidence proves an outdated statement.

Consolidate the remaining gates into a concise, actionable matrix:

- recovered historical v9 lineage: known versus unknown
- target schema and migration ledger evidence
- current clean and historical-v9 migration paths
- retained legacy data and tables
- external consumers and deployment-side custom objects
- `CODAL_XLSX_TEMP_TEST` report disposition
- canonical versus legacy data paths
- migration backup, rehearsal and recovery requirements
- owner-only approvals still required.

Do not invent answers to owner decisions.

In particular:

- The exact historical v9 implementation remains unrecovered.
- Repository-level consumer inspection does not prove absence of external consumers.
- The two `CODAL_XLSX_TEMP_TEST` reports must not be reclassified, deleted or archived without owner disposition.
- No production migration is authorized.

Produce a compact table identifying each gate as:
`SOURCE_VERIFIED`, `OWNER_EVIDENCE_REQUIRED`, `OWNER_DECISION_REQUIRED`, or `NOT_ESTABLISHED`.

Do not close Task 011 merely because the written plan is comprehensive.

---

## 3. Task 012 — DB-MIG-002: implementation and migration-lineage audit

Audit the current migration implementation and its tests as source code only.

Required:

1. Reconcile every migration number and name in the runner with both supported lineages.
2. Verify that migration preconditions are checked before destructive or structural DDL.
3. Verify transaction boundaries and failure behavior.
4. Verify that unsupported historical states fail closed.
5. Verify that no existing records are silently rewritten, inferred, reclassified or discarded.
6. Verify that the catalog migrations follow the correct predecessors in both lineages.
7. Verify idempotency and repeat-invocation behavior where required.
8. Identify missing regression coverage and add it when the behavior is already fully specified.
9. Provide a precise owner-run acceptance plan for the remaining physical migration work.

Do not execute migrations or databases.

Do not claim Task 012 is complete. The owner must separately authorize and perform any remaining database rehearsal or migration action.

---

## 4. Task 014 — DB-ING-001: canonical input construction

Review the Excel DTO, canonical input builder, temporal allocation, numeric parsing and provenance path against the approved contracts.

Required:

1. Confirm the DTO preserves literal text, native numeric values and blank state without conflating zero and blank.
2. Confirm formulas are rejected and unsupported cell kinds remain fail-closed.
3. Confirm numeric interpretation uses Decimal and the approved integer persistence policy:
   - ROUND_HALF_UP
   - no binary-float arithmetic for financial parsing
   - signed 64-bit overflow rejection
   - source decimal representation retained in provenance.
4. Confirm fiscal calendar and period allocation are explicit and never inferred from ambiguous data.
5. Confirm multi-period report facts preserve their own temporal identity and basis.
6. Confirm extraction ownership is explicit and no cell is admitted twice.
7. Confirm parser failures and ambiguous values reject the complete report unit where required.
8. Implement only concrete defects supported by approved contracts.
9. Add focused regression tests for implemented corrections.

Do not invent locale parsing rules or company-specific semantic mappings that are not approved.

---

## 5. Task 015 — DB-ING-002: canonical admission and persistence alignment

Review the complete path from canonical admission to the canonical writer.

Verify:

- all-or-nothing admission
- validation before persistence
- explicit approval references
- report/company/industry/report-type scope
- provenance completeness
- ZERO_FALLBACK versus actual zero
- OTHER_* handling
- correction and replay identity
- idempotency and duplicate/conflict behavior
- transaction ownership
- failure audit behavior
- no derived analytical output persistence
- no raw uploaded-file archive.

Pay particular attention to whether the persistent writer actually enforces the same rules as the pure admission layer.

Where a source-proven gap exists and the approved contract is sufficient, implement the correction and add tests.

Do not weaken fail-closed behavior to make existing fixtures pass.

Do not create a parallel persistence path.

---

## 6. Task 016 — DB-ING-003: complete the Excel adapter-to-writer source path

Review the connected pipeline:

Reader → DTO → exact approved template resolution → deterministic matching → explicit extraction coordinates/specification → canonical input → admission → canonical writer.

Required:

1. Verify every transition passes explicit identity and provenance.
2. Verify exact approved template resolution is mandatory for production persistence.
3. Verify company and report type cannot change between template resolution and writer validation.
4. Verify ambiguous candidate cells or unmapped in-scope values reject the complete report.
5. Verify the adapter does not infer financial meaning from display titles or coordinates alone.
6. Verify the adapter does not silently use a draft, retired, missing or ambiguous template.
7. Verify the exact template version used is persisted on the canonical report version.
8. Verify no old report version receives an inferred template identity.
9. Verify temporal meaning and semantic mappings are explicit rather than reconstructed from geometry.
10. Identify the remaining gap between the implemented pipeline and a real production BANK workbook.

Implement all source-level fixes that are already specified.

Do not approve Parsian or any other candidate template. The Parsian template remains `CANDIDATE_ONLY_NOT_APPROVED` until the owner's separate approval and evidence requirements are satisfied.

Do not claim end-to-end production acceptance without an approved production template, semantic mapping, temporal mapping and owner-run real-workbook validation.

---

## 7. Tasks 017, 018 and 019 — consolidated test and acceptance coverage

Review the existing tests across the database, migration and canonical Excel pipeline.

Avoid duplicating existing tests just to increase test count.

### Task 017 — model and migration tests

Check coverage for:

- current ORM constraints
- clean migration lineage
- historical-v9 lineage
- direct-SQL trigger behavior
- schema preservation and migration rollback
- foreign-key enforcement
- template lifecycle and immutable identity
- span ownership and mutation guards.

### Task 018 — ingestion and PIT tests

Check coverage for:

- admission atomicity
- duplicate and replay behavior
- report-version selection
- point-in-time publication constraints
- multi-period allocation
- source provenance
- failure and retry behavior.

### Task 019 — Excel integration and downstream contracts

Check coverage for:

- Reader-to-adapter behavior
- approved-template matching
- explicit extraction coordinates
- canonical admission
- writer persistence
- downstream temporal and value semantics.

Add only tests that cover concrete missing behavior. Keep test fixtures isolated and ensure they cannot open or modify `tehran_stock.db` or any user database.

Do not execute any test.

---

## 8. Documentation and evidence updates

Update the relevant technical reports and the database Master Working Packet with dated, append-only evidence sections.

At minimum, update:

- `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`
- `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

Also update the relevant DB-ING task report only if the supplied source and the actual work require it.

Documentation requirements:

1. Record exact files changed.
2. Record exact code behavior added or corrected.
3. Record regression tests added, including their names and purpose.
4. Record exact owner-run commands, but state clearly that they were not executed by you.
5. Separate source-level findings from owner-run test evidence.
6. Separate test evidence from physical schema acceptance.
7. List unresolved owner-only decisions and database operations.
8. Preserve previous historical evidence; do not rewrite old sections to make them appear current.
9. Do not change Task checkboxes or dashboard percentages. ChatGPT will update those after reviewing the evidence.

---

## 9. Required final report

Create a complete report in `reply.md` only if the repository workflow requires it; otherwise provide the report as the Agent's final output. Do not modify `reply.md` itself.

Use the exact task numbers and titles below:

| Task | Required status in your report |
|---|---|
| 011 — DB-MIG-001 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 012 — DB-MIG-002 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 013 — DB-MIG-003 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 014 — DB-ING-001 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 015 — DB-ING-002 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 016 — DB-ING-003 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 017 — DB-TEST-001 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 018 — DB-TEST-002 | DONE / PARTIAL / NOT DONE / BLOCKED |
| 019 — DB-TEST-003 | DONE / PARTIAL / NOT DONE / BLOCKED |

For each task include:

- what was inspected
- what was implemented
- exact changed paths
- regression tests added
- remaining gaps
- owner-only requirements
- exact recommended PowerShell test commands.

Also include:

### A. Migration lineage table
Show the final clean and historical-v9 migration versions and names as found in source.

### B. Implementation matrix
For every pipeline stage, report:
`IMPLEMENTED`, `PARTIAL`, `MISSING`, or `NOT VERIFIED`.

### C. Physical acceptance matrix
Identify which requirements can be established from source and which require owner-run disposable-database verification.

### D. Change manifest
List every modified/new file and why it changed.

### E. Owner execution plan
Provide one consolidated, ordered list of the exact commands the owner should run. Group focused tests to avoid repeated slow test runs. Include the full suite only if justified.

### F. Unresolved blockers
List only genuine blockers requiring owner decisions, local files, workbook evidence or database access.

Do not use vague claims such as "fully integrated", "production-ready" or "all tasks completed" without evidence.

---

# BLOCK B — USER HANDOFF

The owner will:

1. Supply the listed ZIP files.
2. Execute the Agent prompt once.
3. Return the complete Agent report and the output ZIP containing only changed/new files with their original relative paths.
4. Run the consolidated PowerShell test commands only after ChatGPT reviews the implementation and approves the exact commands.

The Agent must not request another prompt for work already covered by this prompt. If a requirement is blocked, it must complete all independent work and report the precise blocker rather than stopping the entire batch.