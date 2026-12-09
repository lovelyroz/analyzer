# DB-DES-022 — ORM Compatibility Audit Against DB-DES-021

## 1. Purpose and boundary

This document records a read-only comparison of the current SQLAlchemy ORM model files on `master` against the logical table/relationship contract in DB-DES-021.

It identifies:
- structures already present and reusable;
- exact missing fields, keys, relationships, and model families;
- places where the current ORM conflicts with the newer logical contract;
- prerequisites that must be reconciled before a safe staged migration plan can be finalized.

This is an audit only. It does not authorize or perform ORM changes, DDL, migrations, triggers, runtime changes, catalog seeding, approvals, or operational database access.

## 2. Inspected source files

- `src/models/template_catalog.py`
- `src/models/normalized.py`
- `src/models/normalized_provenance.py`
- `src/models/report.py`
- `src/models/canonical.py`
- `src/models/entity.py`
- `src/models/period.py`
- `src/models/audit.py`
- `src/models/forecast.py`
- `src/migrations/runner.py`
- DB-DES-020 and DB-DES-021

The migration runner imports the current ORM models and registers existing tables. The catalog schema is currently created in migration 12 through `_apply_company_report_template_catalog`; its forward guard hardening is in migration 13. No migration was executed during this audit.

## 3. Executive result

The current ORM is a partial predecessor to DB-DES-021, not an implementation of its semantic-mapping contract.

Three classes of delta exist:

1. **Existing template catalog requires scoped-key reconciliation.** The base entities exist, but HeaderBinding and ColumnSlot do not carry the worksheet scope needed by the new composite-FK contract. The current LayoutNode also carries a direct `template_version_id`, which conflicts with the DB-DES-020/021 rule that TemplateVersion ownership is derived through Worksheet.
2. **Most semantic structures are absent.** HeaderPath, RowAxis, InterpretationStandardVersion, Dimension/DimensionValue, MetricDimensionRequirement, MeasurementPolicy, SemanticMappingRule and its normalized output/lifecycle relations have no corresponding ORM tables.
3. **Canonical report/fact/provenance structures are incomplete for the new ownership chain.** CanonicalReportVersion has a nullable TemplateVersion link but no InterpretationStandardVersion link; CanonicalFactProvenance does not identify the exact semantic Rule revision or its resolved structural inputs.

No table should be treated as fully compliant merely because a similarly named legacy table exists.

## 4. Table-by-table delta

### 4.1 Existing template catalog

| DB-DES-021 entity | Current ORM state | Exact delta / finding |
|---|---|---|
| CompanyTableTemplateVersion | Present as `CompanyTableTemplateVersion` | Core identity/version/status/approval fields exist. Audit does not establish that every DB-DES-021 immutability and approval-scope requirement is fully represented in ORM; current enforcement is partly in migration triggers. |
| TemplateWorksheet | Present as `TemplateWorksheet` | Required fields and UNIQUE keys on (template_version_id, sample_ordinal), (template_version_id, sample_name), and (worksheet_id, template_version_id) exist. |
| TemplateLayoutNode | Present as `TemplateLayoutNode` | Has worksheet_id, parent_node_id, bounds and UNIQUE(worksheet_id,node_id). **Conflict:** model also stores template_version_id directly and uses a composite FK (worksheet_id, template_version_id) to Worksheet. DB-DES-020/021 instead make Worksheet the single source of TemplateVersion ownership. This must be reconciled before schema design; do not silently drop or preserve the duplicate. |
| TemplateNodeRange | Present as `TemplateNodeRange` | Node FK, ordering, bounds and source_a1_range exist. Current range_role CHECK permits HEADER/BODY/FOOTER/EXCLUSION/TITLE_SEARCH, while DB-DES-021 lists HEADER/BODY/FOOTER for the core contract. Determine whether EXCLUSION/TITLE_SEARCH are legitimate retained extensions or should be modeled separately; do not narrow existing values without data/compatibility review. |
| TemplateHeaderBinding | Present as `TemplateHeaderBinding` | Has node_id, binding_mode, source_node_id and definition_version. Missing worksheet_id and composite same-worksheet FKs for both node and source node. Existing migration triggers enforce direct-parent inheritance and prevent local header/slot duplication, but they do not replace the missing normalized HeaderDefinition/Path relations. |
| TemplateColumnSlot | Present as `TemplateColumnSlot` | Existing node-scoped keys and header_path_key exist. Missing worksheet_id and composite ownership key (worksheet_id,node_id,column_slot_id). header_path_key is only a legacy optional string, not an authoritative HeaderPath relation. |
| TemplateExtractionSpan | Present as `TemplateExtractionSpan` | Node ownership, uniqueness, bounds and BLANK_GRAY_AS_ZERO policy exist. The DB-DES-021 BODY containment and overlap guarantees are not fully represented by ORM constraints; these require trigger/domain enforcement specified in DB-DES-020. |

Additional existing table:
- `TemplateHeaderCell` stores ordered cell coordinates and expected raw text. It is not equivalent to HeaderDefinition/HeaderPath/HeaderPathLevel: raw text and coordinates are not the normalized semantic identity required by DB-DES-014/021.

### 4.2 HeaderPath family

No current ORM table implements any of the following:

- HeaderDefinition
- HeaderPath
- HeaderPathLevel
- ColumnSlotHeaderPath

Required additions include owner Worksheet/Node scoping, immutable definition revision, complete ordered path levels, normalized-label references, and a one-to-one slot-to-complete-path binding for V1. The current `header_path_key` and `TemplateHeaderCell` are insufficient substitutes.

### 4.3 RowAxis family

No current ORM table implements:

- RowAxisDefinition
- RowAxisPath
- RowAxisPathLevel
- RowAxisObservationBinding

The existing raw fact fields (raw item name, source row/column and source section) are source evidence, not a stable normalized row-axis identity. A RowAxis must not be inferred from literal labels, row numbers, or Excel coordinates.

### 4.4 Interpretation and canonical catalogs

| DB-DES-021 entity | Current ORM state | Exact delta / finding |
|---|---|---|
| InterpretationStandardVersion | Absent | No versioned interpretation standard bound to exact TemplateVersion, industry and report family. |
| FinancialMetric | Partial predecessor exists as `FinancialMetric` in `src/models/normalized.py` | Existing `financial_metrics` has metric_code, value_type, flow/stock, sign and industry fields. Missing the complete controlled lifecycle/approval scope and explicit canonical measurement-family contract. Reconcile reuse versus extension; do not create a duplicate metric table without a key strategy. |
| Dimension | Absent | Current `CanonicalDimensionMember.dimension_id` is free text; no controlled Dimension catalog or industry-scoped identity. |
| DimensionValue | Absent | Current `dimension_value_id` is free text; no parent Dimension FK or UNIQUE(dimension_id, dimension_value_id) target. |
| MetricDimensionRequirement | Absent | No standard-version + Metric + Dimension requirement table or REQUIRED/OPTIONAL cardinality contract. |
| MeasurementPolicy | Absent | Current facts carry source_unit/source_currency/source_scale and a nullable value_conversion_policy string. There is no immutable, versioned policy catalog with source and canonical unit/currency/basis/scale and approval scope. |

Current `CanonicalDimensionSet` and `CanonicalDimensionMember` remain useful legacy structures for grouping dimensions, but they do not provide controlled Dimension/DimensionValue catalogs or the required composite FK from each member to its DimensionValue.

### 4.5 Semantic Mapping Rule and outputs

No current ORM relation implements the DB-DES-021 semantic rule model:

- SemanticMappingRule
- SemanticMappingMetricOutput
- SemanticMappingDimensionOutput
- SemanticMappingTemporalOutput
- SemanticMappingMeasurementOutput
- SemanticMappingValuePolicy
- SemanticMappingApproval
- SemanticMappingLifecycleEvent

Legacy `MappingRule` and `MappingDecision` are not equivalent:
- MappingRule is a generic rule_code/rule_version with an is_active flag; it is not scoped to InterpretationStandardVersion, TemplateVersion, Worksheet, consumer node, resolved header slot/path, RowAxisPath and qualifier fingerprint.
- MappingDecision is a raw-fact review/decision record; it is not an immutable semantic mapping rule revision with normalized metric/dimension/temporal/measurement/value outputs.
- No append-only semantic lifecycle event relation or exact approval-to-rule scope exists.

Do not repurpose these legacy tables in place without an explicit compatibility and historical-data plan.

### 4.6 ReportVersion, Fact and Provenance alignment

| Required contract | Current ORM state | Exact delta / finding |
|---|---|---|
| ReportVersion binds exactly one InterpretationStandardVersion | `CanonicalReportVersion` has no standard_version_id | Add a required, scoped standard-version relation in the target design. |
| ReportVersion binds exact TemplateVersion | `template_version_id` exists but is nullable | DB-DES-021 requires exact binding; nullable legacy state needs explicit transition/backfill policy before NOT NULL can be considered. |
| Scenario authority at ReportVersion | `scenario_approval_ref` exists | Useful approval pointer, but the current model does not itself prove exact company/report/standard scope. |
| Fact scenario compatibility mirror | `CanonicalFinancialFact.scenario` exists | It has a value CHECK but no model-level relationship to the ReportVersion scenario approval; enforcement needs a scoped DB/domain guard. |
| Fact identity and DimensionSet | Fact unique key includes report_version_id, period_id, metric_id, dimension_set_id | Identity shape is present, but DimensionSet members are not backed by controlled Dimension/DimensionValue catalogs. |
| Fact measurement provenance | Fact has source unit/currency/scale and nullable conversion-policy code | No FK to immutable MeasurementPolicy and no canonical measurement output binding. |
| Provenance identifies exact Rule revision and structural inputs | `CanonicalFactProvenance` has source artifact, worksheet, coordinate, source token and approval refs | Missing exact Rule/revision, consumer node, resolved header slot/path, RowAxisPath and controlled input role. The current one-row-per-fact provenance shape may remain only if it can carry all required references for the accepted fact. |

Legacy `Report`/`ReportVersion`, `RawFinancialFact`, `NormalizedFinancialFact`, `DerivedFinancialFact`, and `NormalizedFinancialFactInput` remain separate historical/legacy pipelines. They are not substitutes for the canonical semantic-mapping ownership chain and must not be conflated with it.

## 5. Migration and physical-schema observations (read-only)

- Migration 12 creates the current template catalog tables and seeds the two report types.
- The current catalog migration physically adds `canonical_report_versions.template_version_id` if absent, but does not make it NOT NULL or bind an InterpretationStandardVersion.
- Current migration trigger SQL uses `template_layout_node.template_version_id` directly for parent/version checks and draft-only guards. This is evidence that the duplicated version column is part of the existing physical schema contract, not merely an unused ORM convenience.
- Migration 13 hardens existing template guards; it does not introduce HeaderPath, RowAxis, or semantic mapping tables.
- The migration runner currently imports legacy `MappingRule`, `MappingDecision`, and `FinancialMetric` as part of the existing schema. They must be preserved or migrated deliberately.

This audit did not inspect any live/operational database and did not execute migration code. The observations above are about repository model/migration definitions only.

## 6. Blocking reconciliations before a staged migration plan

1. **TemplateVersion ownership conflict:** resolve DB-DES-020/021's Worksheet-derived ownership against the current direct `TemplateLayoutNode.template_version_id`, its composite FK, and migration 12/13 trigger SQL. The target must have one authoritative source of version identity.
2. **Existing range-role compatibility:** decide whether EXCLUSION/TITLE_SEARCH remain valid extension roles alongside the narrower DB-DES-021 core list.
3. **Metric catalog reuse:** specify how existing `financial_metrics` becomes the controlled FinancialMetric contract without duplicating or silently changing existing metric IDs.
4. **Dimension migration:** define controlled Dimension/DimensionValue identities and how existing free-text CanonicalDimensionMember values are classified; no automatic catalog creation from ingestion.
5. **ReportVersion backfill:** define how existing canonical report versions receive an exact InterpretationStandardVersion and non-null TemplateVersion, or remain explicitly legacy/unmapped.
6. **Provenance bridge:** define how existing canonical provenance rows are treated when no exact Rule revision/RowAxis/HeaderPath references exist. Do not fabricate historical mapping lineage.
7. **Legacy pipeline boundary:** specify whether legacy MappingRule/MappingDecision/NormalizedFinancialFact remain untouched, are read-only, or are retired in a separate future decision.

Until these are reconciled, a migration sequence can only be a dependency sketch, not a safe executable migration plan.

## 7. Recommended next step

Prepare a focused reconciliation decision record for items 1–7 above, prioritizing the TemplateVersion ownership conflict and legacy-to-canonical boundaries. After that decision is recorded, produce a staged forward-migration plan with explicit preflight, backfill classification, compatibility period, trigger ordering, rollback constraints, and acceptance tests. Do not implement ORM or migration code until separately authorized.

## 8. Explicit non-actions

- No SQLAlchemy model or runtime code changed.
- No migration or trigger was created, edited, or executed.
- No database was opened or modified.
- No catalog rows, approvals, seeds, or semantic rules were created.
- No tests or application commands were run.
- Stage 7 was not touched.
