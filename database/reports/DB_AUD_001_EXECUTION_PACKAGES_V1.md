# Task 001 / DB-AUD-001 — Remaining Execution Packages V1

**Task status:** PARTIAL — unchanged; this file does not alter the official Master Packet status.  
**Purpose:** Control the remaining work as three substantial, outcome-based packages. This is the working checklist and sequence for completing Task 001 without fragmenting it into tiny steps.  
**Authority:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` remains authoritative for Task identity, scope, acceptance and official status. The current work plan is `database/reports/DB_OUTCOME_FIRST_REMAINING_TASK_REDESIGN_V1.md`; execution notes are in `database/reports/DB_WORK_LOG.md`.  
**Working boundary:** Repository/source/document audit only. Do not access or alter the user's local/operational database, run migrations, or claim runtime/schema verification without owner-supplied evidence.

## Execution order and status

| Order | Package | Intended result | Status |
|---|---|---|---|
| A | Complete ORM ↔ migration DDL parity audit | One consolidated, evidence-backed discrepancy register across supported migration lineages | COMPLETE |
| B | Test-coverage and integrity-risk assessment | One gap/risk/acceptance matrix tied to Package A findings | COMPLETE |
| C | Consolidation and Task 001 closure decision | Final report, completed checklist, and justified Master Packet reconciliation proposal | COMPLETE — Task 001 remains PARTIAL |

Do not start a new package merely to report a small intermediate finding. Continue within the current package until its exit criteria are met.

---

## Package A — Complete ORM ↔ migration DDL parity audit

**Goal:** Finish one end-to-end comparison of the active ORM model contract against the actual migration source for both the clean-install lineage and the historical-v9 continuation lineage. Consolidate findings; do not create one mini-deliverable per migration.

### Checklist

- [x] Inventory active ORM tables and declared PK/FK/Unique/CHECK/Index structures (source-level).
- [x] Map the clean-install migration sequence and the historical-v9 continuation sequence.
- [x] Inventory migration-created indexes and trigger families, including the known table-rebuild preservation mechanisms.
- [x] Review nullable CHECK operands and record the five candidate SQL-NULL gaps for later test-coverage assessment.
- [x] Cross-reference existing tests for index/constraint coverage at a high level.
- [x] Identify the migration-2 legacy ALTER TABLE FK parity gap: three ORM FK-bearing columns are added without REFERENCES in that legacy upgrade path.
- [x] Complete migration-10 FX rebuild comparison against `src/models/fx.py`: columns, PK/FK, ON DELETE, UNIQUE/CHECK, defaults/nullability, and preserved SQL-backed indexes/triggers.
- [x] Complete migration-13 canonical/template compatibility comparison: especially `canonical_report_versions.template_version_id`, `canonical_approvals` raw-SQL table/added columns, and ORM relationship/constraint parity.
- [x] Complete migration-17 `company_table_template` rebuild comparison against `src/models/template_catalog.py`: every column, PK/FK, ON DELETE, UNIQUE/CHECK, defaults/nullability, indexes and recreated triggers.
- [x] Recheck other rebuild/ALTER operations encountered in the same lineage pass for schema-object loss or path-dependent definitions.
- [x] Classify every finding as confirmed source-level mismatch, conditional/lineage-dependent mismatch, intentional design difference, or unresolved pending runtime evidence.
- [x] Produce one consolidated parity matrix with source locations, affected lineage, impact, evidence strength and proposed acceptance evidence.
- [x] Package A exit review: no remaining unreviewed active migration DDL/rebuild path within Task 001's approved scope.

**Known work already completed:** Prior source audit recorded in `DB_WORK_LOG.md` through DB-WL-058. In particular, DB-WL-058 documents the migration-2 FK gap. The remaining unchecked migration-10/13/17 comparisons are a single consolidated audit pass, not separate package deliverables.

**Package A exit artifact:** A complete ORM↔migration parity matrix and a deduplicated discrepancy register. Do not modify application code or migrations as part of this audit unless separately authorized.

## Package B — Test-coverage and integrity-risk assessment

**Goal:** For the complete Package A discrepancy register, determine what existing tests actually prove, what they do not prove, and which acceptance tests are required. Assess both supported migration lineages; distinguish metadata-created schema tests from physical migration-path tests.

### Checklist

- [x] Map every confirmed/conditional Package A finding to exact existing test file and test name, or mark coverage absent.
- [x] Determine whether each relevant test exercises clean installation, historical-v9 continuation, both, or only `Base.metadata.create_all()`.
- [x] Assess explicit negative coverage for FK references, ON DELETE behavior, orphan rejection and path-dependent ALTER-added columns.
- [x] Assess direct-SQL CHECK rejection, including each nullable operand/SQL-UNKNOWN candidate identified in DB-WL-052/053/057.
- [x] Assess unique/partial-index enforcement and index-definition parity, not merely service-level duplicate handling.
- [x] Assess trigger behavior and trigger/index survival across FX and template-root rebuilds.
- [x] Identify missing migration-lineage regression cases, including legacy schemas that predate columns later added by ALTER TABLE.
- [x] Build one gap matrix: finding → invariant → current test evidence → uncovered condition → required acceptance test → severity.
- [x] Prioritize by data-integrity and cross-lineage risk; separate release-blocking defects from hardening and documentation gaps.
- [x] Define exact acceptance criteria for every high/critical gap; do not claim tests passed unless owner-run results are supplied.
- [x] Package B exit review: every Package A finding has an explicit test-coverage disposition and evidence requirement.

**Package B exit artifact:** One consolidated test-gap/risk matrix and a prioritized acceptance-test specification. No test execution is implied by preparing this artifact.

## Package C — Consolidation and Task 001 closure decision

**Goal:** Convert the audit and coverage results into a coherent, evidence-backed outcome and decide whether Task 001 can be closed, or exactly what remains blocking closure.

### Checklist

- [x] Merge Package A parity findings and Package B test-gap/risk findings into one deduplicated final register.
- [x] Separate confirmed defects from conditional lineage differences, intentional design choices, and items requiring owner/runtime evidence.
- [x] For each confirmed defect, state affected schema path, consequence, severity, and required remediation/acceptance evidence.
- [x] For each unresolved runtime-dependent claim, state the exact owner-supplied evidence needed; do not substitute assumptions.
- [x] Reconcile all findings against Task 001's official scope and acceptance criteria in the Master Packet.
- [x] Prepare a concise final outcome report with evidence references and explicit limitations.
- [x] Complete this file's checklist and record package outcomes in `DB_WORK_LOG.md` as a consolidated entry or small number of outcome-level entries.
- [x] Update the Master Packet only where the evidence justifies a formal progress/status/acceptance change; preserve Task ID and approval boundaries.
- [x] Verify any documentation updates by fetching the committed files again.
- [x] Make an explicit closure recommendation: DONE only if every official acceptance criterion is evidenced; otherwise PARTIAL with a finite, precisely stated blocker list.

**Package C exit artifact:** `DB_AUD_001_FINAL_CONSOLIDATION_AND_CLOSURE_DECISION_V1.md`, this verified package checklist, and DB-WL-061. The Master Packet was intentionally left unchanged because no official acceptance criterion or Task status could be advanced from this source-only review.

---

## Progress ledger

| Package | Current state | Exit condition |
|---|---|---|
| A | COMPLETE — source-level parity pass and consolidated matrix committed; runtime verification remains outside this package | All in-scope migration DDL/rebuild paths compared and findings consolidated |
| B | COMPLETE — coverage dispositions, cross-lineage gaps, severity and acceptance tests consolidated | Every A finding mapped to test evidence, gap, risk and acceptance criterion |
| C | COMPLETE — final decision report and documentation reconciliation verified; Task 001 remains PARTIAL | Final evidence-backed closure decision and finite blocker register committed |

## Update protocol

1. Check off an item only when its stated evidence exists; source inspection is not runtime verification.
2. Keep this file as the single checklist for the three remaining packages. Update it at package boundaries or when a material status changes, not after every small inspection.
3. Record substantive technical findings in `DB_WORK_LOG.md`; avoid duplicating long analysis here.
4. Do not change the official Task 001 status in this file. Only the Master Packet controls that status.
5. Preserve the order A → B → C. If a new dependency is discovered, record its reason and impact here before changing the sequence.
