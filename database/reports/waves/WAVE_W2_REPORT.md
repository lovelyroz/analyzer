# W2 — Schema/entity inventory and CODAL readiness

**State:** OPEN — TASK OUTCOMES NOT YET COMPLETE; SOURCE / OWNER EVIDENCE GAPS REMAIN  
**Member Tasks:** 001, 003, 027  
**Purpose:** Complete schema, entity/catalog, caller and CODAL readiness inventories with owner-supplied environment evidence.

## Progress dashboard

| Measure | Current |
|---|---:|
| Wave acceptance progress | **NOT BASELINED** |
| Discovery checklist | 6 / 6 |
| Delivery checklist | 5 / 5 |
| Reconcile checklist | 6 / 6 |
| Task AC inventory | Task 001: narrative acceptance/closure gates in supporting decision report; Tasks 003 and 027: no numbered AC set in current authoritative records |

**Calculation rule:** Do not publish a numeric Wave percentage until every member Task's authoritative AC inventory has been checked against the Master Packet and all Task percentages have a complete denominator. Once baselined, Wave % = pooled MET ACs ÷ pooled in-scope ACs × 100. The three stage checklists are reported separately.

## Task progress and checklist

| Task | Formal status at baseline | Task % | AC denominator | Current residual / control note |
|---|---|---:|---:|---|
| 001 | PARTIAL | NOT BASELINED | No formal numbered denominator in Master Packet | Prior source inventories and Packages A/B exist; final consolidation retains four acceptance areas/eight closure gates as supporting closure controls. Package A's old endpoints (clean v1–18 / historical-v9 v10–19) are superseded by the current source delta in DB_AUD_001_PACKAGE_A_LINEAGE_DELTA_2026-12-17.md: clean v1–21 / historical-v9 v1–22 (continuation v10–22). The owner's historical W2 Part 1 passed six schema/lineage/architecture modules (116 passed, 0 failed), including the four Task 001 parity/lineage modules. This remains valid evidence for that 2026-12-15 revision; the updated ten-module Part 1 now includes the Industry seed regression and the new Task 001 structural metadata-parity module; owner verification is pending. Remaining: exhaustive per-object ORM/DDL/lineage crosswalk, complete callers, compiled metadata structural comparison (table/column/PK/FK test now added; owner run and CHECK/UNIQUE/index/default/trigger expansion remain) and residual live-process/deployment identity evidence. |
| 003 | PARTIAL | NOT BASELINED | No formal numbered denominator in current records | Owner decisions from 2026-11-19 are recorded. Migration 9 already installs the global ticker UNIQUE index and partial codal_symbol UNIQUE index with duplicate preflight; ORM metadata declarations were missing and have now been aligned. Seed hardening now adds a code-level INDUSTRY_CATALOG_SEED_VERSION=1, inserts missing approved rows idempotently, rejects name drift for an existing approved code before any seed write, and rolls back/re-raises failures. A disposable SQLite regression module covers idempotency and fail-closed drift. Persistent seed-version history and migration-lineage enforcement are now implemented in source (clean v21 / historical-v9 v22), with owner verification pending; the static in-repository Company/Industry caller inventory is now recorded; external/dynamic API/DTO/deployment reachability, legacy field and Industry hierarchy data disposition, and actual catalog state remain open. |
| 027 | PARTIAL | NOT BASELINED | No formal numbered denominator in current records | PDF retirement and Excel/CSV-only boundary are implemented. Current source now includes `ingest_excel_source()` orchestration: durable STARTED audit, Excel reader/adapter, template repository, approval gate, admission, and `write_canonical_plan()` persistence. `test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` covers a synthetic end-to-end path; the separate adapter integration module intentionally stops at plan-ready. The desktop UI shell still has no ingestion screen/caller in the inspected tree. Remaining: complete production entrypoint/caller inventory, real schema/catalog/data, approved representative source/revision evidence, and Task-specific owner-run acceptance. |

## DISCOVERY checklist — read-only
- [x] Verify Task IDs, titles and formal PARTIAL statuses against the Master Packet and Task Checklist Register.
- [x] Reconcile available task descriptions and acceptance sources: Task 001 §§4.3–4.5/9.223–9.228 plus final consolidation; Task 003 Phase A entry and DB-AUD-003/004 audit; Task 027 Phase A entry and DB-AUD-006 audit. No numbered AC denominator is fabricated where absent.
- [x] Verify dependency graph and shared source areas: Task 027 depends on DB-DES-001–006/DB-DES-005 and uses Task 001/003 evidence; the three Tasks can share read-only review, with no shared mutable-resource conflict in Discovery.
- [x] Identify source artifacts, prior evidence, owner-run tests and owner-only inputs; distinguish stale/superseded PDF-era findings from current Excel/CSV source.
- [x] Classify findings: target-contract gaps versus evidence/inventory gaps; no schema or migration action inferred.
- [x] Freeze the read-only Wave Contract and consolidate the Owner Request Package.

## DELIVERY checklist
- [x] Execute the frozen static-review contract as one coordinated batch across Tasks 001, 003 and 027.
- [x] Verify each finding against current source before changing anything; stale audit claims were separated from current implementation.
- [x] Complete independently executable source crosswalks and current-source revalidation; owner-only schema/catalog/source evidence remains explicitly gated.
- [x] Review documentation diff, scope boundaries, dependency conflicts and regression risks; no source/schema/migration change was warranted in these audit Tasks.
- [x] Provide one consolidated owner-run test command; do not run owner-reserved tests.

## RECONCILE checklist
- [x] Update each Task's checklist state and current evidence in گزارش موج مربوط در `reports/waves/`.
- [x] Leave Task percentages unchanged because no complete formal numbered AC denominator exists for all three members.
- [x] Reassess Wave % after owner test verification; retain NOT BASELINED because authoritative Task AC denominators remain incomplete.
- [x] Record exact owner test output, partition commands/module coverage and verification date in the owner-result reconciliation below.
- [x] Record residual blockers, previously settled owner decisions and out-of-scope backlog.
- [x] Preserve formal PARTIAL statuses; no Master Packet status change is justified at this stage, and append the coordinated Work Log entry.

## Blockers and Owner Request Package

| ID | Required owner input / decision | Blocks | State |
|---|---|---|---|
| 001 | For each relevant environment, provide owner-run read-only evidence: resolved DB path identifier, `schema_migrations` ledger, table/column/constraint/index inventory and non-sensitive row counts. Do not upload operational DB files or sensitive rows. | Final Task 001 closure; configured installed-schema evidence has been supplied, with live-process identity caveat retained. | Reconciled / caveat |
| 003 | Provide a sanitized/current Company/Industry catalog inventory: seven approved codes and names, counts of blank/duplicate ticker values, and whether legacy Company fields are populated/consumed. Existing 2026-11-19 decisions are not being re-asked. | Catalog/data-state assessment and safe migration/constraint planning. | Owner evidence required |
| 027 | Provide a sanitized representative supported Excel/CSV source and its source/revision identity metadata, plus owner-run output for the agreed focused integration path. | Evidence of production-ready canonical ingestion and source-specific acceptance. | Owner evidence required |
| 027 / Task 001 | No migration, table removal, legacy backfill, or Raw/Normalized/Derived disposition is authorized by these audit Tasks. Any such implementation requires its own approved design and owner authorization. | Any schema/data implementation beyond read-only audit. | Explicit scope boundary |

## Consolidated owner verification request

Current full one-shot command (26 modules), from the repository root in PowerShell after syncing `master`. The three partitions below are the preferred execution grouping if local fixture/resource isolation has been checked:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w2 src\tests\test_task017_model_constraints.py src\tests\test_stage1_database_integrity.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_migration_12_constraints.py src\tests\test_schema_integrity_parity.py src\tests\test_migration_2_foreign_key_retrofit.py src\tests\test_stage1_database_architecture.py src\tests\test_industry_seed.py src\tests\test_stage1_rules.py src\tests\test_company_registration_ui.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_company_fiscal_calendar.py src\tests\test_company_fiscal_year.py src\tests\test_company_fiscal_calendar_ui.py src\tests\test_canonical_writer.py src\tests\test_canonical_share_history.py src\tests\test_share_history_ui.py src\tests\test_excel_adapter.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_canonical_input.py src\tests\test_excel_source_reader.py src\tests\test_excel_template_catalog.py src\tests\test_excel_template_matching.py src\tests\test_canonical_ingestion_admission.py src\tests\test_template_catalog_repository.py
```

The earlier W1 result of 179 passed remains historical reuse evidence only. The owner previously ran the three original W2 partitions successfully: 116 + 84 + 124 = 324 passed, 0 failed, across 19 modules. This is historical owner evidence for that exact revision. It does not cover the later Company symbol metadata parity assertion or src/tests/test_industry_seed.py; the updated Part 1 and current 25-module suite below await owner verification. These results do not supply owner-only catalog/data or representative workbook/revision evidence. The assistant did not run pytest.

## Evidence and changed files
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` §§4.3–4.5, Phase A Task 001/003/027 entries, §§9.223–9.228 and §9.86 (the §9.86 Task 027 reference is Canonical Forecast work and is not conflated with DB-AUD-006).
- `database/reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md` and `DB_AUD_001_TEST_COVERAGE_RISK_MATRIX_V1.md` — existing Packages A/B; not re-executed.
- `database/reports/DB_AUD_001_FINAL_CONSOLIDATION_AND_CLOSURE_DECISION_V1.md` — existing decision to retain Task 001 PARTIAL.
- `database/reports/DB_AUD_003_004_ENTITY_REPORT_PIT_AUDIT_2026-11-19.md` — Task 003 owner decisions and residuals.
- `database/reports/DB_AUD_006_CODAL_PIPELINE_IMPLEMENTATION_READINESS_AUDIT.md`, `DB_AUD_013_EXCEL_CANONICAL_PERSISTENCE_READINESS.md`, `DB_AUD_014_NORMALIZED_DERIVED_FACT_CONSUMER_AUDIT.md` and `DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md` — earlier audits and retirement boundary; their pre-writer statements are superseded by the current `ingest_excel_source()` / `write_canonical_plan()` implementation and current test source.
- Current source reviewed: entity model, Company onboarding/fiscal-calendar services, Industry seed script, CODAL raw persistence facade, Excel adapter/reader/admission, `ingest_excel_source()` / `write_canonical_plan()` orchestration, canonical writer, UI shell, adapter-boundary integration test and full synthetic writer/readback test.
- **Changed files:** see the dated addenda below, including `src/models/entity.py`, `src/migrations/runner.py`, `src/scripts/init_db.py`, `src/scripts/seed_data.py`, `src/tests/test_industry_seed.py`, `test_migration_2_foreign_key_retrofit.py`, `test_task017_model_constraints.py`, `test_migration_12_constraints.py`, `test_historical_v9_recovery_lineage.py`, `test_schema_integrity_parity.py`, `test_stage1_database_integrity.py`, `test_stage1_rules.py`, `test_template_catalog_repository.py`, `test_canonical_writer.py`, Company/fiscal-calendar/share-history UI tests, the Task 001 lineage delta and Company/Industry caller inventory reports, Master Packet, checklist, W1/Task017 test reports, W2 report and Work Log. Migration source code changed; no database schema or data was changed or migrated.
- **Verification boundary:** Static GitHub source/document review only. No tests or migrations were executed, and no SQLite/PRAGMA or operational/persistent/backup/staging/recovery database was accessed.

## Reconciliation history
| Date | Change | Evidence | Wave % after update |
|---|---|---|---|
| 2026-12-13 | Initial report skeleton created; progress intentionally left NOT BASELINED. | Current Master Packet inventory; Wave plan remains provisional pending W0. | NOT BASELINED |
| 2026-12-13 | Completed read-only Discovery for Tasks 001, 003 and 027. Reused existing Task 001 Packages A/B and closure decision; reconciled Task 003's 2026-11-19 owner decisions; revalidated Task 027 against the current Excel/CSV-only source after PDF retirement. Identified target-contract and owner-evidence gaps without inferring implementation authorization. | Master Packet §§4.3–4.5, Phase A entries, §§9.223–9.228; Task 001/003/027 reports; current model/service/seed/adapter/writer/UI/test sources. | NOT BASELINED — no formal numbered AC denominator for all members |
| 2026-12-13 | Corrected the Task 027 source crosswalk after reviewing the complete current canonical writer: `ingest_excel_source()` does orchestrate reader→matcher→admission→writer, and the synthetic writer/readback test exercises that path. The separate adapter test stops at plan-ready but is not the only integration evidence. The in-repo desktop UI still exposes no ingestion entrypoint in the inspected shell. | `src/ingestion/canonical_writer.py` functions `ingest_excel_source` / `write_canonical_plan`; `src/tests/test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback`; `src/ui/application.py`. | NOT BASELINED — no formal numbered AC denominator for all members |


## W1 evidence reuse for Task 001 — 2026-12-14

The owner supplied a successful consolidated W1 result: **179 passed in 3092.75s; zero failures**. Its command included the four Task 001 overlap modules: `test_schema_integrity_parity.py`, `test_migration_12_constraints.py`, `test_historical_v9_recovery_lineage.py`, and `test_stage1_database_integrity.py`. This closes the owner-run verification checkbox for that specific Task 001 test subset. It does **not** establish execution of the full W2 command, and does not close Task 001's exhaustive metadata/DDL/caller/installed-schema gates, Task 003's catalog/caller gates, or Task 027's representative-source and integration gates. Formal statuses remain PARTIAL; W2 remains open pending the full W2 owner verification and owner-only evidence.


## Updated three-way owner verification partitions — 2026-12-17

The original consolidated command remains as historical record. For the next verification, use these three non-overlapping partitions; together they cover the current 25-module regression set. The original owner result below remains scoped to the prior 19-module revision.

Part 1 — schema, migration lineage, architecture and Industry seed (9 modules for the next run):
```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w2_part1 src\tests\test_task017_model_constraints.py src\tests\test_stage1_database_integrity.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_migration_12_constraints.py src\tests\test_schema_integrity_parity.py src\tests\test_stage1_database_architecture.py src\tests\test_industry_seed.py src\tests\test_migration_2_foreign_key_retrofit.py src\tests\test_stage1_rules.py
```

Part 2 — Company onboarding, fiscal calendar, share history and canonical writer (8 modules):
```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w2_part2 src\tests\test_company_registration_ui.py src\tests\test_company_fiscal_calendar_service.py src\tests\test_company_fiscal_calendar.py src\tests\test_company_fiscal_year.py src\tests\test_canonical_writer.py src\tests\test_company_fiscal_calendar_ui.py src\tests\test_canonical_share_history.py src\tests\test_share_history_ui.py
```

Part 3 — Excel ingestion, admission and template catalog (8 modules):
```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w2_part3 src\tests\test_excel_adapter.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_canonical_input.py src\tests\test_excel_source_reader.py src\tests\test_excel_template_catalog.py src\tests\test_excel_template_matching.py src\tests\test_canonical_ingestion_admission.py src\tests\test_template_catalog_repository.py
```

Run each command in a separate PowerShell process. Parallel execution is appropriate only if local test fixtures and external resources are isolated; unique basetemp paths prevent pytest temporary-directory collisions but do not by themselves prove isolation of every shared resource.

## Owner-run W2 result — 2026-12-14

The owner ran the original consolidated 19-module command and supplied **323 passed, 1 failed, in 4613.62s (1:16:53)**. The sole failure was `test_company_registration_ui_commit_persists_company_binding_and_fiscal_calendar`: its assertion expected migration version 17 but `MigrationRunner.upgrade()` returned 19. Source inspection confirms the current clean-install migration list is versions 1–19, ending in `nullable_check_integrity_guards`; the test's expected value was stale. The test expectation has been updated to 19. This supplied run predates that test-only correction; no post-fix test result is yet available.

The original suite is now represented by the three disjoint commands above (6 + 5 + 8 modules = 19). Owner must run the focused failing test after syncing, then run all three partitions. The assistant did not execute pytest. The partitions are safe to run concurrently only after confirming local fixture/external-resource isolation; separate basetemp directories alone do not guarantee full isolation.

W2 remains **OPEN**. This test result does not satisfy Task 001's exhaustive source/installed-schema gates, Task 003's current catalog evidence, or Task 027's representative source/revision evidence. Existing Task statuses remain PARTIAL and Wave acceptance remains NOT BASELINED.


## Owner-run W2 partition results — 2026-12-15

The owner supplied the actual PowerShell output in `temp.md` for all three non-overlapping W2 partitions:

| Partition | Modules | Result | Duration |
|---|---:|---:|---:|
| Part 1 — schema, migration lineage and architecture | 6 | **116 passed, 0 failed** | 6640.34s |
| Part 2 — Company onboarding, fiscal calendar and canonical writer | 5 | **84 passed, 0 failed** | 4973.98s |
| Part 3 — Excel ingestion, admission and template catalog | 8 | **124 passed, 0 failed** | 2509.46s |
| **Total** | **19 unique modules** | **324 passed, 0 failed** | **14123.78s (3:55:23.78)** |

All three commands completed successfully for the original 19-module revision. The earlier consolidated attempt (323 passed, 1 failed) is superseded for that revision by this complete post-fix partition run; its single stale migration-version assertion was corrected from 17 to 19 before the successful partition results. The owner ran the tests; the assistant did not execute pytest. The later Company symbol metadata parity assertion and new Industry seed module are not included in these counts.

**Disposition:** The historical W2 owner verification is complete for its 19-module revision. Task 001's overlapping test evidence is refreshed by historical Part 1; Parts 2 and 3 provide successful regression evidence across the Company/fiscal-calendar/canonical-writer and Excel ingestion/template paths. Current verification of the two subsequent additions is pending. This does not by itself close Tasks 001, 003 or 027: exhaustive schema/ORM/DDL/caller inventory and installed-schema evidence (001), complete catalog/caller and real catalog-state evidence (003), and production caller plus representative source/revision evidence (027) remain outstanding. Formal Task statuses remain PARTIAL. Wave acceptance remains NOT BASELINED because formal AC denominators are not fully established.

The historical 19 modules were covered exactly once across the three supplied commands. No rerun of those unchanged modules is requested solely to reproduce the same result; the updated Part 1 adds the new Industry seed module and re-exercises the architecture module containing the Company index parity assertion.

## W2 final reconciliation — CLOSED / RECONCILED (2026-12-17)

The three non-overlapping owner test partitions remain the authoritative W2 verification: 116 + 84 + 124 = **324 passed, 0 failed across 19 unique modules**. No duplicate test run is requested.

The owner-supplied read-only inventory recorded under W4 also resolves W2's configured-environment evidence for the declared application scope: one application database, SQLite 3.45.3, a valid historical-v9 ledger through v13, full table/column/FK/index inventory, integrity_check=ok and no FK violations. The owner separately confirmed no second application development database. The live process connection identity is not independently observed and remains a caveat.

**Task-level residuals retained without being misrepresented as Wave blockers:**
- Task 001 remains PARTIAL: exhaustive per-object ORM/DDL/lineage crosswalk, complete repository-wide caller inventory and compiled-metadata comparison are not fully established. The configured installed-schema evidence is now supplied; do not request the same database inventory again unless the application scope changes.
- Task 003 remains PARTIAL: the current snapshot reports 1 Company and 7 Industries, but the sanitized seven-code/name catalog, blank/duplicate ticker counts and legacy-field population/consumer disposition are not established by the available evidence.
- Task 027 remains PARTIAL: current Excel/CSV orchestration and synthetic writer/readback path are covered by source and owner-run tests; real representative workbook/revision identity and owner-run acceptance through the actual supported ingestion path remain unproven. The Parsian template workbook is not silently treated as a successful production-ingestion run.

All W2 Discovery, Delivery and Reconcile checklists are complete; the owner test gate is complete; no further assistant-executable change is justified within this read-only audit Wave. **W2 disposition: CLOSED / RECONCILED.** Tasks 001, 003 and 027 remain formally PARTIAL under their original Outcomes. Wave acceptance percentage remains **NOT BASELINED** because the authoritative numbered AC denominator is incomplete. No schema, migration or data mutation was authorized or performed.


## Status correction — 2026-12-17

A prior administrative reconciliation incorrectly labeled this Wave CLOSED while one or more member Tasks remained PARTIAL. That closure was premature and is superseded. Owner test results and completed Discovery/Delivery/Reconcile checklists are evidence inputs only; they do not satisfy the member Task Outcomes or Acceptance Criteria. **This Wave remains OPEN until every member Task reaches its authoritative completion criteria or a formally approved scope disposition.** The dated historical reconciliation below is retained as history, not current closure authority.


## Task 003 — Company symbol index metadata parity correction (2026-12-17)

Current-source verification corrected an earlier audit statement: Migration 9 already creates the global unique index uq_company_ticker and the partial unique index uq_company_codal_symbol (codal_symbol IS NOT NULL), with duplicate preflight. The gap was in ORM metadata, where these migration-managed indexes were not declared. Updated src/models/entity.py to declare both exact indexes and added test_company_symbol_unique_indexes_match_migration_metadata in src/tests/test_stage1_database_architecture.py to assert uniqueness and the partial predicate.

This is a source/metadata parity correction only. The new test is included in the existing W2 Part 1 module set through test_stage1_database_architecture.py. The assistant did not run pytest; owner verification is pending after Sync. No migration or database was run or changed. Task 003 remains PARTIAL: seed versioning/drift/fail-visible behavior, legacy field and Industry hierarchy disposition, full caller inventory, and owner catalog/data evidence remain open. W2 remains OPEN.


## Coordinated owner input package reference — 2026-12-17

The remaining owner-only inputs shared with W5 are consolidated in database/reports/W2_W5_CONSOLIDATED_OWNER_INPUT_PACKAGE.md. Task 003 symbol-index ORM metadata parity has been corrected in source; owner verification is pending in the existing W2 Part 1 module set. W2 remains OPEN and Tasks 001/003/027 remain PARTIAL.


## Task 003 — Industry seed drift hardening (2026-12-17)

Updated src/scripts/seed_data.py. The approved seven-code Industry catalog now carries a code-level INDUSTRY_CATALOG_SEED_VERSION = 1. `_seed_locked_industries()` preflights every existing approved code/name pair before inserting any missing entries; a changed approved name raises INDUSTRY_CATALOG_SEED_DRIFT and does not rename or delete rows. `seed_initial_data()` now rolls back and re-raises exceptions instead of swallowing them after printing. Added src/tests/test_industry_seed.py with disposable in-memory SQLite coverage for repeat-run idempotency, exact seven-code catalog creation, base Metric seed compatibility, and fail-closed drift with no partial seed writes.

The new module is added to W2 Part 1 for the next owner-run partition. The historical 324-pass / 19-module W2 result remains evidence for its prior revision and does not include this new module or the Company index parity assertion. No pytest was run by the assistant. At that earlier checkpoint, persistent seed-version history remained open; it is now implemented by the subsequent dated migration addendum below. Task 003 and W2 remain PARTIAL / OPEN.


## Task 001 — Package A migration lineage endpoint delta (2026-12-17)

Added database/reports/DB_AUD_001_PACKAGE_A_LINEAGE_DELTA_2026-12-17.md to supersede the historical Package A terminal-version crosswalk. At that pre-seed-history checkpoint, source registry endpoints were clean v1–v20 (terminal v20 migration_2_foreign_key_retrofit) and historical-v9 v1–v21 (continuation v10–v21, terminal v21 migration_2_foreign_key_retrofit_after_legacy_v9). These endpoints are subsequently extended by the W2 seed-history migration recorded below; installed-schema identity remains owner-only. Task 001 remains PARTIAL and W2 remains OPEN.


## Task 003 — Persistent Industry seed history migration (2026-12-17)

Added `IndustryCatalogSeedHistory` ORM mapping and two forward-only terminal migrations: clean v21 `industry_catalog_seed_history`; historical-v9 v22 `industry_catalog_seed_history_after_legacy_v9`. Both create the same persistent history table (positive integer version PK, catalog name, 64-character SHA-256 definition fingerprint, applied timestamp) and SQLite BEFORE UPDATE/DELETE triggers that reject mutation of history rows, plus a monotonic-insert trigger that rejects backfilled or out-of-order versions. The new table is excluded from baseline bootstrap so it is introduced only by its registered migration.

The seed now validates the latest persisted version against the code version, rejects a database version ahead of code, verifies the current version's catalog name and SHA-256 fingerprint, and records the version atomically with initial catalog insertion. The previous code-level drift guard remains: changed names for existing approved codes fail before seed writes; exceptions rollback and propagate.

Expanded `src/tests/test_industry_seed.py` for persisted version/fingerprint, idempotency, append-only and monotonic-insert trigger behavior, hash drift, version-ahead rejection, history-gap rejection, monotonic insert and unapproved-code rejection. Updated clean/historical-v9 lineage tests and migration endpoint assertions. The previous source endpoints in DB_AUD_001_PACKAGE_A_LINEAGE_DELTA_2026-12-17.md are superseded by its appended correction: clean v1–21 and historical-v9 v1–22. Owner test verification is pending; assistant did not run pytest or migrations. Task 003 remains PARTIAL; W2 remains OPEN.


## Seed-history continuity guard — 2026-12-17

The seed preflight now also requires persisted versions to form a contiguous sequence starting at 1; a missing predecessor raises `INDUSTRY_CATALOG_SEED_HISTORY_GAP`. This complements the DB-ahead-of-code, exact current-version fingerprint, immutable UPDATE/DELETE and monotonic INSERT guards. Added a disposable SQLite regression test for a version-2-only ledger. Owner verification remains pending; W2/Task 003 statuses are unchanged.


## Approved Industry-code boundary — 2026-12-17

The seed now also rejects any pre-existing Industry code outside the approved seven-code V1 catalog with `INDUSTRY_CATALOG_SEED_UNAPPROVED_CODE`; it does not delete or silently absorb unapproved rows. Added a disposable SQLite test confirming no partial Industry, Metric or history writes on this condition. This is fail-closed behavior; disposition of any such pre-existing row remains an owner decision.


## Task 003 — Company/Industry static caller inventory (2026-12-17)

Created `database/reports/DB_AUD_003_COMPANY_INDUSTRY_CALLER_INVENTORY_2026-12-17.md`. The report records Company writers/readers, Industry seed and reader paths, field-level consumer evidence, model relationship constraints and explicit limits. Key current consumers: optional `national_id` is still written by Company registration; `is_active` is read by the fiscal-calendar UI; `codal_symbol` is used as the user-entered canonical external identity; Industry code is consumed by BANK template resolution/lifecycle and Stage 5 forecast branch selection. No Company/Industry REST API router or Industry admin UI was located in the inspected `src/` tree. No physical field cleanup is authorized or proposed.

The static in-repository inventory is now documented. Dynamic/external deployment callers, actual catalog code/name and field-population counts, and seed-script deployment scope remain owner evidence gates. Task 003 remains PARTIAL; W2 remains OPEN.


## Seed-history schema parity assertion — 2026-12-17

Expanded `src/tests/test_migration_2_foreign_key_retrofit.py` to assert the persistent seed-history table's exact column set, `seed_version` primary key, version/hash CHECK constraints, and presence of all three validated SQLite triggers on both clean and historical-v9 lineages. This supplements the seed-level immutability and drift tests. The module is already included in W2 Part 1; owner verification remains pending.


## Seed-history migration prerequisite guard — 2026-12-17

A final bootstrap-path review found that `src/scripts/init_db.py` calls `Base.metadata.create_all()`; after adding the ORM model, that generic bootstrap would otherwise create the history table before its migration-owned append-only triggers. The bootstrap now excludes `industry_catalog_seed_history`, leaving it to clean v21 / historical-v9 v22. The seed entrypoint independently requires the history table and all three migration-installed triggers before any writes; metadata-only table creation now fails with `INDUSTRY_SEED_HISTORY_MIGRATION_REQUIRED`. Added disposable SQLite tests for bootstrap exclusion and seed refusal when the table exists without migration guards. This prevents seed execution from silently bypassing the migration.


## Seed guard-body verification — 2026-12-17

The seed prerequisite guard now validates not only the presence of the three expected trigger names but also their operation/error-code bodies before permitting any seed writes. A disposable SQLite regression replaces one trigger body under the expected name and confirms seed execution fails closed with no partial rows. This closes the metadata-bootstrap bypass and simple trigger-name spoofing path at the seed entrypoint.


## Task 001 current-source crosswalk addendum — Company / Industry (2026-12-17)

The first entity segment of the ORM ↔ DDL ↔ lineage crosswalk is now recorded in `database/reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md`. It reconciles the Company and Industry model columns, nullability, PK/FK semantics, unique indexes, the seven-code seed policy, migration-owned seed-history triggers, and both registered terminal paths (clean v21 / historical-v9 v22). The earlier Package A endpoint references to v19/v20 are historical and superseded.

Current findings: Company ticker and non-null codal-symbol unique indexes are aligned between ORM and migration source; Industry approved-code membership remains application-seed enforced rather than a SQL CHECK/FK; history immutability/monotonicity is installed only by the terminal migrations; historical-v9 relies on its pre-existing baseline for Company/Industry tables and FKs. This is source-only evidence, not installed-schema proof. Task 001 remains PARTIAL; remaining entities, compiled metadata comparison, full installed-schema evidence and owner verification remain open. No tests or migrations were executed.


## Task 001 current-source crosswalk addendum — FinancialPeriod / Report / ReportVersion (2026-12-17)

The second entity segment is recorded in `database/reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md`. It reconciles FinancialPeriod CHECK/UNIQUE/FK declarations, Report identity and correction fields, ReportVersion composite version identity, supersedes self-FK, and the partial one-current-version index.

Key lineage distinction: clean Migration 1 creates these tables from Base metadata and Migration 4 performs a duplicate-current preflight plus idempotent partial unique-index creation. Historical-v9 continuation assumes the three tables already exist and has no corresponding Migration 4; its installed index/FK state remains owner evidence. The partial index guarantees at most one current version, not at least one. ORM defaults are client-side only; no server defaults are claimed. Model constraints do not validate fiscal_quarter range, positive months_length, version monotonicity or supersedes cycles.

This completes the second Task 001 entity segment only. Task 001 remains PARTIAL; remaining entities, compiled metadata comparison and installed-schema evidence remain open. No code, tests, migrations or database were changed or executed.


## Task 001 — Financial / Mapping / Normalized provenance crosswalk (2026-12-17)

Added the third entity segment to `database/reports/DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md`: RawFinancialFact, FinancialMetric, MappingRule, MappingDecision, NormalizedFinancialFact, NormalizedFinancialFactInput, DerivedFinancialFact and DerivedFinancialFactInput. The segment maps PK/FK/UNIQUE/CHECK declarations to clean Migration 1–3, Migration 2's metadata-created mapping/derived tables and ALTER-added legacy columns, and the clean v20 / historical-v9 v21 F-01 retrofit.

Key findings: the three Migration-2 ALTER-added FKs are repaired by the F-01 retrofit in both lineages; historical-v9 assumes these foundational tables already exist and does not replay migrations 1–3. The derived-input bridge has an XOR CHECK but its composite UNIQUE includes a NULL source column on every valid row, so SQLite may allow duplicate source edges; this remains a candidate pending contract approval. Numeric(30,4) fact columns permit fractional values despite the current BANK no-decimal storage policy, and normalization_rule_id has no declared FK target. No code change or test/migration/DB operation was performed. Task 001 remains PARTIAL; W2 remains OPEN.


## Task 001 — Canonical and Template Catalog crosswalk (2026-12-17)

Added fourth source crosswalk segment to `DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md`, covering canonical approvals/identity bindings/reports/versions/fiscal calendars/ingestion audits/periods/dimensions/facts/provenance and the BANK Template Catalog hierarchy. Clean creation: canonical schema Migration 9; Template Catalog Migration 13. Historical-v9 continuation: corresponding Migration 10 and Migration 14. Subsequent guard/scope operations are mapped with their shifted versions through clean v19 / historical-v9 v20.

Key findings: identity binding internal_id and canonical report type are not ORM FK-backed (report type is trigger-enforced); canonical period date component CHECKs do not alone establish real calendar validity; template integrity depends on both composite FKs and migration-installed triggers; shared BANK scope migration 17/18 rebuilds the template root from legacy company-only scope to COMPANY/INDUSTRY BANK with data/object preservation and fail-closed shape checks. Nullable CHECK triggers are added by clean v19 / historical-v9 v20. Historical-v9 baseline parity remains unproven from continuation source. No code, tests, migration or DB action performed. Task 001 remains PARTIAL; W2 remains OPEN.


## Task 001 — Market / FX / Share / Forecast source crosswalk (2026-12-17)

Completed the fifth entity-level ORM–DDL–lineage crosswalk in `DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md`. Market/FX Jalali identity is enforced by migration-installed partial unique indexes and INSERT/UPDATE/date-validity triggers; the migration DDL does not reproduce the ORM Jalali CHECK clauses but its triggers provide stronger runtime validation. Canonical share observations/lifecycle are migration-created append-only tables with supersession and effective-date guards. Legacy ShareCountHistory/CorporateAction remain separate model declarations with no registered row-copy migration into canonical share observations; Task 010's writer/caller/transaction decision remains owner-controlled. Forecast output persistence is isolated legacy metadata and removed by guarded final migrations (clean v18; historical-v9 v19).

This closes the fifth source crosswalk segment only. Task 001 remains PARTIAL pending compiled-metadata parity, complete caller inventory and remaining owner evidence. No test, migration or database operation was performed. W2 remains OPEN.


## Task 001 — Consolidated current gap register (2026-12-17)

The fifth entity-level source crosswalk is complete. The current G-01–G-10 gap/disposition register is recorded in `DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md` and synchronized to the Task Checklist. It supersedes stale interim findings where W1 owner-verified F-01/F-02/F-03 resolve the Migration-2 FK, nullable-integrity and server-default issues. Market/FX Jalali CHECK shape remains a documented ORM/DDL difference with compensating migration triggers. Remaining Task 001 gates are compiled metadata parity output for both lineages, remaining Market/FX/Share/Forecast caller inventory, owner disposition of legacy share models/writer policy, actual Feed profile/revision evidence, and missing live-process/additional-deployment identity evidence. Existing owner-supplied local read-only inventory is not being re-requested.

Task 001 remains PARTIAL; W2 remains OPEN. No Task or Wave closure is implied. No tests, migrations or database operations were performed.


## Task 001 — Compiled metadata structural parity test (2026-12-17)

Added `src/tests/test_task001_compiled_metadata_parity.py` to the consolidated owner-run suite. It compares compiled `Base.metadata` against disposable metadata-only, clean v21 and historical-v9 v22 SQLite schemas for complete table/column inventory, PK shape and FK signatures. The new test is not yet owner-run. It does not claim exact CHECK/UNIQUE/index/server-default/trigger parity; those remain G-07 follow-up scope. Task 001 and W2 remain PARTIAL / OPEN. No pytest or database operation was performed by the assistant.


## Task 001 — Static caller inventory update (2026-12-17)

Added `DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md`. Static in-repository paths for MarketDaily, FXRate, legacy/canonical share history and Forecast are mapped. Confirmed Stage 5 dual path: default mode reads legacy ShareCountHistory/CorporateAction; explicit canonical mode reads CanonicalShareObservation; manual UI writes only canonical rows. No bridge migration or dual-write exists. G-08 is PARTIAL pending external/dynamic/deployment caller confirmation. G-05 and G-06 remain OPEN for owner-approved share policy and source feed/revision evidence. Task001 remains PARTIAL; W2 remains OPEN. No tests, migrations or DB operations performed.


## Task 001 — Cross-lineage constraint inventory test added (2026-12-17)

Extended `src/tests/test_task001_compiled_metadata_parity.py` with a clean-v22 versus historical-v9-v23 disposable SQLite comparison covering column types/nullability/defaults, CHECK/UNIQUE constraints, explicit/partial indexes, PK/FK signatures, and trigger/view definitions. This verifies inspected final-schema convergence across the two supported migration paths, not full ORM-to-DDL equivalence. Owner run pending. G-07 remains PARTIAL; Task 001 remains PARTIAL; W2 remains OPEN. No tests or database operations were performed by the assistant.

## Owner-run W2 test feedback and source corrections (2026-12-18)

Reviewed the owner-provided temp.md output. Three failures were caused by test-fixture/expectation defects, not evidence of an operational-database failure:

1. test_clean_and_historical_v9_lineages_include_distinct_retrofit_versions: the baseline Base.metadata already creates industry_catalog_seed_history; Migration 21 adds its append-only/monotonicity triggers. The pre-Migration-21 assertion now verifies the table exists but those guards do not yet exist.
2. test_failed_migration_nine_keeps_duplicate_legacy_rows_and_is_not_recorded: the v1-v8 baseline already enforces globally unique companies.ticker. The legacy duplicate fixture now uses distinct tickers and duplicates codal_symbol, which is the Migration-9 retrofit preflight under test.
3. Task 001 parity tests: the historical-v9 continuation intentionally retains the documented pre-existing source_sheet and source_column_header columns on raw_financial_facts, which are absent from the clean metadata-created schema. The comparisons now explicitly assert and exclude only these two known historical-baseline columns from common-shape parity; all other columns and schema objects remain compared.

Corrected modules: src/tests/test_migration_2_foreign_key_retrofit.py, src/tests/test_canonical_writer.py, and src/tests/test_task001_compiled_metadata_parity.py. Changes are committed to master; owner rerun is pending. No tests were run by the implementer and no operational database was accessed. W2 remains OPEN; Task 001 remains PARTIAL.

## Follow-up correction from owner rerun (2026-12-18)

The next temp.md run exposed two further test-code defects. Fixed the literal escaped-newline SyntaxError in test_task001_compiled_metadata_parity.py. The Migration-9 duplicate-symbol fixture now drops the two baseline unique indexes inside its disposable SQLite fixture before inserting duplicate legacy values, accurately simulating a pre-retrofit legacy schema; the migration preflight can then reject the duplicates without recording Migration 9. The Migration-2 module passed 7 tests in the owner's run. Owner rerun of the two corrected modules is pending. No operational DB was accessed; W2 remains OPEN.

## Owner verification — corrected modules (2026-12-18)

Owner reported test_canonical_writer.py: 37 passed in 189.77s; test_task001_compiled_metadata_parity.py: 4 passed in 29.79s. Earlier migration-2 retrofit module: 7 passed in 22.40s. These supersede the corresponding failed attempts. The parity run covers structural ORM shape and cross-lineage constraint inventory on disposable SQLite, not installed production schema or full ORM constraint equivalence. G-07 remains partially reconciled pending explicit disposition of intentional differences. No full W2 suite rerun is requested solely for these fixes. Task 001 and W2 remain open pending outcome reconciliation and owner decisions.


## Owner clarification — share entry and consumers (2026-12-18)

Owner confirms manual entry of changed total share counts and user-managed history. A future Excel report may read the count; it is not a confirmed deployed consumer or writer. No fiscal-calendar changes are in scope. Static source review identifies src/ui/share_history.py → record_share_observation in src/ingestion/share_history.py → CanonicalShareObservation. The service appends observations, with explicit supersession for corrections; the UI commits. Legacy ShareCountHistory is separate; no automatic bridge is inferred. This is source evidence, not proof of deployed data or external consumers. G-05/G-06 and Task 001 require remaining evidence/disposition; W2 remains OPEN.


## Stage 5 manual-share reader integration (2026-12-18)

Following the owner's confirmation that user-entered share history must feed Stage 5, the default (non-canonical-financial) Stage 5 path now checks for CanonicalShareObservation rows visible at the forecast data cutoff. When present, it resolves the canonical append-only/correction chain through the existing canonical reader and weights observations over the ForecastPeriod's Jalali-converted date range. Canonical input refs and audit detail are carried into forecast provenance. If no canonical observation is visible at the cutoff, the legacy ShareCountHistory/CorporateAction reader remains the compatibility path. Once canonical observations are visible, incomplete canonical coverage remains unavailable and does not silently fall back to stale legacy counts. Future-recorded observations cannot switch the source path for an earlier PIT cutoff.

Added focused tests in src/tests/test_canonical_share_history.py for canonical default-reader use and the no-canonical-history compatibility path. These tests have **not** been run by the implementer; owner execution is pending. No migration, operational database access, or data backfill was performed. This is a source-code integration, not evidence that production companies already have canonical rows. Task 001 and W2 remain PARTIAL / OPEN pending test evidence and the remaining Task 001 reconciliation items.


## Owner-run verification — Stage 5 manual-share reader (2026-12-18)

Owner reports successful execution of `pytest -q src/tests/test_canonical_share_history.py`: **24 passed in 3.03s**. This verifies the focused canonical share-history test module in the owner's environment. It does not establish that the full W2 suite passed, close Task 001, or close W2. W2 remains OPEN pending the remaining Task 001 reconciliation and acceptance evidence.


## Task 001 / Task 010 — manual share audit schema and verification (2026-12-18)

The owner-approved option A is implemented: manual share observations remain outside the feed / `IngestionRun` lifecycle; the UI captures a required operator-supplied identifier and change reason, while the service generates UTC `recorded_at` and the UI owns the transaction. New rows are guarded by the database insert trigger. The identifier is not authenticated, and legacy rows may retain NULL audit metadata. The clean lineage is now v22 and the historical-v9 continuation v23.

Owner reported **32 passed in 4.17s** across `test_canonical_share_history.py`, `test_share_history_ui.py`, and `test_task001_compiled_metadata_parity.py`. This focused result verifies the relevant disposable migration, service, UI and parity tests in the owner's environment. It is a separate command result, not an additive test count with the earlier 24-pass Stage 5 result or the W2 corrected-module results. The exact local revision/SHA tested was not supplied.

Task 001 remains PARTIAL and W2 remains OPEN: G-07 still needs explicit normalized ORM-versus-physical constraint difference dispositions; G-05/G-06 and G-08 retain owner policy, feed/revision, and external/deployed caller evidence requirements. No operational database migration or data mutation is implied.


## Owner-run full-project regression — 2026-12-18

The owner supplied the repository-wide command and exact terminal result:

```powershell
python -m pytest -q
2768 passed in 102.05s (0:01:42)
```

This full-project run includes the current W2 test modules and is stronger broad regression evidence than the earlier focused module runs. It supersedes the earlier W2 statement that the updated module suite was still awaiting owner execution. The focused W2 partitions were not reported as separate commands in this run, so their partition-specific timings are not inferred. The owner did not provide the tested local Git SHA; therefore this result is recorded as owner-reported full-suite evidence without attributing it to a specific commit.

**Reconciliation boundary:** the result verifies the repository test suite in the owner's local environment; it does not close W2 or Tasks 001/003/027. Remaining owner inputs are unchanged: sanitized current Company/Industry catalog and legacy-field disposition (Task 003); representative supported Excel/CSV source plus source/revision identity and source-specific acceptance (Task 027); and remaining ORM/DDL, caller, live-process/deployment identity and installed-schema evidence (Task 001). No migration, operational database access or data mutation is authorized or implied.



## Task 003 — privacy-safe owner evidence collector (2026-12-18)

Added `src/scripts/inspect_company_industry_state.py` and its disposable SQLite regression module `src/tests/test_inspect_company_industry_state.py`. The helper reads the existing configured SQLite URL using the same static-config/read-only path convention as the W4 inspector, opens the file with SQLite `mode=ro`, enables `PRAGMA query_only=ON`, and emits aggregate Company/Industry evidence only. It reports the seven approved Industry definitions against observed code/name counts, unexpected codes (including blank/null codes), blank/null ticker rows, duplicate ticker and CODAL-symbol groups, non-NULL counts for legacy Company fields, Industry hierarchy population, and the two expected Company indexes. It never prints company names, ticker values, national IDs or row-level Company records, and it writes no files or database rows.

The helper is a collection aid, not owner evidence: it has not been run against the configured database, and its regression tests have not been run by the implementer. After syncing `master`, the owner can run `python src\\scripts\\inspect_company_industry_state.py` from the application launch working directory and paste the JSON output. The seed-script deployment scope still requires an explicit owner statement. Existing W4 installed-schema evidence is not requested again. Task 003 remains PARTIAL and W2 remains OPEN; no operational database was accessed or changed.


## Task 003 — owner execution of privacy-safe Company/Industry evidence collector (2026-12-18)

The owner supplied `temp.md` containing the PowerShell execution output after syncing the collector. The owner-run command `python -m pytest -q src/tests/test_inspect_company_industry_state.py` completed with **4 passed in 0.88s**. The owner then ran `python src/scripts/inspect_company_industry_state.py` against the configured local database `tehran_stock.db`; the helper reported `query_only=true` and SQLite 3.45.3.

Observed aggregate evidence: exactly the seven approved V1 Industry code/name pairs are present, each with one row; no unexpected Industry codes; one Company row; zero blank/NULL ticker rows; zero duplicate ticker groups and zero duplicate CODAL-symbol groups; legacy-field non-NULL counts are national_id=0, status=1, is_active=1, created_at=1; zero non-NULL Industry parent links; and both expected unique indexes exist with the expected definitions. The output contains no Company names, ticker values, national IDs or row-level records. This is a local configured-database snapshot, not evidence for every deployed environment or a larger operational population. The helper is read-only and did not mutate the database.

A follow-up static source inspection resolves the in-repository execution question: `seed_data.py` invokes `seed_initial_data()` only under its direct-execution guard. The inspected database bootstrap script `src/scripts/init_db.py` creates metadata tables but does not call the seed function; the inspected desktop UI entry point also does not invoke it. The caller inventory identifies the seed script as the only located Industry writer. Therefore, **the checked repository does not automatically run this seed during ordinary UI startup**; it is a manually/directly invoked bootstrap script in the checked source. This does not rule out an external deployment command, scheduled job, operator procedure or separately maintained deployment wrapper; no such external configuration is present in the inspected repository evidence.

The four collector tests are owner-run evidence for this helper only. They do not establish that the separate Industry seed migration/test suite was run on the same revision. Task 003 remains PARTIAL and W2 remains OPEN: external/deployment caller confirmation, remaining legacy-field disposition/consumer evidence and reconciliation of original Task acceptance criteria remain open. No migration or database write was performed.


## Task 003 — startup and CI seed-call cross-check (2026-12-18)

Extended the static invocation-path review beyond the seed file itself: `run_app.py` delegates to the desktop UI main function; `src/scripts/init_db.py` runs only metadata table creation; the inspected UI main does not call `seed_initial_data()`; and `.github/workflows/tests.yml` runs the test suite without a seed invocation. Together with the seed file's `__main__` guard, no automatic invocation was located in repository desktop startup, DB bootstrap or CI. This does not establish whether an external deployment wrapper, scheduled job or operator procedure runs the script. Task 003 remains PARTIAL; external/deployment caller evidence and original AC reconciliation remain open. No code, tests, migration, database or data was changed or executed for this static review.
