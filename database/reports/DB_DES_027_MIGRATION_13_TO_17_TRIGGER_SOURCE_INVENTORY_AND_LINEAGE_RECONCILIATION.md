# DB-DES-027 — Migration 13–17 Trigger Source Inventory and Lineage Reconciliation

**Status:** Design/source audit only  
**Date:** 2026-12-09  
**Authority:** Read-only inspection of `src/migrations/runner.py` at Git blob `d131ab913d2e88dfed4eae95479ed54715d0c9d2`.  
**Related:** DB-DES-024, DB-DES-025, DB-DES-026.

## 1. Purpose and scope

This addendum inventories the actual trigger DDL and replacement behavior in the migration functions used by the two supported migration lineages. It resolves the DB-DES-026 requirement to inspect the exact source for physical Migration 16 and prevents the phrase “Migrations 13–17” from being interpreted as one common sequence across both lineages.

This is a source-level inventory, not a live-database inventory. No SQLite database was opened, no `sqlite_master` query was run, and no trigger existence or drift was asserted for any operational database.

## 2. Physical version mapping — two distinct lineages

The runner defines two migration lists:

| Logical operation | Clean-install physical version/name | Legacy-v9 recovery physical version/name |
|---|---|---|
| Template catalog creation | 13 `company_report_template_catalog` | 14 `company_report_template_catalog_after_legacy_v9` |
| Catalog guard hardening | 14 `template_catalog_guard_hardening` | 15 `template_catalog_guard_hardening_after_legacy_v9` |
| Catalog mutation hardening | 15 `template_catalog_mutation_hardening` | 16 `template_catalog_mutation_hardening_after_legacy_v9` |
| Canonical value-conversion policy | 16 `canonical_value_conversion_policy` | 17 `canonical_value_conversion_policy_after_legacy_v9` |
| Shared BANK template scope | 17 `shared_bank_template_scope` | 18 `shared_bank_template_scope_after_legacy_v9` |

The two lists call the same Python functions for corresponding logical operations, but physical version numbers and recorded names differ. Therefore:

- “Migration 16” means **value-conversion policy** on clean-install lineage.
- “Migration 16” means **template catalog mutation hardening** on legacy-v9 recovery lineage.
- Any future migration plan, audit evidence, incident record, or schema-history validator must identify both lineage and exact recorded migration name, not just the integer version.
- The DB-DES-026 continuation decision remains: clean lineage next physical version 18; legacy-v9 lineage next physical version 19.

Source: `_migration_list()` lines 1102–1124 and `_legacy_v9_recovery_migration_list()` lines 1125–1140.

## 3. Trigger inventory by logical operation

### 3.1 Template catalog creation

Function: `_apply_company_report_template_catalog`, lines 403–572.  
Physical mapping: clean v13; legacy-v9 v14.

The function creates the catalog tables and the following trigger families:

| Trigger name(s) | Table | Events | Guard purpose |
|---|---|---|---|
| `trg_canonical_report_type_insert`, `trg_canonical_report_type_update` | `canonical_reports` | BEFORE INSERT/UPDATE | Reject unsupported report_type_id unless present in canonical_report_types. |
| `trg_template_identity_immutable`, `trg_template_identity_delete_guard` | `company_table_template` | BEFORE UPDATE/DELETE | Freeze template root identity. |
| `trg_canonical_report_type_delete_guard`, `trg_canonical_report_type_update_guard` | `canonical_report_types` | BEFORE DELETE/UPDATE | Freeze report-type catalog rows. |
| `trg_template_version_delete_guard` | `company_table_template_version` | BEFORE DELETE | Prevent version deletion. |
| `trg_template_version_immutable` | `company_table_template_version` | BEFORE UPDATE | Freeze version identity/hash/creation fields and approved/retired audit fields. |
| `trg_template_version_lifecycle_transition` | `company_table_template_version` | BEFORE UPDATE | Permit only DRAFT→APPROVED, DRAFT→RETIRED, APPROVED→RETIRED. |
| `trg_template_version_approval_guard` | `company_table_template_version` | BEFORE UPDATE | Require active, correctly scoped template approval and matching identity/hash on DRAFT→APPROVED. |
| `trg_template_supersedes_insert_guard` | `company_table_template_version` | BEFORE INSERT | Enforce sequential version number and valid prior non-draft superseded version. |
| `trg_template_node_parent_insert`, `trg_template_node_parent_update` | `template_layout_node` | BEFORE INSERT/UPDATE | Parent must be a containing TABLE node in same worksheet/version; child must be SUBTABLE. |
| `trg_template_header_binding_insert`, `trg_template_header_binding_update` | `template_header_binding` | BEFORE INSERT/UPDATE | INHERIT binding must point to the actual parent TABLE and must not define local HEADER range or local slots. |
| `trg_template_node_range_no_local_inherited_insert/update` | `template_node_range` | BEFORE INSERT/UPDATE | A node with INHERIT binding cannot add a local HEADER range. |
| `trg_template_column_slot_no_local_inherited_insert/update` | `template_column_slot` | BEFORE INSERT/UPDATE | A node with INHERIT binding cannot add local column slots. |
| `trg_{table}_draft_only_{insert,update,delete}` | Seven tables below | BEFORE INSERT/UPDATE/DELETE | Layout rows are mutable only while the owning template version is DRAFT. |

The seven draft-only table expansions are:
- `template_worksheet`
- `template_layout_node`
- `template_node_range`
- `template_header_binding`
- `template_header_cell`
- `template_column_slot`
- `template_extraction_span`

The draft-only trigger looks up the owning TemplateVersion directly for Worksheet/LayoutNode, and through LayoutNode for the remaining node-owned records. UPDATE checks both OLD and NEW ownership; DELETE checks OLD ownership.

**Dependency graph:** canonical report-type and approval/identity guards depend on their canonical catalog/identity/company tables. Template version lifecycle/approval/supersession guards depend on the template root, version table, canonical approvals, companies and active company identity binding. Layout guards depend on Worksheet, LayoutNode, NodeRange, HeaderBinding and ColumnSlot relationships. Draft-only guards cover all seven persisted layout tables.

### 3.2 Catalog guard hardening

Function: `_apply_template_catalog_guard_hardening`, lines 573–670.  
Physical mapping: clean v14; legacy-v9 v15.

Behavior:
- Explicitly drops and recreates `trg_template_version_immutable` so existing installations receive the retired-version audit-field protection.
- Reissues the parent, header inheritance and no-local-inherited guards with `IF NOT EXISTS`; these are idempotent definitions, not replacements when the same trigger name already exists.
- Adds the following trigger names:
  - `trg_template_parent_bounds_update` — BEFORE UPDATE on `template_layout_node`; prevents shrinking/moving a TABLE boundary so existing SUBTABLE children fall outside it.
  - `trg_template_span_no_overlap_insert` and `trg_template_span_no_overlap_update` — BEFORE INSERT/UPDATE on `template_extraction_span`; prevent overlapping row spans for the same node and source column.
  - `trg_template_span_body_insert` and `trg_template_span_body_update` — BEFORE INSERT/UPDATE on `template_extraction_span`; require the span to fit a BODY range.
  - `trg_template_span_slot_insert` and `trg_template_span_slot_update` — BEFORE INSERT/UPDATE on `template_extraction_span`; require a matching column slot, resolving inherited slots through the parent node.

The span guards depend on ExtractionSpan, NodeRange, HeaderBinding, LayoutNode and ColumnSlot. The body/slot guards validate the ownership graph at write time; they do not create HeaderPath or RowAxis semantic identities.

### 3.3 Catalog mutation hardening

Function: `_apply_template_catalog_mutation_hardening`, lines 671–758.  
Physical mapping: clean v15; legacy-v9 v16.

Creates eight triggers:

| Trigger | Table / events | Guard purpose |
|---|---|---|
| `trg_template_span_cross_node_insert`, `trg_template_span_cross_node_update` | ExtractionSpan BEFORE INSERT/UPDATE | Prevent overlapping spans in different nodes of the same worksheet and template version for the same source column. |
| `trg_template_body_range_update_guard` | NodeRange BEFORE UPDATE | Do not alter/remove a BODY range if persisted spans would become uncovered, unless another BODY range still covers them. |
| `trg_template_body_range_delete_guard` | NodeRange BEFORE DELETE | Do not delete the last BODY range covering a persisted span. |
| `trg_template_slot_span_update_guard` | ColumnSlot BEFORE UPDATE | Preserve a slot required by a local or inherited extraction span. |
| `trg_template_slot_span_delete_guard` | ColumnSlot BEFORE DELETE | Preserve a slot required by a local or inherited extraction span. |
| `trg_template_header_binding_update_guard` | HeaderBinding BEFORE UPDATE | A binding-mode/source change must leave every persisted span with a valid local or inherited slot. |
| `trg_template_header_binding_delete_guard` | HeaderBinding BEFORE DELETE | Do not remove a binding while spans still depend on it. |

This migration is not merely a second copy of the insertion guards: it protects existing extraction ownership against later mutations to ranges, slots and bindings. It is a required dependency for any future rebuild or replacement of those tables/triggers.

### 3.4 Canonical value-conversion policy

Function: `_apply_canonical_value_conversion_policy`, lines 1067–1101.  
Physical mapping: clean v16; legacy-v9 v17.

Creates two triggers:
- `trg_canonical_fact_conversion_policy_insert`
- `trg_canonical_fact_conversion_policy_update`

Both are BEFORE triggers on `canonical_financial_facts`. They require a matching row in `financial_metrics` and enforce:
- `CURRENCY_IRR` → `BANK_MONETARY_MILLION_RIAL_TO_RIAL_V1`
- allowed non-monetary types (`PER_SHARE_IRR`, `PERCENTAGE`, `SHARES`, `SHARE_COUNT`, `COUNT`, `TRADE_COUNT`) → `BANK_NON_MONETARY_NO_SCALE_V1`

Historical rows are intentionally left NULL; the function does not backfill or rewrite them. This trigger family is unrelated to Template Catalog ownership and must not be accidentally omitted when planning the clean-lineage v16 equivalent.

### 3.5 Shared BANK template scope

Function: `_apply_shared_bank_template_scope`, lines 759–915.  
Physical mapping: clean v17; legacy-v9 v18.

This migration rebuilds `company_table_template` to support COMPANY and INDUSTRY/BANK scope while retaining the stable table name and existing child references. It:
1. disables foreign-key enforcement on the raw SQLite connection before beginning the rebuild transaction;
2. captures the pre-existing `foreign_key_check` violation set;
3. drops `trg_template_version_approval_guard` before rebuilding the referenced root;
4. creates/copies/swaps the root table and installs partial unique indexes for company and industry scope;
5. drops and recreates:
   - `trg_template_identity_immutable`
   - `trg_template_identity_delete_guard`
   - `trg_template_version_approval_guard`
6. compares post-rebuild FK violations with the prior set and fails if new violations appear; then restores the original foreign-key setting.

The recreated approval guard has two valid scope branches: COMPANY scope uses the active company identity binding; INDUSTRY scope requires the matching active industry identity binding and active industry approval. This is a semantic change from the company-only approval predicate in the catalog-creation migration.

**Rebuild dependency:** the approval trigger directly references the root table being rebuilt. It must be dropped before the root is dropped and recreated only after the replacement table and scope constraints/indexes exist. The function preserves existing child table names and does not rebuild the child tables.

## 4. Replacement and ordering matrix

| Trigger family | First introduced | Later action | Future rebuild implication |
|---|---|---|---|
| Template root identity guards | Catalog creation | Dropped/recreated in shared-scope migration | Preserve exact final definitions from shared-scope migration, not only initial definitions. |
| Template version immutability | Catalog creation | Explicit drop/recreate in guard hardening | Preserve the hardened definition including retired audit fields. |
| Template approval guard | Catalog creation | Dropped before root rebuild, recreated with COMPANY/INDUSTRY branches | Preserve the final shared-scope definition and install only after root replacement. |
| Parent/header inheritance guards | Catalog creation | Reissued with IF NOT EXISTS in hardening | Existing same-name triggers are not replaced by IF NOT EXISTS; source history matters. |
| Span bounds/overlap/body/slot guards | Guard hardening | No later replacement in current runner | Must remain attached to their source tables and be recreated after any table rebuild. |
| Cross-node span and mutation guards | Mutation hardening | No later replacement in current runner | Must be preserved; they protect already-persisted spans against destructive edits. |
| Canonical conversion policy guards | Clean v16 / legacy v17 | No later replacement in current runner | Preserve independently of Template Catalog rebuilds. |

## 5. Important source-level findings and design constraints

1. **Migration 16 ambiguity is resolved:** its function is lineage-dependent. The clean-install physical v16 is the canonical value-conversion policy; the legacy-v9 physical v16 is template mutation hardening. A document or runbook that says only “Migration 16” is incomplete.
2. **The migration list is not a single shared sequence:** template mutation hardening, conversion policy and shared BANK scope shift by one physical version between lineages.
3. **IF NOT EXISTS is not a trigger replacement mechanism:** in Migration 14, most reissued trigger statements will not change an already-existing trigger body. Only the explicit DROP + CREATE for `trg_template_version_immutable` guarantees replacement.
4. **Migration 17's root rebuild has a deliberate trigger dependency:** `trg_template_version_approval_guard` must be removed before dropping `company_table_template`; the final guard must be recreated after the scope-aware root exists.
5. **Migration 15 protects persisted extraction state:** any future rebuild of NodeRange, ColumnSlot, HeaderBinding or ExtractionSpan must inventory both creation-time and mutation-time guards. Preserving only Migration 13/14 triggers is insufficient.
6. **Source inventory is not live inventory:** this audit establishes which DDL the runner intends to issue. It does not establish whether a particular database has every trigger, whether a trigger was manually changed, or whether a partially applied historical migration left drift.
7. **Migration atomicity remains an open runner concern:** the runner currently calls `migration.apply(engine)` and records `schema_migrations` in a separate transaction. The internal transaction used by some migration functions does not make the history insert atomic with the migration. DB-DES-026's hard-stop/recovery design remains applicable.

## 6. Implications for the future Semantic Mapping migration

Before any ORM or Migration implementation is authorized:

- Capture the exact trigger SQL from the target database's `sqlite_master` during a read-only preflight and compare it with the source-defined expected definitions; report missing, extra and divergent triggers separately.
- Record trigger dependencies by table and referenced tables/columns before rebuilding `template_header_binding` or `template_column_slot`.
- Recreate triggers only after all referenced tables, columns, indexes and candidate keys exist.
- Preserve the final post-lineage definitions, not simply the earliest definition with a matching name.
- Keep clean and legacy lineage migration identity explicit in every migration plan and acceptance case.
- Include tests for trigger existence, behavior, replacement semantics, and protection of already-persisted ExtractionSpan records. These are future acceptance requirements; no tests were run for this source audit.

## 7. Non-actions and status

- No ORM/model, migration, trigger, runtime, test, seed, approval, source workbook, or operational database was changed.
- No test, script, application, migration, or database command was executed.
- Stage 7 files and work remain outside this task.
- Task 033 remains 6/8 (75%); overall weighted Database progress remains 65%. This source audit does not satisfy the outstanding approved-workbook matching or acceptance evidence.
- DB-DES-027 is a design/source-audit addendum only and does not authorize implementation.

## 8. Source locations

- `src/migrations/runner.py`:
  - `_apply_company_report_template_catalog`: lines 403–572
  - `_apply_template_catalog_guard_hardening`: lines 573–670
  - `_apply_template_catalog_mutation_hardening`: lines 671–758
  - `_apply_shared_bank_template_scope`: lines 759–915
  - `_apply_canonical_value_conversion_policy`: lines 1067–1101
  - `_migration_list`: lines 1102–1124
  - `_legacy_v9_recovery_migration_list`: lines 1125–1140
