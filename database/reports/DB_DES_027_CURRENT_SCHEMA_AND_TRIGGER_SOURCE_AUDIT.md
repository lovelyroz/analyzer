# DB-DES-027 — Current Schema, Trigger Manifest and Migration-Lineage Reconciliation

**Date:** 2026-12-16  
**Status:** Read-only source audit; no ORM, migration, trigger, runtime, catalog, approval, test, or operational database change.  
**Depends on:** DB-DES-020, DB-DES-021, DB-DES-024, DB-DES-026; current `src/models/*.py` and `src/migrations/runner.py`.  
**Purpose:** Complete the next technical action requested by DB-DES-026: reconcile the design package against the actual current source, inventory the affected ORM tables and trigger families, and correct the now-stale migration-lineage assumptions.

## 1. Executive result

The current repository has advanced beyond the migration endpoints recorded in DB-DES-024 and DB-DES-026.

| Lineage | Current terminal migration | Current terminal name | Next physical version for a new logical migration |
|---|---:|---|---:|
| Clean install | 19 | `nullable_check_integrity_guards` | 20 |
| Historical-v9 recovery | 20 | `nullable_check_integrity_guards_after_legacy_v9` | 21 |

DB-DES-024's clean 17 / historical 18 endpoints and DB-DES-026's first-new-version 18 / 19 allocation are superseded by this source audit. No existing migration number or history row is to be renumbered. A future semantic-mapping migration registry must allocate its first physical version as clean 20 and historical-v9 21, with the same stable logical migration identity mapped to the two exact names/versions.

The current code contains the structural Template Catalog and canonical Fact foundation, but no persisted InterpretationStandardVersion, SemanticMappingRule, HeaderPath/RowAxisPath, controlled Dimension/DimensionValue catalog, Metric Dimension requirement relation, MeasurementPolicy, or normalized semantic-rule lineage on canonical Facts. The semantic mapping layer remains design-only.

A second implementation-relevant finding: the current runner does **not yet** meet DB-DES-026's proposed full-history validation or atomic schema-plus-ledger recording contract. It checks the v9 discriminator and compares existing post-v9 names against the selected branch, but it does not verify that every expected earlier version is present as a contiguous exact prefix. It also calls `migration.apply(engine)` and records the history row in a separate transaction. These are known future migration-runner changes, not claims that the current runner already provides those guarantees.

## 2. Exact current migration lineage from source

Source: `src/migrations/runner.py`, Git blob `1dc1339942ff1c5aa4bde327a17e571984a5598f`, function `_migration_list()` lines 1502–1524 and `_legacy_v9_recovery_migration_list()` lines 1527–1541.

### 2.1 Clean install

| Version | Exact name |
|---:|---|
| 1 | baseline_schema |
| 2 | mapping_and_derived_schema |
| 3 | normalized_fact_multi_source_provenance |
| 4 | one_current_report_version |
| 5 | market_daily_jalali_components |
| 6 | fx_rates_jalali_components |
| 7 | forecast_version_repository |
| 8 | remove_forecast_output_persistence |
| 9 | canonical_jalali_excel_writer |
| 10 | market_fx_approval_scope_schema |
| 11 | canonical_share_history |
| 12 | valid_jalali_and_derived_input_guards |
| 13 | company_report_template_catalog |
| 14 | template_catalog_guard_hardening |
| 15 | template_catalog_mutation_hardening |
| 16 | canonical_value_conversion_policy |
| 17 | shared_bank_template_scope |
| 18 | forecast_output_persistence_removed_final |
| 19 | nullable_check_integrity_guards |

### 2.2 Historical-v9 recovery

The historical v9 marker is `codal_excel_source_metadata`; versions 10–20 continue on the legacy-v9 branch:

| Version | Exact name |
|---:|---|
| 9 | codal_excel_source_metadata |
| 10 | canonical_jalali_excel_writer_after_legacy_v9 |
| 11 | market_fx_approval_scope_schema_after_legacy_v9 |
| 12 | canonical_share_history_after_legacy_v9 |
| 13 | valid_jalali_and_derived_input_guards_after_legacy_v9 |
| 14 | company_report_template_catalog_after_legacy_v9 |
| 15 | template_catalog_guard_hardening_after_legacy_v9 |
| 16 | template_catalog_mutation_hardening_after_legacy_v9 |
| 17 | canonical_value_conversion_policy_after_legacy_v9 |
| 18 | shared_bank_template_scope_after_legacy_v9 |
| 19 | forecast_output_persistence_removed_final_after_legacy_v9 |
| 20 | nullable_check_integrity_guards_after_legacy_v9 |

The same helper implementation is used for corresponding clean/legacy semantic migrations; the physical version/name remains branch-specific. The existing operational database previously inventoried by the owner was historical-v9 v13; this source audit does not inspect it or advance it.

## 3. Trigger source manifest

The following is a source-level manifest of trigger families created/replaced by the current migration functions. Dynamic suffixes expand by the stated operations/tables. A migration that recreates a trigger with the same reserved name replaces the prior definition; counts below are not additive counts of simultaneously installed triggers.

| Clean version | Historical-v9 version | Migration function | Trigger family / invariant |
|---:|---:|---|---|
| 13 | 14 | `_apply_company_report_template_catalog` | Canonical report-type INSERT/UPDATE validation; immutable template/report-type identity; template-version delete/immutability/lifecycle/approval/supersession guards; TABLE/SUBTABLE parent and bounds checks; OWN/INHERIT header binding checks; inherited nodes cannot own local HEADER ranges/slots; DRAFT-only mutation guards on worksheet, layout node, node range, header binding, header cell, column slot and extraction span. |
| 14 | 15 | `_apply_template_catalog_guard_hardening` | Replaces template-version immutability and parent/header-binding guards; prevents parent-bound shrink around children; prevents extraction-span overlap; enforces BODY containment and effective DATA slot ownership for spans. |
| 15 | 16 | `_apply_template_catalog_mutation_hardening` | Prevents cross-node extraction-span overlap; prevents BODY-range update/delete that would orphan spans; prevents column-slot mutation that would orphan owned/inherited spans; prevents HeaderBinding mutation/deletion that would invalidate spans. |
| 16 | 17 | `_apply_canonical_value_conversion_policy` | `trg_canonical_fact_conversion_policy_insert` and `..._update`; validates monetary versus non-monetary conversion-policy code against Metric value type. |
| 17 | 18 | `_apply_shared_bank_template_scope` | Recreates industry-scope template identity guards and the BANK industry-scoped template approval guard after the catalog-root rebuild. |
| 18 | 19 | `_apply_remove_forecast_output_persistence_final` | No trigger creation in this function; removes retired Forecast output persistence. |
| 19 | 20 | `_apply_nullable_integrity_guards` | Twelve INSERT/UPDATE guards, two per nullable-CHECK invariant: INSTANT months_length required; DURATION duration_basis required; ZERO_FALLBACK value required; INDUSTRY template industry_code required; APPROVED template actor required; RETIRED template actor required. Reserved names use `trg_f02_<code>_<operation>`. |

### 3.1 Explicit trigger names / dynamic families

Migration 13 clean (legacy-v9 14) defines:

- `trg_canonical_report_type_insert`, `trg_canonical_report_type_update`
- `trg_template_identity_immutable`, `trg_template_identity_delete_guard`
- `trg_canonical_report_type_delete_guard`, `trg_canonical_report_type_update_guard`
- `trg_template_version_delete_guard`, `trg_template_version_immutable`, `trg_template_version_lifecycle_transition`, `trg_template_version_approval_guard`, `trg_template_supersedes_insert_guard`
- `trg_template_node_parent_insert/update`
- `trg_template_header_binding_insert/update`
- `trg_template_node_range_no_local_inherited_insert/update`
- `trg_template_column_slot_no_local_inherited_insert/update`
- `trg_<table>_draft_only_<operation>` for each of: `template_worksheet`, `template_layout_node`, `template_node_range`, `template_header_binding`, `template_header_cell`, `template_column_slot`, `template_extraction_span`; operations INSERT/UPDATE/DELETE.

Migration 14 clean (legacy-v9 15) additionally defines/replaces:

- `trg_template_parent_bounds_update`
- `trg_template_span_no_overlap_insert/update`
- `trg_template_span_body_insert/update`
- `trg_template_span_slot_insert/update`
- Recreates `trg_template_version_immutable`, `trg_template_node_parent_insert/update`, and `trg_template_header_binding_insert/update`.

Migration 15 clean (legacy-v9 16) defines:

- `trg_template_span_cross_node_insert/update`
- `trg_template_body_range_update_guard`, `trg_template_body_range_delete_guard`
- `trg_template_slot_span_insert_guard`, `trg_template_slot_span_update_guard`
- `trg_template_header_binding_update_guard`, `trg_template_header_binding_delete_guard`.

Migration 16 clean (legacy-v9 17) defines:

- `trg_canonical_fact_conversion_policy_insert`
- `trg_canonical_fact_conversion_policy_update`.

Migration 17 clean (legacy-v9 18) recreates:

- `trg_template_identity_immutable`
- `trg_template_identity_delete_guard`
- `trg_template_version_approval_guard`.

Migration 19 clean (legacy-v9 20) defines six invariant pairs:

- `trg_f02_instant_months_length_insert/update`
- `trg_f02_duration_basis_insert/update`
- `trg_f02_zero_fallback_value_insert/update`
- `trg_f02_industry_scope_code_insert/update`
- `trg_f02_approved_actor_insert/update`
- `trg_f02_retired_actor_insert/update`.

### 3.2 Rebuild dependency implication

A future rebuild of `template_header_binding` or `template_column_slot` must preserve/recreate the effective final trigger set, not merely the original CREATE statements from migration 13. In particular, migration 14/15 add guards that reference extraction spans, effective inherited slots, BODY ranges and HeaderBinding state. A trigger manifest must capture full normalized SQL, target table, event, dependency tables/columns, and creation/replacement ordering. Replaying only migration 13 definitions is insufficient.

The later F02 guards in clean v19 / historical-v9 v20 are not attached to HeaderBinding/ColumnSlot, but they are part of the terminal schema guard set and must remain in the final post-migration integrity inventory.

## 4. Current SQLAlchemy model inventory relevant to DB-DES-026

Source blobs:
- `src/models/template_catalog.py`: `ac9123c4dccebdcba742f3b4ce9af22b3490c795`
- `src/models/canonical.py`: `7f46c17b3725aff62820414da04ef063c6f80743`
- `src/models/normalized_provenance.py`: `105d665af9120d8f1587f4353cb06cd078debab0`

### 4.1 Existing Template Catalog tables

`canonical_report_types`, `company_table_template`, `company_table_template_version`, `template_worksheet`, `template_layout_node`, `template_node_range`, `template_header_binding`, `template_header_cell`, `template_column_slot`, `template_extraction_span`.

The two DB-DES-026 Phase-1 rebuild candidates remain `template_header_binding` and `template_column_slot`. This audit did not discover a reason to add duplicate `worksheet_id` ownership to `template_header_cell`, `template_node_range`, or `template_extraction_span`; those records remain node-owned and inherit worksheet/TemplateVersion scope through `template_layout_node`.

### 4.2 Existing canonical tables

`canonical_approvals`, `canonical_identity_bindings`, `canonical_company_fiscal_calendars`, `canonical_ingestion_audits`, `canonical_reports`, `canonical_report_versions`, `canonical_financial_periods`, `canonical_dimension_sets`, `canonical_dimension_members`, `canonical_financial_facts`, `canonical_fact_provenance`.

Key compatibility facts:

- `canonical_report_versions` has `extraction_standard_id` / `extraction_standard_approval_ref`, plus Template identity and approval fields, but does not have `interpretation_standard_version_id` or controlled `scenario_code`.
- `canonical_financial_facts` has Metric, DimensionSet, temporal fields, value/conversion policy, value state/origin, source measurement fields and `scenario`; it has no durable SemanticMappingRule or HeaderPath/RowAxisPath reference.
- `canonical_fact_provenance.fact_id` is UNIQUE: exactly one current provenance root per Fact. DB-DES-026's normalized one-to-many input child is additive and must not silently change this existing root cardinality.
- `canonical_dimension_members` stores string Dimension and DimensionValue identities and separate approvals; it has no normalized DimensionValue→Dimension composite ownership FK.
- `src/models/normalized_provenance.py` is a separate legacy normalized-fact input bridge and is not a substitute for canonical semantic-rule provenance.

## 5. Migration-runner contract gaps confirmed in current source

Source: `src/migrations/runner.py`, blob `1dc1339942ff1c5aa4bde327a17e571984a5598f`.

1. `current_version()` reads only `MAX(version)`.
2. `upgrade()` identifies the branch from the version-9 name and rejects an unknown v9 name.
3. For versions >=10 it checks each present row's name against the selected branch's expected name.
4. It does not assert that the complete recorded history is the exact contiguous expected prefix. A history with a missing earlier row but a valid later MAX/name is not rejected by the present check solely for the gap.
5. For each migration, `migration.apply(engine)` completes before the separate `engine.begin()` that inserts the ledger row. DDL and history recording are therefore not one transaction in the current runner contract.
6. The current runner does not implement the DB-DES-026 proposed stable logical migration registry mapping one logical step to branch-specific physical versions.

These are future implementation requirements already identified by DB-DES-026; this audit confirms they remain open in source. No migration runner code was changed.

## 6. Implementation dependency order retained

The next implementation-ready package must keep the DB-DES-026 gates in order:

1. Exact full-history validator and explicit two-lineage logical migration registry.
2. Transaction design for schema DDL plus migration-history insertion, with explicit PRAGMA-sensitive connection setup and no automatic history repair.
3. Full trigger SQL/dependency manifest for the final effective guard set.
4. Final HeaderBinding and ColumnSlot DDL/rebuild definitions, including every inbound/outbound FK and preserved trigger/index.
5. Total, unambiguous worksheet/TemplateVersion backfill preflight.
6. Scenario approval identity and legacy classification.
7. Normalized one-to-many provenance-input contract and sealing/completeness boundary.
8. Adversarial tests for both lineages, interruption/restart, trigger preservation, scope mismatch, provenance completeness and historical immutability.

No operational database execution is implied. The owner's operational database must remain untouched until a separate, explicit run authorization and all DB-W4 safety gates are met.

## 7. Explicit non-actions

- No source code, ORM, migration, trigger, DDL, seed, catalog, approval, Candidate mapping or workbook was changed.
- No tests, scripts, application commands or migrations were run.
- No operational database was opened, backed up, restored or modified.
- No Stage 7 work was performed.
- No Task status or acceptance percentage was changed by this source audit.


## 8. Phase-0 code increment — exact migration-history prefix validation (2026-12-16)

The source gap identified in §5 for full-history prefix validation has now been addressed in code:

- `src/migrations/runner.py` adds `_validate_migration_history_prefix()`.
- Before applying any migration, the runner now checks that recorded version numbers are exactly contiguous from 1 through the current MAX version and that every recorded name matches the selected clean or historical-v9 lineage.
- The historical-v9 branch is checked against clean v1–8, the exact `codal_excel_source_metadata` v9 marker, and the exact historical-v9 v10+ names.
- The special `legacy_baseline` v1 marker is accepted only when the corresponding pre-existing baseline schema is actually present.
- New regression source was added to `src/tests/test_historical_v9_recovery_lineage.py` for clean and historical-v9 gaps and a forged legacy-baseline marker.

GitHub commits:
- Runner implementation: `47d1399638eac78c749703ea6c57958a4f30a054`, followed by baseline-marker hardening `c70c39f93bc97e4f2d73c5f4f9c17ef9ef5d06dd`.
- Test definitions: `dc1d75c95a7d9344155187ae478f10c483b1e039`, followed by forged-marker regression `96445c6e8446c8b8bc2c26ace34dcdbf410784ea`.

Each updated file was fetched again and exact-content verified. **Tests were not run**; owner execution is required. The runner still applies each migration and records its history row in separate transactions; the DB-DES-026 atomic DDL/history contract and logical migration registry remain open. No operational database or migration was executed.


## 9. Connection and transaction source audit — 2026-12-16

The per-migration source audit is recorded in `DB_DES_029_MIGRATION_TRANSACTION_CONTRACT_AND_CONNECTION_AUDIT.md`. It enumerates the current transaction patterns for every logical migration in the Clean and Historical-v9 paths, including metadata DDL bound to Engine, helper-owned transactions, multiple independent connections, explicit SQLite BEGIN IMMEDIATE blocks, and the raw DBAPI/foreign-key-PRAGMA rebuild.

Key implementation constraint: an outer transaction around the current `migration.apply(engine)` call is not sufficient. All migration operations, inspection, metadata DDL, and the matching ledger insert must use one runner-owned Connection. The shared BANK template scope rebuild needs a dedicated FK-PRAGMA protocol and explicit handling for failures after commit but before PRAGMA restoration.

Owner-reported evidence after exact-prefix validation: `test_historical_v9_recovery_lineage.py` — 4 passed in 2.53s. The transaction refactor and its failure-injection matrix have not been implemented or run. No operational DB was accessed.

## 10. Connection-owned migration implementation progress — 2026-12-16

The first source implementation slice is committed: Clean migrations 1–8 now have Connection callbacks and execute with their history insertion on one runner-owned connection/transaction. The new test module covers DDL rollback after injected failure and successful DDL+ledger commit on the same physical connection.

Not yet converted: Clean 9–19 and Historical-v9 10–20. In particular, the shared BANK template scope rebuild still requires the dedicated PRAGMA protocol; the final Forecast removal migration still has its own transaction/commit; other later migrations retain Engine/helper-owned scopes. Do not treat the transaction refactor as complete.

Commits: runner `723416009e66fab9c23081d41b1eb7fe27772fac`; tests `e6ecd432c70facc2ebe7ef355e3f9178181ffdec` and `a287b554698331e8e5353831b9a1988f1327b2b5`. Test execution is pending owner verification.
