# DB-DES-020 — Semantic Mapping Relational Dependency Graph and SQLite Trigger Specification

**Date:** 2026-12-09  
**Status:** V1 logical/physical design proposal — no ORM, migration, trigger, runtime, catalog, approval, or operational database change.  
**Depends on:** DB-DES-008, DB-DES-009, DB-DES-014, DB-DES-017 §§11–13, DB-DES-018, DB-DES-019, and current Canonical ORM/Writer inspection.

## 1. V1 technical decisions

The user delegated technical decisions to the project assistant. These defaults are selected as the design basis for the next design stage. This is not authorization to implement them.

| ID | Decision | Selected V1 contract |
|---|---|---|
| D1 Scenario | ReportVersion grain | One approved Scenario per ReportVersion. Every Fact inherits it. Scenario is not a DimensionSet member. Retain current Fact.scenario as a compatibility mirror until a separately authorized migration and historical audit. |
| D2 Dimension catalogs | Controlled normalized catalogs | DimensionValue belongs to exactly one Dimension. Membership uses composite FK (dimension_id, dimension_value_id). Catalog identity and approval scope are controlled; ingestion never creates catalog entries. |
| D3 Dimension completeness | Versioned Metric requirement | Required/optional Dimension membership and cardinality are versioned by InterpretationStandardVersion + Metric. Resolver/Admission enforces completeness. A deferred database guard is specified for direct-write protection where practical. |
| D4 Measurement | Immutable policy identity | Rule references an immutable approved MeasurementPolicy containing source and canonical unit/currency/basis/scale and exact conversion policy. Monetary canonical amounts remain million Rial; EPS/per-share and other non-monetary values are not monetary-scaled. No currency inference. |
| D5 Rule lifecycle | Immutable revisions + append-only lifecycle | Rule scope and semantic outputs are immutable after activation. Lifecycle events are append-only; only ACTIVE rules resolve. REVOKED/RETIRED rules never resolve for new writes and never rewrite historical Facts. A successor is a new rule revision. |

## 2. Grain and identity decisions

### 2.1 Scenario

Scenario is a ReportVersion attribute. ReportVersion.scenario_approval_ref remains authoritative. Fact.scenario is a compatibility mirror only:
- Writer derives it from the ReportVersion approval, never from independent per-Fact input.
- An INSERT/UPDATE guard rejects a Fact whose scenario differs from the external_identity of the ReportVersion's approved scenario record.
- Scenario is not a Dimension and is not part of DimensionSet identity in V1.
- Removing Fact.scenario is deferred to a separately authorized migration after historical consistency audit and caller/test review.

This resolves older generic Scenario-as-Dimension wording for the current single-scenario-per-ReportVersion runtime. If a supported report later proves multiple scenarios within one ReportVersion, that requires a new model version.

### 2.2 DimensionSet

- Every Fact references a non-NULL DimensionSet.
- The empty DimensionSet is a real shared row with a canonical empty identity; it is not NULL.
- A DimensionSet is the deterministic set of unique (Dimension, DimensionValue) pairs.
- At most one value per Dimension per set.
- Member order is canonical and independent of input order.
- Persisted member rows must reconstruct the stored canonical identity/digest; application hashing alone is not database proof.
- Presentation-only qualifiers do not enter DimensionSet identity.

### 2.3 SemanticMappingRule

One Rule revision represents exactly one semantic source context: (InterpretationStandardVersion, TemplateVersion, consumer node, resolved DATA Header slot, RowAxisPath, qualifier fingerprint).

No NULL wildcard, fuzzy path, implicit group, or text-only match. An approved group, if needed later, is a separately versioned relational object with explicit membership.

A new meaning or changed output creates a new immutable Rule revision. At most one ACTIVE revision may exist for a semantic key at a time. Rule outputs are not updated in place.

## 3. Relational dependency graph

### 3.1 Physical template and path ownership

| Parent entity / candidate unique key | Child entity / FK columns | Required proof |
|---|---|---|
| TemplateVersion (template_version_id) | InterpretationStandardVersion.template_version_id | Standard version is bound to one exact template version. |
| TemplateVersion (template_version_id) | TemplateLayoutNode(template_version_id, node_id) | Node belongs to exact template version. Add UNIQUE(template_version_id, node_id) if absent. |
| TemplateLayoutNode (template_version_id, node_id) | ResolvedHeaderSlot(template_version_id, consumer_node_id, slot_id) | Slot binding belongs to exact consumer node/version. |
| TemplateVersion + HeaderDefinition | HeaderPath/HeaderPathLevel | Ordered path belongs to one exact Header definition/version; unique ordinals and path identity. |
| TemplateVersion + consumer node | RowAxisDefinition/RowAxisPath/RowAxisPathLevel | Complete ordered row path belongs to exact consumer node/version; unique ordinals. |
| ResolvedHeaderSlot + HeaderPath | ResolvedHeaderPathBinding | Exact slot resolves to one complete HeaderPath; OWN or direct-parent INHERIT mode is explicit. |
| RowAxisPath + consumer node | RowAxisObservationBinding | One source row observation in a consumer resolves to at most one approved RowAxisPath in V1. Coordinates are evidence, not semantic identity. |

The logical path chains are:

- TemplateVersion → LayoutNode → ResolvedHeaderSlot → HeaderPath
- TemplateVersion → LayoutNode → RowAxisPath → RowAxisObservationBinding

The Header and RowAxis branches converge only at SemanticMappingRule. A child inheriting a parent's Header references the parent's resolved slot; it does not create a duplicate slot.

### 3.2 Interpretation and controlled semantic catalogs

| Parent entity / candidate unique key | Child entity / FK columns | Required proof |
|---|---|---|
| InterpretationStandardVersion (standard_version_id, template_version_id) | SemanticMappingRule.standard_version_id + template_version_id | Rule uses exact standard/template binding. |
| FinancialMetric (metric_id) | SemanticMappingMetricOutput.metric_id | One Metric output per Rule revision; Metric is approved and in scope. |
| Dimension (dimension_id) | DimensionValue.dimension_id | Each controlled value has one owning Dimension. |
| DimensionValue (dimension_id, dimension_value_id) | SemanticMappingDimensionOutput(dimension_id, dimension_value_id) | Composite FK proves selected value belongs to selected Dimension. |
| InterpretationStandardVersion + FinancialMetric | MetricDimensionRequirement | Required/optional dimension contract is versioned for exact interpretation. |
| InterpretationStandardVersion + MeasurementPolicy | SemanticMappingMeasurementOutput.policy_id | Measurement policy is approved in exact scope and immutable. |
| CanonicalApproval (approval_ref, approval_kind, external_identity) | Rule/output approval bindings | Approval kind, identity, and scope match controlled object; active/revocation checks are stateful. |

Recommended catalog keys:
- Dimension: stable dimension_id and immutable code; industry/report-family scope is explicit.
- DimensionValue: UNIQUE(dimension_id, value_code), plus UNIQUE(dimension_id, dimension_value_id) as composite-FK target.
- MetricDimensionRequirement: UNIQUE(standard_version_id, metric_id, dimension_id); fields include requirement_state (REQUIRED/OPTIONAL), min_values, max_values, and allowed/exclusive group where needed.
- MeasurementPolicy: immutable policy_id + policy_version; unique policy identity; explicit source/canonical semantics and approval binding.

Do not create global aliases or values from arbitrary workbook text. Catalog items must be curated and approved before a Rule can reference them.

### 3.3 Semantic rule and output relations

Recommended normalized shape:

1. SemanticMappingRule(rule_id, rule_revision, standard_version_id, template_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint, lifecycle_state, created_at).
2. SemanticMappingMetricOutput(rule_id, metric_id) — exactly one row per Rule.
3. SemanticMappingDimensionOutput(rule_id, dimension_id, dimension_value_id) — zero or more rows; PK(rule_id, dimension_id).
4. SemanticMappingTemporalOutput(rule_id, temporal_kind, duration_basis_policy).
5. SemanticMappingMeasurementOutput(rule_id, measurement_policy_id).
6. SemanticMappingValuePolicy(rule_id, value_type, allowed_source_states, zero_fallback_policy_id).
7. SemanticMappingApproval(rule_id, approval_ref) — exact Rule approval; output objects must independently resolve to approved identities in the same scope.
8. SemanticMappingLifecycleEvent(event_id, rule_id, from_state, to_state, actor, reason_code, occurred_at, approval_ref) — append-only.

Rule composite ownership FKs must prove:
- (standard_version_id, template_version_id) references exact StandardVersion binding.
- (template_version_id, consumer_node_id) references exact LayoutNode.
- (template_version_id, consumer_node_id, resolved_header_slot_id) references consumer-scoped ResolvedHeaderSlot.
- (template_version_id, consumer_node_id, row_axis_path_id) references RowAxisPath owned by that consumer.
- Resolved Header slot's source HeaderPath is in same TemplateVersion and has DATA role.
- Dimension outputs reference composite DimensionValue key.
- Metric, Dimension, MeasurementPolicy and approval outputs are in Rule's exact interpretation scope.

Candidate semantic uniqueness:
(standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint, rule_revision).

A partial unique index should allow at most one ACTIVE revision for the semantic key:
UNIQUE(standard_version_id, consumer_node_id, resolved_header_slot_id, row_axis_path_id, qualifier_fingerprint) WHERE lifecycle_state = 'ACTIVE'.

SQLite partial indexes are supported; confirm exact SQLAlchemy/migration representation during ORM design. If the supported SQLite/migration stack cannot create this index reliably, use a dedicated ActiveRuleKey table with composite PK and FK to the selected Rule revision.

### 3.4 Canonical Fact and provenance links

- ReportVersion → one approved Scenario identity.
- ReportVersion → exact InterpretationStandardVersion and TemplateVersion.
- FinancialFact → ReportVersion, FinancialPeriod, FinancialMetric, DimensionSet.
- FinancialFact → one-or-more provenance rows.
- Provenance → exact SemanticMappingRule revision and exact structural source context.
- Rule revision and source paths must match ReportVersion's standard/template binding.
- Fact identity remains (report_version_id, period_id, metric_id, dimension_set_id); duplicate identity with conflicting payload is a hard report-level conflict.
- Provenance stores structural references and optional short-lived locator only; never raw cell value, raw row text, or workbook archive.

## 4. Composite-key / FK implementation matrix

| Constraint | Candidate DB mechanism | Failure prevented |
|---|---|---|
| Standard ↔ TemplateVersion exact binding | UNIQUE(standard_version_id, template_version_id) + composite FK | Rule or ReportVersion mixing different templates |
| Node ↔ TemplateVersion | UNIQUE(template_version_id, node_id) + composite FK | Cross-version consumer node |
| Header slot ↔ consumer/version | UNIQUE(template_version_id, consumer_node_id, slot_id) + composite FK | Slot from unrelated node/version |
| RowAxisPath ↔ consumer/version | UNIQUE(template_version_id, consumer_node_id, row_axis_path_id) + composite FK | Cross-consumer RowAxisPath |
| DimensionValue ↔ Dimension | UNIQUE(dimension_id, dimension_value_id) + composite FK | Value attached to wrong Dimension |
| Rule ↔ Dimension output | UNIQUE(rule_id, dimension_id) + composite FK | Duplicate Dimension selection |
| Metric requirement ↔ standard/metric/dimension | UNIQUE(standard_version_id, metric_id, dimension_id) + FKs | Requirement leaking between standards |
| Rule ↔ Metric output | UNIQUE(rule_id) + FK; scoped FK where catalog schema supports it | Multiple or out-of-scope Metrics |
| Rule ↔ measurement policy | FK to immutable policy + scoped approval relation | Unapproved or substituted conversion policy |
| ReportVersion ↔ Scenario approval | FK to approval_ref + trigger validating approval_kind/external_identity | Arbitrary or mismatched Scenario |
| Fact ↔ DimensionSet | FK + unique Fact identity | Orphan set / duplicate fact identity |
| Provenance ↔ exact Rule/paths | Composite FKs through ReportVersion standard/template scope | Provenance from another template or interpretation |
| Rule active semantic key | Partial UNIQUE index or ActiveRuleKey table | Two simultaneously active meanings for one context |

Every composite FK needs a matching parent UNIQUE key with identical column order and compatible SQLite affinities/collations. Use NOT NULL on every component of mandatory relationships: SQLite composite FKs with NULL child components do not enforce a match. Do not encode “not applicable” as a partial NULL composite key; use a separate subtype or explicit nullable relationship with a CHECK that makes the complete shape unambiguous.

## 5. SQLite trigger specification

Triggers are narrow integrity backstops. They do not replace typed Resolver/Admission validation. Use BEFORE INSERT/UPDATE triggers for rejection and AFTER triggers only for controlled deferred-set bookkeeping if unavoidable. Raise ABORT with stable domain-specific error identifiers. Exact SQL is deferred until ORM/migration design.

### T01 — Header binding mode and DATA role
Reject a ResolvedHeaderSlot when:
- OWN does not point to a slot owned by the consumer's own Header definition;
- INHERIT does not point to a slot owned by the consumer's direct parent;
- INHERIT points to a grandparent or unrelated node;
- resolved slot is LABEL, CONTEXT or UNCLASSIFIED rather than DATA;
- slot, consumer, HeaderPath or TemplateVersion differ.

Resolver must still verify complete ordered path resolution and approved aliases; trigger checks persisted structural ownership.

### T02 — Rule exact scope
On SemanticMappingRule insert/update, verify that:
- StandardVersion.template_version_id equals Rule.template_version_id;
- consumer node, resolved slot and RowAxisPath share TemplateVersion and consumer scope;
- resolved slot is DATA and has valid OWN/direct-parent INHERIT binding;
- qualifier fingerprint is canonical and non-empty (use a designated empty-set fingerprint when no semantic qualifiers exist);
- lifecycle_state is one of DRAFT, ACTIVE, REVOKED, RETIRED.

Use composite FKs for scalar ownership and this trigger for direct-parent and role predicates.

### T03 — DimensionValue pair integrity
Composite FK is the primary control. Add BEFORE INSERT/UPDATE trigger only as a defensive backstop if SQLite migration compatibility or legacy rows require it. Reject if no DimensionValue exists for exact (dimension_id, dimension_value_id).

### T04 — Metric Dimension requirement integrity
On requirement insert/update:
- ensure Metric and Dimension are valid for InterpretationStandardVersion scope;
- ensure min_values/max_values are valid and min ≤ max;
- REQUIRED means min_values ≥ 1;
- OPTIONAL means min_values = 0;
- V1 supports exactly one selected value per Dimension in a Rule/Fact, so max_values = 1; multi-valued dimensions require a separately designed extension.

On SemanticMappingDimensionOutput insert/update:
- ensure Rule's Metric output and StandardVersion are known;
- ensure selected Dimension is declared in exact Metric requirement contract;
- reject values outside controlled Dimension catalog.

Completeness across all outputs is not reliably enforced by a row-level trigger while child rows are staged. Validate the complete set at transition to ACTIVE and again in Resolver/Admission. For direct SQL protection, ACTIVE transition trigger compares all required Dimension rows against requirement set. Outputs of an ACTIVE Rule are immutable, so no later row can remove or alter a required selection.

### T05 — Rule lifecycle and immutability
- Rule identity/scope and all output rows are immutable once Rule transitions to ACTIVE.
- State changes are only DRAFT → ACTIVE → REVOKED or ACTIVE → RETIRED; optionally DRAFT → RETIRED. No REVOKED → ACTIVE resurrection.
- A replacement meaning is a new revision with a new approval and an ACTIVE-key handoff in one transaction.
- Lifecycle event insert is required for each state transition; events cannot be updated or deleted.
- Only ACTIVE rules resolve. REVOKED/RETIRED are historical records.
- Prevent DELETE of any Rule referenced by provenance; preferably prohibit deletion of all approved Rule revisions.

Activation trigger checks Rule approval is active and exact-scope. Revocation is an explicit event and immediately prevents future resolution. Historical Fact/Provenance references remain valid and queryable.

### T06 — Approval identity and scope
Approval references must match expected approval_kind, external_identity, and exact scope. Since scope_json is not a relational composite key, application validation remains mandatory. Trigger can check stable approval_kind/external_identity and is_active for activation/write operations. Do not rely on parsing arbitrary JSON in SQLite unless deterministic JSON1 capability is guaranteed by supported build and tested. Prefer normalized ApprovalScope rows with composite FKs for critical scope.

### T07 — Scenario consistency
On Fact INSERT/UPDATE:
- join Fact.report_version_id → ReportVersion.scenario_approval_ref → CanonicalApproval;
- require approval_kind = 'scenario', is_active at write time, and external_identity = Fact.scenario;
- Fact.scenario is a mirror only; no independent scenario input is permitted.

If policy later allows historical replay under an approval revoked since publication, separate “approval valid at publication time” from “currently active” using immutable approval events. Do not make old facts disappear merely because current approval state changes.

### T08 — Measurement policy immutability
- MeasurementPolicy semantic fields and approval binding are immutable after approval/activation.
- Updating source/canonical unit, currency, basis, scale, rounding or conversion identity is rejected; create a new policy version instead.
- SemanticMappingMeasurementOutput can reference only an approved policy in exact StandardVersion/industry/report-family scope.
- Do not infer source currency. Monetary canonical unit remains million Rial; EPS/per-share and nonmonetary bases remain distinct.

### T09 — DimensionSet canonical identity
On finalization/use of a DimensionSet:
- recompute canonical ordered member representation from persisted DimensionMember rows using deterministic documented encoding;
- compare with canonical_key or canonical digest;
- reject mismatches.
- Empty set has one canonical representation and is reusable.
- Member rows are immutable once the set is referenced by a Fact.

SQLite core has no general SHA-256 function. Do not pretend a trigger can independently verify a SHA-256 digest unless a deterministic extension is guaranteed in every supported connection. Preferred V1: store canonical normalized representation as stable relational key and verify it in Writer; use trigger to freeze members once referenced. If cryptographic digest remains the key, application verification plus database immutability is the honest boundary, not DB-level cryptographic proof.

### T10 — Fact and provenance scope
Before provenance insert, verify:
- Fact's ReportVersion is bound to same standard/template as Rule;
- Rule's consumer/header/row paths are within that template version;
- Metric and DimensionSet outputs agree with referenced Rule;
- provenance input role is controlled;
- same source observation is not linked twice under conflicting roles unless an approved multi-input Rule explicitly permits it.

Use composite FKs for exact version identity. Trigger performs cross-row comparisons not expressible by those FKs. Admission rejects duplicate Fact identity/payload conflicts before Writer.

### T11 — Whole-report atomicity
No trigger should attempt to commit or partially accept a report. Existing REPORT_VERSION transaction boundary remains authoritative:
- resolve and validate whole report before final commit;
- any FK, CHECK, UNIQUE or trigger failure aborts write transaction;
- rollback removes all rows created by attempted ReportVersion write;
- do not catch row-level failure and continue with later Facts.

## 6. Resolver / Admission / Writer responsibilities

| Layer | Mandatory responsibilities |
|---|---|
| Structural Resolver | Resolve exact consumer node, OWN/direct-parent INHERIT slot, DATA role, complete HeaderPath and exactly one RowAxisPath; deterministic aliases and qualifier normalization; no fuzzy fallback. |
| Semantic Resolver | Match full semantic key; require exactly one ACTIVE approved Rule; validate Metric/Dimension/MeasurementPolicy scope and lifecycle. |
| Admission | Validate required/optional dimensions and cardinality; compare temporal kind with PeriodAssignment; enforce BANK PERIODIC_FINANCIAL YTD-only; validate source/canonical measurement evidence; detect duplicate/conflicting Fact identities; reject unknown labels; stage whole-report typed selections. |
| Writer | Revalidate critical version/approval/scope; derive Scenario from ReportVersion; persist exact Rule revision/provenance; never infer missing Metric, Dimension, period, unit, currency, scale, or Scenario; atomic REPORT_VERSION transaction. |

## 7. Temporal and measurement constraints

- INSTANT requires duration_basis = NULL.
- DURATION requires one approved basis (YTD or STANDALONE) consistent with report-family rules.
- BANK PERIODIC_FINANCIAL DURATION must be YTD; reject STANDALONE before Writer.
- Actual dates and PeriodAssignment evidence remain per-coordinate explicit values; Rule declares expected temporal shape, not report-wide dates.
- Monetary report values normalize to million Rial, including converted FX-equivalent monetary values. Source currency must be explicit/evidenced; do not infer.
- EPS is Rial/share or another explicit per-share basis and is not money; never apply monetary scaling.
- Persist integer values under existing signed 64-bit and approved rounding constraints; no generic decimal persistence.
- Source and canonical measurement semantics and policy approval must be recoverable from Fact/Provenance/Rule references.

## 8. Migration dependency order — design only

When separately authorized, migration sequence should be:

1. Add/complete stable parent candidate keys on TemplateVersion, LayoutNode, HeaderSlot, HeaderPath, RowAxisPath, StandardVersion.
2. Add controlled Dimension and DimensionValue catalogs with scoped approval identity.
3. Add MetricDimensionRequirement and immutable MeasurementPolicy tables.
4. Add normalized SemanticMappingRule header and output relations.
5. Add Rule approval/lifecycle event relations and active-key uniqueness.
6. Add composite FKs after parent unique keys exist; enable and verify SQLite foreign keys on every connection.
7. Add triggers T01–T10 after all referenced tables and indexes exist.
8. Add Resolver/Admission/Writer integration in a separate implementation plan.
9. Backfill/bridge existing canonical dimensions only after read-only data audit and explicit mapping plan; never invent catalog rows from current string values.
10. Add adversarial tests and migration rollback/forward-compatibility tests before any production DB migration.

Do not combine schema introduction, catalog seeding, data backfill, and runtime switch in one unreviewable migration. Use additive, staged migrations and preserve existing data/tables unless a separately approved retirement decision exists.

## 9. Adversarial acceptance suite

Future tests must prove at minimum:
1. Cross-TemplateVersion Standard/Node/Slot/RowAxis references fail at DB boundary.
2. Cross-consumer and grandparent INHERIT fail.
3. LABEL/CONTEXT/UNCLASSIFIED slots cannot be activated as data rules.
4. Wrong DimensionValue/Dimension pair fails under direct SQL.
5. Duplicate Dimension per Rule and per DimensionSet fails.
6. Missing required Dimension and illegal cardinality fail at activation and Admission.
7. Two ACTIVE rules for one semantic key fail; zero/multiple resolver matches reject.
8. Revoked/retired Rule fails for new writes; historical Fact/Provenance remains readable.
9. Active Rule outputs and approved MeasurementPolicy cannot be mutated.
10. Scenario mismatch between ReportVersion approval and Fact mirror fails.
11. INSTANT with duration basis fails; BANK periodic STANDALONE fails.
12. Missing/contradictory measurement semantics fail; monetary million-Rial and non-monetary EPS behavior remains intact.
13. DimensionSet canonical representation is deterministic; mutation after Fact reference fails.
14. Rule and Provenance scope must match ReportVersion standard/template.
15. Same Fact identity + different payload is hard conflict; no last-write-wins.
16. Any invalid mapping causes whole-report rollback.
17. No raw cell text, raw row, or workbook archive is persisted as a side effect.
18. Every FK is actually enforced on each SQLite connection.

These are future acceptance criteria, not claims about current enforcement or passing tests.

## 10. Remaining technical sub-designs before ORM

- Choose partial unique index or dedicated ActiveRuleKey table for active Rule uniqueness.
- Define normalized approval-scope relation replacing critical scope_json checks.
- Define canonical DimensionSet key encoding and whether SHA-256 remains a secondary digest.
- Define deferred validation pattern for required Dimension completeness under SQLite.
- Reconcile exact parent-key column names and current DB-DES-008/014 table definitions.
- Confirm supported SQLite version and JSON1/trigger capabilities.
- Choose source-observation identity (structural row ID or dedicated immutable observation key).

## 11. Boundary and status

- DB-DES-020 is a V1 relational/trigger design specification only.
- Five technical decisions are selected as defaults by delegated authority; no production catalog values are approved.
- No ORM, Migration, Trigger, runtime Resolver, Admission, Writer, test, seed, approval, Candidate or operational DB was changed.
- No tests or application commands were run.
- Task 033 remains 6/8 (75%) and overall weighted Database progress remains 65%; this design does not close the outstanding approved-workbook fingerprint/acceptance criterion.
- Stage 7 remains outside this work and untouched.
- Next Database step: reconcile DB-DES-020 candidate parent keys against exact DB-DES-008/014 model definitions, then produce a table-by-table ORM field/relationship contract. Do not execute migrations.


## 12. Authoritative reconciliation against DB-DES-008 and DB-DES-014

This section qualifies the candidate graph above using the actual logical entities in DB-DES-008/014. Where this section differs from an earlier generic candidate-key row in §§3–4, this section is authoritative for the next ORM design.

### 12.1 Existing DB-DES-008 facts

DB-DES-008 currently proposes these physical structures:
- company_table_template_version has template_version_id as PK.
- template_worksheet has worksheet_id as PK and template_version_id as FK; UNIQUE(template_version_id, sample_ordinal).
- template_layout_node has node_id as PK, worksheet_id as FK, parent_node_id as nullable self-FK, and no direct template_version_id column in its proposed field list.
- template_node_range is keyed by range_id and references node_id.
- template_header_binding is keyed by node_id; it has binding_mode and nullable source_node_id.
- template_column_slot has column_slot_id PK and node_id FK; UNIQUE(node_id, slot_code), UNIQUE(node_id, ordinal), and UNIQUE(node_id, source_column_index).
- template_extraction_span has span_id PK and node_id FK.

Therefore DB-DES-020 must not assume template_version_id is already a column on template_layout_node, template_header_binding, or template_column_slot. TemplateVersion is derivable through node → worksheet → template_version. The direct-parent relationship is represented by parent_node_id and header_binding.source_node_id; V1 requires those to agree for INHERIT.

### 12.2 Minimal parent keys to add for composite ownership

Preserve existing surrogate PKs and add candidate UNIQUE keys / scoped columns only where needed:

1. template_worksheet: UNIQUE(template_version_id, worksheet_id) (worksheet_id remains PK; this is a candidate key for composite FKs).
2. template_layout_node: UNIQUE(worksheet_id, node_id). This enables a child node's parent_node_id to be proven to belong to the same worksheet using a composite self-FK (worksheet_id, parent_node_id) → template_layout_node(worksheet_id, node_id).
3. template_header_binding: add worksheet_id as a scoped FK component, or use a new normalized HeaderBinding relation keyed by (worksheet_id, node_id). Enforce (worksheet_id, node_id) → node and (worksheet_id, source_node_id) → node. CHECK: OWN ⇒ source_node_id IS NULL; INHERIT ⇒ source_node_id IS NOT NULL and source_node_id = parent_node_id. A trigger verifies direct parent and forbids local HEADER ranges/slots for INHERIT.
4. template_column_slot: add worksheet_id as a scoped FK component or use a separate normalized HeaderDefinition/ColumnSlot relation. Enforce (worksheet_id, node_id) → node. Existing UNIQUE(node_id, slot_code/ordinal/source_column_index) remain.
5. template_node_range and template_extraction_span may retain node_id-only FK for simple ownership because node_id is globally unique; if cross-scope composite proofs are required in a uniform graph, add worksheet_id and composite FK after confirming no legacy writer depends on the exact shape.
6. Do not add template_version_id redundantly to every child solely for convenience. Where Rule/ReportVersion needs direct template scope, carry template_version_id plus worksheet_id and use UNIQUE(template_version_id, worksheet_id) and UNIQUE(worksheet_id, node_id) to prove the path, or normalize a reusable scoped-node key.

Any denormalized worksheet_id must be immutable and checked against the referenced node. It is an integrity scope column, not a second source of truth.

### 12.3 HeaderPath gap in DB-DES-008

DB-DES-008's template_column_slot currently has only an optional header_path_key string. It does not define normalized HeaderPath/HeaderPathLevel tables. DB-DES-014 requires a complete ordered, versioned HeaderPath and says the path is not merely concatenated display text.

Therefore add a design entity family before ORM:
- HeaderDefinition (one per OWN node / exact template version);
- HeaderPath (stable path identity under HeaderDefinition);
- HeaderPathLevel (ordered levels with UNIQUE(header_path_id, level_ordinal));
- ColumnSlotHeaderPath (one slot-to-complete-path binding; FK to slot and path in same HeaderDefinition).

The existing header_path_key may remain a stable external/code key but must not be the sole semantic authority. OWN defines the local HeaderDefinition and slots. INHERIT resolves the parent's definition and slots by reference; it does not copy them. A Rule should reference the resolved slot identity and complete HeaderPath identity, with the same inherited parent scope made explicit in a resolved binding.

### 12.4 RowAxis is not yet a persisted DB-DES-008 entity family

DB-DES-008 defines table structure and column Header binding but does not define normalized RowAxisDefinition/RowAxisPath/RowAxisLevel or RowAxisObservationBinding tables. DB-DES-014 requires complete ordered row-label paths and exact row/column intersection mapping.

Therefore RowAxis entities in §§3–4 are new required logical structures, not existing model fields:
- RowAxisDefinition scoped to one exact TemplateVersion and consumer node;
- RowAxisPath under that definition;
- RowAxisPathLevel with unique ordered ordinal and controlled label/alias identity;
- RowAxisObservationBinding from a structural row observation to exactly one RowAxisPath for that consumer/version.

Do not use raw row text, row number, or Excel coordinate as the canonical RowAxisPath identity. Coordinates and observed text remain evidence. Unknown or ambiguous labels reject the report; no forward-fill without explicit structural evidence.

### 12.5 OWN/INHERIT trigger details after reconciliation

The actual DB-DES-008 representation means T01 must validate:
- layout node's parent_node_id and template_header_binding.source_node_id agree for INHERIT;
- both nodes belong to the same worksheet, and that worksheet belongs to the same TemplateVersion;
- INHERIT node has no local HEADER ranges and no duplicate local column slots;
- OWN node has no source_node_id, has at least one HEADER range and has a complete local slot-to-HeaderPath binding;
- Header inheritance does not transfer extraction-span ownership; extraction spans remain owned by their actual node.

The database can enforce same-worksheet parent identity with composite self-FK once UNIQUE(worksheet_id,node_id) exists. Existence of required ranges/slots and absence of conflicting child rows needs activation-time trigger validation and resolver checks.

### 12.6 Corrected next-step boundary

The next design artifact must be a table-by-table field and relationship contract for:
- existing DB-DES-008 entities and the minimum scoped-key additions above;
- new HeaderDefinition/HeaderPath entities required by DB-DES-014;
- new RowAxis entities required by DB-DES-014;
- StandardVersion/TemplateVersion binding;
- controlled Metric/Dimension/Measurement catalogs;
- SemanticMappingRule, normalized outputs, approvals and lifecycle events.

Only after that contract is reconciled should SQLAlchemy ORM design begin. No existing table definition, ORM, migration, trigger, runtime code, catalog or operational DB was changed by this reconciliation.
