# DB-DES-024 — Staged Forward Migration Plan for Semantic Mapping V1

**Date:** 2026-12-09  
**Status:** Design-only migration plan. Not executable migration code and not implementation authorization.  
**Depends on:** DB-DES-020, DB-DES-021, DB-DES-022, DB-DES-023; existing migrations in `src/migrations/runner.py`.  
**Scope:** Additive introduction of the V1 semantic-mapping ownership chain while preserving existing canonical and legacy records.

## 1. Purpose and hard boundary

This plan turns the reconciled logical contract into a safe, forward-only sequence. It is intended to guide a later, separately authorized ORM/migration implementation.

It does **not** authorize:
- editing SQLAlchemy models or migration code;
- executing any migration, DDL, trigger, backfill, or database command;
- opening or modifying an operational database;
- creating metric/dimension catalogs, semantic rules, approvals, or seed rows;
- changing Stage 7 or other non-Database work.

No test, application, migration, or database command was run for this document.

## 2. Baseline and migration-lineage controls

The repository migration runner currently defines a clean-install lineage through migration 17 (`shared_bank_template_scope`) and a legacy-v9 recovery lineage through migration 18 (`shared_bank_template_scope_after_legacy_v9`). Migration 9 has two recognized historical meanings. The runner already refuses unknown or mixed post-v9 histories.

Implementation must preserve that fail-closed behavior:
1. Never renumber, rewrite, or repurpose an applied migration.
2. Never infer a database's lineage from its filename, age, or the local user's previously reported migration count.
3. Preflight must read the actual `schema_migrations` rows and validate the exact ordered (version, name) sequence against one recognized lineage.
4. Unknown migration 9, mixed migration names, gaps, unexpected future versions, or an inconsistent schema fingerprint are hard stops. No automatic repair or migration-history rewrite.
5. New semantic-mapping migrations begin after the latest version of the selected recognized lineage. The implementation must explicitly define the version mapping for both clean-install and legacy-v9 paths; do not assume that one numeric version has the same meaning in both histories.
6. Before any later execution, take a verified, restorable backup and record database path, size, SHA-256, SQLite version, migration rows, and schema inventory. These values are evidence, not permission to modify the operational DB.

## 3. Target architecture and compatibility decisions

The target follows DB-DES-021 and the seven decisions in DB-DES-023:

- Worksheet is the authoritative TemplateVersion owner. Existing `template_layout_node.template_version_id` remains a constrained transitional scope column; it is not a second authority.
- Existing `EXCLUSION` and `TITLE_SEARCH` range roles remain structural extensions, not fact-producing semantic ranges.
- Reuse `financial_metrics` and stable `metric_id` values; extend additively. Do not create a parallel metric catalog.
- Introduce controlled Dimension and DimensionValue catalogs. Existing free-text canonical dimension members remain legacy evidence until owner-reviewed.
- Historical CanonicalReportVersion rows without exact standard/template identity remain `LEGACY_UNMAPPED`; do not invent assignments.
- Historical provenance without exact Rule/HeaderPath/RowAxis lineage remains `LEGACY_UNMAPPED`; do not fabricate lineage.
- Legacy MappingRule/MappingDecision and normalized-fact pipelines remain separate and unchanged.

## 4. Proposed migration phases

The phase labels below are logical phases. They may be split into multiple numbered migrations where SQLite rebuilds, trigger dependencies, or lineage-specific numbering require it. Each migration must be atomic and independently recorded only after successful completion.

### Phase 0 — Read-only preflight and schema inventory

No schema change.

Capture and validate:
- exact migration lineage and current version/name pairs;
- SQLite runtime version and compile options relevant to foreign keys;
- `PRAGMA foreign_keys` on every migration connection;
- all table, index, unique constraint, FK, CHECK and trigger definitions for affected tables;
- row counts and NULL counts for relevant columns;
- duplicate candidate-key groups and orphan references;
- current trigger SQL dependencies on `template_layout_node.template_version_id`;
- existing range-role values;
- canonical report versions with missing/ambiguous template identity;
- canonical facts and provenance rows lacking exact semantic lineage;
- legacy dimension strings and current metric IDs/codes.

**Stop conditions:** unknown migration lineage; FK violations; duplicate rows preventing a required candidate key; orphan or cross-worksheet node references; node/worksheet version mismatch; unsupported range-role values; contradictory canonical identity; missing backup/restore proof; or any inventory query whose result is incomplete/ambiguous. A stop produces a diagnostic report only—never an automatic repair.

### Phase 1 — Template ownership and scoped candidate keys

Reconcile the existing template catalog before adding semantic consumers.

1. Verify `template_worksheet(template_version_id, worksheet_id)` candidate key.
2. Verify `template_layout_node(worksheet_id,node_id)` candidate key.
3. Verify parent-child same-worksheet integrity with a composite self-reference on `(worksheet_id,parent_node_id)`.
4. Verify every existing LayoutNode's compatibility `template_version_id` equals its owning Worksheet's `template_version_id`.
5. Add `worksheet_id` scope to TemplateHeaderBinding and TemplateColumnSlot, then establish composite references to the exact LayoutNode.
6. Establish a candidate key for `(worksheet_id,node_id,column_slot_id)` for downstream slot binding.
7. Keep existing node-level unique constraints and range-role extensions unless a verified compatibility analysis proves a safe additive equivalent.

**SQLite rebuild rule:** if adding NOT NULL columns, composite FKs, or candidate keys cannot be achieved safely with supported ALTER TABLE operations, use an explicit create-copy-validate-swap rebuild. Recreate indexes and triggers only after copied rows pass all checks. Do not use `PRAGMA writable_schema`, disable FK enforcement to conceal violations, or drop legacy triggers before replacement guards are installed.

**Acceptance gate:** all nodes resolve their version through Worksheet; compatibility column equality is total; all header bindings and slots resolve to a node in the same worksheet; all parent references stay within one worksheet; old template catalog behavior remains intact.

### Phase 2 — HeaderPath and RowAxis structural identity

Add the normalized structural relations:
- HeaderDefinition, HeaderPath, HeaderPathLevel, ColumnSlotHeaderPath;
- RowAxisDefinition, RowAxisPath, RowAxisPathLevel, RowAxisObservationBinding.

Create parent candidate keys before child FKs. Enforce owner Worksheet/Node scope, contiguous ordered levels on activation, complete path membership, and one complete HeaderPath per DATA slot in V1. INHERIT nodes resolve the direct parent's definition and must not duplicate local header ranges/slots/path bindings. ExtractionSpan remains owned by the actual extraction node.

Do not backfill semantic paths from raw labels, row numbers, Excel coordinates, or legacy `header_path_key`. Those values may remain evidence for a separately reviewed mapping exercise, not authoritative identity.

**Acceptance gate:** no cross-worksheet or cross-node path binding; no incomplete ACTIVE path; no local structural duplication on INHERIT nodes; no path identity derived solely from raw source text/coordinates.

### Phase 3 — Interpretation and controlled catalogs

Add InterpretationStandardVersion, Dimension, DimensionValue, and MetricDimensionRequirement. Extend the existing `financial_metrics` table in place for the approved lifecycle, measurement-family, and scope fields.

Order:
1. Add additive metric columns and supporting candidate keys without changing existing `metric_id` values or meanings.
2. Add Dimension and DimensionValue with `UNIQUE(dimension_id,value_code)` and `UNIQUE(dimension_id,dimension_value_id)`.
3. Add InterpretationStandardVersion with exact TemplateVersion, industry, report-family and lifecycle scope.
4. Add MetricDimensionRequirement with unique (standard_version_id, metric_id, dimension_id), REQUIRED/OPTIONAL and V1 cardinality constraints.
5. Add approval/scope relations and indexes only after their parent candidate keys exist.

No automatic seed from arbitrary source labels or legacy dimension strings. Catalog entries and approvals require owner-reviewed evidence and are outside this plan's execution.

**Acceptance gate:** every controlled DimensionValue belongs to exactly one Dimension; every requirement references an existing standard, metric and dimension; legacy strings remain untouched and cannot satisfy new required-dimension completeness.

### Phase 4 — MeasurementPolicy and semantic Rule graph

Add MeasurementPolicy, SemanticMappingRule, normalized Rule output relations (Metric, Dimension, Temporal, Measurement, ValuePolicy), SemanticMappingApproval, and append-only SemanticMappingLifecycleEvent.

- Rule identity is a stable rule ID plus positive revision; semantic edits create a new revision.
- Only ACTIVE revisions may resolve new input.
- Activation validates exact standard/template/worksheet/consumer-node/header-slot/HeaderPath/RowAxisPath/qualifier scope and all required metric dimensions.
- MeasurementPolicy is immutable after approval and explicitly records source/canonical unit, currency, basis, scale, conversion kind and rounding policy.
- Monetary canonical values remain million Rial; EPS/per-share and other non-monetary values are not money-scaled; no currency inference.
- Lifecycle events are append-only. REVOKED/RETIRED blocks future resolution but never rewrites historical facts.
- SQLite core has no general SHA-256 function. Do not implement a trigger that claims to verify SHA-256 unless a deterministic extension is guaranteed on every connection. Use canonical normalized representation, Writer verification, and immutable referenced members instead.

**Acceptance gate:** cross-scope Rule references fail; incomplete required dimensions cannot activate; non-ACTIVE rules cannot resolve; approved policy/rule/output mutation is rejected; lifecycle history is append-only; monetary and non-monetary policy combinations are enforced.

### Phase 5 — Canonical ReportVersion, Fact and Provenance bridge

Add the exact standard-version link to CanonicalReportVersion as nullable during compatibility transition. Preserve its existing nullable TemplateVersion link for historical rows; enforce exact standard/template pairing for all new writes after cutover.

Extend CanonicalFactProvenance (or a normalized child relation if one-row cardinality cannot represent the full chain) to reference exact Rule revision and the resolved consumer node, Header slot/path, RowAxisPath and controlled input role.

Classify existing rows:
- missing/ambiguous standard or template identity → `LEGACY_UNMAPPED`;
- provenance lacking exact semantic Rule/structural lineage → `LEGACY_UNMAPPED`;
- legacy DimensionSet members without controlled catalog identity → remain legacy/unmapped.

Do not generate fake rules, approvals, dimensions, header paths, row axes, or provenance links. Do not rewrite existing fact IDs, report-version IDs, dimension-set IDs, or source evidence.

**Acceptance gate:** new canonical writes cannot omit exact approved standard/template and active Rule lineage; legacy rows remain readable and explicitly unmapped; Fact scenario inherits ReportVersion authority and the legacy Fact scenario mirror cannot disagree; revocation does not mutate historical records.

### Phase 6 — Resolver/Admission/Writer cutover

Implement only after the preceding schema phases have been separately reviewed and authorized.

- Resolver returns only exact ACTIVE Rule revisions for the selected standard/template/structural inputs.
- Admission validates required dimensions, cardinality, temporal output and MeasurementPolicy.
- Writer persists the complete canonical ownership chain atomically; any failed reference or output rolls back the entire fact/provenance admission.
- Existing ingestion must remain on its current approved path until the new path is fully accepted.
- New-write cutover is explicit and versioned; no silent mixed semantics.
- Keep historical read compatibility for LEGACY_UNMAPPED rows.

**Acceptance gate:** end-to-end tests prove valid new writes, rejected incomplete/ambiguous writes, atomic rollback, exact provenance lineage, legacy read compatibility and scenario consistency.

### Phase 7 — Optional constraint tightening and later cleanup

Only after a measured preflight proves every retained row satisfies the target:
- consider making standard/template links NOT NULL for a clearly delimited new-write table or partition, if SQLite table semantics permit without excluding legitimate legacy rows;
- otherwise retain nullable historical compatibility with guards that require complete identity for new rows;
- consider removing the transitional LayoutNode version column only in a separate migration after all callers and trigger SQL no longer depend on it;
- consider legacy table retirement only after a separate impact audit and explicit decision.

No cleanup is required for V1 cutover. Avoid coupling optional retirement to the initial semantic-mapping rollout.

## 5. SQLite implementation ordering and transaction rules

1. Enable and verify `PRAGMA foreign_keys=ON` on every connection before transaction work; do not assume a prior connection's setting carries over.
2. Create parent tables and candidate UNIQUE indexes before child composite FKs.
3. For cyclic or deferred ownership, prefer an acyclic schema; where unavoidable, document exact deferred-FK behavior and verify it against the supported SQLite runtime.
4. Create tables/indexes first, copy/rebuild data, validate row counts and all constraints, then create/replace triggers in dependency order. Do not leave a window where writes can bypass both old and new guards.
5. Run `PRAGMA foreign_key_check` and `PRAGMA integrity_check` in the migration validation transaction/connection before recording success.
6. A migration version row is inserted only after schema and data validation succeeds. A failed phase must roll back as one unit; if SQLite DDL transaction behavior prevents full rollback for a specific operation, that limitation must be proven and the migration split into restart-safe idempotent steps before implementation.
7. Triggers enforce cross-row invariants that CHECK/FK cannot express, but application Resolver/Admission remains the primary completeness boundary. Triggers must be deterministic and must not depend on optional SQLite extensions.
8. Preserve old trigger behavior until its replacement is installed and validated; avoid trigger drop/recreate gaps.

## 6. Backfill and classification policy

| Existing data | V1 treatment | Prohibited action |
|---|---|---|
| TemplateLayoutNode version scope | Verify equality with Worksheet; retain constrained compatibility column | Treat duplicated value as independent authority |
| Existing range roles | Preserve HEADER/BODY/FOOTER/EXCLUSION/TITLE_SEARCH; classify extension roles as structural | Delete or rewrite EXCLUSION/TITLE_SEARCH |
| Existing FinancialMetric rows | Preserve IDs/codes; classify scope/lifecycle explicitly | Re-key, duplicate, or silently reinterpret |
| CanonicalDimensionMember strings | Preserve as legacy evidence pending owner review | Auto-create Dimension/DimensionValue |
| CanonicalReportVersion missing exact standard/template | LEGACY_UNMAPPED | Invent standard/template assignment |
| CanonicalFactProvenance missing semantic lineage | LEGACY_UNMAPPED | Fabricate Rule, HeaderPath, RowAxisPath or approval |
| Legacy MappingRule/MappingDecision/Normalized facts | Leave separate and unchanged | Rebrand as SemanticMappingRule or merge implicitly |

Classification must be deterministic, auditable, repeatable, and non-destructive. A classification update must not be represented as a semantic approval.

## 7. Rollback, downgrade and recovery

- The migration chain is forward-only. Do not promise automatic downgrade for a phase that adds semantic data or changes table shape.
- Before execution, require a backup whose restore has been verified on a separate copy.
- On failure, stop at the failed phase; do not manually delete migration rows or patch schema objects to force the runner forward.
- If a migration is not safely reversible, recovery is backup restore to a verified point, followed by corrected forward migration on a restored copy.
- Preserve source DB and backup immutably during recovery; record hashes and migration lineage.
- Never run a rebuild against the only operational copy.
- Any rollback strategy involving SQLite table swap must specify how data, indexes, triggers, FK references and migration history are restored as one coherent state.

## 8. Acceptance test matrix for future implementation

The implementation PR must add focused tests for at least:

1. Migration lineage selection: clean install, recognized legacy-v9 recovery, unknown v9, mixed names, gaps and unexpected version all fail/route correctly.
2. Preflight: duplicate candidate keys, orphan rows, node/worksheet version mismatch and cross-worksheet parent references stop before writes.
3. Scoped keys: HeaderBinding, ColumnSlot and parent node cannot reference a different Worksheet.
4. HeaderPath: incomplete/non-contiguous levels, wrong owner, duplicate child inheritance and non-DATA Rule slot are rejected.
5. RowAxis: wrong consumer scope and duplicate observation binding are rejected; raw row number alone cannot establish identity.
6. Catalogs: DimensionValue cannot point to a different Dimension; duplicate scoped code is rejected; no ingestion auto-seed occurs.
7. Metric requirements: REQUIRED dimension missing, OPTIONAL dimension absent, and cardinality violations behave exactly as specified.
8. MeasurementPolicy: monetary/non-monetary scale mismatch, currency inference and mutation after approval are rejected.
9. Rule lifecycle: only ACTIVE resolves; approved Rule/output mutation fails; revocation blocks future use while historical facts remain unchanged.
10. Canonical bridge: new ReportVersion requires exact standard/template; legacy unmapped versions remain readable; new Fact/Provenance requires exact Rule and structural lineage.
11. Scenario: Fact scenario mirror cannot disagree with ReportVersion authority.
12. Atomicity: failure while writing any semantic output or provenance row leaves no partial Fact.
13. SQLite guards: direct SQL writes cannot bypass scoped FK, immutability, or lifecycle guards.
14. Integrity: `foreign_key_check` is empty and `integrity_check` returns `ok` after every migration phase on representative copies.

No test command is included as executed evidence; this is the future acceptance specification.

## 9. Go/no-go gates

A phase may proceed only when:
- prior phase acceptance is signed off;
- the exact migration lineage is recognized;
- preflight has no unresolved stop condition;
- backup/restore proof exists;
- ORM/DDL diff matches the approved logical contract;
- old and new trigger behavior is continuously covered;
- the migration is atomic or restart-safe by design;
- a test database copy passes the phase's acceptance suite.

Any mismatch pauses the rollout. No automatic inference, silent data repair, forced migration-history update, or production cutover is permitted.

## 10. Explicit non-actions and next step

- No ORM model changed.
- No migration or trigger code created, edited, or executed.
- No database was opened or modified.
- No catalog, seed, approval, mapping rule, or backfill was created.
- No tests or application commands were run.
- Stage 7 was not touched.

**Next Database step:** conduct a design-only review of DB-DES-024 for completeness against the actual current ORM/migration definitions, focusing on exact table names, lineage numbering, trigger dependencies and SQLite rebuild feasibility. Only after that review should a separately authorized implementation plan be considered.

## 11. Current-lineage reconciliation — 2026-12-16

The original §2 baseline was accurate when written but is now stale. The current `src/migrations/runner.py` has advanced:

- Clean-install lineage terminal: v19 `nullable_check_integrity_guards`; next physical version is v20.
- Historical-v9 recovery terminal: v20 `nullable_check_integrity_guards_after_legacy_v9`; next physical version is v21.

Therefore the first new logical semantic-mapping migration must be mapped to clean v20 and historical-v9 v21, not clean v18 / historical-v9 v19 as stated in the original §2. Preserve all prior version/name pairs exactly. This does not authorize implementation or execution.

The current source runner also remains short of the proposed Phase-0 guarantees: it does not validate the full recorded history as an exact contiguous prefix and records the migration ledger row in a transaction separate from `migration.apply(engine)`. These must be resolved in the implementation before any migration run.

See `DB_DES_027_CURRENT_SCHEMA_AND_TRIGGER_SOURCE_AUDIT.md` for the complete current lineages, trigger families, ORM inventory and source-level gap analysis. This addendum supersedes only stale version-allocation facts; all safety boundaries and no-operational-DB rules remain unchanged.
