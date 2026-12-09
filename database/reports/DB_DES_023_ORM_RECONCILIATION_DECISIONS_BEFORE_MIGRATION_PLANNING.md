# DB-DES-023 — ORM Reconciliation Decisions Before Migration Planning

## 1. Purpose and authority

This decision record resolves the compatibility questions raised by the read-only ORM audit DB-DES-022. It uses the previously delegated technical-design authority for the V1 logical design.

These are **design decisions only**. They do not authorize ORM implementation, DDL, migrations, trigger changes, runtime changes, data backfills, catalog seeding, approvals, or operational database access.

## 2. Reconciliation decisions

### R1 — TemplateVersion ownership on TemplateLayoutNode

**Decision:** Worksheet remains the authoritative owner of TemplateVersion. Retain the existing template_layout_node.template_version_id as a transitional, constrained scope column for compatibility with the current ORM, physical schema, and migration 12/13 trigger SQL. It is not an independent source of truth.

Required invariants:
- (worksheet_id, template_version_id) must reference the exact pair on template_worksheet.
- Every read/resolution of a node's TemplateVersion must derive from its Worksheet or verify equality with the constrained compatibility column.
- Parent and child nodes must share the same Worksheet; the version equality follows from that Worksheet ownership.
- New semantic relations should scope through (worksheet_id,node_id) and InterpretationStandardVersion's exact TemplateVersion, not treat the duplicated node version column as an independent identity.
- Physical removal of the compatibility column is deferred until a separate migration proves all legacy triggers/callers are migrated and no compatibility need remains.

This reconciles the logical single-source-of-truth rule with the existing deployed schema shape without requiring an unsafe immediate rebuild.

### R2 — TemplateNodeRange extension roles

**Decision:** Preserve existing EXCLUSION and TITLE_SEARCH values as structural extension roles. The core semantic mapping contract uses HEADER/BODY/FOOTER; EXCLUSION and TITLE_SEARCH are not semantic data ranges and cannot independently produce facts.

No existing role values are narrowed or rewritten in place. New resolver rules must explicitly distinguish semantic ranges from structural support ranges.

### R3 — FinancialMetric reuse

**Decision:** Reuse the existing financial_metrics table and stable metric_id values as the V1 FinancialMetric catalog. Extend it additively for lifecycle state, canonical measurement family, and exact approval/scope identity as required.

Do not create a second metric table and do not re-key or silently reinterpret existing metrics. Existing metric rows lacking approved semantic scope remain legacy/unapproved for new SemanticMappingRule activation until explicitly classified.

### R4 — Dimension and DimensionValue migration

**Decision:** Create new controlled Dimension and DimensionValue relations. Keep existing canonical_dimension_members.dimension_id and dimension_value_id strings as legacy evidence until explicitly classified.

Rules:
- No automatic catalog creation from ingestion or from arbitrary legacy strings.
- Only owner-reviewed, evidence-backed mappings may populate the controlled catalogs.
- Existing DimensionSet/Member IDs and Fact references remain stable during transition.
- Unresolved legacy members remain legacy/unmapped and cannot satisfy new MetricDimensionRequirement completeness.
- New semantic mapping writes must use controlled DimensionValue references and the mandatory composite FK.

### R5 — ReportVersion standard/template backfill

**Decision:** Do not invent InterpretationStandardVersion or TemplateVersion assignments for historical CanonicalReportVersion rows.

Transition:
- Add the new standard-version relationship as nullable for physical compatibility.
- Classify rows with missing or ambiguous standard/template identity as LEGACY_UNMAPPED.
- New canonical report-version writes after the semantic-mapping cutover must provide one exact approved InterpretationStandardVersion and its exact TemplateVersion.
- A later NOT NULL constraint is permissible only if a verified preflight proves no retained legacy row needs the compatibility state; otherwise the legacy nullable representation remains explicit and guarded.

The existing nullable template_version_id remains historical compatibility, not permission for new unmapped versions.

### R6 — Historical provenance without semantic rule lineage

**Decision:** Preserve existing CanonicalFactProvenance as source evidence. Do not fabricate Rule revision, HeaderPath, RowAxisPath, consumer node, or resolved slot references for historical facts.

Transition:
- Existing provenance without exact semantic lineage is classified LEGACY_UNMAPPED.
- New facts admitted under the semantic-mapping contract must reference the exact ACTIVE Rule revision and the required resolved structural inputs.
- Revoking a Rule does not delete or rewrite historical facts/provenance.
- Any future historical backfill requires a separate evidence-based mapping exercise and approval; no inferred lineage from raw labels, row numbers, or coordinates.

### R7 — Legacy mapping and normalized pipeline boundary

**Decision:** Keep legacy MappingRule, MappingDecision, NormalizedFinancialFact, and related input tables separate and unchanged during V1 SemanticMapping introduction.

They are not repurposed as SemanticMappingRule or its outputs. Any future retirement or bridge from the legacy normalized pipeline requires a separate impact audit and migration decision. The new semantic mapping chain is additive and owns its own versioned rules, outputs, approvals, and lifecycle events.

## 3. Consequences for staged migration planning

The above decisions permit a staged plan to be drafted with these constraints:

1. Introduce controlled catalogs and semantic relations additively; preserve existing primary keys.
2. Introduce standard-version and provenance links with explicit legacy-unmapped classification; do not fake backfills.
3. Enforce new-write requirements at Resolver/Admission/Writer boundaries before tightening physical nullability.
4. Add composite keys/FKs and SQLite guards only after parent candidate keys and legacy compatibility have been verified.
5. Keep historical migrations immutable; use forward-only migrations.
6. Preserve existing input/source facts and all legacy records.
7. No migration may convert unknown legacy dimension strings or missing semantic lineage into invented approvals.

## 4. Acceptance conditions for the next migration-plan document

The staged migration plan must include:
- migration ordering and dependency graph;
- exact target ORM/DDL deltas per table;
- preflight queries and stop conditions for duplicate/orphan/inconsistent rows;
- legacy-unmapped classification and explicit backfill eligibility;
- transactional SQLite rebuild requirements where ALTER TABLE is insufficient;
- FK/trigger creation order and SQLite foreign-key/connection assumptions;
- Writer/Resolver compatibility window and new-write cutover;
- downgrade limitations and backup/restore strategy;
- acceptance tests for composite ownership, required dimensions, immutable rules, measurement scope, scenario consistency and provenance lineage.

## 5. Explicit non-actions

- No SQLAlchemy ORM or runtime code changed.
- No migration or trigger was created, edited, or executed.
- No database was opened or modified.
- No data was backfilled; no catalog, approval, or semantic rule was seeded.
- No tests or application commands were run.
- Stage 7 was not touched.
