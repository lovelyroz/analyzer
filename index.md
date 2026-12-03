# Project Index — analyzer

> **Purpose:** This is the repository navigation map and the first document every coding agent must read. It is intentionally concise. It points to authoritative specifications and implementation locations; it does not replace them.
>
> **Repository:** `lovelyroz/analyzer`  
> **Default working branch:** `master`  
> **Last verified against repository tree:** 2026-12-03

---

## 1. How to use this index

Use this file as a project navigation map and technical orientation. For collaboration rules, prompt structure, file-review boundaries, additional-file review, testing, database safety and Git restrictions, follow `WORKFLOW_RULES.md`. That file governs agent workflow; this index does not create a separate set of workflow rules.

---

## 2. Project purpose and current implementation scope

`analyzer` is a Python-based financial analysis application for listed companies. Its planned architecture has nine stages:

1. Data Foundation
2. KPI Specification
3. Fundamental Scoring
4. Historical / Trend Analysis
5. Forecasting
6. Forecast Evaluation
7. Valuation
8. Market Analysis
9. Decision Engine / Dashboard

The repository contains implementation modules and specifications for these stages. Their presence does **not** mean the end-user application or every stage is production-complete.

### Active scope

- Current implementation and data-standardization work is **BANK industry only**.
- Other industries remain part of the broader architecture but are deferred until later application development.
- Current ingestion source formats: user-supplied Excel `.xlsx` and CSV. PDF extraction is retired and must not be reintroduced.
- Database stores reported input facts and required source/provenance information; it must not persist derived analytical outputs as raw input facts.
- Company-specific extraction templates are intended to be selected and managed through the application, not hard-coded as universal rules.

---

## 3. Authoritative technical references

Authority is scoped to the work area; do not apply one document's authority outside its domain:

- Stage 7 status, task order, dependencies, decisions and exit criteria: `STAGE7_MASTER_WORKING_PACKET.md`, under the workflow policy in `WORKFLOW_RULES.md`.
- Current database work: `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.
- Task-specific approved database contracts: the relevant approved documents under `database/reports/`, as recognized by the database Master Working Packet.
- System-level architecture boundaries: the frozen stage specifications and Master Architecture.
- Current implementation and tests: evidence of what is actually coded, not authority to silently change approved requirements.
- Historical reports, drafts, archives and temporary notes: historical/supporting evidence only, unless an authoritative document explicitly incorporates them.

### Primary navigation documents

| Path | Purpose / when to read |
|---|---|
| `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` | **Primary authority for current database work:** decisions, task register, progress, blockers, migration history and evidence. Read the relevant task sections, not the entire large file. |
| `00_Architecture_Freeze_Point.md` | Frozen system architecture and high-level boundaries. |
| `00_a_Master_Architecture.md` | Master architecture reference. |
| `database/README.md` | Database documentation map and database-specific guidance. |
| `PROJECT_HANDOFF_INSTRUCTIONS.md` | Project handoff context; consult only when task continuity requires it. |
| `WORKFLOW_RULES.md` | Repository workflow rules. Do not modify this file unless the owner explicitly authorizes it. |
| `prompts/00_README.md` | Prompt directory guide. |
| `prompts/10_Implementation_Status.md` | Stage implementation status reference; verify against current task evidence before relying on it. |

**Important:** `12_Database_Architecture_V1.1.md` is a legacy database architecture document and is not the current authority for database implementation decisions. Use the current Master Working Packet and current task-specific contracts instead.

---

## 4. Repository map

### Database specifications and evidence

| Path | Contents |
|---|---|
| `database/` | Database design, standards, migration, ingestion and audit documentation. |
| `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` | Central database task/status/decision record. |
| `database/reports/` | Task-specific design contracts, implementation reports, audits, sample reviews and evidence. Open only the report relevant to the task. |
| `database/dictionaries/header_dictionary.json` | Header dictionary used by the bank report extraction work. |
| `database/archive/` | Historical/archived database material; not current authority unless explicitly referenced. |

Useful task-document lookup by topic:

- Report periods, fiscal calendar and temporal rules: `DB_DES_003`, `DB_DES_011`, `DB_DES_012` reports.
- Market / FX contracts: `DB_DES_004` and relevant `DB_STD_005` evidence.
- Ingestion atomicity and canonical pipeline: `DB_DES_005`, `DB_DES_006`.
- Excel source DTO / adapter: `DB_DES_007`, `DB_ING_001`, `DB_ING_003`.
- Excel template matching and mapping: `DB_DES_013`, `DB_DES_014`, `DB_ING_006`.
- Persistent company/template schema proposal: `DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md`.
- Canonical financial fact model: `DB_DES_009`.
- Migration planning and ORM/schema alignment: `DB_MIG_001`, `DB_MIG_003`.
- Bank monthly / periodic standards: relevant `DB-STD-002` reports and bank-specific reports.
- Real workbook evidence: relevant report under `database/reports/`, especially the Parsian report selected by the Master Packet.

These are pointers, not a requirement to read all listed reports.

### Application source code

| Path | Responsibility |
|---|---|
| `src/core/` | Shared database connection, Jalali date and point-in-time utilities. |
| `src/models/` | SQLAlchemy data models (canonical facts, reports, periods, market, FX, audit, shares, forecasts, etc.). |
| `src/migrations/` | Migration runner and historical schema/migration support. |
| `src/ingestion/` | Input ingestion orchestration and canonical admission/writer. |
| `src/ingestion/excel/` | Excel reader, DTO, adapter, deterministic matching and template catalog. |
| `src/ingestion/codal/` | CODAL ingestion and numeric normalization components; do not revive PDF extraction. |
| `src/ingestion/market/` | Market data adapter, validation, ingestion and queries. |
| `src/ingestion/fx/` | FX adapter, validation and ingestion. |
| `src/ingestion/common/` | Shared parsing, identity, validation, atomicity, idempotency and run tracking. |
| `src/preflight/` | Pre-ingestion validation, including market/FX preflight. |
| `src/kpi/` | KPI calculation and industry/universal KPI definitions. |
| `src/scoring/` | Fundamental scoring. |
| `src/trend/` | Historical trend analysis. |
| `src/forecast/` | Forecast construction, drivers, queries and service layer. |
| `src/evaluation/` | Forecast evaluation, metrics, artifacts and reliability. |
| `src/valuation/` | Valuation models, parameters and service. |
| `src/market/` | Market analysis engine and indicators. |
| `src/decision/` | Decision engine, rules and service. |
| `src/ui/` | Current UI-related modules; this is not evidence that the full application UI is complete. |
| `src/scripts/` | Operational, audit and migration scripts. Treat database-affecting scripts as sensitive; do not run without explicit authorization. |
| `src/tests/` | Automated tests. Select only task-relevant tests; the owner runs tests locally. |

### Stage specifications and prompts

- `01_Stage1_Data_Foundation.md` through `09_Stage9_Decision_Dashboard.md`: stage-level specifications.
- `prompts/`: historical stage implementation prompts and status notes. Do not assume an old prompt is the current task instruction.
- `docs/`: focused operational documentation, currently including market/FX preflight guidance.

---

## 5. Current database / ingestion implementation landmarks

Use these exact paths when the task concerns the corresponding area:

| Concern | Primary implementation paths |
|---|---|
| SQLAlchemy models | `src/models/` |
| Database setup | `src/core/database.py` |
| Migration runner | `src/migrations/runner.py` |
| Canonical admission | `src/ingestion/canonical_admission.py` |
| Canonical writer | `src/ingestion/canonical_writer.py` |
| Excel reader | `src/ingestion/excel/reader.py` |
| Excel DTO / canonical input | `src/ingestion/excel/dto.py`, `src/ingestion/excel/canonical_input.py` |
| Excel adapter | `src/ingestion/excel/adapter.py` |
| Deterministic template matching | `src/ingestion/excel/deterministic_matcher.py` |
| Template catalog / resolver | `src/ingestion/excel/template_catalog.py` |
| Approval catalog | `src/ingestion/approval_catalog.py` |
| Bank header dictionary | `database/dictionaries/header_dictionary.json` |
| Market / FX preflight | `src/preflight/market_fx.py`, `src/ingestion/market/`, `src/ingestion/fx/` |

These are navigation hints. Confirm the exact call path and direct dependencies for the task; do not inspect all modules by default.

---

## 6. Settled owner decisions — do not reopen without contradictory evidence

- Supported financial report input files are Excel `.xlsx` and CSV only; PDF extraction is retired.
- Initial database platform is SQLite.
- Do not store derived/calculated analytical outputs as reported input facts.
- Do not create a raw uploaded-file archive.
- Current implementation scope is BANK only; defer other industry-specific templates, mappings and standards.
- CODAL report types are exactly two: monthly/activity and periodic financial. Monthly taxonomy must not be applied to 3/6/9/12-month periodic reports.
- Bank periodic extraction is dictionary-driven: retain required raw headers by meaning and skip irrelevant narrative headers.
- Use amended/modified report columns when present.
- Report version preference: audited over unaudited; among equal audit status, restated over initial; remaining ties resolved by latest publication. Preserve versions and enforce point-in-time selection.
- Ambiguous report sections must be clarified during intake; if unresolved, reject the report rather than quarantine it.
- Financial year is 12 months; fiscal-year start month must be explicit, not inferred from ambiguous source data.
- Numeric persistence policy is settled in Master Packet §3.4: parse with Decimal (not binary float), round to nearest integer using ROUND_HALF_UP before INTEGER persistence, reject signed 64-bit overflow, and preserve the distinction between actual zero and ZERO_FALLBACK.
- Banks do not have product sales units; do not impose sales-unit validation on bank reports.
- Market CSV: close is the last market price, prices are in IRR, volume is number of shares traded; value may be retained.
- FX: use selling rate; exchange-center source is in IRR and free-market source is in toman; automatic conversion is toman to IRR only.

If implementation appears to conflict with a settled decision, cite the exact evidence and report the conflict. Do not silently redefine the decision.

---

## 7. Current work status and operational safeguards

- The database Master Working Packet is the authoritative live task tracker. Check the relevant task entries there for current status; do not duplicate its full task register here.
- Prompt 4 implementation added a pure in-memory Excel template catalog/resolver and connected it to the Excel adapter and writer. It is **not** by itself a persistent database-backed catalog.
- Prompt 4 owner-reported full regression result: **2027 passed**. This is user-reported evidence; agents must not claim they ran it.
- For the latest task status and queued work, consult the current database Master Working Packet; do not rely on prompt numbers or status snapshots in this index.
- Parsian periodic template remains candidate-only unless the Master Packet records explicit approval. Do not promote it based on synthetic tests or a draft annotation map.

## 8. Maintenance rule for this index

Update this file only when a durable project-level change affects navigation, architecture summary, active scope, authoritative document locations, or agent safeguards.

Do not turn this index into a second Master Working Packet. Task-by-task progress, detailed contracts, migration evidence and test logs belong in their existing authoritative documents.

When adding or moving important files, update the relevant map entry. Keep paths exact and verify them against the repository tree. Prefer short descriptions and links over copying detailed content.
