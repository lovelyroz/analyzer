# W6 — Shared BANK Template and Excel Adapter

**State:** OPEN — SOURCE AUDIT COMPLETE; DELIVERY BLOCKED BY OWNER TEMPLATE / SEMANTIC EVIDENCE  
**Member Tasks:** 016, 033  
**Purpose:** Complete approved shared Template, semantic/temporal mapping and independent workbook acceptance.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **66.7% — 10 / 15 ACs met** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 0 / 5 |
| Reconcile checklist | 0 / 6 |
| Task AC inventory | Authoritative Master Packet §1.3: Task 016 = 4/7; Task 033 = 6/8. Pooled W6 baseline = 10/15 ACs met (66.7%).

**Calculation rule:** W6 is baselined because both member Task denominators are authoritative in Master Packet §1.3: 7 + 8 = 15 ACs. Current accepted ACs are 4 + 6 = 10; Wave acceptance = 10/15 = 66.7%. The three administrative stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 016 | PARTIAL | 4 / 7 (57.1%) | Master Packet §1.3 | Reader→Matcher→Candidate→Admission; scoped shared-BANK catalog/lifecycle and Writer FK; explicit evidence-backed period groups; owner-run regression evidence. Remaining: owner-approved real shared template, complete semantic/temporal mapping and approval, independent later-period workbook acceptance. Financial-statement CSV is excluded from canonical financial ingestion V1 by delegated decision D2; if an authoritative AC requires it, it remains unaccepted until formal Master Packet reconciliation. |
| 033 | PARTIAL | 6 / 8 (75.0%) | Master Packet §1.3 | 17 tables/15 subtables/94 anchors/60 spans, 17-header crosswalk, shared catalog mapping, merged-range fingerprint matching, exact 60-span DRAFT batch and owner-run tests. Remaining: semantic mapping/approval and independent later-period workbook acceptance. Financial-statement CSV is excluded from canonical financial ingestion V1; this does not close an AC that may explicitly require CSV. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles, formal PARTIAL statuses and the 7/8 AC denominators in Master Packet §1.3.
- [x] Reconcile Task 016's seven criteria and Task 033's eight criteria against DB-ING-003/006 and Master Packet §§9.105, 9.146–9.152.
- [x] Verify W5 semantic mapping is a hard Delivery dependency; W6 structural discovery can proceed, but no semantic mapping or template approval can be inferred.
- [x] Inventory source identity, candidate definition, shared BANK catalog/lifecycle, matcher, extraction spans, writer integration and owner-run test evidence.
- [x] Classify all residuals: owner-approved template, semantic mapping/approval, independent later-period workbook and financial CSV contract.
- [x] Freeze W6 acceptance baseline: 10/15 ACs met = 66.7%; owner request package consolidated.

## DELIVERY checklist
- [ ] Execute the complete frozen Wave Contract as one coordinated batch.
- [x] Verify each finding against current source before changing anything.
- [x] Complete all independently executable in-scope outcomes together; current source already contains the shared BANK catalog/lifecycle, deterministic matcher, period-group adapter and canonical Writer enforcement. No source change was justified without owner-approved source revision and semantic mappings.
- [x] Review current source diff/scope boundaries and regression risks; no implementation diff was warranted.
- [x] Provide the consolidated owner-run regression command below; do not run owner-reserved tests.

## RECONCILE checklist
- [x] Update Task evidence and W4/W6 residual separation in گزارش موج مربوط در `reports/waves/`.
- [x] Preserve Task percentages; no new AC evidence changes the authoritative 4/7 and 6/8 counts.
- [x] Reconcile pooled Wave acceptance: (4 + 6) / (7 + 8) = 10/15 = 66.7%; unchanged.
- [x] Reuse the already recorded owner-run regression evidence (§9.105/§9.146–§9.152); no new test run was supplied or required because source was unchanged.
- [x] Record residual owner decisions, evidence requests and CSV V1 exclusion.
- [x] Formal Task status/AC unchanged because owner approval evidence is absent; DB-WL-113 appended.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 016 / 033 | Confirm the exact owner-approved common BANK workbook/template revision. Current candidate hash is 552667…; other historical annotation artifacts record 95f94… and 69186…. Confirm whether those are superseded revisions or distinct source packages; do not choose by preference. | Real shared Template registration and approval. | Owner decision required |
| 016 / 033 | Approve the exact 17 table bounds, 15 partitions, 94 header anchors, 60 extraction spans and merged-range fingerprint contract for the authenticated source revision. | Production TemplateVersion / Matcher acceptance. | Owner approval required |
| 007 / 022 / 023 → 016 / 033 | Resolve semantic Metric/Dimension, unit, currency, scale, period, duration_basis and reconciliation mapping; DB-ING-010/011 still has zero Metric IDs and the JSON update remains blocked. | Semantic/temporal mapping and canonical ingestion. | W5 owner gate |
| 016 | Financial-statement CSV is excluded from canonical financial ingestion V1. Market/FX CSV remains a separate input domain. If the authoritative Task 016 AC explicitly requires financial CSV, keep that criterion unaccepted/deferred until the Master Packet is explicitly reconciled; do not invent a CSV contract. | Task 016 CSV criterion, if present in its authoritative AC. | Technical scope decision recorded; no AC closed |
| 016 / 033 | Provide an authenticated independent later-period BANK workbook and source/revision metadata for drift and end-to-end adapter→writer acceptance. | Final two criteria across both Tasks. | Owner evidence required |

## Delegated technical decisions (2026-12-13)

See [W6 delegated technical decisions](W6_DELEGATED_TECHNICAL_DECISIONS_2026-12-13.md) for the full decision record. In summary: the current candidate hash is the structural review baseline only (not production approval); financial-statement CSV is out of canonical financial ingestion V1; semantic/temporal mapping remains evidence-driven and fail-closed; approved mappings remain versioned/immutable; protected candidate JSON is not rewritten; and independent later-period workbook evidence remains mandatory. None of these decisions increases accepted ACs.

## Existing owner-run verification evidence

- Task 016: owner-reported focused adapter/catalog tests and full project suite (2287 passed in 51.32s, 2026-12-07; Master Packet §9.105/§9.146). These are fixture regression evidence, not real workbook acceptance.
- Task 033: owner-reported merged-range matcher suite (59 passed, §9.150) and exact 60-span DRAFT batch registration suite (60 passed, §9.152). These use isolated test DB fixtures and do not create an operational DRAFT or approval.
- No rerun is claimed by the agent. New owner output is required only if the current source revision changes or the owner requests re-verification.

## Evidence and changed files
- **Evidence:** Master Packet §1.3 and §§9.105, 9.146–9.152; DB-ING-003/006; DB-ING-004/005/009/010/011; current shared-BANK catalog, matcher, adapter, lifecycle and canonical writer source.
- **Changed files in this documentation batch:** W6 report, delegated decision record, and DB Work Log. No Task Checklist Register, Master Packet, source, workbook, candidate JSON, template catalog, schema, migration or database changed.
- **Verification boundary:** Static document/source review only. No XLSX/CSV workbook was opened by the agent, no tests were run, and no operational database was accessed.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed W6 Discovery and baselined authoritative acceptance: Task 016 4/7, Task 033 6/8, pooled 10/15 = 66.7%. Delivery remains blocked by owner-approved template identity/geometry, W5 semantic approval, CSV scope decision and independent later-period workbook. | Master Packet §1.3; DB-ING-003/006 and current candidate evidence. | 66.7% acceptance; Discovery 6/6; Delivery not started |

| 2026-12-13 | Recorded delegated technical decisions: structural candidate baseline only; financial-statement CSV excluded from canonical financial V1; semantic/temporal mapping remains fail-closed and versioned; protected candidate JSON preserved; independent later-period workbook remains required. W6 progress unchanged. | W6 delegated decision record; architecture and DB-DES/DB-ING evidence listed therein. | 66.7% acceptance; no AC closed |


## W6 coordinated current-source delivery audit — 2026-12-16

A coordinated read-only source audit was completed across the persistent template repository, lifecycle service, Excel adapter, canonical Writer, shared BANK ORM model and existing matcher/adapter/catalog tests.

Verified current implementation:
- TemplateCatalogRepository resolves the BANK INDUSTRY scope by industry and report type and deliberately has no company-scoped fallback; company identity/approval is still checked independently.
- Draft creation is industry-scoped for BANK and rejects non-BANK scope; lifecycle approval binds the industry, report type, template, version and template hash, and checks active industry binding/approval.
- The adapter consumes the persistent approved template, verifies the source workbook hash, supports explicit period-assignment groups against template-owned coordinates, and leaves persistence to the Writer.
- The canonical Writer independently validates BANK company/industry identity, approved shared template/version/hash, template approval reference, metric/dimension bindings and fiscal-period rules before persistence.
- Existing tests cover synthetic matching, fail-closed ambiguity/unapproved templates, persistent catalog/lifecycle, adapter-to-admission and Writer/readback paths. They are fixture evidence, not owner approval of a real workbook/template.

No source defect was established by this pass, so no speculative code change or new test was added. This is a source audit, not a new test run, workbook review or production approval.

**W6 remains 10/15 ACs met = 66.7%; Tasks 016 and 033 remain PARTIAL (4/7 and 6/8).** Delivery is still blocked by owner confirmation of the authenticated common workbook revision and exact geometry, W5 semantic/temporal Metric/Dimension approval, and an independent later-period workbook. Financial-statement CSV remains excluded from canonical financial V1 per the recorded decision; no CSV contract or AC closure is inferred.

The consolidated owner command remains the one above in this report. Re-run only if the relevant source revision changes or the owner requests regression confirmation.

## Absorbed source reports — Template and Parsian workbook (historical evidence)

The complete schema, matching and mapping proof documents below are consolidated verbatim. Structural candidate evidence is not semantic approval; individual mapping proofs remain limited to their named workbook/table/period. Current W6 acceptance is 10/15 AC and remains OPEN.


---

### Absorbed: DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md

# DB-DES-008 â€” Company Table Layout Template Relational Schema Proposal

**Status:** PROPOSED â€” persistent ORM/schema/migration/UI remain undecided; pure runtime resolution is implemented per Â§9  
**Date:** 2026-11-18  
**Scope:** Physical relational design for versioned company/report-type Excel layout templates  
**Authority:** `12_Database_Architecture_V1.1.md` (current content: Database Contract V1.3), owner decisions in `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, and `COMPANY_TABLE_LAYOUT_TEMPLATE_SPEC.md`

## 1. Design objective

The database is not a place to browse or reconstruct Excel workbooks. Template metadata exists to make extraction deterministic and to support efficient application requests by stable identifiers. Excel coordinates are source locators, not the identity of financial information.

The design must:
- identify a template by company and report type, with immutable approved versions;
- identify worksheet, parent table, and nested sub-table structures deterministically;
- represent one or more ordered Header ranges and optional Footer ranges;
- support Header inheritance by reference without copying parent definitions;
- preserve Body structure separately from permission to extract;
- represent positive extraction targets precisely, including blank-gray-to-zero behavior;
- separate physical Excel layout from semantic financial Metric/Dimension mapping;
- preserve exact sample-workbook provenance and permit later coordinate/layout revisions without rewriting historical facts;
- reject ambiguous, conflicting, or incomplete definitions rather than infer them.

No raw workbook grid, raw cell values, duplicated header text, or calculated financial outputs are persisted by this Template model.

## 2. Recommended relational entities

Use a small normalized set of tables. Names below are logical physical-table proposals; final SQLAlchemy naming conventions can be aligned during implementation without changing the contract.

### 2.1 `company_table_template`

One logical template identity per company and report type.

| Column | Purpose / constraint |
|---|---|
| `template_id` | Stable PK |
| `company_id` | FK to companies; NOT NULL |
| `report_type_id` | FK to report-type catalog; NOT NULL |
| `created_at` | Template identity creation timestamp |
| `active_version_id` | Optional FK to the currently approved version, added only if circular-FK handling is clean; otherwise resolve approved version by status/version |

Unique: `(company_id, report_type_id)`.

### 2.2 `company_table_template_version`

Immutable revision of the layout contract.

| Column | Purpose / constraint |
|---|---|
| `template_version_id` | Stable PK |
| `template_id` | FK to logical template; NOT NULL |
| `version_number` | Positive integer, unique within template |
| `status` | DRAFT, APPROVED, RETIRED |
| `source_workbook_sha256` | Exact representative workbook fingerprint |
| `source_file_name` | Provenance label only; not identity |
| `template_schema_version` | Version of this metadata schema |
| `created_at`, `approved_at` | Lifecycle timestamps; approved_at required for APPROVED |
| `supersedes_version_id` | Optional self-FK to prior version |

Unique: `(template_id, version_number)`. At most one APPROVED version per logical template. Approved versions are immutable; a layout change creates a new DRAFT version and then approval. Historical ReportVersion records must reference the exact template version used.

Do not use a mutable boolean such as `is_current` as the sole lifecycle control. Do not overwrite an approved version in place.

### 2.3 `template_worksheet`

One record per worksheet represented in a template version.

| Column | Purpose / constraint |
|---|---|
| `worksheet_id` | Stable PK within the template version |
| `template_version_id` | FK; NOT NULL |
| `sample_ordinal` | One-based worksheet position in the sample |
| `sample_name` | Literal sample name |
| `identity_strategy` | Explicit deterministic matching strategy; initially unresolved |
| `is_required` | Whether a later workbook must contain a matching worksheet |

Unique: `(template_version_id, sample_ordinal)`; also unique sample name within version where names are required to be unique. Ordinal/name are sample evidence, not silently assumed stable runtime identifiers. Runtime matching policy remains a separate gate.

### 2.4 `template_layout_node`

A unified parent/child structure for top-level tables and sub-tables. This avoids separate table and sub-table schemas with duplicated columns.

| Column | Purpose / constraint |
|---|---|
| `node_id` | Stable PK |
| `worksheet_id` | FK; NOT NULL |
| `parent_node_id` | Nullable self-FK; NULL for top-level table |
| `node_kind` | TABLE or SUBTABLE |
| `node_code` | Stable code within this template version, e.g. T03 / T03-S01 |
| `display_name` | Approved structural label; not a canonical metric |
| `order_index` | Reading/order sequence |
| `min_row`, `max_row`, `min_column`, `max_column` | Exact sample bounds |
| `title_cell_coordinate` | Optional source locator for red/green title marker |
| `structural_fingerprint` | Optional deterministic fingerprint for matching; algorithm/version must be specified |

Constraints:
- TABLE has no parent; SUBTABLE has exactly one TABLE parent on the same worksheet and template version.
- No nested SUBTABLE under SUBTABLE in V1 unless a real workbook requires it and a separate decision expands the contract.
- Bounds must be positive and ordered; child bounds must lie inside parent bounds.
- `node_code` and `order_index` are unique within their worksheet/version scope.
- A sub-table's bounds and identity are independent records; parent definitions are referenced, not copied.

A unified node table gives runtime requests one stable path for both table and sub-table identifiers while retaining the explicit parent-child relationship.

### 2.5 `template_node_range`

Stores structural ranges for a layout node. Multiple ranges are allowed; a Header is not forced into one contiguous rectangle.

| Column | Purpose / constraint |
|---|---|
| `range_id` | PK |
| `node_id` | FK; NOT NULL |
| `range_role` | HEADER, BODY, FOOTER |
| `range_order` | Ordered range/level |
| `header_level` | Nullable; explicit level for HEADER ranges |
| `min_row`, `max_row`, `min_column`, `max_column` | Exact range bounds |
| `source_a1_range` | Human/debug locator, derived from numeric bounds or validated against them |

Unique: `(node_id, range_role, range_order)`. HEADER may contain multiple ordered ranges/levels. BODY may contain multiple disjoint ranges if later evidence requires it. FOOTER is optional and has no row by default. Do not infer FOOTER from final-row position.

For the first implementation, ranges are structural locators only. They do not grant extraction permission.

### 2.6 `template_header_binding`

One explicit Header resolution per layout node.

| Column | Purpose / constraint |
|---|---|
| `node_id` | PK and FK to layout node |
| `binding_mode` | OWN or INHERIT |
| `source_node_id` | Nullable FK to layout node; required for INHERIT, NULL for OWN |
| `definition_version` | Optional local revision marker if needed |

Rules:
- OWN means the node's Header ranges and column definitions are defined locally.
- INHERIT means the node resolves the Header/column definition from its parent node by reference.
- In V1, INHERIT may reference only the direct parent; no arbitrary cross-tree reference.
- An INHERIT node must not also define local HEADER ranges or duplicate column definitions.
- An OWN node must have at least one HEADER range and a complete local column definition.
- Cycles, missing parent bindings, conflicting inherited/own definitions, and partial silent overrides are hard validation failures.
- If a child differs semantically, switch the whole child binding to OWN in V1. Per-column partial override is deferred until a real requirement proves it necessary; this keeps resolution deterministic.

Header inheritance is based on unchanged column meaning, order, unit/basis, and temporal interpretationâ€”not merely similar visible labels.

### 2.7 `template_column_slot`

Defines ordered physical column positions under an OWN Header definition. It describes layout slots, not financial values.

| Column | Purpose / constraint |
|---|---|
| `column_slot_id` | PK |
| `node_id` | FK to the node owning the Header definition |
| `slot_code` | Stable code within node, e.g. COL-01 |
| `ordinal` | Logical column order |
| `source_column_index` | Sample worksheet column index |
| `column_role` | DATA, LABEL, CONTEXT, or another explicitly controlled role |
| `header_path_key` | Optional stable key for the resolved multi-level header path; not copied display text |

Unique: `(node_id, slot_code)`, `(node_id, ordinal)`, and `(node_id, source_column_index)` unless an explicitly approved merged/multi-column structure requires a different representation. A child using INHERIT resolves the parent's slots by reference. Do not duplicate the parent's slots.

Canonical FinancialMetric/Dimension mapping is deliberately not stored in this table. A physical column slot is not itself a metric.

### 2.8 `template_extraction_span`

Compact, exact representation of positive extraction targets. Store vertical runs per source column rather than one row per raw cell or a broad rectangle that would accidentally include unannotated cells.

| Column | Purpose / constraint |
|---|---|
| `span_id` | PK |
| `node_id` | FK to owning table/sub-table |
| `source_column_index` | Sample worksheet column |
| `start_row`, `end_row` | Inclusive row interval |
| `value_state_policy` | V1 fixed policy: BLANK_GRAY_AS_ZERO |
| `span_order` | Stable ordering |

Unique: `(node_id, source_column_index, start_row, end_row)`. Spans must be non-overlapping within a node/column and lie inside that node's BODY ranges. Every span must map to a defined column slot (inherited or owned). If isolated cells exist, represent them as a one-row span. Do not expand spans across black or uncolored gaps. The approved annotation audit is the source for these positive targets; runtime matching later maps the template spans to the corresponding structure in a new workbook.

The template stores the positive extraction mask, not the original cell contents or a full copy of all gray/black/uncolored formatting. Blank gray means numeric zero; it is not NULL and not skipped. Black and uncolored cells are not represented as positive spans.

### 2.9 Semantic mapping boundary (separate contract)

Do not add `financial_metric_id`, canonical units, period IDs, or row-label-to-metric assumptions directly to the layout node or column-slot tables at this stage.

A later, versioned semantic mapping layer must connect:
- a resolved table/sub-table and column slot;
- approved row-axis/label definitions and any dimensions;
- source header identity/path;
- canonical FinancialMetric and approved Dimension values;
- temporal meaning (INSTANT/DURATION, YTD/standalone, comparative period);
- unit/basis and value semantics.

This separation is necessary because the same physical layout slot can change meaning between template versions, and the same semantic metric can appear at different coordinates in different templates. The mapping layer must be separately versioned and immutable after approval. Unknown in-scope labels/headers must reject the report; no fuzzy fallback or generic OTHER is introduced by this proposal.

## 3. Runtime request path

The intended request path is:

1. Resolve `company_id` and `report_type_id`.
2. Resolve the exact approved `template_version_id` applicable to the ReportVersion; historical facts retain the version used.
3. Resolve the requested `node_id` (top-level table or sub-table) by stable `node_code`.
4. Resolve Header binding: OWN uses local Header/column slots; INHERIT follows the direct parent reference.
5. Resolve canonical semantic mapping version and requested metric/dimension/period.
6. Use approved extraction spans and the deterministic workbook matcher to locate source observations.
7. Return canonical input facts through the existing financial data contract; do not query the workbook by display title or reconstruct an Excel grid.

The application-facing request should be conceptually expressible as:
`company_id + report_type_id + table_node_code + metric_id + financial_period + dimensions`.
The exact service/API signature is outside this schema proposal.

## 4. Parsian application to the current draft

- One template identity for Parsian + PERIODIC_FINANCIAL; one version for the standardized sample once approved.
- One worksheet record for `Recovered_Sheet1`; the deleted temporary `Sheet1` is excluded.
- 17 parent TABLE nodes and 15 SUBTABLE child nodes, using the candidate bounds in `PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md`.
- All 15 current child nodes provisionally use `INHERIT` to the direct parent's Header definition. A child changes to OWN only if its column meaning, order, unit/basis, or temporal interpretation differs.
- Header/Body ranges follow the provisional section 12 map. No Footer rows are created because no Footer is evidenced.
- Positive extraction spans are generated only from validated gray-cell coordinates, compressed into contiguous vertical runs per column. Do not infer targets from Body membership or include black/uncolored cells.
- These 17+15 nodes and their coordinates remain candidate data, not approved production template records. Owner spot-check is not blanket approval.

## 5. Integrity and query-performance rules

- Use integer surrogate primary keys for SQLite joins; keep stable human-readable node codes unique within a template version for request readability.
- Add indexes on `company_table_template(company_id, report_type_id)`, `company_table_template_version(template_id, status, version_number)`, `template_worksheet(template_version_id)`, `template_layout_node(worksheet_id, parent_node_id, node_kind, order_index)`, `template_node_range(node_id, range_role, range_order)`, `template_column_slot(node_id, ordinal)`, and `template_extraction_span(node_id, source_column_index, start_row)`.
- Enforce foreign keys and CHECK constraints in SQLite; enable foreign-key enforcement for every connection.
- Use composite uniqueness/foreign-key constraints where needed to prevent a child node, range, slot, or span from crossing template-version/worksheet ownership boundaries.
- Resolve inherited Header definitions in one parent lookup; do not materialize/copy inherited slots into child rows.
- No JSON blob as the primary persistence format. JSON may be used only for non-authoritative diagnostics/fingerprints if a later requirement justifies it.
- Keep the approved template version immutable. A new sample/layout produces a new version; historical report extraction remains reproducible.

## 6. Explicit exclusions

This proposal does not define:
- production semantic metric/dimension catalogs or source-label mappings;
- deterministic worksheet/table matcher algorithm or coordinate-drift policy;
- report-version/template-version selection if a company has multiple approved templates for the same report type;
- full template approval for Parsian;
- workbook archival or raw cell persistence;
- canonical financial fact schema, report-period schema, or runtime API shape;
- ORM classes, Alembic migrations, code, tests, or data migration.

These are separate tasks/gates. Do not begin implementation solely from this proposal.

## 7. Open implementation checks before ORM/migration

1. Inspect current ORM models and migration history to identify existing template-like tables or naming conflicts before adding any table.
2. Confirm report-type FK target and whether the existing ReportVersion can reference `template_version_id` without violating migration safety.
3. Decide whether `active_version_id` is needed; the safe baseline is to query the one APPROVED version and enforce a partial unique index.
4. Verify SQLite CHECK/partial-index support in the project's supported SQLite version.
5. Specify deterministic worksheet identity and layout matcher before accepting later workbooks.
6. Validate the proposed extraction-span compression against all gray coordinates, including blank-gray cells and gaps, before generating any template records.
7. Complete owner approval of candidate bounds and a separate-period drift-validation workbook before production approval.

## 8. Status

DB-DES-008 remains a design proposal for persistent storage and management workflow. The pure runtime resolver documented in Â§9 does not change this status or close DB-ING-006 / Task 033. Task 033 remains PARTIAL.

## 9. PROMPT 4 runtime-contract advancement â€” 2026-12-03

PROMPT 4 authorizes implementation where the existing decisions suffice. The following pure in-memory contract is now implemented in `src/ingestion/excel/template_catalog.py` and used by the Excel adapter and canonical writer entry point:

- One logical template identity is scoped to exactly one company and report type.
- Each structural version is immutable and identified by its template ID and version.
- Lifecycle states are DRAFT, APPROVED and RETIRED. DRAFT is not matcher-approved; APPROVED requires matcher approval and a nonempty approval reference.
- A catalog snapshot must contain one connected, explicit `supersedes_version` chain with unique version identities. No version is inferred from ordering or â€œlatestâ€ naming.
- Runtime resolution returns exactly one APPROVED version for the exact company/report scope. Missing, inactive, ambiguous and incompatible catalogs fail closed. Caller semantic selections must match that same scope.

This resolver validates a supplied snapshot; it is not a persistence layer, does not authenticate approval references and does not create owner approval. The writer continues to resolve durable canonical approval records separately. The Parsian candidate register remains `CANDIDATE_ONLY_NOT_APPROVED`.

### 9.1 Decisions still required before persistent ORM/schema/UI work

1. **Report-type target:** existing legacy `reports.report_type` is free text and canonical `report_type_id` is a string; no report-type catalog/FK target exists. Choosing or introducing one changes referential integrity and migration/backfill requirements.
2. **Canonical version linkage:** decide whether `canonical_report_versions` should reference a persistent template-version PK directly or retain the current exact `(template_id, template_version, template_sha256, template_approval_ref)` snapshot. A direct FK improves referential integrity but requires a new physical contract and migration; the existing snapshot preserves submitted identity without a template catalog row.
3. **Approval authority and UI host:** define the authorized lifecycle operator and approval evidence workflow. The repository has no application shell/navigation to host connected management UI; a standalone UI would not establish durable ownership or approval.
4. **Layout compatibility policy:** decide whether a structural change always creates a new logical template version (the current immutable contract assumes yes) and what source-workbook fingerprint/approval workflow qualifies a production version. The pure resolver does not define Parsian geometry or semantic mapping approvals.

Until these are resolved and authorized, persistent catalog tables, migrations and UI remain out of scope. The pure resolver is reusable without those decisions. Task 033 remains PARTIAL; no production template or mapping is approved by this implementation.


## 9. Gray extraction-span ownership audit â€” 2026-11-18

A coordinate-level reconciliation was performed from section 3 of `PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md` against the candidate parent/sub-table bounds and owner-confirmed gray-only extraction rule. This is a reconciliation of the recorded Markdown coordinate inventory; the assistant did not open the XLSX directly. All counts remain provisional until the owner approves the candidate geometry and the source workbook is validated.

### 9.1 Count reconciliation

The 17 table entries in the annotation map resolve to 459 gray target cells, matching the owner-supplied audit total. Compressing consecutive gray rows independently for each source column yields 60 vertical extraction spans. No span crosses an unannotated row gap.

| Table | Gray cells | Assigned to child sub-tables | Assigned to parent only | Total spans |
|---|---:|---:|---:|---:|
| T01 | 56 | 56 | 0 | 6 |
| T02 | 12 | 10 | 2 | 4 |
| T03 | 70 | 70 | 0 | 6 |
| T04 | 143 | 143 | 0 | 11 |
| T05 | 66 | 66 | 0 | 6 |
| T06 | 48 | 0 | 48 | 8 |
| T07 | 7 | 7 | 0 | 1 |
| T08 | 4 | 0 | 4 | 1 |
| T09 | 6 | 0 | 6 | 1 |
| T10 | 18 | 18 | 0 | 1 |
| T11 | 3 | 0 | 3 | 1 |
| T12 | 12 | 0 | 12 | 3 |
| T13 | 3 | 3 | 0 | 3 |
| T14 | 2 | 0 | 2 | 1 |
| T15 | 1 | 0 | 1 | 1 |
| T16 | 3 | 0 | 3 | 1 |
| T17 | 5 | 0 | 5 | 5 |
| **Total** | **459** | **373** | **86** | **60** |

The 60 spans comprise 36 child-owned spans and 24 parent-owned spans. T02's gray cells at row 62 remain parent-owned; its rows 64â€“68 fall within its green-marker child. All gray cells in the other listed child partitions are assigned to the corresponding child. Tables without a green-marker child retain their gray spans at the parent node.

### 9.2 Required ownership rule

To prevent duplicate extraction:

1. Every positive extraction coordinate belongs to exactly one `template_layout_node`.
2. If a gray coordinate lies inside a validated child SUBTABLE, assign it to that child node. Otherwise assign it to the parent TABLE node.
3. A parent-table request resolves the parent's own spans plus the spans of its descendants, each coordinate exactly once. A sub-table request resolves only that sub-table's own spans and any descendants it may have under a future explicitly approved extension.
4. Do not persist the same coordinate as both a parent span and a child span. Header inheritance does not change extraction-span ownership.
5. The validator must reject overlapping spans across nodes within the same worksheet/template version, not merely overlaps within one node. It must also reject a span outside its node's BODY range, outside the node's bounds, or mapped to an undefined/inherited-unresolved column slot.
6. A span is a contiguous vertical run in one source column. Split it at every non-gray row, including black or uncolored cells. A blank gray cell remains inside the span and is extracted as zero.

This makes parent-level retrieval a hierarchical query over node ownership, rather than duplicate persistence of parent and child targets.

### 9.3 Limits and acceptance conditions

- The 459-cell and 60-span reconciliation is based on the Markdown coordinate inventory and must not be represented as a fresh XLSX audit or production approval.
- Candidate bounds and child partitions remain unapproved except for the owner's reported spot checks.
- Before serialization, an owner-approved coordinate map must be used to regenerate spans, and an independent validator must prove: total target-cell count equals 459 for this sample; every target is inside exactly one node; no non-gray coordinate is included; all blank-gray coordinates remain included; and parent queries equal the union of parent-owned plus descendant-owned targets without duplicates.
- The current 60-span count is an expected result for the present candidate map, not a permanent schema invariant. A corrected annotation or approved layout revision may change it.

### 9.4 Design consequence

Keep `template_extraction_span.node_id` as the exclusive owner of each target. Add a cross-node overlap validation at TemplateVersion/worksheet scope. Parent retrieval must traverse the node hierarchy and union descendant spans; do not materialize duplicate parent copies of child spans. This is a refinement of DB-DES-008's proposed extraction-span model and does not authorize ORM, migration, runtime code, or production Template records.

## 10. PROMPT 5 implementation contract — 2026-12-03

The source implementation now provides the first persistent BANK catalog slice. `canonical_report_types` contains only `MONTHLY_ACTIVITY` and `PERIODIC_FINANCIAL`; `company_table_template` has one unique `(company_id, report_type_id)` scope; `company_table_template_version` has immutable structural identity, positive version number, lifecycle/audit fields, an explicit same-template `supersedes_version_id`, and a partial unique index allowing at most one `APPROVED` row per template. The normalized layout is `template_worksheet` ? `template_layout_node` ? `template_node_range`, with header bindings/cells and extraction span/column-slot tables. ORM checks enforce lifecycle shape, positive bounds, role codes and hash syntax.

`canonical_report_versions.template_version_id` is a nullable `ON DELETE RESTRICT` FK for historical rows. New Excel writer calls require the exact persisted approved version ID and verify company, report type, template identity, label and structural hash before insert; the exact ID is stored with the report version. Existing rows are not guessed or backfilled. Existing `canonical_reports.report_type_id` cannot be safely rebuilt without rewriting an inbound-FK table, so migration 13 installs INSERT/UPDATE guards against the controlled type catalog instead of adding an unsafe SQLite table rebuild. Existing unsupported values fail preflight and are not reclassified.

Migration 13 is the clean-install catalog increment; migration 14 is the continuation after historical v9. Catalog creation, type seeding, the canonical FK addition and report-type guards run in one SQLite transaction. The repository resolves only the exact company/report scope and BANK companies; lifecycle methods require an existing matching template approval record and caller-owned transaction. Promotion retires the prior approved version before approving the new one. No migration was run.

The current layout writer persists table nodes, subtable nodes, exact header cells and ranges. Semantic column meanings remain outside the geometry catalog. Runtime round-trip currently supports the structural matcher’s declared worksheet/table/header/body/exclusion representation; deeper header inheritance and column-slot semantics need owner-run acceptance. No UI or authentication framework exists in this repository: the lifecycle service accepts actor attribution but does not authenticate actors. A future UI must provide authenticated actor identity and call these service methods inside a managed transaction. Parsian records remain uninserted and `CANDIDATE_ONLY_NOT_APPROVED`.

DB-DES-008 is IMPLEMENTED AT SOURCE LEVEL, awaiting owner execution of the authored migration/lifecycle tests, schema comparison on disposable databases, and authenticated UI integration. Tasks 013, 016 and 033 remain PARTIAL.

## Owner-run verification handoff

Run the focused BANK catalog and migration regression from PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pytest src/tests/test_template_catalog_repository.py src/tests/test_excel_template_catalog.py src/tests/test_excel_adapter.py src/tests/test_canonical_writer.py src/tests/test_historical_v9_recovery_lineage.py src/tests/test_migration_12_constraints.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_share_history.py src/tests/test_stage1_database_integrity.py src/tests/test_stage1_rules.py --basetemp=Temp\pytest-prompt5-focused-20261203
```

Then run the full suite:

```powershell
.\.venv\Scripts\python.exe -m pytest src/tests --basetemp=Temp\pytest-prompt5-full-20261203
```

These commands are for owner execution only. They were not run by the implementer. No database was opened and no migration was executed during PROMPT 5.

## 11. Owner scope correction — one shared BANK template — 2026-12-07

The owner decision in Master Packet §§9.100–9.101 supersedes the company-scoped template identity proposed in the original design and implemented in the first persistent catalog slice.

For the active BANK scope, the catalog key must be `(industry_code='BANK', report_type_id)`. There must be one shared approved template version per supported BANK report type, reused by every BANK company through the same `template_version_id`; do not clone template rows or versions per company. Company identity remains on reports, versions, facts, and company-specific approvals/provenance, but is not the Template catalog owner.

Template approval scope must bind the BANK industry, report type, template ID, version label, and structural hash. Runtime resolution must first validate that the requested company belongs to BANK, then resolve the one shared approved template for the report type. A non-BANK company, missing approval, multiple approved versions, hash mismatch, or incompatible lifecycle chain must fail closed.

Implementation must preserve historical company-scoped catalog rows and historical report-version FKs without guessing or rewriting their identity. Use an additive/shared-scope migration design or a separately versioned shared-scope root, with explicit compatibility for the existing company-scoped catalog. Do not run migrations against the owner's operational database without separate authorization.

This change is a catalog-scope correction only. It does not reopen the approved BANK extraction colors, instructions, table layout, or geometry. Semantic Metric and temporal/unit mappings remain separately approved. Until the shared-scope ORM/repository/lifecycle/writer path and two-company same-version regression are owner-accepted, Task 016 and Task 033 remain PARTIAL.



## 12. Current implementation alignment — 2026-12-07

This proposal's original company-scoped design in §§1–3 is historical design context and is superseded for the active BANK scope by the owner's binding decision recorded in the Master Working Packet §§9.100–9.104. Do not implement a separate template per bank.

Current BANK implementation:
- The catalog root supports explicit COMPANY and INDUSTRY scope; the active BANK path uses INDUSTRY scope keyed by `(industry_code='BANK', report_type_id)`.
- One approved template version is shared across BANK companies for each controlled report type. Historical COMPANY-scoped roots and their version/FK lineage are retained but are not selected as a BANK fallback.
- Template approval is scoped to industry, report type, template identity, version, and structural hash. Company identity remains independently validated and retained on report/provenance records.
- Repository, lifecycle, adapter, matcher, and canonical-writer integration are implemented and covered by owner-run regression tests. The owner reported 21 repository tests, 27 adapter/matcher/integration tests, 46 catalog/input/DTO tests, and 2287 passing tests for the full project suite on 2026-12-07.

Not yet production-accepted:
- The actual owner-approved common BANK workbook/template definition and exact approval record have not yet been registered/connected to the catalog in the production workflow.
- A real workbook has not yet been validated end-to-end through adapter and writer.
- Template authoring/management UI and actor authentication are not claimed complete by this implementation status.
- No operational migration or database action is authorized by this note.

The shared BANK template's approved colors, geometry, and extraction instructions remain settled. Do not repeat their audit or alter them to accommodate a workbook. Any genuine incompatibility must be documented precisely and paused for owner review. Tasks 016 and 033 remain PARTIAL until the real approved template is connected and real-workbook validation is evidenced. Non-BANK template policy remains undecided and outside the current scope.



---

### Absorbed: DB_DES_013_DETERMINISTIC_EXCEL_TEMPLATE_MATCHING_CONTRACT.md

# DB-DES-013 — Deterministic Excel Template Matching Contract

Status: PROPOSED V1 CONTRACT  
Date: 2026-11-18  
Scope: Matching a later Excel report to an approved Company Table Layout Template  
Authority: Owner decisions recorded in `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`

## 1. Purpose and boundary

This contract defines how an incoming workbook is matched to an already approved, versioned Company Table Layout Template before any financial value is persisted.

It does not define Excel cell reading (DB-ING-005), visual annotation authoring, canonical metric/dimension mapping, fiscal-period interpretation, or the physical ORM/migration implementation. It does not approve the current Parsian candidate coordinates. It must not be used to bypass the approval and independent-period validation gates in DB-ING-006 / Task 033.

The matcher is a deterministic validator and locator, not an AI classifier. It must never choose the "closest" candidate or repair an ambiguous workbook by guessing.

## 2. Required inputs

The matching operation receives:

- resolved `company_id`;
- resolved report-family / `report_type_id`;
- a fully identified incoming ReportVersion (including its source workbook fingerprint);
- one exact APPROVED TemplateVersion applicable to that company and report family;
- read-only workbook observations from the Excel Reader;
- the approved matching rules and structural definitions belonging to that TemplateVersion.

Company identity, report family, publication status, audit/restatement priority, and financial-period identity are resolved outside the structural matcher. The matcher must not infer them from worksheet titles or numeric content.

If zero or more than one approved TemplateVersion is applicable, stop before workbook matching. Do not select the newest template merely because it is newest; template applicability must be explicit and deterministic.

## 3. Matching stages — all gates are mandatory

### Stage 0 — preconditions

1. Confirm the workbook is readable and its source fingerprint is available.
2. Confirm exactly one applicable approved TemplateVersion has been selected.
3. Confirm the TemplateVersion is internally valid: unique node codes, valid parent-child relationships, valid range containment, resolved Header inheritance, valid column slots, and no cross-node extraction-span overlap.
4. If a precondition fails, reject the report before extracting or persisting facts.

### Stage 1 — worksheet resolution

Resolve each required worksheet using only the worksheet identity rule explicitly stored in the TemplateVersion.

Permitted evidence may include exact worksheet name, ordinal, required/optional status, and an explicitly approved combination of these. The implementation must not silently fall back from a failed name match to an ordinal match, or vice versa.

- Every required worksheet must resolve to exactly one incoming worksheet.
- One incoming worksheet cannot satisfy two required worksheet definitions unless the Template explicitly allows reuse (not expected for V1).
- Missing, duplicate, or ambiguous matches reject the whole report.
- Unexpected worksheets are ignored only when the Template explicitly marks them as permitted extras; otherwise reject or route to review according to an explicit policy.

**Open evidence gate:** The Parsian sample contains one worksheet, `Recovered_Sheet1`. Its name and ordinal are sample facts, not yet a validated later-period identity rule. The exact V1 identity rule remains unselected until an independent workbook is compared.

### Stage 2 — top-level table candidate location

For each required top-level TABLE node, enumerate candidate locations only within its resolved worksheet and using approved deterministic anchors/rules.

An anchor may be an exact table-title label, an explicitly approved alias, a relative location rule, or another structural key stored in the Template. Any text normalization must be a finite, documented transformation (for example Unicode normalization, trimming, and approved whitespace normalization). Normalization must not rewrite words, translate labels, or collapse distinct labels.

- Exact label aliases must be explicitly stored and versioned; no inferred aliases.
- A candidate must satisfy all required structural constraints for that node.
- Each required table must have exactly one candidate.
- Candidate assignments must be globally one-to-one; one source region cannot satisfy multiple table nodes.
- Zero candidates, multiple candidates, or conflicting assignments reject the whole report.

A title label by itself is not sufficient evidence if the same label can occur more than once. The approved structural fingerprint and contextual constraints must also validate.

### Stage 3 — structural fingerprint validation

Validate the candidate against the Template's approved structural fingerprint. The fingerprint may include:

- ordered header text paths and their resolved levels;
- merged-cell geometry and merged-range relationships;
- number and order of columns;
- relative positions of title, header, body, and optional footer;
- approved parent/child node inventory and order;
- approved row/column shape constraints;
- stable non-value structural markers explicitly approved for matching.

The fingerprint must exclude financial values and formatting features that are not part of the runtime contract. In particular, runtime matching must not depend on annotation colors, borders, or sample-only visual styling.

No probabilistic score or similarity threshold is permitted in V1. Each required fingerprint condition is either satisfied by an explicit rule or it fails. If a future version introduces a bounded variation, that variation must be an explicit, versioned rule with positive and negative test cases.

### Stage 4 — sub-table resolution

Resolve each required SUBTABLE within its already matched parent table, using its own approved exact anchor/alias and structural constraints.

- A child must resolve to exactly one location inside its matched parent.
- Child order and parent-child containment must match the approved Template.
- A child cannot cross the parent boundary or overlap another child unless the Template explicitly defines a non-overlapping structural relationship.
- Missing, duplicate, ambiguous, unexpected, or out-of-parent child regions reject the report.

Header inheritance is resolved through the Template relationship. It is not inferred by comparing values or by copying the parent's header into the child.

### Stage 5 — coordinate mapping and drift policy

The matcher returns a deterministic mapping from every approved Template node/range/span to the corresponding incoming worksheet coordinates.

Sample A1 coordinates are provenance and the baseline. They are not permission to apply an unbounded row/column offset to a later workbook.

- Exact-coordinate matching is valid only where the approved Template explicitly requires fixed coordinates.
- Relocation is allowed only through a deterministic rule validated against independent later-period workbooks and stored in the TemplateVersion (for example, a uniquely identified title anchor plus approved relative offsets).
- No global shift, nearest-title search, fuzzy text matching, or silent coordinate repair is allowed.
- If a coordinate differs and no approved relocation rule explains it, reject the report for review.
- Every resolved source coordinate must remain within its matched node and its approved BODY/optional FOOTER range as applicable.

**Open evidence gate:** No second-period Parsian workbook has yet been validated. Therefore no general coordinate-drift tolerance or relocation rule is approved by this document.

### Stage 6 — extraction-plan validation

Before reading values for persistence, construct an immutable in-memory extraction plan and validate it as a whole:

1. Every expected required table and sub-table is present exactly once.
2. Every extraction span maps to a valid source range and resolved column slot.
3. Every positive extraction coordinate is owned by exactly one layout node.
4. No non-gray/unapproved sample coordinate is included in the generated sample plan; in later workbooks, only the Template's approved mapped spans are extracted (runtime colors are irrelevant).
5. Blank source cells at approved extraction coordinates remain present in the plan and are interpreted as numeric zero under the owner's rule.
6. Parent requests resolve parent-owned spans plus descendant-owned spans without duplicate coordinates.
7. No source coordinate is assigned to two canonical output positions unless a separately approved semantic rule explicitly permits it (none is assumed here).

Any violation rejects the entire report before persistence.

## 4. Fail-closed and atomic ingestion

The report is one structural acceptance unit.

- A missing, duplicated, ambiguous, or materially changed required worksheet/table/sub-table rejects the whole report.
- No partial table persistence is permitted.
- Structural matching and all downstream semantic/period/value validations must finish before canonical facts are committed.
- Canonical facts for one report are inserted in one database transaction. Any validation or insert failure rolls back the whole report.
- Diagnostics may be retained separately, but rejected raw workbook cell grids and derived financial outputs are not persisted under the current storage policy.

The matcher must return either:
- `MATCHED` with one complete, validated coordinate map and extraction plan; or
- `REJECTED` with one or more deterministic diagnostics.

There is no `PARTIALLY_MATCHED`, `BEST_EFFORT`, or auto-corrected success state in V1.

## 5. Diagnostics and reproducibility

Every rejection diagnostic must identify:

- company/report family and incoming ReportVersion reference;
- selected TemplateVersion ID and version;
- worksheet/node code;
- expected rule or fingerprint component;
- observed value/structure and source coordinates, where available;
- stable error code and human-readable explanation.

A successful match records the exact TemplateVersion and matching-rule version used, source workbook fingerprint, and the resolved source coordinate map/locator provenance required by the approved persistence contract. It must not store the raw workbook grid.

Given the same workbook bytes, TemplateVersion, and matcher implementation version, matching must produce the same result and coordinate map.

## 6. Explicitly prohibited behavior

V1 must not:

- use fuzzy string similarity, embeddings, an LLM, or numeric-content heuristics to select a table;
- use annotation colors or borders in later reports;
- infer missing company industry, fiscal start month, report type, period, metric, unit, or temporal meaning;
- treat a blank unannotated cell as zero;
- ignore unknown or extra in-scope structures silently;
- accept a partial workbook or persist only the tables that happened to match;
- silently pick the first, nearest, newest, or highest-scoring candidate;
- rewrite the approved TemplateVersion in place when a report differs.

## 7. Required acceptance tests before implementation approval

The matcher design is not implementation-ready until the following fixtures and tests exist:

1. Exact approved workbook matches and produces a stable coordinate map.
2. Each required worksheet missing, duplicated, or ambiguous is rejected.
3. Each required top-level table missing, duplicated, or ambiguous is rejected.
4. Repeated title text is disambiguated only by approved structural context; otherwise rejected.
5. Header text, order, merged ranges, or column count changed outside an explicit allowed rule is rejected.
6. Missing, duplicated, reordered, or out-of-parent sub-table is rejected.
7. A coordinate shift without an approved relocation rule is rejected.
8. A shift covered by an explicitly approved relocation rule maps to the correct cells.
9. Extra worksheet/table behavior follows explicit policy and is tested.
10. Cross-node extraction-span overlap and duplicate parent/child coordinates are rejected.
11. Blank approved extraction cells remain in the plan and become numeric zero.
12. One structural/semantic failure causes zero canonical facts to be committed.
13. Identical inputs produce byte-for-byte equivalent normalized match results/diagnostics.

Tests must use at least one independent later-period workbook for each report family being approved. Re-running audits on the same sample workbook does not satisfy this requirement.

## 8. Open decisions and gates — not guessed here

The following cannot be finalized from the current Parsian sample alone:

1. Worksheet identity rule for later reports (name, ordinal, or explicit combination).
2. Whether title text is stable across reporting periods; approved aliases, if any.
3. Which structural fingerprint components are stable across periods and which may vary.
4. Whether any tables move when earlier sections expand/collapse, and the deterministic relocation rule if so.
5. Exact policy for unexpected extra worksheets/tables.
6. Whether each of the 17 candidate parent bounds and 15 child partitions is approved.
7. Whether child-specific headers differ from inherited parent headers.
8. Independent-period drift validation using a second Parsian periodic workbook.

Until these gates are closed, the matcher contract is a design baseline only. Do not implement production matching, generate approved Template records, or ingest reports based on the candidate map.

## 9. Status

DB-DES-013 establishes the deterministic, fail-closed matching contract for V1. It does not close DB-ING-006 / Task 033. No ORM, migration, runtime code, database data, or tests are changed by this document.



## 10. Implementation and owner-run regression status — 2026-12-07

The historical design statements in §7–§9 describe the contract baseline at the time this document was authored. They are not a statement that no implementation or regression coverage exists in the current repository.

Current implementation evidence:
- The persistent BANK template catalog resolves one INDUSTRY-scoped root by `(industry_code='BANK', report_type_id)`; it does not fall back to historical COMPANY-scoped roots.
- The resolver validates the active company identity approval and resolves the exact approved shared template version.
- The lifecycle service validates the industry/report/template/version/hash approval scope; the canonical writer validates and persists the same shared template-version identity while preserving the company identity on the report.
- The deterministic matcher and Excel adapter are connected to the persistent catalog/writer path. Structural matching remains fail-closed; later-workbook annotation colors are not used as runtime selection signals.

Owner-run regression evidence reported on 2026-12-07:
- Template catalog repository: 21 passed.
- Excel adapter + template matching + canonical ingestion integration: 27 passed.
- Template catalog + canonical input + observation DTO: 46 passed.
- Full project suite: 2287 passed in 51.32s.

The focused groups total 94 passing tests and are included within the full-suite result. These tests establish automated regression coverage for the current implementation; they do not establish production workbook acceptance.

Remaining production gate:
- Connect/register the actual owner-approved common BANK template definition and its exact approval record in the catalog.
- Validate at least one representative real workbook through the adapter and canonical writer. If it cannot be mapped, record only the exact bank/report/workbook/sheet/cell-range mismatch and pause that exception for owner review. Do not redesign or recolor the approved shared template.
- No migration or operational database action is authorized by this status note.

Tasks 016 and 033 remain PARTIAL until the real approved template is connected and real-workbook validation is evidenced. This update does not change the approved extraction policy or reopen any settled color, geometry, or instruction decision.



---

### Absorbed: DB_DES_015_PARSIAN_T03_TOTAL_ASSETS_MAPPING_PROOF.md

# DB-DES-015 — Parsian T03 / Total Assets Mapping Proof (Evidence-Limited Draft)

**Status:** PROOF OF DESIGN ONLY — candidate mapping; not owner-approved, not production-ready  
**Date:** 2026-11-18  
**Scope:** One row and two comparative value columns in Parsian periodic financial statement candidate T03  
**Depends on:** DB-DES-008, DB-DES-011, DB-DES-013, DB-DES-014, BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md, PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md, PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md

## 1. Why T03 was selected

T03 is the candidate table titled `صورت وضعیت مالی` (statement of financial position). It is suitable for a first mapping proof because its principal values are point-in-time balances. This permits a focused test of the distinction between:
- a physical column and its complete Header path;
- a row-axis label and its canonical metric candidate;
- the reporting/measurement date and the audit-status qualifier;
- the source's unit/scale and the canonical storage unit.

This is a single-row proof, not a complete mapping of T03.

## 2. Evidence and provenance limitations

The current corrected sample workbook is recorded as:
- file: `excel/parsian_periodic.xlsx`
- SHA-256: `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0`
- worksheet: `Recovered_Sheet1`
- used range: `A1:L411`

The available detailed cell-value/OOXML report (`parsian_periodic_report_3.md`) records an earlier two-sheet workbook package with SHA-256 `69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06`. It includes detailed header, label, and numeric-cell evidence for Recovered_Sheet1, but there is no retained-sheet XML hash proving byte identity with the corrected workbook. The corrected workbook's annotation audit independently confirms the gray extraction range includes B82:C94, but does not by itself re-confirm every literal cell value/header text listed below.

Accordingly, all exact cell text and values below are **historical detailed evidence requiring confirmation against the corrected XLSX** before approval. This document does not claim direct inspection of the XLSX.

## 3. Physical sample

### 3.1 Candidate table geometry

| Attribute | Evidence |
|---|---|
| Candidate table | T03 — صورت وضعیت مالی |
| Title cell | A77 |
| Candidate bounds | A79:C119 |
| Header rows | 79–80 |
| Header/label column | A |
| Data columns | B and C |
| Relevant sub-table | T03 child marker A81 — دارایی‌ها |
| Candidate child partition | Rows 81–94 |
| Target row | 94 |

The bounds and child partition are evidence-supported candidates, not owner-approved production bounds. See the annotation map and structural review for the unresolved geometry/approval conditions.

### 3.2 Header evidence for the two data slots

Detailed report-3 cell inventory records:

| Coordinate | Literal source text | Structural role |
|---|---|---|
| A79:A80 | `شرح` at A79; merged vertically through A80 | Row-label header |
| B79 | `دوره منتهی به ۱۴۰۳/۰۶/۳۱` | Current measurement-date header |
| B80 | `حسابرسی نشده` | Audit-status qualifier for B |
| C79 | `تجدید ارائه شده ۱۴۰۲/۱۲/۲۹` | Comparative/restated measurement-date header |
| C80 | `حسابرسی شده` | Audit-status qualifier for C |

The recorded merged ranges include A79:A80 and E79:E80. The target table candidate ends at column C; E is outside this candidate. Do not add E merely because a blue header exists elsewhere in the worksheet.

The resolved candidate paths are therefore:

- B: `[دوره منتهی به ۱۴۰۳/۰۶/۳۱, حسابرسی نشده]`
- C: `[تجدید ارائه شده ۱۴۰۲/۱۲/۲۹, حسابرسی شده]`

These paths preserve the two distinct header levels. Do not collapse audit status into the date text.

### 3.3 Row-axis evidence

The detailed report-3 yellow-cell inventory records:

- A81: `دارایی‌ها` — child/sub-table marker;
- A94: `جمع دارایی‌ها` — target row label.

Candidate row-axis path:

`[دارایی‌ها, جمع دارایی‌ها]`

The parent/child partition and exact ownership still require owner approval. This path is a candidate based on the recorded marker and row label.

### 3.4 Target value evidence

The detailed report-3 gray-cell inventory records:

| Coordinate | Stored value |
|---|---:|
| B94 | 5,139,354,983 |
| C94 | 4,848,153,182 |

The corrected annotation map also lists B82:C94 among gray extraction coordinates, but the two literal values above still require re-confirmation against the corrected workbook package because of the source-hash discrepancy in §2.

## 4. Candidate semantic mapping

| Mapping component | Candidate resolution | Status |
|---|---|---|
| Report family | PERIODIC_FINANCIAL | Candidate scope |
| Industry | BANK | Candidate scope; company/industry binding must be verified from authoritative company setup |
| Parent table | T03 / صورت وضعیت مالی | Candidate |
| Child node | T03 / دارایی‌ها | Candidate |
| Row-axis path | دارایی‌ها → جمع دارایی‌ها | Evidence-supported candidate |
| Canonical metric concept | Total assets / جمع دارایی‌ها | Candidate concept; not an approved stable metric code |
| Dimension set | Empty, if the canonical metric is company-wide total assets | Candidate; confirm no consolidation/entity dimension applies |
| Temporal kind | INSTANT | Strong semantic candidate because this is a statement-of-financial-position balance at a stated date |
| Duration basis | NOT APPLICABLE | Required for INSTANT under DB-DES-011 |
| Current measurement date | ۱۴۰۳/۰۶/۳۱ | Explicit in B79 |
| Comparative measurement date | ۱۴۰۲/۱۲/۲۹ | Explicit in C79 |
| Current audit status | حسابرسی نشده | Explicit qualifier in B80 |
| Comparative audit status | حسابرسی شده | Explicit qualifier in C80 |
| Source/canonical unit and scale | UNRESOLVED | Must not infer from magnitude or general convention |
| Scenario | Likely ACTUAL, but not approved by this proof | Must be bound by the approved interpretation standard |

### 4.1 Why the two columns are not interchangeable

B and C refer to different measurement dates and different audit statuses. They are not two values for one FinancialPeriod, nor should audit status be discarded. Each candidate fact has its own INSTANT period and ReportVersion/source provenance, while the audit-status qualifier participates in version eligibility/ranking according to the approved report-version contract. It must not automatically become a financial dimension merely because it appears in a Header level.

The phrase `تجدید ارائه شده` is evidence that C is a restated comparative column, but the exact ReportVersion relationship and its ranking must be resolved by the ReportVersion provenance/version rules. The Header phrase alone does not create a new ReportVersion.

### 4.2 Why unit/scale blocks canonical admission

The available header text shown above does not explicitly state currency or scale. The numeric magnitude is not valid evidence for deciding Rial, million Rial, or another scale. Until an approved source rule or explicit source evidence establishes the unit and scale:
- do not convert or rescale B94/C94;
- do not populate canonical currency/unit fields;
- do not admit these values as canonical FinancialFacts.

This is an intentional fail-closed result, not a failure of the mapping model.

## 5. What this proof establishes

1. The full column Header path is richer than the date label: it includes an independent audit-status level.
2. The row-axis path identifies a total asset balance within the assets section.
3. The semantic candidate is a stock/INSTANT fact, not a duration flow; therefore no YTD/STANDALONE basis is applicable.
4. Current and comparative columns have different measurement dates and must resolve to different FinancialPeriods.
5. Audit status is a source/version qualifier and should not be silently treated as a dimension or stripped from provenance.
6. A semantically recognizable metric is still not ingestible if unit/scale or source-package evidence is unresolved.

## 6. Explicit unresolved gates

Before this sample can be promoted to an approved mapping:

1. Re-open the corrected XLSX with SHA-256 `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0` and confirm A79:C80, A81, A94, B94, and C94 literally.
2. Confirm owner-approved T03 bounds and the A81–A94 child partition, including whether the child Header is inherited from the parent.
3. Confirm the company's BANK classification and whether the table reports consolidated/company-level facts or another entity scope.
4. Establish the explicit source unit and scale for the two value columns.
5. Bind the concept to an approved stable FinancialMetric code and approve the empty-dimension-set policy (or the correct explicit dimension set).
6. Confirm that the comparative restated column's ReportVersion/audit ranking and publication provenance are represented independently of the Header text.
7. Validate the same Header and row-axis semantics against a genuinely independent later-period Parsian periodic workbook. Reports 1–3 are analyses of the same sample package, not independent-period drift evidence.

## 7. Result and next step

**Result: PARTIAL PROOF — semantic shape resolved; canonical admission blocked.**

This sample demonstrates the DB-DES-014 mapping structure, but it does not approve a production mapping or close DB-ING-006 / Task 033.

The next useful evidence action is to verify the listed coordinates and unit/scale against the corrected XLSX itself. If the corrected workbook is not available in the current project workspace, the owner must supply that exact file; do not substitute the older package or infer the missing unit.

No ORM, migration, runtime code, database data, or tests were changed.



---

### Absorbed: DB_DES_016_PARSIAN_T01_INCOME_STATEMENT_MAPPING_PROOF.md

# DB-DES-016 — Parsian T01 / Income Statement Mapping Proof

**Status:** EVIDENCE-LIMITED DESIGN PROOF — candidate only; not owner-approved or production-ready  
**Date:** 2026-11-18  
**Scope:** Header paths, row-axis paths, and candidate fact semantics in T01 (statement of profit or loss)  
**Depends on:** DB-DES-008, DB-DES-011, DB-DES-013, DB-DES-014, DB-DES-015, `parsian_periodic_report_3.md`, and `PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md`

## 1. Purpose and selection

DB-DES-015 demonstrated the mapping structure on T03, a point-in-time balance-sheet table. This proof selects T01, the statement of profit or loss, to test a different case: duration/flow metrics with comparative columns, audit qualifiers, a black excluded column, and a unit note outside the table.

This is still a mapping proof, not a complete T01 mapping and not authorization to ingest values.

## 2. Evidence identity and limitations

The detailed report `database/reports/parsian_periodic_report_3.md` records workbook SHA-256:

`69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06`

The corrected workbook is recorded elsewhere as:

`95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0`

The structural review explicitly says the detailed report is an earlier package and no retained-sheet XML hash proves byte identity with the corrected workbook. Therefore all literal cell values and exact text below are historical evidence requiring confirmation against the corrected XLSX. This proof does not claim direct inspection of that corrected workbook.

Only `Recovered_Sheet1` is considered. The temporary `Sheet1` described in report 3 is excluded.

## 3. Physical candidate structure

| Attribute | Candidate evidence |
|---|---|
| Table | T01 — صورت سود و زیان |
| Title | A8 |
| Candidate bounds | A10:D42 |
| Header rows | 10–11 |
| Label column | A |
| Data columns | B and D |
| Excluded column | C (black fill throughout T01) |
| Candidate green section markers | A12, A32, A35 |
| Candidate row-label ranges | A13:A31, A33:A34, A36:A42 |
| Gray extraction cells | B/D across those row ranges; 56 numeric cells, no blank gray cells |
| Cells outside candidate bounds | E10:E11 and E13:E42 include percentage-change header/data; excluded from T01 under current candidate bounds and gray-only extraction convention |

The T01 rectangle and color/role inventory are evidence-supported candidates from the structural review, not owner-approved production bounds.

## 4. Header reconstruction

The detailed report records these source labels:

| Coordinate | Literal text | Candidate level / role |
|---|---|---|
| A10:A11 | A10 = `شرح`, merged vertically through A11 | Row-label header |
| B10 | `دوره منتهي به ۱۴۰۳/۰۶/۳۱` | Period/date header for B |
| B11 | `حسابرسی نشده` | Audit-status qualifier for B |
| D10 | `تجدید ارائه شده ۱۴۰۲/۱۲/۲۹` | Restated comparative-period header for D |
| D11 | `حسابرسی شده` | Audit-status qualifier for D |
| C10:C11 | Black-filled, excluded | Not an extractable data slot |

Candidate ordered paths:

- B: [`دوره منتهي به ۱۴۰۳/۰۶/۳۱`, `حسابرسی نشده`]
- D: [`تجدید ارائه شده ۱۴۰۲/۱۲/۲۹`, `حسابرسی شده`]

The path preserves period/date wording and audit status as separate levels. B and D must not be collapsed into one generic “current/prior” label. The black C column is excluded; it must not be interpreted as a third data column merely because it contains values in the historical workbook.

The percentage-change information in column E is outside the candidate T01 rectangle and its values are uncolored. It is not a canonical financial fact under the current gray-only extraction rule. It must not be silently appended to T01.

## 5. Row-axis hierarchy and candidate semantic examples

The report records three green markers:

- A12: `عملیات در حال تداوم:`
- A32: `عملیات متوقف شده:`
- A35: `سود (زیان)پایه هر سهم (ريال)`

Candidate row paths include:

| Row | Source label | Candidate row-axis path | Candidate meaning |
|---|---|---|---|
| A22 | `جمع درآمدهاي عملياتي` | [عملیات در حال تداوم, جمع درآمدهای عملیاتی] | Total operating income (flow) |
| A31 | `سود (زيان) خالص عملیات در حال تداوم` | [عملیات در حال تداوم, سود خالص عملیات در حال تداوم] | Net profit from continuing operations (flow) |
| A33 | `سود(زیان) خالص عملیات متوقف شده` | [عملیات متوقف شده, سود(زیان) خالص عملیات متوقف شده] | Net profit/loss from discontinued operations (flow) |
| A34 | `سود(زیان) خالص` | [total net profit/loss] | Total net profit/loss (flow); reconciliation row, not a second discontinued-operations metric |
| A41 | `سود (زیان) خالص هر سهم– ریال` | [سود (زیان) پایه هر سهم, سود (زیان) خالص هر سهم] | Per-share measure; exact metric definition requires metric-dictionary confirmation |

These are source-label paths and candidate concepts, not approved FinancialMetric codes. A33 is the discontinued-operations result; A34 is the total net-profit/loss row. A34 must not be mislabeled as discontinued operations or mapped as a second copy of A33. The relationship between A31 (continuing operations), A33 (discontinued operations), and A34 (total) requires an explicit accounting-semantic reconciliation before canonical mapping.

### 5.1 Example intersections

The historical detailed report records:

| Coordinate | Stored value | Candidate row | Candidate column |
|---|---:|---|---|
| B31 | -25,195,703 | Continuing-operations net profit | Current period, unaudited |
| D31 | -9,124,895 | Continuing-operations net profit | Restated comparative period, audited |
| B33 | 0 | Discontinued-operations net profit | Current period, unaudited |
| D33 | 0 | Discontinued-operations net profit | Restated comparative period, audited |
| B34 | -25,195,703 | Total net profit/loss | Current period, unaudited |
| D34 | -9,124,895 | Total net profit/loss | Restated comparative period, audited |
| B41 | -161 | Basic EPS / net profit per share | Current period, unaudited |
| D41 | -58 | Basic EPS / net profit per share | Restated comparative period, audited |

These literal values are not revalidated against the corrected workbook and are not approved for persistence.

## 6. Temporal and unit interpretation: deliberate fail-closed outcome

### 6.1 Flow versus period basis

Rows such as total operating income and net profit are duration/flow candidates, not INSTANT balances. However, the recorded T01 header provides period-ending dates but does not explicitly provide the start date or establish whether each amount is YTD or STANDALONE.

Accordingly:
- candidate temporal kind for A22/A31/A34 is DURATION;
- `duration_basis` remains UNRESOLVED;
- the exact Jalali interval remains UNRESOLVED;
- neither YTD nor STANDALONE may be inferred from the report's publication cadence, the phrase “period ending”, or a comparative year-end date;
- no standalone quarter may be manufactured from these source columns at ingestion time.

This is consistent with DB-DES-011: duration basis belongs to each FinancialFact; it is not a property of FinancialPeriod.

### 6.2 Unit and scale

The cell A9 immediately above T01 is recorded as:

`کلیه مبالغ درج شده به میلیون`

This is evidence for a “millions” scale note for amounts in the statement, but the note does not explicitly name the currency in the recorded text. Therefore:
- scale candidate: MILLION;
- currency: UNRESOLVED from this evidence alone;
- canonical monetary unit and conversion remain blocked pending explicit source/approved report-family evidence.

A41 explicitly contains `ریال` in its row label. This per-share unit must not inherit the general “millions” scale blindly. The exact EPS metric/unit rule must be explicitly approved. Do not multiply or divide EPS values by one million.

### 6.3 Audit and restatement qualifiers

B11 and D11 are source audit-status qualifiers. D10 also explicitly says “restated”. They must remain attached to source/report-version interpretation and provenance. They are not automatically financial dimensions, and the Header wording alone does not create or identify a ReportVersion. Version identity, publication date, audit status, restatement relationships, and ranking must be resolved by the ReportVersion contract.

## 7. Mapping proof result

| Component | Candidate result | Status |
|---|---|---|
| T01 geometry | A10:D42 | Provisional |
| B Header path | Period ending 1403/06/31 + unaudited | Historical evidence; confirm corrected XLSX |
| D Header path | Restated 1402/12/29 + audited | Historical evidence; confirm corrected XLSX |
| C slot | Black/excluded | Historical evidence; confirm corrected XLSX |
| E percentage-change column | Outside candidate bounds; uncolored values | Excluded under current convention |
| A31 row meaning | Continuing-operations net profit | Candidate |
| A31 temporal kind | DURATION | Strong semantic candidate |
| A31 duration basis / exact interval | Unknown | BLOCKED |
| A31 currency | Unknown | BLOCKED |
| General amount scale | Million | Candidate from A9 |
| A41 per-share unit | Rial stated in row label | Candidate; metric/unit approval required |
| Canonical metric codes | Not assigned | BLOCKED |

**Result: PARTIAL PROOF.** The example demonstrates why Header paths, row-axis paths, temporal basis, audit qualifiers, and unit/scale must be resolved separately. It does not establish canonical facts and does not close DB-ING-006 / Task 033.

## 8. Required gates before approval

1. Confirm the corrected workbook SHA-256 and re-read A8:A12, B10:B11, C10:C11, D10:D11, A22, A31, A34, A41, B31/D31, B41/D41, and A9 directly from that exact workbook.
2. Owner-approve T01 bounds and confirm the A12/A32/A35 row partitions.
3. Establish the actual Jalali period interval and whether B/D values are YTD or standalone from explicit source evidence.
4. Establish currency for monetary values and approve the scope of the million-scale note.
5. Approve the EPS metric definition and per-share unit handling independently of the general monetary scale.
6. Resolve continuing/discontinued/total net-profit relationships to avoid duplicate or inconsistent canonical facts.
7. Resolve B/D ReportVersion provenance and audit/restatement ranking independently of the Header text.
8. Validate the same Header and row-axis structure against a genuinely independent later-period Parsian workbook.

No ORM, migration, runtime code, database data, or tests were changed. No ingestion is authorized.



---

### Absorbed: DB_ING_005_PARSIAN_CURRENT_WORKBOOK_CELL_EXTRACTION.md

# DB-ING-005 ? Parsian Current Workbook Cell Extraction

Status: **EXTRACTION COMPLETE ? CANDIDATE ONLY / NOT APPROVED**

- Workbook SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`; size: 34,450 bytes.
- Worksheet: `Recovered_Sheet1` (ordinal 1), used range `A1:L411`, merged ranges: 101.
- Independently extracted: 17 tables, 15 partitions, 459 owned cells, 60 contiguous spans.
- All 89 gray-positive owned cells with empty values are listed in JSON; all owned cells match the audit gray category.
- The 60 ranges match the companion DB-ING-004 structural mapping table. The implementation gap report does not contain that table.
- Header paths preserve ordered literal evidence; semantic interpretation and partition inheritance remain unresolved where the workbook does not prove them.
- No final TemplateVersion or approval was produced. Tasks 016 and 033 remain PARTIAL.

The XLSX was opened using openpyxl and was never saved or modified. Full cell-level evidence, including formula, value, type, fill, merged-cell relationships, 459 ownership records and span comparison is in the companion JSON.

| ID | Title cell ? actual text | Header candidate | Per-column ordered text evidence |
|---|---|---|---|
| T01 | A8 ? صورت سود و زیان | A10:D11 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده ۱۴۰۲/۰۶/۳۱ > حسابرسی شده; D: تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T02 | A58 ? صورت سود و زیان جامع | A60:D61 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده ۱۴۰۲/۰۶/۳۱ > حسابرسی شده; D: تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T03 | A77 ? صورت وضعیت مالی | A79:C80 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده ۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T04 | A128 ? صورت تغییرات در حقوق مالکانه | A130:L130 | A: شرح; B: سرمایه; C: افزایش سرمایه در جریان; D: صرف سهام; E: صرف سهام خزانه; F: اندوخته قانونی; G: سایر اندوخته‌ها; H: مازاد تجدید ارزیابی دارایی‌ها; I: تفاوت تسعیر ارز عملیات خارجی; J: سود انباشته; K: سهام خزانه; L: جمع کل |
| T05 | A174 ? صورت جریان های نقدی | A176:D177 | A: شرح > شرح; B: دوره منتهي به ۱۴۰۳/۰۶/۳۱ > حسابرسی نشده; C: تجدید ارائه شده۱۴۰۲/۰۶/۳۱ > حسابرسی شده; D: تجدید ارائه شده۱۴۰۲/۱۲/۲۹ > حسابرسی شده |
| T06 | A236 ? مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول: | A238:I239 | A: شرح > شرح; B: در تاریخ ۱۴۰۲/۱۲/۲۹ > جاری; C: در تاریخ ۱۴۰۳/۰۶/۳۱ > جاری; D: در تاریخ ۱۴۰۲/۱۲/۲۹ > سررسید گذشته; E: در تاریخ ۱۴۰۳/۰۶/۳۱ > سررسید گذشته; F: در تاریخ ۱۴۰۲/۱۲/۲۹ > معوق; G: در تاریخ ۱۴۰۳/۰۶/۳۱ > معوق; H: در تاریخ ۱۴۰۲/۱۲/۲۹ > مشکوک الوصول; I: در تاریخ ۱۴۰۳/۰۶/۳۱ > مشکوک الوصول |
| T07 | A264 ? مانده سپرده های دریافتی از مشتریان : | A266:C267 | A: شرح > شرح; B: مانده سپرده ها > در تاریخ ۱۴۰۲/۱۲/۲۹; C: مانده سپرده ها > در تاریخ ۱۴۰۳/۰۶/۳۱ |
| T08 | A277 ? اقلام زیر خط: | A279:B279 | A: شرح; B: ۱۴۰۳/۰۶/۳۱ |
| T09 | A300 ? اطلاعات حق الوکاله و کفایت سرمایه | A302:C302 | A: شرح; B: سال مالی منتهی به۱۴۰۲/۱۲/۲۹; C: دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱ |
| T10 | A311 ? درآمد حاصل از تسهيلات اعطايي و سپرده گذاري | A313:D313 | A: شرح; B: سال مالی منتهی به ۱۴۰۲/۱۲/۲۹; C: متوسط نرخ سود سال مالی منتهی به ۱۴۰۲/۱۲/۲۹ (درصد); D: دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱ |
| T11 | A334 ? خالص سود (زیان) سرمایه گذاری‌ ها | A336:C336 | A: شرح; B: سال مالی منتهی به۱۴۰۲/۱۲/۲۹; C: دوره ۶ ماهه منتهی به ۱۴۰۳/۰۶/۳۱ |
| T12 | A351 ? وضعیت شرکتهای سرمایه پذیر: | A353:I354 | A: نام شرکت > نام شرکت; B: نام شرکت > نام شرکت; C: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > درصد مالکيت; D: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > بهاي تمام شده; E: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > سال مالي شرکت سرمايه پذير; F: سال مالي منتهي به ۱۴۰۲/۱۲/۲۹ > درآمد سرمايه گذاري; G: دوره ۶ ماهه منتهي به ۱۴۰۳/۰۶/۳۱ > درصد مالکيت; H: دوره ۶ ماهه منتهي به ۱۴۰۳/۰۶/۳۱ > بهاي تمام شده; I: دوره ۶ ماهه منتهي به ۱۴۰۳/۰۶/۳۱ > درآمد سرمايه گذاري |
| T13 | A359 ? ساير درآمدها و هزینه های عملياتي: | A361:C361 | A: شرح; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T14 | A374 ? خالص ساير درآمدها و هزینه ها: | A376:C376 | A: خالص ساير درآمدها و هزينه ها; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T15 | A384 ? هزینه های اداری و عمومی: | A386:C386 | A: هزينه هاي اداري و عمومي; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T16 | A393 ? هزینه مالی: | A395:C395 | A: هزينه‌هاي مالي; B: ۱۴۰۲/۱۲/۲۹; C: ۱۴۰۳/۰۶/۳۱ |
| T17 | A403 ? برنامه شرکت در خصوص تقسیم سود | A404:E404 | A: مبلغ سود (زيان) انباشته پايان سال مالي گذشته; B: سود سهام پيشنهادي هيئت مديره در سال مالي گذشته; C: مبلغ سود (زيان) خالص سال مالي گذشته; D: سود سهام مصوب مجمع سال مالي گذشته; E: پيشنهاد هيئت مديره درخصوص درصد تقسيم سود سال مالي جاري |

## ??????????

| ID | Parent | Marker cell ? actual text | Bounds | Header |
|---|---|---|---|---|
| T01-P01 | T01 | A12 ? عملیات در حال تداوم:  | A12:D31 | UNRESOLVED inheritance |
| T01-P02 | T01 | A32 ? عملیات متوقف شده:  | A32:D34 | UNRESOLVED inheritance |
| T01-P03 | T01 | A35 ? سود (زیان)پایه هر سهم (ريال)  | A35:D42 | UNRESOLVED inheritance |
| T02-P01 | T02 | A63 ? سایر اقلام سود و زیان جامع:  | A63:D68 | UNRESOLVED inheritance |
| T03-P01 | T03 | A81 ? دارایی ها  | A81:C94 | UNRESOLVED inheritance |
| T03-P02 | T03 | A96 ? حقوق مالکانه  | A96:C107 | UNRESOLVED inheritance |
| T03-P03 | T03 | A108 ? بدهی‌ها  | A108:C119 | UNRESOLVED inheritance |
| T04-P01 | T04 | A152 ? تغییرات حقوق مالکانه در سال ۱۴۰۳/۰۶/۳۱  | A152:L165 | UNRESOLVED inheritance |
| T05-P01 | T05 | A178 ? جریان­های نقدی حاصل از فعاليت‌هاي عملياتي:  | A178:D181 | UNRESOLVED inheritance |
| T05-P02 | T05 | A182 ? فعاليت‌هاي سرمایه‌گذاری  | A182:D190 | UNRESOLVED inheritance |
| T05-P03 | T05 | A191 ? فعاليت‌هاي تأمين مالي  | A191:D213 | UNRESOLVED inheritance |
| T07-P01 | T07 | A268 ? سپرده های ریالی:  | A268:C275 | UNRESOLVED inheritance |
| T10-P01 | T10 | A314 ? درآمد تسهیلات اعطایی:  | A314:D332 | UNRESOLVED inheritance |
| T13-P01 | T13 | A362 ? ساير درآمدهاي عملياتي:  | A362:C365 | UNRESOLVED inheritance |
| T13-P02 | T13 | A366 ? ساير هزينه هاي عملياتي:  | A366:C367 | UNRESOLVED inheritance |

## ????? ??????

- ???? ???? ?????? ?? ?????????? header: 0? ???? ??????? ?????????: 19? ??? header ??????: 15.
- ?????? ? ???? ?????? ?? JSON ??? ???????.

JSON: `database/reports/parsian_current_workbook_cell_extraction.json`.

