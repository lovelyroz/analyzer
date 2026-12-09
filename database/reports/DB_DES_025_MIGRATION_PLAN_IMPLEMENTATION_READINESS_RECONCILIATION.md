# DB-DES-025 — DB-DES-024 Implementation-Readiness Reconciliation

**Date:** 2026-12-09  
**Status:** Design review only. No ORM, migration, trigger, runtime, test, seed, approval, or database changes.  
**Reviewed against:** current `src/migrations/runner.py`, `src/models/template_catalog.py`, `src/models/canonical.py`, `src/models/normalized.py`, `src/models/normalized_provenance.py`, `src/models/report.py`, and DB-DES-020 through DB-DES-024.

## 1. Executive result

DB-DES-024 is directionally sound but is **not yet implementation-ready**. This review found five concrete clarifications that must be incorporated before an ORM/migration implementation plan can be treated as executable:

1. The migration runner's lineage validation is weaker than the exact-sequence validation claimed by DB-DES-024.
2. The two migration lineages have different version numbers for the same later schema steps; the new migration-number allocation needs an explicit dual-lineage mapping.
3. SQLite migration DDL and the `schema_migrations` history insert are not currently one transaction in the runner.
4. The existing template schema already has some composite keys and same-worksheet constraints, while the proposed new `worksheet_id` scoping requires table rebuilds and trigger dependency handling.
5. Scenario authority and legacy provenance cardinality need more precise bridging than the current plan states.

No code was changed and no commands/tests/migrations were executed.

## 2. Exact repository facts

### 2.1 Migration lineages

Current `src/migrations/runner.py` defines:
- clean-install sequence 1–17, ending in `shared_bank_template_scope`;
- legacy-v9 recovery sequence 10–18, ending in `shared_bank_template_scope_after_legacy_v9`;
- migration 9 has two accepted meanings: `canonical_jalali_excel_writer` and `codal_excel_source_metadata`.

The runner checks the migration-9 name and checks recorded names for versions >=10 against the selected lineage. It does **not** currently compare the entire ordered (version,name) history to an exact expected sequence, nor does it explicitly reject every possible gap below the maximum version. It derives current version using MAX(version). A database with an incomplete earlier sequence can therefore require additional validation beyond the current runner behavior.

DB-DES-024's Phase 0 requirement to validate the exact ordered sequence is a desired stronger preflight, not a description of existing runner enforcement.

**Required correction:** before new migrations are authored, specify and test a lineage validator that checks every recorded version/name pair, expected continuity, baseline special cases (including `legacy_baseline`), and the selected v9 branch. It must reject missing versions, duplicate/impossible histories, unexpected rows, mixed names and future versions before any schema write. Do not silently alter existing runner history.

### 2.2 Migration numbering and transaction boundary

The clean path ends at 17; the legacy-v9 path ends at 18. The next migration cannot be assigned a single shared version number without branch-specific semantics or a deliberate migration-lineage unification design.

The runner calls `migration.apply(engine)` and only afterward inserts that migration's row using a separate `engine.begin()`. The apply function's transaction has already completed before the history row is written. A process interruption between those operations can leave schema changes applied without the corresponding migration row. Some current migration functions are designed to be idempotent or use explicit transactions, but that does not make the schema change and history insert atomic as a pair.

**Required correction:** DB-DES-024 must not imply that the current runner atomically commits each migration and its history row. Before implementation, choose one of:
- a runner redesign that executes schema work and history insertion in a single verified transaction where SQLite and the migration's DDL permit it; or
- a documented restart-safe migration protocol with explicit preflight/reconciliation for the schema-applied/history-missing state.

Do not solve this by manually inserting migration rows after failure. Migration numbering must be defined separately for both accepted lineages or by a reviewed common continuation strategy.

### 2.3 Template catalog keys already present

Current `src/models/template_catalog.py` already defines:
- `TemplateWorksheet`: `UNIQUE(worksheet_id, template_version_id)`, plus unique version/ordinal and version/name.
- `TemplateLayoutNode`: composite FK `(worksheet_id, template_version_id)` to Worksheet; composite same-worksheet parent FK; `UNIQUE(node_id, worksheet_id)`.
- `TemplateHeaderBinding`: node_id PK and single-column FKs for node/source node; no worksheet_id.
- `TemplateColumnSlot`: node_id FK and node-scoped unique keys; no worksheet_id.
- `TemplateHeaderCell`, `TemplateNodeRange`, and `TemplateExtractionSpan`: node-scoped child relations.

Therefore, Phase 1 must distinguish existing constraints from missing constraints. It must not re-add existing candidate keys or parent-scope FKs as though absent.

Adding `worksheet_id` to HeaderBinding and ColumnSlot is not an ordinary nullable-column ALTER: the target composite keys require a backfill from the referenced node and a SQLite table rebuild (or an equivalent normalized scoped relation). The same decision must be made explicitly for HeaderCell, NodeRange and ExtractionSpan if the eventual contract requires worksheet-scoped FKs on those children; DB-DES-024 currently does not settle this consistently.

### 2.4 Existing template triggers are part of the schema contract

Migration 13 creates guards for:
- node parent/same-version and bounds;
- OWN/INHERIT binding rules;
- prohibition of local HEADER ranges/slots on INHERIT nodes;
- draft-only mutation across worksheet/node/range/binding/header-cell/slot/extraction-span;
- template version lifecycle and approval.

Migration 14 rebuilds selected guards and adds parent-bounds, span overlap, BODY containment and slot-resolution checks.

Migration 15 adds cross-node extraction-span overlap and mutation guards for BODY ranges, slots and HeaderBinding.

Migration 17 rebuilds `company_table_template` with foreign keys temporarily disabled, drops/recreates triggers that reference the root table, checks newly introduced FK violations against the prior violation set, then restores the connection's original foreign-key setting.

**Required correction:** any Phase 1 rebuild must inventory and preserve the complete trigger set from migrations 13–17, including trigger SQL that references affected tables/columns. The migration must specify replacement trigger creation order and prove there is no committed state where neither old nor new guards protect writes. Trigger names alone are insufficient; capture SQL definitions and dependent table/column references. The transitional `template_layout_node.template_version_id` is used directly by existing triggers, so it cannot be dropped until all such trigger SQL and callers are replaced.

### 2.5 Canonical scenario authority is not yet represented as a concrete field

Current `CanonicalReportVersion` has `scenario_approval_ref`, but no explicit scenario code/value column and no `standard_version_id`. Current `CanonicalFinancialFact` has `scenario` with ACTUAL/FORECAST/PLAN values. DB-DES-019 selected the design that scenario is an approved attribute of ReportVersion and Fact.scenario is only a compatibility mirror.

The current model therefore does not yet contain the authoritative scenario value that the design decision describes; an approval reference alone does not state the normalized scenario value unless a separately specified, immutable approval payload contract supplies it.

**Required correction:** before Phase 5, specify the authoritative ReportVersion scenario representation (e.g. controlled scenario code plus approval reference, or an exact immutable approval-payload contract), its FK/validation, and how historical rows with no recoverable scenario value are classified. Define how new Facts are checked against it and how the old Fact.scenario mirror is handled. Do not infer scenario from approval_ref text.

### 2.6 Provenance cardinality

Current `CanonicalFactProvenance` has a unique FK on `fact_id`, so it permits exactly one provenance row per canonical fact. DB-DES-024 allows either extending this row or using a normalized child relation if one-row cardinality cannot represent the full semantic chain.

**Required correction:** settle the V1 cardinality before DDL design. If one Fact can have multiple contributing source cells, multiple source spans, or more than one semantic structural reference, introduce a child collection (for example FactProvenanceInput/FactSemanticLineage) with explicit ordering/role and immutable references. Keep the current one-row source identity fields as report-level provenance if they remain useful. Do not overload the single row with a JSON list of IDs that should have relational FKs.

## 3. Corrections required in DB-DES-024

The following statements need to be read as conditional rather than established implementation facts:

| DB-DES-024 area | Reconciliation |
|---|---|
| §2 exact lineage validation | Stronger future requirement; current runner only checks v9 branch and post-v9 names. |
| §2 new migration after latest lineage | Must define separate numbering/continuation for clean 17 and legacy 18. |
| §5 atomic migration/history recording | Not true of current runner; schema apply and history insert are separate transactions. |
| §4 Phase 1 candidate keys | Worksheet and LayoutNode composite keys already exist. Add only missing child scope keys. |
| §4 Phase 1 child scope | Decide whether HeaderCell, NodeRange and ExtractionSpan also need explicit worksheet scope. |
| §4 Phase 1/§5 trigger handling | Must preserve/rebuild all migration 13–17 guards and inspect trigger SQL dependencies. |
| §4 Phase 5 scenario | Add an explicit ReportVersion-level authoritative scenario representation or contract. |
| §4 Phase 5 provenance | Decide one-to-many semantic lineage cardinality before table design. |

## 4. SQLite rebuild feasibility and constraints

The repository demonstrates two relevant patterns:
- `_sqlite_rebuild_rate_type_check` rebuilds selected FX tables, but explicitly refuses if another table references the target table and recreates captured index/trigger SQL.
- `_apply_shared_bank_template_scope` rebuilds the template root with `PRAGMA foreign_keys=OFF`, an explicit `BEGIN IMMEDIATE`, trigger removal/recreation, and a before/after FK violation comparison.

These patterns show that SQLite rebuilds are feasible in this repository, but they are specialized procedures—not a generic safe rebuild utility. The second pattern also illustrates why FK violations must be compared rather than simply requiring a globally empty result when legacy databases may already contain unrelated violations.

For each future rebuild, specify:
1. affected parent/child tables and inbound FKs;
2. all indexes, triggers and views referencing the target;
3. whether foreign_keys must be toggled before the transaction begins;
4. exact create/copy/swap order and reserved temporary names;
5. preservation of PKs, AUTOINCREMENT behavior, defaults, CHECKs, collations and FK actions;
6. before/after FK violation comparison and the policy for pre-existing violations;
7. row-count and key-set equality checks;
8. recreation of every index/trigger/view and post-rebuild schema comparison;
9. transaction failure and restart behavior, including migration-history insertion.

Do not assume `PRAGMA foreign_keys=OFF` can be changed after a transaction has started. The connection-level setting must be configured and verified before BEGIN. Do not use `writable_schema`.

## 5. Updated go/no-go gates

Before any implementation authorization, produce a revised DB-DES-024 or a DB-DES-026 addendum that:
- defines exact dual-lineage continuation and full-history validation;
- resolves schema/history transaction recovery;
- enumerates existing versus missing composite keys accurately;
- identifies every affected child table and every dependent trigger;
- specifies ReportVersion scenario authority;
- settles provenance cardinality;
- gives a per-table SQLite rebuild matrix.

Only then can ORM/migration implementation be estimated. A future implementation still requires separate explicit authorization.

## 6. Explicit non-actions

- No ORM or Python source changed.
- No migration, DDL, trigger, schema, or operational database changed.
- No migration/test/application command was run.
- No tests were executed.
- No data, catalog, seed, approval, semantic rule, or backfill was created.
- Stage 7 was not touched.

**Next step:** resolve the six readiness items above in a focused design addendum. Keep implementation blocked until the addendum and per-table rebuild matrix are reviewed.