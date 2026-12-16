# DB-DES-026 — Semantic Mapping Migration Readiness Addendum

**Date:** 2026-12-09  
**Status:** Design-only addendum; implementation remains blocked and requires separate explicit authorization.  
**Supersedes:** No prior decision is silently superseded. This addendum resolves the open design questions identified by DB-DES-025 and refines DB-DES-024.  
**Reviewed basis:** DB-DES-019 through DB-DES-025; current `src/migrations/runner.py`; current `src/models/template_catalog.py`, `src/models/canonical.py`, and `src/models/normalized_provenance.py`.

## 1. Decision summary

This addendum selects the following V1 design directions:

1. **Preserve both migration histories; allocate new physical versions per lineage.** Do not renumber or rewrite existing `schema_migrations` rows. Keep a canonical logical migration identity in the migration registry/documentation, while the existing integer `version` remains lineage-specific.
2. **Make schema DDL and migration-history recording one transaction wherever the migration is transaction-compatible.** Refactor the future migration contract to operate on a caller-owned Connection. For SQLite operations requiring connection PRAGMAs before the transaction, configure and verify those settings first, then perform the transactional DDL/data copy and history insert together. Do not silently retry or patch history when the schema/history state diverges.
3. **Rebuild only the tables that need new persisted worksheet scope or composite relationships.** Worksheet and LayoutNode already have the required core candidate keys and same-worksheet constraints. HeaderBinding and ColumnSlot are the confirmed Phase-1 rebuild candidates. Do not add redundant worksheet_id to HeaderCell, NodeRange, or ExtractionSpan in V1; their owning LayoutNode already carries worksheet/version scope.
4. **Treat migrations 13–17 triggers as schema dependencies, not disposable migration details.** Capture their full SQL, dependency columns/tables, and ordering before any rebuild; recreate the complete effective guard set before commit.
5. **Add an explicit controlled `scenario_code` at ReportVersion grain**, alongside `scenario_approval_ref`. Do not derive scenario from approval text. Keep Fact.scenario as a compatibility mirror and validate it against the ReportVersion value for all new writes.
6. **Keep the existing one-row-per-Fact provenance record as the provenance root and add a normalized one-to-many input/lineage child relation.** Never encode relational identities as JSON arrays.

These choices settle design direction only. They do not authorize ORM changes, migration implementation, trigger changes, data backfill, or operational database access.

## 2. Migration lineage and version allocation

### 2.1 Immutable historical lineages

The two currently accepted histories remain distinct:

| Lineage | Existing terminal state | First new physical version | Rule |
|---|---:|---:|---|
| Clean-install lineage | 17 — `shared_bank_template_scope` | 18 | Continue from 17; never insert a synthetic historical v18. |
| Legacy-v9 recovery lineage | 18 — `shared_bank_template_scope_after_legacy_v9` | 19 | Continue from 18; preserve its branch-specific v9 meaning. |

The first new logical migration step may therefore have different physical versions in the two histories. Its stable logical identity must be independent of the integer version, for example `DBSEM_V1_PHASE0_LINEAGE_VALIDATION`. Registry entries must explicitly map each accepted lineage to its physical version and exact migration name. Do not assume that equal integer versions mean equal schema history.

For every subsequent logical phase, allocate the next physical version within each lineage. A migration that has already converged the schema must still preserve the lineage identity in history; convergence is not permission to rewrite old rows or collapse the histories implicitly.

### 2.2 Exact lineage validation

Before any migration writes, the runner must validate the complete ordered history, not only MAX(version) or names at/after v10. The validator must check:

- exact expected `(version, name)` pairs for the selected lineage;
- no missing version, duplicate, unexpected, mixed-branch, or future row;
- the recognized baseline form, including `legacy_baseline` where applicable;
- exactly one permitted v9 identity for the selected branch;
- no ambiguous state that could match more than one lineage.

The lineage decision must be made from the complete recorded history and corroborated by a read-only schema inventory. If history and physical schema disagree, stop before applying any migration. Do not infer lineage from the current maximum version alone.

### 2.3 Registry contract

The future registry should represent at least:

- `logical_migration_id` — stable semantic identity shared across branches;
- `lineage_id` — explicit clean-install or legacy-v9 lineage;
- `physical_version` — integer stored in the current history table;
- `physical_name` — exact name stored in `schema_migrations`;
- `predecessor` and expected predecessor schema fingerprint;
- expected post-migration schema/object fingerprint;
- whether the migration is transaction-compatible or requires a documented special protocol.

A separate migration-registry table is not automatically required for V1. A code-defined immutable registry can supply the mapping, while the existing `schema_migrations` table remains the persisted history. Any future persisted lineage marker requires its own design and migration.

## 3. Crash recovery and transaction boundary

### 3.1 Preferred protocol

The current runner applies a migration and writes its history row in separate transactions. The future contract should instead be:

1. Open one dedicated SQLite Connection.
2. Perform read-only preflight and validate the exact predecessor history/schema.
3. Apply connection-level PRAGMAs before beginning a transaction when required; read them back and verify the requested state.
4. Begin the migration transaction.
5. Execute schema changes, data copy/backfill, index/trigger recreation, and postcondition checks using that same Connection.
6. Insert the exact `schema_migrations` row using that same Connection.
7. Commit once. On any failure, roll back both schema changes and history insertion.
8. Reopen/read the database and verify the exact post-migration schema and history.

The migration callable must accept a caller-owned Connection (or an equivalent transaction context); it must not open nested Engine transactions that commit independently. SQLite DDL transactional behavior must be verified for each operation actually used. No claim of atomicity is permitted merely because a migration function contains a `with engine.begin()` block.

### 3.2 PRAGMA-sensitive rebuilds

For a rebuild requiring `PRAGMA foreign_keys=OFF`, change and verify that setting on the dedicated connection **before** the transaction begins. Then run the rebuild and history insert in the same transaction if the concrete SQLite operation permits it. Restore the connection's original setting after commit/rollback and verify it.

If a particular operation cannot be included in the same transaction, it must be explicitly classified as non-atomic and use a separately designed durable recovery protocol. Do not generalize the atomic protocol to an operation whose SQLite semantics have not been proven.

### 3.3 Schema-applied/history-missing state

This state is a hard stop, not an invitation to rerun blindly.

The recovery procedure must:
- identify the exact intended logical migration and lineage from the complete prior history;
- compare the observed schema to the migration's exact postcondition inventory, including table SQL, columns, constraints, indexes, triggers and relevant data invariants;
- distinguish fully applied, partially applied, and unrelated/manual schema drift;
- refuse automatic history insertion if any expected object or data invariant is absent or ambiguous;
- permit recovery only through a separately reviewed, deterministic reconciliation operation with an auditable record and explicit pre/post checks.

Do not manually insert a `schema_migrations` row, silently mark a migration applied, or rerun a destructive rebuild against an unknown partial state. A partial state must either be safely repaired by a migration-specific recovery routine or remain blocked for explicit intervention.

## 4. Template catalog: authoritative scope and per-table rebuild matrix

### 4.1 Existing constraints retained

The current ORM already defines:
- `TemplateWorksheet`: unique `(worksheet_id, template_version_id)`, plus version-scoped ordinal/name uniqueness.
- `TemplateLayoutNode`: composite FK `(worksheet_id, template_version_id)` to Worksheet; same-worksheet parent FK; unique `(node_id, worksheet_id)`.
- `TemplateHeaderBinding`: `node_id` primary key, but no persisted `worksheet_id`; source-node scope is not fully represented by a worksheet-scoped composite FK.
- `TemplateColumnSlot`: node reference and node-scoped uniqueness, but no persisted `worksheet_id`.
- `TemplateHeaderCell`, `TemplateNodeRange`, and `TemplateExtractionSpan`: children of a scoped LayoutNode.

Do not recreate existing Worksheet/LayoutNode candidate keys or claim they are missing. Keep `TemplateLayoutNode.template_version_id` as a transitional compatibility scope while existing migration 13–17 triggers and callers depend on it. Worksheet remains the semantic owner; physical removal of the compatibility column is deferred.

### 4.2 Table-by-table matrix

| Table | V1 change | SQLite rebuild? | Backfill / integrity rule |
|---|---|---|---|
| `company_table_template_version` | No Phase-1 scope change. Preserve current identity and lifecycle constraints. | No, unless a later approved semantic FK requires a specific table rebuild. | No data rewrite. |
| `template_worksheet` | Retain existing `UNIQUE(worksheet_id, template_version_id)` and version-scoped keys. | No. | Validate every worksheet references exactly one existing TemplateVersion. |
| `template_layout_node` | Retain existing composite Worksheet FK, same-worksheet parent FK and `UNIQUE(node_id, worksheet_id)`; keep `template_version_id` as transitional compatibility scope. | No for this addendum. | Preflight that node.template_version_id equals its Worksheet.template_version_id; mismatch blocks migration. |
| `template_header_binding` | Add `worksheet_id`; enforce composite FK `(worksheet_id,node_id)` to LayoutNode and, for non-NULL source, `(worksheet_id,source_node_id)` to LayoutNode. Preserve one binding per node. | **Yes**, if using the selected materialized worksheet scope. | Backfill worksheet_id by joining node_id to LayoutNode. Reject orphan, missing, or source-node cross-worksheet rows; do not guess. |
| `template_column_slot` | Add `worksheet_id`; enforce composite FK `(worksheet_id,node_id)` to LayoutNode. Preserve current slot identity and node-scoped uniqueness. | **Yes**, if using the selected materialized worksheet scope. | Backfill from LayoutNode; reject orphan nodes and duplicate scoped keys before copy. |
| `template_header_cell` | No redundant worksheet_id. Retain node ownership; resolve version/worksheet through LayoutNode. | No. | Validate every row's node exists. Add a composite FK only if a later requirement cannot be proven through the node FK. |
| `template_node_range` | No redundant worksheet_id. Preserve HEADER/BODY/FOOTER plus legacy EXCLUSION/TITLE_SEARCH semantics. | No. | Validate node ownership and preserve every existing range role/value. |
| `template_extraction_span` | No redundant worksheet_id. Keep span attached to the actual extraction node; do not transfer it through header inheritance. | No. | Validate node ownership, overlap rules, and all current span rows. |
| `canonical_report_versions` | Add controlled `scenario_code`; later add/complete standard-version identity as a separate Phase-5 scope. | Prefer additive nullable column plus FK/check if SQLite supports the exact constraint safely; otherwise rebuild. | Existing rows with no provable scenario become LEGACY_UNMAPPED; never infer from approval_ref. |
| `canonical_financial_facts` | Keep `scenario` as compatibility mirror. Add no duplicate authority. | No for scenario alone. | New writes require exact equality to parent ReportVersion.scenario_code. Historical mismatches remain classified, not silently rewritten. |
| `canonical_fact_provenance` | Keep unique `fact_id` as one root provenance row per Fact. Do not convert this table to multi-row. | No. | Preserve existing source/report-level provenance values exactly. |
| New `canonical_fact_provenance_inputs` | Add one-to-many ordered source/semantic input collection. | New table; no rebuild of existing parent. | Each row references the provenance root and exact source/semantic objects; stable input role and ordinal; no JSON identity arrays. |

### 4.3 HeaderBinding and ColumnSlot rebuild contract

Before either rebuild, inventory:
- inbound and outbound foreign keys;
- all unique indexes and ordinary indexes;
- every trigger and view that references the target or its columns;
- the exact existing CREATE TABLE SQL and every column/default/check/collation/FK action;
- all rows and primary-key values.

For each table, use a reserved temporary name checked for collision; create the target definition with the new scope column and composite constraints; copy rows using a deterministic join to LayoutNode; compare row counts and full primary-key sets; compare all preserved values; validate no missing/duplicate worksheet scope; atomically swap; recreate indexes and complete trigger definitions; then compare the post-rebuild schema and foreign-key violations against the captured pre-state. Preserve AUTOINCREMENT semantics if present. Never use `writable_schema`.

A pre-existing FK violation must not be silently accepted or newly introduced. Compare exact violations before/after and block any new violation. For affected references, require an explicit repair decision rather than broad cleanup.

## 5. Trigger dependency and replacement matrix

The effective guard set created or changed by migrations 13–17 is part of the schema contract.

| Migration group | Guard family to inventory and preserve | Rebuild implication |
|---|---|---|
| 13 | Node parent/same-version and bounds; OWN/INHERIT binding rules; prohibition of local HEADER ranges/slots on INHERIT; draft-only mutation guards across worksheet/node/range/binding/header-cell/slot/span; template lifecycle and approval. | Capture complete trigger SQL and all referenced columns before touching HeaderBinding/ColumnSlot. |
| 14 | Rebuilt/extended parent-bounds and binding guards; span overlap; BODY containment; slot-resolution checks. | Recreate the final post-v14 definitions, not stale v13 versions. |
| 15 | Cross-node extraction-span overlap and mutation guards for BODY ranges, slots and HeaderBinding. | Preserve cross-node lookup semantics and ensure new worksheet scope is used consistently. |
| 16 | Treat every trigger introduced or replaced by the actual migration-16 source as a separate inventory item; DB-DES-025 does not provide enough evidence to assert its exact trigger names or SQL. | Source-level SQL inventory is a mandatory preflight deliverable; do not infer from migration number. |
| 17 | Root `company_table_template` rebuild and dependent trigger drop/recreate protocol; before/after FK violation comparison. | Preserve its connection PRAGMA ordering and trigger replacement behavior; integrate with the new runner transaction contract only after verifying SQLite semantics. |

Before implementation, produce a machine-readable or tabulated trigger manifest with: trigger name, owning table, event/timing, full SQL hash and text location, referenced tables/columns, migration that last defined it, replacement definition, and creation order. Names alone are insufficient.

For the HeaderBinding/ColumnSlot rebuild, the migration must never commit a state in which neither the prior valid guard set nor the new equivalent guard set protects writes. If SQLite requires dropping triggers during the swap, do so inside the same transaction and recreate the complete effective definitions before commit. Validate the trigger inventory after reopen.

OWN/INHERIT acceptance remains:
- INHERIT source node equals parent node and both belong to the same Worksheet/TemplateVersion;
- INHERIT owns no local HEADER ranges or slots;
- OWN has its own valid header definition and complete HeaderPath bindings;
- ExtractionSpan remains on the actual node that owns extraction.

## 6. ReportVersion scenario authority

### 6.1 New authoritative representation

Add `scenario_code` to `CanonicalReportVersion`, constrained to the controlled V1 set currently supported by Facts: `ACTUAL`, `FORECAST`, `PLAN`. The field is the normalized authoritative scenario identity. Retain `scenario_approval_ref` as the approval evidence and validate that the approval kind/scope is valid for the ReportVersion's company/report/template/standard and scenario code.

Do not use the approval reference string, external_identity text, or JSON substring search as the scenario value. The approved payload/identity contract must bind the exact scenario code to the ReportVersion. If the existing approval representation cannot prove that binding, new ReportVersion creation must fail closed until the approval contract is extended.

### 6.2 Fact compatibility mirror

For every new Fact:
- Fact.scenario must equal its parent ReportVersion.scenario_code;
- a different scenario within the same ReportVersion is rejected;
- Fact.scenario remains only a compatibility mirror until a separately authorized cleanup;
- the Writer obtains the scenario from ReportVersion metadata/authority, not from independent per-Fact caller values.

A database trigger should guard direct SQL inserts/updates where feasible; Resolver/Admission/Writer must enforce the same invariant. The trigger must be installed only after the parent field and its allowed values exist.

### 6.3 Historical classification

- If a historical ReportVersion has a scenario approval reference but no separately recoverable, authoritative scenario code, classify it `LEGACY_UNMAPPED`.
- If historical Facts disagree with one another or with any recoverable ReportVersion scenario, classify the affected version/facts for explicit review; do not pick a majority value.
- Do not infer a value from approval_ref text, source filename, report type, or the default Fact value.
- Backfill only when an independent immutable approval payload or other authoritative source proves the exact code. Record the evidence and rule used.

## 7. Provenance cardinality and normalized child relation

### 7.1 Cardinality decision

A canonical Fact may be supported by more than one source observation or semantic input (for example, a value assembled from multiple cells/rows or a semantic output whose lineage includes more than one structural/source reference). Therefore one row in `canonical_fact_provenance` is insufficient as the complete source-to-semantic lineage collection.

Retain the existing one-to-one root:
- one `CanonicalFactProvenance` row per Fact;
- its current source identity, revision, artifact hash, worksheet, coordinate, extraction owner and approval references remain the root/report-level provenance fields;
- do not repurpose its unique fact_id or store lists of relational IDs in JSON.

Add a child relation, provisionally `canonical_fact_provenance_inputs`, with:
- `input_id` primary key;
- `provenance_id` FK to the root provenance row;
- `input_ordinal` positive integer;
- `input_role` controlled role (e.g. DIRECT, COMPONENT, TOTAL, SUBTOTAL, DISCLOSURE, SUPPORTING);
- exact source observation identity (artifact/revision/worksheet/cell or source-observation FK);
- exact TemplateVersion/Worksheet/Node/ExtractionSpan references as applicable;
- exact HeaderDefinition/HeaderPath/ColumnSlot/RowAxisPath references as applicable;
- exact SemanticMappingRule revision and output reference;
- immutable source value/token evidence needed to reproduce the input interpretation;
- unique `(provenance_id,input_ordinal)` and duplicate-input protection.

Use normalized FKs, not JSON arrays, for all relational identities. A field may retain raw source payload/evidence text where it is genuinely opaque source evidence, but not as a substitute for FKs.

### 7.2 Write and completeness boundary

Resolver/Admission builds the complete ordered input set before Writer persistence. Writer writes the root and all child inputs in one report transaction. Missing, duplicate, out-of-scope, or incomplete lineage rejects the entire ReportVersion write.

Because a child collection is naturally inserted after its parent, enforce minimum cardinality at the ReportVersion/fact sealing boundary (or equivalent finalization step), not with an insert-time trigger that would reject the valid intermediate state before children are inserted. Direct-SQL protections should prevent mutation/deletion after the version is sealed. Historical root rows with no child inputs are classified `LEGACY_UNMAPPED`; do not fabricate a one-cell child from the root's representative coordinate.

## 8. Migration acceptance and stop conditions

No implementation may begin until all of the following are available:

1. Exact full-history validator and explicit two-lineage migration registry.
2. Runner transaction design, including a verified policy for PRAGMA-sensitive migrations and schema-applied/history-missing recovery.
3. Actual SQL inventory for every trigger in migrations 13–17, including migration 16.
4. Final table DDL and rebuild scripts for HeaderBinding and ColumnSlot, with all inbound/outbound FKs and object dependencies.
5. Preflight report proving worksheet backfills are total and unambiguous.
6. Exact scenario approval payload/identity contract and legacy classification.
7. Final provenance-input schema, role vocabulary, source identity/FK strategy, and sealed-version completeness rule.
8. Adversarial tests for both migration lineages, interruption/restart, partial schema, FK violations, trigger preservation, scenario mismatch, multiple source inputs, and immutable historical lineage.

For every rebuild, acceptance includes exact row/key equality, preserved data/defaults/constraints/indexes/triggers, no new FK violations, restored PRAGMA state, and exact migration history after reopen.

## 9. Explicit non-actions and status

- This addendum changes no ORM, Python source, migration, trigger, DDL, runtime behavior, seed, approval, catalog, or database.
- No tests, scripts, application commands, migration commands, or operational database access were performed.
- DB-DES-024 remains the staged migration plan, refined by this addendum; no prior migration history is rewritten.
- Implementation remains blocked pending a separate explicit authorization.
- Task 033 remains 6/8 (75%); weighted Database progress remains 65%. This design work closes no operational Workbook acceptance criterion.
- Stage 7 remains outside this work and is assigned to the local agent.
- Next Database step: produce a final implementation-ready technical package from this addendum: exact trigger SQL manifest and source-level schema inventory, then estimate the minimal ORM/migration change set. Do not implement without separate authorization.


## 10. Current-source reconciliation — 2026-12-16

The original §2.1 terminal versions are superseded by the current migration runner:

| Lineage | Current terminal state | First new physical version |
|---|---|---:|
| Clean-install | 19 — `nullable_check_integrity_guards` | 20 |
| Historical-v9 recovery | 20 — `nullable_check_integrity_guards_after_legacy_v9` | 21 |

The stable logical migration identity must still be shared across the two lineages, with exact branch-specific physical version/name mappings. Do not renumber or rewrite any historical migration.

The original §8 trigger-inventory gate must also include the terminal nullable-integrity guard set now present in clean v19 / historical-v9 v20: twelve INSERT/UPDATE triggers covering six nullable-CHECK invariants. The forecast-output-removal migration immediately before it (clean v18 / historical-v9 v19) creates no triggers. The full current source-level trigger families and ORM inventory are recorded in `DB_DES_027_CURRENT_SCHEMA_AND_TRIGGER_SOURCE_AUDIT.md`.

A current source review confirms that the proposed full-history exact-prefix validator and same-transaction DDL/history recording are not yet implemented in `MigrationRunner.upgrade()`. These remain mandatory pre-execution work, not capabilities to assume. The current runner checks the v9 discriminator and present post-v9 names, but does not prove a contiguous full prefix; it applies the migration and records its ledger row separately.

This addendum updates the migration-number and trigger-inventory baseline only. It does not remove the separate implementation authorization gate, and it does not authorize any migration, operational DB access, ORM/code change, trigger edit, seed, approval, or backfill.


## 11. Phase-0 implementation update — exact history prefix validator (2026-12-16)

The full-history exact-prefix validation gate from §§2.2/8 has been implemented in source:

- `MigrationRunner.upgrade()` calls `_validate_migration_history_prefix()` before applying any migration.
- It rejects missing/gapped versions, branch-name mismatches, and a forged `legacy_baseline` marker without the corresponding pre-existing schema.
- The clean and historical-v9 paths are both checked against their exact expected names.

Implementation commits: runner `47d1399638eac78c749703ea6c57958a4f30a054` and `c70c39f93bc97e4f2d73c5f4f9c17ef9ef5d06dd`; regression-test source commits `dc1d75c95a7d9344155187ae478f10c483b1e039` and `96445c6e8446c8b8bc2c26ace34dcdbf410784ea`. Files were fetched again and exact-content verified. Tests have not been run.

This closes the exact-prefix source-code portion of Phase 0 only. The stable logical migration registry, caller-owned connection transaction (DDL + history row), exact full trigger SQL manifest, and remaining preflight items are still open. No migration or operational database was executed or accessed.


## 12. Transaction contract design — source audit (2026-12-16)

The owner reported the exact-prefix regression file at **4 passed in 2.53s**. This is owner-run evidence for that test file only.

A detailed per-migration connection/transaction audit and target contract are now documented in `DB_DES_029_MIGRATION_TRANSACTION_CONTRACT_AND_CONNECTION_AUDIT.md`. It confirms that simply wrapping the existing `migration.apply(engine)` in an outer transaction is unsafe: migration functions currently open independent Engine connections/transactions, bind metadata DDL to Engine, and one rebuild migration directly controls a raw SQLite connection and FK PRAGMA.

The required next refactor is a caller-owned SQLAlchemy Connection contract, with runner-owned commit/rollback and history insertion on that same physical connection. The shared BANK template rebuild requires a dedicated SQLite protocol because `PRAGMA foreign_keys` must be changed outside a transaction; the migration and its history row must still be committed together before restoring the original PRAGMA. Post-commit cleanup failure must be treated as an ambiguous/committed state, never as a successful rollback or safe blind retry.

This is a design/audit deliverable only. Connection-based migration execution, atomic DDL/history recording, logical migration registry, and their adversarial tests remain NOT IMPLEMENTED. No migration or operational database was executed or accessed.

## 13. First connection-transaction implementation slice (2026-12-16)

Clean-lineage physical migrations 1–8 have been converted to connection-native callbacks. The runner now executes each of these callbacks and its exact ledger insert on one checked-out SQLAlchemy Connection and commits once; SQLite uses `BEGIN IMMEDIATE` to make DDL rollbackable under the sqlite3 transaction mode in use.

Regression tests were added for (a) DDL rollback after an injected failure and (b) successful DDL plus ledger commit on the same physical DBAPI connection. Source commits: runner `723416009e66fab9c23081d41b1eb7fe27772fac`; test file `a287b554698331e8e5353831b9a1988f1327b2b5`.

This is only the first slice. Clean migrations 9–19 and Historical-v9 migrations 10–20 remain on the legacy Engine callback path and are not yet atomic with their history rows. The transaction contract is therefore PARTIAL / NOT CLOSED. No tests have yet been reported for this new slice, and no operational database or migration was accessed/executed.
