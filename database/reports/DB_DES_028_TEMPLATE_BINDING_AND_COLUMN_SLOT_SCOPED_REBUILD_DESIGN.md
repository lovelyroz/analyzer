# DB-DES-028 — TemplateHeaderBinding and TemplateColumnSlot Scoped Rebuild Design

**Status:** Design-only; implementation not authorized  
**Date:** 2026-12-09  
**Sources:** `src/models/template_catalog.py` blob `4b4dad9da98c772ee8f483c8565fbd326ef64c06`; `src/migrations/runner.py` blob `d131ab913d2e88dfed4eae95479ed54715d0c9d2`; DB-DES-021, DB-DES-022, DB-DES-026, DB-DES-027.

## 1. Decision and scope

This document defines the smallest defensible ORM/schema delta for adding explicit worksheet ownership to `TemplateHeaderBinding` and `TemplateColumnSlot`, plus a SQLite forward-rebuild design that preserves the current template-catalog invariants.

In scope:
- Add `worksheet_id` to both tables and enforce exact same-worksheet ownership with composite foreign keys.
- Preserve existing node-scoped uniqueness and all existing semantic behavior.
- Add the candidate keys needed by the composite relationships.
- Preserve/reinstall every trigger attached to or dependent on these tables.
- Define deterministic backfill, preflight, rebuild, verification and recovery requirements.

Out of scope:
- Rebuilding `TemplateLayoutNode`, `TemplateNodeRange`, `TemplateHeaderCell` or `TemplateExtractionSpan`.
- Implementing HeaderDefinition/HeaderPath/RowAxis or semantic mapping tables.
- Changing extraction rules, OWN/INHERIT behavior, approved template data, or the shared BANK template catalog.
- Any actual ORM edit, migration, DDL, test, seed, approval or database operation.

## 2. Current ORM facts confirmed from source

### 2.1 TemplateLayoutNode

Current model already contains:
- `worksheet_id` and `template_version_id`;
- composite FK `(worksheet_id,template_version_id)` → `template_worksheet(worksheet_id,template_version_id)`;
- same-worksheet parent FK `(parent_node_id,worksheet_id)` → `template_layout_node(node_id,worksheet_id)`;
- candidate key `UNIQUE(node_id,worksheet_id)`.

It does **not** currently declare the reversed candidate key `UNIQUE(worksheet_id,node_id)`. The target DB-DES-021 composite FK notation uses that order. To avoid rebuilding LayoutNode, the forward change should add a non-destructive unique index/constraint on `(worksheet_id,node_id)`; do not remove or rewrite its existing unique key.

### 2.2 TemplateHeaderBinding

Current columns:
- `node_id` — primary key and single-column FK to LayoutNode.node_id;
- `binding_mode`, `source_node_id` — single-column FK to LayoutNode.node_id;
- `definition_version`.

Current checks enforce OWN ⇒ NULL source, INHERIT ⇒ non-NULL source, and positive optional definition_version. There is no `worksheet_id` and no same-worksheet composite FK for either owner or source node.

### 2.3 TemplateColumnSlot

Current columns:
- `column_slot_id` — integer primary key;
- `node_id` — single-column FK to LayoutNode.node_id;
- `slot_code`, `ordinal`, `source_column_index`, `column_role`, legacy optional `header_path_key`.

Current unique keys are node-scoped: (node_id,slot_code), (node_id,ordinal), (node_id,source_column_index). There is no `worksheet_id`, composite owner FK, or exact composite candidate key for the future ColumnSlotHeaderPath relation.

## 3. Target ORM contract

### 3.1 TemplateHeaderBinding

Retain:
- `node_id` as the primary key;
- `binding_mode`, `source_node_id`, `definition_version`;
- all current CHECK semantics.

Add:
- `worksheet_id INTEGER NOT NULL`;
- candidate key `UNIQUE(worksheet_id,node_id)`;
- composite FK `(worksheet_id,node_id)` → `template_layout_node(worksheet_id,node_id)`;
- composite FK `(worksheet_id,source_node_id)` → `template_layout_node(worksheet_id,node_id)`.

The second composite FK naturally permits OWN rows with NULL source_node_id under SQLite composite-FK NULL semantics; INHERIT rows must have a non-NULL source due to the existing CHECK. The existing direct-parent trigger remains required: same-worksheet membership alone does not prove that source_node_id equals the child's actual parent_node_id.

Replace the redundant single-column node/source FKs with the composite FKs in the target ORM declaration rather than keeping duplicate FK paths, provided the migration preserves equivalent RESTRICT behavior. Do not change the PK or binding-mode vocabulary.

### 3.2 TemplateColumnSlot

Retain:
- `column_slot_id` primary key;
- all current slot attributes and checks;
- all existing node-scoped unique constraints;
- `header_path_key` as legacy compatibility evidence only, not authoritative HeaderPath identity.

Add:
- `worksheet_id INTEGER NOT NULL`;
- composite FK `(worksheet_id,node_id)` → `template_layout_node(worksheet_id,node_id)`;
- candidate key `UNIQUE(worksheet_id,node_id,column_slot_id)` for the future ColumnSlotHeaderPath composite FK.

Replace the single-column node FK with the composite owner FK in the target ORM declaration, retaining ON DELETE RESTRICT semantics. Do not change slot_code, ordinal, source-column uniqueness, or role semantics.

### 3.3 TemplateLayoutNode candidate key

Add a second candidate key `UNIQUE(worksheet_id,node_id)` (or an equivalent unique index with the same ordered columns). The existing `UNIQUE(node_id,worksheet_id)` is not the declared parent key order in DB-DES-021. Keep the existing key to avoid an unrelated compatibility change. This addition is index-only and does not require rebuilding LayoutNode.

### 3.4 Explicitly unchanged tables

- TemplateWorksheet remains the authoritative TemplateVersion owner.
- TemplateLayoutNode retains its existing `template_version_id` transitional constrained-scope column and its current composite FK; no duplicate ownership redesign is part of this task.
- TemplateNodeRange, TemplateHeaderCell and TemplateExtractionSpan do not gain worksheet_id. Their node ownership remains authoritative through LayoutNode.
- Preserve EXCLUSION and TITLE_SEARCH range roles.
- No semantic meaning is inferred from `header_path_key`, raw header text, cell coordinates, or row numbers.

## 4. Deterministic data backfill and preflight

The new worksheet_id is derivable only from the owning LayoutNode. It must never be guessed from version, workbook, or adjacent records.

Required read-only preflight checks before rebuild:

1. Both target tables and `template_layout_node` exist with the expected columns.
2. Every HeaderBinding.node_id joins exactly one LayoutNode.
3. Every non-NULL HeaderBinding.source_node_id joins exactly one LayoutNode.
4. For every INHERIT binding:
   - owner node is SUBTABLE;
   - source node is its direct parent;
   - source node is TABLE;
   - owner and source share worksheet_id and template_version_id.
5. For every OWN binding, source_node_id is NULL.
6. Every ColumnSlot.node_id joins exactly one LayoutNode.
7. No existing duplicate would violate the target candidate keys.
8. Every existing ExtractionSpan still resolves a slot according to the current OWN/INHERIT rules; record counts and exact key sets before the rebuild.
9. Record all current indexes, table SQL, trigger SQL, foreign-key definitions and PRAGMA foreign_keys state.
10. Capture the complete pre-existing `PRAGMA foreign_key_check` result set; unrelated historic violations are baseline evidence and must not be silently “fixed” by this migration.

Backfill expressions:
- HeaderBinding.worksheet_id = LayoutNode.worksheet_id joined on HeaderBinding.node_id.
- ColumnSlot.worksheet_id = LayoutNode.worksheet_id joined on ColumnSlot.node_id.

The preflight must fail closed if any join is missing/ambiguous, any INHERIT source is not the direct parent, or a target uniqueness conflict exists. Do not populate a fabricated worksheet_id or quarantine invalid rows.

## 5. SQLite rebuild order and object dependency manifest

Both target tables require rebuilds to add a NOT NULL column and composite constraints. A table-rebuild utility must be designed and separately reviewed; do not assume the existing specialized helpers are generic.

### 5.1 Trigger inventory attached to the rebuilt tables

**On `template_header_binding`:**
- `trg_template_header_binding_insert`
- `trg_template_header_binding_update`
- `trg_template_header_binding_update_guard`
- `trg_template_header_binding_delete_guard`
- `trg_template_header_binding_draft_only_insert`
- `trg_template_header_binding_draft_only_update`
- `trg_template_header_binding_draft_only_delete`

**On `template_column_slot`:**
- `trg_template_column_slot_no_local_inherited_insert`
- `trg_template_column_slot_no_local_inherited_update`
- `trg_template_slot_span_update_guard`
- `trg_template_slot_span_delete_guard`
- `trg_template_column_slot_draft_only_insert`
- `trg_template_column_slot_draft_only_update`
- `trg_template_column_slot_draft_only_delete`

### 5.2 Triggers on other tables that depend on the rebuilt tables

These must also be dropped before a rebuild if SQLite could otherwise retain a trigger body referencing a temporarily absent/replaced table, then recreated from the exact final source definitions:

- `trg_template_node_range_no_local_inherited_insert`
- `trg_template_node_range_no_local_inherited_update`
- `trg_template_span_slot_insert`
- `trg_template_span_slot_update`

The first pair reads HeaderBinding. The span-slot pair reads both HeaderBinding and ColumnSlot. Preserve their existing error codes and semantic predicates.

### 5.3 Dependency edges

- HeaderBinding → LayoutNode (owner and source node).
- ColumnSlot → LayoutNode (owner node).
- HeaderBinding → NodeRange (OWN/INHERIT local-header prohibition is checked by trigger).
- HeaderBinding → ColumnSlot (INHERIT cannot own local slots; span resolution uses local or parent slots).
- ExtractionSpan → HeaderBinding and ColumnSlot (slot resolution and mutation protection).
- NodeRange → HeaderBinding (no local HEADER range on an INHERIT node).
- Draft-only triggers → LayoutNode → TemplateVersion lifecycle state.

The existing span-overlap, span-body, cross-node overlap, body-range mutation, parent-bound and TemplateVersion immutability guards do not directly depend on the added worksheet_id column. They must nevertheless be included in the full before/after trigger inventory and shown unchanged after migration.

## 6. Required forward-rebuild sequence

1. Select the exact migration lineage and physical migration number/name. Clean-install continues after v17; legacy-v9 continues after v18. Never identify the operation by integer alone.
2. Acquire exclusive write intent and run the complete preflight before changing schema.
3. Save exact source SQL for both target tables, all indexes and all triggers, including dependent triggers listed above.
4. Record FK enforcement state. Disable `PRAGMA foreign_keys` outside any active transaction on the same raw connection; verify the setting actually changed before beginning the rebuild transaction.
5. Begin one explicit `BEGIN IMMEDIATE` transaction.
6. Drop the attached and cross-table dependent triggers listed in §5. Do not drop unrelated template/version/approval guards.
7. Create replacement HeaderBinding and ColumnSlot tables with final columns, checks, composite FKs, candidate keys and original PK/unique semantics.
8. Copy rows using the deterministic LayoutNode worksheet_id join. Verify copied row counts and exact original PK/key sets before swapping.
9. Swap replacement tables into the original names. Preserve AUTOINCREMENT behavior where applicable, declared types, NOT NULL/default behavior, CHECK constraints, FK actions, collations and all existing node-scoped unique keys.
10. Create the LayoutNode ordered candidate unique index and all target indexes.
11. Recreate all dropped triggers using the final authoritative SQL. Reissue triggers only after every referenced table/column/index exists.
12. Verify exact table SQL/columns/FKs/indexes, trigger SQL/name set, row counts and PK/key equality; verify every INHERIT binding and every persisted ExtractionSpan resolves as before.
13. Run `PRAGMA foreign_key_check` and require that the post-rebuild violation set is exactly equal to the captured baseline set; no new violation is permitted.
14. Commit schema, copied data, indexes, triggers, postconditions and migration-history identity atomically where SQLite transaction behavior permits.
15. Restore the original FK setting after transaction completion, verify it, close/reopen a connection, and repeat read-only schema/history/FK checks.

If the current runner cannot atomically record migration history with schema changes, this migration must not bypass the DB-DES-026 runner-recovery gate. A schema-applied/history-missing state is a hard stop; never blindly rerun or manually insert a history row.

## 7. Trigger SQL compatibility requirements

The existing trigger predicates use node IDs and joins to LayoutNode. They must retain their current semantic checks:
- INHERIT source is the direct parent TABLE of a SUBTABLE;
- INHERIT nodes cannot own local HEADER ranges or local ColumnSlots;
- spans must resolve a slot on the owner node for OWN, or on the parent source node for INHERIT;
- existing spans prevent destructive slot/binding changes unless a valid replacement slot remains;
- template layout rows remain mutable only while the owning TemplateVersion is DRAFT.

The new composite FKs provide database-level same-worksheet referential integrity. The existing direct-parent and slot-resolution triggers remain necessary; they are not replaced by the FKs. A follow-up trigger hardening may add explicit worksheet equality predicates for defense in depth, but must be treated as a deliberate trigger revision with lineage-specific replacement semantics, not an incidental text edit during table rebuild.

## 8. Acceptance matrix for a future implementation

| Area | Required evidence |
|---|---|
| Lineage | Exact clean/legacy migration name and full ordered history validation. |
| Preflight | Zero ambiguous/missing joins; exact baseline FK violations captured; no target uniqueness conflicts. |
| Backfill | Every new worksheet_id equals the owning LayoutNode.worksheet_id. |
| HeaderBinding FKs | Owner and non-NULL source node are constrained to the same worksheet; INHERIT remains direct-parent only. |
| ColumnSlot FK | Slot owner node is constrained to the declared worksheet. |
| Candidate keys | Exact ordered unique keys exist for LayoutNode, HeaderBinding and ColumnSlot. |
| Data preservation | Exact row count, PK set, prior node-scoped unique-key values and all non-added field values preserved. |
| Trigger preservation | All attached/dependent trigger names and final SQL preserved or explicitly versioned; no accidental loss. |
| Extraction behavior | Every prior span still resolves; overlapping/body/slot/mutation protections remain active. |
| SQLite integrity | No new FK violations; FK PRAGMA restored; successful close/reopen validation. |
| Recovery | Injected interruption cases have deterministic fail-closed behavior; no blind replay after schema/history divergence. |
| Scope | No change to LayoutNode ownership, NodeRange roles, HeaderCell evidence, ExtractionSpan owner, BANK catalog or historical facts. |

## 9. Implementation blockers and non-actions

- Need a read-only preflight against each real database lineage before selecting a copy/swap strategy. This source audit cannot assert current row counts, uniqueness or trigger presence.
- Need a generic/reusable SQLite rebuild primitive or a narrowly specified helper with explicit inbound-FK and trigger handling. Existing specialized rebuild functions are not proven safe for these targets.
- Need runner-level migration-history atomicity/recovery resolution from DB-DES-026.
- This document does not authorize ORM, migration, trigger, runtime, data, test or operational database changes.
- No tests, scripts, migrations, application commands or operational database access were performed.
- Stage 7 remains untouched.
- Task 033 remains 6/8 (75%); weighted Database progress remains 65%.

## 10. Source references

- `src/models/template_catalog.py`: TemplateWorksheet, TemplateLayoutNode, TemplateNodeRange, TemplateHeaderBinding, TemplateHeaderCell, TemplateColumnSlot, TemplateExtractionSpan.
- `src/migrations/runner.py`: `_apply_company_report_template_catalog` (403–572), `_apply_template_catalog_guard_hardening` (573–670), `_apply_template_catalog_mutation_hardening` (671–758), `_migration_list` (1102–1124), `_legacy_v9_recovery_migration_list` (1125–1140).
- DB-DES-021 §§2.5–2.7, 3.1–3.4.
- DB-DES-022 §§4.1–4.2.
- DB-DES-026 §§4–8.
- DB-DES-027 §§3–6.
