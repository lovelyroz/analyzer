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



## Absorbed source reports — Parsian template and table-region evidence

The complete workbook-specific extraction, structural detection and candidate mapping documents below are consolidated verbatim. They describe the inspected Parsian workbook version and do not establish acceptance of a separate reporting period or semantic approval. Candidate mapping remains distinct from approved production Metric/Dimension bindings.


---

### Absorbed: DB_ING_006_PARSIAN_BANK_PERIODIC_TEMPLATE_DEFINITION.md

# DB-ING-006 — Parsian BANK Periodic Template Definition

Status: **STRUCTURAL DEFINITION BUILT / CANDIDATE ONLY / NOT REGISTERED OR APPROVED**

## 1. Source identity

- Workbook: `excel/parsian_periodic.xlsx`
- SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`
- Size: 34450 bytes
- Worksheet: `Recovered_Sheet1`, ordinal 1
- Used range: `A1:L411`
- Read-only source extraction: DB-ING-005 and `parsian_current_workbook_cell_extraction.json`

## 2. Candidate definition artifact

The machine-readable candidate is:

`database/reports/parsian_bank_periodic_template_definition_candidate.json`

It contains the current `TemplateVersion`-compatible structural definition, with provisional identity `BANK_PERIODIC_SHARED` / `CANDIDATE_2026_12_07`. The identity is explicitly provisional; no persistent Catalog root or version was created.

- 17 TABLE nodes
- 15 SUBTABLE nodes
- 94 non-empty header text anchors, preserving literal source values and coordinates
- 60 exact extraction spans, each carrying its owner, source column, inclusive row interval and `BLANK_GRAY_AS_ZERO` policy
- 101 observed merged ranges retained as sidecar evidence, not yet enforced by the current matcher

## 3. Table-level structural inventory

| Node | Title cell | Bounds | Header text cells | Table spans | Children | Child spans |
|---|---|---|---:|---:|---:|---:|
| T01 | A8 | A10:D42 | 7 | 0 | 3 | 6 |
| T02 | A58 | A60:D68 | 7 | 2 | 1 | 2 |
| T03 | A77 | A79:C119 | 5 | 0 | 3 | 6 |
| T04 | A128 | A130:L165 | 12 | 0 | 1 | 11 |
| T05 | A174 | A176:D213 | 7 | 0 | 3 | 6 |
| T06 | A236 | A238:I253 | 13 | 8 | 0 | 0 |
| T07 | A264 | A266:C275 | 4 | 0 | 1 | 1 |
| T08 | A277 | A279:B283 | 2 | 1 | 0 | 0 |
| T09 | A300 | A302:C308 | 3 | 1 | 0 | 0 |
| T10 | A311 | A313:D332 | 4 | 0 | 1 | 1 |
| T11 | A334 | A336:C339 | 3 | 1 | 0 | 0 |
| T12 | A351 | A353:I358 | 10 | 3 | 0 | 0 |
| T13 | A359 | A361:C367 | 3 | 0 | 2 | 3 |
| T14 | A374 | A376:C378 | 3 | 1 | 0 | 0 |
| T15 | A384 | A386:C387 | 3 | 1 | 0 | 0 |
| T16 | A393 | A395:C398 | 3 | 1 | 0 | 0 |
| T17 | A403 | A404:E405 | 5 | 5 | 0 | 0 |

## 4. Partition header binding

All 15 child nodes use `header_inheritance=PARENT`. The evidence check found zero independent blue header cells inside every partition's bounds. The parent table header is therefore the only header definition evidenced inside the current workbook. This resolves the structural binding; it does not assign semantic meanings to columns.

## 5. Extraction-span persistence requirements

The 60 spans are included as explicit proposed `TemplateExtractionSpan` inputs in the candidate JSON. The repository now exposes `add_extraction_spans_for_version()`, which accepts the exact candidate records after a DRAFT has created its node IDs. It requires the version to remain DRAFT, checks the expected batch count, node codes, canonical A1 ranges, value-state policy, per-node order/range uniqueness, BODY/slot containment, same-worksheet overlap, and exact coverage of all BODY-owned cells (excluding explicit EXCLUSION cells) before inserting the batch. It does not commit; the caller owns the transaction. The exact 60 spans must not be replaced by broad rectangular ranges.

The method is covered by a regression that builds the candidate definition, creates an isolated BANK/PERIODIC_FINANCIAL DRAFT in the test database, registers all 60 spans, and compares every persisted tuple against the candidate source. It verifies the version remains DRAFT with no approval reference. The owner reported **60 passed** on 2026-12-09 (§9.152). This is test-fixture persistence only; no operational Catalog DRAFT has been created.

## 6. Known limits and open gates

1. **Semantic mappings:** the 94 literal header anchors and per-column literal paths are not canonical metric assignments. Keep slots `UNCLASSIFIED` until meaning, period, audit/restatement state and unit are evidenced.
2. **Merged geometry:** the candidate now carries exact table-level SHA-256 fingerprints for all 17 table bounds. The matcher compares these optional fingerprints against the Reader's observed merged ranges; the existing nullable `TemplateLayoutNode.structural_fingerprint` field stores each table's fingerprint, so no schema migration is needed. Of the 101 worksheet merged ranges, 18 are inside table bounds and are fingerprinted; 83 are outside table bounds and remain evidence only, not part of table-level matching. The targeted owner-run suite passed 59 tests on 2026-12-09 (§9.150).
3. **Path de-duplication:** the source JSON contains eight repeated merged-anchor records in column paths. De-duplicate identical `(coordinate, text, row)` records before semantic mapping; do not alter the source workbook.
4. **Approval:** candidate is not owner-approved. Do not register as an approved version or create an approval.
5. **Workbook acceptance:** a separate later-period workbook must pass the adapter and canonical writer before production acceptance.

The 89 blank gray-positive owned cells remain governed by the settled rule **gray blank = zero**. They are not extraction ownership gaps.

## 7. Status

- Structural definition in current matcher shape: BUILT as a non-persistent candidate.
- Catalog shared BANK scope: mapped; no database write performed.
- Exact ownership: 459 cells / 60 spans reconciled.
- Header binding: all 15 children PARENT.
- Semantic mapping: OPEN.
- Merged-range matching: implemented as optional exact table-level fingerprint comparison; owner-run regression verification passed in the targeted suite (59 passed, §9.150). The candidate is still not approved.
- Exact extraction-span batch registration: implemented for DRAFT-only Catalog versions; owner-run regression verification passed (60 passed, §9.152). No operational DRAFT has been created.
- Owner approval: OPEN.
- Adapter and canonical-writer validation against a later-period workbook: OPEN.
- Tasks 016 and 033: **PARTIAL**.

Regression tests for exact merged-range matching, changed geometry, boundary-crossing ranges, and repository persistence round-trip passed in the user's targeted run (59 passed). The regression for exact 60-span DRAFT batch registration passed in the user's targeted run (60 passed, §9.152). No script, application, operational database, migration, or ingestion was run.


## 8. Structural table-title crosswalk to BANK periodic dictionary

The 17 source table titles were cross-referenced against `database/dictionaries/header_dictionary.json` version 1.1 (`industry=banking`, `report_type=periodic`). All 17 map to the 17 standard headers. Sixteen match a registered raw alias exactly; T12 (`وضعیت شرکتهای سرمایه پذیر:`) maps after trimming its terminal colon to the registered alias `وضعیت شرکتهای سرمایه پذیر`. The source title is preserved unchanged in the matcher definition; normalization is only used in this sidecar crosswalk.

The complete crosswalk is embedded in `parsian_bank_periodic_template_definition_candidate.json` under `standard_header_mapping`. This is a table-title-to-standard-header mapping only. It does **not** map row labels or numeric columns to canonical metrics, and it does not authorize adding or changing the dictionary.

## 9. Integrated completion-batch revalidation — 2026-12-10

The current implementation and owner evidence were rechecked for the requested DB-ING-006 / DB-ING-003 completion batch:

- The candidate still contains 17 TABLE nodes, 15 SUBTABLE nodes, 94 header anchors, 60 exact extraction spans and 17 table-level merged-range fingerprints. Exact span registration is DRAFT-only and the owner reported 60 passing tests (§9.152); exact merged-range matching has owner-reported 59 passing tests (§9.150). Candidate status remains `CANDIDATE_ONLY_NOT_APPROVED`.
- The complete structural span set and matcher regression are no longer open criteria. The formal Task 033 register is 6/8 (75%); remaining criteria are approved semantic mapping and independent later-period workbook acceptance through the real Adapter/Writer.
- The 459-cell semantic matrix remains a proposal, not an executable catalog. DB-ING-011 resolves some measure/row/temporal properties, and §9.153 gives a seven-cell T07 example, but canonical Metric/Dimension identities, a versioned `SemanticMappingRule` persistence/approval layer and complete approved mapping are absent. The DB-ING-010 candidate matrix remains locked; no replacement matrix or approval was fabricated.
- The Excel Reader→Matcher→Candidate→Admission and persistent shared-BANK Catalog/Writer path exist with synthetic integration coverage. They do not establish approval or real source acceptance. The current Parsian workbook is the same candidate source, not an independent later-period acceptance workbook.
- Repository search found no canonical financial CSV row/period/provenance contract or financial CSV adapter. The only current ingestion CSV adapter is for market OHLC. No source financial CSV schema or owner-approved normalized contract was available, so no CSV semantics were inferred.
- No operational Catalog DRAFT, approval, migration, ingestion or database operation was performed. No existing bank pattern, colors or coordinates were changed.

Task 033 remains **PARTIAL (6/8)** and Task 016 remains **PARTIAL (4/7)**. Closure requires (1) owner-approved semantic Metric/Dimension identities and a versioned mapping/approval contract, (2) an approved shared-BANK template tied to its confirmed workbook fingerprint, (3) an explicitly defined financial CSV contract if CSV is required for canonical financial reports, and (4) an independent later-period BANK workbook accepted through the real Adapter and Writer. The exact accepting evidence is: approval/catalog identity and hash; complete, uniquely resolving semantic/temporal/unit mappings with no unresolved cells; the owner's test results; and a persisted readback from the independent workbook with report version, period, facts and provenance. Until those artifacts exist, neither Task is ready for DONE.



---

### Absorbed: DB_ING_006_VISUAL_TABLE_REGION_DETECTION.md

> **Historical reference/status as of 2026-11-21:** Any PDF extraction implementation, test command, corpus, or pre-retirement status described here is superseded. Excel/CSV are the supported file inputs, and CODAL PDF extraction is retired. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-ING-006 â€” Conservative Visual Table-Region Detection

**Date:** 2026-11-15  
**Task:** 033  
**Status:** PARTIAL â€” implementation and owner-run automated tests passed; representative-workbook review remains pending.  
**Related:** DB-ING-004 / Task 031; DB-ING-005 / Task 032; DB-DES-007; DB-AUD-007; DB-AUD-008.

## 1. Scope and boundary

This increment adds a separate visual table-region candidate detector over the transient `WorkbookObservation` produced by the Excel source reader.

The detector is structural only. It does not:
- assign Metric, FinancialPeriod, Unit, currency, dimension, stock/flow, YTD, subtotal, total, forecast, or other financial meaning;
- classify a row as header/detail/total;
- normalize or parse source text;
- persist observations or alter ORM/schema/migrations;
- convert a candidate into a resolved table.

Declared Excel structured tables remain the only `RESOLVED` table structures. Visual regions are emitted as `CANDIDATE` or `AMBIGUOUS`.

## 2. Implementation

Files added/updated:
- `src/ingestion/excel/table_detector.py` â€” `detect_visual_table_candidates(observation)`.
- `src/ingestion/excel/__init__.py` â€” exports the detector.
- `src/tests/test_excel_table_detector.py` â€” owner-run tests.
- This report.

The function is pure with respect to its input: it returns a new immutable `WorkbookObservation`; source cells and the input observation are not mutated.

## 3. Conservative detection rules â€” version 1

1. Only populated literal-text cells participate in visual occupancy. Blank observations, including merged placeholders, are not treated as populated values.
2. A visual candidate must contain at least two occupied rows, at least two occupied columns, and at least three populated text cells. Single-row captions, notes, and labels are not promoted to tables.
3. A fully empty row or column is a segmentation signal. Occupied row/column bands are grouped deterministically; separate bands can produce multiple candidates in one worksheet.
4. A single blank row or column is a weak separator, not proof that two independent tables exist. Candidates adjacent to such a separator receive `AMBIGUOUS` status and `EXCEL_TABLE_SINGLE_BLANK_SEPARATOR`.
5. A merged range that crosses a proposed candidate boundary causes `AMBIGUOUS` status and `EXCEL_TABLE_BOUNDARY_CROSSED_BY_MERGE`.
6. A nearby merged heading (up to two rows above a candidate, overlapping its columns) may be retained in `title_fragments` as source evidence. It does not expand the table bounds and is not asserted to be a caption.
7. Candidate bounds are the occupied text-cell extents. Row/column references preserve occupied indexes; no missing cell values are synthesized.
8. A visual candidate overlapping an already declared structured table is suppressed to avoid duplicate or conflicting structures.
9. Stable ordering follows worksheet order, then row/column position. Detection method/version are `conservative_blank_band_v1` / `1`.

## 4. Candidate status interpretation

| Status | Meaning | Downstream rule |
|---|---|---|
| `CANDIDATE` | Structural evidence meets the conservative minimum and no known boundary ambiguity was detected | Still requires later table/header interpretation; never treated as semantically resolved |
| `AMBIGUOUS` | A weak one-cell-wide separator or a merged range makes the proposed boundary uncertain | Must not be silently promoted; requires stronger evidence or review |
| `RESOLVED` | Reserved for explicit structured Excel tables currently observed by the reader | No visual detector output is marked resolved |

The detector intentionally does not emit `UNSUPPORTED` in this increment; unsupported workbook constructs remain the reader/contract layer's responsibility.

## 5. Owner-run tests authored

`src/tests/test_excel_table_detector.py` covers:
- two vertically separated candidate regions;
- side-by-side regions separated by an empty column;
- nearby merged caption evidence without expanding bounds;
- a merged range crossing a proposed boundary;
- rejection of single-row captions/notes as table candidates;
- repeatability and input immutability;
- a stronger separator consisting of two blank rows.

Owner-run validation result: `33 passed in 1.47s` for the combined DTO, reader, and detector suite. The assistant did not run tests. Owner command:

```powershell
pytest src/tests/test_excel_observation_dto.py src/tests/test_excel_source_reader.py src/tests/test_excel_table_detector.py -q
```

## 6. Known limitations and validation required

- Blank-band segmentation is a deliberately narrow first-pass heuristic. A genuinely blank row/column inside one logical table may split it; a one-cell gap is therefore marked ambiguous, but multiple blank rows/columns are treated as stronger separators. Real workbooks must validate whether this is sufficiently conservative.
- Tables with fewer than two occupied rows or columns, or fewer than three populated text cells, are not emitted as candidates. This avoids promoting captions/notes but can miss very small legitimate tables.
- Sparse regions whose internal empty rows/columns resemble separators can be fragmented; the current detector does not attempt to infer continuity from formatting, borders, styles, formulas, or numeric patterns.
- Merged title evidence is captured only for nearby merged headings overlapping the candidate columns. Unmerged captions and more distant contextual notes are not attached in V1.
- No real XLSX workbook was inspected by the assistant. The owner must validate the candidate bounds/statuses against the source workbooks and Markdown audits before treating the heuristic as accepted for production ingestion.

## 7. Acceptance status

Implementation and test definitions are present. Task 033 remains PARTIAL until:
1. **DONE:** the owner-run combined test command passed (`33 passed in 1.47s`);
2. the owner checks the output against representative real source workbooks, including multiple tables, captions, merged headers, sparse layouts, and blank gaps;
3. any false split, missed table, or wrongly certain boundary is corrected or explicitly documented as a V1 limitation.

Tests were run by the owner only; the assistant did not run tests. No ORM, schema, migration, database data, or dependency was changed.


## 8. Markdown-evidence review and owner-run source validation utility

A focused review was performed against the existing Markdown evidence only:
- `reports/DB-AUD-002_REAL_EXCEL_TEMPORAL_AUDIT.md` (cheshme, fzar, fzar2, samanBank);
- `reports/parsian_periodic_report_1.md` (Parsian periodic workbook).

No XLSX file was opened by the assistant. The review supports the reader's need to preserve one worksheet as a collection of independent local regions, but it also exposes a material limitation in the current detector's blank-band-only segmentation.

### 8.1 Findings from documented table ranges

- The five reports describe many independent tables in each single worksheet, with merged headers and different local column layouts. This supports retaining worksheet coordinates and merged-range evidence and keeping table detection separate from financial interpretation.
- In the Parsian report, several independent table ranges are directly adjacent by row: customer deposits `A263:F276` and off-balance items `A277:F283`; employee/branch status `A295:D299` and agency-fee/capital-adequacy `A300:D308`; strategy/facility income `A309:F333` and investment profit/loss `A334:D341`; investee disclosure `A345:J358` and other operating income/expenses `A359:C372`; profit-distribution plan `A403:E405` and other significant plans `A406:B407`.
- The current detector joins all contiguous occupied rows into one row band. Therefore, where adjacent independent tables have no fully empty row between them, the current algorithm cannot separate them using its present row segmentation. This is a known likely false-merge mode, not a verified detector output on the XLSX.
- The Fzar report documents several independent blocks separated by only one blank row (for example production/sales `A10:Z31`, purchases `A33:T41`, energy `A43:X48`, and currency resources `A50:W57`). The detector should conservatively mark the resulting boundaries ambiguous, as designed; actual candidate bounds/statuses still need owner-run confirmation.
- The Parsian report also documents boundaries with a single blank row, as well as boundaries with larger blank gaps. This provides useful positive and ambiguous-boundary cases for the source validation run.
- Adjacent merged title rows, unmerged titles, and sparse side-by-side layouts may require additional structural evidence. The current report evidence is not sufficient to determine the exact candidate output or safely design a generalized split rule.

### 8.2 Next validation step

Added `src/scripts/excel_table_detector_review.py`, a read-only owner-run utility. It invokes the production reader and detector for each supplied workbook and prints a compact Markdown inventory of candidate bounds, status, title evidence, diagnostics, source fingerprint, and reader result. It does not alter workbooks or persist observations.

Owner command from the repository root:

```powershell
python src/scripts/excel_table_detector_review.py excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
```

Paste the complete Markdown output into `reply.md`. If the real source files are stored under different paths, pass their actual paths instead. A reader rejection or missing file must be retained in the output rather than silently omitted.

### 8.3 Acceptance status

The Markdown review is complete, but it is not a substitute for running the detector on source workbook bytes. Task 033 remains PARTIAL. The next implementation decision must be based on the owner-run candidate output, with particular attention to:
1. adjacent independent tables that the current row-band algorithm may merge;
2. one-blank-row boundaries that should remain explicitly ambiguous;
3. merged and unmerged titles and multi-level headers;
4. side-by-side tables and sparse regions;
5. accidental splitting of a single logical table.

No tests or XLSX inspection were performed by the assistant. No ORM, schema, migration, database data, or dependency was changed.


### 8.4 Reader contract violations observed during owner validation attempt

The owner reported that the initial utility output was dominated by repeated `EXCEL_TEXT_ONLY_NON_TEXT_CELL` diagnostics. This means the Reader rejected the workbooks before the original utility could print detector candidates. It does **not** indicate a table-detector failure; it indicates that the actual cell storage types in at least some source workbooks differ from the confirmed V1 text-only contract.

The review utility was updated to keep the evidence useful without weakening ingestion rules:
- summarize the total number of contract-violating cells, counts by worksheet, and counts by cell kind / Excel data type;
- print only a bounded sample of offending coordinates (default 12 per workbook), including data type, number format, and a shortened observed value;
- run the detector over literal-text observations in the rejected workbook as a clearly labelled **DIAGNOSTIC PREVIEW ONLY**;
- continue to mark the Reader result as REJECTED. This preview must never be interpreted as admission or permission to ingest a contract-invalid workbook.

Updated utility: `src/scripts/excel_table_detector_review.py`.

Owner command (same workbook paths; compact output):

```powershell
python src/scripts/excel_table_detector_review.py excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
```

If more examples are needed, increase the sample limit with `--sample-limit 30`. Paste the compact output into `reply.md`.

**Important decision gate:** do not relax the text-only contract and do not coerce numbers/dates into strings. First inspect the reported coordinates and determine whether these are genuinely numeric/date/formula cells or whether the source-generation/export process has changed. If they are genuine non-text populated cells, the owner must explicitly revise the input contract before any Reader behavior is changed. Task 033 remains PARTIAL, and Reader contract alignment is now a separate issue to resolve before production acceptance.


### 8.5 Owner-run validation results â€” 2026-11-15

The owner reran the review utility against all five representative workbooks and supplied the complete output in repository `reply.md`.

**Reader contract outcome:** all five workbooks were rejected. Every reported violation is `UNEXPECTED_NON_TEXT` with Excel `data_type='n'`; no formula or error-cell violations were reported in this run.

| Workbook | Observed cells | Numeric-type contract violations |
|---|---:|---:|
| `cheshme.xlsx` | 2,153 | 928 |
| `fzar.xlsx` | 953 | 384 |
| `fzar2.xlsx` | 6,063 | 2,036 |
| `samanBank.xlsx` | 2,753 | 914 |
| `parsian_periodic.xlsx` | 2,183 | 920 |
| **Total** | **14,105** | **5,182** |

The samples include ordinary positive, negative, and zero numeric values with number formats such as `[$-3000401]#,##0` and `[$-3000401]0`. This is evidence of literal numeric-typed Excel cells, not evidence that those cells contain formulas. It conflicts with the currently approved *text-typed cell* input contract. The distinction must be resolved explicitly by the owner; the reader must not stringify or otherwise coerce these values under the current contract.

**Diagnostic-preview outcome:** because the reader rejected each workbook, all detector output below is diagnostic-only and is based on the literal-text subset, not the complete worksheet contents.

| Workbook | Preview regions | CANDIDATE | AMBIGUOUS |
|---|---:|---:|---:|
| `cheshme.xlsx` | 9 | 0 | 9 |
| `fzar.xlsx` | 4 | 0 | 4 |
| `fzar2.xlsx` | 33 | 0 | 33 |
| `samanBank.xlsx` | 16 | 2 | 14 |
| `parsian_periodic.xlsx` | 15 | 1 | 14 |
| **Total** | **77** | **3** | **74** |

Most preview regions are ambiguous because of single-blank separators and/or merged ranges crossing proposed boundaries. These counts do not validate the detector against the complete numeric-containing workbooks. In addition, the previously documented adjacent-table false-merge risk remains unresolved: a text-only preview cannot establish whether the detector correctly separates all independent financial tables.

**Decision gate / next action:**

1. The owner must clarify whether the normative source contract means (A) every populated cell must have Excel string type, or (B) populated cells may be literal text *or literal numeric values*, while formulas remain prohibited.
2. If (A), the five current source workbooks are invalid under the approved contract and must be regenerated/exported as text-typed workbooks upstream; Reader behavior remains unchanged.
3. If (B), this is an explicit contract revision. Before changing the Reader, define the exact numeric observation representation, precision/round-trip guarantees, treatment of dates and booleans, and whether preserving the numeric value exposed by openpyxl is sufficient. Do not silently stringify numbers or infer numeric semantics at the reader layer.
4. After the contract is settled and a valid full observation is available, revisit table segmentation against the real workbooks. Do not treat the present diagnostic preview as acceptance evidence.

Task 033 remains PARTIAL. The automated test result remains owner-reported as 33 passed; the real-workbook validation is not complete. The assistant did not inspect XLSX files or run tests.


### 8.6 Owner clarification supersedes the earlier text-only interpretation â€” 2026-11-15

The owner clarified that "text" in the earlier decision meant direct literal cell content (which may be numbers, alphabetic text, and permitted characters), not Excel's string storage type. The original intent was **no formulas**, not "all cells must have Excel data_type='s'". The prior conclusion that the 5,182 numeric-typed cells violated the owner's contract was incorrect and is withdrawn.

The owner-run counts in Section 8.5 remain factual evidence of the five workbook cell types, but they are not contract violations. The 5,182 cells are numeric literals and should be accepted by the Reader. The 77-region diagnostic previews in Section 8.5 are superseded and must not be used for table-detector acceptance because they excluded numeric cells.

Corrective implementation now in progress:
- DTO adds `PRESENT_NUMBER` and `numeric_value` for literal numeric cells.
- Reader accepts native numeric int/float cells without stringification or parsing; formulas remain rejected.
- Visual detector counts both `PRESENT_TEXT` and `PRESENT_NUMBER` for occupancy; merged title fragments remain text-only.
- Boolean/date-typed and Excel error cells remain unsupported pending explicit scope confirmation if encountered.

The owner must rerun the updated review utility on all five source workbooks. The expected outcome is that ordinary numeric cells no longer reject the workbook; any remaining rejection must identify the actual unsupported cell kind (for example formula, Boolean, date-typed, or Excel error). Once the reader accepts a workbook, its full detector outputâ€”not the old text-only previewâ€”can be reviewed against the workbook evidence. Task 033 remains PARTIAL until that full validation and any required detector corrections are complete. The assistant did not inspect XLSX files or run tests.


### 8.7 Owner-run validation after literal numeric support â€” 2026-11-15

The owner reran the combined test suite after the DTO/Reader/Detector correction:

```text
pytest src/tests/test_excel_observation_dto.py src/tests/test_excel_source_reader.py src/tests/test_excel_table_detector.py -q
36 passed in 3.01s
```

The owner then ran `src/scripts/excel_table_detector_review.py` against all five representative workbooks. The Reader accepted every workbook:

| Workbook | Reader | Worksheets | Observed cells | Preview regions |
|---|---:|---:|---:|---:|
| cheshmeh.xlsx | ACCEPTED | 1 | 2,153 | 16 |
| fzar.xlsx | ACCEPTED | 1 | 953 | 5 |
| fzar2.xlsx | ACCEPTED | 1 | 6,063 | 36 |
| samanBank.xlsx | ACCEPTED | 1 | 2,753 | 19 |
| parsian_periodic.xlsx | ACCEPTED | 2 | 2,183 | 18 |

Across 94 preview regions, only 3 were `CANDIDATE`; 91 were `AMBIGUOUS`. Ambiguity is primarily caused by merged ranges crossing proposed bounds and single-blank-row/column separators. The results confirm that the current detector is highly conservative, but not yet operationally useful for identifying independent financial tables.

Most importantly, the Parsian output contains broad merged regions in worksheet 1, including `A294:F341`, `A350:J363`, and `A365:C367` through `A403:E407`. Earlier Markdown evidence identifies independent adjacent tables inside some of these broad areas (for example the employee/branch-status and agency-fee/capital-adequacy tables, and the strategy/facility-income and investment-profit/loss tables). Therefore the present blank-band segmentation cannot reliably separate adjacent tables without a stronger boundary signal. This is an observed mismatch between the candidate output and documented workbook structure; it is not evidence that the XLSX itself was directly inspected by the assistant.

**Disposition:** DTO and Reader validation are complete. DB-ING-006 remains `PARTIAL`. Do not treat `AMBIGUOUS` regions as accepted table bounds or proceed to semantic extraction from them. The next detector increment must investigate structural signals beyond blank bands (for example cell styles/borders, merged-range topology, repeated header geometry, and row/column density transitions), define deterministic evidence thresholds, and add regression fixtures for adjacent tables, merged headings, sparse layouts, and true single-table regions. Any style/border signal must remain structural evidence only; it must not infer financial meaning. The assistant did not run tests or directly inspect XLSX files.


### 8.8 Structural-formatting evidence collection for detector V2 â€” 2026-11-15

The V1 owner-run output confirms that blank-band segmentation alone cannot separate some adjacent independent tables. The next increment is therefore an evidence-collection step, not an unvalidated automatic split rule.

**Observation contract extension:** CellObservation now optionally preserves:
- workbook-local style_id;
- top, bottom, left, and right border style names;
- fill pattern type;
- bold-font flag.

The Reader captures these attributes for observed populated cells and styled blank cells. These fields are structural formatting evidence only. They do not assign header, detail, subtotal, metric, period, unit, or any other financial meaning. Literal cell values remain untouched. The DTO additions are optional and do not change the literal-value acceptance contract.

**New owner-run audit utility:** src/scripts/excel_table_boundary_audit.py. It reports row-level literal occupancy and formatting signatures, plus transitions between consecutive populated/styled rows. It includes column-set similarity, style-ID similarity, matching bottom/top border columns, and border locations. Styled blank cells are included in border/style evidence, but they do not count as occupied literal values. The utility is read-only and does not split regions or promote any boundary to a table boundary.

Run the combined regression suite:

```powershell
pytest src/tests/test_excel_observation_dto.py src/tests/test_excel_source_reader.py src/tests/test_excel_table_detector.py -q
```

Then run the structural audit:

```powershell
python src/scripts/excel_table_boundary_audit.py --limit-per-sheet 100 excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
```

Paste the complete output into reply.md.

**V2 design gate:** do not split tables merely because style_id, font, fill, or border changes. Style IDs are workbook-local and may differ because of number formats or presentation choices. The next detector design must evaluate combinations of independent evidence, establish deterministic thresholds against actual source files, and keep uncertain boundaries AMBIGUOUS. In particular, investigate the documented Parsian adjacent pairs around rows 295/300, 309/334, 358/359, and 405/406. A formatting boundary is a structural signal, not proof by itself that two financial tables are independent.

Task 033 remains PARTIAL. No table segmentation behavior was changed in this increment. The assistant did not run tests or inspect the XLSX workbooks directly.


### 8.9 Owner-run validation and Reader formatting-evidence fix â€” 2026-11-15

The owner ran the combined regression command and reported **37 passed, 1 failed**. The single failure was `test_reader_captures_cell_border_fill_font_and_style_evidence`: the fixture defined only a bottom border, while openpyxl exposes an unset border side as `None`; the Reader incorrectly dereferenced `.style` on that absent side and wrapped the resulting AttributeError as `EXCEL_WORKBOOK_STRUCTURE_UNREADABLE`.

The Reader was corrected to read each border side defensively, returning `None` when that side is absent. This preserves the intended optional formatting-evidence contract and does not change cell-value acceptance, table detection, or financial semantics. The fix is committed in `src/ingestion/excel/reader.py` (commit `7a67f02b77cc5ba9b79c8681257a8cdd5ba9dd01`).

**Required owner action:** rerun the same combined regression command. The structural boundary audit output was not present in this `reply.md` result, so after the tests pass, run the audit command from section 8.8 and place its complete output in `reply.md`. Task 033 remains PARTIAL. The assistant did not run tests or inspect XLSX files directly.



### 8.10 Targeted source-cell audit for documented adjacent-table boundaries â€” 2026-11-15

The owner supplied the complete transcript of `excel_table_boundary_audit.py` in `reply.md`. The transcript confirms that the Reader accepted all five workbooks and that the Parsian workbook has two worksheets. The broad formatting report is not sufficient to decide the documented table boundaries: many consecutive Parsian rows carry the same `medium` border pattern across their occupied columns, and the style profiles repeat extensively. In particular, border presence and workbook-local style IDs do not distinguish the suspected adjacent tables reliably.

To obtain the missing evidence without asking the owner to copy large XLSX regions manually, a narrow read-only utility was added:

`src/scripts/excel_table_targeted_row_audit.py`

It reads the workbook through the existing Excel Reader and prints literal cell coordinates/values plus merged-range topology for selected row windows. It does not classify headers, infer financial semantics, split tables, or modify the source workbook. Its default windows cover the documented Parsian boundaries with nearby context:

- rows 292â€“302 (the adjacent table pair around 295/300);
- rows 306â€“337 (the adjacent table pair around 309/334);
- rows 355â€“362 (the suspected boundary around 358/359);
- rows 402â€“409 (the suspected boundary around 405/406).

**Owner-run command** (from the repository root):

```powershell
python src/scripts/excel_table_targeted_row_audit.py excel/parsian_periodic.xlsx
```

For a complete transcript in PowerShell:

```powershell
Start-Transcript -Path "D:\\Winprojects\\analyzer\\targeted_row_audit.txt" -Force
python src/scripts/excel_table_targeted_row_audit.py excel/parsian_periodic.xlsx
Stop-Transcript
```

Place the resulting `targeted_row_audit.txt` content in `reply.md`. If the first worksheet is not the intended source sheet, the utility supports `--sheet-ordinal 2`; row windows can be overridden with `--ranges "START:END,START:END"`.

**Current disposition:** this is evidence collection only. No V2 split rule or threshold has been adopted. Task 033 remains PARTIAL until the actual cell content/merged topology is reviewed and any detector change is supported by regression tests and owner-run validation. The assistant did not run tests or inspect the XLSX workbook directly.


### 8.11 Targeted content and merged-range review â€” 2026-11-15

The owner supplied the complete output of `src/scripts/excel_table_targeted_row_audit.py` in `reply.md` for Parsian worksheet 1 (`Recovered_Sheet1`). The audit reports workbook cells through the Reader; the assistant did not open the XLSX directly.

The observed rows support the following boundaries and internal structure:

| Rows | Observed structure | Finding |
|---|---|---|
| 295â€“300 | Row 295 is a one-cell section title; rows 297â€“299 form a four-column employee/branch table; row 300 is a new one-cell title, followed by a unit note and a four-cell header on row 302. | Two adjacent tables are supported. |
| 309â€“334 | Row 309 is a section heading; row 310 contains a merged heading/line; row 311 is the facility-income table title; row 312 is a unit note; row 313 is a six-column all-text header followed by data rows 314â€“332. Row 334 starts another titled table, with a unit note on 335 and a four-cell header on 336. | The broad region contains multiple structural sections and at least two separate tabular blocks. Row 314 is a one-cell subsection label inside the first table, so a one-cell-row split rule would be unsafe. |
| 358â€“359 | Rows 355â€“358 are populated investment rows; row 359 is a one-cell title, followed by a unit note and a three-cell all-text header on row 361. | A new table begins after row 358. |
| 405â€“406 | Row 405 contains five numeric values; row 406 is a one-cell section title, followed by a period/description row and a blank row. | A section boundary is visible, but this excerpt does not establish a following table start. |

**Important structural distinction:** one-cell text rows occur both as table/section titles (for example rows 300, 311, 334 and 359) and as in-table subsection labels (row 314). Therefore, neither one-cell occupancy nor merged-range presence is a sufficient split criterion. A potentially useful *candidate pattern* is a title-like single-cell row followed by an optional one-cell note and then a multi-cell all-text row, but it is not yet an approved rule. The same pattern must be checked against counterexamples and the other representative workbooks before implementation. The detector must not infer financial meaning from Persian label text.

**Next action:** run the new read-only cross-workbook audit:

```powershell
python src/scripts/excel_table_row_pattern_audit.py excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
```

The utility `src/scripts/excel_table_row_pattern_audit.py` enumerates single-cell literal-text rows in each worksheet and prints nearby populated rows, row occupancy/value-kind counts, literal values, and merged-range geometry. It labels structural patterns only (for example single-text â†’ optional single-text note â†’ multi-cell all-text row, or single-text â†’ mixed row). It performs no table splitting and does not infer financial meaning. The default limit is 100 contexts per worksheet; increase it with `--max-per-sheet` if the output reports omitted contexts. Put the complete output in `reply.md`.

Use the result to test the proposed pattern across all five workbooks and identify false positives such as Parsian row 314. No detector behavior is changed in this increment.

Task 033 remains PARTIAL. Do not promote AMBIGUOUS regions or feed them to semantic extraction. The assistant did not run tests or inspect XLSX files directly.


### 8.12 Cross-workbook row-pattern audit review and correction â€” 2026-11-15

The owner-run output was supplied in `reply.md`. It covers all five representative workbooks. The first version of `excel_table_row_pattern_audit.py` selected the next populated rows, not the next physical worksheet rows. Consequently, rows separated by blank rows could be presented as if they formed a nearby sequence. Its pattern labels/counts are **not valid evidence of physical adjacency** and must not be used to approve a split rule.

The output nevertheless illustrates why a generic single-cell-row rule is unsafe:
- Cheshmeh and Fzar2 contain one-cell labels that are followed by mixed text/numeric data rows, consistent with in-table section labels as well as possible section boundaries.
- Fzar, Saman and Parsian show examples of a title row, a one-cell unit note and a multi-cell text header. These are useful examples, not proof that the pattern is universal.
- Several one-cell rows are explanatory notes, repeated report titles, narrative disclosures, subsection labels or merged explanatory text. A row's one-cell occupancy alone cannot distinguish these roles.
- Parsian worksheet 2 contains many one-cell text rows in a compact financial-statement layout; this is additional counterexample material, not a basis for treating every such row as a table boundary.

**Audit utility correction:** the script was revised to inspect the next three *physical* worksheet rows after each anchor, explicitly print empty rows, report merged ranges on each physical row, and classify only direct-next-row / next-row-note / one-blank-row structural patterns. The earlier audit output is superseded for adjacency analysis.

Owner-run the corrected version with the same command:

```powershell
Start-Transcript -Path "D:\\Winprojects\\analyzer\\row_pattern_audit_v2.txt" -Force
python src/scripts/excel_table_row_pattern_audit.py excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
Stop-Transcript
```

Place the complete `row_pattern_audit_v2.txt` output in `reply.md`. The corrected audit remains diagnostic only; it does not split tables, assign financial meaning, or change the Detector. Task 033 remains PARTIAL. The assistant did not run tests or inspect XLSX files directly.


### 8.13 Corrected physical-row pattern audit across five workbooks â€” 2026-11-15

The owner supplied the corrected-version transcript in `reply.md` (blob SHA `2ef381fc9c60b5c237cafb72e5708ed5987b6c5d`). This version inspects physical worksheet rows, prints empty rows explicitly, and reports merged-range geometry on each row. The assistant reviewed the Markdown transcript only; it did not open the XLSX files directly.

The output contains the following single-text-row anchor classifications:

| Workbook | No match in next 2 physical rows | Direct next row all-text | Direct next row mixed | Single-text note, then all-text row |
|---|---:|---:|---:|---:|
| cheshmeh.xlsx | 19 | 9 | 5 | 0 |
| fzar.xlsx | 12 | 4 | 1 | 1 |
| fzar2.xlsx | 40 | 18 | 33 | 9 |
| samanBank.xlsx | 26 | 27 | 17 | 15 |
| parsian_periodic.xlsx | 35 | 28 | 18 | 18 |

**Coverage caveat:** the Fzar2 worksheet reports 162 single-text rows, while the utility's default maximum is 100 contexts per worksheet. Its 100 printed contexts are therefore not a complete audit of all 162 anchors. The other listed worksheets have no more than 100 single-text rows. Counts above are audit-pattern counts, not counts of confirmed table boundaries.

The audit confirms useful but non-conclusive structural signatures:

- The sequence *single-cell title â†’ single-cell unit note â†’ multi-cell all-text row* appears in Fzar, Fzar2, Saman and Parsian. Examples include Fzar rows 8â€“10, Fzar2 rows 334â€“336 and 361â€“363, Saman rows 9â€“11 and 37â€“39, and Parsian rows 8â€“10 and 58â€“60. These are strong **table-start candidates**, but the audit does not establish a universal rule or prove that every such sequence is an independent table.
- A single-cell text row followed immediately by a mixed row appears in all five workbooks. Many such rows are in-table section/subsection labels rather than table boundaries. Examples include Cheshmeh rows 11â€“12 and 162â€“163, Fzar rows 12â€“13, Fzar2 rows 11â€“12 and 26â€“27, Saman rows 41â€“42 and 86â€“87, and Parsian rows 12â€“13, 32â€“33 and 35â€“36. Parsian row 314, previously identified by the targeted audit, is a further in-table subsection-label counterexample.
- A direct all-text successor is not by itself decisive: it can be a multi-row table header, a unit note preceding a header, or other structural text. Merged ranges provide useful topology but do not independently establish table identity.
- The corrected audit did not identify a one-blank-row-then-all-text pattern among the emitted classifications. This does not prove that blank rows are never relevant; it only means this particular pattern was not demonstrated by these anchor contexts.

**Decision:** no generic V2 split rule is approved from this evidence. In particular, do not split on single-cell occupancy, a direct all-text successor, or a single-text-note/all-text sequence alone. The title â†’ optional unit note â†’ all-text header sequence may be retained as a *candidate signal* for a future multi-signal classifier, not as an automatic split or promotion rule. The current Detector must continue to return AMBIGUOUS where it cannot establish boundaries safely; no AMBIGUOUS region may enter semantic extraction.

**Next technical step:** inspect and model the *header structure itself* as a distinct structural signal, including multi-row headers, merged-cell coverage, populated-column footprint, and the transition from header rows to subsequent data rows. Any proposed combination must be evaluated against the in-table subsection-label examples above and the incomplete Fzar2 coverage. Do not use Persian label meaning or financial semantics in this structural phase. Before implementation, obtain complete Fzar2 anchor coverage (for example, rerun with `--max-per-sheet 200`) and define exact positive/negative regression fixtures from the owner-provided evidence.

Task 033 remains PARTIAL. The owner has not yet rerun tests for a new Detector implementation because no implementation change is made in this increment. The assistant did not run tests or inspect XLSX files directly.



### 8.14 Completion of Fzar2 coverage and Cheshmeh follow-up â€” 2026-11-15

The owner supplied a full Fzar2-only run of the corrected physical-row audit with `--max-per-sheet 200`, then a separate Cheshmeh-only run. The assistant reviewed the Markdown transcripts in the conversation; it did not inspect XLSX files directly.

The Fzar2 worksheet contains 162 single-cell literal-text anchors. The full 200-context run classified them as follows:

| Pattern | Count |
|---|---:|
| No match in next 2 physical rows | 75 |
| Direct next row all-text | 34 |
| Direct next row mixed | 33 |
| Single-text note, then all-text row | 20 |
| **Total** | **162** |

The separate Cheshmeh run was complete (33 anchors): 19 no-match, 9 direct-all-text, 5 direct-mixed, and 0 note-then-all-text. Its observed examples reinforce that all-text rows can be multi-level headers (e.g. rows 9â€“10, 44â€“45, 107â€“109, 160â€“161, 194â€“196), while one-cell rows followed by mixed rows can be in-table section labels (e.g. rows 11â€“12 and 162â€“163). The Cheshmeh output contains no demonstrated one-blank-row-then-all-text case.

This closes the previously noted Fzar2 coverage gap. The earlier five-workbook aggregate table in section 8.13 remains a snapshot of the 100-context run and should not be used as the complete Fzar2 counts. The completed Fzar2 counts above supersede that partial Fzar2 row for any further aggregate analysis.

**Decision unchanged:** no generic split rule is supported. A multi-cell all-text row is a useful header-structure candidate, not proof of a table boundary. Adjacent all-text rows may form a multi-level header, and merged ranges may span several header rows. One-cell section labels can occur within existing data tables.

### 8.15 Header-band structural audit utility â€” 2026-11-15

Added read-only utility `src/scripts/excel_table_header_band_audit.py`. It groups physically adjacent rows containing at least two populated literal-text cells and no numeric/other populated cells, then prints:
- the complete physical row band;
- configurable physical context before and after the band, including explicit empty rows;
- populated column footprints;
- literal cell values and merged-range geometry.

It does not call these bands confirmed headers, infer financial meaning, split regions, mutate workbooks, or alter Detector output. The purpose is to inspect multi-row header topology and the transition from text-only header-like rows to mixed data rows, including cases where the title row is not a single-cell anchor.

Owner-run command:

```powershell
Start-Transcript -Path "D:\\Winprojects\\analyzer\\header_band_audit.txt" -Force
python src/scripts/excel_table_header_band_audit.py --max-bands 200 excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
Stop-Transcript
```

Place the complete transcript in `reply.md`. Review must identify positive header-band examples and counterexamples (narrative/all-text rows, notes, and in-table section labels) before any Detector rule or regression fixture is approved.

Task 033 remains PARTIAL. No tests were run by the assistant, and XLSX files were not directly inspected.


### 8.16 Review of owner-run header-band audit across five workbooks â€” 2026-11-15

The owner supplied the complete transcript in `reply.md` (current blob SHA `f68528aa775f99e1641715bc281b43ae31b3f9ff`). The assistant reviewed the Markdown transcript only; it did not open the XLSX files directly.

All five workbooks were accepted by the Reader. The audit covered six worksheets and reported 113 adjacent all-text bands in total:

| Workbook | Worksheet coverage | Adjacent all-text bands |
|---|---:|---:|
| cheshmeh.xlsx | 1 | 10 |
| fzar.xlsx | 1 | 4 |
| fzar2.xlsx | 1 | 37 |
| samanBank.xlsx | 1 | 32 |
| parsian_periodic.xlsx | 2 | 30 |
| **Total** | **6** | **113** |

**Positive header evidence:** the audit exposes genuine multi-row header structures, including Cheshmeh rows 9â€“10, 44â€“45, 107â€“109, 160â€“161 and 194â€“196; Fzar rows 10â€“11, 33â€“34 and 43â€“44; Fzar2 rows 9â€“10, 60â€“61 and 92â€“93; Saman rows 11â€“12 and 39â€“40; and Parsian rows 10â€“11, 60â€“61, 79â€“80, 176â€“177 and 238â€“239. These examples show that merged-cell geometry and column footprints can encode hierarchical headers, and that a valid header may span one, two or more physical rows.

**Counterexamples and limitations:**
- The band predicate is not a header classifier. In Saman, bands such as rows 29, 32 and 35 contain management forecasts/narrative text, not column headers. Similar explanatory/narrative bands appear elsewhere.
- One-cell section labels and subsection labels remain present around otherwise valid tables. For example, Saman row 86 is an in-table subsection label after the header at row 85; Parsian row 314 was previously confirmed as an in-table subsection label.
- A multi-cell all-text band can be a narrative/description row, not a table header. Conversely, a header may be one row high, or be followed by additional mixed/numeric content within a shared report region.
- The audit's grouping rule requires at least two literal-text cells and excludes numeric/other populated cells. Therefore it deliberately does not capture every possible header form, especially headers interleaved with numeric/text mixed content. The 113 count is a count of detected bands, not a count of tables or confirmed headers.
- Merged ranges and populated-column footprints are useful structural evidence, but no single one of them establishes a table boundary. The audit does not provide a universal transition signature that separates table headers from narrative bands and in-table labels.

**Decision:** the header-band audit improves the evidence base but does not support a deterministic, generic table-splitting rule. Do not split or promote a region solely because it contains a multi-cell all-text band, adjacent all-text rows, merged ranges, or a particular column footprint. Do not pass AMBIGUOUS regions to semantic extraction. No Detector implementation or regression fixtures are approved from this audit alone.

**Next technical step:** move from row-pattern heuristics to an explicit structural model of a *table candidate*: header-band candidate(s), merged-range coverage, column-footprint continuity, and the transition into subsequent populated rows. The model must permit single-row and multi-row headers, while retaining narrative bands and in-table subsection labels as negative cases. Before implementing it, define a small set of exact positive and negative regression fixtures from the owner-provided transcript and establish how each fixture maps to observed coordinates/regions. If the available observations cannot distinguish a boundary deterministically, preserve AMBIGUOUS rather than guessing.

Task 033 remains PARTIAL. No tests were run by the assistant, no XLSX files were directly inspected, and no Detector behavior was changed in this increment.

### 8.17 Header-to-body column-continuity audit utility â€” 2026-11-15

Added read-only utility `src/scripts/excel_table_header_transition_audit.py` to measure structural continuity from every detected all-text band into the following physical rows.

For each band, the utility reports:
- the union of populated columns across the band and the per-row column footprints;
- each subsequent physical row (default lookahead: six rows), including explicit empty rows;
- populated text/number/other counts and the row's populated columns;
- intersection count and Jaccard similarity between each following row's populated columns and the band's column union;
- merged ranges touching the band/lookahead rows and merged ranges crossing the final band row into subsequent rows;
- literal values and cell coordinates for owner review.

The Jaccard value is descriptive evidence only. A high or low value is not interpreted as a header/body decision, a table boundary, or a split threshold. The utility deliberately does not classify headers, assign financial meaning, split candidates, mutate workbooks, or change Detector behavior.

Owner-run command (from repository root):

```powershell
Start-Transcript -Path "D:\\Winprojects\\analyzer\\header_transition_audit.txt" -Force
python src/scripts/excel_table_header_transition_audit.py --max-bands 200 --lookahead-rows 6 excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
Stop-Transcript
```

Place the complete transcript in `reply.md`. Preserve the full output; it is needed to compare positive header/body transitions against narrative bands, unit notes, in-table subsection labels, and adjacent-table boundaries. Do not reduce the evidence to aggregate Jaccard averages: inspect representative row sequences and merged geometry.

**Review questions:**
1. Do genuine header bands transition into repeated mixed/numeric rows with stable populated-column footprints?
2. Are those same continuity patterns also present after narrative/all-text bands or in-table subsection labels?
3. Do adjacent independent tables show a meaningful change in column footprint, merged geometry, or row-type sequence?
4. Are there valid tables whose data rows have sparse or shifting columns, such that a strict continuity threshold would create false negatives?
5. Does any combination provide a deterministic boundary signal across the five workbooks, or must the detector retain AMBIGUOUS?

Task 033 remains PARTIAL. No split rule, Jaccard threshold, or promotion rule is approved. The assistant did not run tests or inspect XLSX files directly.


### 8.18 Review of owner-run header-to-body column-transition audit â€” 2026-11-15

The owner supplied the complete transcript in `reply.md` (blob SHA `804b3ca1b701e52aef9bff348b9cc575bd831d16`). The assistant reviewed the Markdown transcript only; it did not open XLSX files directly. All five workbooks were accepted by the Reader. The report covers six worksheets and repeats the 113 all-text bands previously identified by the header-band audit: Cheshmeh 10, Fzar 4, Fzar2 37, Saman 32, and Parsian 30 across its two worksheets.

**What the transition evidence confirms:**
- Genuine header-like bands commonly transition into populated mixed/numeric rows whose column footprints overlap strongly with the band footprint. Examples include Cheshmeh 130â†’131 (Jaccard 1.000), Fzar 43:44â†’45 (0.958), Fzar2 556â†’557 (1.000), Saman 11:12â†’13 (1.000), and Parsian 313â†’315 (the intermediate row 314 is an in-table subsection label).
- Headers can be single-row or multi-row, and the first data row need not immediately follow the band. A section title or unit note may intervene. Examples include Fzar 10:11â†’12 (section title)â†’13 (data), Saman 85â†’86 (in-table subsection label)â†’87 (data), and Parsian 310â†’311 (section title)â†’312 (unit note)â†’313 (header)â†’314 (subsection label)â†’315 (data).
- Sparse or changing populated columns occur in otherwise valid data. The continuity score is therefore descriptive and should not be used as a hard minimum or maximum.

**False-positive / non-boundary evidence:**
- A high Jaccard score is not a table-boundary signal. In Cheshmeh, row 162 is an in-table section label after the header band 160:161; row 163 resumes populated data with Jaccard 1.000. In Saman, row 86 is an in-table subsection label after header row 85; row 87 resumes the data with Jaccard 1.000. In Parsian, row 314 is an in-table subsection label after header row 313; row 315 resumes the data with Jaccard 1.000.
- All-text bands followed by numeric/mixed rows also occur in narrative or descriptive report structures. A band-to-body transition cannot by itself prove that the preceding rows are a new independent table.
- Adjacent independent Parsian tables remain difficult: the previously established sequences around rows 295/300, 309/334 and 358/359 show that a valid headerâ†’body transition may occur inside a broader visually contiguous report region, but this audit does not provide a unique structural signature that separates a new table from a subsection or repeated header within an existing table.
- The audit's Jaccard values compare occupied-cell column sets only. They do not account for semantic roles, and merged-cell geometry does not remove the ambiguity. No threshold is supported by the observed positive and negative examples.

**Decision:** this increment does not establish a deterministic, generic table-boundary rule. Do not split, resolve, or promote a region based on Jaccard, column-footprint continuity, an all-text band, a merged-range pattern, or a combination of these signals without a separately validated rule. In particular, do not interpret Jaccard=1.000 as proof of a new table. Keep unresolved regions AMBIGUOUS and block them from semantic extraction. No Detector implementation or regression fixture is approved from this audit alone.

**Next technical step:** stop adding scalar row-similarity heuristics. Build a small, explicit boundary-evidence matrix from the known adjacent Parsian table pairs and the in-table subsection counterexamples (Cheshmeh 162/163, Saman 85â€“87, Parsian 313â€“315), recording for each proposed boundary: preceding body footprint, intervening title/unit/header rows, merged-range topology, following body footprint, and whether the boundary is independently established by the owner-provided report evidence. Use that matrix to specify exactly which boundary facts are observable structurally and which are not. If the same observable structure occurs on both sides of a true boundary and a non-boundary, the automatic Detector must not decide between them; preserve AMBIGUOUS or require an explicit report-specific mapping/confirmation. Do not use Persian label meaning or financial semantics to manufacture a structural distinction.

Task 033 remains PARTIAL. No Detector behavior changed, no tests were run by the assistant, and no XLSX files were directly inspected.


### 8.19 Boundary-evidence matrix: adjacent Parsian tables vs. in-table subsection labels â€” 2026-11-15

Using the targeted Parsian row audit (section 8.11), the row-pattern audits (sections 8.13â€“8.14), and the header-transition audit (section 8.18), the following evidence matrix was assembled. It is based only on owner-provided Markdown reports; no XLSX file was opened directly.

| Case | Observed sequence | Evidence-supported interpretation | Structural implication |
|---|---|---|---|
| Parsian rows 295â€“302 | Row 295 section title; rows 297â€“299 employee/branch data; row 300 next section title; row 301 unit note; row 302 multi-cell all-text header; data follows | Two adjacent independent tables are supported by the targeted report | A new title + optional unit note + fresh header band after prior data is a useful boundary-candidate signature |
| Parsian rows 309â€“341 | Rows 311â€“312 title/unit context; row 313 multi-cell header; row 314 one-cell subsection label; rows 315â€“332 data; next section starts around row 333/334, followed by unit/header rows 335â€“336 and data from 337 | First table contains an in-table subsection label; a second table follows in the same contiguous report area | A one-cell label after a header is not a boundary; the appearance of a subsequent new header band after a new section context is stronger evidence |
| Parsian rows 355â€“361 | Rows 355â€“358 investment data; row 359 next section title; row 360 unit note; row 361 new multi-cell header; data follows | Two adjacent independent tables are supported by the targeted report | Same candidate signature as rows 295â€“302, without requiring a blank row |
| Cheshmeh rows 160â€“163 | Header band 160â€“161; row 162 one-cell subsection label; row 163 data resumes with Jaccard 1.000 | In-table subsection, not a new table | Headerâ†’labelâ†’data can occur inside one table; column continuity cannot decide a split |
| Saman rows 85â€“87 | Header row 85; row 86 one-cell subsection label; row 87 data resumes with Jaccard 1.000 | In-table subsection, not a new table | Same negative pattern as Cheshmeh |
| Parsian rows 313â€“315 | Header row 313; row 314 one-cell subsection label; row 315 data resumes with Jaccard 1.000 | In-table subsection, not a new table | Same negative pattern inside the same workbook containing true adjacent-table cases |

**Interim conclusion:** the combined sequence *prior populated table body â†’ new section/title row(s) â†’ optional unit note â†’ a new all-text header band â†’ subsequent mixed/numeric body* is more discriminating than any single-cell, blank-row, merged-range, or Jaccard feature. The known subsection counterexamples do not show a fresh header band between the subsection label and resumed data. This is a promising **candidate-boundary signature**, not yet an approved automatic rule: the current audits were designed around header bands and do not provide a complete exhaustive search for all occurrences of the compound sequence, nor prove that no in-table nested header can produce it.

**Next technical step:** add a read-only boundary-signature audit that prints configurable physical context *before and after* every all-text band, identifies only structural row classes (empty / single-cell literal text / multi-cell all-text / mixed or numeric-populated), and flags occurrences of the compound sequence without deciding or splitting. Run it across all five workbooks. Review every flagged occurrence and a sample of unflagged known boundaries, narrative bands, and subsection labels. Only if false positives and false negatives are understood should this signature be considered for exact regression fixtures and a conservative candidate-boundary rule. Until then, Task 033 remains PARTIAL and AMBIGUOUS regions remain excluded from semantic extraction.

No code or Detector behavior changed in this increment. The assistant did not run tests or inspect XLSX files directly.


### 8.20 Compound boundary-signature audit utility â€” 2026-11-15

Added read-only utility `src/scripts/excel_table_boundary_signature_audit.py` (verified blob SHA `cffc854b46b95c73b31b3c6ffc3a90300683085b`). It groups the same physically adjacent multi-cell all-text bands used by the prior header audits, then prints configurable physical context before and after every band (default six rows on each side).

Each physical row is classified only by observed cell kinds: `EMPTY`, `SINGLE_TEXT`, `MULTI_TEXT`, `MIXED_NUMERIC`, or `OTHER`. It flags `COMPOUND_CANDIDATE` only when its bounded context contains (a) a prior mixed/numeric-populated row followed by one or more single-text rows before the all-text band, and (b) a subsequent mixed/numeric-populated row after the band with only single-text/empty rows intervening. This is deliberately a broad structural flag, not a header classifier or boundary decision. Output includes physical context, literal cell coordinates/values, merged ranges, and per-sheet candidate counts. It does not split regions, mutate workbooks, or change Detector behavior.

Owner-run command:

```powershell
Start-Transcript -Path "D:\\Winprojects\\analyzer\\boundary_signature_audit.txt" -Force
python src/scripts/excel_table_boundary_signature_audit.py --max-bands 200 --context-before 6 --context-after 6 excel/cheshme.xlsx excel/fzar.xlsx excel/fzar2.xlsx excel/samanBank.xlsx excel/parsian_periodic.xlsx
Stop-Transcript
```

Commit the complete transcript in `reply.md`. Review every flagged occurrence against known adjacent-table cases and in-table subsection/narrative counterexamples; also inspect unflagged known boundaries for false negatives. A candidate count is not a table count and must not be treated as detector accuracy.

Task 033 remains PARTIAL. No tests were run by the assistant, no XLSX files were directly inspected, and no Detector behavior changed.


### 8.21 Header-to-body column-transition audit results â€” 2026-11-16

The owner ran `src/scripts/excel_table_header_transition_audit.py` against all five representative workbooks and committed the complete transcript to `reply.md` (blob SHA `804b3ca1b701e52aef9bff348b9cc575bd831d16`). Reader accepted all five workbooks. The six worksheets contain 113 all-text bands in total: Cheshmeh 10, Fzar 4, Fzar2 37, Saman Bank 32, and Parsian periodic 30 (29 on the first worksheet and 1 on the second).

A structural count of the **immediately following physical row** for each band gives:

| Workbook | Mixed/numeric row | Single-text row | Empty row | No following row in audit context | Total |
|---|---:|---:|---:|---:|---:|
| Cheshmeh | 7 | 3 | 0 | 0 | 10 |
| Fzar | 2 | 2 | 0 | 0 | 4 |
| Fzar2 | 20 | 10 | 7 | 0 | 37 |
| Saman Bank | 13 | 9 | 9 | 1 | 32 |
| Parsian periodic | 13 | 9 | 8 | 0 | 30 |
| **Total** | **55** | **33** | **24** | **1** | **113** |

These are transition counts, not header-detection precision/recall. The 55 direct mixed/numeric transitions include genuine header-to-body examples, but also all-text rows/bands whose role is not established by this structural audit. The 33 single-text transitions include section headings and in-table subsection labels; some are followed by data, while others introduce a later header band. Empty-row transitions likewise do not prove a boundary.

Important counterexamples and confirmations from the row-level transcript:
- Cheshmeh rows 160â€“163: the 160â€“161 header band is followed by one-cell subsection label row 162 and then data row 163; row 163 has Jaccard 1.000 against the band footprint. This is an in-table continuation, not evidence for a split.
- Parsian rows 313â€“315: the six-cell all-text header row 313 is followed by one-cell subsection label row 314 and then mixed data row 315. This confirms that a one-cell row between a header and data can be an internal label.
- Saman rows 85â€“87 show the same header â†’ one-cell label â†’ data pattern.
- Parsian row 336 is a multi-cell all-text header followed immediately by mixed row 337; row 313 is also a multi-cell all-text header, but its immediate successor is an in-table label. Thus even the same general header-band shape can have different legitimate transitions within one workbook.
- Cheshmeh rows 9â€“10 are followed by a one-cell section title (row 11) and then mixed data (row 12). A direct-next-row test would miss this genuine header-to-body sequence unless it skips the intervening title, but skipping one-cell rows also risks treating internal subsection labels as boundary evidence.
- Several one-row all-text bands in Parsian (for example rows 361, 376, 386, and 395) are followed by mixed rows. Their column continuity is high, but the audit alone cannot establish that those bands are independent table headers rather than in-table labels or other text rows.

Jaccard and column-footprint continuity remain descriptive only. A value of 1.000 occurs both in legitimate header/body continuity and in known in-table subsection continuations. No Jaccard threshold, merged-range rule, or direct/indirect transition rule is justified by these results. No Detector behavior or table segmentation changed.

**Next step:** execute the already-added read-only compound boundary-signature audit documented in section 8.20, then review every flagged and unflagged occurrence against the known adjacent Parsian table boundaries and in-table/narrative counterexamples. The signature must remain a candidate flag, not a table count or automatic split. Task 033 remains PARTIAL; AMBIGUOUS regions remain excluded from semantic extraction.

The assistant did not run tests and did not inspect XLSX files directly; analysis used the owner-provided `reply.md` transcript only.


### 8.22 Compound boundary-signature audit results â€” 2026-11-16

The owner ran `src/scripts/excel_table_boundary_signature_audit.py` with six physical context rows before and after each all-text band and committed the transcript to `reply.md` (blob SHA `9bdd1cb5bd25f7a165e919b92234819b78efe69a`). The transcript reports these worksheet summaries:

| Workbook / worksheet | Bands printed | `COMPOUND_CANDIDATE` |
|---|---:|---:|
| Fzar (initial transcript segment; workbook heading and beginning of segment are absent) | 4 | 3 |
| Fzar2 | 37 | 9 |
| Saman Bank | 32 | 3 |
| Parsian periodic, worksheet 1 | 29 | 3 |
| Parsian periodic, worksheet 2 | 1 | 0 |

The transcript does **not** contain a separately identifiable Cheshmeh workbook section. Therefore the run does not establish coverage of all five requested workbooks. The initial segment appears to be Fzar from its row content and four-band summary, but its workbook heading and beginning are missing; do not treat the transcript as complete evidence for that file either.

The compound signature correctly flags several previously known adjacent-table examples:
- Parsian rows 295â€“303: band at row 302 is flagged after the employee/branch data and the new title/unit rows.
- Parsian rows 355â€“363: band at row 361 is flagged after the preceding investment data and title/unit rows.
- Saman rows 49â€“53 and 72â€“76: the bands at rows 52 and 75 are flagged after the preceding table data and new section/unit context.
- Fzar2 contains further plausible table starts, including bands at rows 556, 605â€“607, 632â€“635, 719â€“720, 745, 750â€“752, 762â€“764, 799, and 810. These remain candidate occurrences, not independently confirmed table boundaries.

The audit also exposes an important **known false negative**. The Parsian transition around rows 309â€“341 contains a real adjacent-table sequence: prior table body through row 308, followed by section/title context at rows 309â€“312, a header at row 313, an in-table subsection label at row 314, and data from row 315; a further table header occurs at row 336 after the next section context. The compound-signature implementation rejects the row-313 band because the prior gap includes a `MULTI_TEXT` row (the merged heading at row 310), while its rule permits only `SINGLE_TEXT` and `EMPTY` between prior body and band. The known true boundary therefore demonstrates that the current signature is not exhaustive. The band at row 336 is likewise not promoted by the current strict prior-gap rule where the context includes a multi-text row.

Known in-table subsection counterexamples remain important negatives: Saman row 86 and Parsian row 314 are single-text labels within continuing tables, not table boundaries. The signature's current candidate condition does not by itself establish table bounds or semantic eligibility; the owner transcript does not provide an independently adjudicated false-positive/false-negative rate.

**Decision:** do not implement `COMPOUND_CANDIDATE` as an automatic split or promotion rule. It is a useful review prioritizer, but the observed missed Parsian case proves that its current gap grammar is too restrictive, and expanding the grammar to admit `MULTI_TEXT` without a new negative-case audit would be speculative. Keep AMBIGUOUS regions out of semantic extraction and Task 033 PARTIAL.

**Next step:** obtain the missing Cheshmeh audit as a separate run, then perform a focused Parsian audit of rows 295â€“341 that compares the known true boundaries (295/300 and 309/334) with the internal subsection at 314. Specifically inspect the role and merged-range geometry of row 310 and the complete context around row 336, without using Persian label meaning or financial semantics to manufacture a structural distinction. Only then decide whether to extend the candidate grammar or require report-specific confirmation.

The assistant did not run tests and did not inspect XLSX files directly; analysis used only the owner-provided `reply.md` transcript.


### 8.23 Ù…Ø§Ù„Ú© Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ø¨ØµØ±ÛŒ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ø¯Ø± Ù†Ù…ÙˆÙ†Ù‡Ù” Ù…Ø±Ø¬Ø¹ Parsian â€” 2026-11-16

Ù…Ø§Ù„Ú© ØªØµØ±ÛŒØ­ Ú©Ø±Ø¯ Ú©Ù‡ Ù…Ø³Ø¦Ù„Ù‡Ù” ØªØ´Ø®ÛŒØµ Ù…Ø±Ø² Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ù‚Ø¨Ù„Ø§Ù‹ Ø§Ø² Ø·Ø±ÛŒÙ‚ Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø³Ø§Ø²ÛŒ Ø¨ØµØ±ÛŒ Ø¯Ø± workbook Ù†Ù…ÙˆÙ†Ù‡Ù” `parsian_periodic.xlsx` Ø­Ù„ Ø´Ø¯Ù‡ØŒ Ø§Ù…Ø§ Ø§ÛŒÙ† ØªØµÙ…ÛŒÙ… Ø¯Ø± Ù…Ø³ØªÙ†Ø¯Ø§Øª/Ø²Ù…ÛŒÙ†Ù‡Ù” Ú©Ø§Ø±ÛŒ Ø«Ø¨Øª Ù†Ø´Ø¯Ù‡ Ø¨ÙˆØ¯. Ø§ÛŒÙ† Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ ÙØ¹Ù„Ø§Ù‹ ÙÙ‚Ø· Ø±ÙˆÛŒ Ù‡Ù…ÛŒÙ† ÙØ§ÛŒÙ„ Ù†Ù…ÙˆÙ†Ù‡ Ø§Ø¹Ù…Ø§Ù„ Ø´Ø¯Ù‡ Ø§Ø³Øª Ùˆ Ù†Ø¨Ø§ÛŒØ¯ ÙØ±Ø¶ Ø´ÙˆØ¯ Ø³Ø§ÛŒØ± workbookÙ‡Ø§ Ù†ÛŒØ² Ù‡Ù…ÛŒÙ† Ù‚Ø§Ù„Ø¨â€ŒØ¨Ù†Ø¯ÛŒ Ø±Ø§ Ø¯Ø§Ø±Ù†Ø¯.

**Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ø§Ø¹Ù„Ø§Ù…â€ŒØ´Ø¯Ù‡Ù” Ù…Ø§Ù„Ú©:**
1. **Ù…Ø±Ø² Ø¨ÛŒØ±ÙˆÙ†ÛŒ Ø¬Ø¯ÙˆÙ„:** Ú©Ù„ Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ù‡Ø± Ø¬Ø¯ÙˆÙ„ Ø¯Ø§Ø±Ø§ÛŒ `thick outside border` Ø§Ø³ØªØ› Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ù„Ø¨Ù‡Ù” Ø¢ØºØ§Ø² Ùˆ Ù¾Ø§ÛŒØ§Ù† Ø¬Ø¯ÙˆÙ„ Ø¨Ø§ Border Ø¶Ø®ÛŒÙ… Ø¨ÛŒØ±ÙˆÙ†ÛŒ Ù…Ø´Ø®Øµ Ù…ÛŒâ€ŒØ´ÙˆØ¯.
2. **Ù†Ø§Ù… Ø¬Ø¯ÙˆÙ„ (`table name`):** Ø¯Ø± ÛŒÚ© Ø³Ù„ÙˆÙ„ Ø¨Ø§ Ø±Ù†Ú¯ Ù…ØªÙ† Ù‚Ø±Ù…Ø² Ø¯Ø±Ø¬ Ù…ÛŒâ€ŒØ´ÙˆØ¯. Ø§ÛŒÙ† Ø³Ù„ÙˆÙ„ Ø®Ø§Ø±Ø¬ Ø§Ø² Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ø¬Ø¯ÙˆÙ„ Ùˆ Ø¯Ø± ÙØ§ØµÙ„Ù‡Ù” ÛŒÚ© ÛŒØ§ Ø¯Ùˆ Ø³Ù„ÙˆÙ„ Ù¾ÛŒØ´ Ø§Ø² Ø¬Ø¯ÙˆÙ„ Ù‚Ø±Ø§Ø± Ù…ÛŒâ€ŒÚ¯ÛŒØ±Ø¯.
3. **Ø³Ø±Ø³ØªÙˆÙ† (`header`):** Ø¨Ø§ Ø±Ù†Ú¯ Ø¢Ø¨ÛŒ Ù…Ø´Ø®Øµ Ù…ÛŒâ€ŒØ´ÙˆØ¯.
4. **Ù†Ø§Ù… Ø²ÛŒØ±Ø¨Ø®Ø´ (`sub table name`):** Ø¯Ø± Ø¨Ø±Ø®ÛŒ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ ÙˆØ¬ÙˆØ¯ Ø¯Ø§Ø±Ø¯ Ùˆ Ø¨Ø§ Ø±Ù†Ú¯ Ø³Ø¨Ø² Ù…Ø´Ø®Øµ Ù…ÛŒâ€ŒØ´ÙˆØ¯.

**ØªÙØ³ÛŒØ± Ø¨Ø±Ø§ÛŒ DB-ING-006:** Ø§ÛŒÙ† Ù‚ÙˆØ§Ø¹Ø¯ØŒ Ø´ÙˆØ§Ù‡Ø¯ Ø³Ø§Ø®ØªØ§Ø±ÛŒ/Ù‚Ø§Ù„Ø¨â€ŒØ¨Ù†Ø¯ÛŒ ØµØ±ÛŒØ­â€ŒØªØ±ÛŒ Ù†Ø³Ø¨Øª Ø¨Ù‡ heuristicÙ‡Ø§ÛŒ Ù‚Ø¨Ù„ÛŒ Ù…Ø¨ØªÙ†ÛŒ Ø¨Ø± blank bandØŒ Ø´Ù…Ø§Ø±Ø´ Ø³Ù„ÙˆÙ„ØŒ Jaccard ÛŒØ§ Ù†ÙˆØ¹ Ø±Ø¯ÛŒÙ ÙØ±Ø§Ù‡Ù… Ù…ÛŒâ€ŒÚ©Ù†Ù†Ø¯. Ø¯Ø± Ù†ØªÛŒØ¬Ù‡ Ù…Ø³ÛŒØ± Ø¨Ø¹Ø¯ÛŒ Ø¨Ø§ÛŒØ¯ Ø§Ø² Ø­Ø¯Ø³â€ŒØ²Ø¯Ù† Ù…Ø±Ø² Ø§Ø² Ù…Ø­ØªÙˆØ§ÛŒ Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ Ø¨Ù‡ Ø®ÙˆØ§Ù†Ø¯Ù† Ùˆ Ø§Ø¹ØªØ¨Ø§Ø±Ø³Ù†Ø¬ÛŒ annotationÙ‡Ø§ÛŒ Ø¨ØµØ±ÛŒ Ù…Ø§Ù„Ú© ØªØºÛŒÛŒØ± Ú©Ù†Ø¯. Ø¨Ø§ÛŒØ¯ Ø¨Ø±Ø±Ø³ÛŒ Ø´ÙˆØ¯ Reader Ùˆ DTO ÙØ¹Ù„ÛŒ ØªÙ…Ø§Ù… Ø§Ø¬Ø²Ø§ÛŒ Ù„Ø§Ø²Ù… Ø±Ø§ Ø­ÙØ¸ Ù…ÛŒâ€ŒÚ©Ù†Ù†Ø¯: Ø±Ù†Ú¯ ÙˆØ§Ù‚Ø¹ÛŒ/Ù†ÙˆØ¹ Ø±Ù†Ú¯ FontØŒ Ø±Ù†Ú¯ Ùˆ Ù†ÙˆØ¹ FillØŒ BorderÙ‡Ø§ÛŒ Ù‡Ø± Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ Ùˆ Ù†Ø­ÙˆÙ‡Ù” ØªØ´Ø®ÛŒØµ outline Ø¨ÛŒØ±ÙˆÙ†ÛŒ Ø¯Ø± Ø­Ø¶ÙˆØ± merged cells. ÙˆØ¬ÙˆØ¯ `border_top/bottom/left/right` Ùˆ `font_bold/fill_type` ÙØ¹Ù„ÛŒ Ø¨Ù‡â€ŒØªÙ†Ù‡Ø§ÛŒÛŒ Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ Ú©Ø§Ù…Ù„ Ø§ÛŒÙ† Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ø±Ø§ Ù¾ÙˆØ´Ø´ Ù†Ù…ÛŒâ€ŒØ¯Ù‡Ø¯Ø› Ø±Ù†Ú¯ Font Ùˆ Ø¬Ø²Ø¦ÛŒØ§Øª Ù„Ø§Ø²Ù… Ø¨Ø±Ø§ÛŒ ØªØ´Ø®ÛŒØµ thick outside border Ù‡Ù†ÙˆØ² Ø¯Ø± DTO Ø«Ø¨Øª Ù†Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯.

**Ù…Ø­Ø¯ÙˆØ¯ÛŒØª Ø¯Ø§Ù…Ù†Ù‡:** ÙÙ‚Ø· `parsian_periodic.xlsx` Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Ù†Ù…ÙˆÙ†Ù‡ Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø³Ø§Ø²ÛŒâ€ŒØ´Ø¯Ù‡ Ù…Ø¹Ø±ÙÛŒ Ø´Ø¯Ù‡ Ø§Ø³Øª. Ù‡ÛŒÚ† Ø§Ø¯Ø¹Ø§ÛŒÛŒ Ø¯Ø±Ø¨Ø§Ø±Ù‡Ù” Ø§Ø¹Ù…Ø§Ù„ Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ø±ÙˆÛŒ Ú†Ù‡Ø§Ø± workbook Ø¯ÛŒÚ¯Ø± ÙˆØ¬ÙˆØ¯ Ù†Ø¯Ø§Ø±Ø¯. ØªØ§ Ø²Ù…Ø§Ù† Ù¾ÛŒØ§Ø¯Ù‡â€ŒØ³Ø§Ø²ÛŒ Ùˆ Ø§Ø¹ØªØ¨Ø§Ø±Ø³Ù†Ø¬ÛŒØŒ Ø§ÛŒÙ† Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ù†Ø¨Ø§ÛŒØ¯ Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Ø´ÙˆØ§Ù‡Ø¯ Ù…ÙˆØ¬ÙˆØ¯ Ø¯Ø± ÙØ§ÛŒÙ„â€ŒÙ‡Ø§ÛŒ Ø¯ÛŒÚ¯Ø± ÙØ±Ø¶ Ø´ÙˆØ¯ Ùˆ Ù†Ø¨Ø§ÛŒØ¯ Ø¨Ø± Ø§Ø³Ø§Ø³ Ø¢Ù†â€ŒÙ‡Ø§ Ù…Ø±Ø² Ø®ÙˆØ¯Ú©Ø§Ø± Ø³Ø§Ø®ØªÙ‡ Ø´ÙˆØ¯.

**ØªØµÙ…ÛŒÙ… Ùˆ Ú¯Ø§Ù… Ø¨Ø¹Ø¯ÛŒ:** Ø§Ø¨ØªØ¯Ø§ ÛŒÚ© Ù…Ù…ÛŒØ²ÛŒ read-only Ù‡Ø¯ÙÙ…Ù†Ø¯ Ø±ÙˆÛŒ Ø®ÙˆØ¯ Ù†Ù…ÙˆÙ†Ù‡Ù” Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø´Ø¯Ù‡ Ø§Ù†Ø¬Ø§Ù… Ø´ÙˆØ¯ ØªØ§ Ø±Ù†Ú¯â€ŒÙ‡Ø§ÛŒ ÙˆØ§Ù‚Ø¹ÛŒ Ù‚Ø±Ù…Ø²/Ø¢Ø¨ÛŒ/Ø³Ø¨Ø²ØŒ Ø¶Ø®Ø§Ù…Øª Ùˆ Ù…ÙˆÙ‚Ø¹ÛŒØª BorderÙ‡Ø§ÛŒ Ø¨ÛŒØ±ÙˆÙ†ÛŒØŒ Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø¹Ù†ÙˆØ§Ù† Ùˆ header Ùˆ subsectionØŒ Ùˆ Ø±ÙØªØ§Ø± merged ranges Ø¨Ù‡â€ŒØµÙˆØ±Øª Ø¯Ù‚ÛŒÙ‚ Ú¯Ø²Ø§Ø±Ø´ Ø´ÙˆØ¯. Ø³Ù¾Ø³ ÛŒÚ© Ø¬Ø¯ÙˆÙ„ Ù…Ø³ØªÙ‚Ù„ Ø¯ÛŒÚ¯Ø± Ø¯Ø± `parsian_periodic.xlsx` Ú©Ù‡ Ø§ÛŒÙ† Ù†Ø´Ø§Ù†Ù‡â€ŒÙ‡Ø§ Ø±Ø§ Ø¯Ø§Ø±Ø¯ Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Ù†Ù…ÙˆÙ†Ù‡Ù” Ø¯ÙˆÙ… Ø§Ù†ØªØ®Ø§Ø¨ Ùˆ Ù…Ù…ÛŒØ²ÛŒ Ø´ÙˆØ¯Ø› Ø§Ú¯Ø± Ø§Ù„Ú¯Ùˆ Ø¯Ø± Ù‡Ø± Ø¯Ùˆ Ø¬Ø¯ÙˆÙ„ ÛŒÚ©Ø³Ø§Ù† Ùˆ Ù‚Ø§Ø¨Ù„ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø¨Ø§Ø´Ø¯ØŒ Ø¨Ø±Ø§ÛŒ ÛŒÚ© Ø¬Ø¯ÙˆÙ„ Ø§Ø² workbook Ø¯ÛŒÚ¯Ø± Ù†ÛŒØ² Ù‡Ù…ÛŒÙ† Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø³Ø§Ø²ÛŒ Ø¨ØµØ±ÛŒ Ø±Ø§ Ø§Ù†Ø¬Ø§Ù… Ø¯Ù‡ÛŒÙ… ØªØ§ Ù…Ø¹Ù„ÙˆÙ… Ø´ÙˆØ¯ Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ Ø¨ÛŒÙ† ÙØ§ÛŒÙ„â€ŒÙ‡Ø§ Ù‚Ø§Ø¨Ù„ ØªØ¹Ù…ÛŒÙ… Ø§Ø³Øª ÛŒØ§ ØµØ±ÙØ§Ù‹ Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ annotation Ù…Ø®ØµÙˆØµ Ù†Ù…ÙˆÙ†Ù‡Ù” Parsian Ø§Ø³Øª. Ù…Ø§Ù„Ú© Ù‡Ù†ÙˆØ² ØªØ£ÛŒÛŒØ¯ Ù†Ú©Ø±Ø¯Ù‡ Ú©Ù‡ Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ø±ÙˆÛŒ ÙØ§ÛŒÙ„ Ø¯ÛŒÚ¯Ø±ÛŒ Ø§Ø¹Ù…Ø§Ù„ Ø´Ø¯Ù‡ Ø§Ø³Øª.

Ø§ÛŒÙ† ØªØµÙ…ÛŒÙ…ØŒ Ù‡Ù†ÙˆØ² Ø¨Ù‡ Ù…Ø¹Ù†ÛŒ ØªØºÛŒÛŒØ± DetectorØŒ ØªØµÙˆÛŒØ¨ split Ø®ÙˆØ¯Ú©Ø§Ø±ØŒ ÛŒØ§ ØªÚ©Ù…ÛŒÙ„ Task 033 Ù†ÛŒØ³Øª. Task 033 Ù‡Ù…Ú†Ù†Ø§Ù† PARTIAL Ù…ÛŒâ€ŒÙ…Ø§Ù†Ø¯ ØªØ§ Ø´ÙˆØ§Ù‡Ø¯ Ù‚Ø§Ù„Ø¨â€ŒØ¨Ù†Ø¯ÛŒ Ø§Ø² ÙØ§ÛŒÙ„ Ù†Ù…ÙˆÙ†Ù‡ Ø§Ø³ØªØ®Ø±Ø§Ø¬ØŒ Ø¯Ø± DTO/Reader Ù¾ÙˆØ´Ø´ Ø¯Ø§Ø¯Ù‡ØŒ Ùˆ Ø¨Ø§ fixtureÙ‡Ø§ÛŒ Ù…Ø«Ø¨Øª Ùˆ Ù…Ù†ÙÛŒ Ø§Ø¹ØªØ¨Ø§Ø±Ø³Ù†Ø¬ÛŒ Ø´ÙˆÙ†Ø¯. Ø¯Ø³ØªÛŒØ§Ø± XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯ Ùˆ ØªØ³Øª Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ø› Ø§ÛŒÙ† Ø«Ø¨Øª Ø¨Ø± Ø§Ø³Ø§Ø³ ØªÙˆØ¶ÛŒØ­ ØµØ±ÛŒØ­ Ù…Ø§Ù„Ú© Ø§Ø³Øª.


### 8.24 Ø§ØµÙ„Ø§Ø­ Ù…Ø¹Ù…Ø§Ø±ÛŒ: Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ø´Ø±Ú©Øªâ€ŒÙ…Ø­ÙˆØ±Ù Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ØŒ Ù†Ù‡ ØªØ´Ø®ÛŒØµ Ù…Ø±Ø² Ø¯Ø± Ù‡Ø± Ú¯Ø²Ø§Ø±Ø´ â€” 2026-11-16

Ù…Ø§Ù„Ú© Ø±ÙˆØ´Ù† Ú©Ø±Ø¯ Ú©Ù‡ Ù‡Ø± Ø´Ø±Ú©Øª ÛŒÚ© workbook Ù†Ù…ÙˆÙ†Ù‡ Ø±Ø§ Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø³Ø§Ø²ÛŒ Ù…ÛŒâ€ŒÚ©Ù†Ø¯ Ùˆ Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø¢Ù† Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Ù…Ø±Ø¬Ø¹ Ø«Ø¨Øª Ù…ÛŒâ€ŒØ´ÙˆØ¯Ø› Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¯ÛŒÚ¯Ø± Ù‡Ù…Ø§Ù† Ø´Ø±Ú©Øª Ø§Ø² Ù†Ø¸Ø± Ø³Ø§Ø®ØªØ§Ø± Ù…Ø´Ø§Ø¨Ù‡â€ŒØ§Ù†Ø¯. Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ø¨ØµØ±ÛŒ Ø¨Ø®Ø´ 8.23 ØµØ±ÙØ§Ù‹ Ø§Ø¨Ø²Ø§Ø±/Ø±Ø§Ù‡Ù†Ù…Ø§ÛŒ annotation Ø¯Ø± ÙØ§ÛŒÙ„ Ù†Ù…ÙˆÙ†Ù‡ Ø¨Ø±Ø§ÛŒ ØªØ¹ÛŒÛŒÙ† Ùˆ Ø«Ø¨Øª Ù…Ø­Ø¯ÙˆØ¯Ù‡â€ŒÙ‡Ø§Ø³ØªØŒ Ù†Ù‡ Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ Ù‚Ø§Ù„Ø¨â€ŒØ¨Ù†Ø¯ÛŒ Ø¨Ø±Ø§ÛŒ Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ùˆ Ù†Ù‡ Ø´Ø±Ø· runtime extraction.

**ØªØµÙ…ÛŒÙ… Ù…Ø¹Ù…Ø§Ø±ÛŒ ØµØ­ÛŒØ­:**
1. Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ø´Ø±Ú©Øª ÛŒÚ© `Company Table Layout Template` Ù…Ø³ØªÙ‚Ù„ Ùˆ Ù†Ø³Ø®Ù‡â€ŒØ¨Ù†Ø¯ÛŒâ€ŒØ´Ø¯Ù‡ ØªØ¹Ø±ÛŒÙ Ù…ÛŒâ€ŒØ´ÙˆØ¯ Ú©Ù‡ Ø§Ø² workbook Ù†Ù…ÙˆÙ†Ù‡Ù” Ù‡Ù…Ø§Ù† Ø´Ø±Ú©Øª Ø§Ø³ØªØ®Ø±Ø§Ø¬/ØªØ£ÛŒÛŒØ¯ Ø´Ø¯Ù‡ Ø§Ø³Øª.
2. Template Ø¨Ø§ÛŒØ¯ Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ø¬Ø¯ÙˆÙ„ØŒ Ù‡ÙˆÛŒØª Ø´Ø±Ú©Øª Ùˆ Ù†Ø³Ø®Ù‡Ù” Ø§Ù„Ú¯ÙˆØŒ worksheetØŒ Ø´Ù†Ø§Ø³Ù‡/Ù†Ø§Ù… Ù¾Ø§ÛŒØ¯Ø§Ø± Ø¬Ø¯ÙˆÙ„ (`table name`)ØŒ Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ø¯Ù‚ÛŒÙ‚ Ø³Ù„ÙˆÙ„ÛŒ Ø¬Ø¯ÙˆÙ„ Ø¯Ø± Ù†Ù…ÙˆÙ†Ù‡ (Ø­Ø¯Ø§Ù‚Ù„ start/end row Ùˆ column)ØŒ Ù…Ø­Ø¯ÙˆØ¯Ù‡/Ø³Ø§Ø®ØªØ§Ø± headerØŒ Ùˆ Ø¯Ø± ØµÙˆØ±Øª ÙˆØ¬ÙˆØ¯ Ù†Ø§Ù… Ùˆ Ù…Ø­Ø¯ÙˆØ¯Ù‡/Ø³Ø§Ø®ØªØ§Ø± sub-tableÙ‡Ø§ Ø±Ø§ Ø«Ø¨Øª Ú©Ù†Ø¯. Ø±Ø§Ø¨Ø·Ù‡Ù” header Ùˆ sub-table Ø¨Ø§ Ø¬Ø¯ÙˆÙ„ ÙˆØ§Ù„Ø¯ Ø¨Ø§ÛŒØ¯ ØµØ±ÛŒØ­ Ø¨Ø§Ø´Ø¯.
3. Border Ø¶Ø®ÛŒÙ… Ø¨ÛŒØ±ÙˆÙ†ÛŒ Ùˆ Ø±Ù†Ú¯â€ŒÙ‡Ø§ÛŒ Ù‚Ø±Ù…Ø²/Ø¢Ø¨ÛŒ/Ø³Ø¨Ø² Ø¯Ø± ÙØ§ÛŒÙ„ Ù†Ù…ÙˆÙ†Ù‡ Ø¨Ø±Ø§ÛŒ ØªØ¹ÛŒÛŒÙ† Ùˆ Ú©Ù†ØªØ±Ù„ Ù…Ø­Ø¯ÙˆØ¯Ù‡â€ŒÙ‡Ø§ Ø¨Ù‡ Ú©Ø§Ø± Ù…ÛŒâ€ŒØ±ÙˆÙ†Ø¯. Ø§ÛŒÙ† Ù†Ø´Ø§Ù†Ù‡â€ŒÙ‡Ø§ Ø¯Ø± Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ù„Ø§Ø²Ù… Ù†ÛŒØ³ØªÙ†Ø¯ Ùˆ Ù†Ø¨Ø§ÛŒØ¯ Ø´Ø±Ø· Ù¾Ø°ÛŒØ±Ø´ ÛŒØ§ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø¨Ø§Ø´Ù†Ø¯.
4. Ø¯Ø± Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ù‡Ù…Ø§Ù† Ø´Ø±Ú©ØªØŒ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø¨Ø§ÛŒØ¯ Ø¨Ø§ ØªØ·Ø¨ÛŒÙ‚ Ø³Ø§Ø®ØªØ§Ø± Ú¯Ø²Ø§Ø±Ø´ Ø¨Ø§ Template Ù…ØµÙˆØ¨ Ùˆ Ù…Ø­Ø¯ÙˆØ¯Ù‡/Ø§Ù„Ú¯ÙˆÛŒ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø«Ø¨Øªâ€ŒØ´Ø¯Ù‡ Ø§Ù†Ø¬Ø§Ù… Ø´ÙˆØ¯ØŒ Ù†Ù‡ Ø¨Ø§ Ø¬Ø³Øªâ€ŒÙˆØ¬ÙˆÛŒ Border ÛŒØ§ Ø±Ù†Ú¯ Ø¯Ø± Ù‡Ø± workbook. Ù‡Ø±Ú¯ÙˆÙ†Ù‡ Ø¬Ø§Ø¨Ù‡â€ŒØ¬Ø§ÛŒÛŒ Ø±Ø¯ÛŒÙ/Ø³ØªÙˆÙ†ØŒ ØªØºÛŒÛŒØ± Ù†Ø§Ù… Ø´ÛŒØªØŒ Ø§Ø¶Ø§ÙÙ‡/Ø­Ø°Ù Ø¬Ø¯ÙˆÙ„ ÛŒØ§ ØªØºÛŒÛŒØ± Ø³Ø§Ø®ØªØ§Ø± Ø¨Ø§ÛŒØ¯ Ø¨Ø§ Ù‚ÙˆØ§Ø¹Ø¯ ØªØ·Ø¨ÛŒÙ‚ ØµØ±ÛŒØ­ Ùˆ Ø§Ø¹ØªØ¨Ø§Ø±Ø³Ù†Ø¬ÛŒ Ú©Ù†ØªØ±Ù„ Ø´ÙˆØ¯Ø› Ù†Ø¨Ø§ÛŒØ¯ ÙØ±Ø¶ Ø´ÙˆØ¯ Ù…Ø®ØªØµØ§Øª Ù…Ø·Ù„Ù‚ Ù†Ù…ÙˆÙ†Ù‡ Ø¨Ø¯ÙˆÙ† Ø¨Ø±Ø±Ø³ÛŒ Ø¯Ø± ØªÙ…Ø§Ù… Ø¯ÙˆØ±Ù‡â€ŒÙ‡Ø§ Ø«Ø§Ø¨Øª Ù…ÛŒâ€ŒÙ…Ø§Ù†Ø¯.
5. TemplateÙ‡Ø§ Ø¯Ø§Ø¯Ù‡Ù” Ù…Ø±Ø¬Ø¹Ù Ø³Ø§Ø®ØªØ§Ø± Ú¯Ø²Ø§Ø±Ø´â€ŒØ§Ù†Ø¯ Ùˆ Ø¨Ø§ÛŒØ¯ Ù…Ø³ØªÙ‚Ù„ Ø§Ø² Ù…Ø­ØªÙˆØ§ÛŒ Ù…Ø§Ù„ÛŒ Ù‡Ø± ReportVersion Ù†Ú¯Ù‡Ø¯Ø§Ø±ÛŒ Ùˆ version Ø´ÙˆÙ†Ø¯. Ù‡Ø± ØªØºÛŒÛŒØ± Ø§Ù„Ú¯Ùˆ Ø¨Ø§ÛŒØ¯ Ù†Ø³Ø®Ù‡Ù” Ø¬Ø¯ÛŒØ¯ Ø¨Ø³Ø§Ø²Ø¯Ø› ØªÙØ³ÛŒØ± ØªØ§Ø±ÛŒØ®ÛŒ templateÙ‡Ø§ÛŒ Ù‚Ø¨Ù„ÛŒ Ù†Ø¨Ø§ÛŒØ¯ Ø¨ÛŒâ€ŒØµØ¯Ø§ ØªØºÛŒÛŒØ± Ú©Ù†Ø¯.

**ØªÙÚ©ÛŒÚ© Ø¯Ùˆ Ù…Ø±Ø­Ù„Ù‡:**
- **Ù…Ø±Ø­Ù„Ù‡Ù” Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø³Ø§Ø²ÛŒ (ÛŒÚ©â€ŒØ¨Ø§Ø± Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ø´Ø±Ú©Øª/Ù†Ù…ÙˆÙ†Ù‡):** Ø´Ù†Ø§Ø³Ø§ÛŒÛŒ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ùˆ Ø«Ø¨Øª Ø¯Ù‚ÛŒÙ‚ boundsØŒ header Ùˆ sub-table relationships Ø¨Ø§ Ú©Ù…Ú© annotationÙ‡Ø§ÛŒ Ø¨ØµØ±ÛŒ Ù†Ù…ÙˆÙ†Ù‡.
- **Ù…Ø±Ø­Ù„Ù‡Ù” Ø§Ø³ØªØ®Ø±Ø§Ø¬ (Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ú¯Ø²Ø§Ø±Ø´ Ø¨Ø¹Ø¯ÛŒ Ø´Ø±Ú©Øª):** Ø´Ù†Ø§Ø³Ø§ÛŒÛŒ/ØªØ·Ø¨ÛŒÙ‚ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ø¨Ø§ template Ù‡Ù…Ø§Ù† Ø´Ø±Ú©Øª Ùˆ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø¨Ø± Ø§Ø³Ø§Ø³ Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ Ø³Ø§Ø®ØªØ§Ø±ÛŒ Ø«Ø¨Øªâ€ŒØ´Ø¯Ù‡Ø› Border Ùˆ Ø±Ù†Ú¯ØŒ Ø§Ú¯Ø± Ø¯Ø± ÙØ§ÛŒÙ„ Ø¨Ø¹Ø¯ÛŒ ÙˆØ¬ÙˆØ¯ Ù†Ø¯Ø§Ø´ØªÙ†Ø¯ØŒ Ù…Ø§Ù†Ø¹ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ù†ÛŒØ³ØªÙ†Ø¯.

**Ø§Ø«Ø± Ø¨Ø± Ú©Ø§Ø± Ø¬Ø§Ø±ÛŒ:** heuristicÙ‡Ø§ÛŒ Ø¹Ù…ÙˆÙ…ÛŒ Ù‚Ø¨Ù„ÛŒ Ø¨Ø±Ø§ÛŒ Ø­Ø¯Ø³â€ŒØ²Ø¯Ù† Ù…Ø±Ø²Ù‡Ø§ (blank bandsØŒ row classesØŒ Jaccard Ùˆ compound signature) Ù…Ø³ÛŒØ± Ø§ØµÙ„ÛŒ Ø­Ù„ Ù…Ø³Ø¦Ù„Ù‡ Ù†ÛŒØ³ØªÙ†Ø¯. Ø¢Ù†â€ŒÙ‡Ø§ Ù†Ø¨Ø§ÛŒØ¯ Ø¨Ø±Ø§ÛŒ Ø¬Ø§ÛŒÚ¯Ø²ÛŒÙ†ÛŒ template ÛŒØ§ split Ø®ÙˆØ¯Ú©Ø§Ø± Ø¯Ø± Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ø¨Ù‡ Ú©Ø§Ø± Ø±ÙˆÙ†Ø¯. Task 033 Ø¨Ø§ÛŒØ¯ Ø§Ø² Â«visual table-region detection Ø¹Ù…ÙˆÙ…ÛŒÂ» Ø¨Ù‡ Â«Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ùˆ Ø«Ø¨Øª Company Table Layout Template Ø§Ø² workbook Ù†Ù…ÙˆÙ†Ù‡ØŒ Ø³Ù¾Ø³ Ø·Ø±Ø§Ø­ÛŒ template-based matchingÂ» Ø¨Ø§Ø²ØªØ¹Ø±ÛŒÙ Ø´ÙˆØ¯. ÙˆØ¶Ø¹ÛŒØª PARTIAL Ø¨Ø§Ù‚ÛŒ Ù…ÛŒâ€ŒÙ…Ø§Ù†Ø¯Ø› Ø§Ø¨ØªØ¯Ø§ Ø¨Ø§ÛŒØ¯ Ù…Ø¯Ù„ Ø¯Ù‚ÛŒÙ‚ template Ùˆ Ù‚ÙˆØ§Ø¹Ø¯ ØªØ·Ø¨ÛŒÙ‚ Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ù…Ø´Ø®Øµ Ø´ÙˆØ¯ Ùˆ Ø³Ù¾Ø³ Ø¨Ø§ ÛŒÚ© Ø´Ø±Ú©Øª/Ù†Ù…ÙˆÙ†Ù‡ end-to-end Ø§Ø¹ØªØ¨Ø§Ø±Ø³Ù†Ø¬ÛŒ Ú¯Ø±Ø¯Ø¯.

**Ø¯Ø§Ù…Ù†Ù‡Ù” ÙØ¹Ù„ÛŒ:** Ù…Ø§Ù„Ú© Ú¯ÙØªÙ‡ Ø§Ø³Øª `parsian_periodic.xlsx` Ù†Ù…ÙˆÙ†Ù‡Ù” Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø´Ø¯Ù‡Ù” ÙØ¹Ù„ÛŒ Ø§Ø³Øª. Ø§ÛŒÙ† Ø«Ø¨ØªØŒ ØªØµÙ…ÛŒÙ… Ù…Ø¹Ù…Ø§Ø±ÛŒ Ø±Ø§ Ù…Ø³ØªÙ†Ø¯ Ù…ÛŒâ€ŒÚ©Ù†Ø¯Ø› Ø¯Ø³ØªÛŒØ§Ø± ÙØ§ÛŒÙ„ XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯Ù‡ØŒ Ù…Ø­Ø¯ÙˆØ¯Ù‡â€ŒÙ‡Ø§ÛŒ ÙˆØ§Ù‚Ø¹ÛŒ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ø±Ø§ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ù†Ú©Ø±Ø¯Ù‡ Ùˆ ØªØ³Øª Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª. Ù‡Ù…Ú†Ù†ÛŒÙ† Ù‡Ù†ÙˆØ² ØªØ£ÛŒÛŒØ¯ Ù†Ø´Ø¯Ù‡ Ú©Ù‡ Ù…Ø®ØªØµØ§Øª Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ø¨ÛŒÙ† Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø²Ù…Ø§Ù†ÛŒ Ù‡Ù…Ø§Ù† Ø´Ø±Ú©Øª Ø«Ø§Ø¨Øª Ø§Ø³Øª ÛŒØ§ Ù…Ù…Ú©Ù† Ø§Ø³Øª Ø¬Ø§Ø¨Ù‡â€ŒØ¬Ø§ Ø´ÙˆÙ†Ø¯Ø› Ø§ÛŒÙ† Ù…ÙˆØ¶ÙˆØ¹ Ø¨Ø§ÛŒØ¯ Ù‡Ù†Ú¯Ø§Ù… Ø·Ø±Ø§Ø­ÛŒ matcher Ø¨Ø§ Ø´ÙˆØ§Ù‡Ø¯ Ù†Ù…ÙˆÙ†Ù‡ Ùˆ Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¯ÛŒÚ¯Ø± ØªØ¹ÛŒÛŒÙ† Ø´ÙˆØ¯.


### 8.25 Ù†ØªÛŒØ¬Ù‡Ù” Cheshmeh Ùˆ Ø¨Ø§Ø²Ú¯Ø´Øª Ø§Ø² heuristic Ø¨Ù‡ Template â€” 2026-11-16

Ù…Ø§Ù„Ú© transcript Ø§Ø¬Ø±Ø§ÛŒ Ù…Ø³ØªÙ‚Ù„ `excel_table_boundary_signature_audit.py` Ø±ÙˆÛŒ `cheshme.xlsx` Ø±Ø§ Ø¯Ø± `reply.md` Ù‚Ø±Ø§Ø± Ø¯Ø§Ø¯ (blob SHA `9bdd1cb5bd25f7a165e919b92234819b78efe69a`). Reader ÙØ§ÛŒÙ„ Ø±Ø§ Ù¾Ø°ÛŒØ±ÙØªØ› worksheet Ø¨Ø§ used range Ø¨Ø±Ø§Ø¨Ø± `A1:V222` Ø¯Ø§Ø±Ø§ÛŒ 10 all-text band Ø¨ÙˆØ¯. ÙÙ‚Ø· band Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ 138â€“139 Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† `COMPOUND_CANDIDATE` Ú¯Ø²Ø§Ø±Ø´ Ø´Ø¯Ø› 9 band Ø¯ÛŒÚ¯Ø± `NO_MATCH` Ø¨ÙˆØ¯Ù†Ø¯. HeaderÙ‡Ø§ÛŒ Ù†Ù…ÙˆÙ†Ù‡ Ø¯Ø± Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ 9â€“10ØŒ 44â€“45ØŒ 77ØŒ 94ØŒ 107â€“109ØŒ 130ØŒ 160â€“161 Ùˆ 194â€“196 Ø¹Ù…Ø¯ØªØ§Ù‹ Ø¨Ø§ signature Ø´Ù†Ø§Ø³Ø§ÛŒÛŒ Ù†Ø´Ø¯Ù†Ø¯. Ø§ÛŒÙ† Ù†ØªÛŒØ¬Ù‡ØŒ Ø¨Ù‡â€ŒÙ‡Ù…Ø±Ø§Ù‡ false negativeÙ‡Ø§ÛŒ Parsian Ùˆ subsectionÙ‡Ø§ÛŒ Ø¯Ø§Ø®Ù„ÛŒ Ø«Ø¨Øªâ€ŒØ´Ø¯Ù‡ Ø¯Ø± Ø¨Ø®Ø´ 8.22ØŒ Ø§Ø³ØªÙØ§Ø¯Ù‡ Ø§Ø² compound signature ÛŒØ§ Ø³Ø§ÛŒØ± heuristicÙ‡Ø§ÛŒ Ø±Ø¯ÛŒÙÛŒ Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Ø§Ù„Ú¯ÙˆØ±ÛŒØªÙ… Ù…Ø±Ø²Ø¨Ù†Ø¯ÛŒ Ø±Ø§ Ù…Ù†ØªÙÛŒ Ù…ÛŒâ€ŒÚ©Ù†Ø¯. Ø§Ø² Ø§ÛŒÙ† Ù¾Ø³ Ø§ÛŒÙ† Ù…Ù…ÛŒØ²ÛŒâ€ŒÙ‡Ø§ ØµØ±ÙØ§Ù‹ Ø³Ø§Ø¨Ù‚Ù‡Ù” ØªØ­Ù‚ÛŒÙ‚â€ŒØ§Ù†Ø¯ Ùˆ Ù†Ø¨Ø§ÛŒØ¯ Ù…Ø³ÛŒØ± Ù¾ÛŒØ§Ø¯Ù‡â€ŒØ³Ø§Ø²ÛŒ Ø¨Ø§Ø´Ù†Ø¯.

**Ù…Ø¹Ù…Ø§Ø±ÛŒ Ù…ØµÙˆØ¨ Ù…Ø§Ù„Ú© (ØªØ£Ú©ÛŒØ¯):** ÛŒÚ© workbook Ù†Ù…ÙˆÙ†Ù‡ Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ø´Ø±Ú©Øª Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯ Ù…ÛŒâ€ŒØ´ÙˆØ¯Ø› Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ø¯Ù‚ÛŒÙ‚ Ù‡Ù…Ù‡Ù” Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ø¯Ø± Ù‡Ù…Ø§Ù† Ù†Ù…ÙˆÙ†Ù‡ Ø¨Ø§ annotation Ø¨ØµØ±ÛŒ Ù…Ø´Ø®Øµ Ùˆ Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Company Table Layout Template Ù†Ø³Ø®Ù‡â€ŒØ¨Ù†Ø¯ÛŒâ€ŒØ´Ø¯Ù‡ Ø«Ø¨Øª Ù…ÛŒâ€ŒØ´ÙˆØ¯. Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ù‡Ù…Ø§Ù† Ø´Ø±Ú©Øª Ø¨Ø§ Template ØªØ·Ø¨ÛŒÙ‚ Ø¯Ø§Ø¯Ù‡ Ø´Ø¯Ù‡ Ùˆ Ø¨Ø± Ø§Ø³Ø§Ø³ Ù…Ø­Ø¯ÙˆØ¯Ù‡/Ø³Ø§Ø®ØªØ§Ø± ØªØ¹Ø±ÛŒÙâ€ŒØ´Ø¯Ù‡ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯. Border Ùˆ Ø±Ù†Ú¯ Ø¯Ø± ÙØ§ÛŒÙ„â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ù†Ù‡ Ù„Ø§Ø²Ù…â€ŒØ§Ù†Ø¯ Ùˆ Ù†Ù‡ Ù…Ø¹ÛŒØ§Ø± Ø§Ø³ØªØ®Ø±Ø§Ø¬.

**Ù¾Ø§Ú©â€ŒØ³Ø§Ø²ÛŒ Ú©Ø¯ Ùˆ ÙØ§ÛŒÙ„â€ŒÙ‡Ø§ÛŒ Ù…ÙˆÙ‚Øª:** Ø§Ø¨Ø²Ø§Ø±Ù‡Ø§ÛŒ Ù…ÙˆÙ‚Øª Ù…Ù…ÛŒØ²ÛŒ Ø²ÛŒØ± Ø§Ø² `src/scripts` Ø­Ø°Ù Ø´Ø¯Ù†Ø¯:
- `excel_table_boundary_audit.py`
- `excel_table_boundary_signature_audit.py`
- `excel_table_detector_review.py`
- `excel_table_header_band_audit.py`
- `excel_table_header_transition_audit.py`
- `excel_table_row_pattern_audit.py`
- `excel_table_targeted_row_audit.py`

Ù‡Ù…Ú†Ù†ÛŒÙ† `src/ingestion/excel/table_detector.py` Ùˆ `src/tests/test_excel_table_detector.py` Ø­Ø°Ù Ø´Ø¯Ù†Ø¯Ø› Ø§ÛŒÙ† detector Ù…Ø¨ØªÙ†ÛŒ Ø¨Ø± blank-band heuristic Ø¨Ø§ Ù…Ø¹Ù…Ø§Ø±ÛŒ Ù…ØµÙˆØ¨ template-based Ù‡Ù…â€ŒØ±Ø§Ø³ØªØ§ Ù†Ø¨ÙˆØ¯ Ùˆ Ù‡ÛŒÚ† Ø§Ø±Ø¬Ø§Ø¹ Ú©Ø¯ÛŒ Ø¨Ù‡ ØªØ§Ø¨Ø¹ Ø¢Ù† Ø¯Ø± Ø¬Ø³Øªâ€ŒÙˆØ¬ÙˆÛŒ Ù…Ø®Ø²Ù† ÛŒØ§ÙØª Ù†Ø´Ø¯. Ø³Ø§ÛŒØ± ÙØ§ÛŒÙ„â€ŒÙ‡Ø§ÛŒ ingestion Ø§ØµÙ„ÛŒ Ø­Ø°Ù Ù†Ø´Ø¯Ù†Ø¯.

**ÙˆØ¶Ø¹ÛŒØª ØªØºÛŒÛŒØ±Ø§Øª Ø¯Ø± Ú©Ø¯ Ø§ØµÙ„ÛŒ (Ø´ÙØ§Ùâ€ŒØ³Ø§Ø²ÛŒ):**
- `src/ingestion/excel/reader.py` Ùˆ `dto.py` ØªØºÛŒÛŒØ±Ø§Øª Ø§ØµÙ„ÛŒ Ø¯Ø§Ø±Ù†Ø¯. Ù¾Ø°ÛŒØ±Ø´ Ùˆ Ù†Ú¯Ù‡Ø¯Ø§Ø±ÛŒ native literal numeric values Ø¨Ø®Ø´ÛŒ Ø§Ø² Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ Ù…ØµÙˆØ¨ Excel Ø§Ø³Øª Ùˆ Ø­ÙØ¸ Ù…ÛŒâ€ŒØ´ÙˆØ¯.
- Ø´ÙˆØ§Ù‡Ø¯ Ù‚Ø§Ù„Ø¨â€ŒØ¨Ù†Ø¯ÛŒ Ø§Ø¶Ø§ÙÙ‡â€ŒØ´Ø¯Ù‡ Ø¨Ù‡ `CellObservation` Ø´Ø§Ù…Ù„ `border_top/bottom/left/right`ØŒ `fill_type` Ùˆ `font_bold` Ø§Ø³ØªØ› Reader Ø§ÛŒÙ† Ø´ÙˆØ§Ù‡Ø¯ Ø±Ø§ Ø¨Ø±Ø§ÛŒ Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ populated Ùˆ Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ blank Ø¯Ø§Ø±Ø§ÛŒ style Ø­ÙØ¸ Ù…ÛŒâ€ŒÚ©Ù†Ø¯. `style_id` Ø§Ø² Ù‚Ø¨Ù„ ÙˆØ¬ÙˆØ¯ Ø¯Ø§Ø´Øª.
- Ø±Ù†Ú¯ ÙˆØ§Ù‚Ø¹ÛŒ Font Ùˆ Fill Ù‡Ù†ÙˆØ² Ø¯Ø± DTO/Reader Ø«Ø¨Øª Ù†Ù…ÛŒâ€ŒØ´ÙˆØ¯Ø› Ø¨Ø±Ø§ÛŒ Ø®ÙˆØ§Ù†Ø¯Ù† annotationÙ‡Ø§ÛŒ Ù‚Ø±Ù…Ø²/Ø¢Ø¨ÛŒ/Ø³Ø¨Ø² Ø¨Ø§ÛŒØ¯ Ø§ÛŒÙ† Ù‚Ø§Ø¨Ù„ÛŒØª Ø¯Ø± Ú¯Ø§Ù… Ø§Ø¨Ø²Ø§Ø± Ø§Ø³ØªØ®Ø±Ø§Ø¬ Template ØªÚ©Ù…ÛŒÙ„ Ø´ÙˆØ¯. Ø§ÛŒÙ† metadata ÙÙ‚Ø· Ø¨Ø±Ø§ÛŒ Ø§Ø³ØªØ§Ù†Ø¯Ø§Ø±Ø¯Ø³Ø§Ø²ÛŒ Ù†Ù…ÙˆÙ†Ù‡ Ù…ØµØ±Ù Ù…ÛŒâ€ŒØ´ÙˆØ¯ØŒ Ù†Ù‡ Ø¨Ø±Ø§ÛŒ extraction Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ.
- `table_detector.py` Ùˆ ØªØ³Øª Ø¢Ù† Ø­Ø°Ù Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯Ø› ØªØ³Øªâ€ŒÙ‡Ø§ÛŒ DTO Ùˆ Reader Ø­ÙØ¸ Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯. Ø¯Ø³ØªÛŒØ§Ø± Ù‡ÛŒÚ† ØªØ³ØªÛŒ Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª.

**Ú¯Ø§Ù… Ø¨Ø¹Ø¯ÛŒ Ø§Ø¬Ø±Ø§ÛŒÛŒ:** Ù¾ÛŒØ´ Ø§Ø² matcherØŒ Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ Template Ø¨Ø§ÛŒØ¯ Ù…Ø´Ø®Øµ Ùˆ Ù¾ÛŒØ§Ø¯Ù‡â€ŒØ³Ø§Ø²ÛŒ Ø´ÙˆØ¯: Ø´Ù†Ø§Ø³Ù‡Ù” Ù¾Ø§ÛŒØ¯Ø§Ø± Ø´Ø±Ú©Øª Ùˆ report-templateØŒ Ù†Ø³Ø®Ù‡Ù” immutableØŒ worksheet identityØŒ table ID/nameØŒ exact source boundsØŒ header bounds/levelsØŒ sub-table bounds Ùˆ parent-child relationØŒ Ùˆ fingerprint Ø³Ø§Ø®ØªØ§Ø±ÛŒ Ù„Ø§Ø²Ù… Ø¨Ø±Ø§ÛŒ Ú©Ù†ØªØ±Ù„ ØªØºÛŒÛŒØ±Ø§Øª. Ø³Ù¾Ø³ Ø§Ø¨Ø²Ø§Ø± one-time annotation reader Ø¨Ø§ÛŒØ¯ Ø¯Ø± workbook Ù†Ù…ÙˆÙ†Ù‡ØŒ table name Ù‚Ø±Ù…Ø²ØŒ header Ø¢Ø¨ÛŒØŒ sub-table name Ø³Ø¨Ø² Ùˆ thick outside border Ø±Ø§ Ø¨Ø®ÙˆØ§Ù†Ø¯ Ùˆ Ù…Ø­Ø¯ÙˆØ¯Ù‡â€ŒÙ‡Ø§ Ø±Ø§ Ø¨Ù‡ ÛŒÚ© Template Ù‚Ø§Ø¨Ù„ Ø¨Ø§Ø²Ø¨ÛŒÙ†ÛŒ ØªØ¨Ø¯ÛŒÙ„ Ú©Ù†Ø¯. Ù¾Ø³ Ø§Ø² ØªØ£ÛŒÛŒØ¯ bounds ÙˆØ§Ù‚Ø¹ÛŒ ParsianØŒ matcher Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ù‡Ù…Ø§Ù† Ø´Ø±Ú©Øª Ø¬Ø¯Ø§Ú¯Ø§Ù†Ù‡ Ø·Ø±Ø§Ø­ÛŒ Ù…ÛŒâ€ŒØ´ÙˆØ¯. Ù…Ø®ØªØµØ§Øª Ù…Ø·Ù„Ù‚ Ù†Ù…ÙˆÙ†Ù‡ Ù†Ø¨Ø§ÛŒØ¯ Ø¨Ø¯ÙˆÙ† Ø´ÙˆØ§Ù‡Ø¯ Ø«Ø¨Ø§ØªØŒ Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Ù…Ø®ØªØµØ§Øª Ø«Ø§Ø¨Øª ØªÙ…Ø§Ù… Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ ÙØ±Ø¶ Ø´ÙˆØ¯.

Task 033 Ù‡Ù…Ú†Ù†Ø§Ù† PARTIAL Ø§Ø³Øª. Ø¯Ø³ØªÛŒØ§Ø± ÙÙ‚Ø· transcript Ù…ÙˆØ¬ÙˆØ¯ Ø¯Ø± `reply.md` Ø±Ø§ Ø¨Ø±Ø±Ø³ÛŒ Ú©Ø±Ø¯Ù‡Ø› XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯Ù‡ Ùˆ ØªØ³Øª Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª. Ø¨Ø®Ø´ 8.24 Ù…Ø±Ø¬Ø¹ ØªØµÙ…ÛŒÙ… Ù…Ø¹Ù…Ø§Ø±ÛŒ Ø§Ø³ØªØ› Ø§ÛŒÙ† Ø¨Ø®Ø´ Ù†ØªÛŒØ¬Ù‡Ù” CheshmehØŒ Ù¾Ø§Ú©â€ŒØ³Ø§Ø²ÛŒ Ùˆ ÙˆØ¶Ø¹ÛŒØª Ø¯Ù‚ÛŒÙ‚ Ú©Ø¯ Ø±Ø§ ØªÚ©Ù…ÛŒÙ„ Ù…ÛŒâ€ŒÚ©Ù†Ø¯.


### 8.26 Ú¯Ø§Ù… Ø¨Ø¹Ø¯ÛŒ: Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ Template Ø´Ø±Ú©Øª/Ù†ÙˆØ¹ Ú¯Ø²Ø§Ø±Ø´ â€” 2026-11-16

Ø³Ù†Ø¯ Ø·Ø±Ø§Ø­ÛŒ Ø§ÙˆÙ„ÛŒÙ‡Ù” `database/reports/COMPANY_TABLE_LAYOUT_TEMPLATE_SPEC.md` Ø§ÛŒØ¬Ø§Ø¯ Ø´Ø¯. Ú©Ù„ÛŒØ¯ Ù…Ù†Ø·Ù‚ÛŒ Template Ø¨Ù‡â€ŒØµÙˆØ±Øª Ø´Ø±Ú©Øª + Ù†ÙˆØ¹/Ø®Ø§Ù†ÙˆØ§Ø¯Ù‡Ù” Ú¯Ø²Ø§Ø±Ø´ ØªØ¹Ø±ÛŒÙ Ø´Ø¯Ù‡ Ø§Ø³ØªØ› Ù‡Ø± Ù†Ø³Ø®Ù‡ immutable Ø§Ø³Øª Ùˆ Ø´Ø§Ù…Ù„ Ù‡ÙˆÛŒØª worksheetÙ‡Ø§ØŒ table ID/nameØŒ bounds Ø¯Ù‚ÛŒÙ‚ Ù†Ù…ÙˆÙ†Ù‡ØŒ Ø³Ù„ÙˆÙ„ Ù†Ø§Ù… Ø¬Ø¯ÙˆÙ„ØŒ header bounds/levelsØŒ body/footer Ø¯Ø± ØµÙˆØ±Øª Ù†ÛŒØ§Ø²ØŒ sub-tableÙ‡Ø§ Ùˆ Ø±Ø§Ø¨Ø·Ù‡Ù” parent-childØŒ ØªØ±ØªÛŒØ¨ Ùˆ fingerprint Ø³Ø§Ø®ØªØ§Ø±ÛŒ Ø®ÙˆØ§Ù‡Ø¯ Ø¨ÙˆØ¯.

Ø§ÛŒÙ† Ø³Ù†Ø¯ Ù‡Ù…Ú†Ù†ÛŒÙ† ØªÙÚ©ÛŒÚ© Ø±Ø§ ØªØ«Ø¨ÛŒØª Ù…ÛŒâ€ŒÚ©Ù†Ø¯: annotationÙ‡Ø§ÛŒ Ù‚Ø±Ù…Ø²/Ø¢Ø¨ÛŒ/Ø³Ø¨Ø² Ùˆ thick outside border ÙÙ‚Ø· Ø¨Ø±Ø§ÛŒ authoring/validation ÛŒÚ©â€ŒØ¨Ø§Ø±Ù‡Ù” Ù†Ù…ÙˆÙ†Ù‡ Ø§Ø³ØªÙØ§Ø¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯Ø› Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ø¨Ø§ Template ØªØ·Ø¨ÛŒÙ‚ Ø¯Ø§Ø¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯ Ùˆ Ø¨Ù‡ Ù‡Ù…Ø§Ù† formatting Ù†ÛŒØ§Ø² Ù†Ø¯Ø§Ø±Ù†Ø¯. Matcher Ø¨Ø§ÛŒØ¯ deterministic Ø¨Ø§Ø´Ø¯Ø› missing/duplicate/ambiguous ÛŒØ§ ØªØºÛŒÛŒØ± Ø³Ø§Ø®ØªØ§Ø±ÛŒ ØªØ£ÛŒÛŒØ¯Ù†Ø´Ø¯Ù‡ Ø¨Ø§Ø¹Ø« ØªÙˆÙ‚Ù Ùˆ Ø±Ø¯ Ú©Ù„ Ú¯Ø²Ø§Ø±Ø´ Ù…ÛŒâ€ŒØ´ÙˆØ¯ØŒ Ù†Ù‡ fuzzy matching ÛŒØ§ ingestion Ø¬Ø²Ø¦ÛŒ.

**ØªØµÙ…ÛŒÙ…â€ŒÙ‡Ø§ÛŒ Ø¨Ø§Ø² Ú©Ù‡ Ø¨Ø§ÛŒØ¯ Ø¨Ø§ Ø´ÙˆØ§Ù‡Ø¯ Ù†Ù…ÙˆÙ†Ù‡ Ù¾Ø§Ø³Ø® Ø¯Ø§Ø¯Ù‡ Ø´ÙˆÙ†Ø¯:** Ø«Ø¨Ø§Øª Ù†Ø§Ù…/ØªØ±ØªÛŒØ¨ worksheetØŒ Ø«Ø¨Ø§Øª ÛŒØ§ Ø¬Ø§Ø¨Ù‡â€ŒØ¬Ø§ÛŒÛŒ Ù…Ø®ØªØµØ§Øª Ù…Ø·Ù„Ù‚ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ø¯Ø± Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒØŒ Ù…Ø¯Ù„â€ŒØ³Ø§Ø²ÛŒ Ø¯Ù‚ÛŒÙ‚ offset Ø³Ù„ÙˆÙ„ table nameØŒ bounds header/body/footerØŒ Ùˆ Ù…Ø­Ù„ Ø°Ø®ÛŒØ±Ù‡â€ŒØ³Ø§Ø²ÛŒ/versioning Template. Ø§ÛŒÙ† Ù…ÙˆØ§Ø±Ø¯ Ù‡Ù†ÙˆØ² Ù¾ÛŒØ§Ø¯Ù‡â€ŒØ³Ø§Ø²ÛŒ Ù†Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯.

Ú¯Ø§Ù… Ø§Ø¬Ø±Ø§ÛŒÛŒ Ø¨Ø¹Ø¯ÛŒ: ØªÙˆØ³Ø¹Ù‡Ù” Ø§Ø¨Ø²Ø§Ø± one-time annotation reader Ø¨Ø±Ø§ÛŒ workbook Ù†Ù…ÙˆÙ†Ù‡Ù” Parsian. Reader Ø¨Ø§ÛŒØ¯ font/fill color Ø±Ø§ Ø¨Ø§ Ø­ÙØ¸ Ù†ÙˆØ¹ Ø±Ù†Ú¯ (RGB/indexed/theme) Ùˆ Border side styles Ø±Ø§ Ø¨Ø±Ø§ÛŒ Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ populated Ùˆ styled blank Ú¯Ø²Ø§Ø±Ø´ Ú©Ù†Ø¯Ø› Ø³Ù¾Ø³ Ø¨Ø§ Ù‚ÙˆØ§Ø¹Ø¯ Ø±Ù†Ú¯ÛŒ Ùˆ thick outside borderØŒ Ù¾ÛŒØ´Ù†Ù‡Ø§Ø¯ bounds/table-name/header/sub-table Ø¨Ø³Ø§Ø²Ø¯ ØªØ§ Ù…Ø§Ù„Ú© Ø¨ØªÙˆØ§Ù†Ø¯ Ø¢Ù†â€ŒÙ‡Ø§ Ø±Ø§ ØªØ£ÛŒÛŒØ¯ Ú©Ù†Ø¯. Ø¨Ø¹Ø¯ Ø§Ø² ØªØ£ÛŒÛŒØ¯ØŒ bounds Ø¨Ù‡ Template Ù†Ø³Ø®Ù‡â€ŒØ¯Ø§Ø± ØªØ¨Ø¯ÛŒÙ„ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯. Ø¨Ø±Ø§ÛŒ runtime matcher Ø¨Ø§ÛŒØ¯ ÛŒÚ© Ú¯Ø²Ø§Ø±Ø´ Ø¯ÙˆØ±Ù‡â€ŒØ§ÛŒ Ø¯ÛŒÚ¯Ø± Ø§Ø² Ù‡Ù…Ø§Ù† Ø´Ø±Ú©Øª Ù…Ù‚Ø§ÛŒØ³Ù‡ Ø´ÙˆØ¯ ØªØ§ Ù…ÛŒØ²Ø§Ù† drift Ù…Ø®ØªØµØ§Øª Ù…Ø¹Ù„ÙˆÙ… Ú¯Ø±Ø¯Ø¯.

Task 033 PARTIAL Ø§Ø³ØªØ› Ù‡Ù†ÙˆØ² bounds ÙˆØ§Ù‚Ø¹ÛŒ Parsian Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ù†Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯. Ø¯Ø³ØªÛŒØ§Ø± ØªØ³Øª Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ù‡ Ùˆ XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª.


### 8.27 Ø§Ø¨Ø²Ø§Ø± Ù¾Ø§ÛŒØ¯Ø§Ø± Ù…Ù…ÛŒØ²ÛŒ Annotation Ù†Ù…ÙˆÙ†Ù‡ â€” 2026-11-16

Ø§Ø¨Ø²Ø§Ø± `src/scripts/excel_template_annotation_audit.py` Ø§Ø¶Ø§ÙÙ‡ Ø´Ø¯ (read-only Ùˆ Ù…Ø®ØµÙˆØµ Ù…Ø±Ø­Ù„Ù‡Ù” authoring Ù†Ù…ÙˆÙ†Ù‡ØŒ Ù†Ù‡ runtime extraction). Ø§Ø¨Ø²Ø§Ø± Ø§Ø¨ØªØ¯Ø§ workbook Ø±Ø§ Ø¨Ø§ Reader Ø§ØµÙ„ÛŒ Ø§Ø¹ØªØ¨Ø§Ø±Ø³Ù†Ø¬ÛŒ Ù…ÛŒâ€ŒÚ©Ù†Ø¯ Ùˆ Ø³Ù¾Ø³ Ø¨Ø§ openpyxl Ù…ÙˆØ§Ø±Ø¯ Ø²ÛŒØ± Ø±Ø§ Ú¯Ø²Ø§Ø±Ø´ Ù…ÛŒâ€ŒØ¯Ù‡Ø¯:
- Ù…Ø³ØªØ·ÛŒÙ„â€ŒÙ‡Ø§ÛŒÛŒ Ú©Ù‡ Ù‡Ø± Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ Ú©Ø§Ù…Ù„ Ø¢Ù†â€ŒÙ‡Ø§ Ø§Ø² Border style Ø¨Ø±Ø§Ø¨Ø± `thick` ØªØ´Ú©ÛŒÙ„ Ø´Ø¯Ù‡ Ø¨Ø§Ø´Ø¯Ø›
- Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø¯Ø§Ø±Ø§ÛŒ Ø±Ù†Ú¯ ØºÛŒØ±Ù¾ÛŒØ´â€ŒÙØ±Ø¶ Font/Fill Ø¨Ø§ Ø­ÙØ¸ Ù†ÙˆØ¹ Ùˆ Ù…Ù‚Ø¯Ø§Ø± Ø®Ø§Ù… RGB/indexed/theme/tintØ›
- Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø¯Ø§Ø±Ø§ÛŒ thick border Ùˆ Ø¶Ù„Ø¹ Ù…Ø±Ø¨ÙˆØ·Ø›
- ØªÙ…Ø§Ù… merged ranges Ù‡Ø± worksheetØ›
- worksheet bounds Ùˆ SHA-256 Ù…Ù†Ø¨Ø¹.

Ø§Ø¨Ø²Ø§Ø± Ù‡ÛŒÚ† workbook Ø±Ø§ ØªØºÛŒÛŒØ± Ù†Ù…ÛŒâ€ŒØ¯Ù‡Ø¯ØŒ Ø±Ù†Ú¯ Ø±Ø§ Ø¨Ù‡ Ù‚Ø±Ù…Ø²/Ø¢Ø¨ÛŒ/Ø³Ø¨Ø² ØªØ¨Ø¯ÛŒÙ„ ÛŒØ§ ØªÙØ³ÛŒØ± Ù†Ù…ÛŒâ€ŒÚ©Ù†Ø¯ØŒ Ùˆ Ù…Ø³ØªØ·ÛŒÙ„â€ŒÙ‡Ø§ÛŒ Ú¯Ø²Ø§Ø±Ø´â€ŒØ´Ø¯Ù‡ Ø±Ø§ Ø¨Ø¯ÙˆÙ† Ø¨Ø§Ø²Ø¨ÛŒÙ†ÛŒ Ù…Ø§Ù„Ú© Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† Ø¬Ø¯ÙˆÙ„ Ù‚Ø·Ø¹ÛŒ Ø«Ø¨Øª Ù†Ù…ÛŒâ€ŒÚ©Ù†Ø¯. Ù…Ø³ØªØ·ÛŒÙ„â€ŒÙ‡Ø§ÛŒ thick ÙÙ‚Ø· Ù¾ÛŒØ´Ù†Ù‡Ø§Ø¯ Ù…Ø±Ø² Ù‡Ø³ØªÙ†Ø¯Ø› Ø±Ù†Ú¯â€ŒÙ‡Ø§ Ù†ÛŒØ² Ø¨Ù‡â€ŒØµÙˆØ±Øª metadata Ø®Ø§Ù… Ø§Ø±Ø§Ø¦Ù‡ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯ ØªØ§ Ù†Ù‚Ø´ table name/header/sub-table Ø¨Ø§ Ø´ÙˆØ§Ù‡Ø¯ Ùˆ ØªØ£ÛŒÛŒØ¯ Ù…Ø´Ø®Øµ Ø´ÙˆØ¯.

ÙØ±Ù…Ø§Ù† Ø§Ø¬Ø±Ø§ÛŒ Ù…Ø§Ù„Ú© Ø¯Ø± PowerShell:
```powershell
Start-Transcript -Path "D:\Winprojects\analyzer\template_annotation_audit_parsian.txt" -Force
python src/scripts/excel_template_annotation_audit.py --max-color-cells 2000 excel/parsian_periodic.xlsx
Stop-Transcript
```
Transcript Ú©Ø§Ù…Ù„ Ø¨Ø§ÛŒØ¯ Ø¯Ø± `reply.md` Ø«Ø¨Øª Ø´ÙˆØ¯. Ø®Ø±ÙˆØ¬ÛŒ Ø¢Ù† Ù…Ø¨Ù†Ø§ÛŒ Ø§Ø³ØªØ®Ø±Ø§Ø¬ bounds Ùˆ Ø³Ø§Ø®Øª Ø§ÙˆÙ„ÛŒÙ† Company Table Layout Template Ø®ÙˆØ§Ù‡Ø¯ Ø¨ÙˆØ¯.

Ø§ÛŒÙ† Ø§Ø¨Ø²Ø§Ø± Ù¾Ø³ Ø§Ø² Ø§ÛŒØ¬Ø§Ø¯ Ø§Ø² Ù†Ø¸Ø± Ù…Ø­ØªÙˆØ§ Ø¯Ø± GitHub Ø¨Ø§Ø²Ø®ÙˆØ§Ù†ÛŒ Ø´Ø¯Ø› Ø¯Ø³ØªÛŒØ§Ø± ØªØ³Øª ÛŒØ§ Ø§Ø¬Ø±Ø§ÛŒ Ù…Ø­Ù„ÛŒ Ø§Ù†Ø¬Ø§Ù… Ù†Ø¯Ø§Ø¯Ù‡ Ùˆ XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª. Task 033 PARTIAL Ø¨Ø§Ù‚ÛŒ Ø§Ø³Øª.


### 8.28 Ù†ØªÛŒØ¬Ù‡Ù” Ø§ÙˆÙ„ÛŒÙ† Ù…Ù…ÛŒØ²ÛŒ annotation Ø¯Ø± Parsian â€” 2026-11-16

Ù…Ø§Ù„Ú© ÙØ±Ù…Ø§Ù† Ø²ÛŒØ± Ø±Ø§ Ø§Ø¬Ø±Ø§ Ùˆ transcript Ø±Ø§ Ø¯Ø± `reply.md` Ø«Ø¨Øª Ú©Ø±Ø¯:
```powershell
python src/scripts/excel_template_annotation_audit.py --max-color-cells 2000 excel/parsian_periodic.xlsx
```
Reader Ø§Ø¬Ø±Ø§ÛŒ workbook Ø±Ø§ Ø¨Ø¯ÙˆÙ† Ú¯Ø²Ø§Ø±Ø´ rejection Ø®Ø§ØªÙ…Ù‡ Ø¯Ø§Ø¯Ø› transcript Ø¯Ø§Ø±Ø§ÛŒ traceback ÛŒØ§ Ø®Ø·Ø§ÛŒ Ø§Ø¬Ø±Ø§ÛŒÛŒ Ù†ÛŒØ³Øª. Ø¨Ø§ Ø§ÛŒÙ† Ø­Ø§Ù„ØŒ transcript Ø¯Ø± Ø§Ø¨ØªØ¯Ø§ÛŒ Ø®Ø±ÙˆØ¬ÛŒ Ø´ÛŒØª Ø§ÙˆÙ„ Ø§Ø² Ù…ÛŒØ§Ù†Ù‡Ù” Ø±Ú©ÙˆØ±Ø¯Ù‡Ø§ÛŒ Ø³Ù„ÙˆÙ„ÛŒ Ø´Ø±ÙˆØ¹ Ù…ÛŒâ€ŒØ´ÙˆØ¯ Ùˆ Ø¨Ø®Ø´ Ø§Ø¨ØªØ¯Ø§ÛŒÛŒ Ø¢Ù† (Ø§Ø² Ø¬Ù…Ù„Ù‡ metadata Ú©Ø§Ù…Ù„ Ø´ÛŒØª Ø§ÙˆÙ„ Ùˆ Ø§Ø¨ØªØ¯Ø§ÛŒ ÙÙ‡Ø±Ø³Øª Ø±Ù†Ú¯â€ŒÙ‡Ø§) Ø¯Ø± Ù†Ø³Ø®Ù‡Ù” Ø«Ø¨Øªâ€ŒØ´Ø¯Ù‡ Ù‚Ø§Ø¨Ù„ Ù…Ø´Ø§Ù‡Ø¯Ù‡ Ù†ÛŒØ³ØªØ› Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ù†Ø¨Ø§ÛŒØ¯ Ø¢Ù† Ø±Ø§ transcript Ú©Ø§Ù…Ù„ Ùˆ Ù‚Ø§Ø¨Ù„ Ø§ØªÚ©Ø§ Ø¨Ø±Ø§ÛŒ Ù‡Ù…Ù‡Ù” Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø´ÛŒØª Ø§ÙˆÙ„ ÙØ±Ø¶ Ú©Ø±Ø¯.

Ø´ÙˆØ§Ù‡Ø¯ Ù…Ø³ØªÙ‚ÛŒÙ… Ù‚Ø§Ø¨Ù„ Ù…Ø´Ø§Ù‡Ø¯Ù‡:
- Ø¨Ø±Ø§ÛŒ Ø´ÛŒØª Ø¯ÙˆÙ…ØŒ Ø¹Ù†ÙˆØ§Ù† `Sheet1` Ùˆ used range Ø¨Ø±Ø§Ø¨Ø± `A1:E24` Ø«Ø¨Øª Ø´Ø¯Ù‡ Ùˆ Ø¯Ùˆ merged range Ø¨Ø±Ø§Ø¨Ø± `A16:A17` Ùˆ `E16:E17` Ú¯Ø²Ø§Ø±Ø´ Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯.
- Ø¯Ø± Ø´ÛŒØª Ø¯ÙˆÙ…ØŒ Ø¹Ù†ÙˆØ§Ù† Ù‚Ø±Ù…Ø² Ø¯Ø± `A14` Ø¨Ø§ Ù…ØªÙ† Â«ØµÙˆØ±Øª Ø³ÙˆØ¯ Ùˆ Ø²ÛŒØ§Ù† Ø¬Ø§Ù…Ø¹Â»ØŒ header Ø¢Ø¨ÛŒ Ø¯Ø± Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ 16â€“17 Ùˆ ÛŒÚ© Ù†Ø´Ø§Ù†Ù‡Ù” Ø³Ø¨Ø² Ø¯Ø± `A19` Ø¯ÛŒØ¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆØ¯. Ø§ÛŒÙ† Ø¨Ø§ Ø§Ù„Ú¯ÙˆÛŒ Ù†Ø§Ù… Ø¬Ø¯ÙˆÙ„/Ø³Ø±Ø³ØªÙˆÙ†/Ø²ÛŒØ±Ø¬Ø¯ÙˆÙ„ Ø³Ø§Ø²Ú¯Ø§Ø± Ø§Ø³ØªØ› Ø§Ù…Ø§ Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ú©Ù„ Ø¬Ø¯ÙˆÙ„ Ø§Ø² Ø§ÛŒÙ† Ù†Ø´Ø§Ù†Ù‡â€ŒÙ‡Ø§ Ø¨Ù‡â€ŒØªÙ†Ù‡Ø§ÛŒÛŒ Ù‚Ø§Ø¨Ù„ Ø§Ø«Ø¨Ø§Øª Ù†ÛŒØ³Øª.
- Ø¯Ø± Ø´ÛŒØª Ø§ÙˆÙ„ØŒ Ù†Ù…ÙˆÙ†Ù‡â€ŒÙ‡Ø§ÛŒÛŒ Ø§Ø² Ø¹Ù†ÙˆØ§Ù†â€ŒÙ‡Ø§ÛŒ Ù‚Ø±Ù…Ø² Ø¯Ø± `A236`, `A264`, `A277`, `A300`, `A311`, `A334`, `A351`, `A359`, `A374`, `A384` Ùˆ `A393` Ùˆ Ø³Ø±Ø³ØªÙˆÙ†â€ŒÙ‡Ø§ÛŒ Ø¢Ø¨ÛŒ Ø¯Ø± Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ Ù…ØªÙ†Ø§Ø¸Ø± 238â€“239ØŒ 266â€“267ØŒ 279ØŒ 302ØŒ 313ØŒ 336ØŒ 353â€“354ØŒ 361ØŒ 376ØŒ 386 Ùˆ 395 Ù‚Ø§Ø¨Ù„ Ù…Ø´Ø§Ù‡Ø¯Ù‡â€ŒØ§Ù†Ø¯. Ù†Ù…ÙˆÙ†Ù‡â€ŒÙ‡Ø§ÛŒÛŒ Ø§Ø² Ø¨Ø±Ú†Ø³Ø¨â€ŒÙ‡Ø§ÛŒ Ø³Ø¨Ø² Ù†ÛŒØ² Ø¯Ø± Ø´ÛŒØª Ø§ÙˆÙ„ Ú¯Ø²Ø§Ø±Ø´ Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯Ø› Ø¨Ù‡â€ŒØ¹Ù„Øª Ù†Ø§Ù‚Øµ Ø¨ÙˆØ¯Ù† Ø§Ø¨ØªØ¯Ø§ÛŒ transcriptØŒ ÙÙ‡Ø±Ø³Øª Ú©Ø§Ù…Ù„ Ø¢Ù†â€ŒÙ‡Ø§ Ø¯Ø± Ø§ÛŒÙ† Ù…Ø±Ø­Ù„Ù‡ Ø«Ø¨Øª Ù†Ù…ÛŒâ€ŒØ´ÙˆØ¯.
- Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ø¯Ùˆ Ø´ÛŒØªØŒ `THICK_OUTSIDE_RECTANGLES count=0` Ùˆ `THICK_BORDER_CELLS_COUNT=0` Ú¯Ø²Ø§Ø±Ø´ Ø´Ø¯Ù‡ Ø§Ø³Øª. Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ø¯Ø± ÙØ§ÛŒÙ„ Ù…Ù…ÛŒØ²ÛŒâ€ŒØ´Ø¯Ù‡ Ù‡ÛŒÚ† Ø¶Ù„Ø¹ Ø¶Ø®ÛŒÙ… Ø¨Ø§ style Ø¯Ù‚ÛŒÙ‚ `thick` Ø«Ø¨Øª Ù†Ø´Ø¯Ù‡ Ùˆ Ù‚Ø§Ø¹Ø¯Ù‡Ù” Ø§Ø¹Ù„Ø§Ù…â€ŒØ´Ø¯Ù‡Ù” thick outside border Ø¯Ø± Ø¯Ø§Ø¯Ù‡Ù” Ù‚Ø§Ø¨Ù„ Ù…Ù…ÛŒØ²ÛŒ Ø­Ø§Ø¶Ø± Ù†ÛŒØ³Øª.

**Ù†ØªÛŒØ¬Ù‡Ù” Ù…Ø¹Ù…Ø§Ø±ÛŒ/Ø§Ø¬Ø±Ø§ÛŒÛŒ:** ÙØ¹Ù„Ø§Ù‹ Ù‡ÛŒÚ† exact table bounds ØªØ£ÛŒÛŒØ¯ ÛŒØ§ ÙˆØ§Ø±Ø¯ Template Ù†Ù…ÛŒâ€ŒØ´ÙˆØ¯. Ø¹Ù†ÙˆØ§Ù† Ù‚Ø±Ù…Ø² Ùˆ header Ø¢Ø¨ÛŒ Ø¨Ø±Ø§ÛŒ ØªØ¹ÛŒÛŒÙ† Ù†Ù‚Ø§Ø· Ø´Ø±ÙˆØ¹ Ù†Ø§Ù…Ø²Ø¯ Ù…ÙÛŒØ¯Ù†Ø¯ØŒ Ø§Ù…Ø§ Ø¨Ø¯ÙˆÙ† Ù…Ø±Ø² Ø¨ÛŒØ±ÙˆÙ†ÛŒ Ù…Ø´Ø®ØµØŒ Ø§Ù†ØªÙ‡Ø§ÛŒ bodyØŒ footer Ùˆ Ø¬Ø¯Ø§Ø³Ø§Ø²ÛŒ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ù…Ø¬Ø§ÙˆØ± Ù‚Ø§Ø¨Ù„ Ø§Ø³ØªÙ†ØªØ§Ø¬ Ù‚Ø·Ø¹ÛŒ Ù†ÛŒØ³Øª. Ø§Ø² Ø±ÙˆÛŒ Ø±Ù†Ú¯ ÛŒØ§ Ù…ØªÙ†ØŒ Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ø¬Ø¯ÙˆÙ„ Ø±Ø§ Ø­Ø¯Ø³ Ù†Ù…ÛŒâ€ŒØ²Ù†ÛŒÙ….

**Ú¯Ø§Ù… Ø¨Ø¹Ø¯ÛŒ Ù„Ø§Ø²Ù… Ø§Ø² Ù…Ø§Ù„Ú©:** ÙØ§ÛŒÙ„ Ù†Ù…ÙˆÙ†Ù‡Ù” `excel/parsian_periodic.xlsx` Ø±Ø§ Ù…Ø·Ø§Ø¨Ù‚ Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ annotation ØªÚ©Ù…ÛŒÙ„ Ú©Ù†Ø¯: Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ø¬Ø¯ÙˆÙ„ØŒ thick outside border Ù¾ÛŒÙˆØ³ØªÙ‡ Ø±ÙˆÛŒ Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ Ú©Ù„ Ù…Ø­Ø¯ÙˆØ¯Ù‡Ø› Ø±Ù†Ú¯ Ù‚Ø±Ù…Ø² Ø¨Ø±Ø§ÛŒ Ø³Ù„ÙˆÙ„ Ù†Ø§Ù… Ø¬Ø¯ÙˆÙ„Ø› Ø¢Ø¨ÛŒ Ø¨Ø±Ø§ÛŒ Ú©Ù„ headerØ› Ø³Ø¨Ø² Ø¨Ø±Ø§ÛŒ Ù†Ø§Ù… sub-table Ø¯Ø± ØµÙˆØ±Øª ÙˆØ¬ÙˆØ¯. Ø³Ù¾Ø³ Ù‡Ù…Ø§Ù† audit Ø±Ø§ Ø¯ÙˆØ¨Ø§Ø±Ù‡ Ø§Ø¬Ø±Ø§ Ú©Ù†Ø¯ Ùˆ transcript Ú©Ø§Ù…Ù„ Ø±Ø§ Ø¯Ø± `reply.md` Ø«Ø¨Øª Ú©Ù†Ø¯. Ø¨Ø±Ø§ÛŒ Ø¬Ù„ÙˆÚ¯ÛŒØ±ÛŒ Ø§Ø² Ø®Ø±ÙˆØ¬ÛŒ Ø­Ø¬ÛŒÙ… Ùˆ Ø«Ø¨Øª Ù†Ø§Ù‚ØµØŒ Ø§Ø¬Ø±Ø§ÛŒ Ø¨Ø¹Ø¯ÛŒ Ø¨Ø§ÛŒØ¯ Ø§Ø¨ØªØ¯Ø§ Ø¨Ø§ `--max-color-cells 1` Ø¨Ø±Ø§ÛŒ ØªØ£ÛŒÛŒØ¯ metadata Ùˆ summary border Ø§Ù†Ø¬Ø§Ù… Ø´ÙˆØ¯Ø› Ø³Ù¾Ø³ transcript Ú©Ø§Ù…Ù„Ù Ù†Ø³Ø®Ù‡Ù” Ù†Ù‡Ø§ÛŒÛŒ annotation Ø¨Ø§ Ø³Ù‚Ù Ø±Ù†Ú¯ Ú©Ø§ÙÛŒ Ø«Ø¨Øª Ú¯Ø±Ø¯Ø¯. Ø§Ú¯Ø± ÙØ§ÛŒÙ„ Ø§Ø² Ù‚Ø¨Ù„ thick border Ø¯Ø§Ø±Ø¯ØŒ Ø¨Ù‡â€ŒØ¬Ø§ÛŒ ØªØºÛŒÛŒØ± Ù…Ø¬Ø¯Ø¯ØŒ Ø¨Ø§ÛŒØ¯ Ø®ÙˆØ¯ ÙØ§ÛŒÙ„/Ù†Ø³Ø®Ù‡Ù” Ø¯Ù‚ÛŒÙ‚ Ù…ÙˆØ±Ø¯ Ù…Ù…ÛŒØ²ÛŒ Ùˆ style ÙˆØ§Ù‚Ø¹ÛŒ border Ø¨Ø±Ø±Ø³ÛŒ Ø´ÙˆØ¯.

Task 033 Ù‡Ù…Ú†Ù†Ø§Ù† PARTIAL Ø§Ø³Øª. Ø¯Ø³ØªÛŒØ§Ø± ÙÙ‚Ø· Ù…Ø­ØªÙˆØ§ÛŒ Ø«Ø¨Øªâ€ŒØ´Ø¯Ù‡ Ø¯Ø± `reply.md` Ø±Ø§ ØªØ­Ù„ÛŒÙ„ Ú©Ø±Ø¯Ù‡Ø› XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯Ù‡ Ùˆ Ù‡ÛŒÚ† ØªØ³ØªÛŒ Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª.


## 8.29 â€” Ø§ØµÙ„Ø§Ø­ Ù…Ù…ÛŒØ²ÛŒ Border Ø¨Ø§ Ù„Ø­Ø§Ø¸ Ø¬Ù‡Øª Ø±Ø§Ø³Øªâ€ŒØ¨Ù‡â€ŒÚ†Ù¾ Ø´ÛŒØª

Ù¾Ø³ Ø§Ø² Ø±ÙˆØ´Ù†â€ŒØ´Ø¯Ù† Ø§ÛŒÙ†Ú©Ù‡ Ú¯Ø²Ø§Ø±Ø´â€ŒÙ‡Ø§ÛŒ ÙØ§Ø±Ø³ÛŒ Ø¯Ø± Excel Ø¨Ù‡â€ŒØµÙˆØ±Øª Ø±Ø§Ø³Øªâ€ŒØ¨Ù‡â€ŒÚ†Ù¾ Ù†Ù…Ø§ÛŒØ´ Ø¯Ø§Ø¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯ØŒ Ø§Ø¨Ø²Ø§Ø± Ù…Ù…ÛŒØ²ÛŒ ØªÙˆØ³Ø¹Ù‡ ÛŒØ§ÙØª. Ø§ÛŒÙ† Ø§ØµÙ„Ø§Ø­ ØµØ±ÙØ§Ù‹ Ú¯Ø²Ø§Ø±Ø´ Ø´ÙˆØ§Ù‡Ø¯ Ø®Ø§Ù… Ø±Ø§ Ø¯Ù‚ÛŒÙ‚â€ŒØªØ± Ù…ÛŒâ€ŒÚ©Ù†Ø¯ Ùˆ Ù‡ÛŒÚ† Ù‚Ø§Ø¹Ø¯Ù‡â€ŒØ§ÛŒ Ø¨Ø±Ø§ÛŒ ØªØ´Ø®ÛŒØµ Ø®ÙˆØ¯Ú©Ø§Ø± ÛŒØ§ Ù¾Ø°ÛŒØ±Ø´ Ù…Ø±Ø² Ø¬Ø¯ÙˆÙ„ ØªØºÛŒÛŒØ± Ù†Ù…ÛŒâ€ŒØ¯Ù‡Ø¯.

ØªØºÛŒÛŒØ±Ø§Øª Ø¯Ø± `src/scripts/excel_template_annotation_audit.py`:
- Ù…Ù‚Ø¯Ø§Ø± `worksheet.sheet_view.rightToLeft` Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ø´ÛŒØª Ú¯Ø²Ø§Ø±Ø´ Ù…ÛŒâ€ŒØ´ÙˆØ¯.
- Ù†Ú¯Ø§Ø´Øª Ù„Ø¨Ù‡Ù” Ø¨ØµØ±ÛŒ Ø¨Ù‡ Ø¶Ù„Ø¹ Ø³Ù„ÙˆÙ„ ØªÙˆØ¶ÛŒØ­ Ø¯Ø§Ø¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆØ¯: Ø¯Ø± Ø´ÛŒØª RTL Ø³ØªÙˆÙ† A Ø¯Ø± Ø³Ù…Øª Ø±Ø§Ø³Øª Ù†Ù…Ø§ÛŒØ´ Ø¯Ø§Ø¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆØ¯Ø› Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ù„Ø¨Ù‡Ù” Ø¨ØµØ±ÛŒ Ø±Ø§Ø³Øª Ø¬Ø¯ÙˆÙ„ Ø¢ØºØ§Ø²Ø´ÙˆÙ†Ø¯Ù‡ Ø§Ø² A Ø¨Ø§ `border.right` Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø³ØªÙˆÙ† A Ù…ØªÙ†Ø§Ø¸Ø± Ø§Ø³Øª. Ø¯Ø± Ø´ÛŒØª LTRØŒ Ù„Ø¨Ù‡Ù” Ø¨ØµØ±ÛŒ Ú†Ù¾ Ø¨Ø§ `border.left` Ù…ØªÙ†Ø§Ø¸Ø± Ø§Ø³Øª.
- Ø´Ù…Ø§Ø±Ø´ ØªØ¹Ø¯Ø§Ø¯ styleÙ‡Ø§ÛŒ ÙˆØ§Ù‚Ø¹ÛŒ Border Ø¨Ø±Ø§ÛŒ Ù‡Ø± Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ `top/bottom/left/right`ØŒ Ù…Ø³ØªÙ‚Ù„ Ø§Ø² Ø§ÛŒÙ†Ú©Ù‡ style Ø¨Ø±Ø§Ø¨Ø± `thick` Ø¨Ø§Ø´Ø¯ ÛŒØ§ Ù†Ù‡ØŒ Ø§Ø¶Ø§ÙÙ‡ Ø´Ø¯.
- Ù…Ø®ØªØµØ§Øª ØªÙ…Ø§Ù… Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒÛŒ Ú©Ù‡ Ø±ÙˆÛŒ Ù‡Ø± Ø¶Ù„Ø¹ Border Ø¯Ø§Ø±Ù†Ø¯ Ú¯Ø²Ø§Ø±Ø´ Ù…ÛŒâ€ŒØ´ÙˆØ¯.
- Ø´ÙˆØ§Ù‡Ø¯ style Ø¶Ù„Ø¹â€ŒÙ‡Ø§ÛŒ Ù¾ÛŒØ±Ø§Ù…ÙˆÙ†ÛŒ merged ranges Ø¬Ø¯Ø§Ú¯Ø§Ù†Ù‡ Ú¯Ø²Ø§Ø±Ø´ Ù…ÛŒâ€ŒØ´ÙˆØ¯.
- ØªØ´Ø®ÛŒØµ Ø³Ø®Øªâ€ŒÚ¯ÛŒØ±Ø§Ù†Ù‡Ù” `THICK_OUTSIDE_RECTANGLES` Ø­ÙØ¸ Ø´Ø¯Ù‡ Ùˆ Ù‡Ù†ÙˆØ² ÙÙ‚Ø· Ù…Ø³ØªØ·ÛŒÙ„â€ŒÙ‡Ø§ÛŒÛŒ Ø±Ø§ Ù¾ÛŒØ¯Ø§ Ù…ÛŒâ€ŒÚ©Ù†Ø¯ Ú©Ù‡ Ù‡Ø± Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ Ú©Ø§Ù…Ù„ Ø¢Ù†â€ŒÙ‡Ø§ Ø¯Ù‚ÛŒÙ‚Ø§Ù‹ `thick` Ø¨Ø§Ø´Ø¯Ø› Ø§ÛŒÙ† Ø®Ø±ÙˆØ¬ÛŒ Ø¨Ù‡â€ŒØªÙ†Ù‡Ø§ÛŒÛŒ Ø§Ø«Ø¨Ø§Øª Ù†Ø¨ÙˆØ¯Ù† Ù…Ø±Ø² Ø¨ØµØ±ÛŒ Ø¨Ø§ styleÙ‡Ø§ÛŒ Ø¯ÛŒÚ¯Ø± Ù†ÛŒØ³Øª.

Ù†Ú©ØªÙ‡Ù” ÙÙ†ÛŒ: Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø³ØªÙˆÙ† A Ø§Ø² Ù†Ø¸Ø± Ù…Ø¯Ù„ Excel Ù…ÛŒâ€ŒØªÙˆØ§Ù†Ù†Ø¯ `border.left` Ø¯Ø§Ø´ØªÙ‡ Ø¨Ø§Ø´Ù†Ø¯Ø› Ø±Ø§Ø³Øªâ€ŒØ¨Ù‡â€ŒÚ†Ù¾ Ø¨ÙˆØ¯Ù† Ø´ÛŒØª Ù†Ø§Ù… Ø¶Ù„Ø¹â€ŒÙ‡Ø§ÛŒ ÙÛŒØ²ÛŒÚ©ÛŒ Ø¯Ø± Ù…Ø¯Ù„ Ø³Ù„ÙˆÙ„ Ø±Ø§ Ø¬Ø§Ø¨Ù‡â€ŒØ¬Ø§ Ù†Ù…ÛŒâ€ŒÚ©Ù†Ø¯ØŒ Ø¨Ù„Ú©Ù‡ Ù…Ø­Ù„ Ù†Ù…Ø§ÛŒØ´ Ø³ØªÙˆÙ†â€ŒÙ‡Ø§ Ø±Ø§ ØªØºÛŒÛŒØ± Ù…ÛŒâ€ŒØ¯Ù‡Ø¯. Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ø§Ø¨Ø²Ø§Ø± Ø¬Ù‡Øª Ù†Ù…Ø§ÛŒØ´ Ùˆ Ø¶Ù„Ø¹ ÙˆØ§Ù‚Ø¹ÛŒ Ø³Ù„ÙˆÙ„ Ø±Ø§ Ø¬Ø¯Ø§Ú¯Ø§Ù†Ù‡ Ú¯Ø²Ø§Ø±Ø´ Ù…ÛŒâ€ŒÚ©Ù†Ø¯.

**Ú¯Ø§Ù… Ø¨Ø¹Ø¯ÛŒ Ù…Ø§Ù„Ú©:** Ù‡Ù…Ø§Ù† ÙØ±Ù…Ø§Ù† Ù…Ù…ÛŒØ²ÛŒ Ø±Ø§ Ø¯ÙˆØ¨Ø§Ø±Ù‡ Ø±ÙˆÛŒ ÙØ§ÛŒÙ„ Ù†Ù…ÙˆÙ†Ù‡ Ø§Ø¬Ø±Ø§ Ùˆ Ø®Ø±ÙˆØ¬ÛŒ Ú©Ø§Ù…Ù„ Ø±Ø§ Ø¯Ø± `reply.md` Ø«Ø¨Øª Ú©Ù†Ø¯:

```powershell
python src/scripts/excel_template_annotation_audit.py --max-color-cells 2000 excel/parsian_periodic.xlsx
```

Ø§ÛŒÙ† ØªØºÛŒÛŒØ± Ù‡Ù†ÙˆØ² Ø±ÙˆÛŒ workbook Ø§Ø¬Ø±Ø§ ÛŒØ§ Ø¨Ø§ ØªØ³Øª ØªØ£ÛŒÛŒØ¯ Ù†Ø´Ø¯Ù‡ Ø§Ø³ØªØ› Ø¯Ø³ØªÛŒØ§Ø± ØªØ³Øª Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ù‡ Ùˆ XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª. Task 033 Ù‡Ù…Ú†Ù†Ø§Ù† PARTIAL Ø¨Ø§Ù‚ÛŒ Ù…ÛŒâ€ŒÙ…Ø§Ù†Ø¯ ØªØ§ bounds ÙˆØ§Ù‚Ø¹ÛŒ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ø§Ø² Ù†Ù…ÙˆÙ†Ù‡Ù” ØªØ£ÛŒÛŒØ¯Ø´Ø¯Ù‡ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø´ÙˆÙ†Ø¯.


## 8.30 â€” ØªØ­Ù„ÛŒÙ„ Ù…Ù…ÛŒØ²ÛŒ Ø¯ÙˆÙ… Parsian Ùˆ Ø§ØµÙ„Ø§Ø­ Ø®Ø±ÙˆØ¬ÛŒ Color

transcript Ù…Ø§Ù„Ú© Ø¯Ø± `reply.md` (blob SHA: `0059dbe82da192c9332354b1051259ef1e8b6b4c`) Ø¨Ø±Ø±Ø³ÛŒ Ø´Ø¯.

**Ø´ÙˆØ§Ù‡Ø¯ Ù‚Ø§Ø¨Ù„ Ø§ØªÚ©Ø§ Ø§Ø² Ø´ÛŒØª Ø¯ÙˆÙ…:**
- Ø¹Ù†ÙˆØ§Ù† Ø´ÛŒØª Ø¯Ø± transcript: `Sheet1`ØŒ used range Ø¨Ø±Ø§Ø¨Ø± `A1:E24` Ùˆ Ø¯Ùˆ merged range Ø¨Ø±Ø§Ø¨Ø± `A16:A17` Ùˆ `E16:E17`.
- ØªÙ†Ø¸ÛŒÙ… Ø«Ø¨Øªâ€ŒØ´Ø¯Ù‡Ù” `right_to_left=False` Ø§Ø³Øª. Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† metadata Ù‡Ù…ÛŒÙ† worksheetØŒ Ù†Ù…Ø§ÛŒØ´ RTL Ø±Ø§ ØªØ£ÛŒÛŒØ¯ Ù†Ù…ÛŒâ€ŒÚ©Ù†Ø¯Ø› ÙØ§Ø±Ø³ÛŒ Ø¨ÙˆØ¯Ù† Ù…ØªÙ† Ø¨Ù‡â€ŒØªÙ†Ù‡Ø§ÛŒÛŒ Ø¨Ø±Ø§ÛŒ Ø§Ø³ØªÙ†ØªØ§Ø¬ RTL Ú©Ø§ÙÛŒ Ù†ÛŒØ³Øª.
- Ù‡Ù…Ù‡Ù” BorderÙ‡Ø§ÛŒ Ú¯Ø²Ø§Ø±Ø´â€ŒØ´Ø¯Ù‡ Ø§Ø² Ù†ÙˆØ¹ `medium` Ù‡Ø³ØªÙ†Ø¯: `top=55`, `bottom=57`, `left=57`, `right=57`. Ù‡ÛŒÚ† Border Ø§Ø² Ù†ÙˆØ¹ `thick` Ú¯Ø²Ø§Ø±Ø´ Ù†Ø´Ø¯Ù‡ Ø§Ø³Øª.
- Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ A1:A12 Ù†ÛŒØ² BorderÙ‡Ø§ÛŒ medium Ø¯Ø§Ø±Ù†Ø¯. Ø¯Ø± Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” A16:E24ØŒ Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø¬Ø¯ÙˆÙ„ Ùˆ merged cells Ø¯Ø§Ø±Ø§ÛŒ BorderÙ‡Ø§ÛŒ medium Ø¯Ø± Ù¾ÛŒØ±Ø§Ù…ÙˆÙ† Ùˆ Ø´Ø¨Ú©Ù‡Ù” Ø¯Ø§Ø®Ù„ÛŒ Ù‡Ø³ØªÙ†Ø¯.
- Ø¹Ù†ÙˆØ§Ù† Ù‚Ø±Ù…Ø² A14ØŒ header Ø¢Ø¨ÛŒ Ø¯Ø± Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ 16â€“17 Ùˆ Ø¨Ø±Ú†Ø³Ø¨ Ø³Ø¨Ø² A19 Ø¯ÛŒØ¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯. Ø¨Ø± Ø§ÛŒÙ† Ø§Ø³Ø§Ø³ A16:E24 ÛŒÚ© **Ù†Ø§Ù…Ø²Ø¯ Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” Ø¬Ø¯ÙˆÙ„** Ø¨Ø§ header Ø¯Ø± A16:E17 Ùˆ Ø¨Ø±Ú†Ø³Ø¨ sub-table Ø§Ø­ØªÙ…Ø§Ù„ÛŒ Ø¯Ø± A19 Ø§Ø³ØªØ› Ù‡Ù†ÙˆØ² Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† bounds Ù‚Ø·Ø¹ÛŒ Template ØªØ£ÛŒÛŒØ¯ Ù†Ù…ÛŒâ€ŒØ´ÙˆØ¯ØŒ Ø²ÛŒØ±Ø§ Ù†Ø´Ø§Ù†Ù‡Ù” Ù‚Ø±Ø§Ø±Ø¯Ø§Ø¯ÛŒ thick outside border Ø¯Ø± Ø§ÛŒÙ† Ø´ÛŒØª ÙˆØ¬ÙˆØ¯ Ù†Ø¯Ø§Ø±Ø¯ Ùˆ Ù†Ù‚Ø´ A19 Ø¨Ø§ÛŒØ¯ Ø¨Ø§ Ù…Ø§Ù„Ú© ØªØ·Ø¨ÛŒÙ‚ Ø¯Ø§Ø¯Ù‡ Ø´ÙˆØ¯.

**Ù…Ø­Ø¯ÙˆØ¯ÛŒØª transcript Ø´ÛŒØª Ø§ÙˆÙ„:**
- Ø§Ø¨ØªØ¯Ø§ÛŒ Ø®Ø±ÙˆØ¬ÛŒ Ø´ÛŒØª Ø§ÙˆÙ„ Ø¯Ø± transcript Ù…ÙˆØ¬ÙˆØ¯ Ù†Ø§Ù‚Øµ Ø§Ø³Øª Ùˆ Ø¨Ø®Ø´ summary Ù…Ø±Ø¨ÙˆØ· Ø¨Ù‡ worksheet (Ø§Ø² Ø¬Ù…Ù„Ù‡ right_to_left Ùˆ BORDER_SIDE_STYLE_COUNTS) Ø¯Ø± Ø¢Ù† Ù‚Ø§Ø¨Ù„ Ø¨Ø§Ø²ÛŒØ§Ø¨ÛŒ Ù†ÛŒØ³Øª.
- Ø§Ù†ØªÙ‡Ø§ÛŒ Ø®Ø±ÙˆØ¬ÛŒ Ø´ÛŒØª Ø§ÙˆÙ„ `COLOR_CELLS_PRINTED=1655` Ùˆ `THICK_BORDER_CELLS_COUNT=0` Ø±Ø§ Ù†Ø´Ø§Ù† Ù…ÛŒâ€ŒØ¯Ù‡Ø¯Ø› Ø§ÛŒÙ† Ù…Ù‚Ø¯Ø§Ø± ØµÙØ± ÙÙ‚Ø· Ø¯Ø±Ø¨Ø§Ø±Ù‡Ù” Ø³Ø¨Ú© Ø¯Ù‚ÛŒÙ‚ thick Ø§Ø³Øª Ùˆ Ø¨Ù‡ Ù…Ø¹Ù†ÛŒ Ù†Ø¨ÙˆØ¯ Ø³Ø§ÛŒØ± Ø³Ø¨Ú©â€ŒÙ‡Ø§ÛŒ Border Ù†ÛŒØ³Øª.
- Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ø¯Ø±Ø¨Ø§Ø±Ù‡Ù” Ø¬Ù‡Øª Ø´ÛŒØª Ø§ÙˆÙ„ ÛŒØ§ ØªØ¹Ø¯Ø§Ø¯/styleÙ‡Ø§ÛŒ Border Ø¢Ù† Ù†ØªÛŒØ¬Ù‡â€ŒÚ¯ÛŒØ±ÛŒ Ù†Ù…ÛŒâ€ŒØ´ÙˆØ¯.

**Ø§ØµÙ„Ø§Ø­ Ø§Ø¨Ø²Ø§Ø±:** Ø®Ø±ÙˆØ¬ÛŒ `_color_descriptor` Ø§ØµÙ„Ø§Ø­ Ø´Ø¯ ØªØ§ ÙÙ‚Ø· ÙˆÛŒÚ˜Ú¯ÛŒ ÙØ¹Ø§Ù„ Ù…ØªÙ†Ø§Ø³Ø¨ Ø¨Ø§ Ù†ÙˆØ¹ Ø±Ù†Ú¯ (rgb/indexed/theme/auto) Ø±Ø§ Ø¨Ø®ÙˆØ§Ù†Ø¯Ø› Ù†Ø³Ø®Ù‡Ù” Ù‚Ø¨Ù„ÛŒ ÙˆÛŒÚ˜Ú¯ÛŒâ€ŒÙ‡Ø§ÛŒ Ù†Ø§Ù…Ø±ØªØ¨Ø· Ø±Ø§ Ù†ÛŒØ² Ù…ÛŒâ€ŒØ®ÙˆØ§Ù†Ø¯ Ùˆ Ù¾ÛŒØ§Ù…â€ŒÙ‡Ø§ÛŒ `Values must be of type ...` ØªÙˆÙ„ÛŒØ¯ Ù…ÛŒâ€ŒÚ©Ø±Ø¯. Ø§ÛŒÙ† Ø§ØµÙ„Ø§Ø­ Ø¨Ø±Ø§ÛŒ Ø®ÙˆØ§Ù†Ø§ÛŒÛŒ Ú¯Ø²Ø§Ø±Ø´ Ø§Ø³Øª Ùˆ Ù…Ø¹Ù†Ø§ÛŒ Ø±Ù†Ú¯â€ŒÙ‡Ø§ ÛŒØ§ Ù‚ÙˆØ§Ø¹Ø¯ ØªØ´Ø®ÛŒØµ Ø¬Ø¯ÙˆÙ„ Ø±Ø§ ØªØºÛŒÛŒØ± Ù†Ù…ÛŒâ€ŒØ¯Ù‡Ø¯.

**Ú¯Ø§Ù… Ø¨Ø¹Ø¯ÛŒ Ù…Ø§Ù„Ú© Ø¨Ø±Ø§ÛŒ Ø«Ø¨Øª transcript Ú©Ø§Ù…Ù„ Ùˆ Ú©Ù…â€ŒØ­Ø¬Ù…:** Ù¾Ø³ Ø§Ø² Ø¯Ø±ÛŒØ§ÙØª Ø¢Ø®Ø±ÛŒÙ† ØªØºÛŒÛŒØ±Ø§ØªØŒ ÙØ±Ù…Ø§Ù† Ø±Ø§ Ø¨Ø§ Ø³Ù‚Ù ÛŒÚ© Ø³Ù„ÙˆÙ„ Ø±Ù†Ú¯ÛŒ Ø§Ø¬Ø±Ø§ Ú©Ù†Ø¯ ØªØ§ summary Ù‡Ø± Ø¯Ùˆ Ø´ÛŒØª Ø¨Ø¯ÙˆÙ† Ø®Ø±ÙˆØ¬ÛŒ Ø­Ø¬ÛŒÙ… Ø±Ù†Ú¯â€ŒÙ‡Ø§ Ø«Ø¨Øª Ø´ÙˆØ¯:

```powershell
python src/scripts/excel_template_annotation_audit.py --max-color-cells 1 excel/parsian_periodic.xlsx
```

Ø¯Ø± ØµÙˆØ±Øª Ù†ÛŒØ§Ø²ØŒ Ø¬Ø²Ø¦ÛŒØ§Øª Ú©Ø§Ù…Ù„ annotationÙ‡Ø§ÛŒ Ø±Ù†Ú¯ÛŒ Ø±Ø§ Ù…ÛŒâ€ŒØªÙˆØ§Ù† Ø¬Ø¯Ø§Ú¯Ø§Ù†Ù‡ Ø¨Ø§ Ø³Ù‚Ù Ø¨Ø²Ø±Ú¯â€ŒØªØ± Ú¯Ø±ÙØªØ› Ø¨Ø±Ø§ÛŒ ØªØ´Ø®ÛŒØµ Ø¬Ù‡Øª Ùˆ Border Ù†ÛŒØ§Ø²ÛŒ Ø¨Ù‡ Ú†Ø§Ù¾ Ù‡Ø²Ø§Ø±Ø§Ù† Ø³Ù„ÙˆÙ„ Ø±Ù†Ú¯ÛŒ Ù†ÛŒØ³Øª. Task 033 Ù‡Ù…Ú†Ù†Ø§Ù† PARTIAL Ø§Ø³ØªØ› Ø¯Ø³ØªÛŒØ§Ø± ØªØ³Øª Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯Ù‡ Ùˆ XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø²Ø¨ÛŒÙ†ÛŒ Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª.


## 8.31 â€” Ù…Ù…ÛŒØ²ÛŒ Ú©Ø§Ù…Ù„ metadata ÙØ§ÛŒÙ„ Ù†Ù‡Ø§ÛŒÛŒ Parsian Ù¾Ø³ Ø§Ø² Ø­Ø°Ù Ø´ÛŒØª Ø¢Ø²Ù…Ø§ÛŒØ´ÛŒ â€” 2026-11-19

Ù…Ø§Ù„Ú© Ø§Ø¨Ø²Ø§Ø± `excel_template_annotation_audit.py` Ø±Ø§ Ø¨Ø§ Ø³Ù‚Ù 2000 Ø³Ù„ÙˆÙ„ Ø±Ù†Ú¯ÛŒ Ø±ÙˆÛŒ `excel/parsian_periodic.xlsx` Ø§Ø¬Ø±Ø§ Ú©Ø±Ø¯ Ùˆ Ø®Ø±ÙˆØ¬ÛŒ Ú©Ø§Ù…Ù„ Ø±Ø§ Ø¨Ù‡ ÙØ§ÛŒÙ„ `template_annotation_audit_full.txt` Ù‡Ø¯Ø§ÛŒØª Ú©Ø±Ø¯. transcript ÙØ±Ù…Ø§Ù† Ùˆ Ø®Ø±ÙˆØ¬ÛŒ ÙÛŒÙ„ØªØ±Ø´Ø¯Ù‡ Ø¯Ø± `reply.md` Ø«Ø¨Øª Ø´Ø¯Ù‡ Ø§Ø³Øª.

**Ø´ÙˆØ§Ù‡Ø¯ Ù‚Ø·Ø¹ÛŒ Ø§ÛŒÙ† Ø§Ø¬Ø±Ø§:**
- Reader: `ACCEPTED`.
- SHA-256 ÙØ§ÛŒÙ„ ÙØ¹Ù„ÛŒ: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`.
- ÙÙ‚Ø· ÛŒÚ© worksheet Ú¯Ø²Ø§Ø±Ø´ Ø´Ø¯Ù‡: `Recovered_Sheet1`.
- Used range: `A1:L411`Ø› ØªØ¹Ø¯Ø§Ø¯ merged ranges: `101`.
- `right_to_left=True`Ø› Ø³ØªÙˆÙ† A Ø¯Ø± Ø³Ù…Øª Ø±Ø§Ø³Øª Ù†Ù…Ø§ÛŒØ´ Ø¯Ø§Ø¯Ù‡ Ù…ÛŒâ€ŒØ´ÙˆØ¯ Ùˆ Ù„Ø¨Ù‡Ù” Ø¨ØµØ±ÛŒ Ø±Ø§Ø³ØªÙ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ÛŒÛŒ Ú©Ù‡ Ø§Ø² A Ø´Ø±ÙˆØ¹ Ù…ÛŒâ€ŒØ´ÙˆÙ†Ø¯ Ø¨Ø§ `border.right` Ø³ØªÙˆÙ† A Ù…ØªÙ†Ø§Ø¸Ø± Ø§Ø³Øª.
- `THICK_OUTSIDE_RECTANGLES count=0`.
- Border counts: top: medium=1606, thin=1Ø› bottom: medium=1649, thin=193Ø› left: medium=1247, thin=2Ø› right: medium=1526.

**ØªÙØ³ÛŒØ± Ù…Ø­Ø¯ÙˆØ¯ Ùˆ Ø§ØµÙ„Ø§Ø­ Ø³Ø§Ø¨Ù‚Ù‡:** Ø§ÛŒÙ† Ø§Ø¬Ø±Ø§ Ù‡ÙˆÛŒØª ØªÚ©â€ŒØ´ÛŒØªÛŒ Ùˆ hash Ù†Ø³Ø®Ù‡Ù” ÙØ¹Ù„ÛŒ Ø±Ø§ Ø±ÙˆØ´Ù† Ù…ÛŒâ€ŒÚ©Ù†Ø¯ Ùˆ Ù†Ø´Ø§Ù† Ù…ÛŒâ€ŒØ¯Ù‡Ø¯ ÙØ±Ø¶ Â«thick border Ø¯Ù‚ÛŒÙ‚Â» Ø¨Ø±Ø§ÛŒ Ø§ÛŒÙ† ÙØ§ÛŒÙ„ Ø¨Ø±Ù‚Ø±Ø§Ø± Ù†ÛŒØ³Øª. Ø¨Ø§ Ø§ÛŒÙ† Ø­Ø§Ù„ØŒ Ø´Ù…Ø§Ø±Ø´ medium/thin Ø¨Ù‡â€ŒØªÙ†Ù‡Ø§ÛŒÛŒ bounds Ø¬Ø¯ÙˆÙ„ Ø±Ø§ Ø«Ø§Ø¨Øª Ù†Ù…ÛŒâ€ŒÚ©Ù†Ø¯Ø› Ø¶Ù…Ù† Ø§ÛŒÙ†Ú©Ù‡ zero thick rectangles Ø¨Ù‡ Ù…Ø¹Ù†ÛŒ Ù†Ø¨ÙˆØ¯ Ù‚Ø§Ø¨â€ŒÙ‡Ø§ÛŒ Ø¨ØµØ±ÛŒ Ø¨Ø§ Ø³Ø¨Ú© medium Ù†ÛŒØ³Øª. Ø§Ø¨Ø²Ø§Ø± ÙØ¹Ù„ÛŒ ÙÙ‚Ø· Ù…Ø³ØªØ·ÛŒÙ„â€ŒÙ‡Ø§ÛŒ Ú†Ù‡Ø§Ø±Ø¶Ù„Ø¹ÛŒ Ø¨Ø§ Ø³Ø¨Ú© Ø¯Ù‚ÛŒÙ‚ thick Ø±Ø§ Ø¯Ø± Ø¨Ø®Ø´ `THICK_OUTSIDE_RECTANGLES` ØªØ´Ø®ÛŒØµ Ù…ÛŒâ€ŒØ¯Ù‡Ø¯. Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ù†Ø¨Ø§ÛŒØ¯ Ø§Ø² Ø§ÛŒÙ† Ø®Ø±ÙˆØ¬ÛŒ Ù†ØªÛŒØ¬Ù‡ Ú¯Ø±ÙØª Ú©Ù‡ Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ Ù‚Ø§Ø¨ Ù†Ø¯Ø§Ø±Ù†Ø¯ ÛŒØ§ Ù‡Ø± Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” merged ÛŒÚ© Ø¬Ø¯ÙˆÙ„ Ù…Ø³ØªÙ‚Ù„ Ø§Ø³Øª.

**Ù…Ø­Ø¯ÙˆØ¯ÛŒØª transcript Ø±Ù†Ú¯â€ŒÙ‡Ø§:** Ø®Ø±ÙˆØ¬ÛŒ ÙÛŒÙ„ØªØ±Ø´Ø¯Ù‡ Ø¯Ø± `reply.md` ÙÙ‚Ø· Ø³Ø·Ø± Ø¹Ù†ÙˆØ§Ù† `COLOR_ANNOTATIONS` Ø±Ø§ Ù†Ø´Ø§Ù† Ù…ÛŒâ€ŒØ¯Ù‡Ø¯ Ùˆ Ù‡ÛŒÚ† Ø³Ø·Ø± Ø³Ù„ÙˆÙ„ Ø±Ù†Ú¯ÛŒ ÛŒØ§ `COLOR_CELLS_PRINTED` Ù¾Ø³ Ø§Ø² Ø¢Ù† Ø¯Ø± transcript Ù‚Ø§Ø¨Ù„ Ù…Ø´Ø§Ù‡Ø¯Ù‡ Ù†ÛŒØ³Øª. Ø§Ø² Ø§ÛŒÙ† Ø±ÙˆØŒ ÙÙ‡Ø±Ø³Øª Ú©Ø§Ù…Ù„ red/blue/green annotationÙ‡Ø§ Ø¯Ø± Ø§ÛŒÙ† Ø§Ø¬Ø±Ø§ Ù‚Ø§Ø¨Ù„ Ø§Ø³ØªÙ†Ø§Ø¯ Ù†ÛŒØ³ØªØ› Ø¢Ù† Ø±Ø§ Ø§Ø² Ø®Ø±ÙˆØ¬ÛŒ Ù‚Ø¨Ù„ÛŒ ÛŒØ§ Ù…Ø®ØªØµØ§Øª Ú¯Ø²Ø§Ø±Ø´ 3 Ø­Ø¯Ø³ Ù†Ù…ÛŒâ€ŒØ²Ù†ÛŒÙ…. ÙØ§ÛŒÙ„ Ú©Ø§Ù…Ù„ Ù…Ø­Ù„ÛŒ `template_annotation_audit_full.txt` Ø§ÛŒØ¬Ø§Ø¯ Ø´Ø¯Ù‡ØŒ Ø§Ù…Ø§ Ù…Ø­ØªÙˆØ§ÛŒ Ø¢Ù† Ø¨Ù‡â€ŒØµÙˆØ±Øª Ú©Ø§Ù…Ù„ Ø¯Ø± Ù…Ø®Ø²Ù† Ø§Ø±Ø§Ø¦Ù‡ Ù†Ø´Ø¯Ù‡ Ø§Ø³Øª.

**Ù†ØªÛŒØ¬Ù‡:** Ù…Ø§Ù†Ø¹ ØªÚ©â€ŒØ´ÛŒØªÛŒ Ø¨ÙˆØ¯Ù† Ùˆ hash Ù†Ø³Ø®Ù‡Ù” ÙØ¹Ù„ÛŒ Ø±ÙØ¹ Ø´Ø¯. Ù…Ø§Ù†Ø¹ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Template Ù‡Ù†ÙˆØ² Ø¨Ø§Ù‚ÛŒ Ø§Ø³Øª: ÙÙ‡Ø±Ø³Øª Ú©Ø§Ù…Ù„ annotationÙ‡Ø§ Ùˆ Ù†Ù‚Ø´ Ø¢Ù†â€ŒÙ‡Ø§ (table title/header/sub-table) Ø¨Ø§ÛŒØ¯ Ø§Ø² ÙØ§ÛŒÙ„ Ú©Ø§Ù…Ù„ Ø®Ø±ÙˆØ¬ÛŒ Ù‚Ø§Ø¨Ù„ Ù…Ø´Ø§Ù‡Ø¯Ù‡ Ø´ÙˆØ¯Ø› Ø³Ù¾Ø³ bounds Ù‡Ø± Ø¬Ø¯ÙˆÙ„ Ø¨Ø§ÛŒØ¯ Ø¨Ø§ Ø¨Ø§Ø²Ø¨ÛŒÙ†ÛŒ Ø³Ø§Ø®ØªØ§Ø±ÛŒ Ùˆ ØªØµÙ…ÛŒÙ… Ù…Ø§Ù„Ú© ØªØ£ÛŒÛŒØ¯ Ø´ÙˆÙ†Ø¯. Ù‡ÛŒÚ† bounds ÛŒØ§ partition Ø¬Ø¯ÛŒØ¯ÛŒ Ø¯Ø± Ø§ÛŒÙ† Ø¨Ø®Ø´ ØªØµÙˆÛŒØ¨ Ù†Ø´Ø¯Ù‡ Ø§Ø³Øª. Task 033 Ù‡Ù…Ú†Ù†Ø§Ù† PARTIAL Ø§Ø³Øª. Ø¯Ø³ØªÛŒØ§Ø± XLSX Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² Ù†Ú©Ø±Ø¯ Ùˆ Ù‡ÛŒÚ† ØªØ³ØªÛŒ Ø§Ø¬Ø±Ø§ Ù†Ú©Ø±Ø¯.

## 8.32 Ø«Ø¨Øª Ø¯ÙØªØ± ØªØ£ÛŒÛŒØ¯ Ù‡Ù†Ø¯Ø³Ù‡Ù” 17 Ø¬Ø¯ÙˆÙ„ Ùˆ 15 Ø²ÛŒØ±Ø¬Ø¯ÙˆÙ„ â€” 2026-11-19

Ø§ÛŒÙ† Ø¯ÙØªØ±ØŒ Ù†Ù‚Ø§Ø· Ù…ÙˆØ±Ø¯Ù†ÛŒØ§Ø² Ø¨Ø±Ø§ÛŒ ØªØ£ÛŒÛŒØ¯/Ø§ØµÙ„Ø§Ø­ Ù…Ø§Ù„Ú© Ø±Ø§ Ø¬Ø¯Ø§ Ù…ÛŒâ€ŒÚ©Ù†Ø¯. **Ø§ÛŒÙ† ÙÙ‡Ø±Ø³Øª ØªØ£ÛŒÛŒØ¯Ø´Ø¯Ù‡ ÛŒØ§ Template Ù†Ù‡Ø§ÛŒÛŒ Ù†ÛŒØ³Øª**Ø› ÙÙ‚Ø· candidateÙ‡Ø§ÛŒ ØªØ§Ø±ÛŒØ®ÛŒ Ø¨Ø±Ø§ÛŒ Ø¨Ø§Ø²Ø¨ÛŒÙ†ÛŒ Ø±ÙˆÛŒ artifact ÙØ¹Ù„ÛŒ Ø§Ø³Øª.

### 8.32.1 Ø´Ú©Ø§Ù Ù‡ÙˆÛŒØª artifact

Ø³Ù‡ hash Ù…ØªÙØ§ÙˆØª Ø¯Ø± Ø´ÙˆØ§Ù‡Ø¯ Ù…ÙˆØ¬ÙˆØ¯ Ø§Ø³Øª Ùˆ Ù†Ø¨Ø§ÛŒØ¯ Ø¢Ù†â€ŒÙ‡Ø§ Ø±Ø§ ÛŒÚ© ÙØ§ÛŒÙ„ ÙˆØ§Ø­Ø¯ ÙØ±Ø¶ Ú©Ø±Ø¯:

- 69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06: workbook Ø¯Ùˆâ€ŒØ´ÛŒØªÛŒ Ú©Ù‡ Ú¯Ø²Ø§Ø±Ø´ Ù…Ø³ØªÙ‚ÛŒÙ… OOXML Ø´Ù…Ø§Ø±Ù‡Ù” 3 Ø±ÙˆÛŒ Ø¢Ù† Ø§Ø¬Ø±Ø§ Ø´Ø¯Ø› Ø´ÙˆØ§Ù‡Ø¯ Ù‡Ù†Ø¯Ø³ÛŒ Ø²ÛŒØ± Ø§Ø² Ù‡Ù…ÛŒÙ† Ú¯Ø²Ø§Ø±Ø´ Ø¢Ù…Ø¯Ù‡â€ŒØ§Ù†Ø¯.
- 95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0: hash Ø¯Ø±Ø¬â€ŒØ´Ø¯Ù‡ Ø¯Ø± annotation map Ùˆ audit Ù…ØªÙ†ÛŒ Ù‚Ø¨Ù„ÛŒ.
- 55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85: hash ÙØ§ÛŒÙ„ ÙØ¹Ù„ÛŒ Ø¯Ø± Ø§Ø¬Ø±Ø§ÛŒ 2026-11-19Ø› Ø§ÛŒÙ† Ø§Ø¬Ø±Ø§ ØªÚ©â€ŒØ´ÛŒØªÛŒ Ø¨ÙˆØ¯Ù†ØŒ used rangeØŒ RTL Ùˆ Ø®Ù„Ø§ØµÙ‡Ù” Border Ø±Ø§ Ø«Ø§Ø¨Øª Ù…ÛŒâ€ŒÚ©Ù†Ø¯ØŒ Ø§Ù…Ø§ transcript Ù‚Ø§Ø¨Ù„ Ù…Ø´Ø§Ù‡Ø¯Ù‡Ù” Ø¢Ù† ÙÙ‡Ø±Ø³Øª Ú©Ø§Ù…Ù„ annotationÙ‡Ø§ Ø±Ø§ Ù†Ø¯Ø§Ø±Ø¯.

Ù‡ÛŒÚ† worksheet-XML hash ÛŒØ§ ØªØ·Ø¨ÛŒÙ‚ Ù…Ø®ØªØµØ§Øª Ù…Ø³ØªÙ‚ÛŒÙ…ÛŒ Ø«Ø§Ø¨Øª Ù†Ù…ÛŒâ€ŒÚ©Ù†Ø¯ bounds Ùˆ fillÙ‡Ø§ÛŒ Ø§Ø³ØªØ®Ø±Ø§Ø¬â€ŒØ´Ø¯Ù‡ Ø§Ø² Ø¯Ùˆ hash Ù‚Ø¯ÛŒÙ…ÛŒâ€ŒØªØ± Ø¨Ø¯ÙˆÙ† ØªØºÛŒÛŒØ± Ø¨Ù‡ hash ÙØ¹Ù„ÛŒ ØªØ¹Ù„Ù‚ Ø¯Ø§Ø±Ù†Ø¯. Ø¨Ù†Ø§Ø¨Ø±Ø§ÛŒÙ† Ø¬Ø¯ÙˆÙ„ Ø²ÛŒØ± ÙÙ‚Ø· candidate ØªØ§Ø±ÛŒØ®ÛŒ Ø¨Ø±Ø§ÛŒ Ø¨Ø§Ø²Ø¨ÛŒÙ†ÛŒ Ø±ÙˆÛŒ artifact Ø¨Ø§ hash ÙØ¹Ù„ÛŒ Ø§Ø³Øª.

### 8.32.2 Ø¯ÙØªØ± candidate bounds Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø§ØµÙ„ÛŒ

| ID | Ø¹Ù†ÙˆØ§Ù† Ù‚Ø±Ù…Ø² | Candidate bounds ØªØ§Ø±ÛŒØ®ÛŒ | Ù†Ú©ØªÙ‡Ù” Ø¨Ø§Ø²Ø¨ÛŒÙ†ÛŒ |
|---|---|---|---|
| T01 | A8 | A10:D42 | Ù…Ø±Ø² mediumØ› header/Ø³Ù„ÙˆÙ„â€ŒÙ‡Ø§ÛŒ Ø¨ÛŒØ±ÙˆÙ† Ø§Ø² Ù‚Ø§Ø¨ Ø®ÙˆØ¯Ú©Ø§Ø± ÙˆØ§Ø±Ø¯ Ù†Ø´ÙˆÙ†Ø¯ |
| T02 | A58 | A60:D68 | Ù…Ø±Ø² mediumØ› extensionÙ‡Ø§ÛŒ Border Ù…ÙˆØ¬Ø¨ ØªÙˆØ³Ø¹Ù‡Ù” Ù…Ø­Ø¯ÙˆØ¯Ù‡ Ù†Ø´ÙˆÙ†Ø¯ |
| T03 | A77 | A79:C119 | Ù…Ø±Ø² mediumØ› Ø±Ø¯ÛŒÙ 95 ØªÚ©Ø±Ø§Ø±ÛŒ Ùˆ Ù†Ø§Ø¯ÛŒØ¯Ù‡â€ŒÚ¯Ø±ÙØªÙ†ÛŒ Ø§Ø³Øª |
| T04 | A128 | A130:L165 | Ù…Ø±Ø² mediumØ› Ø¨Ù„ÙˆÚ© Ø³ÛŒØ§Ù‡ A131:L151 Ø·Ø¨Ù‚ ØªØµÙ…ÛŒÙ… Ù…Ø§Ù„Ú© excluded Ø§Ø³Øª |
| T05 | A174 | A176:D213 | Ù…Ø±Ø² medium |
| T06 | A236 | A238:I253 | Ù…Ø±Ø² mediumØ› Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ 243â€“244 Ø³ÛŒØ§Ù‡/Ø¨Ø¯ÙˆÙ† fill Ø§Ø² extraction Ø®Ø§Ø±Ø¬â€ŒØ§Ù†Ø¯ |
| T07 | A264 | A266:C275 | Ù…Ø±Ø² medium |
| T08 | A277 | A279:B283 | Ù…Ø±Ø² mediumØ› A297:D299 Ø¨ÛŒØ±ÙˆÙ† Ø§Ø² Ù…Ø­Ø¯ÙˆØ¯Ù‡ Ùˆ ØºÛŒØ±Ù‚Ø§Ø¨Ù„ Ø§Ø³ØªØ®Ø±Ø§Ø¬ Ø§Ø³Øª |
| T09 | A300 | A302:C308 | Ù…Ø±Ø² mediumØ› B302 Ø¢Ø¨ÛŒ Ù†ÛŒØ³Øª |
| T10 | A311 | A313:D332 | Ù…Ø±Ø² medium |
| T11 | A334 | A336:C339 | Ù…Ø±Ø² medium |
| T12 | A351 | A353:I358 | Ù…Ø±Ø² medium |
| T13 | A359 | A361:C367 | Ù…Ø±Ø² mediumØ› Ø±Ø¯ÛŒÙ 364 Ø¨Ø¯ÙˆÙ† fill Ùˆ excluded Ø§Ø³Øª |
| T14 | A374 | A376:C378 | Ù…Ø±Ø² medium |
| T15 | A384 | A386:C387 | Ù…Ø±Ø² medium |
| T16 | A393 | A395:C398 | Ù…Ø±Ø² thinØ› Ù¾ÛŒÙˆØ³ØªÚ¯ÛŒ Ù‚Ø§Ø¨ Ø±ÙˆÛŒ ÙØ§ÛŒÙ„ ÙØ¹Ù„ÛŒ Ø¯ÙˆØ¨Ø§Ø±Ù‡ Ø¯ÛŒØ¯Ù‡ Ø´ÙˆØ¯ |
| T17 | A403 | A404:E405 | Ù…Ø±Ø² thinØ› Ø§Ø³ØªØ«Ù†Ø§ÛŒ Ù…Ø¹ØªØ¨Ø± Ø¨Ø¯ÙˆÙ† Ø³ØªÙˆÙ† Ø²Ø±Ø¯ |

### 8.32.3 Ø¯ÙØªØ± candidate Ø²ÛŒØ±Ø¬Ø¯ÙˆÙ„â€ŒÙ‡Ø§

Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ Ø²ÛŒØ± Ø§Ø² ØªØ±ØªÛŒØ¨ markerÙ‡Ø§ÛŒ Ø³Ø¨Ø² Ø¯Ø± annotation map ØªØ§Ø±ÛŒØ®ÛŒ Ø¨Ù‡â€ŒØ¯Ø³Øª Ø¢Ù…Ø¯Ù‡â€ŒØ§Ù†Ø¯. Ø³ØªÙˆÙ†â€ŒÙ‡Ø§ÛŒ Ø¯Ù‚ÛŒÙ‚ Ù‡Ø± Ø²ÛŒØ±Ø¬Ø¯ÙˆÙ„ Ùˆ Ø§ØªØµØ§Ù„ Header Ø¢Ù† Ù‡Ù†ÙˆØ² Ù…Ø³ØªÙ‚Ù„ Ø§Ø² Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” parent ØªØ£ÛŒÛŒØ¯ Ù†Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯.

| Parent | Marker Ø³Ø¨Ø² | Candidate row partition | Ø³ØªÙˆÙ†â€ŒÙ‡Ø§ÛŒ Ø¯Ù‚ÛŒÙ‚ |
|---|---|---:|---|
| T01 | A12 | 12â€“31 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T01 | A32 | 32â€“34 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T01 | A35 | 35â€“42 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T02 | A63 | 63â€“68 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T03 | A81 | 81â€“94 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T03 | A96 | 96â€“107 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T03 | A108 | 108â€“119 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T04 | A152 | 152â€“165 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T05 | A178 | 178â€“181 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T05 | A182 | 182â€“190 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T05 | A191 | 191â€“213 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T07 | A268 | 268â€“275 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T10 | A314 | 314â€“332 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T13 | A362 | 362â€“365 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |
| T13 | A366 | 366â€“367 | Ù†ÛŒØ§Ø²Ù…Ù†Ø¯ ØªØ£ÛŒÛŒØ¯ |

ØªØµÙ…ÛŒÙ…â€ŒÙ‡Ø§ÛŒ Ù‚Ø¨Ù„ÛŒ Ù…Ø§Ù„Ú© Ú©Ù‡ Ø¨Ø§ÛŒØ¯ Ø¯Ø± ØªØ£ÛŒÛŒØ¯ Ù‡Ù†Ø¯Ø³Ù‡ Ø­ÙØ¸ Ø´ÙˆÙ†Ø¯:
- T02 Ø±Ø¯ÛŒÙ 62 Ù…ØªØ¹Ù„Ù‚ Ø¨Ù‡ parent Ø§Ø³Øª Ùˆ Ø¯Ø§Ø®Ù„ Ø²ÛŒØ±Ø¬Ø¯ÙˆÙ„ A63 Ù‚Ø±Ø§Ø± Ù†Ù…ÛŒâ€ŒÚ¯ÛŒØ±Ø¯.
- T03 Ø±Ø¯ÛŒÙ 95 header ØªÚ©Ø±Ø§Ø±ÛŒ Ø§Ø³Øª Ùˆ Ø²ÛŒØ±Ø¬Ø¯ÙˆÙ„ Ø¯Ø§Ø±Ø§ÛŒÛŒâ€ŒÙ‡Ø§ Ø¯Ø± 94 Ù¾Ø§ÛŒØ§Ù† Ù…ÛŒâ€ŒÛŒØ§Ø¨Ø¯.
- T13 Ø±Ø¯ÛŒÙ 364 Ø¨Ø¯ÙˆÙ† fill Ø§Ø³Øª Ùˆ extraction Ù†Ù…ÛŒâ€ŒØ´ÙˆØ¯.
- Ù‡Ø± Ù…Ø®ØªØµØ§Øª gray Ø¯Ù‚ÛŒÙ‚Ø§Ù‹ ÛŒÚ© owner node Ø¯Ø§Ø±Ø¯Ø› parent Ùˆ child Ù†Ø¨Ø§ÛŒØ¯ ÛŒÚ© Ù…Ø®ØªØµØ§Øª Ø±Ø§ Ø¯ÙˆØ¨Ø§Ø±Ù‡ Ù…Ø§Ù„Ú© Ø´ÙˆÙ†Ø¯.
- Ø³ØªÙˆÙ†â€ŒÙ‡Ø§ÛŒ child Ù†Ø¨Ø§ÛŒØ¯ Ø§Ø² Ø¹Ø±Ø¶ parent ÛŒØ§ Ù…Ù‚Ø¯Ø§Ø±Ù‡Ø§ÛŒ uncolored Ø­Ø¯Ø³ Ø²Ø¯Ù‡ Ø´ÙˆÙ†Ø¯.

### 8.32.4 Ù…Ø¹ÛŒØ§Ø± Ø¨Ø³ØªÙ‡â€ŒØ´Ø¯Ù† ØªØ£ÛŒÛŒØ¯ Ù‡Ù†Ø¯Ø³Ù‡

Ø¨Ø±Ø§ÛŒ Ù‡Ø± ÛŒÚ© Ø§Ø² 17 Ø¬Ø¯ÙˆÙ„ØŒ Ù…Ø§Ù„Ú© Ø¨Ø§ÛŒØ¯ bounds Ú©Ø§Ù…Ù„ (Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ØŒ Ø´Ø§Ù…Ù„ Ø³ØªÙˆÙ† Ø¢ØºØ§Ø²/Ù¾Ø§ÛŒØ§Ù†) Ø±Ø§ Ø¨Ø±Ø§ÛŒ hash ÙØ¹Ù„ÛŒ 55266751...4325db85 ØªØ£ÛŒÛŒØ¯ ÛŒØ§ Ø§ØµÙ„Ø§Ø­ Ú©Ù†Ø¯. Ø¨Ø±Ø§ÛŒ Ù‡Ø± ÛŒÚ© Ø§Ø² 15 Ø²ÛŒØ±Ø¬Ø¯ÙˆÙ„ Ù†ÛŒØ² Ø¨Ø§ÛŒØ¯ Ø¨Ø§Ø²Ù‡Ù” Ø±Ø¯ÛŒÙ Ùˆ Ø³ØªÙˆÙ†ØŒ Ø±Ø§Ø¨Ø·Ù‡Ù” Header (Ù…ÙˆØ±ÙˆØ«ÛŒ/Ù…Ø³ØªÙ‚Ù„) Ùˆ ØªØ¹Ù„Ù‚ gray cells Ø±Ø§ ØªØ£ÛŒÛŒØ¯ ÛŒØ§ Ø§ØµÙ„Ø§Ø­ Ú©Ù†Ø¯. ØªØ£ÛŒÛŒØ¯ Ú©Ù„ÛŒ Ø¨Ø¯ÙˆÙ† Ø§ØªØµØ§Ù„ Ø¨Ù‡ hash ÙØ¹Ù„ÛŒ ÛŒØ§ Ø¨Ø¯ÙˆÙ† Ù¾ÙˆØ´Ø´ Ù‡Ù…Ù‡Ù” Ø±Ø¯ÛŒÙâ€ŒÙ‡Ø§ÛŒ Ø¯ÙØªØ±ØŒ Ø§ÛŒÙ† gate Ø±Ø§ Ù†Ù…ÛŒâ€ŒØ¨Ù†Ø¯Ø¯.

Ù¾Ø³ Ø§Ø² Ø«Ø¨Øª ØªØ£ÛŒÛŒØ¯:
1. annotation audit Ú©Ø§Ù…Ù„ Ø±ÙˆÛŒ Ù‡Ù…Ø§Ù† artifact Ùˆ hash Ø§Ø¬Ø±Ø§ Ø´ÙˆØ¯ Ùˆ Ø®Ø±ÙˆØ¬ÛŒ Ú©Ø§Ù…Ù„ red/blue/green/yellow/gray/black Ø¨Ù‡ Ù…Ø®Ø²Ù† Ø¨Ø±Ø³Ø¯Ø› theme-based black fill Ù†ÛŒØ² Ø¨Ø§ÛŒØ¯ Ø¯Ø± Ø·Ø¨Ù‚Ù‡â€ŒØ¨Ù†Ø¯ÛŒ Ù„Ø­Ø§Ø¸ Ø´ÙˆØ¯.
2. Ù†Ù‚Ø´Ù‡Ù” Ù…Ø®ØªØµØ§Øª Ø§Ø² Ø±ÙˆÛŒ ØªØ£ÛŒÛŒØ¯ Ù…Ø§Ù„Ú© Ø¨Ø§Ø²ØªÙˆÙ„ÛŒØ¯ Ø´ÙˆØ¯Ø› Ø§Ù†ØªØ¸Ø§Ø± ÙØ¹Ù„ÛŒ 459 gray cells Ùˆ 60 vertical spans ØµØ±ÙØ§Ù‹ reconciliation ØªØ§Ø±ÛŒØ®ÛŒ Ø§Ø³ØªØŒ Ù†Ù‡ invariant ØªØ­Ù…ÛŒÙ„ÛŒ.
3. validator Ù…Ø³ØªÙ‚Ù„ Ø«Ø§Ø¨Øª Ú©Ù†Ø¯ Ù‡Ø± Ù…Ø®ØªØµØ§Øª Ù…Ø«Ø¨Øª Ø¯Ù‚ÛŒÙ‚Ø§Ù‹ ÛŒÚ© owner node Ø¯Ø§Ø±Ø¯ØŒ Ù‡ÛŒÚ† Ø³Ù„ÙˆÙ„ uncolored/black ÙˆØ§Ø±Ø¯ Ù†Ø´Ø¯Ù‡ØŒ blank-gray Ø­ÙØ¸ Ø´Ø¯Ù‡ Ùˆ union parent/descendant duplicate Ù†Ø¯Ø§Ø±Ø¯.
4. Ø³Ù¾Ø³ Template Ù‡Ù…Ø§Ù† sample Ø¨Ø§ deterministic worksheet identity Ùˆ Header/row-axis matching Ø§Ø¹ØªØ¨Ø§Ø±Ø³Ù†Ø¬ÛŒ Ø´ÙˆØ¯Ø› workbook Ù…Ø³ØªÙ‚Ù„ Ø¯ÙˆØ±Ù‡Ù” Ø¨Ø¹Ø¯ Ù‡Ù…Ú†Ù†Ø§Ù† gate Ø¬Ø¯Ø§Ú¯Ø§Ù†Ù‡Ù” drift Ø§Ø³Øª.

**ÙˆØ¶Ø¹ÛŒØª:** Ù‡ÛŒÚ† bounds ÛŒØ§ child-column range Ø¯Ø± Ø§ÛŒÙ† Ø¨Ø®Ø´ approved Ù†ÛŒØ³Øª. DB-ING-006 / Task 033 Ù‡Ù…Ú†Ù†Ø§Ù† PARTIAL. Ø§ÛŒÙ† Ø«Ø¨Øª ÙÙ‚Ø· Ù…Ø³ØªÙ†Ø¯Ø§Øª review Ø±Ø§ Ø³Ø§Ø®ØªØ› workbook Ø¨Ø§Ø²/ØªØºÛŒÛŒØ± Ø¯Ø§Ø¯Ù‡ Ù†Ø´Ø¯ØŒ Ú©Ø¯/ORM/schema/migration/DB ØªØºÛŒÛŒØ± Ù†Ú©Ø±Ø¯ Ùˆ ØªØ³ØªÛŒ Ø§Ø¬Ø±Ø§ Ù†Ø´Ø¯.

## 8.33 â€” Ø§Ø¬Ø±Ø§ÛŒ audit Ø±ÙˆÛŒ workbook Ù†Ù‡Ø§ÛŒÛŒ Ùˆ matcher Ù‚Ø·Ø¹ÛŒ fail-closed â€” 2026-11-20

### Artifact and full annotation audit

ÙØ§ÛŒÙ„ Ù…Ø¨Ù†Ø§ Ù‡Ù…Ø§Ù† workbook Ù†Ù‡Ø§ÛŒÛŒ `excel/parsian_periodic.xlsx` Ø§Ø³ØªØ› ÙØ§ÛŒÙ„ Ø¢Ø²Ù…Ø§ÛŒØ´ÛŒ ÛŒØ§ Ù†Ø³Ø®Ù‡Ù” Ù‚Ø¯ÛŒÙ…ÛŒ Ø¬Ø§ÛŒÚ¯Ø²ÛŒÙ† Ù†Ø´Ø¯. SHA-256 Ù¾ÛŒØ´ Ùˆ Ù¾Ø³ Ø§Ø² audit Ø¨Ø±Ø§Ø¨Ø± `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85` Ùˆ Ø§Ù†Ø¯Ø§Ø²Ù‡ 34,450 bytes Ø§Ø³Øª. Reader Ø¢Ù† Ø±Ø§ Ù¾Ø°ÛŒØ±ÙØª: ÛŒÚ© worksheet Ø¨Ù‡ Ù†Ø§Ù… `Recovered_Sheet1`ØŒ used range Ø¨Ø±Ø§Ø¨Ø± `A1:L411`ØŒ 101 merged ranges Ùˆ `right_to_left=True`.

ÙØ±Ù…Ø§Ù† Ú©Ø§Ù…Ù„ Ø§Ø¬Ø±Ø§Ø´Ø¯Ù‡:

```powershell
$env:PYTHONIOENCODING='utf-8'
.\.venv\Scripts\python.exe -m src.scripts.excel_template_annotation_audit --max-color-cells 2000 --candidate-register database/reports/parsian_template_candidate_register.json --candidate-audit-json database/reports/parsian_template_candidate_audit_current.json excel/parsian_periodic.xlsx *> database/reports/template_annotation_audit_parsian_current.txt
```

Ø®Ø±ÙˆØ¬ÛŒ Ù†Ù‡Ø§ÛŒÛŒ: exit code 0Ø› `Reader: ACCEPTED`Ø› hash Ø¨Ø§Ù„Ø§Ø› `THICK_OUTSIDE_RECTANGLES count=0` (Ø¯Ø± ÙØ§ÛŒÙ„ Ù‡ÛŒÚ† Ù‚Ø§Ø¨ Ø¨Ø§ style Ø¯Ù‚ÛŒÙ‚ `thick` Ù†ÛŒØ³Øª)Ø› `BORDER_SIDE_STYLE_COUNTS` Ø¯Ø± transcript Ù‡Ù…Ù‡Ù” borderÙ‡Ø§ Ø±Ø§ Ø¨Ø§ Ù…Ø®ØªØµØ§Øª Ù†Ú¯Ù‡ Ù…ÛŒâ€ŒØ¯Ø§Ø±Ø¯Ø› `COLOR_CELLS_PRINTED=1656`Ø› `THICK_BORDER_CELLS_COUNT=0`Ø› `CANDIDATE_REVIEW_STATUS=REVIEW_READY`.

Audit fillÙ‡Ø§ Ø±Ø§ Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø§Ø² artifact Ø´Ù…Ø±Ø¯: 17 Ø³Ù„ÙˆÙ„ `RED_TITLE`ØŒ 15 `GREEN_SUBTABLE_MARKER`ØŒ 459 `GRAY_POSITIVE`ØŒ 489 `BLACK_THEME` (theme=1)ØŒ 178 `YELLOW_OPTIONAL`ØŒ 96 `BLUE_HEADER` Ø¨Ø§ RGB `FF0197C8` Ùˆ 4 fill Ø¢Ø¨ÛŒ Ø¯ÛŒÚ¯Ø± Ø¨Ø§ RGB `FF0070C0`. Ø¹Ø¯Ø¯ Ø³ÛŒØ§Ù‡ ÙˆØ§Ù‚Ø¹ÛŒ Ø±ÙˆÛŒ workbook ÙØ¹Ù„ÛŒ 489 Ø§Ø³ØªØ› Ø¹Ø¯Ø¯ ØªØ§Ø±ÛŒØ®ÛŒ 492 Ùˆ Ø§Ù†ØªØ¸Ø§Ø± 60 span Ø¨Ù‡â€ŒØ¹Ù†ÙˆØ§Ù† invariant Ø§Ø³ØªÙØ§Ø¯Ù‡ Ù†Ø´Ø¯Ù‡â€ŒØ§Ù†Ø¯. transcript Ú©Ø§Ù…Ù„ Ø±Ù†Ú¯/ÙÙˆÙ†Øª/Ù…Ø®ØªØµØ§ØªØŒ border-sideÙ‡Ø§ Ùˆ merged ranges Ø¯Ø± `template_annotation_audit_parsian_current.txt` Ø§Ø³Øª.

### Candidate geometry and ownership

`parsian_template_candidate_register.json` Ù…Ù†Ø¨Ø¹ Ù…Ø§Ø´ÛŒÙ†ÛŒÙ 17 parent bounds Ùˆ 15 green-row partition Ø§Ø³Øª. `parsian_template_candidate_audit_current.json` Ù‡Ù…Ø§Ù†â€ŒÙ‡Ø§ Ø±Ø§ Ø±ÙˆÛŒ workbook Ùˆ hash ÙØ¹Ù„ÛŒ ØªØ·Ø¨ÛŒÙ‚ Ù…ÛŒâ€ŒØ¯Ù‡Ø¯ Ùˆ Ø¨Ø±Ø§ÛŒ Ù‡Ø± parent Ù…Ø­Ø¯ÙˆØ¯Ù‡Ù” A1ØŒ Ø³ØªÙˆÙ† Ø´Ø±ÙˆØ¹/Ù¾Ø§ÛŒØ§Ù†ØŒ header candidate Ùˆ Ù¾ÛŒÙˆØ³ØªÚ¯ÛŒ Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ Ø±Ø§ Ú¯Ø²Ø§Ø±Ø´ Ù…ÛŒâ€ŒÚ©Ù†Ø¯. Ø¨Ø±Ø§ÛŒ Ù‡Ø± childØŒ Ù…Ø®ØªØµØ§Øª Ø¯Ù‚ÛŒÙ‚ØŒ column range Ù…Ø´ØªÙ‚ Ø§Ø² candidate parentØŒ marker Ø³Ø¨Ø² Ùˆ Ø±Ø§Ø¨Ø·Ù‡Ù” Ù¾ÛŒØ´Ù†Ù‡Ø§Ø¯ÛŒ `PARENT_HEADER_CANDIDATE` Ø¨Ø§ header Ù…Ø­Ø¯Ø¯ Ù‡Ù…Ø§Ù† parent Ø±Ø§ Ø«Ø¨Øª Ù…ÛŒâ€ŒÚ©Ù†Ø¯. Ø§ÛŒÙ† Ø±Ø§Ø¨Ø·Ù‡ Ùˆ bounds Ù‡Ù…Ú†Ù†Ø§Ù† **candidate** Ù‡Ø³ØªÙ†Ø¯ Ùˆ Ù…Ø§Ù„Ú© Ø¢Ù†â€ŒÙ‡Ø§ Ø±Ø§ approved Ù†Ú©Ø±Ø¯Ù‡ Ø§Ø³Øª.

Ø¨Ø±Ø±Ø³ÛŒ Ù…Ø§Ø´ÛŒÙ†ÛŒ: 17 parent Ùˆ 15 partitionØ› Ù‡Ø± 17 Ù‚Ø§Ø¨ candidate Ú†Ù‡Ø§Ø± Ø¶Ù„Ø¹ Ù¾ÛŒÙˆØ³ØªÙ‡Ù” `medium` Ø¯Ø§Ø±Ù†Ø¯Ø› Ù‡ÛŒÚ† overlap Ø¨ÛŒÙ† parentÙ‡Ø§ ÛŒØ§ sibling partitionÙ‡Ø§ Ø¯ÛŒØ¯Ù‡ Ù†Ø´Ø¯Ø› Ù‡Ø± 459 gray-positive cell Ø¯Ù‚ÛŒÙ‚Ø§Ù‹ ÛŒÚ© owner Ø¯Ø§Ø±Ø¯Ø› `unowned_gray_cells=[]` Ùˆ `duplicate_ownership=[]`. Parent owner ÙÙ‚Ø· gray cells Ø¯Ø§Ø®Ù„ parent ÙˆÙ„ÛŒ Ø®Ø§Ø±Ø¬ Ø§Ø² child ranges Ø±Ø§ Ù…ÛŒâ€ŒÚ¯ÛŒØ±Ø¯Ø› child ÙÙ‚Ø· gray cells Ø¯Ø§Ø®Ù„ partition Ø®ÙˆØ¯Ø´ Ø±Ø§ Ù…ÛŒâ€ŒÚ¯ÛŒØ±Ø¯. Ø§ÛŒÙ† Ù…Ø§Ù„Ú©ÛŒØªØŒ semantic mapping Ù†ÛŒØ³Øª.

### Deterministic matcher and tests

Matcher Ø¹Ù…ÙˆÙ…ÛŒ Ùˆ Ø¨Ø¯ÙˆÙ† Ø§Ø«Ø± Ø¬Ø§Ù†Ø¨ÛŒ Ø¯Ø± `src/ingestion/excel/deterministic_matcher.py` Ø§Ø¶Ø§ÙÙ‡ Ø´Ø¯. Matcher ÙÙ‚Ø· template Ù†Ø³Ø®Ù‡â€ŒØ¯Ø§Ø± Ùˆ ØµØ±ÛŒØ­Ø§Ù‹ approved Ø±Ø§ Ù…ÛŒâ€ŒÙ¾Ø°ÛŒØ±Ø¯Ø› worksheet identityØŒ title/header text Ùˆ partition marker Ø±Ø§ Ø¨Ù‡â€ŒØµÙˆØ±Øª exact/fixed Ø¨Ø±Ø±Ø³ÛŒ Ù…ÛŒâ€ŒÚ©Ù†Ø¯Ø› template/hash ÙˆØ±ÙˆØ¯ÛŒ Ø±Ø§ Ø¯Ø± Ù†ØªÛŒØ¬Ù‡ Ø«Ø¨Øª Ù…ÛŒâ€ŒÚ©Ù†Ø¯Ø› ambiguityØŒ coordinate driftØŒ overlap Ø¯Ø± owned rangesØŒ bounds Ù†Ø§Ù…Ø¹ØªØ¨Ø± ÛŒØ§ fingerprint Ù†Ø§Ù…Ù†Ø·Ø¨Ù‚ Ø±Ø§ fail-closed Ø±Ø¯ Ù…ÛŒâ€ŒÚ©Ù†Ø¯. Ù‡ÛŒÚ† Ø±Ù†Ú¯/BorderÛŒ Ø¯Ø± runtime matching Ø¨Ù‡ Ú©Ø§Ø± Ù†Ù…ÛŒâ€ŒØ±ÙˆØ¯. ØªØ³Øªâ€ŒÙ‡Ø§ fixture Ù…ØµÙ†ÙˆØ¹ÛŒ Ø¯Ø§Ø±Ù†Ø¯ Ùˆ matcher Ø¨Ù‡ workbook Parsian ÙˆØµÙ„ ÛŒØ§ Ø¨Ø§ candidateÙ‡Ø§ÛŒ Ø¢Ù† Ø§Ø¬Ø±Ø§ Ù†Ø´Ø¯Ù‡ Ø§Ø³ØªØŒ Ú†ÙˆÙ† approval Ù„Ø§Ø²Ù… Ù…ÙˆØ¬ÙˆØ¯ Ù†ÛŒØ³Øª.

ÙØ±Ù…Ø§Ù† ØªØ³Øª Ø§ÛŒØ²ÙˆÙ„Ù‡: `.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task033_matching_20261120 src/tests/test_excel_template_matching.py` â€” **7 passed in 1.08s**. Ø³Ù†Ø§Ø±ÛŒÙˆÙ‡Ø§: match Ø¯Ù‚ÛŒÙ‚ Ùˆ trace hashÙ‡Ø§ØŒ template ØªØ£ÛŒÛŒØ¯Ù†Ø´Ø¯Ù‡ØŒ anchor Ù…Ø¨Ù‡Ù…ØŒ fingerprint Ù†Ø§Ù…Ù†Ø·Ø¨Ù‚ØŒ overlap Ù…Ø§Ù„Ú©ÛŒØªØŒ partition Ø®Ø§Ø±Ø¬ parentØŒ Ùˆ ØªØºÛŒÛŒØ± template hash.

### Status and gates

Task 033 / DB-ING-006 Ù‡Ù…Ú†Ù†Ø§Ù† **PARTIAL** Ø§Ø³Øª. Ø§ÛŒÙ† Ø§Ø¬Ø±Ø§ gateÙ‡Ø§ÛŒ hash Ø¬Ø§Ø±ÛŒØŒ audit Ú©Ø§Ù…Ù„ ÙØ§ÛŒÙ„ØŒ Ùˆ Ù…Ø§Ø´ÛŒÙ†ÛŒâ€ŒÚ©Ø±Ø¯Ù† Ú©Ù†ØªØ±Ù„ overlap/ownership Ø±Ø§ Ø¨Ø³Øª. ØªØ£ÛŒÛŒØ¯ Ù…Ø§Ù„Ú© Ø¨Ø±Ø§ÛŒ ØªÙ…Ø§Ù… 17 bounds Ùˆ 15 partition Ùˆ header inheritanceØŒ workbook Ù…Ø³ØªÙ‚Ù„ Ø¯ÙˆØ±Ù‡Ù” Ø¨Ø¹Ø¯ Ø¨Ø±Ø§ÛŒ driftØŒ semantic approvalÙ‡Ø§ÛŒ Metric/currency/scale/period/duration_basis Ùˆ Ù¾ÛŒØ§Ø¯Ù‡â€ŒØ³Ø§Ø²ÛŒ writer transactional Ù‡Ù…Ú†Ù†Ø§Ù† Ø¨Ø§Ø²Ù†Ø¯. Ù‡ÛŒÚ† mapping Ù¾ÛŒØ´Ù†Ù‡Ø§Ø¯ÛŒ Ø¨Ù‡ mapping Ø§Ø¬Ø±Ø§ÛŒÛŒ ØªØ¨Ø¯ÛŒÙ„ Ù†Ø´Ø¯Ø› Ù‡ÛŒÚ† observation Ú©Ø§Ù†Ù†ÛŒÚ©Ø§Ù„ Ù†ÙˆØ´ØªÙ‡ Ù†Ø´Ø¯. Excel-to-canonical persistence Ù‡Ù†ÙˆØ² **Ø¢Ù…Ø§Ø¯Ù‡ Ù†ÛŒØ³Øª**. Ù…Ø³ÛŒØ± PDF/RawØŒ legacy schemaØŒ ORMØŒ schemaØŒ migration Ùˆ Ø¯ÛŒØªØ§Ø¨ÛŒØ³ ÙˆØ§Ù‚Ø¹ÛŒ Ø¯Ø³Øªâ€ŒÙ†Ø®ÙˆØ±Ø¯Ù‡ Ù…Ø§Ù†Ø¯Ù†Ø¯.

ÛŒØ§Ø¯Ø¯Ø§Ø´Øª Ø§Ø¬Ø±Ø§: ÙØ±Ø§Ø®ÙˆØ§Ù†ÛŒ Ù…Ø³ØªÙ‚ÛŒÙ… `python src/scripts/...` Ø¨Ù‡ Ø¹Ù„Øª `ModuleNotFoundError: src` Ø´Ú©Ø³Øª Ø®ÙˆØ±Ø¯Ø› ÙØ±Ø§Ø®ÙˆØ§Ù†ÛŒ module Ø¨Ø¯ÙˆÙ† `PYTHONIOENCODING=utf-8` Ù†ÛŒØ² Ù‡Ù†Ú¯Ø§Ù… Ú†Ø§Ù¾ Ù…ØªÙ† ÙØ§Ø±Ø³ÛŒ Ø¨Ø§ `UnicodeEncodeError` Ù…ØªÙˆÙ‚Ù Ø´Ø¯. Ø§Ø¬Ø±Ø§ÛŒ Ù†Ù‡Ø§ÛŒÛŒ Ø¨Ø§Ù„Ø§ Ù‡Ø± Ø¯Ùˆ Ù…Ø´Ú©Ù„ invocation/encoding Ø±Ø§ Ø±ÙØ¹ Ú©Ø±Ø¯ Ùˆ audit Ú©Ø§Ù…Ù„ Ø±Ø§ Ø¨Ø§ exit code ØµÙØ± ØªÙˆÙ„ÛŒØ¯ Ú©Ø±Ø¯.

Regression run after the initial focused matcher run: `.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task033_final_verify_20261120 src/tests/test_excel_template_matching.py src/tests/test_excel_source_reader.py src/tests/test_excel_observation_dto.py` â€” **37 passed in 1.36s**, exit code 0.


## PROMPT 3 follow-up review â€” 2026-12-02

Ø¨Ø± Ø§Ø³Ø§Ø³ register Ùˆ Ø§Ø³Ù†Ø§Ø¯ Ù…ÙˆØ¬ÙˆØ¯ØŒ 17 parent bounds Ùˆ 15 partition Ù‡Ù†ÙˆØ² candidate Ù‡Ø³ØªÙ†Ø¯Ø› DB-DES-008 ØªØµØ±ÛŒØ­ Ù…ÛŒâ€ŒÚ©Ù†Ø¯ Ú©Ù‡ spot-check Ù…Ø§Ù„Ú© blanket approval Ù†ÛŒØ³Øª Ùˆ ØªØ£ÛŒÛŒØ¯ Ú©Ø§Ù…Ù„ geometry Ùˆ workbook Ù…Ø³ØªÙ‚Ù„ Ø¯ÙˆØ±Ù‡Ù” Ø¨Ø¹Ø¯ Ø¨Ø±Ø§ÛŒ drift Ù‡Ù…Ú†Ù†Ø§Ù† gate Ù‡Ø³ØªÙ†Ø¯. workbook Ø¯Ø± Ø§ÛŒÙ† review Ù…Ø³ØªÙ‚ÛŒÙ…Ø§Ù‹ Ø¨Ø§Ø² ÛŒØ§ Ø¨Ø±Ø±Ø³ÛŒ Ù†Ø´Ø¯.

Ø¯Ø± runtimeØŒ `TemplateVersion` Ø¨Ù‡ company Ùˆ report type Ù…ØªØµÙ„ Ù†ÛŒØ³Øª Ùˆ catalog/resolver ÙØ¹Ø§Ù„ Ùˆ UI Ù…Ø¯ÛŒØ±ÛŒØª template Ù¾ÛŒØ¯Ø§ Ù†Ø´Ø¯. `src/ui` ÙÙ‚Ø· UI ØªØ§Ø±ÛŒØ®Ú†Ù‡Ù” Ø³Ù‡Ù… Ø±Ø§ Ø¯Ø§Ø±Ø¯. Ù…Ø¯Ù„ relational template Ùˆ lifecycle Ø¯Ø± DB-DES-008 ØµØ±ÙØ§Ù‹ proposal Ø§Ø³ØªØ› Ø¯Ø± Ø§ÛŒÙ† review ORMØŒ migration ÛŒØ§ policy ØªØ§Ø²Ù‡â€ŒØ§ÛŒ Ø§Ø² Ø¢Ù† Ø§Ø³ØªÙ†ØªØ§Ø¬ Ù†Ø´Ø¯. Matcher Ùˆ adapter Ù…ÙˆØ¬ÙˆØ¯Ù†Ø¯ØŒ Ø§Ù…Ø§ production template Ùˆ semantic mapping Ø¨Ø±Ø§ÛŒ Parsian Ø³Ø§Ø®ØªÙ‡ ÛŒØ§ ÙØ¹Ø§Ù„ Ù†Ø´Ø¯.

Task 033 / DB-ING-006 **PARTIAL** Ù…ÛŒâ€ŒÙ…Ø§Ù†Ø¯. Ù‡ÛŒÚ† ØªØ³ØªØŒ workbookØŒ Ú©Ø¯ØŒ ORMØŒ schemaØŒ migration ÛŒØ§ Ø¯ÛŒØªØ§Ø¨ÛŒØ³ÛŒ Ø¯Ø± Ø§ÛŒÙ† review Ø§Ø¬Ø±Ø§/ØªØºÛŒÛŒØ± Ù†Ø´Ø¯.

## PROMPT 4 implementation â€” company/report template lifecycle resolver â€” 2026-12-03

The runtime gap identified above is partly closed by a pure resolver in `src/ingestion/excel/template_catalog.py`. Template versions are immutable records bound to one company and report type, with explicit DRAFT / APPROVED / RETIRED state, an approval reference for APPROVED entries, unique version identity and explicit supersession links. Resolution uses only exact scope and requires exactly one compatible APPROVED version. Missing, inactive, ambiguous, malformed or incompatible catalogs fail closed. The Excel adapter and canonical writer entry point now require this catalog snapshot and the requested scope; semantic selections outside that scope reject the complete batch.

This does not implement a persistent catalog, owner approval authority, ORM, migration or management UI. DB-DES-008 remains PROPOSED. Its unresolved physical/UI choices are documented in that report and the Master Packet. No application shell exists to host a connected management UI. No Parsian geometry or semantic mapping was approved or promoted; the Parsian register remains `CANDIDATE_ONLY_NOT_APPROVED`. Independent-period drift evidence, authenticated semantic/temporal mappings and representative end-to-end acceptance remain open. Task 033 stays **PARTIAL**, and no production readiness is claimed.

Synthetic regression definitions are in `src/tests/test_excel_template_catalog.py`, `src/tests/test_excel_adapter.py` and `src/tests/test_canonical_writer.py`. They were not run. No workbook or database was opened, and no migration or Git operation was performed.

## PROMPT 5 status — 2026-12-03

The normalized catalog schema and persistent matcher repository are now implemented at source level. The repository can materialize declared table/subtable bounds, exact title/header literals and extraction/exclusion ranges. It does not establish semantic column mappings or approve candidate geometry. The unresolved owner gates remain: review all 17 table bounds and 15 partitions, reconcile the final workbook hash/evidence, verify against an independent reporting period, and complete owner-run deterministic matching acceptance. Task 033 remains PARTIAL; Parsian remains `CANDIDATE_ONLY_NOT_APPROVED`.



---

### Absorbed: DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md

# DB-ING-007 ? Parsian Current Workbook Row-Axis and Unit Extraction

**Status:** Read-only evidence package; semantic mapping is not complete.

- Workbook SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`; size: 34,450 bytes.
- Worksheet: `Recovered_Sheet1`, ordinal 1, used range `A1:L411`.
- Coverage: 17 tables, 15 partitions, 218 row labels (178 yellow), 49 unit/measure note cells.
- Gray cells: 459 linked to row/header evidence; 89 blank raw cells preserved.
- Outside-bounds nonempty cells preserved: 368; unresolved findings: 4.

The workbook was read with openpyxl and never saved. Every nonempty cell in the 17 table bounds is included with its coordinate, raw value, formula/type, number format, fill/style and merged-range relation. Each owned gray cell links to the literal row axis and column header path. Unit hints use workbook text and the settled project convention; numeric magnitude is not used.

The approved interpretation of gray blank as zero remains downstream; the raw cell evidence remains blank. Historical DB-DES-015/016 proof values were not reused. Candidate status is preserved, Tasks 016 and 033 remain PARTIAL, and no canonical metric IDs are assigned.

Complete cell-level records: `database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json`.

## Per-table coverage

| Table | Nonempty cells | Row labels | Gray-owned cells |
|---|---:|---:|---:|
| T01 | 122 | 31 | 56 |
| T02 | 32 | 7 | 12 |
| T03 | 116 | 39 | 70 |
| T04 | 241 | 35 | 143 |
| T05 | 142 | 36 | 66 |
| T06 | 123 | 14 | 48 |
| T07 | 26 | 8 | 7 |
| T08 | 10 | 4 | 4 |
| T09 | 21 | 6 | 6 |
| T10 | 77 | 19 | 18 |
| T11 | 12 | 3 | 3 |
| T12 | 42 | 4 | 12 |
| T13 | 14 | 5 | 3 |
| T14 | 9 | 2 | 2 |
| T15 | 6 | 1 | 1 |
| T16 | 12 | 3 | 3 |
| T17 | 10 | 1 | 5 |

## Open questions

- Missing row/header path links: 0; all coordinates are listed in JSON.
- Ambiguous totals, repeated metrics, row roles and units remain explicit unresolved findings.
- Cells outside the table bounds are retained separately so side material and percentage-change columns are visible without being treated as owned table facts.



---

### Absorbed: DB_ING_009_PARSIAN_CURRENT_WORKBOOK_ROW_SEMANTIC_MAPPING_PROPOSAL.md

# DB-ING-009 — Parsian Current Workbook: Row-Level Semantic Mapping Proposal

**Status:** Evidence-linked semantic proposal; not an approved Metric Catalog, executable mapping, or ingestion authorization  
**Date:** 2026-12-07  
**Source:** excel/parsian_periodic.xlsx  
**SHA-256:** 55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85  
**Evidence:** DB-ING-007 report and parsian_current_workbook_row_axis_and_unit_extraction.json

## 1. Scope and method

This is a first semantic pass over the current hash-identified workbook, using its 218 extracted row labels, 49 unit/measure notes, and 459 gray-cell-to-row/header links. Historical DB-DES-015/016 proofs are not reused because their workbook hashes differ. The 17 table titles are structural identities mapped to BANK periodic Standard Headers; they are not 17 Metrics. This proposal classifies row families and roles but deliberately does not invent canonical Metric IDs or unproven column meanings.

Rules: preserve raw labels and coordinates; green markers are section boundaries, not facts; totals/subtotals are not additive with components; stock, flow, rate, ratio, per-share amount, quantity and date remain distinct; ambiguous meaning blocks whole-report admission rather than being guessed.

## 2. Row-semantic crosswalk

| Node / Standard Header | Evidence-based row meaning and semantic treatment |
|---|---|
| **T01 — صورت سود و زیان** | Facility/deposit/debt-security income; deposit interest expense; net facility/deposit income; fee income/expense/net fee; investment gain/loss; FX gain/loss; other operating income/expenses; total operating income; net other income/expenses; administrative, doubtful-debt, finance and depreciation expenses; pre-tax continuing profit; current/prior tax; continuing profit; discontinued-operation result; net profit; EPS breakdown; capital. Continuing/discontinued partitions are meaningful. Totals and net lines are not additive with components. EPS rows A35–A41 are Rial/share, not million Rial. |
| **T02 — صورت سود و زیان جامع** | Net profit brought forward; revaluation surplus; foreign-operation translation difference; related tax; other comprehensive income after tax; total comprehensive income. Net profit repeats T01 and is not a second income flow; total is not additive with components. |
| **T03 — صورت وضعیت مالی** | Asset balances and components (cash, bank claims, government claims, facilities, investments, related-party claims, receivables, fixed/intangible assets, legal deposit, other assets); equity components (capital, capital-in-progress, share premium/reserves, revaluation/FX, retained earnings, treasury shares); liabilities (bank debt, customer deposits, dividends payable, debt securities, tax/provisions, employee obligations, deposit-holder interests); totals. INSTANT/stock family; totals are not additive. A95 is a section caption. Current/non-current classification is not evidenced. |
| **T04 — صورت تغییرات در حقوق مالکانه** | Equity roll-forward: opening/restated balances, error/policy adjustments, net profit, OCI, dividends, capital increases, treasury-share transactions, transfers/reserve allocations, closing balances. A131–A151 contain opening/prior-year/restatement context; A152–A165 current-period movement partition. This is a matrix: column headers identify equity component and period. Never add opening/closing balances to movements. |
| **T05 — صورت جریان‌های نقدی** | Operating, investing and financing cash flows; asset purchases/sales; capital/share-premium/treasury-share cash; facilities and debt-instrument proceeds/payments; lease principal/interest; dividends; net cash change; opening/closing cash; FX effect; non-cash transactions. Separate period flows from cash balances and reconciliation items. A190 is an intermediate subtotal; A209–A212 are reconciliation roles. |
| **T06 — مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک‌الوصول** | Facilities/claims on public and private parties; private Rial/FX split; total; deductions; future-period interest; other deductions; end-period balance; collateral; specific/general provision bases, rate and amount. Stock family. A250 is a percentage, not money. Gross/deduction/net relationships and exact column meanings must be confirmed from header paths. |
| **T07 — مانده سپرده‌های دریافتی از مشتریان** | Rial deposits by short-term/special short-term/long-term; interest-bearing total; non-interest-bearing deposits; Rial total; FX deposits. Stock/INSTANT; deposit type and currency are dimensions. Totals are not additive with components. Average-rate fields and forecast narrative are separate measures/roles, not balances. |
| **T08 — اقلام زیر خط** | Customer obligations for letters of credit, issued guarantees, other customer commitments, managed funds/similar items. Off-balance-sheet commitments; do not reclassify as balance-sheet assets/liabilities. Distinguish customer vs bank obligation only if header evidence supports it. |
| **T09 — اطلاعات حق‌الوکاله و کفایت سرمایه** | Bank share of pooled income; depositors’ share; declared agency-fee rate; applied fee amount; excess/shortfall profit payable; capital adequacy ratio. Amount, rate and ratio are distinct. A305 is rate; A308 ratio. |
| **T10 — درآمد حاصل از تسهیلات اعطایی و سپرده‌گذاری** | Facility income by contract (installment sale, ju’alah, lease-to-own, salam, mudaraba, civil partnership, debt purchase, paid L/C/guarantee, FX, qard al-hasan, other); total facility income; legal-deposit award; bank-deposit income; debt-security/other deposit income; combined total. Flow income detail. Likely detailed presentation of T01 amounts; do not double count. Average interest rates, if present in columns, are separate RATE facts. |
| **T11 — خالص سود (زیان) سرمایه‌گذاری‌ها** | Equity-investment income; gain/loss on disposal; gain/loss from impairment-provision adjustment. Separate event types. Relationship to T01 and T12 is not presumed identical. |
| **T12 — وضعیت شرکت‌های سرمایه‌پذیر** | Investee entity names (Parsian Exchange, unlisted companies, Parsian Data Processing Group, Bank Parsian Financial Group). Entity is a controlled dimension, not a Metric. Column meaning (ownership %, cost, income) must be read from literal headers; ownership is a ratio, cost/income monetary. |
| **T13 — سایر درآمدها و هزینه‌های عملیاتی** | Other operating income section/row and total; other operating expense section/row. Income and expense are distinct. A365 is a total, not additive to A363. Overlap with T01/T14 requires reconciliation. |
| **T14 — خالص سایر درآمدها و هزینه‌ها** | Other income and other expense components. Although the title says net, the observed row axis has no explicit net row; do not fabricate one. Overlap with T13/T01 remains unresolved. |
| **T15 — هزینه‌های اداری و عمومی** | Administrative/general expense flow. Likely detailed presentation of T01 administrative expense; do not treat both representations as additive until reconciled. |
| **T16 — هزینه مالی** | Interest/finance expense on facilities from other banks/credit institutions; Central Bank overdraft penalty; other finance expenses. Components only; no total row observed. Reconcile with T01 finance expense without double counting. |
| **T17 — برنامه شرکت در خصوص تقسیم سود** | The only body row is row 405; A405 is a numeric gray-owned fact (`-44764295`, numeric cell, no formula), not a row label. Its literal column header at A404 identifies accumulated profit/loss at the end of the previous financial year. The five A:E columns carry distinct measures and temporal/value roles; see the cell-level evidence below. Do not assign canonical Metric IDs or infer exact period dates from these labels. |

## 3. Unit and measure decisions

- The workbook repeatedly states that monetary amounts are in **million Rial** (including A9, A59, A78, A129, A175, A237, A265, A278, A296, A301, A312, A335, A352, A360, A375, A385 and A394). This matches the settled project-wide reporting unit.
- EPS at A35–A41 is explicitly Rial per share and must not be scaled as million Rial.
- A250 provision coefficient, A305 agency-fee rate, A308 capital adequacy, A354/G354 ownership, and percentage-change columns are rates/ratios, not monetary amounts.
- Average deposit/loan interest rates are RATE observations; dates and fiscal periods are temporal context. Rial/FX labels are currency-denomination dimensions; do not infer FX currency code or convert without evidence.
- Unit assignment for T08/T12 and non-cash transaction rows depends on their exact column headers, not the section title.

### T17 cell-level evidence (current workbook hash above)

The exact cell extraction resolves the former A405 anomaly. The source cell is numeric (`data_type=n`), has no formula, is gray-positive and is owned by T17. The T17 header row is A404:E404 and the sole body row is 405. Thus the raw row-axis extraction's inclusion of A405 among `row_labels` is a classification defect; it is a data cell under a column header.

| Cell | Literal column header | Raw value | Evidence-based value semantics | Mapping boundary |
|---|---|---:|---|---|
| A405 | مبلغ سود (زيان) انباشته پايان سال مالي گذشته | -44764295 | AMOUNT, million Rial by project convention; previous-financial-year closing balance, candidate INSTANT | Metric ID and exact Jalali date remain unassigned |
| B405 | سود سهام پيشنهادي هيئت مديره در سال مالي گذشته | 0 | AMOUNT, million Rial; prior-year board dividend proposal, proposal status rather than an asserted paid amount | Metric ID and exact fiscal-year date remain unassigned |
| C405 | مبلغ سود (زيان) خالص سال مالي گذشته | -9124895 | AMOUNT, million Rial; prior-financial-year net profit, candidate DURATION | Metric ID, exact dates and audit/restatement state remain unassigned |
| D405 | سود سهام مصوب مجمع سال مالي گذشته | 0 | AMOUNT, million Rial; prior-year AGM-approved dividend amount | Metric ID, exact fiscal-year date and payment status remain unassigned |
| E405 | پيشنهاد هيئت مديره درخصوص درصد تقسيم سود سال مالي جاري | 0 | RATE/PERCENT, not money; current-financial-year board payout proposal, candidate PLAN | Exact horizon and canonical Metric ID remain unassigned |

The five gray cells remain in the 459-cell ownership set. This correction changes their semantic treatment, not their structural ownership. The 218 count in DB-ING-007 is the raw extraction count and should not be presented as 218 verified descriptive labels without correcting for A405. **Important lineage rule:** the DB-ING-007 JSON is preserved as raw extraction evidence and still carries the erroneous `same_row_label=A405` path on each of the five T17 links (A405:E405). A downstream semantic consumer must apply this DB-ING-009 override: T17 has no descriptive yellow row label; A404:E404 are the five semantic field headers, and A405:E405 are the corresponding values. Do not propagate A405 as the row label for B405:E405. This is a semantic-path correction only; it does not change the 459-cell structural ownership, source coordinates, raw values, or DB-ING-007 artifact.

## 4. Cross-table duplicate controls

Potential summary/detail or related presentations requiring explicit reconciliation: T01↔T02 net profit; T01↔T10 facility/deposit income; T01↔T11 investment gain/loss; T01↔T13/T14 other income/expenses; T01↔T15 administrative expense; T01↔T16 finance expense; T03↔T06 facilities and T07 deposits; T03 cash↔T05 opening/closing cash; T11↔T12 investee-level values; T04 equity/profit/dividend movements↔T01/T02/T05. Each relationship must be classified as same fact, summary/detail, reconciliation, or merely related context. Never sum duplicate representations.

## 5. Temporal and value-role status

- T03, T06, T07 and T08 are balance/position families with INSTANT reporting-date roles where the exact date is explicit in the column header. T06/T07/T08 owned cells are classified in DB-ING-010.
- T01/T02/T05/T09/T10/T11 are duration/flow candidates only where the column header explicitly states a reporting period. Comparative columns retain their own dates and audited/restated labels.
- T04 current-period owned cells (rows 153–165) are classified in DB-ING-010: rows 153–164 are six-month movements/subtotal, row 165 is the closing balance at 1403/06/31; columns B–K are equity components and L is total.
- T12 owned cells are six-month investee observations with explicit entity, ownership percentage, investment cost and investment-income columns.
- T13–T16 carry a date context, but their duration/instant role is not fully established by the header path alone.
- T17 prior-year amount fields and current-year proposed payout percentage are classified in DB-ING-010 at the field/value level. Do not infer a broader dividend Metric Catalog.
- Forecast narrative is not a FinancialFact. A numeric plan value is eligible only when its measure and horizon are explicit.
- Comparative observations retain their actual period and comparative context. The single six-month workbook does not justify hardcoding one period across all cells.

## 6. Specific unresolved gates

The 459-cell follow-on matrix is maintained in `DB-ING-010_PARSIAN_BANK_PERIODIC_459_CELL_SEMANTIC_MAPPING_CANDIDATE.md` and `parsian_bank_periodic_cell_semantic_mapping_candidate.json`. Its latest summary is 227 cells with non-candidate measure, row and temporal classifications, and 232 cells with at least one candidate or unresolved dimension.

Resolved at cell level in DB-ING-010:
- T04 current-period equity roll-forward: 143/143 owned cells have row, equity-component column, unit and temporal classifications. Historical opening/restatement rows are not included in the gray-owned cell set.
- T06: 48/48 cells mapped to current, past-due, overdue and doubtful categories at 1403/06/31; provision coefficient is percentage, other measures are monetary.
- T07: 7/7 deposit balance cells classified at 1403/06/31; totals remain non-additive with component rows.
- T08: 4/4 off-balance-sheet commitment/managed-funds cells classified at 1403/06/31; not reclassified as on-balance-sheet assets/liabilities.
- T09: 6/6 amount/rate/ratio cells classified for the six-month period.
- T12: 12/12 investee observations mapped to entity rows and ownership/cost/investment-income columns.
- T17: five horizontal field/value cells resolved; A404:E404 are field labels and A405:E405 are values. Raw DB-ING-007 remains unchanged.

Remaining gates:
1. Complete the row, measure and temporal classification for T01, T02, T03, T05, T10, T11 and T13–T16 using exact header paths and accounting semantics.
2. Review 368 outside-bounds non-empty cells as context/percentage/narrative only; do not expand ownership without a documented structural finding.
3. Merged geometry (101 ranges) is extracted but not in the current matcher fingerprint; decide this separately as a structural contract.
4. Obtain an independently authenticated later-period BANK workbook for drift/adapter/writer acceptance. One workbook cannot establish universal later-period stability.
5. Keep historical DB-DES-015/016 values excluded because their workbook hashes differ.
6. Do not assign canonical Metric IDs or enable executable ingestion mapping until semantic definitions, duplicate controls and owner approval are complete.

## 7. Conclusion

This proposal is the row-semantic foundation. The 459-cell follow-on matrix in DB-ING-010 is a reproducible cell-level candidate, with 227/459 cells currently classified across measure, row and temporal dimensions and 232/459 still carrying candidate or unresolved semantics. Neither document completes the canonical Metric/Dimension catalog or authorizes ingestion. Tasks 007/008 remain PARTIAL; Tasks 016/033 remain PARTIAL pending their independent structural, catalog, approval and later-period acceptance gates.

## Sources

- excel/parsian_periodic.xlsx (SHA-256 above)
- database/reports/DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md
- database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json
- database/reports/BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md (provisional framework)
- database/dictionaries/header_dictionary.json v1.1
- database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_STRUCTURAL_CATALOG_MAPPING.md



---

### Absorbed: DB_ING_010_PARSIAN_BANK_PERIODIC_459_CELL_SEMANTIC_MAPPING_CANDIDATE.md

# DB-ING-010 — Parsian BANK Periodic 459-Cell Semantic Mapping Candidate

**Status:** Evidence-linked proposal; not approved, not executable, and not a canonical Metric Catalog  
**Date:** 2026-12-07  
**Source Workbook:** `excel/parsian_periodic.xlsx`  
**Source SHA-256:** `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`  
**Machine-readable output:** `database/reports/parsian_bank_periodic_cell_semantic_mapping_candidate.json`  
**Input evidence:** DB-ING-007 JSON and DB-ING-009 row semantic proposal

## 1. Purpose

This artifact expands the DB-ING-009 row-semantic proposal into one record for each of the 459 currently owned gray cells. Each record preserves the original value, coordinate, owner, row-axis path and column-header path, and adds conservative classifications for measure kind/unit, row role, temporal role/period and value role.

The output is a mapping *candidate*. It does not create canonical Metric IDs, approve the Template, register a TemplateVersion, or authorize ingestion. All unresolved or candidate classifications must remain blocked from executable mapping until supported by a reviewed semantic decision.

## 2. Coverage and classification counts

| Dimension | Count |
|---|---:|
| Source gray-owned cells represented | 459 |
| Raw blank cells preserved | 89 |
| Measure kind/unit MAPPED | 231 |
| Measure kind/unit CANDIDATE | 228 |
| Measure kind/unit UNCLASSIFIED | 0 |
| Row role MAPPED | 246 |
| Row role CANDIDATE | 213 |
| Temporal role/period MAPPED | 348 |
| Temporal role/period CANDIDATE | 9 |
| Temporal role/period UNCLASSIFIED | 102 |
| Fully classified across measure + row + temporal dimensions | 227 |
| Candidate/unclassified across at least one dimension | 232 |
| Canonical Metric IDs assigned | 0 |

These counts describe evidence classification, not ingestion readiness. A cell may have an explicitly known unit but still lack a complete row or temporal mapping.

## 3. Table coverage

| Table | Cells | Fully classified | Candidate / unresolved |
|---|---:|---:|---:|
| T01 | 56 | 1 | 55 |
| T02 | 12 | 0 | 12 |
| T03 | 70 | 0 | 70 |
| T04 | 143 | 143 | 0 |
| T05 | 66 | 1 | 65 |
| T06 | 48 | 48 | 0 |
| T07 | 7 | 7 | 0 |
| T08 | 4 | 4 | 0 |
| T09 | 6 | 6 | 0 |
| T10 | 18 | 0 | 18 |
| T11 | 3 | 0 | 3 |
| T12 | 12 | 12 | 0 |
| T13 | 3 | 0 | 3 |
| T14 | 2 | 0 | 2 |
| T15 | 1 | 0 | 1 |
| T16 | 3 | 0 | 3 |
| T17 | 5 | 5 | 0 |
| **Total** | **459** | **227** | **232** |

"Fully classified" means only that the candidate contains a non-ambiguous value-kind/unit, row-role and temporal classification under the stated rules. It does not mean that the cell has a canonical metric mapping or has passed business approval.

## 4. Important semantic rules represented

1. **BANK periodic only.** Monthly report taxonomy is not applied.
2. **Monetary unit:** million Rial when a cell is classified as a monetary amount under the workbook's explicit notes and the settled project convention.
3. **EPS:** Rial per share, not scaled by one million.
4. **Rates, ratios and percentages:** kept separate from monetary amounts.
5. **Balances:** T03/T06/T07/T08 use explicit date/balance context for INSTANT candidates.
6. **Flows:** period-ended income/expense/cash-flow tables use DURATION only when the header explicitly supports it.
7. **T04:** all 143 owned cells now have explicit evidence-backed row, column and temporal roles. Rows 153–164 are six-month movements; row 155 is a comprehensive-income subtotal; row 165 is the closing balance at 1403/06/31. Columns B–K identify equity components and L is the total. All are million-Rial monetary measures. Blank source cells remain preserved and are not overwritten.
8. **Comparatives:** explicit restated comparative periods remain distinct observations and are not collapsed into current-period facts.
9. **T17 horizontal layout:** A404:E404 are the five field labels; A405:E405 are their values. A405 is not propagated as a row label for B405:E405. A405:D405 are monetary amounts in million Rial; E405 is a proposed payout percentage. This is a semantic override over the raw DB-ING-007 row-axis artifact, which remains unchanged.
10. **Blanks:** all 89 raw blanks remain explicitly preserved. The settled blank-to-zero rule is applied only by the approved extraction stage; raw evidence is not overwritten.
11. **No double counting:** totals/subtotals and likely summary/detail relationships remain distinct source observations; no automatic aggregation or merging is introduced.
12. **No inferred metrics:** no canonical Metric IDs are assigned.

## 5. Main remaining blockers

- T01/T02/T03/T05 column-to-period and audited/restated interpretation needs full column-path review, including columns that are outside the gray extraction ownership.
- T04 current-period matrix mapping is complete for its 143/143 owned cells. Historical opening/restatement rows are outside the current gray-owned extraction set; this does not claim those historical rows have been mapped.
- T06: all 48 cells are mapped to the four explicit aging buckets at the 1403/06/31 reporting date. The specific-provision coefficient row is percent; other rows are million-Rial amount measures.
- T07: all seven cells are classified as deposit balances at 1403/06/31; totals are not additive with deposit components.
- T08: all four cells are classified as off-balance-sheet commitment/managed-funds observations at 1403/06/31; they are not reclassified as on-balance-sheet assets or liabilities.
- T09: all six cells are classified as six-month values with explicit amount/rate/ratio distinctions.
- T12: all twelve cells are mapped to investee entity rows and explicit ownership percentage, investment cost and investment-income columns. Entity names remain dimensions, not Metrics.
- T06 needs explicit mapping of facility categories, Rial/FX, gross/net/deductions, collateral, provision base, rate and provision amount.
- T07 needs exact separation of deposit balance and average-rate/narrative fields.
- T08 needs confirmation of the exact nature and obligor of off-balance-sheet commitments.
- T09/T10/T11/T12 need per-column measure and period binding; T12 entity names are dimensions, not metrics.
- T13–T16 have date context, but the current header path does not always independently prove duration versus instant.
- T17 has been resolved at the field/value-layout level for the five owned cells; no broader dividend Metric Catalog is inferred.
- The 368 non-empty outside-bounds observations remain context only; they are not added to extraction ownership.
- The 101 merged ranges remain outside the current matcher fingerprint decision.
- A later-period independently authenticated BANK workbook remains necessary for drift and adapter acceptance.

## 6. Acceptance decision

DB-ING-010 establishes a reproducible, evidence-linked **459-cell semantic candidate** and corrects the T17 horizontal field/value interpretation. It is not a completed canonical Metric/Dimension mapping and must not be consumed as an executable ingestion mapping.

The next safe step is a focused semantic review of the unresolved high-impact groups (T04, T06, T07, T08, T12 and comparative/time-role handling), followed by targeted code integration only for fully approved mappings. Keep Task 007 and Task 008 PARTIAL. Keep Task 016 and Task 033 PARTIAL until the separate adapter/catalog/approval/later-period gates are met.

## 7. Sources

- `excel/parsian_periodic.xlsx` — SHA-256 above.
- `database/reports/parsian_current_workbook_row_axis_and_unit_extraction.json` — immutable raw extraction evidence.
- `database/reports/DB_ING_007_PARSIAN_CURRENT_WORKBOOK_ROW_AXIS_AND_UNIT_EXTRACTION.md`.
- `database/reports/DB_ING_009_PARSIAN_CURRENT_WORKBOOK_ROW_SEMANTIC_MAPPING_PROPOSAL.md`.
- `database/reports/parsian_bank_periodic_cell_semantic_mapping_candidate.json` — 459-cell machine-readable proposal.
- `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_STRUCTURAL_CATALOG_MAPPING.md`.



## Absorbed source reports — remaining Parsian semantic and period crosswalks

The complete candidate mapping, period crosswalk, deposit proof and annotation/structural review documents below are consolidated verbatim. They remain bounded to the specific source workbook, table and period; a draft annotation or cell candidate is not an approved semantic catalog. The approved workbook `excel/parsian_periodic.xlsx` is already extracted and is not being re-evaluated here.


---

### Absorbed: DB_ING_011_PARSIAN_BANK_PERIODIC_REMAINING_CELL_SEMANTIC_MAPPING.md

# DB-ING-011 — Parsian BANK periodic remaining-cell semantic mapping review

**Status:** Evidence review completed; candidate JSON update blocked by automatic approval review, so this report does not authorize or represent a persisted mapping update.  
**Date:** 2026-12-07  
**Source workbook:** `excel/parsian_periodic.xlsx`  
**SHA-256:** `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`  
**Candidate matrix:** `database/reports/parsian_bank_periodic_cell_semantic_mapping_candidate.json`

## 1. Scope and result

This review rechecked the current DB-ING-010 candidate and its 232 records currently marked `UNCLASSIFIED_OR_CANDIDATE`, across T01, T02, T03, T05, T10, T11, T13, T14, T15 and T16. A quality-control pass also caught an incorrect pre-existing classification on D211, which is currently marked fully mapped as a rate. The candidate and raw DB-ING-007 ownership evidence each contain 459 cells; the candidate reports 89 source blanks. The workbook hash matches the expected fingerprint above. The workbook was read-only and not saved.

The 232 records were reviewed using the preserved raw value/type, coordinate, row-axis path, full column-header path, parent table/partition and workbook unit notes. The review supports mapping the monetary measure and row role for all 232. It supports temporal-role mapping for 223; nine cells in T13–T16 remain provisional because those local headers show only `۱۴۰۳/۰۶/۳۱`, without an explicit period-ended phrase, duration, or comparison/audit state. The report-period basis (YTD versus standalone), period start, and exact duration remain unresolved wherever the source does not say them. No canonical Metric or Dimension IDs can be assigned from this evidence alone.

**Persistence limitation:** automatic approval review rejected overwriting the existing 459-cell candidate JSON, explicitly citing the policy that the write could not proceed despite user authorization and prohibiting a workaround. Accordingly, the JSON remains at its prior DB-ING-010 counts: 227 `SEMANTICS_PARTIALLY_MAPPED`, 232 `UNCLASSIFIED_OR_CANDIDATE`; this report's 223/9 split describes the completed read-only review, not a saved matrix state. The Master Working Packet was not updated because the primary evidence matrix was not persisted. `reply.md` was left untouched because it is explicitly listed as protected in PROMPT.md §12, despite §14's conflicting request to write into it.

## 2. Reviewed table decisions

| Table | Reviewed cells | Evidence-supported semantic treatment | Remaining limit |
|---|---:|---|---|
| T01 — income statement | 55 | Monetary P&L lines are million Rial; rows 15, 18, 22, 23, 28, 31 and 34 are net/subtotal/total roles and cannot be added to their components. EPS rows 36–41 are Rial/share. Row 42 capital is an instant monetary balance. Current B columns are current-period unaudited; D columns are restated/audited comparative. | Fiscal start and YTD/standalone basis remain unresolved; no metric IDs. |
| T02 — comprehensive income | 12 | All cells are million-Rial duration values. Net profit row 62 is the brought-forward component; row 68 is the comprehensive-income total. Rows 64–67 are OCI components. Current and restated comparative columns stay separate. | Period basis/start and metric identity remain unresolved. |
| T03 — balance sheet | 70 | All values are million-Rial instant balances. Rows 94, 107, 116, 118 and 119 are totals/subtotals; other reviewed rows are balance components. B and C are distinct reporting dates. | Do not collapse related facilities/deposit schedules into balance-sheet facts; exact catalog IDs remain open. |
| T05 — cash flows | 65 | Monetary flows and reconciliation movements are duration values; row 181, 189, 190, 208 and 209 are subtotals/reconciliation totals. Row 210 is opening cash, 212 closing cash, and 213 a non-cash transaction disclosure. B211 is a monetary exchange-rate-change effect, not a rate. The existing D211 candidate entry has the same label and duration context but is incorrectly marked `RATE_OR_RATIO` / `MEASURE_OR_RATE_LABEL`; it also needs correction to AMOUNT / million_Rial and a period-movement role. | Period basis/start unresolved; opening-date boundary must not be inferred from the header. |
| T10 — facility/deposit income detail | 18 | Monetary duration values in million Rial; 327, 330 and 332 are totals. Header explicitly states six months ended 1403/06/31. | YTD versus standalone and fiscal start remain unresolved. |
| T11 — investment P&L detail | 3 | Investment income, disposal gain/loss and impairment adjustment are separate million-Rial duration details; no total row is present. Header explicitly states six months ended 1403/06/31. | YTD versus standalone and metric identity with T01/T12 remain unresolved. |
| T13 — other operating income/expense | 3 | Monetary flow details; row 365 is a total, not additive with row 363. | All three temporal classifications remain provisional: header supplies date only. |
| T14 — other non-operating income/expense | 2 | Two distinct monetary flow details; no net row is present despite the table title. | Both temporal classifications remain provisional: date only. |
| T15 — administrative/general expense | 1 | One monetary flow detail, million Rial. | Temporal classification provisional: date only. |
| T16 — finance expense | 3 | Three monetary flow components, million Rial; no total row is present. | All temporal classifications provisional: date only. |

The 223/9 reviewed split applies to the 232 previously unresolved records and is a classification review count, not an approval count. D211 is a separate pre-existing semantic error found in quality control, so a future persisted correction must update 233 records total (232 remaining records plus D211). Even fully described cells remain non-executable until the project approves the corresponding catalog semantics, period mappings, and source selections.

## 3. Cross-table duplicate and reconciliation controls

| Relationship | Status | Workbook evidence and ingestion treatment |
|---|---|---|
| T01 net profit ↔ T02 net-profit component | `SAME_FACT` | B34 equals B62 (-25,195,703); D34 equals D62 (-9,124,895). Do not count both presentations as additive profit. |
| T01 facility/deposit income ↔ T10 combined detail total | `SUMMARY_DETAIL` | B13 and D332 both equal 147,186,330. Never add the summary and detail presentation. |
| T01 investment gain/loss ↔ T11 | `SUMMARY_DETAIL` | B19 and C337 both equal 402,420; the other two T11 lines are zero. This is a workbook-specific reconciliation, not universal Metric identity. |
| T01 other operating line ↔ T13 | `SUMMARY_DETAIL` | B21, C363 and C365 all equal 84,513,662; C367 is zero. Do not double-count the repeated presentation. |
| T01 net other income/expense ↔ T14 | `RECONCILIATION` | B23 and C377 equal 2,192,360; C378 is zero. Labels do not establish identical metric definitions. |
| T01 administrative expense ↔ T15 | `SUMMARY_DETAIL` | B24 equals C387 (-28,908,689). Do not add the repeated amount. |
| T01 finance expense ↔ T16 | `SUMMARY_DETAIL` | B26 equals the three observed T16 components (0 + 0 - 5,804,157). This comparison is not a stored derived fact. |
| T03 cash ↔ T05 opening/closing cash | `RECONCILIATION` | B82 equals B212 (347,110,539); C82 equals D212 (295,173,082); B210 equals C82 (295,173,082). Balance and flow facts remain distinct. |
| T03 facilities ↔ T06; T03 deposits ↔ T07 | `RELATED_BUT_DISTINCT` | Related statement/detail exposures; no same-metric identity is established by the compared structures. |
| T11 ↔ T12; T04 ↔ T01/T02/T05 | `RELATED_BUT_DISTINCT` | Investment P&L versus investee attributes, and equity movements versus profit/dividend/cash facts, have distinct roles and periods. |

Exact equality is used only as a reconciliation signal. No derived values are created or proposed for persistence.

## 4. Catalog, adapter and writer review

The relevant source is present under `src/ingestion/excel/`; ordinary `rg` omitted it because `.gitignore` contains a broad `excel/` exclusion. Direct filesystem inspection confirmed the following:

- `TemplateCatalogRepository.resolve()` resolves the active company identity, checks BANK industry, then selects the industry-scoped root by `(industry_code, report_type_id)`. It deliberately has no company-scoped fallback. `create_draft()` and the model enforce shared BANK scope.
- `TemplateLifecycleService.approve()` checks industry binding/approval and scopes template approval to industry, report type, template, version and hash.
- `reader.py` captures merged ranges and the DTO carries them, but `deterministic_matcher.py::match_template()` matches worksheet identity, bounds, exact titles, header text and partition markers; it does not compare a merged-range fingerprint. The existing DB-ING-006 report already records this as an open contract limitation. The current evidence does not establish that this is a defect against an approved matcher contract, so no code change is made.
- The matcher returns owned coordinate ranges only after a complete match. The Adapter requires explicit coordinate-specific `CanonicalInputSpec` selections for every observed in-scope owned coordinate and rejects missing/ambiguous ownership or selections outside owned ranges. It only invokes admission when explicitly requested with revision context.
- The candidate definition records exact spans and the `BLANK_GRAY_AS_ZERO` policy. Raw blank values remain distinguishable in the Reader/DTO evidence; no color/border inference is added at runtime. Cells outside owned ranges do not enter the ownership map.
- The Writer validates BANK company/template scope, approval bindings, selected approved identities, and report/fact/provenance persistence. Candidate semantic mapping does not itself become an executable Adapter selection.

No runtime code defect requiring a patch was evidenced in this review. No code or test files were changed. Merged-range fingerprint enforcement remains an explicit structural acceptance decision, not a defect inferred from this workbook alone.

## 5. Hash, ownership and constraints

- Current workbook SHA-256: `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85` (matches PROMPT.md).
- Worksheet and used range: `Recovered_Sheet1`, `A1:L411`, as recorded in DB-ING-006/007.
- Candidate and raw ownership-link count: 459 each; blank count in candidate: 89.
- The 368 outside-bounds non-empty observations remain context only; ownership was not expanded.
- DB-ING-007 raw evidence and DB-ING-005/006/007 protected reports were not modified.
- No tests, scripts, migrations, application, ingestion, operational DB or Git operation was run. No workbook was changed.

## 6. Catalog/mapping gates and task status

The existing Master Working Packet (§9.105) records owner-run results: 21 repository tests, 27 adapter/matching/integration tests, 46 catalog/input/DTO tests, and 2,287 full-suite tests. These are owner-reported historical results; this review ran none.

Task status is unchanged from the Master Working Packet:

- Task 007 / DB-DES-002: `PARTIAL` — metric identity, dimension identity, semantic approval and reconciliation remain open.
- Task 008 / DB-DES-003: `PARTIAL` — fiscal calendar execution, unresolved period selectors/basis and physical acceptance remain open.
- Task 014 / DB-ING-001: `DONE` — DTO/candidate boundary and approval checks were previously accepted with owner-run evidence.
- Task 015 / DB-ING-002: `DONE` — canonical writer/schema implementation is complete within its task boundary; operational DB/migration and production mapping remain separate gates.
- Task 016 / DB-ING-003: `PARTIAL` — real approved production template and real-workbook acceptance remain open.
- Task 033 / DB-ING-006: `PARTIAL` — production template connection, merged-geometry decision and independent later-period workbook acceptance remain open.

Because the updated candidate matrix was not saved, no Task status or Master Packet dashboard entry was changed.

## 7. Exact next steps

1. Owner resolves the automatic approval block for overwriting the existing candidate JSON, or provides a policy-compliant write route. This report must not be treated as a workaround that silently replaces that matrix.
2. Persist the reviewed 232 cell-level updates plus the D211 correction while retaining all 459 records/raw evidence and recomputing summary counts from the cells array.
3. Reconcile the persisted summary against this report; only then add a short DB-ING-011 reference to the Master Working Packet.
4. Owner resolves YTD/standalone and fiscal period start from approved company calendar/period evidence; T13–T16 also need explicit temporal-header evidence or an approved inherited-period rule.
5. Owner resolves the matcher merged-range fingerprint contract and validates an approved BANK template against an independent later-period workbook through the Adapter/Writer.
6. Owner fixes `.gitignore` so `src/ingestion/excel/` is not hidden by the generic `excel/` rule; add a specific negation for that source directory/files.



## 8. Temporal-contract clarification — T13–T16 (2026-12-07)

A follow-up contract check against `DB_DES_003_REPORT_PERIOD_CONTRACT.md` §3.3 and `DB_DES_011_FINANCIAL_PERIOD_TEMPORAL_BASIS_CONTRACT.md` §§3–4 distinguishes **temporal kind** from **exact interval and duration basis**. The first review conservatively left nine T13–T16 temporal classifications provisional because their local headers contain only the date `۱۴۰۳/۰۶/۳۱`. That limitation does not prevent classifying the economic nature of these rows.

All nine owned values below are income/expense flows, not point-in-time balances. Their temporal kind is therefore **DURATION** under the accepted Stock/Flow contract:

| Coordinate | Table | Source row label |
|---|---|---|
| C363 | T13 | سایر درآمدهای عملیاتی |
| C365 | T13 | جمع سایر درآمدهای عملیاتی |
| C367 | T13 | سایر هزینه‌های عملیاتی |
| C377 | T14 | سایر درآمدها |
| C378 | T14 | سایر هزینه‌ها |
| C387 | T15 | هزینه‌های اداری و عمومی |
| C396 | T16 | هزینه مالی تسهیلات دریافتی از سایر بانک‌ها و مؤسسات اعتباری |
| C397 | T16 | جریمه اضافه‌برداشت از بانک مرکزی |
| C398 | T16 | سایر هزینه‌های مالی |

This classification **does not** establish the exact interval start, interval length, fiscal-year identity, or `duration_basis=YTD|STANDALONE`. Those remain unresolved because the local date-only headers do not state the start date or accumulation basis. Under the owner decision recorded in DB-AUD-017, the application obtains the company's Jalali fiscal-year start month from the user; it must not infer that month from an opaque workbook. Until the relevant company setting and source interval semantics are known, these nine cells remain non-executable and report admission remains blocked where those temporal fields are required.

Accordingly, the earlier phrase “nine temporal classifications remain provisional” should be read narrowly as **interval/basis unresolved**, not as uncertainty between INSTANT and DURATION. The semantic kind is DURATION for all nine.

### B211 / D211 correction scope

The source label at row 211 is “تأثیر تغییرات نرخ ارز”; the reported cell values are the monetary effect of exchange-rate changes, not an exchange rate. Both `B211` and `D211` must therefore be `AMOUNT` in `million_Rial`. The existing candidate JSON currently marks both as `RATE_OR_RATIO`; B211 is among the previously unresolved records and D211 is the separately identified pre-existing fully classified error. The candidate matrix has not been changed by this addendum.

This clarification is report-only. It does not overwrite the candidate JSON, create canonical Metric IDs, authorize ingestion, or change task completion status.


## 9. Company fiscal-year start month — owner decision (2026-12-07)

The owner has confirmed the application-level collection rule: **the application must ask the user for each company's Jalali fiscal-year start month the first time that company is registered/configured**. The value is company-specific, must be persisted as company configuration, and must be reused for later reports without asking again. It may be changed only through an explicit user correction/update; it must never be inferred from a report date or another company's setting.

For Parsian Bank, the owner supplied **Farvardin (month 1)**. Under the existing fiscal-calendar contract, the fiscal year begins on the first day of the selected Jalali month; therefore Parsian's fiscal-year start date is the first of Farvardin. The fiscal year remains twelve months.

This resolves the missing company fiscal-start-month input for the current Parsian review. It does **not** resolve whether a particular six-month report column is YTD or standalone, nor does it by itself establish every cell's exact report interval. Those remain governed by explicit source-period evidence and the approved period-selection contract. No candidate JSON was overwritten, no Metric IDs or executable mappings were created, and no Template approval, ingestion, migration, operational DB change, or test execution occurred.

## 7. Supplemental temporal resolution using the approved BANK periodic contract — 2026-12-07

This supplement incorporates owner-approved context recorded after the original read-only review above; it does not rewrite the historical review snapshot or the locked DB-ING-010 candidate JSON.

Three already-established facts apply together:
1. The source workbook and candidate are for `BANK / PERIODIC_FINANCIAL` (`excel/parsian_periodic.xlsx`; see DB-ING-006 and the current workbook fingerprint).
2. The owner confirmed Parsian's fiscal-year start month is Farvardin (month 1), recorded in Master Working Packet §9.112.
3. The approved BANK periodic-report contract in Master Working Packet §3.2 defines 3-, 6-, 9- and 12-month periodic figures as cumulative YTD from the beginning of the company's fiscal year.

The nine records listed below all belong to the same 1403/06/31 reporting date in the same six-month BANK periodic workbook. Their local table headers display the date only, but the report-level type and the approved company fiscal calendar supply the period basis. They are therefore contractually classifiable as `DURATION`, `YTD`, fiscal-year label 1403, start `1403-01-01`, end `1403-06-31`, `months_length=6`. No `fiscal_quarter` value is assigned here.

| Cell | Table | Source date | Contract-derived period |
|---|---|---|---|
| C363 | T13 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C365 | T13 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C367 | T13 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C377 | T14 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C378 | T14 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C387 | T15 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C396 | T16 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C397 | T16 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |
| C398 | T16 | 1403/06/31 | 1403/01/01–1403/06/31, DURATION/YTD, 6 months |

This resolves the period basis/start/duration ambiguity identified in the original review, using the existing owner-approved contract rather than a new assumption. It does **not** assign canonical Metric IDs, settle all row-role or cross-table reconciliation decisions, approve the Template, or authorize ingestion.

**Persistence boundary:** the machine-readable DB-ING-010 candidate JSON remains unchanged because the prior automatic approval review blocked overwriting it. This supplement is a documented semantic/period proposal for a future policy-compliant matrix update; it is not a claim that the nine records have already been persisted as MAPPED. Do not bypass the approval control. The earlier count of nine temporal candidates remains the count in the unchanged JSON snapshot.


## 10. Correction — .gitignore scope check (2026-12-11)

The earlier next-step item 6 stating that a generic `excel/` ignore rule hides `src/ingestion/excel/` is incorrect and is superseded by this correction.

- The current repository-root `.gitignore` rule is `/excel/`, which is anchored to the repository root and excludes the root workbook directory only.
- It does not match `src/ingestion/excel/`.
- The following source files were confirmed present and readable in the repository: `src/ingestion/excel/reader.py`, `src/ingestion/excel/adapter.py`, and `src/ingestion/excel/template_catalog.py`.
- No negation rule or other `.gitignore` change is required for this source directory. Do not retain this as an open blocker for Tasks 016 or 033.

This correction changes no Task criterion or progress percentage. No source code, test, workbook, migration, ORM, or database was changed; no tests or scripts were run.



---

### Absorbed: DB_ING_012_PARSIAN_BANK_PERIODIC_COLUMN_PERIOD_CROSSWALK.md

# DB-ING-012 — Parsian BANK Periodic Column-to-Period Evidence Crosswalk

**Status:** Evidence crosswalk / design input only; not a Template approval, executable mapping, or ingestion authorization  
**Date:** 2026-12-08  
**Source workbook:** `excel/parsian_periodic.xlsx`  
**Source SHA-256:** `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`, used range `A1:L411`  
**Structural source:** `parsian_bank_periodic_template_definition_candidate.json`  
**Semantic evidence:** DB-ING-009, DB-ING-010 and DB-ING-011  
**Candidate status:** `CANDIDATE_ONLY_NOT_APPROVED`

## 1. Purpose and boundary

This document translates the literal date-bearing column headers and already-approved BANK periodic temporal rules into a reviewable column/row period crosswalk. It is intended to inform a future period-assignment DTO before any UI is built.

It does **not**:
- approve or register the Parsian candidate as the shared BANK Template;
- assign canonical Metric or Dimension IDs;
- overwrite the locked DB-ING-010 459-cell JSON candidate;
- authorize ingestion or change any Catalog, Approval, Schema, Migration, or operational database;
- infer temporal type solely from a date string where the row's economic role is different.

The source workbook is one six-month periodic report for 1403/06/31. Parsian's fiscal year starts in Farvardin (month 1). Under the owner-approved BANK `PERIODIC_FINANCIAL` rule, every DURATION input is cumulative YTD; standalone quarter values are not source inputs. The period is attached at coordinate/row semantic level where stock/flow or other row-specific temporal behavior differs.

## 2. Period identities supported by the source and owner contract

| Period key (descriptive only) | Start | End | Type / basis | Source evidence |
|---|---|---|---|---|
| CURRENT_1403_6M | 1403/01/01 | 1403/06/31 | DURATION / YTD, 6 months | Current six-month reporting date plus Parsian Farvardin fiscal start and BANK periodic YTD rule |
| COMPARATIVE_1402_6M | 1402/01/01 | 1402/06/31 | DURATION / YTD, 6 months | Explicit comparative header ending 1402/06/31; same BANK periodic YTD rule |
| COMPARATIVE_1402_FY | 1402/01/01 | 1402/12/29 | DURATION / YTD, 12 months | Explicit prior-year-end header 1402/12/29; twelve-month fiscal year |
| SNAPSHOT_1403_6M | 1403/06/31 | 1403/06/31 | INSTANT | Explicit balance/reporting-date header |
| SNAPSHOT_1402_FY_END | 1402/12/29 | 1402/12/29 | INSTANT | Explicit prior year-end balance header |

The descriptive keys above are not persisted IDs. A comparative YTD period is a distinct period identity from the current YTD period. The annual comparative period is also YTD, with a twelve-month duration, not STANDALONE.

## 3. Table/header crosswalk

| Table | Source header coordinates and literal date context | Period assignment supported | Row-level exceptions / constraints |
|---|---|---|---|
| T01 — صورت سود و زیان | B10: 1403/06/31; C10: restated 1402/06/31; D10: restated 1402/12/29. B11 unaudited; C11/D11 audited. | B = CURRENT_1403_6M; C = COMPARATIVE_1402_6M; D = COMPARATIVE_1402_FY. | EPS rows 36–41 are Rial/share, not million Rial. Row 42 capital is an INSTANT balance at the corresponding column date, not a duration flow. Totals/net rows are not additive with components. |
| T02 — صورت سود و زیان جامع | B60: 1403/06/31; C60: restated 1402/06/31; D60: restated 1402/12/29. Status rows 61. | B/C/D map to the same current six-month, comparative six-month and comparative full-year YTD periods as T01. | Net profit row 62 repeats T01 net profit; do not double count. Rows 64–68 are duration/OCI components and total under the report period. |
| T03 — صورت وضعیت مالی | B79: 1403/06/31; C79: restated 1402/12/29. | B = SNAPSHOT_1403_6M; C = SNAPSHOT_1402_FY_END. | Balance-sheet rows are INSTANT, not YTD durations. Totals/subtotals remain non-additive. |
| T04 — صورت تغییرات در حقوق مالکانه | B130:L130 are equity-component headings, not dates. A152 identifies changes during year ended 1403/06/31. | Owned rows 153–164 = CURRENT_1403_6M (DURATION/YTD); row 165 = SNAPSHOT_1403_6M (closing balance). | Column B–K identify equity components; L is total. Row 155 is a subtotal. Opening/restatement context in rows 131–151 is outside the current gray-owned set. |
| T05 — صورت جریان‌های نقدی | B176: 1403/06/31; C176: restated 1402/06/31; D176: restated 1402/12/29. Status row 177. | B/C/D use CURRENT_1403_6M, COMPARATIVE_1402_6M, COMPARATIVE_1402_FY respectively for duration flows. | Row 210 opening cash is INSTANT at the period opening; row 212 closing cash is INSTANT at the period end. Row 213 is a non-cash transaction disclosure and must retain its own row/measure semantics. Reconciliation/subtotal rows are not additive. |
| T06 — مانده تسهیلات و ذخیره مطالبات | Date headers alternate 1402/12/29 and 1403/06/31 across aging buckets; owned columns C/E/G/I are the 1403/06/31 observations. | Owned cells C240:C242, C245:C253, E240:E242, E245:E253, G240:G242, G245:G253, I240:I242, I245:I253 = SNAPSHOT_1403_6M. | INSTANT balances by current/past-due/overdue/doubtful bucket. Provision coefficient row 250 is a percentage, not money. |
| T07 — مانده سپرده‌های دریافتی | B267: 1402/12/29; C267: 1403/06/31; owned range C269:C275. | Owned cells = SNAPSHOT_1403_6M. | INSTANT balances; deposit type/currency are dimensions. Totals are not additive with components. |
| T08 — اقلام زیر خط | B279: 1403/06/31; owned B280:B283. | Owned cells = SNAPSHOT_1403_6M. | Off-balance-sheet commitments/managed-fund positions; preserve their distinct economic role and do not reclassify as balance-sheet assets/liabilities. |
| T09 — اطلاعات حق‌الوکاله و کفایت سرمایه | B302: year ended 1402/12/29; C302: six-month period ended 1403/06/31; owned C303:C308. | C column carries the current six-month reporting context. | Do not impose one temporal kind on every row: monetary fee/flow measures, fee rates and capital-adequacy ratio require their own measure/temporal roles. Use the already-reviewed DB-ING-010 row-level classification; do not infer from the column alone. |
| T10 — درآمد تسهیلات و سپرده‌گذاری | B313: year ended 1402/12/29; C313: average rate for that financial year; D313: six-month period ended 1403/06/31; owned D315:D332. | Owned D cells = CURRENT_1403_6M (DURATION/YTD) under the BANK periodic rule. | C is a rate context for the prior annual period, not the date/period of owned D cells. Totals 327, 330 and 332 are not additive with components. |
| T11 — خالص سود/زیان سرمایه‌گذاری‌ها | B336: year ended 1402/12/29; C336: six-month period ended 1403/06/31; owned C337:C339. | Owned C cells = CURRENT_1403_6M (DURATION/YTD). | Three separate income/gain/impairment movements; no total row observed. Reconciliation to T01 is not permission to double count. |
| T12 — وضعیت شرکت‌های سرمایه‌پذیر | C353: year ended 1402/12/29; G353: six-month period ended 1403/06/31. Current owned ranges G355:G358, H355:H358, I355:I358. | G:I carry the current six-month reporting context. | Temporal kind is field-specific: ownership percentage and investment cost are point-in-time attributes at 1403/06/31; investment income is a duration/YTD amount. Entity name is a dimension, not a Metric. |
| T13 — سایر درآمدها و هزینه‌های عملیاتی | B361: 1402/12/29; C361: 1403/06/31; owned C363, C365, C367. | All three current owned cells = CURRENT_1403_6M (DURATION/YTD), as explicitly resolved by DB-ING-011 §7 using the approved report-level rule. | C365 is a total, not additive with C363. C367 is a separate expense. Reconcile to T01 without double counting. |
| T14 — خالص سایر درآمدها و هزینه‌ها | B376: 1402/12/29; C376: 1403/06/31; owned C377:C378. | Both current owned cells = CURRENT_1403_6M (DURATION/YTD), per DB-ING-011 §7. | Income and expense remain separate; do not fabricate a net row. |
| T15 — هزینه‌های اداری و عمومی | B386: 1402/12/29; C386: 1403/06/31; owned C387. | C387 = CURRENT_1403_6M (DURATION/YTD), per DB-ING-011 §7. | Summary/detail reconciliation to T01 administrative expense; no double count. |
| T16 — هزینه مالی | B395: 1402/12/29; C395: 1403/06/31; owned C396:C398. | C396:C398 = CURRENT_1403_6M (DURATION/YTD), per DB-ING-011 §7. | Three components; no total row observed. Reconcile to T01 finance expense without storing a derived sum. |
| T17 — برنامه تقسیم سود | A404:E404 are five field labels; row 405 contains values. Labels refer to prior financial year and current-year proposed payout percentage, but provide no explicit Jalali date. | No exact Jalali interval assigned from this header alone. Prior-year fields and current-year plan must retain separate value roles; exact period identity remains unresolved until supported by an explicit source or owner selection. | A405:D405 are amounts in million Rial; E405 is a percentage. Do not treat A405 as a row label. |

## 4. Implications for the future period-assignment DTO

1. **Do not implement one period per report or one period per column.** The adapter contract is per coordinate, and the crosswalk shows row exceptions within a column (e.g. T01 row 42, T04 row 165, T05 rows 210/212, T09 and T12).
2. The future DTO may offer reusable period groups (current six-month YTD, comparative six-month YTD, comparative full-year YTD, current/prior snapshots), but it must resolve to explicit per-coordinate assignments before constructing `CanonicalInputSpec`.
3. The DTO must carry temporal type, exact Jalali start/end, and duration basis for each DURATION; INSTANT uses the same date as start and end. For BANK `PERIODIC_FINANCIAL`, DURATION/STANDALONE is rejected at Candidate, Admission and Writer boundaries.
4. Header text can identify candidate end dates and comparative status; it cannot alone establish the temporal kind of every measure. The row-semantic crosswalk and explicit owner-approved periodic rule are both required.
5. Audit/restatement status is a separate selection dimension. The current workbook labels B columns unaudited and C/D restated audited in T01/T02/T05; do not conflate audit status with period identity.
6. T17 remains an explicit unresolved exception; do not force its prior-year and current-year planning values into the three date-based period groups.

## 5. Open gates

- Candidate remains unapproved; Tasks 016 and 033 remain PARTIAL.
- DB-ING-010's 459-cell candidate JSON remains unchanged and locked. This document does not silently update its old 227/232 summary or claim that the 223/9 DB-ING-011 review split has been persisted.
- D211's correction and the reviewed 232 cell-level changes still require a policy-compliant, separately authorized matrix update.
- Independent later-period workbook acceptance through Adapter and Writer remains open.
- Merged-range fingerprint enforcement remains an explicit contract decision.
- T17 exact period identity and any row-specific exceptions not explicitly resolved above remain open.

No tests, scripts, application, ingestion, migration, schema change, operational database access, workbook write, or candidate JSON overwrite was performed.



---

### Absorbed: DB_ING_013_PARSIAN_T07_DEPOSIT_METRIC_MAPPING_PROOF.md

# DB-ING-013 — Parsian T07 Deposit Balance Semantic Mapping Proof

**Status:** Evidence-linked mapping prototype; NOT an approved Semantic Mapping Rule, Metric/Dimension Catalog entry, Template approval, or ingestion authorization  
**Date:** 2026-12-09  
**Source workbook:** `excel/parsian_periodic.xlsx`  
**SHA-256:** `55266751a5ae60666ebce05f1ed1c4df94a4f78fa0c764aa4a0dc4325db85`  
**Worksheet:** `Recovered_Sheet1`  
**Evidence:** DB-ING-009, DB-ING-010, DB-ING-011, DB-ING-012, and the locked 459-cell candidate JSON

## 1. Purpose and boundary

This report tests whether a small, already-classified BANK periodic table can be expressed as a candidate canonical semantic mapping without confusing source labels, physical columns, Metrics, Dimensions, or aggregation roles.

T07 is selected because its seven owned cells are already classified as monetary deposit balances, have an explicit reporting-date header, and are covered by the existing million-Rial workbook convention. This is a design proof only. It does not modify the locked DB-ING-010 candidate JSON or assign production Metric/Dimension IDs.

## 2. Exact source-to-semantic evidence

All seven cells are in T07, owned by the shared BANK periodic candidate, and use the column path `B266:C266 = مانده سپرده ها` and `C267 = در تاریخ ۱۴۰۳/۰۶/۳۱`. The table unit note is at A265. The values below are copied from the source-linked DB-ING-010 candidate; no calculations are introduced.

| Coordinate | Source row label | Source value | Candidate economic classification | Aggregation role |
|---|---|---:|---|---|
| C269 | سپرده های کوتاه مدت | 470781277 | Customer deposit balance; Rial-denominated category | Component |
| C270 | سپرده های کوتاه مدت ویژه | 453951 | Customer deposit balance; special short-term category | Component |
| C271 | سپرده های بلند مدت | 1678516940 | Customer deposit balance; long-term category | Component |
| C272 | جمع سپرده های هزینه زا | 2149752168 | Interest-bearing deposit balance | Subtotal; not additive to C269:C271 |
| C273 | سپرده های غیر هزینه زا | 710993381 | Non-interest-bearing deposit balance | Component |
| C274 | جمع سپرده های ریالی | 2860745549 | Total Rial-denominated customer deposits | Subtotal; not additive to C272:C273 |
| C275 | سپرده های ارزی | 418802062 | Foreign-currency-denominated customer deposit balance, reported under the workbook's million-Rial amount convention | Separate currency-denomination category |

For all seven cells:
- **Measure:** amount / monetary balance.
- **Reporting unit and scale:** million Rial, under the explicit workbook note and settled BANK reporting convention.
- **Temporal kind:** INSTANT.
- **Period:** 1403/06/31 (start and end are the same date).
- **Value role:** actual balance at reporting date.
- **Metric flow/stock compatibility:** STOCK.
- **Source blanks:** none of these seven values is a blank; no zero-fallback is implicated.

The denomination dimension (Rial versus foreign-currency deposits) must not be confused with the amount's reporting currency/scale. The workbook's million-Rial reporting convention does not, by itself, identify the underlying foreign currency code. No currency code is inferred.

## 3. Candidate canonical representation

A minimal candidate representation is:

- One Metric concept: **customer deposit balance** (candidate code only: `CUSTOMER_DEPOSIT_BALANCE`; not registered or approved).
- One categorical Dimension: **deposit bucket / aggregation class**.
- Candidate Dimension values: `SHORT_TERM`, `SPECIAL_SHORT_TERM`, `LONG_TERM`, `INTEREST_BEARING_TOTAL`, `NON_INTEREST_BEARING`, `RIAL_TOTAL`, `FOREIGN_CURRENCY_TOTAL`.
- Candidate temporal interpretation: INSTANT at 1403/06/31 for every owned cell.
- Candidate value type: monetary Rial amount, reported at million-Rial scale; Metric must be STOCK.

This representation is preferable to creating seven Metrics from seven row labels: the rows describe categories or roll-up levels of the same economic measure. The category Dimension preserves the distinction without making each workbook row a separate Metric.

The proposed Dimension values are not yet a complete hierarchy. In particular, the source does not explicitly establish a full parent-child taxonomy for all deposit products or a currency code for the foreign-currency category. The candidate values therefore identify source categories only; they do not authorize cross-category aggregation.

## 4. Duplicate and aggregation controls

1. C272 is a reported subtotal of interest-bearing deposit categories. It must not be added to C269, C270, or C271.
2. C274 is a reported Rial-deposit subtotal. It must not be added to C272 or C273.
3. C275 is a separate foreign-currency-denominated category. The source evidence does not establish whether it is included in another reported total outside the owned cells.
4. The candidate does not create a grand total by adding C274 and C275.
5. Any reconciliation or arithmetic equality is a quality-control signal only; no derived FinancialFact is proposed.

## 5. Catalog and implementation fit

The current ORM has a `FinancialMetric` model with `flow_or_stock` and `value_type`, and the canonical writer resolves a metric identity through an approved `CanonicalIdentityBinding` plus an active `CanonicalApproval`. The initial seed file currently defines eight generic Metrics (including `REVENUE`, `NET_PROFIT`, `EPS`, `TOTAL_ASSETS`, `TOTAL_LIABILITIES`, `TOTAL_EQUITY`, and `OPERATING_CASH_FLOW`); it does not define a customer-deposit Metric.

The existing schema can represent a Metric and a set of approved Dimension members on persisted facts. However, the reviewed code does not provide a versioned SemanticMappingRule catalog that binds:
- the approved TemplateVersion and layout node;
- the complete ordered row-axis and column-header paths;
- the exact source coordinate/slot context;
- Metric and Dimension identities;
- temporal kind, period/basis, unit, currency and scale;
- scenario/value role and duplicate/reconciliation policy.

DB-DES-014 explicitly requires this separation and states that the physical mapping-table design is a later task. Therefore this proof must not be translated directly into a seed-data change, an ad hoc approval row, a TemplateColumnSlot semantic label, or a runtime coordinate special case.

## 6. Approval decisions still required

Before this prototype can become executable:
1. Approve whether one `CUSTOMER_DEPOSIT_BALANCE` Metric with a deposit-bucket Dimension is the canonical economic model.
2. Approve the exact Dimension definition and controlled values, including how totals/subtotals are represented and prevented from being aggregated with their components.
3. Confirm the foreign-currency denomination treatment and whether a separate currency-code Dimension is required when the source does not identify the currency.
4. Approve the Metric's BANK scope, STOCK nature, monetary value type, and the unit/currency/scale mapping.
5. Approve the semantic mapping rule's scope, versioning, precedence, and provenance contract under DB-DES-014.
6. Validate the same semantic rule against an independent later-period BANK workbook before enabling production mapping.

No user decision is assumed by this report.

## 7. Result and next step

T07 demonstrates that seven owned source cells can be represented coherently by one candidate economic Metric and a categorical Dimension, while preserving subtotal and denomination distinctions. It does **not** establish a production-ready mapping catalog.

The next implementation-design step is to specify the versioned SemanticMappingRule persistence contract required by DB-DES-014, including exact approval scope and source-path key. Only after that design is reviewed should ORM/migration work be considered. The locked DB-ING-010 JSON remains unchanged; no Catalog registration, approval, code change, migration, test execution, workbook modification, or operational database access occurred.



---

### Absorbed: PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md

# Parsian Periodic Workbook — Annotation Map Draft

Status: **PROVISIONAL / NOT OWNER-APPROVED**  
Date: 2026-11-17  
Source workbook: `excel/parsian_periodic.xlsx`  
Source SHA-256: `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0`  
Audit evidence: `database/reports/template_annotation_audit_parsian_final_output.txt`  
Audit report blob SHA: `6f1c2d4ba5c5f965d864c641b550f298316ef8c3`

## 1. Scope and provenance

The corrected audit reports exactly one worksheet:

- Worksheet: `Recovered_Sheet1`
- Used range: `A1:L411`
- Merged ranges: 101
- Reading direction: right-to-left
- Visual mapping: column A is displayed at the right; the visual right edge of a table beginning in A maps to the right border of its column-A cells.

The earlier `Sheet1` was a temporary test worksheet and was deleted by the owner. **All previous `Sheet1` findings are withdrawn and excluded.** This report supersedes earlier two-worksheet interpretations.

The audit was run by the owner and supplied as text. The assistant did not open the XLSX directly and did not run tests.

## 2. Annotation inventory

| Annotation | Cell count | Interpretation |
|---|---:|---|
| Red | 17 | Candidate top-level table titles |
| Blue | 96 | Header cells |
| Green | 15 | Sub-table title markers |
| Yellow | 178 | Row-description/label cells |
| Gray | 459 | Positive extraction cells |
| Black fill | 0 | No cells with the explicitly black annotation fill were found |

Gray-cell value states reported by the audit:

- 89 blank cells — owner rule: extract as numeric zero.
- 134 numeric zero cells — preserve as zero.
- 236 numeric nonzero cells — preserve the observed numeric value.
- Total: 459 gray extraction cells.

Uncolored cells remain excluded. The 0 count for black fill means no black annotation fill was detected in this audit; it does not convert transparent/no-fill cells into black annotations.

## 3. Candidate top-level sections

The row intervals below are **title-to-next-title review intervals**, not approved table bounds. A red title is a candidate parent-table identifier; it does not by itself prove the complete rectangle or column bounds.

| ID | Red title cell and observed title | Review row interval | Header cells / rows | Gray extraction coordinates |
|---|---|---:|---|---|
| T01 | A8 — صورت سود و زیان | 8–57 | A10:E11 | B,D rows 13–31, 33–34, 36–42 |
| T02 | A58 — صورت سود و زیان جامع | 58–76 | A60:E61 | B,D rows 62, 64–68 |
| T03 | A77 — صورت وضعیت مالی | 77–127 | A79:E80 | B:C rows 82–94, 97–107, 109–119 |
| T04 | A128 — صورت تغییرات در حقوق مالکانه | 128–173 | A130:L130 | B:L rows 153–165 |
| T05 | A174 — صورت جریان های نقدی | 174–235 | A176:E177 | B,D rows 179–181, 183–190, 192–213 |
| T06 | A236 — مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول | 236–263 | A238:K239 | C,E,G,I rows 240–242, 245–253 |
| T07 | A264 — مانده سپرده های دریافتی از مشتریان | 264–276 | A266:F267 | C rows 269–275 |
| T08 | A277 — اقلام زیر خط | 277–299 | A279:F279; secondary header A297:D297 | B rows 280–283 |
| T09 | A300 — اطلاعات حق الوکاله و کفایت سرمایه | 300–310 | A302:D302 | C rows 303–308 |
| T10 | A311 — درآمد حاصل از تسهيلات اعطايي و سپرده گذاري | 311–333 | A313:G313 | D rows 315–332 |
| T11 | A334 — خالص سود (زیان) سرمایه گذاری ها | 334–350 | A336:D336 | C rows 337–339 |
| T12 | A351 — وضعیت شرکتهای سرمایه پذیر | 351–358 | A353:K354 | G:I rows 355–358 |
| T13 | A359 — ساير درآمدها و هزینه های عملياتي | 359–373 | A361:C361 | C363, C365, C367 |
| T14 | A374 — خالص ساير درآمدها و هزینه ها | 374–383 | A376:C376 | C377:C378 |
| T15 | A384 — هزینه های اداری و عمومی | 384–392 | A386:C386 | C387 |
| T16 | A393 — هزینه مالی | 393–402 | A395:C395 | C396:C398 |
| T17 | A403 — برنامه شرکت در خصوص تقسیم سود | 403–411 | A404:E404 | A405:E405 |

### Special observations

1. T08 has a second blue header at A297:D297 and uncolored data rows 298–299. No gray extraction cells exist in those rows. Under the current rule, those uncolored cells are excluded; the blue header alone does not authorize extraction.
2. T09 has a mixed header fill: A302, C302 and D302 are blue; B302 is not blue. The extraction coordinates are only C303:C308. The non-gray B-column cells are not extraction cells.
3. T17 has blue header A404:E404 and gray extraction cells A405:E405, but no yellow description column. This is the owner-confirmed valid exception; absence of yellow must not reject it.
4. No black annotation cells were identified in this audit.
5. Blank gray cells occur in T04 and T06; they remain extraction cells and must become zero during semantic extraction.

## 4. Green-marker sub-table partitions

The green marker establishes a row partition within its parent candidate section. The following row ranges are mechanically derived from marker order and the next marker / parent review interval. They are **provisional row partitions only**. Exact sub-table column bounds, header association, and complete parent table bounds are not yet approved.

| Parent candidate | Green marker | Provisional sub-table row interval | Yellow label rows |
|---|---|---:|---|
| T01 | A12 — عملیات در حال تداوم | 12–31 | 13–31 |
| T01 | A32 — عملیات متوقف شده | 32–34 | 33–34 |
| T01 | A35 — سود (زیان) پایه هر سهم | 35–42 | 36–42 |
| T02 | A63 — سایر اقلام سود و زیان جامع | 63–68 | 64–68 |
| T03 | A81 — دارایی ها | 81–94 | 82–94 |
| T03 | A96 — حقوق مالکانه | 96–107 | 97–107 |
| T03 | A108 — بدهی ها | 108–119 | 109–119 |
| T04 | A152 — تغییرات حقوق مالکانه در سال ۱۴۰۳/۰۶/۳۱ | 152–165 | 153–165 |
| T05 | A178 — جریان های نقدی حاصل از فعالیت های عملیاتی | 178–181 | 179–181 |
| T05 | A182 — فعالیت های سرمایه گذاری | 182–190 | 183–190 |
| T05 | A191 — فعالیت های تأمین مالی | 191–213 | 192–213 |
| T07 | A268 — سپرده های ریالی | 268–275 | 269–275 |
| T10 | A314 — درآمد تسهیلات اعطایی | 314–332 | 315–332 |
| T13 | A362 — سایر درآمدهای عملیاتی | 362–365 | 363, 365 |
| T13 | A366 — سایر هزینه های عملیاتی | 366–367 | 367 |

The rule does not mean that every row in a sub-table partition is a value row. Marker rows and intervening structural rows remain part of the structural partition; only gray cells are extraction cells.

## 5. Border and geometry evidence

- `THICK_OUTSIDE_RECTANGLES count=0` means no rectangle with the exact literal `thick` style was detected.
- The audit reports 101 border-evidence ranges, and the observed border style is `medium`.
- Several border ranges are partial or internal row/column boundaries; the report does not establish a complete outer rectangle for every candidate section.
- Therefore, **do not infer final table bounds from the red-title intervals, gray-cell extents, or the mere presence of medium borders**. The exact complete table rectangles still require owner review against the workbook's visual layout.
- Annotation colors are authoring evidence for this representative workbook only. Later Parsian reports are matched by the approved template structure, not by requiring the same colors or borders.

## 6. Current decisions and unresolved work

### Confirmed from owner decisions / current audit

- Only `Recovered_Sheet1` is in scope.
- Red cells identify 17 candidate top-level table titles.
- Green cells identify 15 candidate sub-table markers.
- Gray cells are the only positive extraction signal; blank gray means zero.
- Yellow description cells are common but not mandatory.
- Uncolored cells are excluded.
- No black annotation fill was found.
- Medium border evidence must be preserved; exact `thick` style is not mandatory.

### Still unresolved — do not mark Template approved

1. Owner approval of the complete rectangular bounds for all 17 candidate tables, including column bounds.
2. Owner approval of each green-marker partition and its exact column bounds.
3. Whether T08's secondary header at A297:D297 is an intentionally non-extractable descriptive block or requires a separate annotation change. Under the current workbook annotation it remains excluded.
4. Exact header/body/footer bounds where merged cells and split header groups occur.
5. Deterministic worksheet matching and coordinate-drift rules for later Parsian reports.
6. Validation against a second, later Parsian periodic workbook. No second workbook has yet been identified in the project context; the existing reports 1–3 are audits of the same sample workbook, not independent layout-drift evidence.

## 7. Next gate

The next required evidence is a second Parsian periodic XLSX from a later reporting period. It must be compared against this sample's candidate structure to measure row/column shifts, inserted/deleted sections, merged-header changes, and table/sub-table inventory changes. Until that comparison and owner bounds approval are complete, this document remains a draft evidence map, not a production Template.


## 8. Superseding structural evidence from report 3 — 2026-11-17

This section supplements and supersedes the earlier statements in sections 2, 5 and 6 where the 2026-11-17 audit was interpreted as finding zero black cells or as providing no complete rectangular bounds.

### 8.1 Provenance limitation

`parsian_periodic_report_3.md` is a direct OOXML audit of the earlier two-sheet package with SHA-256 `69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06`. The corrected one-sheet workbook has SHA-256 `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0`. The owner removed the temporary `Sheet1`; all findings from that sheet are excluded. The report-3 findings below concern `Recovered_Sheet1`, but the available evidence does not include a worksheet XML hash proving byte-level identity with the retained sheet in the corrected workbook. Treat these as detailed historical evidence requiring final confirmation where material.

### 8.2 Border-supported candidate bounds

Report 3 found continuous distinguishable outer edges on all four sides of each main-sheet candidate:

| ID | Red title | Evidence bounds | Border style |
|---|---|---|---|
| T01 | A8 | A10:D42 | medium |
| T02 | A58 | A60:D68 | medium |
| T03 | A77 | A79:C119 | medium |
| T04 | A128 | A130:L165 | medium |
| T05 | A174 | A176:D213 | medium |
| T06 | A236 | A238:I253 | medium |
| T07 | A264 | A266:C275 | medium |
| T08 | A277 | A279:B283 | medium |
| T09 | A300 | A302:C308 | medium |
| T10 | A311 | A313:D332 | medium |
| T11 | A334 | A336:C339 | medium |
| T12 | A351 | A353:I358 | medium |
| T13 | A359 | A361:C367 | medium |
| T14 | A374 | A376:C378 | medium |
| T15 | A384 | A386:C387 | medium |
| T16 | A393 | A395:C398 | thin |
| T17 | A403 | A404:E405 | thin |

All four edges were reported continuous, without gaps. The ordinary grid border is also `medium`, but has RGB `FFDDDDDD`; the candidate perimeter uses indexed 64. Therefore style name alone is insufficient to distinguish table boundaries.

These are evidence-supported sample bounds, **not yet owner-approved production Template bounds**. Blue headers and uncolored values occur outside several rectangles; they do not authorize automatic expansion or extraction.

### 8.3 Correction to black-fill inventory

Report 3's direct OOXML inspection found 492 black-filled cells on `Recovered_Sheet1`:
- 252 cells with theme 1, tint 0.05;
- 240 cells with theme 1, tint 0.

The newer annotation audit's `BLACK=0` result is incomplete because it did not classify these theme-based black fills. Withdraw the zero-black conclusion. Black-filled cells remain excluded under the owner's convention. T04 contains a fully black block `A131:L151` with 136 numeric values; confirm the intended exclusion of this whole block before final Template approval.

The 89 blank gray cells are distributed as 85 in T04 and 4 in T06. They remain extraction cells and map to numeric zero under the owner's rule.

### 8.4 Remaining structural review points

- T03 row 95: blue `A95:C95` inside the border and `D95` outside; role as secondary header/partition remains unresolved.
- T06 rows 243–244 and associated uncolored numeric cells remain excluded under the gray-only rule; confirm whether this is intentional.
- T13 row 364 contains uncolored cells between yellow rows; do not infer semantics.
- T02 has a few non-ordinary border sides extending outside its rectangle; confirm they are decorative/adjacent.
- Blue header columns and uncolored values outside the rectangles remain excluded unless the owner explicitly revises the annotation.
- T17 remains the owner-confirmed no-yellow exception.
- Green-marker partitions are provisional where they intersect unusual header/separator rows; notably T03 A81 through row 95 and T13 A362 through row 365.

Detailed analysis and all caveats are in `PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md`.

### 8.5 Current status

The 17 candidate bounds now have continuous border evidence in report 3, but Template approval is still blocked on owner confirmation, theme-fill audit coverage, and unresolved exceptions. Report 3 audits the same sample workbook, not a second reporting period; a genuinely separate Parsian periodic workbook is still required for layout-drift validation.


## 9. Owner clarifications — structural questions closed (2026-11-17)

This section records the owner's explicit decisions and supersedes the corresponding provisional questions in sections 5, 6, and 8.4.

- **T03 row 95:** B95 duplicates B79 and C95 duplicates C79. These repeated headers are redundant and are ignored; they are not a secondary header and do not create a structural partition. D95 is outside the T03 bounds `A79:C119` and is irrelevant.
- **T06 rows 243–244:** black-filled cells and uncolored cells inside the table are excluded from extraction. The same gray-only positive extraction rule applies throughout the table.
- **T13 row 364:** uncolored cells are excluded under the same rule; no semantic interpretation or special separator classification is needed.
- **T02 border extensions:** the red title cell is the table-identification signal. Border marks outside the candidate bounds do not expand the table. T02 remains `A60:D68`.
- **General extraction rule:** only gray-annotated cells are positive extraction targets. Black-filled and uncolored cells are excluded, including when they contain numeric values. A blank gray cell is different: it is an extraction target and maps to numeric zero.

The former owner-confirmation questions about T03 row 95, T06 rows 243–244, T13 row 364, and T02 border extensions are closed. These decisions do not by themselves approve all 17 table bounds or complete the separate-period layout-drift validation.


## 10. Consolidated coordinate draft for Company Table Layout Template — 2026-11-18

This section converts the report-3 evidence and owner clarifications into explicit A1-coordinate candidates. It is a normalized working draft, **not yet an owner-approved production Template**. All coordinates refer only to `Recovered_Sheet1`; the deleted test worksheet is excluded.

### 10.1 Top-level table candidates

| Table | Red title cell | Candidate table bounds | Header evidence | Status |
|---|---|---|---|---|
| T01 | A8 | `A10:D42` | `A10:D11` | Candidate |
| T02 | A58 | `A60:D68` | `A60:D61` | Candidate |
| T03 | A77 | `A79:C119` | `A79:C80`; ignore redundant `B95:C95` | Candidate |
| T04 | A128 | `A130:L165` | `A130:L130` | Candidate |
| T05 | A174 | `A176:D213` | `A176:D177` | Candidate |
| T06 | A236 | `A238:I253` | `A238:I239` | Candidate |
| T07 | A264 | `A266:C275` | `A266:C267` | Candidate |
| T08 | A277 | `A279:B283` | `A279:B279`; separate blue region `A297:D297` is not part of this table | Candidate |
| T09 | A300 | `A302:C308` | A302 and C302 are blue; B302 is not blue; D302 lies outside the candidate bounds | Candidate |
| T10 | A311 | `A313:D332` | `A313:D313` | Candidate |
| T11 | A334 | `A336:C339` | `A336:C336` | Candidate |
| T12 | A351 | `A353:I358` | `A353:I354` | Candidate |
| T13 | A359 | `A361:C367` | `A361:C361` | Candidate |
| T14 | A374 | `A376:C378` | `A376:C376` | Candidate |
| T15 | A384 | `A386:C387` | `A386:C386` | Candidate |
| T16 | A393 | `A395:C398` | `A395:C395` | Candidate |
| T17 | A403 | `A404:E405` | `A404:E404` | Candidate; owner-confirmed no-yellow exception |

The red title coordinate identifies the corresponding table section. The candidate rectangle is taken from report-3 structural evidence and is not expanded to include external borders, adjacent formatting, blue cells, or uncolored values. In particular, T02 remains `A60:D68`; its external border marks do not extend the table.

### 10.2 Green-marker sub-table coordinate candidates

The following exact A1 ranges are mechanically derived by combining each green-marker row interval with its parent candidate table's column span. The marker row is included as the sub-table's title row. These are candidate structural partitions; they do not imply that every cell in the rectangle is extractable.

| Parent | Green marker | Candidate sub-table bounds |
|---|---|---|
| T01 | A12 | `A12:D31` |
| T01 | A32 | `A32:D34` |
| T01 | A35 | `A35:D42` |
| T02 | A63 | `A63:D68` |
| T03 | A81 | `A81:C94` |
| T03 | A96 | `A96:C107` |
| T03 | A108 | `A108:C119` |
| T04 | A152 | `A152:L165` |
| T05 | A178 | `A178:D181` |
| T05 | A182 | `A182:D190` |
| T05 | A191 | `A191:D213` |
| T07 | A268 | `A268:C275` |
| T10 | A314 | `A314:D332` |
| T13 | A362 | `A362:C365` |
| T13 | A366 | `A366:C367` |

Sub-table columns are inherited from the parent table candidate. Green-marker partitions define structural ranges only. Extraction remains cell-based: gray cells are extracted; black and uncolored cells are excluded; blank gray cells become numeric zero. T03 row 95 is not part of any secondary header or sub-table partition; B95/C95 duplicate B79/C79 and are ignored, while D95 lies outside T03.

### 10.3 Explicit non-extraction and special cases

- Black-filled cells are excluded, including theme-based black fills. The earlier corrected-audit count of zero black cells is not authoritative; report 3 found theme-based black fills. No theme-fill re-audit is being performed in this step.
- Uncolored cells are excluded even when they contain numeric values, including T06 rows 243–244 and T13 row 364.
- Blank gray cells are extraction targets and map to numeric zero.
- T04 black-filled block `A131:L151` is excluded under the general black-cell rule.
- T08's blue region `A297:D297` and uncolored rows 298–299 do not create an additional table or extraction region.
- T09's B302 is not blue; its presence inside the candidate rectangle does not make it a header cell.
- T17 remains valid without a yellow description column.

### 10.4 Approval boundary

This coordinate draft resolves the four owner questions recorded in section 9 and provides explicit candidate A1 bounds for the 17 tables and 15 green-marker partitions. It does **not** silently convert historical report-3 evidence into owner approval. The next owner-review gate is to accept or correct the listed table rectangles and the mechanically derived sub-table ranges. Header/body/footer segmentation and deterministic matching of later workbooks remain separate design work. Theme-fill re-audit and second-period drift validation remain deferred as previously agreed.


## 11. Owner spot-check status — 2026-11-18

The owner reports that several candidate table/sub-table ranges were checked and no issue was found in the checked examples. This is recorded as a successful **spot check only**. The owner has not stated that every one of the 17 top-level table bounds and 15 sub-table bounds was individually reviewed or approved.

Accordingly:
- Keep all coordinates in section 10 as the current working candidate map.
- Do not relabel the complete set as owner-approved production bounds.
- No correction has been requested for the sampled ranges.
- Continue with header/body/footer segmentation as a provisional structural analysis, explicitly preserving unresolved boundaries and avoiding inferred certainty.
- Task 033 remains PARTIAL; the spot check does not complete template approval or independent-period drift validation.


## 12. Provisional Header / Body / Footer segmentation — 2026-11-18

This is a structural segmentation draft derived from the candidate rectangles in section 10 and the currently recorded blue-header evidence. It is provisional: it does not promote candidate table bounds to approved Template bounds. “Body” here means the rows inside the candidate rectangle after the identified parent header; it does not mean every cell is extractable. Gray-only extraction, black/uncolored exclusion, blank-gray-to-zero, and green sub-table markers continue to apply.

| Table | Candidate bounds | Parent Header | Provisional Body | Footer evidence |
|---|---|---|---|---|
| T01 | A10:D42 | A10:D11 | A12:D42 | None identified |
| T02 | A60:D68 | A60:D61 | A62:D68 | None identified |
| T03 | A79:C119 | A79:C80 | A81:C119 | None identified; repeated B95/C95 ignored |
| T04 | A130:L165 | A130:L130 | A131:L165 | None identified; black A131:L151 remains excluded |
| T05 | A176:D213 | A176:D177 | A178:D213 | None identified |
| T06 | A238:I253 | A238:I239 | A240:I253 | None identified; uncolored/black rows remain excluded |
| T07 | A266:C275 | A266:C267 | A268:C275 | None identified |
| T08 | A279:B283 | A279:B279 | A280:B283 | None identified; A297:D297 is outside this table and not a footer |
| T09 | A302:C308 | A302:C302 (mixed fill; B302 not blue) | A303:C308 | None identified |
| T10 | A313:D332 | A313:D313 | A314:D332 | None identified |
| T11 | A336:C339 | A336:C336 | A337:C339 | None identified |
| T12 | A353:I358 | A353:I354 | A355:I358 | None identified |
| T13 | A361:C367 | A361:C361 | A362:C367 | None identified |
| T14 | A376:C378 | A376:C376 | A377:C378 | None identified |
| T15 | A386:C387 | A386:C386 | A387:C387 | None identified |
| T16 | A395:C398 | A395:C395 | A396:C398 | None identified |
| T17 | A404:E405 | A404:E404 | A405:E405 | None identified |

### 12.1 Interpretation and limits

1. The ranges above partition the candidate rectangle into parent Header and provisional Body only. No Footer rows have been established from the current evidence. Do not manufacture an empty Footer range or classify the last data row as a footer by position alone.
2. Green sub-table marker rows are retained inside the parent Body as structural sub-table titles. They are not parent-table headers and do not independently imply a new parent table.
3. The header evidence for T09 is mixed: A302 and C302 are blue, B302 is not blue, and D302 lies outside the candidate rectangle. Preserve this exact cell-level fact; do not widen or normalize the header to a fully blue row.
4. T03's duplicate B95/C95 cells are ignored and do not split the Body. T08's separate blue A297:D297 region is outside the candidate rectangle and is not a Footer.
5. Body membership is not extraction permission. Only gray cells are extracted; black and uncolored cells are excluded. Blank gray cells map to zero.
6. No explicit total/subtotal/footer classification is inferred from labels or numeric values in this structural pass. Financial semantic classification is a separate later step.
7. These proposed row partitions should be checked against the workbook by the owner where necessary. The owner's successful spot check does not imply review of every row boundary.

### 12.2 Next segmentation gate

Before encoding these fields in a production Template schema, resolve whether the schema needs explicit header_ranges, body_ranges, and optional footer_ranges (supporting discontiguous/multi-level headers), and define whether sub-table headers are represented as nested header ranges or as independent sub-table structures. Keep footer ranges optional and empty unless directly evidenced. A later-period workbook is still required for coordinate-drift validation.


## 13. Template hierarchy and query-oriented storage decision — 2026-11-18

**Architecture decision:** the Template is stored as normalized relational metadata for deterministic extraction and efficient application requests. It is not designed as a human-facing reconstruction of the Excel workbook.

- A top-level table is a structural parent. A green-marker sub-table is a child record with its own stable identifier and an explicit parent reference.
- A child sub-table inherits the parent's column/header definition by reference when its column meanings, order, units/basis, and temporal interpretation are unchanged. Do not copy the parent's header rows or column definitions into the child.
- A child stores its own header definition only when one or more of those meanings or interpretations differ. In that case it references its own explicit header range(s) and has its own resolved column definitions. It may still inherit unchanged column definitions individually where the schema supports per-column inheritance; otherwise define the child header as a complete override. The chosen implementation must never silently combine conflicting definitions.
- Header is a logical definition, not necessarily one contiguous rectangle. Store one or more ordered header ranges/levels, with explicit precedence/order. Preserve merged-cell and multi-level header structure as needed to resolve column meaning.
- Body and optional Footer are separately represented structural ranges. Footer is absent/null when not explicitly identified. A final row is not a Footer merely because it is last.
- The template should retain exact source coordinates as provenance/locators, but application requests should target canonical table/sub-table/field identifiers and report-period dimensions—not repeatedly interpret Excel coordinates or display labels at query time.
- Do not persist duplicated header text, copied parent definitions, raw cell grids, or derived values merely to make the template visually resemble Excel. Persist stable IDs, relationships, versioned semantic definitions, coordinate locators, and extraction policy as normalized records with foreign keys and uniqueness constraints.

### Query-oriented relationship model

Company + ReportType -> TemplateVersion -> TableDefinition -> SubTableDefinition

Table/SubTable -> HeaderDefinition (own or inherited reference) -> Column/FieldDefinition

Table/SubTable -> BodyRange(s) -> ExtractionCell/Column mapping

Table/SubTable -> optional FooterRange(s)

For Parsian candidates, all 15 green-marker sub-tables initially inherit the parent header by reference as the default schema decision. This is a provisional mapping assumption pending workbook-specific confirmation that a child changes column meaning, period, unit/basis, or ordering. Do not create 15 duplicate header definitions. If a child-specific header difference is later established, add an explicit child override and record its provenance.

This decision determines the storage model; it does not approve the candidate coordinates or complete Task 033. Owner spot-check status and the separate-period drift-validation gate remain unchanged.



---

### Absorbed: PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md

# Parsian Periodic — Structural Review of Report 3

Status: **EVIDENCE REVIEW COMPLETE / TEMPLATE STILL PROVISIONAL**  
Date: 2026-11-17  
Source: `database/reports/parsian_periodic_report_3.md`  
Source blob SHA: `44d16ddcc2335128bf343db89f2ed9934b96f231`  
Workbook SHA recorded in report 3: `69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06`  
Current corrected workbook SHA from the 2026-11-17 audit: `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0`

## 1. Scope and provenance limitation

Report 3 is a direct OOXML re-audit of the earlier `parsian_periodic.xlsx`. It inspected two worksheets. The owner subsequently deleted the temporary `Sheet1`; only `Recovered_Sheet1` remains in the corrected workbook.

Report 3 is therefore **not a second-period workbook** and cannot validate layout drift between reporting periods. Its findings for `Recovered_Sheet1` are valuable detailed evidence for the sample, but the workbook SHA differs from the corrected workbook SHA. The available reports do not provide a sheet-XML hash proving byte-for-byte identity of the retained worksheet across the two workbook packages. Treat the report-3 bounds as strong historical structural evidence for the main sheet, subject to final confirmation against the corrected sample if any disputed coordinate affects approval.

All `Sheet1` findings, including S01 `A16:E24`, red `A14`, and green `A19`, are excluded as temporary-test-sheet noise.

## 2. Important correction: black fill detection

Report 3's direct OOXML inventory identifies **492 black cells on Recovered_Sheet1**:
- 252 cells: theme 1, tint 0.05
- 240 cells: theme 1, tint 0

It also identifies 459 gray cells (89 blank), 182 yellow, 129 blue (including 4 cells of a second blue shade), 17 red, and 15 green. Some counts include styled non-anchor cells inside merged ranges.

The corrected 2026-11-17 annotation audit reported zero black cells. This is a detection/classification gap: theme-based black fills were not included in its explicit black-fill count. Consequently:
- the statement “there are zero black cells” is withdrawn;
- the current annotation audit must not be treated as complete for theme-based fill roles;
- black-filled cells remain excluded under the owner's annotation convention;
- do not treat the 492 count as independently revalidated against the corrected workbook until the retained sheet is confirmed.

The same XML report distinguishes ordinary borders (`medium`, RGB `FFDDDDDD`) from non-ordinary table-edge borders (`medium` or `thin`, indexed 64). Border style name alone is not a valid discriminator.

## 3. Border-supported candidate table bounds

Report 3 found continuous distinguishable outer-edge evidence on all four sides of each of the following 17 main-sheet candidates. These are **evidence-supported sample bounds**, not yet owner-approved production Template bounds.

| ID | Red title cell | Candidate bounds | Dimensions | Border |
|---|---|---|---:|---|
| T01 | A8 | A10:D42 | 33 × 4 | medium |
| T02 | A58 | A60:D68 | 9 × 4 | medium |
| T03 | A77 | A79:C119 | 41 × 3 | medium |
| T04 | A128 | A130:L165 | 36 × 12 | medium |
| T05 | A174 | A176:D213 | 38 × 4 | medium |
| T06 | A236 | A238:I253 | 16 × 9 | medium |
| T07 | A264 | A266:C275 | 10 × 3 | medium |
| T08 | A277 | A279:B283 | 5 × 2 | medium |
| T09 | A300 | A302:C308 | 7 × 3 | medium |
| T10 | A311 | A313:D332 | 20 × 4 | medium |
| T11 | A334 | A336:C339 | 4 × 3 | medium |
| T12 | A351 | A353:I358 | 6 × 9 | medium |
| T13 | A359 | A361:C367 | 7 × 3 | medium |
| T14 | A374 | A376:C378 | 3 × 3 | medium |
| T15 | A384 | A386:C387 | 2 × 3 | medium |
| T16 | A393 | A395:C398 | 4 × 3 | thin |
| T17 | A403 | A404:E405 | 2 × 5 | thin |

Report 3 states that every outer edge is continuous, with no gaps, for all 17 candidates. T02 has a few additional border sides extending outside its rectangle; these do not alter the listed rectangle.

## 4. Extraction and exclusion evidence

- Gray extraction cells: 459 total; 89 are blank. Per the owner's explicit rule, blank gray cells map to numeric zero during semantic extraction, not NULL.
- The 89 blank gray cells are distributed across T04 (85) and T06 (4).
- Black-filled cells are excluded. Report 3 identifies black values in many tables, including interleaved black columns in T01/T02/T05/T06 and a full black block in T04 rows 131–151.
- The T04 black block spans A131:L151 and contains 136 numeric values. Every black-filled cell is excluded under the owner's general rule; no separate block-level exception is needed.
- T17 is a valid no-yellow exception according to the owner's later clarification: A404:E404 blue header and A405:E405 gray extraction cells. It has a thin but continuous outer border.
- T08 contains a secondary blue header at A297:D297 and uncolored values at rows 298–299, outside the T08 border. These are not extraction cells under the current gray-only rule.
- U01 A297:D299 is a separate unbordered blue-header/uncolored-value region with no red table title. It is not promoted to an extractable table.
- Blue header cells and uncolored valued cells extend beyond the border on several candidates. They are not automatically included in table bounds or extraction. In particular, do not expand table bounds merely to include columns with uncolored values.

## 5. Sub-table and structural exceptions requiring explicit treatment

Report 3 confirms 15 green markers on the main sheet. The row-partition rule can be applied provisionally, but these cases need explicit handling:
- T03 row 95: B95 duplicates B79 and C95 duplicates C79. The owner classifies these repeated headers as redundant; ignore A95:C95 for header/semantic purposes. D95 is outside T03 bounds `A79:C119` and is irrelevant.
- T13 row 364 is uncolored. It is excluded under the general rule for uncolored cells; no semantic interpretation is required.
- T02 has yellow row A62 before its first green marker A63. That row belongs to the parent table but not to a green-marker-defined sub-table under the current partition rule.
- Several bordered tables have yellow labels but no green markers (T06, T08, T09, T11, T12, T14, T15, T16). This is valid: green markers are optional, not a required property of every table.
- Merged ranges do not cross the 17 candidate table boundaries in report 3. However, merged non-anchor cells carry annotation fills; the annotation reader must preserve those styles rather than relying only on openpyxl anchor-cell values.

## 6. Unresolved owner decisions / risks

Owner decisions received on 2026-11-17 resolve the former annotation questions:
1. T03 row 95 is redundant: B95 = B79 and C95 = C79. Ignore these repeated header cells; D95 is outside the table and is not relevant.
2. T06 rows 243–244: black-filled and uncolored cells inside the table are excluded. Only gray cells are positive extraction cells.
3. T13 row 364: same rule; uncolored cells are excluded.
4. T02 bounds are not expanded because of border extensions. The red title is the table-identification signal; border evidence is not the criterion for extending the table.
5. Black-filled cells anywhere in the table are excluded, as are uncolored cells. Blank gray cells remain extraction cells and map to zero.

No owner decision is outstanding for these points.

The columns outside several bordered rectangles contain blue headers and uncolored values. Under the current rule they remain excluded; expanding the table geometry to include them would require an explicit owner decision and revised annotation.

## 7. Result and next gate

The report supplies continuous border-supported candidate bounds for all 17 main-sheet tables, resolving the earlier uncertainty about whether complete rectangles could be established from available evidence. It also exposes a significant blind spot in the newer audit's theme-color classification.

Task DB-ING-006 / Task 033 remains **PARTIAL**:
- sample candidate bounds now have detailed historical border evidence;
- theme-fill re-audit is deferred and is not part of the current approval gate;
- the previously listed annotation exceptions have been resolved by the owner;
- the map remains provisional pending approval of the complete table/sub-table geometry and remaining template metadata;
- comparison with a genuinely different Parsian periodic workbook is deferred; reports 1–3 are still audits of the same sample.

No code was changed and no tests were run as part of this report review. The assistant reviewed the Markdown report only; it did not open the XLSX directly.

