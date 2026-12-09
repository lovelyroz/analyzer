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

