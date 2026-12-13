# Task 001 — Test Coverage & Integrity Risk Matrix V1

**Package:** B — Test-coverage and integrity-risk assessment  
**Scope:** Source review of existing tests against every Package A finding and the five nullable CHECK / SQL-UNKNOWN candidates recorded in DB-WL-052/053/057.  
**Evidence boundary:** Test source was inspected; tests were not executed. This report does not claim that any test currently passes. Fixtures using disposable SQLite databases are source-level test designs, not owner-run execution evidence. No local or operational database was accessed.

## Executive assessment

- The repository contains meaningful migration, direct-SQL, constraint, trigger, and template-catalog coverage.
- Clean-install migration coverage is stronger than legacy-lineage coverage for physical constraint parity.
- The three migration-2 FK omissions (P-A01) have no explicit legacy-pre-v2 fixture that starts with the affected columns absent, applies migration 2, then proves FK-list/orphan behavior.
- Migration-12 Jalali guards have strong direct-SQL INSERT/UPDATE coverage in the clean migration fixture. The historical-v9 continuation test verifies trigger names exist, but the reviewed tests do not run the same direct-SQL invalid-date matrix against that lineage.
- The five nullable CHECK candidates do not have exact negative direct-SQL tests for the SQL-NULL cases. Nearby service validation or tests of adjacent values do not prove rejection of the NULL operand.
- FX rebuild and template-root rebuild have migration-path tests, but preservation/parity assertions are incomplete for attached SQL objects, every FK action, all CHECKs, and all partial-index predicates.
- No test was found that compares the complete expected active ORM DDL inventory to the physical migrated schema across both lineages.

## Coverage conventions

- **Direct / migrated:** Test performs raw SQL or schema inspection against a database created/upgraded through MigrationRunner.
- **Metadata-only:** Test creates tables using `Base.metadata.create_all()`; this does not prove migration DDL parity.
- **Service-level:** Test proves repository/service behavior but not necessarily the physical DB constraint.
- **Absent:** No exact test was found in the reviewed test suite.
- **Partial:** Related coverage exists but does not exercise the named invariant or lineage.

## A. Package A findings → test evidence and gaps

| Finding | Existing evidence (exact tests) | What it proves | Missing condition / disposition | Risk |
|---|---|---|---|---|
| **P-A01 — three ALTER-added FK columns in migration 2** | `src/tests/test_task017_model_constraints.py::test_company_required_fields_industry_fk_and_supported_uniqueness` enables FK enforcement but its fixture uses `Base.metadata.create_all()`; `src/tests/test_stage1_database_integrity.py::test_clean_install_migrations_reach_version_eighteen_without_forecast_tables` runs clean MigrationRunner; `src/tests/test_historical_v9_recovery_lineage.py::test_historical_v9_metadata_lineage_continues_forward_without_losing_columns` starts from current v1–v8 schema and does not reconstruct a pre-v2 missing-column shape. | Generic FK checks and migration lineage completion, not the affected legacy ALTER-added columns. | **No exact coverage.** Need a pre-v2 legacy schema fixture where `parent_metric_id`, `raw_fact_id`, and `mapping_decision_id` are absent before migration 2; after upgrade assert `PRAGMA foreign_key_list` contains expected targets and `ON DELETE SET NULL` for parent_metric_id, then direct-SQL orphan inserts fail. Also test delete action. | **High** — legacy-upgraded databases can accept orphan references that clean metadata-created schemas reject. |
| **P-A02 — Market/FX Jalali CHECK DDL shape differs; triggers compensate** | `src/tests/test_migration_12_constraints.py::test_direct_sql_rejects_invalid_market_date`; `test_direct_sql_insert_and_update_guards_cover_each_jalali_table`; `test_migration12_checks_existing_dates_before_installing_guards`; `test_migration12_is_idempotent_and_preserves_prior_rows_and_schema`. | Clean migration lineage direct SQL rejection, date validity and INSERT/UPDATE trigger behavior; preflight refuses invalid existing rows; idempotence and pre-existing SQL object preservation across migration 12 onward. | **Partial lineage coverage.** Add the same direct-SQL invalid/incomplete date cases to the historical-v9 continuation fixture. Add schema inventory assertion documenting that ALTER-added columns lack ORM CHECKs and rely on triggers. The existing preservation test starts after migration 11, so it does not prove objects attached before the FX rebuild survive migration 10/11. | **Medium** — clean-path trigger protection is substantial; cross-lineage regression and DDL inventory evidence are missing. |
| **P-A03 — canonical_approvals server-default mismatch** | `src/tests/test_canonical_writer.py::test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent` asserts `scope_json` column exists; canonical writer fixtures insert approval rows with explicit fields. | Column presence and application-level writes. | **No exact default-parity test.** Need compare `PRAGMA table_info` / SQLAlchemy server_default metadata for `is_active` and `scope_json`, then direct-SQL INSERTs omitting each field against migrated and metadata-created schemas. Decide whether metadata should gain server defaults or migration defaults are intentionally migration-only. | **Medium** — raw SQL clients can observe different insert behavior across schema creation paths. |
| **P-A04 — template_version_id FK addition** | `src/tests/test_template_catalog_repository.py::test_repository_resolves_exact_approved_version_and_retires_predecessor` inspects FK presence; `test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk` checks data and `foreign_key_check`; canonical writer integration asserts stored template version identity; historical-v9 catalog fixture exercises repository flow. | FK exists on standard migrated fixtures; rebuild preserves valid version rows and no FK violations; writer persists the reference. | **Partial.** No exact test asserts `ON DELETE RESTRICT` behavior via attempted parent deletion in both lineages, nor compares the full FK definition in both clean and historical-v9 fixtures. | **Low–Medium** — target presence is covered; delete-action parity is not directly proven. |
| **P-A05 — template root rebuild and external object preservation** | `src/tests/test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk` manually reconstructs a legacy root and calls the rebuild; `src/tests/test_canonical_writer.py::test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type` checks root indexes and duplicate rejection on the normal migrated fixture; historical catalog tests exercise repository behavior. | Data preservation, version row retention, no FK violations in rebuild fixture; scope indexes and uniqueness on standard schema. | **Partial.** Rebuild test does not assert every FK action, both CHECK definitions, both partial unique indexes and their direct-SQL behavior after rebuild, or all recreated triggers. No test establishes that arbitrary custom root indexes/triggers are part of the supported contract; if they are not supported, document that explicitly. | **Medium** — rebuilt schema's complete constraint contract is not regression-tested. |
| **P-A06 — nullable template scope CHECK / preflight** | `test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type` tests valid BANK scope and duplicate uniqueness; `test_non_bank_industry_cannot_create_a_shared_template` tests service rejection. | Valid path and service-level rejection of unsupported non-BANK industry. | **No exact SQL-NULL test.** Direct SQL insert `scope_type='INDUSTRY', company_id=NULL, industry_code=NULL` must be rejected after both clean and legacy rebuild paths; migration preflight must also detect an existing such row rather than letting SQL UNKNOWN pass. | **High integrity hardening** — malformed shared-scope rows may pass the nullable CHECK and preflight. |
| **P-A07 — canonical_approvals raw table PK/unique structure** | `test_canonical_writer.py` fixtures exercise approval reference identity and canonical writer workflows; migration-10 test checks columns. | Business-level approval flow and column existence. | **Partial.** No complete direct-SQL inventory test for primary key, both UNIQUE constraints, nullability and server defaults on both schema paths. Server-default gap is P-A03. | **Low–Medium** — structural assertions are incomplete, but no additional PK/unique defect was identified in source. |

## B. Nullable CHECK / SQL-UNKNOWN candidates

The following are the exact five cases from DB-WL-052/053/057. Adjacent tests do not count as proof unless they submit the same NULL operand directly to SQLite.

| Candidate | Existing nearby test evidence | Exact NULL case found? | Required acceptance test | Risk |
|---|---|---|---|---|
| `canonical_financial_periods.chk_canonical_period_month_length_semantics` | `test_migration12_period_order_trigger_rejects_reversed_dates` tests date order; canonical writer tests exercise valid INSTANT/DURATION records and service validation. | **No.** No direct-SQL `temporal_type='INSTANT', months_length=NULL` rejection found. | INSERT and UPDATE both reject INSTANT with NULL months_length; valid INSTANT with 0 remains accepted. Run against clean and historical-v9 lineages. | **High integrity** |
| `canonical_financial_facts.chk_canonical_fact_basis` | `test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass` tests DURATION with YTD and a different invalid fact condition; writer tests validate business plans. | **No.** No direct-SQL DURATION + NULL duration_basis rejection found. | INSERT and UPDATE reject DURATION with NULL duration_basis; accepted basis values remain valid. Both lineages. | **High integrity** |
| `canonical_financial_facts.chk_canonical_fact_value_state` | `test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass` rejects REPORTED_VALUE + NULL value_integer; `test_writer_persists_only_approved_blank_zero_fallback_as_fallback` verifies valid ZERO_FALLBACK with integer zero. | **No.** The exact ZERO_FALLBACK + NULL value_integer case is not tested. | Direct-SQL INSERT and UPDATE reject ZERO_FALLBACK + NULL value_integer; preserve valid ZERO_FALLBACK + 0 and intentionally valid REPORTED_NULL + NULL. Both lineages. | **High integrity** |
| `company_table_template.chk_company_template_scope` | `test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type` tests valid INDUSTRY/BANK rows and uniqueness; service test rejects INSURANCE. | **No.** Exact INDUSTRY + NULL industry_code direct-SQL case not found. | Direct-SQL rejection of INDUSTRY + NULL industry_code and malformed COMPANY scope; test preflight detection for existing UNKNOWN rows in the legacy rebuild fixture. Both lineages. | **High integrity** |
| `company_table_template_version.chk_template_version_lifecycle_fields` | `test_approved_template_structure_is_immutable`, `test_retired_template_approval_audit_is_immutable`, lifecycle service tests. | **No.** No direct-SQL APPROVED + NULL approved_by or RETIRED + NULL retired_by test found. | Direct-SQL INSERT/UPDATE rejection of APPROVED + NULL approved_by and RETIRED + NULL retired_by; valid lifecycle actor values remain accepted. Both lineages. | **Medium–High integrity** |

## C. Unique/partial-index coverage

| Index family | Existing evidence | Coverage judgement | Remaining acceptance evidence |
|---|---|---|---|
| `uq_derived_input_normalized_source_role` / `uq_derived_input_derived_source_role` | `src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches`; pre-existing duplicate fail-closed tests. | **Strong direct migrated coverage** for both source branches and preflight failure. | Add lineage-parity assertion if historical-v9 can contain these tables/branches; existing test fixture is clean-lineage. |
| Company ticker / CODAL partial uniqueness | `test_canonical_writer.py::test_migration_nine_enforces_unique_company_symbols_but_allows_missing_codal_symbol`; `test_task017_model_constraints.py::test_company_required_fields_industry_fk_and_supported_uniqueness`. | **Direct behavior covered** on migration/metadata fixtures; duplicate ticker/CODAL and multiple NULL CODAL cases. | Full index-definition comparison against both lineages is absent. |
| Market / FX Jalali partial unique indexes | `test_migration_ten_adds_jalali_keys_scope_and_source_token_and_is_idempotent` checks names; duplicate-preflight tests cover duplicates before migration; ingestion tests cover service replay/conflicts. | **Partial.** Index existence and preflight are checked; service replay is not a substitute for a post-migration direct-SQL duplicate rejection test. | Direct-SQL duplicate inserts after migration in both lineages; assert exact columns, uniqueness and partial predicate. |
| Company/industry template partial unique indexes | `test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type` checks names and duplicate ORM insert on standard path. | **Partial.** Does not exercise both predicates with raw SQL after the legacy root rebuild. | Direct-SQL uniqueness for COMPANY and INDUSTRY branches after both clean and rebuild paths; assert predicates. |
| Current ReportVersion index | `test_current_report_version_unique_index_is_present_on_bootstrap`; `test_current_report_version_constraint_rejects_two_current_versions`; migration 4 failure preflight test in `test_task017_model_constraints.py`. | **Mixed metadata/bootstrap and migration-preflight coverage.** | Explicitly run MigrationRunner path and direct SQL duplicate attempt after migration 4; assert exact partial predicate. |
| Full active index inventory | No test in reviewed files compares every expected active index to `sqlite_master` / `PRAGMA index_list` / `index_xinfo` and predicates across both lineages. | **Absent.** | Add one schema inventory regression per supported lineage. |

## D. FK, ON DELETE, and legacy-lineage coverage

- `test_task017_model_constraints.py::test_company_required_fields_industry_fk_and_supported_uniqueness` enables SQLite FK enforcement and verifies a Company→Industry FK, but its schema fixture is `Base.metadata.create_all()`, not migration 2's legacy ALTER route.
- `test_template_catalog_repository.py::test_repository_resolves_exact_approved_version_and_retires_predecessor` inspects the template-version FK; the rebuild test runs `PRAGMA foreign_key_check`, but neither is a direct ON DELETE action test.
- `test_historical_v9_recovery_lineage.py::test_historical_v9_metadata_lineage_continues_forward_without_losing_columns` starts with the current v1–v8 migration prefix, adds v9 markers and continues. It does not model a pre-v2 schema missing the three FK columns.
- The historical template fixture similarly builds a synthetic current-prefix schema before stamping historical v9. It provides useful continuation coverage but is not a fixture of every real historical database variant.
- No exact direct-SQL orphan-insert/delete-action regression for P-A01 was found.
- No full FK inventory comparison (target columns, composite mappings, `ON DELETE`, `ON UPDATE`) across clean and historical-v9 lineages was found.

## E. Trigger and rebuild survival coverage

### Market / FX

- `test_migration_12_constraints.py` provides strong direct-SQL Jalali INSERT/UPDATE trigger coverage on the clean migration path.
- `test_migration12_is_idempotent_and_preserves_prior_rows_and_schema` snapshots SQL-backed objects after migration 11 and checks they survive migration 12 and later migrations. It does not prove preservation of custom indexes/triggers attached before the FX table rebuild in migration 10/11.
- `test_canonical_writer.py::test_migration_ten_refuses_a_reserved_temporary_table_without_dropping_it` verifies fail-closed behavior for a reserved temp table; it does not test preservation/replay of custom attached indexes/triggers.
- No equivalent direct-SQL invalid-date matrix for the historical-v9 continuation was found.

### Template catalog

- `test_template_catalog_repository.py::test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk` explicitly invokes the root rebuild and checks data retention, template-version retention and `PRAGMA foreign_key_check`.
- `test_canonical_writer.py::test_shared_bank_template_root_is_industry_scoped_and_unique_per_report_type` checks scope rows, partial-index names and duplicate ORM insertion on the standard post-migration schema.
- Template catalog repository tests exercise numerous triggers and service paths; historical fixture variants test several repository/lifecycle operations.
- The rebuild-specific test does not assert the complete set of recreated root triggers, both partial unique-index predicates, every CHECK, or each FK delete action after rebuild.

## F. Prioritized acceptance-test specification

### Priority 1 — integrity / cross-lineage blockers

1. **P-A01 legacy FK migration regression**
   - Build pre-v2 legacy tables with the three columns absent.
   - Apply migration 2.
   - Assert `PRAGMA foreign_key_list` has all three intended references and correct `ON DELETE SET NULL` on `parent_metric_id`.
   - Attempt orphan inserts and assert rejection; verify parent delete sets child `parent_metric_id` NULL.
   - Run with SQLite foreign keys explicitly enabled.
2. **Five nullable CHECK exact-NULL regressions**
   - Add one parameterized direct-SQL test for each candidate above.
   - Exercise INSERT and UPDATE as applicable.
   - Include the valid boundary controls (INSTANT/0, REPORTED_NULL/NULL, valid BANK/INDUSTRY scope, approved/retired actors).
   - Run on clean and historical-v9 upgraded databases.
3. **Historical-v9 Jalali trigger regression**
   - Continue a historical-v9 fixture to the final version.
   - Direct-SQL reject incomplete Jalali tuples, impossible dates, and invalid UPDATEs in Market and FX.
   - Verify accepted Jalali date and leap-year boundary controls.

### Priority 2 — migration physical-schema parity

4. **Canonical approvals defaults**
   - Inspect server defaults and direct-SQL omission behavior for `is_active` and `scope_json` on both metadata-created and migrated schema.
   - Make expected difference explicit or align model/migration in a separately authorized implementation change.
5. **Template-root rebuild complete contract**
   - Force the legacy root rebuild.
   - Assert all columns, nullability/defaults, all three FKs and RESTRICT behavior, both CHECK definitions and both partial-index predicates.
   - Verify known root triggers exist and reject forbidden updates/deletes/approval scope.
6. **FX rebuild attached-object survival**
   - Create an FX table with a supported custom SQL index and trigger before migration 10/11.
   - Upgrade through rebuild and assert both objects survive and function.
   - Assert copied row values and the expanded rate_type domain.
7. **Full schema inventory**
   - Compare active expected tables, indexes, FK definitions, CHECK clauses and trigger inventory against SQLite catalog on both lineages.
   - Keep metadata-only and migrated physical schema comparisons distinct.

### Priority 3 — completeness / maintainability

8. **Direct SQL post-install uniqueness**
   - Market/FX Jalali partial unique indexes.
   - Template COMPANY and INDUSTRY partial unique indexes after forced rebuild.
   - Current ReportVersion partial unique index after MigrationRunner upgrade.
9. **FK action inventory**
   - Verify all declared FK targets and delete actions, not just FK presence.
10. **Unsupported external object policy**
    - Either document that arbitrary external root indexes/triggers are unsupported across template-root rebuild, or add explicit snapshot/replay behavior and a preservation test. Do not silently imply they are preserved.

## Severity and release interpretation

| Priority | Finding group | Recommended disposition |
|---|---|---|
| **P1 / High** | P-A01 migration-2 FK omission; five nullable CHECK exact-NULL candidates; historical-v9 Jalali trigger parity | Treat as integrity acceptance gates before declaring migration/constraint parity complete. P-A01 requires a schema correction in the legacy ALTER path; tests alone do not repair it. |
| **P2 / Medium** | P-A02 cross-lineage trigger regression and CHECK inventory; P-A03 server-default mismatch; P-A05 rebuild complete contract; partial-index direct-SQL parity | Resolve or explicitly accept with documented invariants and evidence. |
| **P3 / Low–Medium** | P-A04 ON DELETE action proof; arbitrary external object policy; complete schema inventory | Hardening/documentation. Raise priority if external DDL objects are supported or direct SQL clients depend on exact behavior. |

No finding is labelled Critical based on source evidence alone. Whether a High item blocks release depends on the application's supported write paths and whether direct SQL / legacy databases are in scope; the migration-2 FK gap itself is a confirmed schema-contract defect on the affected upgrade path.

## Package B conclusion

Every Package A finding now has an explicit coverage disposition. The strongest existing tests are the clean migration Jalali trigger tests, the two-branch derived-input partial-index tests, template repository/lifecycle tests, and the synthetic historical-v9 continuation tests. The largest uncovered areas are the pre-v2 missing-column FK path, the five exact nullable CHECK/NULL cases, and equivalent direct-SQL constraint tests on historical-v9 lineage.

**Package B source review is complete.** No tests were executed. No code, model, migration or test files were modified. Package C should use this matrix plus the Package A parity matrix to decide which defects require implementation, which require acceptance tests, and what evidence is still needed before Task 001 can be closed.

## Current test-source reconciliation — 2026-12-13

The historical coverage statements above predate the Task 013 integrity-parity test expansion. Current source now includes the following exact regression tests in `src/tests/test_schema_integrity_parity.py`:

- **F-02 / nullable CHECK SQL-UNKNOWN cases:** six parameterized cases (INSTANT/months_length NULL, DURATION/duration_basis NULL, ZERO_FALLBACK/value_integer NULL, INDUSTRY/industry_code NULL, APPROVED/approved_by NULL, RETIRED/retired_by NULL), each with direct-SQL UPDATE and INSERT rejection. `f02_lineage_engine` covers metadata-created, clean MigrationRunner v1–v19 and historical-v9 continuation v10–v20 fixtures. Valid controls, guard idempotency and preflight fail-closed behavior are also represented.
- **F-03 / CanonicalApproval defaults:** `test_canonical_approval_database_defaults_match_metadata_and_both_migrations` compares omitted-field direct-SQL defaults and ORM inserts across metadata-created, clean and historical-v9 schemas.
- **F-04 / Jalali physical guards:** `test_jalali_guards_reject_invalid_direct_sql_insert_and_update` exercises MarketDaily and FXRate direct-SQL incomplete tuples, impossible dates and invalid updates on both clean and historical-v9 migrated fixtures, with valid leap-year controls.
- **P-A02 migration attribution:** Migration10/11 creates unique partial Jalali identity indexes and incomplete-tuple guards; Migration12/13 adds full date-validity triggers. The ORM CHECK vs migration DDL-shape difference remains, with source-level compensating enforcement.

### Remaining test-source gaps

- **F-01 / P-A01 remains absent:** no fixture starts from a pre-v2 legacy database with all three FK columns absent, applies migration 2, and proves FK-list, orphan rejection and ON DELETE SET NULL behavior.
- Full physical schema inventory across every active table/index/FK/CHECK/trigger and all supported historical database variants remains incomplete.
- Template-root rebuild complete contract and external-object preservation policy remain partial; the new Task 013 matrix does not close those Package A items.

### Execution status

The previously recorded owner-run `13 passed` result predates the expanded matrix. No owner-run output for the new tests is recorded in this addendum. The source tests were inspected only; the agent did not run pytest, migration, SQLite or PRAGMA. Task 001 remains PARTIAL.