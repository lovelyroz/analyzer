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
