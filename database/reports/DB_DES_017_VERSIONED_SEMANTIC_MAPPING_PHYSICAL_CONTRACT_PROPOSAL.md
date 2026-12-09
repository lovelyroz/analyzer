# DB-DES-017 — Versioned Semantic Mapping Physical Contract Proposal

**Status:** Physical-design proposal only; NOT owner-approved, NOT implemented, and NOT migration authorization  
**Date:** 2026-12-09  
**Scope:** BANK / PERIODIC_FINANCIAL first implementation slice; reusable core for later industry/report-family extensions  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-011, DB-DES-014, DB-ING-012, DB-ING-013

## 1. Purpose

DB-DES-014 defines the logical rule: a complete source row/column context must resolve to exactly one canonical FinancialMetric, approved Dimensions, temporal interpretation, unit/scale, value semantics and provenance. DB-DES-008 and DB-DES-009 require semantic mapping to remain separate from physical Template layout and require the ReportVersion to identify the exact interpretation standard used.

The current implementation has a persistent shared-BANK Template catalog, canonical Metric rows, generic identity approvals, canonical facts and provenance. It does not yet persist a versioned SemanticMappingRule catalog. This proposal specifies the smallest relational layer that can close that gap without placing semantic meaning in TemplateColumnSlot or hardcoding workbook coordinates.

This document is design only. No ORM, migration, seed data, approval, ingestion or operational database change is authorized.

## 2. Current implementation facts and compatibility constraints

1. `CompanyTableTemplateVersion` and `TemplateLayoutNode` already provide immutable structural version identity and node scope.
2. `TemplateColumnSlot` is physical layout metadata. It must remain free of Metric/Dimension meaning.
3. `FinancialMetric` is the stable Metric catalog. The canonical writer resolves a Metric using an active identity binding and approval scoped to `industry_code`.
4. `CanonicalDimensionMember` persists approved dimension/value identities in a fact's dimension set; the reviewed models do not expose a separately versioned semantic rule catalog.
5. `CanonicalReportVersion` already stores the exact `template_version_id`, template hash and template approval reference, but has no `interpretation_standard_version_id`.
6. `CanonicalFactProvenance` currently has a UNIQUE `fact_id` constraint (one provenance row per fact). DB-DES-009's broader one-to-many provenance proposal is therefore not yet implemented. This proposal does not silently change that cardinality.
7. `CanonicalInputSpec` and `PlannedFact` carry selected Metric, dimensions, temporal values and approval references, but no durable SemanticMappingRule identity. A future adapter integration must preserve that rule identity through Admission and Writer rather than dropping it.

## 3. Proposed relational model

### 3.1 `canonical_interpretation_standard_versions`

One immutable version is the approval bundle selected by a ReportVersion.

| Field | Proposed meaning |
|---|---|
| `interpretation_standard_version_id` | Integer PK |
| `industry_code` | Controlled industry scope; BANK for the first slice |
| `report_type_id` | FK to controlled canonical report type |
| `template_version_id` | FK to exact approved shared TemplateVersion |
| `version_number` / `version_label` | Positive sequence and stable human-readable label |
| `status` | DRAFT / APPROVED / RETIRED |
| `standard_sha256` | Hash of the complete canonical standard payload (rules, paths, dimensions, normalization profile) |
| `approval_ref` | FK to generic canonical approval; required only for APPROVED/RETIRED-after-approval |
| `created_by`, `created_at`, `approved_by`, `approved_at`, `retired_by`, `retired_at` | Lifecycle attribution |

Constraints:
- Unique `(industry_code, report_type_id, template_version_id, version_number)` and unique label within the same scope.
- At most one APPROVED interpretation version for one exact industry/report/template-version scope.
- DRAFT has no approval fields; APPROVED requires active approval reference and attribution; RETIRED preserves prior approval lineage.
- An approved version and every child rule/path are immutable. Any semantic change creates a new version; no in-place edits.
- Approval scope binds industry, report type, template ID, template version label, template hash, interpretation version label and standard hash. The approval must not be a generic approval of only the word “BANK”.

The shared BANK Template remains scoped by `(industry_code='BANK', report_type_id)`. Company identity is not part of this standard scope; the company-specific fiscal calendar and report periods remain selected separately.

### 3.2 `canonical_semantic_mapping_rules`

One row binds one complete source context to one canonical output.

| Field | Proposed meaning |
|---|---|
| `semantic_mapping_rule_id` | Integer PK |
| `interpretation_standard_version_id` | FK to exact interpretation version |
| `layout_node_id` | FK to TABLE/SUBTABLE node in that exact TemplateVersion |
| `source_context_key` | Canonical JSON containing the complete ordered row path, ordered header path, and only explicitly approved contextual qualifiers |
| `source_context_sha256` | SHA-256 of canonical context JSON; deterministic lookup key |
| `column_slot_id` | Optional FK when the approved rule genuinely requires a positional/slot distinction; not a default substitute for semantic paths |
| `metric_external_identity` / `metric_approval_ref` | Approved canonical Metric identity and its approval reference |
| `temporal_type` | INSTANT or DURATION |
| `duration_basis` | NULL for INSTANT; explicit YTD for BANK PERIODIC_FINANCIAL DURATION |
| `source_unit`, `source_currency`, `source_scale` | Explicit source measurement contract |
| `scenario` | ACTUAL / FORECAST / PLAN |
| `aggregation_role` | COMPONENT / SUBTOTAL / TOTAL / RECONCILIATION / MEMO, as supported by the reviewed accounting structure |
| `aggregation_group_code` | Optional stable grouping for non-additive related presentations |
| `value_state_policy` | Explicit source value/blank handling policy |
| `rule_fingerprint` | Hash of the immutable rule payload, including dimension children |

The logical unique key is `(interpretation_standard_version_id, source_context_sha256)`. The canonical JSON is retained, not only its hash, so reviewers can inspect the exact source path and reproduce the lookup. A hash collision or a same-hash/different-payload case is a hard integrity error.

Matching rules:
- Include the TABLE/SUBTABLE node, full ordered row-axis path, full ordered column-header path and every context qualifier required to distinguish meaning.
- Do not use the raw coordinate as the semantic identity by default. A coordinate or ColumnSlot may be included only when the approved Template explicitly defines a positional distinction and the matcher proves that position.
- No fuzzy matching, partial path, neighboring-column fallback, implicit wildcard, or generic OTHER rule.
- Zero matching rules or more than one matching rule rejects the entire report.
- Exact source context must be reconstructed from the approved Template and workbook observations before rule lookup.

### 3.3 `canonical_semantic_mapping_rule_dimensions`

One child row per Dimension required by the rule.

| Field | Proposed meaning |
|---|---|
| `semantic_mapping_rule_dimension_id` | Integer PK |
| `semantic_mapping_rule_id` | FK to rule |
| `dimension_external_identity` / `dimension_approval_ref` | Approved Dimension identity and approval |
| `dimension_value_external_identity` / `dimension_value_approval_ref` | Approved controlled value identity and approval |
| `ordinal` | Deterministic order for canonical serialization |

Constraints:
- Unique `(semantic_mapping_rule_id, dimension_external_identity)`: one value per Dimension per rule.
- The value must be approved under the stated Dimension and applicable scope.
- No raw row label, company name, currency label or arbitrary workbook string may create a Dimension value during ingestion.
- Rule dimensions are sorted deterministically when constructing the canonical DimensionSet.

### 3.4 Row/Header path representation

For the first implementation slice, the ordered paths may be stored as canonical JSON snapshots inside `source_context_key`, with explicit arrays for row-axis and header-axis levels. Each level retains source coordinate, literal text, normalized token, level role and merged-anchor provenance where applicable.

This avoids adding separate path tables before the first implementation proves reuse and query needs. If path reuse, alias governance or independent path lifecycle later requires normalization, dedicated version-scoped path/level tables can be added additively. A JSON path is not permission to discard the exact source evidence or normalize labels heuristically.

## 4. ReportVersion and provenance linkage

1. Add nullable `interpretation_standard_version_id` FK to `canonical_report_versions` for historical compatibility. Existing rows remain NULL; do not guess/backfill.
2. New Excel ReportVersions must provide exactly one APPROVED interpretation version whose industry, report type and TemplateVersion match the ReportVersion's company, report type and exact template FK/hash.
3. Add `semantic_mapping_rule_id` FK to `canonical_fact_provenance`. Every new Excel fact must point to exactly one rule belonging to the interpretation version bound to its ReportVersion.
4. The Adapter/Candidate/Admission/Writer pipeline must carry the exact rule ID and standard version ID end-to-end. The Writer re-resolves the active approval, rule fingerprint, metric binding, dimensions and TemplateVersion; it must not trust caller-supplied labels or an unverified ID.
5. Keep the current one-provenance-row-per-fact uniqueness for the first single-source proof unless a concrete multi-input fact is demonstrated. If multi-input provenance is required, design a separate additive cardinality change with DB-DES-009 reconciliation; do not remove the UNIQUE constraint implicitly.
6. Historical facts with no semantic rule remain readable under their existing provenance contract; they are not retroactively assigned a rule.

## 5. Temporal and value boundary

- The semantic rule supplies expected temporal kind and duration basis; the actual Jalali start/end are still explicit per-coordinate period assignments.
- A rule cannot store a single report-wide period where rows have INSTANT/DURATION exceptions.
- INSTANT requires no duration basis. DURATION requires YTD or STANDALONE; BANK PERIODIC_FINANCIAL accepts only YTD as already enforced by Candidate, Admission and Writer.
- Fiscal-year start comes from the company's persisted fiscal calendar, not from a guessed workbook default.
- Source monetary amounts retain the project-wide million-Rial reporting scale. EPS remains Rial/share; rates and ratios remain non-monetary types. No decimal values are introduced into persisted canonical facts.
- Source denomination (for example, foreign-currency deposits) is a semantic Dimension only when explicitly supported; it must not be confused with the reporting currency of the numeric amount.
- Actual, Forecast and Plan remain distinct scenario values; a textual forecast narrative is not a FinancialFact.
- Aggregation role is not a replacement for Metric/Dimension identity. It is a control that prevents summing a subtotal/total with its components or double-counting summary/detail presentations.

## 6. Lifecycle and approval

- DRAFT standard versions may be edited only before approval.
- Approval is a separate lifecycle action requiring an authorized actor and an active generic CanonicalApproval with exact scope/hash.
- APPROVED versions and their child rules are immutable.
- A semantic correction, changed Metric/Dimension, unit, temporal rule, row/header path, aggregation role or precedence requires a new interpretation-standard version.
- RETIRED versions remain available to validate historical ReportVersions but cannot be selected for new ingestion.
- No auto-approval is permitted because a source workbook was inspected or because a candidate mapping passed tests.
- The UI must not expose “approve” until actor authentication/authorization is established; current repository actor strings alone do not authenticate a person.

## 7. Required atomic validation

Before creating any canonical fact:
1. Resolve the exact APPROVED TemplateVersion and its matching APPROVED interpretation-standard version.
2. Reconstruct the exact complete row/header/context path from observations and the matched layout node.
3. Resolve exactly one SemanticMappingRule by its full context hash and compare the canonical JSON payload.
4. Verify rule, metric, Dimension and Dimension-value approvals and all scopes.
5. Validate metric flow/stock against temporal type; validate duration basis and explicit Jalali period.
6. Validate unit, currency, scale, scenario, value-state and aggregation role.
7. Reject duplicate canonical identities and conflicting summary/detail rules across the entire report.
8. Carry rule identity into provenance and commit all report/facts/provenance atomically under the existing ingestion transaction contract.

Any missing, ambiguous, stale, revoked, cross-scope, conflicting or unapproved mapping rejects the whole report. No partial admission and no guessed mapping.

## 8. Migration sequence proposal (not authorization)

1. **Design/owner review:** approve the logical fields, key semantics, approval scope, lifecycle and provenance linkage.
2. **ORM-only implementation:** add models and constraints plus pure repository/resolver contracts; do not touch operational DB.
3. **Tests:** cover exact-path success, unknown path, duplicate rule, hash/payload mismatch, wrong TemplateVersion, wrong industry/report type, revoked approval, wrong Metric temporal type, dimension mismatch, subtotal/duplicate controls, and historical NULL standard compatibility.
4. **Migration design:** add the three semantic tables and additive ReportVersion/provenance FKs; include SQLite-compatible partial unique indexes and FK checks. No data backfill.
5. **Adapter/Admission/Writer integration:** carry rule and standard IDs and fail closed; retain current explicit period assignment DTO.
6. **Independent later-period Workbook acceptance:** prove structural and semantic stability; if changed, create a reviewed new Template/interpretation version rather than weakening matching.
7. Only after owner approval and migration rehearsal may an operational migration be separately considered.

## 9. Open design decisions

These decisions require owner review before implementation:
1. Is one interpretation-standard version per exact BANK/report-type/TemplateVersion the accepted bundle boundary?
2. Should the canonical path snapshot use canonical JSON plus SHA-256 as proposed, or should normalized row/header path tables be introduced immediately?
3. Is `aggregation_role` plus optional group code sufficient for V1 duplicate/subtotal controls, or is a separate explicit reconciliation-rule child table required?
4. Should provenance remain one-to-one for V1, with multi-input support deferred until a real fact requires it?
5. Should `column_slot_id` be nullable and exceptional, as proposed, or must all mappings use path-only keys?

No decision is assumed. The T07 proof in DB-ING-013 is a test case for this design, not an approved mapping.

## 10. Acceptance and non-goals

This proposal is acceptable as a basis for owner review only when it preserves:
- strict separation of layout and semantic mapping;
- complete ordered row/header path matching;
- exact TemplateVersion and interpretation-version lineage;
- approved Metric/Dimension identities and scoped approval;
- explicit per-coordinate temporal periods;
- source unit/currency/scale and scenario semantics;
- subtotal/duplicate controls;
- immutable versioning and fail-closed atomic ingestion;
- compatibility with historical NULL interpretation-standard references.

It does not approve the Parsian Candidate, assign any production Metric/Dimension IDs, define all BANK Metrics, authorize a migration, or close Task 033. Task 033 remains PARTIAL pending owner-approved semantic mapping and independent later-period Workbook acceptance.

## 11. Reconciliation corrections after cross-document review — 2026-12-09

This section is normative for this proposal and supersedes conflicting statements in §§3–9 above. The earlier draft exposed useful concepts but did not fully reconcile DB-DES-014 and DB-DES-009. Do not implement the earlier conflicting formulations.

### 11.1 Semantic match identity versus physical evidence

The earlier draft placed source coordinates in the canonical JSON path snapshot while also stating that coordinates were not semantic identity. That is ambiguous and can make the same meaning at a different physical location produce a different rule key.

The contract is corrected as follows:

- **Semantic match key:** exact TemplateVersion + layout node + complete resolved ordered HeaderPath identity + complete resolved ordered RowAxisPath identity + only approved semantic qualifiers. A ColumnSlot identity may be added only where DB-DES-014 explicitly permits and the approved template demonstrates that physical position is semantically distinguishing.
- **Path content:** ordered level identities and approved normalized tokens/aliases; no raw cell coordinate participates in the semantic hash.
- **Physical evidence/provenance:** source coordinates, header anchor coordinates, merged-range geometry, observation IDs, literal source text and source worksheet are retained as evidence references separate from the match key. They explain how the paths were resolved; they do not define semantic identity.
- A canonical serialization/hash may be used as a deterministic index over the resolved path identities, but it is derived from those identities and qualifiers. It is not a substitute for the versioned path records or their relational integrity.

This is consistent with DB-DES-014: the Header is a versioned ordered definition, merged-cell propagation is bounded by exact merged geometry, and row-axis hierarchy is resolved separately. Arbitrary blank fill, fuzzy aliases, or coordinate-only matching remain prohibited.

### 11.2 HeaderPath and RowAxisPath are first-class versioned structures

The earlier proposal's JSON-only path storage is not sufficient as the physical model. DB-DES-014 requires level boundaries, ancestry, approved normalization/aliases, and a complete row-axis path. The current ORM has `TemplateHeaderBinding`, `TemplateHeaderCell`, and `TemplateColumnSlot`, but it does not yet persist the complete resolved hierarchical HeaderPath and RowAxisPath contract.

The physical design must therefore include version-scoped relational path structures (or an equivalent normalized structure with enforceable composite FKs), at minimum:

- Header definition bound to one exact TemplateVersion/layout node and OWN/INHERIT rule;
- ordered Header levels with their approved roles and source evidence references;
- resolved HeaderPath per DATA ColumnSlot, preserving level order and parent ancestry;
- RowAxis definition per applicable layout node;
- ordered RowAxisPath levels and approved row-label identities/aliases;
- exact TemplateVersion and node ownership enforced by composite FKs, not application-only checks;
- merged-range anchor/coverage evidence retained separately from normalized path identity.

The exact table names may be finalized during ORM design, but the logical entities and ownership constraints are required. The earlier statement that canonical JSON alone is the V1 path representation is withdrawn. Canonical JSON may remain as a reproducible hash payload/cache, not the authoritative path model.

### 11.3 Rule-to-template ownership and composite integrity

A semantic rule's `layout_node_id` must be proven to belong to the same `template_version_id` as its InterpretationStandardVersion. A simple FK to `template_layout_node.node_id` is insufficient as a cross-version integrity contract.

Likewise:
- a HeaderPath must belong to the exact node/TemplateVersion and resolved ColumnSlot;
- a RowAxisPath must belong to the exact node/TemplateVersion;
- an optional ColumnSlot must belong to that same node and be an approved DATA slot;
- an inherited HeaderPath must resolve through the approved OWN/INHERIT chain without creating duplicate child ownership;
- a Rule must be scoped to the exact interpretation version containing those paths.

Use composite UNIQUE keys and composite FKs where supported by the existing SQLite/SQLAlchemy pattern; where SQLite cannot enforce the full cross-table condition directly, use a narrowly defined trigger plus service validation and adversarial tests. Python-only validation is not sufficient for version ownership.

### 11.4 ReportVersion interpretation bundle and provenance cardinality

DB-DES-009 §22.3 requires a ReportVersion's TemplateVersion and InterpretationStandardVersion to be linked by a composite FK so the selected interpretation bundle is for that exact TemplateVersion. New Excel ReportVersions must have both references; historical legacy rows may remain NULL under an explicit compatibility boundary. The earlier proposal's loose independent FKs are insufficient.

DB-DES-009 §7 and §22.5 define provenance as one row per independent source input, with one-to-many support from a Fact. The current ORM's UNIQUE `fact_id` is a **current implementation gap**, not the target design. The earlier V1 suggestion to preserve one-to-one provenance is withdrawn. Future migration design must remove/replace that uniqueness and implement the approved structural identity + input-role uniqueness contract, while addressing SQLite NULL semantics for optional ColumnSlot. This does not claim that the current Parsian workbook proves a multi-input Fact: direct mapping is the currently evidenced path; multi-input remains an architectural capability that needs a concrete fixture before it is used.

A source cell coordinate is not made a permanent provenance key merely to work around nullable composite uniqueness. If two independent observations can share node/slot/rule/input-role, the model must define a stable source-observation/input identity or a distinct approved role.

### 11.5 Scenario, units, scale and canonical normalization

The earlier proposal's standalone `scenario` output field must not bypass DB-DES-009's rule that scenario and other value-defining distinctions participate in the approved DimensionSet and Fact identity. The Rule resolves the approved scenario Dimension member (when applicable); the resulting fact candidate carries the exact approved Dimension selection.

The Rule/standard must also declare both source and canonical measurement semantics, consistent with DB-DES-009:
- source unit, currency, basis and scale;
- canonical unit, currency and basis;
- exact approved transformation/normalization policy and its approval reference;
- value type and Metric flow/stock compatibility;
- explicit value-state policy.

The project-wide owner decision remains authoritative: monetary report values are standardized to million Rial, including FX-equivalent monetary report amounts; EPS remains a non-monetary per-share measure and must not be scaled as a monetary amount. Do not introduce a second generic monetary scale or infer an FX currency code that the report does not state.

### 11.6 Temporal mapping versus actual PeriodAssignment

The Rule declares expected temporal kind and, for DURATION, the approved duration-basis class. It does not invent the actual Jalali start/end dates. Those remain explicit per-coordinate PeriodAssignment values and must be carried through Candidate/Admission/Writer. The Rule must not encode one fixed report-wide period, and the period assignment's origin/evidence must remain auditable through the ingestion plan.

For BANK PERIODIC_FINANCIAL, the already implemented YTD-only rule remains authoritative. A mapping rule that declares STANDALONE for a DURATION fact in that report family is invalid and must be rejected before Writer.

### 11.7 Aggregation semantics are not enforcement by a label alone

The earlier wording implied that `aggregation_role` alone prevents adding subtotals to components. It does not. The role is descriptive metadata; it cannot by itself enforce downstream query behavior or establish accounting relationships.

For V1:
- preserve the source-reported row role (component/subtotal/total/memo) as an explicit approved semantic attribute;
- separately validate canonical Fact identity conflicts and exact duplicate source mappings during whole-report admission;
- do not calculate or persist derived totals or quarter differences;
- do not sum component and subtotal facts together in any downstream aggregation unless a separately approved aggregation/reconciliation contract explicitly defines the operation;
- before enabling analytics aggregation, define an explicit versioned non-additivity/reconciliation relation (or equivalent consumer-enforced contract) and test subtotal/component adversarial cases.

This is especially important for DB-ING-013 T07: C272 and C274 are reported subtotal/total rows and must not be treated as additional components. The evidence does not establish a grand total across C274 and C275.

### 11.8 Corrected implementation gate

The implementation gate is now:

1. Reconcile the logical path entities and exact TemplateVersion/node/slot ownership with DB-DES-008 and DB-DES-014.
2. Reconcile InterpretationStandardVersion, ReportVersion composite binding, DimensionSet and one-to-many provenance with DB-DES-009.
3. Define the source/canonical unit and basis contract and its approval references.
4. Define the explicit PeriodAssignment evidence/origin path.
5. Define subtotal/non-additivity semantics separately from mere role labels.
6. Only then freeze ORM models and migration DDL.

Until these points are reconciled and owner-approved, no ORM, migration, operational DRAFT, seed, approval or ingestion change is authorized.

### 11.9 Additional current-ORM integrity gaps identified

The following are observed implementation facts and must be represented in the eventual ORM/migration checklist:

- `TemplateLayoutNode` stores `template_version_id`, but its current declared composite identity is `(node_id, worksheet_id)`; add a unique key that permits downstream composite FKs to prove `(node_id, template_version_id)`.
- `TemplateColumnSlot` currently has only a simple FK to `node_id`; its composite ownership under the exact node and TemplateVersion must be enforceable before a SemanticMappingRule may reference it.
- `TemplateColumnSlot.header_path_key` is nullable free text, not an FK to a versioned HeaderPath. It cannot currently prove the complete ordered HeaderPath required by DB-DES-014.
- `TemplateHeaderBinding` and `TemplateHeaderCell` persist OWN/INHERIT and ordered source cells, but no normalized hierarchical Header levels, resolved per-slot HeaderPath, approved aliases/normalization profile, or explicit merged-range-to-level path relationship.
- The reviewed ORM has no RowAxis definition/path tables. Row-axis hierarchy is not currently persistable as a versioned relational identity.
- `CanonicalDimensionMember` stores dimension and value identities as strings plus approval references and a unique member per dimension; the reviewed model does not FK the value identity to a controlled DimensionValue catalog row. The target design must ensure every value belongs to the exact Dimension and that both are approved in the interpretation scope.
- `CanonicalDimensionSet.canonical_key` is unique, but the DB-DES-009 requirement to verify that its member rows exactly reproduce that key must be implemented and tested; uniqueness of the text key alone is insufficient.
- `CanonicalReportVersion` has a nullable `template_version_id` but no interpretation-standard FK or composite bundle constraint. The new-Excel mandatory binding and legacy NULL boundary must be explicit.
- `CanonicalFactProvenance` currently requires a source coordinate and has UNIQUE `fact_id`; both differ from the DB-DES-009 target of structural semantic provenance with one row per independent input and optional diagnostic locator. The migration must not silently preserve the current one-to-one/mandatory-coordinate shape as the new contract.

### 11.10 Scenario identity requires explicit reconciliation

The previous §11.5 wording that scenario must always be a DimensionSet member is too categorical. DB-DES-009 includes a `scenario_code` field in its proposed Fact fields, while a later rule states that scenario and other value-defining distinctions must participate in the DimensionSet. The current implementation has `CanonicalReportVersion.scenario_approval_ref` and `CanonicalFinancialFact.scenario` as separate fields, while Fact uniqueness excludes scenario.

Therefore the final contract must explicitly decide one canonical identity model before ORM work:
- scenario is part of the approved DimensionSet and the separate Fact scenario field is removed/derived; or
- scenario remains an explicit Fact/ReportVersion attribute and is included in the Fact uniqueness key and all relevant scope constraints.

A hybrid in which scenario changes the value but is excluded from canonical Fact identity is invalid. This remains an owner/design decision; no option is assumed by DB-DES-017.



## 12. Relational HeaderPath and RowAxisPath persistence contract — implementation-ready design draft

This section converts §§11.2–11.3 into a concrete relational decomposition for review. It is a design draft, not ORM or migration authorization. It deliberately preserves the existing physical Template catalog and does not place Metric/Dimension meaning in ColumnSlot.

### 12.1 Ownership and version identity prerequisites

Before adding path entities, the Template catalog needs composite identity targets that can be referenced by downstream FKs:

- Add a candidate UNIQUE key on (node_id, template_version_id) to template_layout_node. The existing worksheet FK already proves that the worksheet belongs to the same version, but downstream entities need the direct node/version pair.
- Add a candidate UNIQUE key on (column_slot_id, node_id) to template_column_slot; the node/version pair then proves the slot's version transitively. A direct slot/version key may be added if it materially simplifies SQLite composite FK declarations.
- Add equivalent scoped unique keys for each new path identity, always including template_version_id and owner node_id.
- Every child-level table must carry the parent scope columns needed for a composite FK. A single integer FK to a globally unique surrogate ID is not enough to prove same-version ownership.

These are additive constraints; no existing identifier is reinterpreted.

### 12.2 Header definition and levels

Proposed logical entities:

1. **HeaderDefinition** — one OWN definition per owning node and TemplateVersion; references the existing template_header_binding and records its controlled definition revision / normalization-profile identity. An INHERIT node does not create a duplicate definition.
2. **HeaderLevel** — ordered level rows under one HeaderDefinition, with a controlled level role, required/optional status, and reference to the corresponding HEADER range / level boundary. Unique order is enforced within the definition.
3. **HeaderLabelIdentity** — version-scoped normalized label identity, retaining its canonical token and normalization-profile reference. It is not a free-text fuzzy alias table.
4. **HeaderLabelAlias** — explicit approved alias-to-label relation, unique within the applicable profile/scope; no automatic synonym expansion.
5. **HeaderPath** — a reusable ordered semantic path under one HeaderDefinition. It is not identified by a physical column coordinate. Its unique key is the definition plus a deterministic path fingerprint derived from ordered HeaderLevel + HeaderLabelIdentity members.
6. **HeaderPathLevel** — one row per ordinal in a HeaderPath, FK-linked to the exact HeaderLevel and HeaderLabelIdentity. Enforce unique ordinal and one member for each level in a path.
7. **HeaderPathSlotBinding** — maps a physical DATA ColumnSlot to a HeaderPath for an OWN definition. Multiple slots may reference the same path; this is important because repeated identical headers are not automatically distinct semantics. If two such slots must be distinguished, the approved semantic rule must explicitly use the slot as a qualifier.

Header level observations remain separate from path identity. The existing template_header_cell records may be linked to HeaderLevel through a dedicated observation relation; merged-range anchor and coverage geometry must likewise be retained as structural evidence, not inserted into the HeaderPath fingerprint. A level may reference multiple observed cells where the approved range/merge geometry requires it.

### 12.3 Header inheritance resolution

Keep the existing OWN/INHERIT binding as the authority. For an INHERIT child, resolve the parent's HeaderDefinition and HeaderPath/ColumnSlot bindings by reference; do not copy path levels or create a second semantic HeaderPath owned by the child.

A separate **ResolvedHeaderSlot** relation (or equivalent deterministic view) may record the consumer node, exact TemplateVersion, inherited source node, source ColumnSlot, and HeaderPath. Composite FKs prove that both nodes and the slot belong to the same TemplateVersion. A narrow trigger/service invariant must prove that the source node is the approved source_node_id reached through the existing INHERIT chain and that the slot role is DATA. This relation is a resolution binding, not a new Header definition.

### 12.4 RowAxis definition, labels, and paths

Proposed logical entities:

1. **RowAxisDefinition** — one versioned definition per applicable layout node and TemplateVersion, with explicit row-label range ownership and normalization-profile identity.
2. **RowAxisLevel** — ordered hierarchy levels, including controlled roles such as section, category, subcategory, and leaf where supported by evidence. The role vocabulary must be finite and versioned.
3. **RowLabelIdentity** — normalized, scope-bound label identity; raw workbook text and source coordinates remain evidence, not canonical identity.
4. **RowLabelAlias** — explicit approved alias relation with exact scope and normalization profile.
5. **RowAxisPath** — reusable complete ordered path under one RowAxisDefinition, with a deterministic fingerprint derived from its ordered label identities and level identities.
6. **RowAxisPathLevel** — ordered path members, each FK-linked to the exact RowAxisLevel and RowLabelIdentity. Parent ancestry is represented by ordinal/level membership, not by flattening labels into one string.
7. **RowAxisObservationBinding** — binds an observed source row / row-label evidence record to a resolved RowAxisPath for the exact node/version. It stores physical row coordinates and observation references separately from the path fingerprint. Repeated identical paths at different rows may share one RowAxisPath while retaining separate observation bindings.

No row label is automatically a FinancialMetric. The RowAxisPath is only one input to SemanticMappingRule resolution.

### 12.5 Semantic rule key and relational links

The SemanticMappingRule should reference, rather than duplicate, the normalized path structures:

- interpretation_standard_version_id;
- template_version_id (same exact version as the standard);
- layout_node_id (same version);
- header_path_id (resolved for that node/version, including valid inheritance);
- row_axis_path_id (same node/version);
- an explicit controlled qualifier fingerprint where the approved contract requires additional context;
- the canonical Metric, DimensionSet / Dimension members, temporal expectation, source and canonical measurement contracts, value-state policy, and source aggregation role.

The unique semantic key is the complete scoped tuple plus the canonical qualifier fingerprint—not a raw coordinate and not a concatenated display label. The hash is an index/verification aid; relational path rows remain authoritative. A rule cannot reference a HeaderPath or RowAxisPath from another TemplateVersion, another node, or another InterpretationStandardVersion.

### 12.6 Composite-FK matrix and SQLite enforcement

The ORM/migration design must explicitly provide these ownership checks:

| Child relation | Required parent identity | Required invariant |
|---|---|---|
| HeaderDefinition | node + TemplateVersion | node belongs to exact version; node binding is OWN |
| HeaderLevel | HeaderDefinition + version | level belongs to exact definition; ordinal unique |
| HeaderPath | HeaderDefinition + version | path belongs to exact definition; fingerprint unique within definition |
| HeaderPathLevel | HeaderPath + HeaderLevel + version | level is part of the same definition; one ordered member per level |
| HeaderPathSlotBinding | ColumnSlot + HeaderPath + node/version | slot is DATA and belongs to the definition's owner node/version |
| ResolvedHeaderSlot | consumer node + source node + slot + path + version | source node is the approved INHERIT target; no child duplicate ownership |
| RowAxisDefinition | node + TemplateVersion | exact node/version ownership |
| RowAxisPathLevel | RowAxisPath + RowAxisLevel + version | level belongs to the same definition; ordinal unique |
| RowAxisObservationBinding | row observation + RowAxisPath + node/version | physical observation is inside the owning node's approved row-label range |
| SemanticMappingRule | standard + node + HeaderPath + RowAxisPath + version | every referenced object belongs to the same exact version/scope |

Use composite UNIQUE/FK constraints where SQLite permits. For cross-row invariants SQLite cannot express declaratively (notably OWN/INHERIT chain validation and DATA-role checks), use narrowly scoped triggers plus repository validation and adversarial database tests. Do not rely on ORM relationships or Python-only checks for ownership integrity. Migration design must also verify SQLite foreign_key_check and trigger behavior on the supported SQLite version.

### 12.7 Evidence versus identity

The following remain physical evidence and must not enter semantic path fingerprints: source coordinates, row/column indices, literal cell text as observed, merged-range anchor/coverage coordinates, worksheet observation IDs, and workbook artifact hash. They are attached through evidence/observation relations and ultimately provenance.

The following define path identity: exact TemplateVersion-scoped definition, ordered level identities, approved normalized label identities, and explicit versioned qualifiers. A changed physical location with the same approved meaning can therefore resolve to the same path identity, while a changed level or normalized meaning creates a different path identity/version.

### 12.8 Explicit non-decisions and next design gate

This decomposition does not settle the separate Scenario identity choice in §11.10, does not approve any Header/RowAxis labels for the Parsian workbook, and does not define a production normalization profile or alias vocabulary. Those remain separate review gates. It also does not authorize implementation of Dimension catalogs, provenance migration, ORM changes, migrations, seed data, approvals, or ingestion.

Before ORM design begins, the next review must reconcile this path model with DB-DES-008's Header OWN/INHERIT and ColumnSlot ownership details, then produce one small adversarial relational example proving: (a) same path reused by multiple physical slots, (b) a different parent level produces a different path, (c) an inherited child references rather than duplicates the parent path, and (d) cross-TemplateVersion references are rejected by the database.


### 12.9 Reconciliation with DB-DES-008: direct-parent inheritance and no raw-cell archive

A focused cross-check against DB-DES-008 exposed two constraints that narrow §12:

1. **Inheritance is direct-parent only in V1.** An INHERIT binding must reference the node's direct parent, not an arbitrary ancestor or unrelated node. The ResolvedHeaderSlot relation therefore validates exactly one direct-parent hop and rejects chains that skip a parent. The child references the parent's slots/path definitions and must not copy them.
2. **Do not persist raw workbook cell text as a general evidence archive.** DB-DES-008 prohibits storing the workbook grid, raw cell values, or duplicated header text. For the approved Template contract, persist only the controlled Header/Row label identities and their explicitly approved normalized tokens/aliases, plus the minimum structural locator/evidence references needed to validate the template. Raw observed cell text is transient input to deterministic resolution and is not retained as a separate raw-cell record. Existing TemplateHeaderCell.expected_text is an observed current implementation field and must be reconciled in future ORM design with this no-raw-archive boundary; §12 does not authorize expanding or duplicating it.
3. **Path-level evidence must be structural, not a second copy of source data.** Coordinates, range IDs, merged-range geometry, observation identifiers, and artifact hash may be retained as structural references. Literal workbook values are not. Where exact sample label text is required for template matching, it belongs only in the controlled approved label definition, not in a parallel raw observation table.

These constraints supersede any broader reading of §12.2, §12.4, or §12.7 that could imply arbitrary literal cell text persistence. The rest of the relational ownership and path-identity model remains unchanged.


### 12.10 Consumer-scoped Header resolution for direct-parent INHERIT

Section 12.5 must not be read as requiring the HeaderPath owner node to equal the SemanticMappingRule consumer node. That equality is valid for OWN, but false for a child whose Header binding is INHERIT. DB-DES-008 requires the child to reference the direct parent's Header definition and slots without copying them; DB-DES-014 still requires the semantic rule to be scoped to the actual table/subtable whose row-axis and extracted values are being interpreted.

The relational contract is therefore refined:

1. **OWN resolution:** the consumer node owns its HeaderDefinition, HeaderPath, ColumnSlot, and HeaderPathSlotBinding. Its resolved-header reference points to that same-node binding.
2. **INHERIT resolution:** the consumer child has one `ResolvedHeaderSlot` row for each inherited DATA slot. The row records the consumer node/version, the direct source parent node, the parent's ColumnSlot, and the parent's HeaderPath. It references those parent-owned records; it does not create child copies.
3. **SemanticMappingRule ownership:** a rule is scoped to the consumer `layout_node_id` and references the consumer's resolved-header binding (or an equivalent versioned resolved-slot identity), not a HeaderPath falsely asserted to be owned by the consumer node. Its RowAxisPath is owned by the consumer node. This allows the same parent HeaderPath to participate in distinct child rules with different row-axis meaning.
4. **Direct-parent enforcement:** the source node must equal the consumer node's `parent_node_id`; both nodes and all referenced slots/paths must belong to the same exact TemplateVersion and worksheet. A grandparent, sibling, unrelated node, or cross-version source is rejected.
5. **OWN/INHERIT mode enforcement:** OWN consumers may resolve only their own slots and paths; INHERIT consumers may resolve only the direct parent's slots and paths. A consumer cannot mix local and inherited slots in V1.
6. **No duplicate physical identity:** the resolved binding is a relationship/lookup identity, not a copied ColumnSlot. It must be unique by consumer node + source slot (and exact TemplateVersion), and it must not create a second extraction owner or alter extraction-span ownership.
7. **Rule uniqueness:** the semantic rule's complete key uses the consumer node, resolved Header binding identity, consumer RowAxisPath, InterpretationStandardVersion, and approved qualifiers. The parent HeaderPath identity is included through the resolved binding. Raw coordinates and observed text remain excluded from semantic fingerprints.

### 12.11 Adversarial relational acceptance examples

The future ORM/migration test suite must demonstrate these cases at the database boundary, not only through Python resolver tests:

- **Shared path, different physical slots:** two DATA slots under one OWN definition may bind to the same HeaderPath. They remain the same header meaning; a rule cannot distinguish them by position unless an explicitly approved positional qualifier is part of the rule key.
- **Different parent, different path:** two HeaderPaths with the same leaf label but different ordered parent levels have different path fingerprints and cannot collide.
- **Direct-parent inheritance:** a SUBTABLE consumer resolves the parent's slot/path through ResolvedHeaderSlot; no child-owned duplicate HeaderPath or ColumnSlot is inserted.
- **Wrong ancestor:** a child attempting to resolve from its grandparent rather than its direct parent is rejected.
- **Cross-version reference:** a consumer in TemplateVersion V2 cannot reference a slot, path, definition, or source node from V1, even if their surrogate IDs are otherwise valid.
- **Wrong binding mode:** an OWN node cannot consume a parent's path; an INHERIT node cannot insert local override slots in V1.
- **Wrong node role:** a LABEL/CONTEXT/UNCLASSIFIED slot cannot be resolved as a DATA Header slot for a SemanticMappingRule.
- **Duplicate consumer binding:** the same consumer node/source slot cannot have two competing resolved Header bindings.
- **No raw archive:** persistence contains only controlled label identities/tokens and structural references; it does not retain arbitrary workbook cell text, full grid values, or copied Header text as a parallel evidence archive.

These examples refine the composite-FK matrix in §12.6. Where SQLite cannot express the direct-parent or binding-mode invariant with declarative constraints alone, use a narrowly scoped trigger plus repository validation and adversarial database tests. No trigger, ORM, migration, test, seed, approval, or ingestion change is authorized by this design section.

### 12.12 Corrected Rule foreign-key target

For clarity, the earlier §12.5 phrase "Rule references HeaderPath" is shorthand only and must not be implemented as a direct same-node FK for INHERIT consumers. The preferred relational target is the consumer-scoped `ResolvedHeaderSlot` identity. The rule retains its consumer `layout_node_id`; its resolved Header binding must prove the same consumer node and TemplateVersion, while the binding separately proves the direct-parent source slot/path and same-version ownership. For OWN nodes, the resolved binding may be a direct binding to the node's own slot/path or a uniform ResolvedHeaderSlot row. The final ORM may choose either representation, but the database must preserve the invariants above.

This correction supersedes any literal interpretation of §12.5 or §12.6 that would require an inherited HeaderPath itself to be owned by the child node.

### 12.13 RowAxis observation identity and row-grain cardinality

The reusable `RowAxisPath` and the physical row that resolves to it are different identities. The relational design must make that separation enforceable:

1. **Path reuse:** `RowAxisPath` is unique by its exact RowAxisDefinition plus ordered level/label identities and path fingerprint. It contains no source row number, cell coordinate, workbook hash, or observation ID. Multiple physical rows may resolve to the same path.
2. **One row binding per consumer row in V1:** `RowAxisObservationBinding` identifies the consumer layout node, exact TemplateVersion, physical source row index, and the resolved RowAxisPath. Its candidate uniqueness is `(consumer_node_id, source_row_index)` within that TemplateVersion. This is a row-grain rule, not a semantic path key.
3. **No implicit many-to-many row meaning:** V1 assumes one resolved row-axis path per extracted source row within one consumer node. If a workbook proves that one physical row carries multiple independent row axes or different paths for separate column groups, do not weaken the uniqueness constraint or select one arbitrarily. Record the exact evidence and require a separately approved axis/column-group contract.
4. **Consumer ownership:** the RowAxisDefinition and RowAxisPath belong to the node whose BODY owns the extracted values. A child subtable does not inherit the parent's RowAxisPath by copying or by silently extending its parent path. Parent section context may participate only when the approved row-axis definition explicitly models it as a controlled level and the structural resolver can prove its source relationship. No parent label is forward-filled merely because it is visually above the child.
5. **Physical locator versus extraction ownership:** the observation binding's row index is a locator only. It does not create an extraction span, transfer BODY ownership, or authorize a value outside the consumer node's approved extraction spans. Every extracted cell remains owned by exactly one node under DB-DES-008.
6. **Label evidence boundary:** the persisted binding references controlled RowLabelIdentity/RowAxisPath members and the minimum approved structural evidence references. Arbitrary raw row-label text and a duplicate raw workbook archive are not persisted. Raw observations may be used transiently by the deterministic resolver.
7. **Incomplete or ambiguous row labels:** missing required levels, conflicting labels on the same row, an unapproved label/alias, a row whose structural parent cannot be resolved under an approved rule, or multiple candidate paths must reject the affected report. No nearest-row, previous-row, or visual-proximity fallback is permitted unless an explicit approved structural rule (such as a verified merged range) establishes that relationship.

The candidate composite identity for the observation relation is `(row_axis_observation_binding_id, consumer_node_id, template_version_id)`; candidate alternate uniqueness is `(consumer_node_id, source_row_index, template_version_id)`. The FK to RowAxisPath must prove the same consumer node and TemplateVersion. The exact surrogate-key layout can vary, but these ownership and cardinality invariants cannot.

### 12.14 Required RowAxis adversarial database acceptance cases

The future ORM/migration suite must test the following at the database boundary:

- **Repeated meaning:** two different source rows in the same consumer node resolve to one shared RowAxisPath but retain two distinct observation bindings.
- **Different meaning:** paths with the same leaf label but different ordered parent/category levels have different fingerprints and cannot collide.
- **Duplicate binding:** a second path binding for the same consumer node and source row is rejected in V1.
- **Cross-node/version binding:** an observation in one node or TemplateVersion cannot reference another node/version's RowAxisDefinition or RowAxisPath.
- **Outside BODY:** a row observation outside the consumer node's approved BODY/row-label range is rejected.
- **Extraction separation:** a row observation cannot create or broaden an ExtractionSpan, and an extracted cell remains assigned to exactly one node.
- **Unapproved label:** a RowLabelIdentity or alias not included in the approved interpretation standard cannot be used by a production mapping.
- **No implicit carry-forward:** a blank row label does not inherit the previous row's path unless an explicit, approved structural rule proves the parent/merged relationship.
- **Multiple row axes:** a physical row requiring more than one independent row-axis interpretation is rejected under V1 rather than silently represented by duplicate bindings.

These are acceptance requirements for a future schema and resolver, not claims that the current ORM already enforces them. No ORM, trigger, migration, seed, test, approval, or ingestion change is authorized by this section.


### 11.11 Scenario identity reconciliation recommendation — report-version grain

The current source implementation and the original DB-DES-009 proposal must be reconciled at the correct grain:

- `ReportWriteMetadata` carries exactly one `scenario` and one `scenario_approval_ref` for the entire write.
- `CanonicalReportVersion` stores the scenario approval reference.
- Every `CanonicalFinancialFact` written by that call receives the same `metadata.scenario`.
- The current Fact UNIQUE key is `(report_version_id, period_id, metric_id, dimension_set_id)`; it excludes the separate Fact.scenario column.
- The current report-version identity/replay comparison includes `scenario_approval_ref`, so a different approved scenario is already a different immutable ReportVersion payload/identity, not a second scenario within the same ReportVersion.

**Recommended V1 model, pending owner approval:** Scenario is a ReportVersion-level, value-defining attribute. Keep one controlled scenario identity and its approval on ReportVersion; remove the redundant `CanonicalFinancialFact.scenario` column in the eventual authorized migration. The Fact's scenario is then functionally determined by its ReportVersion, and scenario differences cannot collide within the Fact UNIQUE key because different scenarios require different ReportVersions. This matches the actual writer contract, which accepts only one scenario per report version.

Under this recommendation, Scenario is not duplicated as a DimensionSet member in V1. DB-DES-009 §6.1 and §6.4 statements that require a Scenario dimension are superseded for the single-scenario-per-ReportVersion V1 case. If a future source/report must contain multiple scenarios inside one ReportVersion, that is a different grain: Scenario must then become a mandatory approved DimensionSet member for those facts, the report-level single-scenario assumption must be removed, and the two models must not be mixed.

**Required safeguards if approved:**
1. ReportVersion scenario approval must resolve to exactly one controlled scenario code and be immutable after facts exist.
2. All facts under one ReportVersion inherit that scenario; no independent Fact scenario input is accepted.
3. A ReportVersion cannot be replayed with a different scenario approval.
4. Query APIs expose scenario through ReportVersion (or a validated join), not a duplicated Fact column.
5. Migration must check for any historical ReportVersion whose facts contain more than one scenario or disagree with its scenario approval before dropping/deriving the Fact field. No data rewrite is authorized by this design note.

This is a recommendation, not owner approval. Until explicitly approved, the current schema and writer remain unchanged.

### 11.12 Dimension catalog ownership and canonical-set integrity

DB-DES-009 §5 requires controlled `financial_dimensions` and `financial_dimension_values` catalogs. The reviewed current ORM does not implement those catalog tables: `CanonicalDimensionMember` stores free-standing string IDs and approval refs. The approval references alone do not provide a relational FK proving that a value belongs to the stated dimension.

**Required target relational model:**
- `CanonicalDimension`: stable dimension code, controlled name, scope (industry/report family or global), lifecycle state, and the approval identity for the dimension definition.
- `CanonicalDimensionValue`: stable value code, owning `dimension_id`, controlled label/token, lifecycle state, and approval identity for that exact value.
- A UNIQUE target on `(dimension_id, dimension_value_id)` (or dimension_id + value_code if using surrogate value PK).
- `CanonicalDimensionMember` carries the same `dimension_id` and `dimension_value_id` pair and references that exact composite UNIQUE target by a composite FK. A value from Dimension A can therefore never be attached to Dimension B even if both identifiers independently exist.
- Keep UNIQUE `(dimension_set_id, dimension_id)` so one set has at most one value per dimension.
- CanonicalDimensionSet key is generated only from approved stable codes, sorted deterministically. Persist the canonical representation (or a separately verifiable canonical payload alongside its digest); a hash alone must not be treated as proof of the member rows. On every reuse, recompute the canonical representation from persisted members and compare it to the stored representation/digest.
- The empty set is a shared, explicit canonical set; it is not a NULL dimension_set_id.
- Approval scope must prove that the Dimension and its Value are active and applicable to the exact InterpretationStandardVersion/industry scope. Do not create catalog entries from arbitrary source labels during ingestion.

**Current implementation facts:** `CanonicalDimensionMember` has simple string columns and approval FKs only; `CanonicalDimensionSet.canonical_key` is a unique string currently populated by SHA-256 of JSON `fact.dimensions`; `_get_or_create_dimensions` verifies existing members against the candidate tuple on reuse, but the database itself cannot prove Dimension/Value ownership or that a stored key exactly represents its member rows. These are schema-level gaps, not evidence of corrupt current data.

**Migration acceptance requirements:** test cross-dimension value attachment rejection at the database boundary; duplicate dimension membership rejection; canonical key/member mismatch rejection; deterministic ordering independent of input order; shared empty-set reuse; inactive/out-of-scope approval rejection; and full rollback if any member is invalid. No ORM, migration, seed, catalog population, or operational DB change is authorized by this design section.

### 11.13 Owner decision gate

Before freezing the ORM contract, obtain explicit owner approval for the recommended single-scenario-per-ReportVersion model or an alternative. Separately approve the target controlled Dimension/DimensionValue catalog and composite membership FK. Do not combine these approvals: Scenario grain and Dimension catalog integrity are distinct decisions. No implementation or migration is authorized until both decisions are recorded.


## 13. SemanticMappingRule relational contract — 2026-12-09

This section defines the mapping rule as the controlled bridge between the resolved physical paths in §12 and canonical fact semantics. It remains a design proposal; no ORM, migration, runtime mapping, approval, or ingestion change is authorized.

### 13.1 Rule grain and identity

One rule represents one approved semantic interpretation for a complete source context:

- one exact InterpretationStandardVersion;
- one exact TemplateVersion bound to that standard;
- one consumer layout node;
- one consumer-scoped ResolvedHeaderSlot (OWN or direct-parent INHERIT);
- one RowAxisPath owned by the consumer node;
- zero or more explicitly approved semantic qualifiers;
- one canonical output contract.

The rule is not keyed by source coordinate, worksheet row, literal header/row-label text, or workbook hash. Those are evidence/provenance. The semantic key is the complete relational context plus the controlled qualifier identity.

Candidate uniqueness:
`(interpretation_standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint)`.

The database must also enforce that the standard's TemplateVersion equals the ResolvedHeaderSlot and RowAxisPath TemplateVersion, and that both belong to the same consumer node/version scope. If a rule intentionally applies to a controlled group of row paths or slots, represent that group as its own versioned relational entity; do not use NULL or wildcard values to mean “all”.

### 13.2 Output contract

A rule's output must resolve to exactly one of each applicable controlled semantic object:

| Output | Required target | Invariant |
|---|---|---|
| Metric | approved FinancialMetric identity | Must be active and applicable to the standard's industry/report family |
| Dimension selection | zero or more approved Dimension/DimensionValue pairs | At most one value per Dimension; every value belongs to that Dimension and is approved in scope |
| Temporal kind | INSTANT or DURATION | Must agree with the actual PeriodAssignment kind |
| Duration basis | YTD or STANDALONE for DURATION; absent for INSTANT | Must agree with the approved report-family rule; BANK PERIODIC_FINANCIAL permits YTD only |
| Source measurement | source unit, currency, basis and scale | Must be evidenced or explicitly owner-approved; no currency inference |
| Canonical measurement | canonical unit, currency and basis | Must follow the exact approved conversion/normalization policy |
| Value policy | value type and allowed source value states | Must agree with Metric and approved extraction semantics |
| Source row role | controlled component/subtotal/total/memo role | Descriptive only; cannot alone authorize aggregation |
| Scenario | conditional; see §13.5 | Must use exactly one approved grain model |

The mapping rule may reference an immutable Measurement/NormalizationPolicy record rather than duplicating its fields. In either representation, both source and canonical sides and the exact approval reference must be recoverable. A generic free-text unit/scale field is not an approved semantic identity.

### 13.3 Relational decomposition

Prefer a rule header plus normalized child relations over one large JSON document:

- `SemanticMappingRule`: rule identity, exact standard/template/node/resolved-header/row-axis scope, qualifier fingerprint, active lifecycle state, rule approval reference.
- `SemanticMappingMetricOutput`: one-to-one rule-to-Metric output (or a NOT NULL metric FK on the rule where the chosen composite-FK design remains enforceable).
- `SemanticMappingDimensionOutput`: zero-to-many approved Dimension/DimensionValue pairs; unique per rule + Dimension.
- `SemanticMappingTemporalOutput`: temporal kind and applicable duration-basis policy.
- `SemanticMappingMeasurementOutput`: exact source/canonical unit, currency, basis, scale and conversion-policy reference.
- `SemanticMappingValuePolicy`: allowed source value-state / zero handling policy.
- `SemanticMappingApproval` or equivalent immutable approval binding: proves the rule and every output are approved in the exact standard scope.

The final ORM may consolidate one-to-one output tables if that makes SQLite composite FKs simpler, but it must not collapse the multi-valued Dimension output or versioned path structures into an opaque JSON-only authority.

### 13.4 Database and resolver invariants

1. Every rule references one exact InterpretationStandardVersion and its exact TemplateVersion.
2. The consumer node belongs to that TemplateVersion; its ResolvedHeaderSlot belongs to that consumer and resolves either its own DATA slot (OWN) or its direct parent's DATA slot (INHERIT).
3. The RowAxisPath belongs to that same consumer node and TemplateVersion.
4. A rule cannot resolve to LABEL, CONTEXT, or UNCLASSIFIED slots.
5. A rule's output Metric and all Dimension/Value pairs are active and in the exact interpretation scope.
6. A rule cannot assign more than one value to the same Dimension.
7. The complete qualifier set is normalized, ordered deterministically and included in rule identity only when the qualifier changes meaning. Presentation-only qualifiers must not split canonical Fact identity.
8. The resolver must return exactly one active approved rule for each required source context. Zero matches, multiple matches, expired/revoked approval, or out-of-scope output rejects the report; no best-match, fuzzy fallback, nearest-path or last-write-wins behavior.
9. The resolver produces a typed semantic selection; Admission validates it; Writer revalidates critical scope/approval boundaries. The Writer must not infer missing Metric, Dimension, period, unit or Scenario from coordinates or display text.
10. All report facts are admitted atomically under the existing REPORT_VERSION transaction boundary.

Use composite FKs for exact version/node/path/output ownership. Where SQLite cannot express active-approval scope or direct-parent conditions declaratively, use narrow triggers plus repository validation and adversarial database tests. Application validation alone is insufficient for cross-version and Dimension/Value ownership invariants.

### 13.5 Scenario grain — mutually exclusive alternatives

The current Writer evidence is specific:

- `ReportWriteMetadata` carries one scenario code and one scenario approval reference.
- `resolve_plan_approvals` validates that reference as an active `scenario` approval whose external identity equals the supplied scenario code.
- `CanonicalReportVersion` stores the scenario approval reference.
- Every Fact written under that version receives the same metadata scenario.
- The Fact unique key does not include the separate Fact.scenario column.

Therefore the recommended V1 choice remains **Scenario at ReportVersion grain**:
- resolve the controlled scenario code from the approved scenario reference attached to ReportVersion;
- all facts under that version inherit the same scenario;
- do not add Scenario as a second DimensionSet member in this V1 model;
- remove the redundant Fact.scenario column only in a separately authorized migration after historical consistency audit.

This recommendation supersedes the conflicting generic wording in DB-DES-009 §6.1/§6.4 and the earlier draft wording in §11.5/§11.10 for the present single-scenario-per-ReportVersion contract. It does not rewrite those source documents or waive the owner's decision.

Alternative **Scenario as a DimensionSet member** is valid only if a real supported report can contain multiple scenarios within one ReportVersion. If approved, the model must instead make Scenario a mandatory controlled Dimension for applicable facts, remove the single-scenario metadata assumption, and include the DimensionSet in Fact identity. The two alternatives are mutually exclusive.

Owner approval is still required before implementation. Until then, preserve the current ORM and Writer behavior.

### 13.6 Dimension completeness is not the same as FK integrity

A composite FK can prove that a selected DimensionValue belongs to its Dimension. It cannot prove that every required Dimension was selected.

Required-dimension completeness must be declared by a versioned Metric/Interpretation contract, for example:
- allowed/required Dimension set for a Metric in a given standard scope;
- optional versus mandatory status;
- cardinality and mutually exclusive value rules;
- whether the empty DimensionSet is allowed for that Metric.

Admission/resolver validation must compare the selected members with this contract. If the requirement must be guaranteed against direct database writes too, materialize the required-member rule relationally and enforce it with a deferred validation/trigger strategy compatible with SQLite. Do not claim that UNIQUE or composite FK alone enforces completeness.

### 13.7 Rule resolution and conflict handling

For each owned source cell, the resolver first obtains its consumer node, resolved Header slot, RowAxisPath and any approved qualifiers. It then queries by the full semantic key. A physical source cell may be evidence for exactly one canonical mapping result unless a separately approved multi-input rule explicitly defines its role.

- Same semantic key and same approved output: reuse the same rule.
- Same semantic key with conflicting outputs: reject as a rule/catalog conflict.
- Different semantic key: do not merge merely because the leaf label or Metric happens to match.
- Unmapped source cell: reject the whole report version; do not create a Metric/Dimension or persist a placeholder fact.
- Duplicate source cells mapping to the same Fact identity: apply the explicit source aggregation/reconciliation contract; absent such a contract, reject rather than sum or silently deduplicate.

This preserves the project rule that no derived totals, quarter differences or analysis outputs are persisted as source-reported Facts.

### 13.8 Adversarial acceptance matrix

The eventual ORM/resolver/Writer tests must cover at least:

1. exact one-rule resolution for a valid OWN Header + RowAxis context;
2. exact one-rule resolution through direct-parent INHERIT;
3. rejection of cross-TemplateVersion, cross-standard and cross-consumer path references;
4. rejection of LABEL/CONTEXT/UNCLASSIFIED slot use;
5. rejection of zero-match and multiple-match rule resolution;
6. rejection of revoked, inactive or out-of-scope rule/Metric/Dimension approvals;
7. database rejection of a DimensionValue attached to the wrong Dimension;
8. rejection of duplicate Dimension membership and missing required Dimension selections;
9. deterministic qualifier ordering and no identity split from presentation-only qualifiers;
10. rejection of temporal-kind mismatch, INSTANT with duration basis, and BANK PERIODIC_FINANCIAL STANDALONE;
11. rejection of missing/contradictory source or canonical measurement semantics;
12. rejection of conflicting outputs for one semantic key;
13. no automatic Metric/Dimension creation from unapproved labels;
14. no raw workbook cell text or workbook archive persisted as a side effect;
15. whole-report rollback if any single mapping or output fails.

These are future acceptance criteria, not claims of current enforcement.

### 13.9 Owner decision gates and implementation boundary

Before ORM design is frozen, the owner must separately approve:
- Scenario grain (recommended: ReportVersion);
- controlled Dimension/DimensionValue catalogs and composite membership FK;
- Metric-specific required/optional Dimension completeness contract;
- source/canonical measurement and conversion-policy representation;
- rule lifecycle/revocation behavior and exact interpretation scope.

No code, ORM, migration, trigger, seed, production approval, Candidate approval, or operational ingestion is authorized by this section.
