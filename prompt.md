# PROMPT 4 — BANK Implementation Advancement: ORM, Migration Planning, Canonical Ingestion

Repository: `lovelyroz/analyzer`

This is an implementation task, not another documentation-only review.

## Task IDs

Work on these tasks as one coordinated package:

- 011 — DB-MIG-001: Migration and data compatibility plan
- 013 — DB-MIG-003: ORM/schema alignment
- 014 — DB-ING-001: DTO and period allocation
- 015 — DB-ING-002: Canonical persistence admission
- 016 — DB-ING-003: Excel adapter readiness
- 033 — DB-ING-006: Company-specific Excel template infrastructure

Use the current `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` as the authoritative task register. Read the current source files and relevant reports before editing.

## 1. Binding decisions — do not reopen

- Active implementation scope is BANK only.
- SQLite is the database engine.
- Financial numeric persistence is INTEGER.
- The owner explicitly approved Decimal-based `ROUND_HALF_UP` rounding before INTEGER persistence on 2026-11-13. This is a settled decision, not an unresolved acceptance question.
- Do not use binary floating-point for financial value parsing or rounding.
- Preserve the signed 64-bit SQLite range checks.
- Preserve the distinction between actual zero, NULL and approved ZERO_FALLBACK.
- Preserve canonical input-only persistence. Do not persist calculated financial facts, derived standalone quarters, TTM, KPI or forecast outputs.
- Preserve all report versions and PIT restrictions.
- Period identity and temporal role belong to each fact, not automatically to the workbook as a whole.
- XLSX and CSV are the supported V1 input formats. PDF extraction is out of scope.
- No raw workbook archive or permanent raw-row archive.
- Company-specific, report-type-specific templates are required. Do not create a universal Parsian-derived template.
- The eight historical FZAR/METALS fractional records are outside BANK scope. Do not change them.

Do not ask the owner to repeat any of these decisions.

## 2. Correct the contradictory numeric documentation first

The current Master Packet contains a contradiction:

- §3.4 explicitly records owner-approved `ROUND_HALF_UP`.
- §9.63 incorrectly describes rounding as unresolved.
- The DB-MIG-003 audit report repeats the stale unresolved-gate interpretation.

Correct this contradiction consistently in:
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
- Any other directly affected implementation report.

Preserve §3.4 as the authoritative decision. Replace the incorrect unresolved-gate conclusion with a precise implementation-conformance requirement:

1. Parse using Decimal, never binary float.
2. Apply ROUND_HALF_UP exactly once at the approved persistence boundary.
3. Ensure admission and writer cannot produce inconsistent or double-rounded values.
4. Preserve exact source representation in the approved provenance.
5. Reject signed 64-bit overflow.
6. Do not alter the eight historical METALS records.

Do not introduce a new owner decision.

## 3. Reconcile migration lineage and update DB-MIG-001

The current migration plan contains stale descriptions of migration versions and historical state.

Inspect:
- `src/migrations/runner.py`
- all migration definitions;
- historical v9 continuation path;
- fresh-database path;
- current migration tests;
- `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`.

Document the two actual paths separately:

A. Fresh database initialization path.

B. Historical v9 database continuation path, including migrations 10–13.

Reconcile all migration version references, prerequisites, indexes, triggers and model expectations against actual code. Do not describe an old v1–v11 state as current if the code has advanced.

Update the migration plan and Master Packet with exact current evidence.

## 4. Complete DB-MIG-003 ORM/schema alignment

Build a version-aware ORM-to-physical-schema matrix for all relevant current tables.

Include:
- table and column names;
- SQLAlchemy and SQLite types;
- nullability;
- primary and foreign keys;
- FK actions;
- unique constraints and indexes;
- check constraints;
- migration-only indexes and triggers;
- relationships;
- intentional legacy/canonical differences.

Separate:
- legacy financial tables;
- canonical financial input tables;
- market/FX/share-history tables;
- lifecycle and migration metadata.

Identify actual mismatches, not merely naming differences.

Fix concrete, safe BANK-relevant ORM/code defects where the approved contract is sufficient. Do not redesign unrelated tables.

Do not remove legacy structures merely because canonical structures now exist.

## 5. Advance DB-ING-001 and DB-ING-002

Review the actual implementation of:
- candidate construction;
- Decimal parsing and numeric conversion;
- temporal and period allocation;
- provenance;
- complete-batch admission;
- duplicate/replay handling;
- canonical writer;
- transaction boundaries.

Verify that:
- one workbook may contain facts for multiple actual periods;
- each fact receives its own period and temporal identity;
- no ambiguous period is guessed;
- complete-report admission is all-or-nothing;
- rejected batches cannot partially persist;
- admission and writer apply the approved numeric conversion consistently;
- no legacy/raw fallback bypasses canonical validation;
- no derived financial output is persisted.

Implement concrete safe corrections and add regression tests where necessary. Do not duplicate