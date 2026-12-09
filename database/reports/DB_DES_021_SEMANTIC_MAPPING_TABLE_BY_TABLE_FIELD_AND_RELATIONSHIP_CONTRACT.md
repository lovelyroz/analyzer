# DB-DES-021 — Semantic Mapping Table-by-Table Field and Relationship Contract

**Date:** 2026-12-09  
**Status:** Logical relational contract; not SQLAlchemy ORM or executable DDL. No code, migration, trigger, seed, approval, or operational DB change.  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-014, DB-DES-017, DB-DES-018, DB-DES-019, DB-DES-020.

## 1. Purpose and boundary

DB-DES-020 selected the V1 semantics and reconciled candidate keys with the actual DB-DES-008 entities. This document converts that graph into a table-by-table contract: fields, candidate keys, foreign keys, immutability, and enforcement owner.

Names are logical names aligned to DB-DES-008 where possible. The final SQLAlchemy naming convention may differ, but the invariants and relationship cardinalities may not. This document does not authorize ORM implementation.

## 2. Existing DB-DES-008 tables — required scoped-key contract

### 2.1 company_table_template_version
- PK: template_version_id.
- Existing identity: template_id + version_number UNIQUE.
- State: immutable after APPROVED; approved version changes require a new version.
- Parent: company_table_template(template_id).
- No semantic mapping FK should target mutable “current version” state.

### 2.2 template_worksheet
- PK: worksheet_id.
- Required fields: template_version_id NOT NULL, sample_ordinal, sample_name, identity_strategy, is_required.
- Candidate keys: UNIQUE(template_version_id, worksheet_id); existing UNIQUE(template_version_id, sample_ordinal); UNIQUE(template_version_id, sample_name) where sample names are required unique.
- FK: template_version_id → company_table_template_version.
- Immutability: worksheet identity and version ownership freeze when its TemplateVersion is APPROVED.

### 2.3 template_layout_node
- PK: node_id.
- Existing fields: worksheet_id, parent_node_id nullable, node_kind, node_code, display_name, order_index, bounds, title_cell_coordinate, structural_fingerprint.
- Candidate key: UNIQUE(worksheet_id, node_id).
- Existing scoped uniqueness: UNIQUE(worksheet_id, node_code), UNIQUE(worksheet_id, order_index).
- FKs: worksheet_id → template_worksheet; composite self-FK (worksheet_id, parent_node_id) → (worksheet_id, node_id).
- Checks: TABLE ⇒ parent_node_id IS NULL; SUBTABLE ⇒ parent_node_id IS NOT NULL; bounds positive/ordered.
- Trigger/domain validation: SUBTABLE parent is TABLE; no SUBTABLE nesting in V1; child bounds contained by parent.
- TemplateVersion is obtained through Worksheet; do not add a second independent source of version truth.

### 2.4 template_node_range
- PK: range_id.
- Fields: node_id, range_role, range_order, header_level nullable, numeric bounds, source_a1_range.
- Candidate key: UNIQUE(node_id, range_role, range_order).
- FK: node_id → template_layout_node.
- Checks: range_role in HEADER/BODY/FOOTER; bounds positive/ordered; HEADER has header_level and non-HEADER does not unless an explicit extension is approved.
- Trigger/domain validation: an INHERIT node has no local HEADER range; OWN node has at least one HEADER range when activated/approved.

### 2.5 template_header_binding
- Logical key: node_id (one binding per layout node).
- Existing fields: binding_mode, source_node_id nullable, definition_version optional.
- Required scoped addition: worksheet_id NOT NULL, with UNIQUE(worksheet_id, node_id) if relation is represented as a composite parent key.
- FKs: (worksheet_id,node_id) → template_layout_node(worksheet_id,node_id); (worksheet_id,source_node_id) → same parent key.
- CHECK: OWN ⇒ source_node_id IS NULL; INHERIT ⇒ source_node_id IS NOT NULL.
- Trigger: INHERIT source_node_id must equal layout_node.parent_node_id; direct parent only. OWN has local HeaderDefinition; INHERIT references parent definition and must not own local slots/ranges.
- Immutability: binding frozen with approved TemplateVersion.

### 2.6 template_column_slot
- PK: column_slot_id.
- Existing fields: node_id, slot_code, ordinal, source_column_index, column_role, header_path_key optional.
- Required scoped addition: worksheet_id NOT NULL, with composite FK (worksheet_id,node_id) → template_layout_node.
- Candidate keys: UNIQUE(node_id,slot_code), UNIQUE(node_id,ordinal), UNIQUE(node_id,source_column_index); optionally UNIQUE(worksheet_id,node_id,column_slot_id) as a composite FK target.
- CHECK: ordinal/source_column_index positive; column_role controlled; DATA/LABEL/CONTEXT distinct.
- Header path is not authoritative in header_path_key; normalized binding defined in §3.
- INHERIT nodes must not duplicate parent slots.

### 2.7 template_extraction_span
- PK: span_id.
- Fields: node_id, source_column_index, start_row, end_row, value_state_policy, span_order.
- FK: node_id → template_layout_node.
- Candidate key: UNIQUE(node_id,source_column_index,start_row,end_row).
- Checks: start_row ≤ end_row; source_column_index positive; approved V1 value_state_policy remains BLANK_GRAY_AS_ZERO where the approved template says so.
- Trigger/domain validation: no overlap within node/column; span lies within BODY; slot resolution is valid. Extraction ownership remains on actual node even when Header is inherited.

## 3. New HeaderPath relational family required by DB-DES-014

### 3.1 HeaderDefinition
- PK: header_definition_id.
- Fields: worksheet_id, owner_node_id, definition_revision, lifecycle_state, created_at, approval_ref.
- Candidate key: UNIQUE(worksheet_id, owner_node_id, definition_revision).
- FK: (worksheet_id,owner_node_id) → template_layout_node.
- Cardinality: one active local definition for an OWN node; INHERIT node has no local definition and resolves the direct parent's definition.
- Immutable after TemplateVersion approval.

### 3.2 HeaderPath
- PK: header_path_id.
- Fields: header_definition_id, path_code, path_fingerprint, level_count.
- Candidate key: UNIQUE(header_definition_id,path_code); optionally UNIQUE(header_definition_id,path_fingerprint).
- FK: header_definition_id → HeaderDefinition.
- A path is a complete ordered path identity, not a concatenated display label.

### 3.3 HeaderPathLevel
- PK: header_path_level_id.
- Fields: header_path_id, level_ordinal, normalized_label_id, source_label_role, optional approved qualifier reference.
- Candidate key: UNIQUE(header_path_id,level_ordinal).
- FK: header_path_id → HeaderPath.
- Ordinal starts at 1 with no gaps; completeness validated when HeaderPath is activated.
- Raw cell text and cell coordinates are not persisted as semantic identity.

### 3.4 ColumnSlotHeaderPath
- PK or candidate key: column_slot_id (one complete HeaderPath per slot in V1).
- Fields: worksheet_id, node_id, column_slot_id, header_path_id.
- FKs: (worksheet_id,node_id,column_slot_id) → template_column_slot; HeaderPath must belong to HeaderDefinition owned by the same OWN node.
- Trigger: slot and path must share exact owner node/worksheet; slot role may be DATA/LABEL/CONTEXT but only DATA can be used by a Rule.
- INHERIT resolves this binding from the parent; no duplicate child binding.

## 4. New RowAxis relational family required by DB-DES-014

### 4.1 RowAxisDefinition
- PK: row_axis_definition_id.
- Fields: worksheet_id, consumer_node_id, definition_revision, lifecycle_state, normalization_profile_id, approval_ref.
- Candidate key: UNIQUE(worksheet_id,consumer_node_id,definition_revision).
- FK: (worksheet_id,consumer_node_id) → template_layout_node.
- One approved active definition per consumer node/version for V1 unless a separately approved axis subtype is introduced.

### 4.2 RowAxisPath
- PK: row_axis_path_id.
- Fields: row_axis_definition_id, path_code, path_fingerprint, level_count.
- Candidate key: UNIQUE(row_axis_definition_id,path_code); optional unique fingerprint.
- FK: row_axis_definition_id → RowAxisDefinition.
- Identity is complete ordered semantics, not row number or raw text.

### 4.3 RowAxisPathLevel
- PK: row_axis_path_level_id.
- Fields: row_axis_path_id, level_ordinal, normalized_label_id, label_role, optional controlled qualifier.
- Candidate key: UNIQUE(row_axis_path_id,level_ordinal).
- FK: row_axis_path_id → RowAxisPath.
- Ordinals contiguous from 1; validate completeness on activation.

### 4.4 RowAxisObservationBinding
- PK: row_axis_observation_binding_id.
- Fields: worksheet_id, consumer_node_id, observation_identity, row_axis_path_id, evidence_locator optional, binding_approval_ref.
- Candidate key: UNIQUE(worksheet_id,consumer_node_id,observation_identity).
- FK: (worksheet_id,consumer_node_id) → template_layout_node; RowAxisPath must belong to the exact RowAxisDefinition for that consumer.
- Exactly one resolved path per source row observation in V1. A row observation identity is a stable structural observation key, not literal label text or a bare worksheet row number.
- Evidence locator is optional and non-authoritative; no raw workbook row payload is stored.

## 5. Interpretation and canonical catalogs

### 5.1 InterpretationStandardVersion
- PK: standard_version_id.
- Fields: standard_id, version_number, template_version_id, industry_code, report_family, lifecycle_state, approval_ref.
- Candidate key: UNIQUE(standard_id,version_number); scoped parent key UNIQUE(standard_version_id,template_version_id).
- FK: template_version_id → company_table_template_version.
- Approved standard version is immutable.

### 5.2 FinancialMetric
- PK: metric_id.
- Fields: metric_code, value_type, canonical measurement family, lifecycle_state, approval identity/scope.
- Candidate key: UNIQUE(metric_code) only if codes are globally unique; otherwise use explicit industry/report scope.
- Metric is controlled; no creation from unrecognized source labels during ingestion.

### 5.3 Dimension
- PK: dimension_id.
- Fields: dimension_code, industry_code, lifecycle_state, approval_ref.
- Candidate key: UNIQUE(industry_code,dimension_code).
- Dimension identity is stable; semantic changes require a new version or new code, not mutation of an approved meaning.

### 5.4 DimensionValue
- PK: dimension_value_id.
- Fields: dimension_id, value_code, lifecycle_state, approval_ref.
- Candidate keys: UNIQUE(dimension_id,value_code), UNIQUE(dimension_id,dimension_value_id).
- FK: dimension_id → Dimension.
- Composite key (dimension_id,dimension_value_id) is mandatory target for all membership relations.

### 5.5 MetricDimensionRequirement
- PK: requirement_id.
- Fields: standard_version_id, metric_id, dimension_id, requirement_state, min_values, max_values, exclusivity_group nullable, approval_ref.
- Candidate key: UNIQUE(standard_version_id,metric_id,dimension_id).
- FKs: standard_version_id → InterpretationStandardVersion; metric_id → FinancialMetric; dimension_id → Dimension.
- V1: max_values = 1; REQUIRED means min_values = 1; OPTIONAL means min_values = 0. More complex multi-valued dimensions are deferred.
- Completeness validated at Rule activation and Admission; trigger protects direct writes where possible.

### 5.6 MeasurementPolicy
- PK: measurement_policy_id.
- Fields: policy_code, policy_version, source_unit, source_currency, source_basis, source_scale, canonical_unit, canonical_currency, canonical_basis, canonical_scale, conversion_kind, rounding_policy, industry/report scope, standard_version_id, lifecycle_state, approval_ref.
- Candidate key: UNIQUE(policy_code,policy_version).
- Policy semantics immutable after approval; changed semantics create a new version.
- Monetary normalization preserves million Rial canonical values; EPS/per-share is a separate nonmonetary basis and is never money-scaled.

## 6. SemanticMappingRule and normalized outputs

### 6.1 SemanticMappingRule
- PK: rule_id; rule_revision positive.
- Fields: standard_version_id, template_version_id, worksheet_id, consumer_node_id, resolved_header_slot_id, header_path_id, row_axis_path_id, qualifier_fingerprint, lifecycle_state, created_at, approval_ref.
- Candidate ownership keys:
  - (standard_version_id,template_version_id) → InterpretationStandardVersion.
  - (template_version_id,worksheet_id) → template_worksheet.
  - (worksheet_id,consumer_node_id) → template_layout_node.
  - (worksheet_id,consumer_node_id,resolved_header_slot_id) → resolved slot binding / template_column_slot with explicit resolved-parent identity for INHERIT.
  - RowAxisPath → RowAxisDefinition scoped to same worksheet/consumer.
  - HeaderPath → HeaderDefinition resolved for the same OWN or inherited source node.
- Semantic key: (standard_version_id,consumer_node_id,resolved_header_slot_id,row_axis_path_id,qualifier_fingerprint).
- Rule revision uniqueness: UNIQUE(semantic key,rule_revision).
- At most one ACTIVE rule per semantic key via partial unique index or ActiveRuleKey relation.
- Rule is immutable after activation.

### 6.2 SemanticMappingMetricOutput
- PK/FK: rule_id (exactly one output).
- Fields: metric_id.
- FK metric_id → FinancialMetric.
- Scope/approval must match Rule's standard_version_id and industry/report family.

### 6.3 SemanticMappingDimensionOutput
- PK: (rule_id,dimension_id).
- Fields: dimension_value_id.
- FK rule_id → SemanticMappingRule.
- Composite FK (dimension_id,dimension_value_id) → DimensionValue.
- At most one value per Dimension per Rule.
- Every selected Dimension must exist in MetricDimensionRequirement for Rule's exact standard/Metric; every REQUIRED requirement must be represented.

### 6.4 SemanticMappingTemporalOutput
- PK/FK: rule_id.
- Fields: temporal_kind, duration_basis_policy.
- CHECK: INSTANT ⇒ duration_basis_policy IS NULL; DURATION ⇒ approved YTD/STANDALONE policy.
- BANK PERIODIC_FINANCIAL YTD-only is checked in Admission/Resolver because it depends on report family.

### 6.5 SemanticMappingMeasurementOutput
- PK/FK: rule_id.
- Fields: measurement_policy_id.
- FK to immutable MeasurementPolicy.
- Policy scope must equal Rule's InterpretationStandardVersion; no generic free-text scale/unit authority.

### 6.6 SemanticMappingValuePolicy
- PK/FK: rule_id.
- Fields: value_type, allowed_source_states, zero_fallback_policy_id.
- Value policy must be compatible with Metric and approved extraction semantics; BLANK_GRAY_AS_ZERO remains template/extraction policy and cannot be generalized to arbitrary blanks.

### 6.7 SemanticMappingApproval and lifecycle events
- SemanticMappingApproval: PK(rule_id,approval_ref), FK to Rule and CanonicalApproval; approval kind/identity/scope exact.
- SemanticMappingLifecycleEvent: append-only event_id PK; rule_id, from_state, to_state, actor, reason_code, occurred_at, approval_ref. UNIQUE(rule_id,to_state,event sequence) as appropriate.
- No update/delete of lifecycle events.
- No resurrection from REVOKED; replacement is a new revision.

## 7. ReportVersion, Fact and provenance alignment

- ReportVersion must bind exactly one InterpretationStandardVersion and the exact TemplateVersion selected for that source revision.
- Scenario remains one approved ReportVersion-level identity. Current Fact.scenario is a compatibility mirror validated against that approval.
- Fact unique identity remains (report_version_id,period_id,metric_id,dimension_set_id).
- Fact references a shared non-NULL DimensionSet; empty set is explicit.
- Provenance references exact Rule revision, source consumer, resolved Header slot/path, RowAxisPath and controlled input role.
- Composite ownership must prove all references share ReportVersion's standard/template.
- Rule revocation does not delete or invalidate historical Fact/Provenance.

## 8. Relationship cardinality summary

| Parent | Child | Cardinality |
|---|---|---|
| TemplateVersion | Worksheet | 1:N |
| Worksheet | LayoutNode | 1:N |
| LayoutNode | Child LayoutNode | 1:N, parent optional for TABLE |
| LayoutNode | HeaderBinding | 1:1 |
| OWN LayoutNode | HeaderDefinition | 1:1 |
| HeaderDefinition | HeaderPath | 1:N |
| HeaderPath | HeaderPathLevel | 1:N ordered |
| ColumnSlot | ColumnSlotHeaderPath | 1:1 |
| Consumer LayoutNode | RowAxisDefinition | 1:1 per approved revision |
| RowAxisDefinition | RowAxisPath | 1:N |
| RowAxisPath | RowAxisPathLevel | 1:N ordered |
| Row observation | RowAxisObservationBinding | 1:1 in V1 |
| InterpretationStandardVersion | SemanticMappingRule | 1:N |
| SemanticMappingRule | MetricOutput | 1:1 |
| SemanticMappingRule | DimensionOutput | 1:N |
| SemanticMappingRule | TemporalOutput | 1:1 |
| SemanticMappingRule | MeasurementOutput | 1:1 |
| SemanticMappingRule | ValuePolicy | 1:1 |
| SemanticMappingRule | LifecycleEvent | 1:N append-only |
| SemanticMappingRule | Provenance | 1:N across accepted facts |

## 9. ORM design acceptance checklist

Before writing SQLAlchemy classes, the ORM design must show:
1. All candidate parent UNIQUE keys exist before dependent composite FKs.
2. Worksheet-derived TemplateVersion scope is explicit and cannot disagree with denormalized worksheet_id.
3. Parent-child LayoutNode same-worksheet integrity is composite-FK enforced.
4. OWN/INHERIT semantics preserve parent reference without copying Header slots.
5. HeaderPath and RowAxis are normalized ordered relations, not JSON-only or text-only.
6. Rule key includes exact StandardVersion, consumer, resolved Header slot, RowAxisPath and qualifier fingerprint.
7. DimensionValue ownership uses a composite FK.
8. Metric required/optional Dimension completeness is versioned and checked.
9. MeasurementPolicy is immutable after approval and scope-bound.
10. Scenario has one authority at ReportVersion; Fact.scenario is a compatibility mirror only.
11. Rule lifecycle supports immutable revision, revocation, and historical provenance.
12. Existing Fact identity, provenance and report transaction atomicity remain intact.
13. No source text, raw cell value, workbook archive or derived analysis output is added to canonical storage.

## 10. Deferred implementation choices

- Exact SQLAlchemy mapping style for composite parent keys and relationship loading.
- Whether HeaderDefinition and RowAxisDefinition use integer surrogate IDs or stable composite natural identities.
- Whether ACTIVE rule uniqueness uses SQLite partial unique index or ActiveRuleKey table.
- Exact normalized approval scope tables.
- Canonical DimensionSet key encoding and trigger-compatible finalization.
- Deferred completeness validation strategy under SQLite.
- Exact immutable source-observation identifier.

## 11. Boundary

This is a logical table-by-table contract only. No ORM classes, migrations, triggers, runtime services, tests, seeds, approvals, catalog rows, Candidate mappings or operational DB changes were made. No tests or application commands were run. Task 033 remains 6/8 (75%) and weighted Database progress remains 65%; no workbook acceptance criterion is closed. Stage 7 remains untouched.
