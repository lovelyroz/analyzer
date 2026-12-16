# DB-DES-028 — Semantic Mapping V1 Implementation Change-Set Estimate

**Date:** 2026-12-16  
**Status:** Technical estimate based on DB-DES-021/024/026 and DB-DES-027; no implementation or migration authorization is exercised by this estimate.  
**Scope:** BANK / PERIODIC_FINANCIAL semantic mapping V1, reusing the existing shared BANK Template Catalog and canonical Fact store.

## 1. Recommendation

Implement the semantic mapping layer additively in the staged order already defined by DB-DES-024, refined by DB-DES-026 and the current-source audit DB-DES-027. Do not put semantic meaning into `TemplateColumnSlot`, do not create a parallel FinancialMetric catalog, and do not seed or approve production values from the Parsian candidate JSON.

The current shared BANK structural catalog is reusable. The implementation gap is the separate, immutable, versioned interpretation standard and its normalized rule graph, followed by Resolver/Admission/Writer integration.

The first new logical migration must be allocated as clean v20 / historical-v9 v21. The exact branch-specific registry and full-history validator are prerequisites, not optional cleanup.

## 2. New relational objects

The DB-DES-021 contract implies 22 new tables/relations in the first complete V1 design:

| Family | New relations | Count |
|---|---|---:|
| HeaderPath | HeaderDefinition, HeaderPath, HeaderPathLevel, ColumnSlotHeaderPath | 4 |
| RowAxis | RowAxisDefinition, RowAxisPath, RowAxisPathLevel, RowAxisObservationBinding | 4 |
| Interpretation and catalogs | InterpretationStandardVersion, Dimension, DimensionValue, MetricDimensionRequirement, MeasurementPolicy | 5 |
| Semantic rule graph | SemanticMappingRule, SemanticMappingMetricOutput, SemanticMappingDimensionOutput, SemanticMappingTemporalOutput, SemanticMappingMeasurementOutput, SemanticMappingValuePolicy, SemanticMappingApproval, SemanticMappingLifecycleEvent | 8 |
| Canonical provenance inputs | CanonicalFactProvenanceInput (one-to-many child of the existing provenance root) | 1 |
| **Total** |  | **22** |

`FinancialMetric` remains the existing catalog and is extended only if the approved contract proves an additive field is required. The current one-row-per-Fact `canonical_fact_provenance` root remains intact; the new child stores multiple normalized source/semantic inputs.

## 3. Existing-table changes

| Existing table | Planned V1 change | Treatment |
|---|---|---|
| `template_header_binding` | Materialize `worksheet_id`; add same-worksheet composite FKs for node and optional source node. | SQLite rebuild, with exact backfill from LayoutNode. |
| `template_column_slot` | Materialize `worksheet_id`; add same-worksheet composite FK to LayoutNode. | SQLite rebuild, with exact backfill from LayoutNode. |
| `template_worksheet`, `template_layout_node` | Retain existing scoped candidate keys and parent constraints. | No rebuild in Phase 1. |
| `template_header_cell`, `template_node_range`, `template_extraction_span` | Keep node-owned; do not add redundant worksheet scope. | No rebuild. |
| `canonical_report_versions` | Add controlled `scenario_code` and exact `interpretation_standard_version_id` binding (phase-specific). | Additive nullable/compatibility path or rebuild only if exact FK contract requires it; classify historical rows LEGACY_UNMAPPED. |
| `canonical_financial_facts` | Keep `scenario` as a compatibility mirror; enforce equality with ReportVersion authority for new writes. Add durable semantic-rule identity only as specified by final provenance contract. | Preserve existing fact identity and all historical values. |
| `canonical_fact_provenance` | Preserve UNIQUE `fact_id` root and existing fields. | No cardinality rewrite. |
| `canonical_dimension_members` | New controlled catalogs and composite DimensionValue ownership are introduced alongside legacy string identities; no automatic rewrite of historical values. | Legacy rows remain legacy/unmapped until explicitly classified. |

## 4. Source-file change estimate

### 4.1 ORM and migration foundation

- New `src/models/semantic_mapping.py`: the 21 semantic/structural/catalog relations excluding the provenance-input child, with explicit composite keys/FKs, lifecycle and immutable-version contracts.
- Extend `src/models/template_catalog.py`: worksheet-scoped ownership on HeaderBinding and ColumnSlot; preserve existing node ownership and legacy compatibility.
- Extend `src/models/canonical.py`: ReportVersion standard/scenario authority, provenance-input root/child linkage as specified, and any required durable rule FK without changing existing Fact uniqueness.
- Extend model registration/bootstrap imports (likely `src/models/__init__.py` and `src/migrations/runner.py`) so metadata and migration preflight see every new table.
- Extend `src/migrations/runner.py`: logical migration registry; exact contiguous-prefix validation for both histories; connection-owned transaction contract; phased SQLite rebuild/additive migrations; trigger preservation and post-migration schema verification.
- Keep existing migrations immutable. New logical steps map to clean v20+ and historical-v9 v21+.

### 4.2 Runtime pipeline

- New `src/ingestion/excel/semantic_resolver.py`: exact-one resolution over InterpretationStandardVersion, consumer-scoped HeaderPath, RowAxisPath, qualifier fingerprint, approved Rule, Metric/Dimension requirements and MeasurementPolicy.
- Extend Excel adapter output/DTOs to carry immutable rule identity and selected semantic outputs; raw labels/coordinates remain evidence, never runtime identity.
- Extend `src/ingestion/canonical_admission.py`: whole-report validation for missing/ambiguous rules, required/optional Dimensions, temporal kind/basis, source/canonical measurement, blank/zero state, duplicate/conflict and cross-table reconciliation policy.
- Extend `src/ingestion/canonical_writer.py`: revalidate approvals and standard/template scope in the write transaction; persist exact Rule revision and normalized provenance inputs atomically with Fact/ReportVersion.
- Do not add a coordinate-specific bypass for T17 or D211. Encode their approved row/header paths and measurement/temporal semantics in the versioned standard.

### 4.3 Test source estimate

Add focused tests for:
- ORM metadata, composite ownership FKs, uniqueness, lifecycle immutability and direct-SQL SQLite guards;
- HeaderPath and RowAxis exact ordered path resolution, direct-parent INHERIT, no duplicate inherited slots;
- exact-one Rule resolution and zero/multiple match rejection;
- DimensionValue ownership and Metric required/optional completeness;
- MeasurementPolicy monetary million-Rial versus EPS/per-share/percent/count and no FX inference;
- YTD-only BANK PERIODIC_FINANCIAL, INSTANT without duration basis, and T17 mixed temporal/value roles;
- D211 monetary FX effect, not exchange rate;
- cross-table SAME_FACT / SUMMARY_DETAIL / RECONCILIATION / RELATED_BUT_DISTINCT non-additive controls;
- provenance root plus multiple ordered inputs and whole-report rollback;
- both migration lineages, exact-prefix validation, interrupted DDL/history state, HeaderBinding/ColumnSlot rebuild preservation, and all final triggers.

Tests are to be added to source only; owner runs them locally. No tests are claimed by this estimate.

## 5. Migration sequence and gates

| Phase | Logical scope | Mandatory exit evidence |
|---|---|---|
| 0 | Read-only lineage/schema/trigger preflight; exact migration registry and transaction contract. | Both exact current lineages recognized; no gaps/mixed history; trigger manifest and preflight inventories complete. |
| 1 | HeaderBinding and ColumnSlot scoped-key rebuilds. | Exact row/key/value preservation; total worksheet backfill; all FKs/indexes/triggers preserved; FK/integrity checks clean on disposable candidates. |
| 2 | HeaderPath and RowAxis relations. | Complete ordered paths, direct-parent inheritance and observation binding; no raw workbook text/coordinate as semantic identity. |
| 3 | InterpretationStandardVersion, Dimension/DimensionValue, MetricDimensionRequirement, MeasurementPolicy. | Versioned scope, approval, ownership and measurement contracts enforced; no catalog seeding from candidate-only data. |
| 4 | SemanticMappingRule and normalized outputs/approval/lifecycle graph. | Immutable approved rules, exact semantic key, required Dimension completeness, exact-one active rule. |
| 5 | ReportVersion/Fact/provenance alignment. | Exact standard/template binding, Scenario authority, one provenance root plus ordered normalized input children; legacy rows classified without fabricated lineage. |
| 6 | Resolver → Adapter → Admission → Writer cutover. | Whole-report fail-closed behavior and independent real workbook acceptance/readback. |
| 7 | Optional tightening/cleanup. | Only after production history and callers are audited; separately approved. |

Do not collapse these phases into one broad migration. Each SQLite rebuild must preserve all existing rows and schema objects, run only against disposable candidates during rehearsal, and have a lineage-specific forward migration.

## 6. Parsian candidate integration boundary

The current 459-cell JSON remains `PROPOSAL_NOT_APPROVED_NOT_EXECUTABLE`. DB-ING-011's 232-cell review plus the D211 correction and the DB-ING-012 temporal crosswalk are evidence reports, not a persisted updated matrix. The current JSON still records 227 partially classified and 232 candidate/unclassified cells; it still has the erroneous D211 measure classification. Do not overwrite it or publish a renamed 459-cell matrix as a workaround for the prior approval block.

The current evidence can support a later draft interpretation standard after a policy-compliant approval path exists:
- 17 structural tables, 15 partitions, 60 exact spans and 459 owned cells;
- 89 blanks preserved;
- million Rial for monetary amounts; non-monetary units retained;
- T17 horizontal field/value layout;
- per-cell period assignments from DB-ING-012 and owner-approved YTD rule;
- known SAME_FACT / SUMMARY_DETAIL / RECONCILIATION relations from DB-ING-011.

It does not approve any canonical Metric/Dimension code, rule, standard version, template lifecycle transition or production ingestion.

## 7. Estimate limits and no-actions

This is a dependency and file-change estimate, not a schedule or percentage-complete claim. Exact migration count depends on SQLite rebuild splitting and the final DDL/trigger dependency graph.

No source code, ORM, migration, trigger, catalog, approval, workbook, database or runtime was changed. No tests or scripts were run. No operational database was opened or modified. No Task status or acceptance percentage was changed.
