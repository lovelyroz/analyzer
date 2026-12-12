# Database Remaining Work — Outcome-First Redesign V1

**Status:** INITIAL REDESIGN BLUEPRINT — not yet the final replacement text for every Task.
**Authority:** `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` remains the sole authority for IDs, statuses, scope and acceptance.
**Method:** Master Packet §2.1; adoption recorded in §9.221.
**Date:** 2026-12-12.

## 1. Objective

Redesign every remaining Database Task around a complete, independently verifiable outcome. Eliminate operation-driven fragmentation while preserving existing Task IDs, approved decisions, safety boundaries and evidence requirements.

This document is the execution map for that redesign. It does not close, reopen, merge, split, renumber or change the official status of any Task.

## 2. Inventory reconciliation — unresolved count discrepancy

The current Master Packet dashboard states **38 Tasks: 12 DONE / 26 PARTIAL / 0 OPEN**.

A machine-readable extraction of the current checklist section identifies **34 unique IDs**:
- 11 checklist entries marked DONE;
- 23 checklist entries marked PARTIAL;
- IDs 001–033 plus 038.

A full-text scan additionally finds:
- **Task 034 / DB-ING-007 — DONE**, owner UAT accepted (24 tests; WARNING states accepted under §9.31).
- **Task 035 / DB-ING-008 — PARTIAL**, isolated tests passed, but schema CheckConstraint and Jalali-key concurrency uniqueness remain unresolved.

Thus the currently identified set is **36 Tasks: 12 DONE / 24 PARTIAL**, not the dashboard's 38 / 12 / 26. No Task 036 or 037 definition was found in the current Master Packet text. The two-task discrepancy must be resolved against the historical task register and packet history before the final redesign inventory is approved. Do not invent IDs or silently alter dashboard totals.

## 3. Identified PARTIAL Tasks

The following 24 Tasks are currently evidenced as PARTIAL in the checklist or explicit status sections:

| Task ID | Existing identity | Initial outcome domain |
|---|---|---|
| 001 | DB-AUD-001 | Complete evidence-backed inventory of DB schema, code paths, consumers and environment-specific state |
| 002 | DB-AUD-002 | Verified multi-period Report/FinancialPeriod/Fact relationship and consumer impact |
| 003 | DB-AUD-003 | Verified Company/Industry identity, catalog and lifecycle model |
| 004 | DB-AUD-004 | Verified Report/ReportVersion/replay/late-arrival/PIT behavior |
| 005 | DB-AUD-005 | Owner-verified read-only inventory of actual DB files, schema versions and environment state |
| 007 | DB-DES-002 | Approved BANK metric identity and semantic mapping contract |
| 008 | DB-DES-003 | Approved executable multi-period, Jalali and PIT contract |
| 009 | DB-DES-004 | Approved Market/FX/Share/CorporateAction contract aligned with actual feeds and persistence |
| 010 | DB-DES-005 | End-to-end ingestion unit, atomicity, idempotency and failure-audit contract implemented and proven |
| 011 | DB-MIG-001 | Safe, evidence-backed forward migration and data compatibility plan |
| 012 | DB-MIG-002 | Complete owner-approved migration implementation and acceptance across the authorized schema/data scope |
| 013 | DB-MIG-003 | Final ORM/schema/constraint/index/relationship alignment with approved contracts |
| 016 | DB-ING-003 | Real BANK Excel/CSV source accepted through approved Template, semantic/temporal mapping, Adapter and Writer |
| 017 | DB-TEST-001 | Complete model/schema/migration regression proof for supported DB contract |
| 019 | DB-TEST-003 | Integrated Excel-to-canonical and downstream contract acceptance |
| 020 | DB-EXIT-001 | Evidence-backed final Database exit decision against all critical gates |
| 021 | DB-STD-001 | Complete input/feed catalog and source-type boundaries for the current BANK/Market/FX/Share scope |
| 022 | DB-STD-002 | Approved BANK monthly-activity semantic Metric/Dimension catalog with ambiguity resolved |
| 023 | DB-STD-003 | Approved BANK periodic-report structural, temporal and version/revision extraction standard |
| 025 | DB-STD-005 | Complete non-financial feed profiles for MarketDaily, FX, ShareCountHistory and CorporateAction |
| 026 | DB-DES-006 | Production-ready CODAL Excel-to-canonical FinancialFact ingestion contract and verified bridge |
| 027 | DB-AUD-006 | Complete evidence-backed readiness assessment of the CODAL-to-canonical implementation path |
| 033 | DB-ING-006 | Approved reusable BANK table-layout Template and independent subsequent-workbook acceptance |
| 035 | DB-ING-008 | Atomic Market/FX persistence with schema-compatible constraints and concurrency-safe identity |

Task 034 is DONE and is excluded from remaining work. Task 038 is DONE under §9.220 and is excluded from remaining work.

## 4. Proposed execution outcome clusters

These are execution batches, not new Task IDs. A batch may advance several existing Tasks when they share a genuine outcome/dependency; each Task retains its own acceptance and status.

### Batch A — Establish trustworthy current-state evidence

**Primary IDs:** 001, 002, 003, 004, 005, 027.

**Outcome:** One reconciled, evidence-backed map of current models, schema, data/environment state, read/write paths, Report/PIT/Period semantics, catalog lifecycle and CODAL pipeline readiness.

**Acceptance groups:**
1. Actual schema and environment state are owner-verified read-only, with no sensitive row values exposed.
2. All relevant model, migration, reader, writer, API/DTO, query and downstream consumer references are inventoried.
3. Current-vs-target discrepancies are classified by contract, runtime behavior, data compatibility and caller impact.
4. Each finding has source path/line, test or owner evidence, severity and dependency.
5. No migration or destructive action is inferred from source-only evidence.

**Constraints:** No operational DB access by the assistant; owner performs approved read-only inventory. No data writes, schema changes or migration in this batch.

### Batch B — Close BANK financial semantics and feed standards

**Primary IDs:** 007, 021, 022, 023, 025, 033.

**Outcome:** Approved, evidence-linked BANK source-to-standard definitions sufficient for deterministic interpretation of monthly, periodic and supported non-financial inputs.

**Acceptance groups:**
1. Every in-scope source Header/field is classified as structural, semantic, temporal, dimensional, numeric or explicitly ignored.
2. Metric and Dimension identities are approved; ambiguity, sign, NULL/zero, FX, revisions and double-counting are resolved or explicitly rejected.
3. Monthly and periodic standards remain separate; INSTANT/DURATION, YTD, comparative and PIT rules are source-evidenced.
4. Template geometry is fingerprinted and versioned; semantic mapping and approval are explicit; independent workbook acceptance proves no overfit to one workbook.
5. MarketDaily/FX/Share/CorporateAction profiles specify source, units, calendar, publication/availability, correction and identity behavior; missing sample evidence is a named blocker, not guessed.

**Constraints:** BANK only for financial statements; no extrapolation to unreviewed industries. No implicit Template approval or mapping from a structural Header alone.

### Batch C — Converge canonical temporal and ingestion contracts

**Primary IDs:** 008, 009, 010, 026.

**Outcome:** One consistent executable contract for ReportVersion, Fact-level periods, Jalali temporal meaning, canonical FinancialFact admission, feed identity, replay, idempotency and transaction ownership.

**Acceptance groups:**
1. Report primary-period metadata is distinguished from each Fact's own period/basis.
2. Report identity, version ordering, amendments, late arrivals, publication/availability and PIT selection follow approved rules.
3. Source-to-canonical mapping is deterministic and preserves approved provenance, units and raw reported values.
4. Full-batch validation precedes persistence; atomic success/failure, idempotency, duplicate/conflict, retry and concurrency behavior are proven.
5. No derived analysis values or prohibited raw archives are persisted.

### Batch D — Safe physical schema and migration convergence

**Primary IDs:** 011, 012, 013, 017.

**Outcome:** Approved physical schema and ORM match the accepted logical contracts, and authorized forward migrations preserve all required existing data with verified rollback/recovery controls.

**Acceptance groups:**
1. Schema delta and data compatibility are derived from Batch A evidence and approved contracts.
2. Forward-only migration plan identifies FK order, version history, ambiguous rows, backup/rollback and stop conditions.
3. ORM models, constraints, indexes, relationships and migration outputs match the approved physical contract.
4. Owner-run tests prove migration from every supported baseline, integrity, FK, uniqueness/concurrency, Jalali constraints and round-trip behavior.
5. No destructive data change occurs without explicit owner approval and independently reviewed backup/recovery evidence.

**Constraints:** Operational migration and any destructive change remain owner-authorized. The assistant does not inspect or mutate the live DB.

### Batch E — Real ingestion and downstream acceptance

**Primary IDs:** 016, 019, 033, 035 (with dependencies from B–D).

**Outcome:** Approved real BANK workbook and supported Market/FX feeds traverse their production Adapter/Writer paths and downstream consumers without losing source, semantic, temporal, unit, PIT or atomicity meaning.

**Acceptance groups:**
1. A workbook independent of the template-defining sample is accepted through the full Excel Reader→Matcher→Candidate→Admission→Writer path.
2. Semantic/temporal mapping is approved and all ambiguous reports fail closed at whole-report scope.
3. CSV/Market/FX feed paths preserve source units, dates, publication/correction and duplicate/conflict behavior.
4. Schema constraints and concurrency behavior match the atomic ingestion contract.
5. Downstream consumers preserve Fact-level periods, PIT cutoffs, YTD/INSTANT/DURATION and source values.

### Batch F — Database exit certification

**Primary ID:** 020 (depends on all critical acceptance groups above).

**Outcome:** A single auditable exit decision classifies every critical Database requirement PASS, BLOCKED or OPEN, with direct evidence and no hidden exclusions.

**Acceptance groups:**
1. All critical contracts, physical schema, migrations, ingestion paths and downstream consumers have evidence.
2. All required owner test commands and outputs are recorded.
3. Every unresolved blocker has owner, impact and explicit disposition.
4. No unauthorized Phase B, Recovery or operational database work is implied.
5. The Master Packet dashboard and Task statuses are reconciled to the verified task register.

## 5. Dependency ordering (initial)

1. Batch A establishes facts and prevents design based on stale assumptions. Owner-only read-only evidence is a hard input for physical migration decisions.
2. B and C may proceed in parallel where source evidence is already available; unresolved semantic/temporal decisions must not be guessed.
3. D depends on the reconciled contracts from B/C and actual-state evidence from A.
4. E depends on the approved standards/templates and compatible schema/Writer path; independent workbook/feed evidence is mandatory.
5. F is last and cannot substitute for unfinished acceptance in upstream outcomes.

The clusters intentionally overlap Task IDs where one Task has dependencies in more than one outcome. The final Task-by-Task rewrite will define a single primary outcome and cross-reference secondary acceptance dependencies, avoiding duplicate ownership.

## 6. Work batching rules

- Prefer one complete vertical batch across the necessary code, tests, schemas, docs and mappings rather than one prompt per file or function.
- Do not include unrelated tasks just to increase file count; batch only changes sharing acceptance evidence or a hard dependency.
- Use a preflight impact map, then implement, then one consolidated regression set. Avoid repeated full audits after every tiny edit.
- Owner executes tests; assistant provides one exact consolidated command per coherent batch, plus focused commands only where isolation is necessary.
- If a real source sample or owner decision is missing, finish all independent work and isolate that blocker rather than repeatedly revisiting already settled material.
- Code and tests are the source of truth; work logs summarize activity, and the Master Packet records reconciled outcome.

## 7. Required next step before final task rewrite

Resolve the 38-vs-36 inventory discrepancy. Search Master Packet history and task register sources for the two missing Task identities or correct the dashboard if the history proves 36 is the true total. Only then produce the final per-Task outcome/acceptance rewrite and promote it to the Master Packet.

