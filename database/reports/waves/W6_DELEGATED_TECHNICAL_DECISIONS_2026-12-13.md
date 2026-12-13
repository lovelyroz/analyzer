# W6 Delegated Technical Decisions — 2026-12-13

**Branch:** `agent/w6-technical-decisions-2026-12-13`  
**Scope:** Documentation-level technical decisions for Tasks 016 / DB-ING-003 and 033 / DB-ING-006.  
**Authority:** The repository owner explicitly delegated technical/owner-level decisions and authorized repository file edits in this conversation. This record does not amend the Master Working Packet's formal Task status or acceptance criteria.

## 1. Decisions

### D1 — Structural candidate is a review baseline, not an approved production template

Use the current Parsian workbook candidate revision identified in the existing W6 evidence as the structural review baseline (the report records its hash with the prefix `552667…`). The older hashes `95f94…` and `69186…` remain historical artifacts unless independently reconciled; do not silently substitute them.

The reviewed structural inventory remains 17 parent tables, 15 subtables, 94 header anchors, 60 extraction spans, and merged-range fingerprints. Subtable header inheritance is by reference to the parent header structure; it must not create duplicate child column slots.

**Boundary:** this selects a working structural baseline for design/review only. It does not approve the Parsian workbook, create an APPROVED TemplateVersion, approve production bounds/partitions, or authorize catalog writes. The candidate remains `CANDIDATE_ONLY_NOT_APPROVED`.

### D2 — Financial-statement CSV is excluded from canonical financial ingestion V1

Canonical CODAL financial-statement ingestion V1 remains XLSX-based. No financial CSV parser, row contract, period contract, provenance contract, or CSV-to-canonical mapping will be invented in this wave.

This is consistent with the reviewed architecture and current ingestion boundary: CSV support for Market/FX feeds is a separate input domain and is not evidence of a financial-statement CSV contract. Market/FX CSV behavior is unchanged.

**Acceptance boundary:** this scope decision does not mark any Task 016 criterion MET. If the authoritative Task 016 AC explicitly requires financial CSV, that criterion remains unaccepted/deferred and must be reconciled in the authoritative Master Packet by an explicit scope amendment or retained as an open requirement. No AC is removed or weakened by this report.

### D3 — Semantic and temporal mapping is evidence-driven and fail-closed

No Metric, Dimension, unit, currency, scale, period, duration basis, or YTD/standalone interpretation may be inferred solely from cell coordinates, labels, visual position, or a report title. Header hierarchy and row-axis context are both required evidence. Temporal interpretation must be supported by the source and the company's persisted fiscal calendar; no guessed fiscal-year start or default period semantics are permitted.

An absent or ambiguous mapping rejects the affected ingestion unit. The 9 temporal ambiguities and the D211 correction identified by the DB-ING-011 review remain explicit evidence items; they are not silently written into the locked semantic candidate JSON.

### D4 — Semantic rules remain versioned, scoped, and immutable after approval

Semantic mappings must be bound to the exact template/version and standard context, use controlled Metric/Dimension identities, and carry explicit approval evidence. DRAFT content may be revised before approval; an APPROVED version is immutable. A correction requires a new version and an auditable supersession path.

No production Metric/Dimension catalog member, mapping rule, or approval is created by this decision record. Workbook labels must not be used to mint arbitrary dimensions.

### D5 — Preserve protected candidate artifacts and separate evidence from approval

Do not rewrite or replace the locked Parsian semantic candidate JSON or candidate register to make the review appear complete. Record follow-up findings in additive review/evidence documents. Preserve unresolved temporal cases and the D211 discrepancy as unresolved/pending reconciliation until the controlled approval process is available.

### D6 — Independent later-period workbook remains a real evidence gate

The independent later-period workbook must be an authenticated, distinct source/revision, not another sheet, report, or period from the same workbook package. It is required to demonstrate drift handling and end-to-end Adapter→Writer behavior. It cannot be synthesized from the current candidate or replaced by fixture tests.

## 2. Current acceptance and blockers

- W6 remains **10/15 ACs met (66.7%)**: Task 016 = 4/7 and Task 033 = 6/8, per the existing authoritative baseline.
- Task 016 and Task 033 remain **PARTIAL**.
- The owner-approved production template identity/geometry, complete evidence-backed semantic/temporal mapping and approval, and independent later-period workbook acceptance remain open.
- Financial CSV is not part of canonical financial ingestion V1 under D2. If an authoritative AC requires it, it remains unaccepted until the Master Packet is explicitly reconciled; this decision does not increase progress.
- No Task status, AC denominator, Wave percentage, or Master Packet entry is changed by this documentation batch.

## 3. Safety and verification boundary

This batch is documentation-only. No application source, ORM, schema, migration, seed, candidate JSON, workbook, operational/staging/backup/recovery database, or production catalog was changed or accessed. No migration or test suite was run. Existing owner-reported test outputs remain historical evidence and are not represented as newly verified.

No merge to `master` is performed. No pull request is created in this batch.

## 4. Sources reviewed

- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` — Task identities, denominators, and current formal status.
- `database/DATABASE_CURRENT_STATE.md` — current project state snapshot.
- `database/TASK_CHECKLIST_REGISTER.md` — Task 016/033 checklist boundary.
- `database/reports/waves/WAVE_W6_REPORT.md` — W6 baseline and blockers.
- `database/reports/DB_WORK_LOG.md` — chronological work-log authority/boundary.
- DB-DES-014 — hierarchical header and semantic-column mapping contract.
- DB-DES-017 — versioned semantic mapping physical contract.
- DB-DES-019 through DB-DES-024 — design decisions, relational constraints, ORM reconciliation, and staged migration boundaries.
- DB-ING-006 and DB-ING-009 through DB-ING-013 — template structure and semantic/temporal mapping evidence.

## 5. Changed files

1. `database/reports/waves/W6_DELEGATED_TECHNICAL_DECISIONS_2026-12-13.md` — this decision record.
2. `database/reports/waves/WAVE_W6_REPORT.md` — reconciled W6 blocker wording and linked this record.
3. `database/reports/DB_WORK_LOG.md` — one consolidated entry for this batch.

The changes are limited to documentation. The W6 acceptance calculation is intentionally unchanged.
