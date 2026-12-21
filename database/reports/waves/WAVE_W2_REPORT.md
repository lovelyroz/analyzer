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
| 001 | PARTIAL | NOT BASELINED | No formal numbered denominator in Master Packet | Prior source inventories and Packages A/B exist; final consolidation retains four acceptance areas/eight closure gates as supporting closure controls. Package A's old endpoints (clean v1–18 / historical-v9 v10–19) are superseded by the current source delta in WAVE_W2_REPORT.md — absorbed current lineage endpoint correction: clean v1–21 / historical-v9 v1–22 (continuation v10–22). The owner's historical W2 Part 1 passed six schema/lineage/architecture modules (116 passed, 0 failed), including the four Task 001 parity/lineage modules. This remains valid evidence for that 2026-12-15 revision; the updated ten-module Part 1 now includes the Industry seed regression and the new Task 001 structural metadata-parity module; owner verification is pending. Remaining: exhaustive per-object ORM/DDL/lineage crosswalk, complete callers, compiled metadata structural comparison (table/column/PK/FK test now added; owner run and CHECK/UNIQUE/index/default/trigger expansion remain) and residual live-process/deployment identity evidence. |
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
- `database/reports/WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence` and `WAVE_W2_REPORT.md — absorbed test-coverage/risk evidence` — existing Packages A/B; not re-executed.
- `database/reports/WAVE_W2_REPORT.md — absorbed Task 001 closure decision` — existing decision to retain Task 001 PARTIAL.
- `database/reports/WAVE_W2_REPORT.md — absorbed Entity/Report/PIT audit` — Task 003 owner decisions and residuals.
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

Added database/reports/WAVE_W2_REPORT.md — absorbed current lineage endpoint correction to supersede the historical Package A terminal-version crosswalk. At that pre-seed-history checkpoint, source registry endpoints were clean v1–v20 (terminal v20 migration_2_foreign_key_retrofit) and historical-v9 v1–v21 (continuation v10–v21, terminal v21 migration_2_foreign_key_retrofit_after_legacy_v9). These endpoints are subsequently extended by the W2 seed-history migration recorded below; installed-schema identity remains owner-only. Task 001 remains PARTIAL and W2 remains OPEN.


## Task 003 — Persistent Industry seed history migration (2026-12-17)

Added `IndustryCatalogSeedHistory` ORM mapping and two forward-only terminal migrations: clean v21 `industry_catalog_seed_history`; historical-v9 v22 `industry_catalog_seed_history_after_legacy_v9`. Both create the same persistent history table (positive integer version PK, catalog name, 64-character SHA-256 definition fingerprint, applied timestamp) and SQLite BEFORE UPDATE/DELETE triggers that reject mutation of history rows, plus a monotonic-insert trigger that rejects backfilled or out-of-order versions. The new table is excluded from baseline bootstrap so it is introduced only by its registered migration.

The seed now validates the latest persisted version against the code version, rejects a database version ahead of code, verifies the current version's catalog name and SHA-256 fingerprint, and records the version atomically with initial catalog insertion. The previous code-level drift guard remains: changed names for existing approved codes fail before seed writes; exceptions rollback and propagate.

Expanded `src/tests/test_industry_seed.py` for persisted version/fingerprint, idempotency, append-only and monotonic-insert trigger behavior, hash drift, version-ahead rejection, history-gap rejection, monotonic insert and unapproved-code rejection. Updated clean/historical-v9 lineage tests and migration endpoint assertions. The previous source endpoints in WAVE_W2_REPORT.md — absorbed current lineage endpoint correction are superseded by its appended correction: clean v1–21 and historical-v9 v1–22. Owner test verification is pending; assistant did not run pytest or migrations. Task 003 remains PARTIAL; W2 remains OPEN.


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

The first entity segment of the ORM ↔ DDL ↔ lineage crosswalk is now recorded in `database/reports/WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`. It reconciles the Company and Industry model columns, nullability, PK/FK semantics, unique indexes, the seven-code seed policy, migration-owned seed-history triggers, and both registered terminal paths (clean v21 / historical-v9 v22). The earlier Package A endpoint references to v19/v20 are historical and superseded.

Current findings: Company ticker and non-null codal-symbol unique indexes are aligned between ORM and migration source; Industry approved-code membership remains application-seed enforced rather than a SQL CHECK/FK; history immutability/monotonicity is installed only by the terminal migrations; historical-v9 relies on its pre-existing baseline for Company/Industry tables and FKs. This is source-only evidence, not installed-schema proof. Task 001 remains PARTIAL; remaining entities, compiled metadata comparison, full installed-schema evidence and owner verification remain open. No tests or migrations were executed.


## Task 001 current-source crosswalk addendum — FinancialPeriod / Report / ReportVersion (2026-12-17)

The second entity segment is recorded in `database/reports/WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`. It reconciles FinancialPeriod CHECK/UNIQUE/FK declarations, Report identity and correction fields, ReportVersion composite version identity, supersedes self-FK, and the partial one-current-version index.

Key lineage distinction: clean Migration 1 creates these tables from Base metadata and Migration 4 performs a duplicate-current preflight plus idempotent partial unique-index creation. Historical-v9 continuation assumes the three tables already exist and has no corresponding Migration 4; its installed index/FK state remains owner evidence. The partial index guarantees at most one current version, not at least one. ORM defaults are client-side only; no server defaults are claimed. Model constraints do not validate fiscal_quarter range, positive months_length, version monotonicity or supersedes cycles.

This completes the second Task 001 entity segment only. Task 001 remains PARTIAL; remaining entities, compiled metadata comparison and installed-schema evidence remain open. No code, tests, migrations or database were changed or executed.


## Task 001 — Financial / Mapping / Normalized provenance crosswalk (2026-12-17)

Added the third entity segment to `database/reports/WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`: RawFinancialFact, FinancialMetric, MappingRule, MappingDecision, NormalizedFinancialFact, NormalizedFinancialFactInput, DerivedFinancialFact and DerivedFinancialFactInput. The segment maps PK/FK/UNIQUE/CHECK declarations to clean Migration 1–3, Migration 2's metadata-created mapping/derived tables and ALTER-added legacy columns, and the clean v20 / historical-v9 v21 F-01 retrofit.

Key findings: the three Migration-2 ALTER-added FKs are repaired by the F-01 retrofit in both lineages; historical-v9 assumes these foundational tables already exist and does not replay migrations 1–3. The derived-input bridge has an XOR CHECK but its composite UNIQUE includes a NULL source column on every valid row, so SQLite may allow duplicate source edges; this remains a candidate pending contract approval. Numeric(30,4) fact columns permit fractional values despite the current BANK no-decimal storage policy, and normalization_rule_id has no declared FK target. No code change or test/migration/DB operation was performed. Task 001 remains PARTIAL; W2 remains OPEN.


## Task 001 — Canonical and Template Catalog crosswalk (2026-12-17)

Added fourth source crosswalk segment to `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`, covering canonical approvals/identity bindings/reports/versions/fiscal calendars/ingestion audits/periods/dimensions/facts/provenance and the BANK Template Catalog hierarchy. Clean creation: canonical schema Migration 9; Template Catalog Migration 13. Historical-v9 continuation: corresponding Migration 10 and Migration 14. Subsequent guard/scope operations are mapped with their shifted versions through clean v19 / historical-v9 v20.

Key findings: identity binding internal_id and canonical report type are not ORM FK-backed (report type is trigger-enforced); canonical period date component CHECKs do not alone establish real calendar validity; template integrity depends on both composite FKs and migration-installed triggers; shared BANK scope migration 17/18 rebuilds the template root from legacy company-only scope to COMPANY/INDUSTRY BANK with data/object preservation and fail-closed shape checks. Nullable CHECK triggers are added by clean v19 / historical-v9 v20. Historical-v9 baseline parity remains unproven from continuation source. No code, tests, migration or DB action performed. Task 001 remains PARTIAL; W2 remains OPEN.


## Task 001 — Market / FX / Share / Forecast source crosswalk (2026-12-17)

Completed the fifth entity-level ORM–DDL–lineage crosswalk in `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`. Market/FX Jalali identity is enforced by migration-installed partial unique indexes and INSERT/UPDATE/date-validity triggers; the migration DDL does not reproduce the ORM Jalali CHECK clauses but its triggers provide stronger runtime validation. Canonical share observations/lifecycle are migration-created append-only tables with supersession and effective-date guards. Legacy ShareCountHistory/CorporateAction remain separate model declarations with no registered row-copy migration into canonical share observations; Task 010's writer/caller/transaction decision remains owner-controlled. Forecast output persistence is isolated legacy metadata and removed by guarded final migrations (clean v18; historical-v9 v19).

This closes the fifth source crosswalk segment only. Task 001 remains PARTIAL pending compiled-metadata parity, complete caller inventory and remaining owner evidence. No test, migration or database operation was performed. W2 remains OPEN.


## Task 001 — Consolidated current gap register (2026-12-17)

The fifth entity-level source crosswalk is complete. The current G-01–G-10 gap/disposition register is recorded in `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence` and synchronized to the Task Checklist. It supersedes stale interim findings where W1 owner-verified F-01/F-02/F-03 resolve the Migration-2 FK, nullable-integrity and server-default issues. Market/FX Jalali CHECK shape remains a documented ORM/DDL difference with compensating migration triggers. Remaining Task 001 gates are compiled metadata parity output for both lineages, remaining Market/FX/Share/Forecast caller inventory, owner disposition of legacy share models/writer policy, actual Feed profile/revision evidence, and missing live-process/additional-deployment identity evidence. Existing owner-supplied local read-only inventory is not being re-requested.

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


## Absorbed source reports — Task 001 / Entity audit (historical evidence)

The following standalone reports have been consolidated verbatim into this Wave Report. They remain historical evidence, not separate status authorities. Where their dated snapshots conflict with current status, Master Packet and the current Wave 2 sections above prevail. This appendix preserves the complete source content while retiring duplicate report files.



---

### Absorbed: WAVE_W2_REPORT.md — absorbed Task 001 closure decision

# Task 001 / DB-AUD-001 — Final Consolidation and Closure Decision V1

**Decision:** KEEP PARTIAL — do not close Task 001.
**Date:** 2026-12-13.
**Authority:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` controls official Task identity, scope, acceptance and status.
**Inputs:** `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence` (Package A); `WAVE_W2_REPORT.md — absorbed test-coverage/risk evidence` (Package B); `DB_OUTCOME_FIRST_REMAINING_TASK_REDESIGN_V1.md`; Master Packet §§4.3–4.5, Phase A Task 001 entry, and §§9.223–9.228.
**Evidence boundary:** GitHub source/document inspection only. No local/operational database, SQLite, PRAGMA, migration, pytest, or runtime execution was performed. No source code, ORM model, migration, or test was changed.

## 1. Executive decision

Packages A and B are complete as source-audit deliverables. They establish a useful, evidence-backed ORM/migration parity register and a test-coverage/risk crosswalk. They do **not** satisfy the complete official Task 001 acceptance scope.

Task 001 remains **PARTIAL** for four independent reasons:

1. The parity work is a bounded migration/DDL comparison, not yet an exhaustive crosswalk of every active schema declaration and every supported migration operation.
2. The repository-wide read/write/import/caller and downstream-consumer inventory remains incomplete. The Master Packet itself records this as open.
3. The active SQLAlchemy metadata has not been programmatically cross-checked against its fully compiled metadata contract, including unnamed/inline constraints, generated indexes, dialect-specific predicates, and relationships.
4. The installed schema and environment-specific state cannot be inferred from GitHub source. No owner-supplied schema inventory for the relevant environments is included in this package evidence.

No official acceptance checkbox is closed by this report. No Master Packet status change is justified. The existing official PARTIAL status is retained.

## 2. Reconciliation against official Task 001 acceptance

The outcome-first Task 001 checklist requires:
- a complete inventory of schema, models, migrations, constraints and indexes with file/line references;
- mapping all read/write paths and downstream consumers to database entities;
- classification of current-vs-target discrepancies with impact, severity, dependency and evidence;
- explicit limits on static discovery and dynamic paths, without assuming an unobserved path does not exist.

| Official acceptance area | Evidence from Packages A/B | Decision |
|---|---|---|
| Schema/model/migration/constraint/index inventory | Detailed active-model declaration inventory and migration-lineage crosswalk exist in Master Packet §§9.223–9.227; Package A completes selected DDL parity/rebuild comparisons and consolidates discrepancies. A fully exhaustive per-object crosswalk across all active tables and migrations is not yet demonstrated. | PARTIAL |
| All read/write paths and downstream consumers | Master Packet §§4.5 and 9.228 identify major ORM/service callers, but explicitly leave complete repository-wide call-site/entry-point coverage open. Packages A/B focus on DDL and tests, not completion of this inventory. | PARTIAL |
| Discrepancy classification and evidence | Packages A/B provide source locations, lineage impact, coverage gaps and risk priorities for the reviewed findings. This criterion is substantially advanced for the reviewed scope, but cannot close the whole Task while the inventory itself is incomplete. | PARTIAL |
| Static/dynamic limitations and installed-schema boundary | The reports explicitly distinguish source evidence from runtime facts and identify uninspected dynamic paths. No installed-schema or environment inventory is available in this work. | PARTIAL |

## 3. Consolidated finding register

### 3.1 Confirmed source-level implementation/schema defects or enforcement gaps

| ID | Finding | Classification and impact | Priority | Required closure evidence |
|---|---|---|---|---|
| F-01 / P-A01 | Migration 2 adds three legacy columns without their ORM-declared foreign keys: `financial_metrics.parent_metric_id` (SET NULL), `normalized_financial_facts.raw_fact_id`, and `normalized_financial_facts.mapping_decision_id`. | Confirmed source-level, lineage-dependent defect. It affects only pre-v2 legacy tables where the columns are absent and supplied through additive ALTER. Clean baseline creation from active metadata is different. Existing-table `create_all` does not retrofit these FKs. | HIGH | A pre-v2 fixture missing the columns; upgrade through the supported path; inspect both `PRAGMA foreign_key_list` results; prove orphan rejection and the parent_metric_id delete action. If implementation is changed, repeat on clean and supported legacy paths. |
| F-02 / P-A06 + B nullable cases | Five CHECK expressions have nullable operands for which SQLite CHECK may evaluate to UNKNOWN rather than FALSE, allowing invalid NULL combinations unless another guard rejects them. Cases: INSTANT + NULL months_length; DURATION + NULL duration_basis; ZERO_FALLBACK + NULL value_integer; INDUSTRY + NULL industry_code; APPROVED + NULL approved_by / RETIRED + NULL retired_by. | Confirmed constraint-expression weakness at source level; exact installed behavior and whether another guard compensates each branch remain unverified. These are not five independent migration defects: they are five concrete negative cases across the declared CHECK contract. | HIGH | Add explicit NULL-rejection semantics or documented compensating guards. Test each exact combination with direct SQL INSERT and UPDATE, changing only the targeted NULL operand, on clean and historical-v9 upgraded schemas. Verify failure is caused by the intended constraint/guard. |
| F-03 / P-A03 | Migration-created `canonical_approvals` has server defaults for `is_active` and `scope_json`; ORM declarations use client defaults without matching server defaults. | Confirmed schema-contract mismatch between metadata-created and migration-created paths for raw SQL inserts omitting these columns. Not proof that normal ORM writes are broken. | MEDIUM | Decide one authoritative default contract; align ORM server_default and migration DDL (or document why paths intentionally differ); compare compiled/installed defaults and test raw SQL inserts omitting each column on both paths. |

### 3.2 Conditional differences with compensating enforcement

| ID | Finding | Classification and impact | Priority | Required closure evidence |
|---|---|---|---|---|
| F-04 / P-A02 | ORM MarketDaily/FXRate models declare Jalali range/all-or-none CHECKs; additive migrations 5/6 do not retrofit those CHECK clauses. Migration 12 adds INSERT/UPDATE triggers with complete and stronger date validation. | DDL-shape mismatch is confirmed; an unmitigated runtime integrity hole is **not** established for the clean lineage because triggers compensate and strengthen validation. Historical-v9 direct-SQL parity is not yet proven by the inspected tests. | MEDIUM | Add equivalent historical-v9 direct-SQL invalid-date INSERT/UPDATE matrix and compare trigger/index inventory across both lineages. Do not label this an active defect unless the parity test exposes a missing guard. |
| F-05 / P-A05 | Migration 17/18 rebuilds the template root table to add shared BANK scope, recreating declared constraints, indexes and managed triggers. It does not generically snapshot/replay arbitrary external root-table indexes/triggers. | Declared managed-schema parity is source-confirmed. Loss of an arbitrary external object is conditional on such an object existing and being within the supported preservation contract; no such object was evidenced here. | MEDIUM / conditional | Define whether externally attached objects are supported. If yes, add a fixture with custom SQL index/trigger before rebuild and assert survival; if no, document the explicit unsupported-object/stop policy and preflight behavior. |
| F-06 / P-A07 | `canonical_approvals` migration table structure is mostly aligned with ORM apart from the defaults above. | No separate confirmed defect beyond F-03 based on inspected evidence. | LOW–MEDIUM | Include the table in the full metadata-vs-migration schema inventory; avoid duplicate tracking of the default mismatch. |

### 3.3 Aligned or already covered items — do not track as defects

- **P-A04:** `canonical_report_versions.template_version_id` FK and `ON DELETE RESTRICT` are aligned between ORM and migration source. Existing tests inspect FK presence and rebuild preservation; explicit delete-action behavioral proof remains a coverage enhancement, not evidence of a current mismatch.
- The two derived-input branch-specific partial unique indexes have direct clean-lineage SQL behavioral tests and duplicate-preflight coverage. Historical-v9 direct-SQL parity and complete index inventory remain coverage gaps.
- Company ticker/CODAL-symbol uniqueness, current ReportVersion uniqueness, and several template lifecycle/scope behaviors have existing focused coverage. Their existence does not replace a complete all-lineage physical schema inventory.

## 4. Test and schema-evidence gaps that remain distinct from defects

The following are missing acceptance evidence, not independently confirmed implementation defects:

1. Historical-v9 direct-SQL negative Jalali matrix for Market/FX and equivalent guard parity.
2. Exact raw-SQL default behavior comparison between metadata-created and migration-created `canonical_approvals`.
3. Full template-root rebuild assertions for every declared CHECK, FK action, partial-index predicate and managed trigger.
4. FX rebuild test proving survival of custom SQL indexes/triggers attached before the rebuild, if external objects are supported.
5. Full index inventory using `sqlite_master`, `PRAGMA index_list`, and `PRAGMA index_xinfo`, including partial predicates, across both supported lineages.
6. Full FK inventory including source/target columns and delete/update actions across both lineages.
7. Direct-SQL post-migration uniqueness behavior for every relevant partial unique index on both lineages.
8. A representative set of actual historical database variants, beyond the synthetic historical-v9 fixture, if those variants are part of the supported upgrade domain.

These gaps should be closed as one consolidated schema-acceptance suite after the remediation decisions, not as unrelated micro-tasks.

## 5. Required completion sequence

### Workstream 1 — Resolve integrity semantics and confirmed mismatches
- Correct or explicitly disposition the three Migration-2 FK omissions for supported pre-v2 legacy databases.
- Make the five nullable CHECK cases reject invalid NULL combinations at the database boundary, or document and prove an equivalent immutable database guard.
- Align the two `canonical_approvals` server defaults between ORM and migration paths.
- Preserve the already aligned P-A04 FK and the compensating Jalali trigger design unless acceptance evidence shows a real failure.

### Workstream 2 — One consolidated migration-lineage acceptance suite
- Exercise clean-install and historical-v9 continuation paths.
- Include direct-SQL invalid INSERT/UPDATE, FK orphan/delete behavior, server defaults, partial unique indexes, template rebuild, FX rebuild object policy, and complete FK/index inventories.
- Include pre-v2 legacy shape for F-01; do not mistake a current-v1–v8 fixture for a pre-v2 fixture.

### Workstream 3 — Finish Task 001's broader inventory
- Complete active metadata cross-check and exhaustive migration-to-object crosswalk.
- Complete repository-wide read/write/import/caller/entry-point and downstream-consumer mapping, including dynamic references and Session ownership.
- Record unresolved dynamic discovery limits and classify each as covered, owner evidence required, or explicitly out of scope.
- Obtain owner-supplied read-only installed-schema/environment evidence where required by the official acceptance boundary. Do not infer it from source or use an assistant-side database inspection.

## 6. Closure gate

Task 001 may be promoted to DONE only when all of the following are evidenced:

- [ ] F-01 is remediated or formally shown not applicable to every supported legacy baseline, with pre-v2 FK/orphan/delete acceptance evidence.
- [ ] All five nullable CHECK cases are rejected by the database contract or by explicitly documented and tested compensating database guards on both supported lineages.
- [ ] F-03 defaults have one consistent, tested contract across metadata and migration paths.
- [ ] F-04 historical-v9 direct-SQL parity is demonstrated; no unsupported claim of equivalent lineage behavior remains.
- [ ] F-05 external-object preservation policy is explicit and its applicable behavior is tested.
- [ ] Complete FK/index/constraint inventory and migration crosswalk are finished for the approved schema scope.
- [ ] Repository-wide read/write/caller/downstream-consumer inventory is complete with explicit dynamic-path limitations.
- [ ] Any required owner-supplied installed-schema/environment evidence is attached and scoped to environment/snapshot time.
- [ ] Owner-run acceptance commands and results are recorded. Source inspection alone is not a pass result.

**Final recommendation: PARTIAL.** Packages A and B are complete. Package C is complete as a decision/reporting package, but Task 001 itself is not complete. The blockers above are finite and grouped into three outcome workstreams; no further fragmentation into per-file micro-tasks is recommended.

## 7. Limitations

- All conclusions are based on GitHub source and repository documentation at the reviewed master revision.
- No tests were run; no test pass result is claimed.
- No migration, SQLite DDL, PRAGMA, live database, local database, backup, WAL/SHM file, or operational environment was inspected.
- No code, model, migration, or test source was changed.
- This report does not authorize schema changes, migration execution, data repair, or production operations.

## 8. Current-source and test-matrix reconciliation — 2026-12-13

This addendum supersedes the Package A/B source snapshots above where later migration/test source exists. It does not close any official Task 001 acceptance area or claim a test pass.

- Package A is updated to current source lineages: clean v1–v19 and historical-v9 v10–v20. P-A02 attribution is corrected: Migration10/11 creates unique partial Jalali identity indexes and incomplete-tuple guards; Migration12/13 adds full Jalali date-validity triggers. Migration16/17 conversion-policy, Migration17/18 template-root rebuild, Migration18/19 forecast-output removal and Migration19/20 nullable guards are included.
- Package B is updated for current `src/tests/test_schema_integrity_parity.py`: F-02 six NULL/UNKNOWN cases with direct-SQL INSERT/UPDATE coverage across metadata-created, clean and historical-v9 fixtures; F-03 default parity across those three paths; and F-04 Jalali direct-SQL invalid/incomplete date matrix across clean and historical-v9 paths.
- These expanded tests have not yet received a new owner-run result. The historical 13-pass result predates the expansion and cannot be used as evidence that the new matrix passes.
- F-01 / P-A01 remains open: no pre-v2 fixture currently demonstrates the three ALTER-added columns absent before Migration 2, then proves FK list, orphan rejection and ON DELETE SET NULL after upgrade.
- Full active metadata/schema inventory, complete FK/index/CHECK/trigger parity, dynamic read/write/caller coverage and installed-schema evidence remain incomplete. Template-root rebuild external-object policy remains conditional and not closed by the new F-02 tests.

**Current decision remains KEEP PARTIAL.** Packages A/B are current as source-audit artifacts, but Task 001 is not complete. Owner must run the consolidated new regression suite and provide required installed-schema evidence; no test or migration was run by the agent.


---

### Absorbed: WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence

# Task 001 — ORM ↔ Migration DDL Parity Matrix V1

**Scope:** Source-level comparison of active SQLAlchemy ORM declarations with migration DDL in both supported lineages.  
**Evidence boundary:** This is not a live-database inspection. No migration, test, PRAGMA, or SQLite execution was performed for this report.  
**Current source lineage mapping (revalidated 2026-12-13):** Clean install uses migrations 1–19. Historical-v9 continuation uses a separate migration list 10–20 and reuses the relevant migration functions with version offsets. These are source-defined paths, not installed-database evidence.

## Executive result

The in-scope source comparison is complete. The important distinctions are:

1. A confirmed lineage-dependent FK omission remains in migration 2 for three ALTER-added legacy columns (recorded earlier in DB-WL-058).
2. Market/FX Jalali CHECK constraints declared by ORM are not physically added by the historical ALTER path; later migration-12 triggers provide runtime enforcement and are stricter for actual Jalali date validity. This is a DDL-shape mismatch with compensating enforcement, not proof of a currently exploitable data-integrity gap.
3. The migration-created `canonical_approvals` schema has server defaults for `is_active` and `scope_json` that are not declared as server defaults in ORM metadata. The `scope_json` column itself is introduced by ALTER in the FX/approval-scope migration.
4. The migration-13 addition of `canonical_report_versions.template_version_id` has the same nullable FK target and `ON DELETE RESTRICT` semantics as the ORM.
5. The migration-17 template-root rebuild matches the current model's declared columns, FK actions, CHECK expressions and partial unique indexes. The previously recorded nullable-CHECK/SQL-NULL issue remains applicable. The rebuild recreates managed objects, not arbitrary external indexes/triggers.

## Consolidated discrepancy register

| ID | Area / lineage | ORM contract | Migration source | Classification | Impact / disposition |
|---|---|---|---|---|---|
| P-A01 | Migration 2; legacy tables missing columns | `financial_metrics.parent_metric_id` references `financial_metrics.metric_id` with `ON DELETE SET NULL`; `normalized_financial_facts.raw_fact_id` references `raw_financial_facts.raw_fact_id`; `mapping_decision_id` references `mapping_decisions.mapping_decision_id`. | `_apply_mapping_and_derived_schema` adds all three with bare `INTEGER` definitions. | **Confirmed source-level, lineage-dependent FK mismatch** (DB-WL-058). | A pre-v2 database whose columns are added by ALTER does not receive these FKs; later `create_all` does not retrofit them. Clean creation of these tables from metadata does include the declared FKs. Required acceptance evidence: construct the legacy pre-v2 shape, upgrade, inspect FK lists and reject orphan references. |
| P-A02 | Market/FX Jalali columns; clean v5/v6 then v12, legacy v11/v12/v13 offsets | `MarketDaily` and `FXRate` declare month/day range CHECKs and all-or-none Jalali identity CHECKs, plus their natural-key partial unique indexes. | Migrations 5/6 add the three Jalali columns as bare nullable INTEGERs. Migration 10 (clean) / 11 (legacy) rebuilds FX tables to extend the rate_type CHECK with EXCHANGE_CENTER, copies all columns and replays table-owned SQL indexes/triggers; it also creates the unique partial Jalali identity indexes for MarketDaily/FXRate and incomplete-tuple INSERT/UPDATE guards. It does not add the ORM Jalali CHECK clauses. Migration 12 (clean) / 13 (legacy) adds full Jalali date-validity triggers, including month/day and leap-year validation. | **DDL-shape mismatch with compensating trigger enforcement.** | Physical schema CHECK inventory differs from ORM metadata. The migration triggers enforce the complete/valid date invariant and include stronger year/leap-day validation. Do not report this as an unmitigated runtime hole without further evidence. Acceptance should compare CHECK inventory and test equivalent/relevant INSERT/UPDATE rejection in both lineages. |
| P-A03 | `canonical_approvals`; both lineages | `CanonicalApproval.scope_json` is non-null with client-side `default="{}"`; `is_active` is non-null with client-side `default=True`. Neither field declares `server_default`. | Migration 9 / legacy migration 10 creates the table with `is_active BOOLEAN NOT NULL DEFAULT 1`, initially without `scope_json`. Migration 10 / legacy migration 11 adds `scope_json TEXT NOT NULL DEFAULT '{}'`. | **Confirmed ORM-vs-migration server-default mismatch.** | Direct SQL inserts omitting these fields behave differently between metadata-created schema and migration-created schema. The migration behavior is explicit and compatible with existing rows; decide in a later implementation review whether ORM metadata should declare matching server defaults or whether migration defaults are intentionally migration-only. |
| P-A04 | `canonical_report_versions.template_version_id`; clean migration 13 / legacy migration 14 | Nullable integer FK to `company_table_template_version.template_version_id`, `ON DELETE RESTRICT`. | `_apply_company_report_template_catalog` adds the column as `INTEGER REFERENCES company_table_template_version(template_version_id) ON DELETE RESTRICT` when absent. | **Aligned.** | Nullability, target and delete action match. No discrepancy identified in this addition. |
| P-A05 | `company_table_template`; clean migration 17 / legacy migration 18 | Root model defines `template_id`, `scope_type`, `company_id`, `industry_code`, `report_type_id`, `created_at`, `created_by`; three RESTRICT FKs; two CHECKs; two scope-specific partial unique indexes. | When scope columns are absent, the rebuild DDL recreates the same columns/defaults, all three RESTRICT FKs, both CHECK expressions, copies existing roots as COMPANY scope, then recreates the two partial unique indexes. It recreates root identity UPDATE/DELETE triggers and the template-version approval guard. | **Aligned for managed schema objects; conditional preservation limitation.** | No missing model FK/index/CHECK was found in the rebuild definition. The migration does not generically snapshot/replay arbitrary third-party indexes/triggers attached to the root; only the known managed objects are recreated. This matters only if such external objects exist. The standard catalog path creates the current model tables in migration 13/14 before the scope migration. |
| P-A06 | Template scope CHECK and preflight; clean migration 17 / legacy migration 18 | `chk_company_template_scope` has nullable `industry_code` and SQL three-valued logic can yield UNKNOWN for INDUSTRY + NULL. | Rebuild uses the same CHECK expression. The subsequent preflight uses `WHERE NOT (<scope expression>)`, which also does not select UNKNOWN rows. | **Known nullable-CHECK/NULL-validation candidate**, already documented in DB-WL-053/057. | Not a new finding. It remains in the test-gap assessment: explicit INDUSTRY + NULL rejection must be proven or the predicate hardened. |
| P-A07 | `canonical_approvals` raw table DDL; both lineages | ORM metadata declares the same columns, key/uniqueness intent and nullability. | Raw migration creates `approval_id INTEGER PRIMARY KEY`, `approval_ref ... UNIQUE`, the compound identity UNIQUE and server default for `is_active`; scope_json is appended later. | **Mostly aligned structure; current server defaults aligned in ORM (see P-A03 historical correction).** | No additional PK/unique/FK defect identified from the source comparison. |

## Rebuild and ALTER preservation review

### FX rebuild (migration 10 clean / 11 historical-v9)

- The helper only accepts `fx_rates` and `fx_conversion_rules`; it refuses the rebuild if another table has an FK referencing the target.
- It derives the replacement CREATE TABLE from the existing table SQL, modifies the `rate_type IN (...)` list, copies every existing column by name, drops/renames the table, then replays SQL-backed indexes and triggers attached to that table.
- Inline/table UNIQUE and CHECK constraints embedded in the original CREATE TABLE statement survive. Explicit SQL-backed indexes and triggers are replayed. SQLite autoindexes have no standalone SQL text and remain represented by the table DDL.
- Jalali columns were previously added with bare ALTER statements, so their model CHECKs are not retrofitted by this rebuild. Migration 10/11 adds unique partial identity indexes and all-or-none tuple guards; migration 12/13 adds full date-validity triggers as described in P-A02.
- No FK is declared on either FX model table; no FX-table FK omission was identified.

### Template root rebuild (migration 17 clean / 18 historical-v9)

- Rebuild is conditional on `scope_type` / `industry_code` being absent. It turns foreign keys off only for the rebuild transaction, snapshots prior FK violations, recreates the root with explicit RESTRICT FKs and CHECKs, copies existing company roots, and checks that the rebuild introduces no new FK violations before commit.
- It recreates the two declared partial unique indexes and known identity/approval triggers.
- It does not generically preserve arbitrary custom root indexes/triggers. No evidence was found in the reviewed source that such external objects are part of the supported contract.
- If scope columns already exist, it does not rebuild or retrofit constraints; the normal preceding catalog migration creates the current model schema from metadata.

### Canonical/template ALTER additions

- `canonical_report_versions.template_version_id`: FK and delete action match ORM (P-A04).
- `canonical_approvals.scope_json` and `is_active`: current ORM metadata declares matching server defaults; the older P-A03 mismatch statement is superseded by the 2026-12-18 source reconciliation.
- `canonical_fact_provenance.source_token`: nullable TEXT addition matches the nullable ORM field.
- `canonical_financial_facts.value_conversion_policy` (migration 16 clean / 17 legacy): nullable column intentionally preserves historical NULL rows; INSERT/UPDATE triggers enforce the new policy for writes. This is an intentional transition design, not a mismatch requiring backfill.

## Lineage mapping

| Schema operation | Clean-install lineage | Historical-v9 continuation |
|---|---:|---:|
| Mapping/derived ALTERs | 2 | Pre-existing historical baseline; legacy continuation does not replay clean migration 2 |
| Market Jalali columns | 5 | Pre-existing legacy schema |
| FX Jalali columns | 6 | Pre-existing legacy schema |
| FX + approval scope change | 10 | 11 |
| Template catalog creation / template_version_id | 13 | 14 |
| Value-conversion policy | 16 | 17 |
| Template shared BANK scope rebuild | 17 | 18 |
| Final Forecast-output removal | 18 | 19 |
| Nullable integrity guards | 19 | 20 |

## Overall Package A conclusion

The migration 10/11, 12/13, 13/14, 16/17, 17/18, 18/19 and 19/20 source comparisons are now reconciled to the current clean v1–v19 / historical-v9 v10–v20 lineages. The source-level discrepancy register is consolidated above. The main confirmed structural divergence is P-A01; P-A03 is a server-default metadata divergence; P-A02 is a CHECK-DDL shape divergence with compensating trigger enforcement; P-A05 is aligned for declared/managed objects with a conditional external-object preservation limitation. Previously logged nullable CHECK candidates remain open for Package B rather than being silently treated as resolved.

**No application code, migration source, model, or tests were modified. No tests or migrations were executed. No operational database was inspected.**

## Current-source delta — 2026-12-13

- Current clean lineage ends at v19 `nullable_check_integrity_guards`; historical-v9 continuation ends at v20 `nullable_check_integrity_guards_after_legacy_v9`. The prior v1–18 / v10–19 endpoint statement is historical.
- P-A02 version attribution is corrected: Migration10/11 extends the FX rate_type CHECK with EXCHANGE_CENTER and creates unique partial Jalali identity indexes plus incomplete-tuple guards; Migration12/13 adds full Jalali date-validity triggers. The DDL-shape mismatch remains, but the source includes compensating physical enforcement.
- Migration16/17 adds nullable `canonical_financial_facts.value_conversion_policy` and write guards; old facts intentionally remain NULL. Migration17/18 performs the shared BANK root rebuild. Migration18/19 removes forecast persistence tables. Migration19/20 installs the six nullable-integrity guard families.
- The latest Task 013 source test file now includes F-02 six-case direct-SQL INSERT/UPDATE coverage across metadata-created, clean-migrated and historical-v9-migrated fixtures; F-03 default parity across those three schema paths; and F-04 Jalali direct-SQL invalid/incomplete date checks across clean and historical-v9 paths. These tests were authored/reviewed in source but have not yet received a new owner-run result.
- F-01 remains the confirmed migration-2 omission. The new matrix does not create the required pre-v2 legacy shape with the three columns absent; owner decision and dedicated pre-v2 fixture remain separate blockers.

**Status:** Task 001 remains PARTIAL. This is a source-only lineage/parity update; no tests, migrations, SQLite/PRAGMA or installed database were executed or inspected.

## Current-source crosswalk — Company and Industry (2026-12-17)

**Scope and method:** static source comparison of `src/models/entity.py`, the current migration runner, seed implementation and registered migration histories. This section supersedes earlier lineage endpoint statements in this matrix. It does not assert installed-schema parity; no database, PRAGMA, migration or test was executed.

### ORM contract

| Object | ORM declaration | Effective schema contract / observations |
|---|---|---|
| `industries` | `industry_id INTEGER PK AUTOINCREMENT`; `industry_code VARCHAR(50) NOT NULL UNIQUE`; `industry_name VARCHAR(150) NOT NULL`; nullable self-FK `parent_industry_id → industries.industry_id ON DELETE SET NULL`. | No additional Industry CHECK, named index or explicit server default is declared in the model. The seven approved seed codes/names are application seed policy, not a SQL CHECK constraint. |
| `companies` | `company_id INTEGER PK AUTOINCREMENT`; nullable unique `national_id VARCHAR(20)`; non-null `ticker VARCHAR(50)`; non-null `company_name VARCHAR(200)`; non-null `industry_id → industries.industry_id` (default NO ACTION); nullable `codal_symbol VARCHAR(50)`, `fiscal_year_end VARCHAR(10)`; non-null `status VARCHAR(30)`; non-null `is_active BOOLEAN`; nullable `created_at DATETIME`. | Table-level metadata declares global unique index `uq_company_ticker(ticker)` and partial unique index `uq_company_codal_symbol(codal_symbol) WHERE codal_symbol IS NOT NULL`. These index declarations are the current ORM contract. |
| `industry_catalog_seed_history` | Separate ORM model: `seed_version INTEGER PK`, non-null `catalog_name VARCHAR(100)`, non-null `definition_sha256 VARCHAR(64)`, non-null `applied_at DATETIME`; CHECKs require positive version and 64-character hash. | It is migration-owned, not part of baseline bootstrap. Migration 21/22 installs the table and three SQLite guards; ORM metadata alone does not provide append-only behavior. |

### Migration lineage crosswalk

| Contract element | Clean lineage | Historical-v9 lineage | Result |
|---|---|---|---|
| Initial `industries` and `companies` tables | Migration 1 `baseline_schema` uses current Base metadata for non-canonical tables. | Historical v1 baseline is pre-existing; continuation begins at v10. | Columns, nullability, PKs and declared FKs originate from the baseline schema. A legacy v1 schema is not proven identical merely by the continuation registry. |
| Company ticker/codal-symbol uniqueness | Migration 9 `canonical_jalali_excel_writer` preflights duplicate ticker and non-null codal_symbol values, then creates the two named unique indexes. | Migration 10 `canonical_jalali_excel_writer_after_legacy_v9` runs the same connection-level function. | The migration DDL matches the current model index intent. A duplicate causes fail-closed refusal before index creation. |
| Industry catalog seed definitions | Seed script validates the approved seven-code catalog; it does not create a SQL CHECK constraint over `industry_code`. | Same application seed contract. | Catalog membership/name correctness is enforced by seed preflight and persistent version evidence, not by a database CHECK/FK to a catalog-code table. |
| Seed version history | Migration 21 `industry_catalog_seed_history`. | Migration 22 `industry_catalog_seed_history_after_legacy_v9`. | Both call the same connection-level DDL function; table PK/CHECKs plus UPDATE/DELETE immutability and monotonic INSERT triggers are migration-installed. |
| Company → Industry FK | Baseline metadata declares a normal FK with NO ACTION delete behavior. | Depends on the pre-existing historical-v9 baseline; no later Company/Industry FK retrofit was identified in the continuation. | Source-level declaration is clear; exact physical FK presence in a particular installed historical database remains owner evidence, not inferred. |
| Industry self-FK | Baseline metadata declares `parent_industry_id` with `ON DELETE SET NULL`. | Depends on the pre-existing historical-v9 baseline; no continuation retrofit identified. | Same installed-schema caveat. |

### Discrepancy and evidence register

1. **Company unique indexes — aligned in current source.** Earlier metadata omission was fixed: ORM now declares the same global ticker index and partial non-null codal-symbol index that migration 9/10 installs. This is source alignment, not an owner-run physical-schema assertion.
2. **Industry catalog membership — intentionally application-enforced.** The seven-code approved set is not encoded as a SQL CHECK or FK to a catalog lookup table. Seed execution rejects unapproved existing codes, name drift, DB-ahead-of-code, history gaps and fingerprint mismatch before writes. Direct SQL can still create an unapproved Industry unless a separate database guard is designed and approved; do not describe the seed script as universal DB enforcement.
3. **Seed-history append-only controls — migration-dependent.** The ORM model carries PK/CHECK declarations but cannot express the SQLite mutation/monotonic triggers. Generic metadata bootstrap is explicitly prevented from creating this table; seed requires the migration-owned trigger definitions. Clean v21 and historical-v9 v22 source paths are registered.
4. **Historical baseline uncertainty.** The historical-v9 continuation does not recreate `companies`/`industries`; it assumes the legacy baseline. The owner-supplied installed inventory and FK check are evidence for one local file only, not all deployments or proof of the live process target.
5. **No deletion/rename policy inferred.** The model's Industry parent FK permits SET NULL for parent deletion; Company's Industry FK defaults to NO ACTION. No broader immutable Industry-row policy is inferred from the ORM. Catalog seed drift is fail-closed, but that is not equivalent to a database-wide UPDATE/DELETE trigger.

### Current lineage endpoints

| Path | Registered source endpoint |
|---|---|
| Clean | v1–v21; terminal `industry_catalog_seed_history` |
| Historical-v9 | v1–v22; v9 remains `codal_excel_source_metadata`, continuation v10–v22; terminal `industry_catalog_seed_history_after_legacy_v9` |

**Disposition:** This Company/Industry segment of Task 001's crosswalk is delivered at source level. Task 001 remains PARTIAL: full crosswalk for all ORM tables, compiled metadata-vs-physical DDL comparison, complete installed-schema evidence and owner verification remain open. Task 003 remains PARTIAL because catalog/data-state and dynamic/external caller evidence remain owner-gated. No test, migration, database or data operation was performed.


## Current-source crosswalk — FinancialPeriod, Report and ReportVersion (2026-12-17)

**Scope and method:** static comparison of `src/models/period.py`, `src/models/report.py`, baseline metadata bootstrap and the registered clean / historical-v9 migration lists in `src/migrations/runner.py`. No database, PRAGMA, migration or test was executed. This is source-level evidence only.

### ORM contract

| Object | ORM columns and constraints | Defaults / indexes |
|---|---|---|
| `financial_periods` | `period_id` integer PK autoincrement; non-null `company_id` FK to `companies.company_id`; non-null `period_type VARCHAR(20)`; non-null `start_date DATE`, `end_date DATE`; non-null `fiscal_year INTEGER`; nullable `fiscal_quarter INTEGER`; non-null `months_length INTEGER`; non-null `is_ytd BOOLEAN`. CHECKs: `end_date >= start_date`; period_type in MONTH, QUARTER, SEMI_ANNUAL, NINE_MONTH, ANNUAL, TTM. UNIQUE(`company_id,fiscal_year,period_type,end_date`). | `is_ytd` has SQLAlchemy client-side default False only; no server default. No CHECK is declared for fiscal_quarter range or months_length positivity. |
| `reports` | `report_id` integer PK autoincrement; non-null `company_id` FK to companies; non-null `report_type VARCHAR(100)`; nullable unique `codal_tracking_id VARCHAR(100)`; non-null `title VARCHAR(300)`; non-null `financial_period_id` FK to financial_periods; nullable `source_url VARCHAR(500)`; nullable self-FK `original_report_id`; non-null `is_correction BOOLEAN`; nullable `created_at DATETIME`. | `is_correction` client-side default False; `created_at` client-side UTC-naive default. No named secondary index declared. SQLite UNIQUE permits multiple NULL codal_tracking_id values. |
| `report_versions` | `report_version_id` integer PK autoincrement; non-null `report_id` FK to reports; non-null `version_number INTEGER`; non-null `publication_datetime DATETIME`; non-null `is_current_version BOOLEAN`; non-null `is_restated BOOLEAN`; nullable self-FK `supersedes_version_id`; nullable `created_at DATETIME`. UNIQUE(`report_id,version_number`). | Client defaults: version_number=1, is_current_version=True, is_restated=False, created_at UTC-naive. Partial unique index `uq_report_current_version(report_id) WHERE is_current_version IS TRUE`. |

### Migration lineage mapping

| Schema element | Clean lineage | Historical-v9 continuation | Source-level conclusion |
|---|---:|---:|---|
| FinancialPeriod, Report, ReportVersion table creation | Migration 1 `baseline_schema` calls `Base.metadata.create_all` for all non-canonical tables. | Pre-existing historical baseline; continuation starts at v10 and does not recreate these three tables. | Their columns, FKs, CHECKs, UNIQUE constraints and model indexes originate in the respective baseline. Historical-v9 continuation assumes those tables already exist. |
| One-current-version partial unique index | Migration 1 metadata bootstrap may create the ORM-declared partial index; Migration 4 `one_current_report_version` explicitly preflights duplicate current rows and issues `CREATE UNIQUE INDEX IF NOT EXISTS`. | The continuation does not contain a corresponding migration 4; historical-v9 baseline must already carry the index or equivalent enforcement. | Clean path has explicit preflight + idempotent index installation. Historical-v9 physical presence is not established by continuation source and requires installed-schema evidence. |
| ReportVersion (report_id, version_number) uniqueness | Migration 1 metadata bootstrap. | Historical-v9 baseline dependency. | No later dedicated retrofit was identified. |
| Report / FinancialPeriod FKs and constraints | Migration 1 metadata bootstrap. | Historical-v9 baseline dependency. | No later dedicated retrofit for these table constraints was identified in the continuation. |

### Findings and discrepancy register

1. **FinancialPeriod declared constraint set:** date ordering, six-value period type domain, and company/fiscal-year/type/end-date uniqueness are declared in ORM and are therefore created by the clean metadata baseline. No separate later migration adds or changes these constraints. The model does not constrain `fiscal_quarter` to 1–4 or require positive `months_length`; do not claim those validations exist at DB level.
2. **Report uniqueness semantics:** `codal_tracking_id` is nullable and unique. Under SQLite semantics, multiple NULL values remain allowed; this is consistent with optional external tracking IDs. The Report self-FK for `original_report_id` and company/period FKs are baseline-created, with default NO ACTION delete behavior.
3. **ReportVersion version identity:** the composite UNIQUE(report_id, version_number) is baseline metadata. The self-reference `supersedes_version_id` is nullable and has default NO ACTION delete behavior. No additional monotonic version-number or supersedes-cycle constraint is declared by this model/migration set.
4. **Current-version invariant:** the partial unique index permits at most one row with `is_current_version=1` per report; it does not require every report to have one current version. Clean Migration 4 first rejects existing duplicate-current groups and then installs the index. The ORM also declares the same partial unique index, so a metadata-created clean schema receives the index at table creation; Migration 4 is an explicit defensive/idempotent enforcement step.
5. **Historical-v9 evidence gap:** because the historical-v9 path assumes a pre-existing schema and its continuation has no version-4 equivalent, source inspection cannot establish whether every historical-v9 installation has the current-version partial index. The local owner inventory's FK/integrity results do not replace a targeted index inventory. Do not silently add an index or new migration here without a verified owner target and migration design.
6. **Defaults are client-side, not server-side:** the listed SQLAlchemy defaults for FinancialPeriod/Report/ReportVersion are Python-side defaults, not DDL server defaults. Direct SQL inserts omitting those fields may therefore behave differently from ORM inserts. No server-default parity should be inferred.

### Updated disposition

The FinancialPeriod / Report / ReportVersion source crosswalk segment is delivered. Together with the preceding Company/Industry segment, four principal ORM entities plus seed history are now mapped at source level. Task 001 remains PARTIAL: remaining ORM entities, compiled metadata-vs-physical DDL comparison, historical-v9 installed index/FK evidence and owner verification remain open. No source code or migration was modified; no test, migration, PRAGMA, operational database or data operation was performed.


## Current-source crosswalk — FinancialMetric / Raw & Normalized Facts / Mapping / Derived provenance (2026-12-17)

**Scope and method:** static comparison of `src/models/normalized.py`, `src/models/normalized_provenance.py`, and the registered clean / historical-v9 migration paths in `src/migrations/runner.py`. This section describes source contracts, not the physical state of an installed database. No tests, migrations, PRAGMA calls, or database access were performed for this segment.

### ORM contract

| Object | Keys, relationships and constraints | Important limits / observations |
|---|---|---|
| `raw_financial_facts` (`RawFinancialFact`) | Integer autoincrement PK `raw_fact_id`; non-null FKs to Company, ReportVersion and FinancialPeriod; required `raw_item_name`; optional item code, value, unit, currency and source coordinates. | No natural-key UNIQUE constraint or explicit CHECK is declared. `value` is `NUMERIC(30,4)`; this is a schema capability for fractional values and must not be confused with approval to store decimal financial values under the current BANK policy. |
| `financial_metrics` (`FinancialMetric`) | Integer autoincrement PK; unique non-null `metric_code`; required name/category/flow-or-stock; nullable Industry FK with `ON DELETE SET NULL`; nullable self-FK `parent_metric_id` with `ON DELETE SET NULL`. CHECKs constrain flow/stock, optional statement type and sign convention. | `value_type`, `sign_convention` and `is_derived` use client-side defaults, not server defaults. The model has no uniqueness rule for parent/child position or metric name. |
| `mapping_rules` (`MappingRule`) | Integer autoincrement PK; UNIQUE(`rule_code`, `rule_version`); description nullable; active flag non-null. | `is_active` has a client-side default only. No DB CHECK constrains rule-code/version syntax or enforces a single active version. |
| `mapping_decisions` (`MappingDecision`) | Integer autoincrement PK; required FK to RawFinancialFact; nullable FKs to FinancialMetric and MappingRule; CHECKs for method, review status, composition role and confidence range 0–100. | No uniqueness constraint prevents multiple decisions for the same raw fact. Reviewer/timestamp are nullable; confidence is `NUMERIC(5,2)`. `review_status` has a client-side default only. |
| `normalized_financial_facts` (`NormalizedFinancialFact`) | Integer autoincrement PK; required FKs to Company, FinancialPeriod, FinancialMetric and source ReportVersion; nullable FKs to RawFinancialFact and MappingDecision; UNIQUE(company, period, metric, source_report_version); CHECK on quality status. | `normalization_rule_id` is a nullable INTEGER with no declared FK. `value_irr` is `NUMERIC(30,4)`; quality status has a client-side default. |
| `normalized_financial_fact_inputs` (`NormalizedFinancialFactInput`) | Integer autoincrement PK; required FKs to NormalizedFinancialFact, RawFinancialFact and MappingDecision; CHECK on input role; UNIQUE(normalized_fact_id, raw_fact_id, mapping_decision_id). | This is the multi-source provenance bridge. All three identity columns are non-null, so the declared composite UNIQUE has no nullable-key ambiguity. |
| `derived_financial_facts` (`DerivedFinancialFact`) | Integer autoincrement PK; required FKs to Company, FinancialPeriod, FinancialMetric and source ReportVersion; UNIQUE(company, period, metric, formula code, formula version, source report version); CHECK on quality status. | Formula identity is versioned, but there is no FK to a formula registry. `value_irr` is `NUMERIC(30,4)`; calculated timestamp has a client-side default. |
| `derived_financial_fact_inputs` (`DerivedFinancialFactInput`) | Integer autoincrement PK; required FK to parent DerivedFinancialFact; nullable FKs to either NormalizedFinancialFact or another DerivedFinancialFact; CHECK requires exactly one of those two input references; UNIQUE(parent derived fact, normalized input, derived input, role). | The composite UNIQUE remains as a broad row-identity constraint. Two additional partial unique indexes (`uq_derived_input_normalized_source_role` and `uq_derived_input_derived_source_role`) prevent duplicate links by source kind and role. These two indexes are now declared in `DerivedFinancialFactInput.__table_args__` with SQLite predicates matching Migration 12; their physical enforcement is migration-owned on migrated databases. |

### Creation and lineage crosswalk

| Schema operation | Clean-install lineage | Historical-v9 continuation | Result |
|---|---:|---:|---|
| RawFinancialFact, FinancialMetric, NormalizedFinancialFact baseline tables | Migration 1 creates these from current `Base.metadata`. | Pre-existing historical baseline; continuation starts at v10 and does not replay Migration 1. | Clean source gets current ORM columns/FKs. Historical physical shape is not inferable from the continuation registry alone. |
| FinancialMetric extension columns | Migration 2 adds `statement_type`, `parent_metric_id`, `sign_convention`, `is_derived` if absent. | No Migration 2 replay; these columns are assumed to exist in the historical-v9 baseline. | ALTER definitions do not create the declared self-FK on `parent_metric_id`; clean metadata-created baseline and legacy ALTER shape can differ. |
| NormalizedFinancialFact extension columns | Migration 2 adds `raw_fact_id` and `mapping_decision_id` if absent. | No Migration 2 replay; historical baseline is assumed to contain them. | ALTER definitions do not create the two declared FKs. This was the confirmed F-01 source-level FK gap. |
| MappingRule, MappingDecision, DerivedFinancialFact, DerivedFinancialFactInput | Migration 2 creates these four tables from current ORM metadata. | Assumed to exist in the pre-existing historical-v9 baseline; no continuation creation migration for them. | Their declared PK/FK/UNIQUE/CHECK definitions are used on clean creation; historical physical parity requires owner evidence. |
| NormalizedFinancialFactInput multi-source bridge | Migration 3 creates the bridge table from ORM metadata. | Assumed to exist in the pre-existing historical-v9 baseline; no continuation replay of Migration 3. | Clean path creates its required FKs, role CHECK and composite UNIQUE. Historical installed presence/shape is not proven by later continuation source. |
| F-01 FK retrofit | Migration 20 `migration_2_foreign_key_retrofit`. | Migration 21 `migration_2_foreign_key_retrofit_after_legacy_v9`. | Both use the same connection-level SQLite rebuild. It validates required tables/columns, rejects orphan references before DDL, repairs exactly three FK relationships, preserves table data and managed SQL objects, and checks resulting FK metadata/actions. |

### Findings and follow-up

1. **F-01 is now represented in the model-to-lineage map.** The three affected relationships are `financial_metrics.parent_metric_id → financial_metrics.metric_id ON DELETE SET NULL`, `normalized_financial_facts.raw_fact_id → raw_financial_facts.raw_fact_id NO ACTION`, and `normalized_financial_facts.mapping_decision_id → mapping_decisions.mapping_decision_id NO ACTION`. Clean v20 and historical-v9 v21 install them. This is source-level evidence; the owner's W1 test result is recorded separately and no installed DB state is inferred here.
2. **Historical-v9 baseline remains a dependency.** Its continuation begins at v10 and does not recreate or independently verify the raw, metric, mapping, normalized, derived or provenance tables. The migration-20/21 retrofit checks the required tables and columns before proceeding, but this crosswalk cannot establish their original full column/constraint parity without the historical baseline DDL or owner-supplied installed-schema inventory.
3. **Derived-input duplicate edge is a schema candidate.** The XOR CHECK is present, but the four-column UNIQUE includes one NULL source column on every valid row. SQLite permits multiple UNIQUE rows when a constrained component is NULL; duplicate source edges may therefore pass. No change is made pending confirmation that duplicate-edge rejection is required and approval of a safe forward-only guard.
4. **Decimal-capable declarations need policy reconciliation.** Raw, normalized and derived fact values use `NUMERIC(30,4)`, and mapping confidence uses `NUMERIC(5,2)`. The current BANK storage policy says financial DB values are not decimal. The source schema permits fractional storage even if current ingestion/application policy intends integer values; whether to constrain/alter this is a separate approved design decision, not silently changed here.
5. **Normalization-rule provenance is incomplete at the FK layer.** `normalization_rule_id` is a nullable integer without a declared target FK. No target model/table or migration contract was established in this segment; do not infer a missing target or add one without a confirmed rule registry.
6. **Mapping decision multiplicity is not constrained.** Multiple decisions can reference one raw fact; this may be intentional for audit/review history. No uniqueness rule is inferred.

**Status:** This completes the third entity segment only. Task 001 remains PARTIAL; remaining models, full caller inventory, compiled-metadata comparison and installed-schema evidence remain open. No source model, migration, test or database was changed or executed for this audit segment.


## Current-source crosswalk — Canonical BANK storage and Template Catalog (2026-12-17)

**Scope:** Static ORM-to-migration review of `src/models/canonical.py`, `src/models/template_catalog.py` and `src/migrations/runner.py`. This is not an installed-schema inspection. No tests, migrations, PRAGMA calls or database operations were performed for this segment.

### Canonical storage entities

| Table / model | Key and relational contract | Uniqueness / checks / enforcement notes |
|---|---|---|
| `canonical_approvals` / `CanonicalApproval` | Integer PK; `approval_ref` required and unique. | Additional UNIQUE(`approval_kind`, `external_identity`, `approval_ref`). `scope_json` is part of current ORM and is added to older canonical installations by Migration 10 when absent. |
| `canonical_identity_bindings` / `CanonicalIdentityBinding` | Integer PK; required FK `approval_ref → canonical_approvals.approval_ref`. | UNIQUE(`identity_kind`, `external_identity`). `internal_id` is polymorphic and has no FK to Company or another target; referential validity is application/trigger policy, not a relational FK. |
| `canonical_company_fiscal_calendars` / `CanonicalCompanyFiscalCalendar` | `company_id` is PK and FK to Company with CASCADE; required approval_ref FK. | CHECK fiscal-year start month 1–12. One calendar row per company. |
| `canonical_ingestion_audits` / `CanonicalIngestionAudit` | `ingestion_id` is both PK and FK to IngestionRun with CASCADE. | Accepted/duplicate/rejected counts are nonnegative. One audit row per ingestion run. |
| `canonical_reports` / `CanonicalReport` | Integer PK; unique external report identity; required Company FK. | `report_type_id` has no declared ORM FK. Migration 13 seeds the two approved report types and installs INSERT/UPDATE triggers to reject unsupported report types. |
| `canonical_report_versions` / `CanonicalReportVersion` | Integer PK; required FK to CanonicalReport; optional self-FK `supersedes_version_id`; optional FK `template_version_id` to TemplateVersion with RESTRICT. Approval references for scenario, extraction standard and template each reference CanonicalApproval. | UNIQUE(report, version_number) and UNIQUE(report, source_identity, revision_identity); positive version number CHECK. Several identity fields (source artifact SHA, extraction standard, template identity/hash, owner) are required but not FK-backed registries. `template_version_id` is added by Migration 13 using ALTER TABLE if absent. |
| `canonical_financial_periods` / `CanonicalFinancialPeriod` | Integer PK; required Company FK. | Natural UNIQUE across company, temporal type and both date component tuples. CHECKs cover INSTANT/DURATION, component ranges, ordering, range semantics and month-length semantics. Gregorian validity of day-of-month (e.g. February length) is not established by these component-range CHECKs alone; Migration 12 adds real Jalali date guards. |
| `canonical_dimension_sets` / `CanonicalDimensionSet` | Integer PK; unique non-null canonical key. | One row per canonicalized dimension-set identity. |
| `canonical_dimension_members` / `CanonicalDimensionMember` | Integer PK; required FK to dimension set with CASCADE; required dimension/value approval refs to CanonicalApproval. | UNIQUE(dimension_set_id, dimension_id). A dimension may occur only once in a set. |
| `canonical_financial_facts` / `CanonicalFinancialFact` | Integer PK; required FKs to CanonicalReportVersion, CanonicalFinancialPeriod, FinancialMetric and CanonicalDimensionSet. | UNIQUE(report version, period, metric, dimension set). CHECKs bind value state to integer/null, origin to state, temporal type to duration basis, and constrain scenario. Migration 12 adds DB triggers for nullable-CHECK cases SQLite would otherwise treat as UNKNOWN; Migration 16 adds conversion-policy triggers; Migration 19 adds additional NULL integrity guards. |
| `canonical_fact_provenance` / `CanonicalFactProvenance` | Integer PK; required unique FK fact_id to CanonicalFinancialFact with CASCADE. | Exactly one provenance row per fact. Source identity, revision, artifact SHA, worksheet/cell coordinates, owner and source decimal text are stored as required provenance fields. `source_token` is added by Migration 10 if absent. |

### Template Catalog entities

| Table / model | Key and relational contract | Uniqueness / checks / enforcement notes |
|---|---|---|
| `canonical_report_types` | String PK. | CHECK restricts IDs to MONTHLY_ACTIVITY and PERIODIC_FINANCIAL. |
| `company_table_template` | String PK; nullable Company FK and nullable Industry FK, both RESTRICT; required report-type FK RESTRICT. | Scope CHECK requires exactly COMPANY with company_id or INDUSTRY with industry_code='BANK'. Separate partial unique indexes enforce one template per company/report type and one BANK industry template per report type. Migration 17/18 rebuilds legacy root schema into this shared BANK scope, preserving rows and caller-owned SQL objects; it replaces the old company-only uniqueness shape. |
| `company_table_template_version` | Integer PK; required template FK RESTRICT; nullable approval FK RESTRICT; composite self-FK (supersedes_version_id, template_id) ensures superseded version belongs to same template. | UNIQUE(template, version number), UNIQUE(template, version label), exact identity UNIQUE, scope identity UNIQUE, and UNIQUE(template, supersedes_version_id). Partial unique index permits at most one APPROVED version per template. CHECKs cover positive version/schema version, SHA-256 shape, lifecycle fields and no self-supersession. Trigger guards enforce lifecycle transitions, approval scope, sequential version/supersession and immutability. |
| `template_worksheet` | Integer PK; required TemplateVersion FK RESTRICT. | UNIQUE(version, sample ordinal), UNIQUE(version, sample name), composite identity UNIQUE(worksheet_id, version); positive ordinal and identity-strategy CHECK. |
| `template_layout_node` | Integer PK; composite FK (worksheet_id, template_version_id) to worksheet scope; composite self-FK (parent_node_id, worksheet_id) keeps parent in same worksheet. | UNIQUE(worksheet, node code), UNIQUE(worksheet, order), composite node/worksheet identity UNIQUE. CHECKs constrain TABLE/SUBTABLE, positive order, bounds and title/marker semantics. Triggers additionally require SUBTABLE parent to be a containing TABLE in same worksheet/version. |
| `template_node_range` | Integer PK; required node FK RESTRICT. | UNIQUE(node, role, range order). CHECKs constrain role, bounds, header-level semantics. BODY containment and mutation protection for active extraction spans are trigger-enforced. |
| `template_header_binding` | Node PK/FK RESTRICT; optional source-node FK RESTRICT. | CHECKs constrain OWN/INHERIT source shape and definition version. Triggers require inherited binding to point to the parent TABLE and prohibit local HEADER ranges/column slots for inherited headers. |
| `template_header_cell` | Integer PK; required node FK RESTRICT. | UNIQUE(node, ordinal) and UNIQUE(node, coordinate); positive ordinal. |
| `template_column_slot` | Integer PK; required node FK RESTRICT. | UNIQUE(node, slot code), UNIQUE(node, ordinal), UNIQUE(node, source column); positive indices and constrained role. |
| `template_extraction_span` | Integer PK; required node FK RESTRICT. | UNIQUE(node, source column, start row, end row) and UNIQUE(node, span order); bounds, fixed BLANK_GRAY_AS_ZERO policy and positive order CHECKs. Triggers reject same-node overlap, cross-node overlap within a worksheet/version, spans outside BODY ranges, invalid slot ownership and mutations that orphan persisted spans. |

### Creation and lineage mapping

| Operation | Clean lineage | Historical-v9 continuation |
|---|---:|---:|
| Canonical root tables (approval, identity, report/version, company fiscal calendar, ingestion audit, period, dimension, fact and provenance) | Migration 9 `canonical_jalali_excel_writer` | Migration 10 `canonical_jalali_excel_writer_after_legacy_v9` |
| Approval scope JSON and provenance source token compatibility additions; related Market/FX schema hardening | Migration 10 | Migration 11 |
| Real Jalali date and derived-input integrity guards | Migration 12 | Migration 13 |
| Template Catalog tables, report-type seeds, canonical report type triggers and template-version link column | Migration 13 | Migration 14 |
| Template lifecycle / parent / inherited-header / span guard hardening | Migration 14 | Migration 15 |
| Template mutation and persisted-span ownership hardening | Migration 15 | Migration 16 |
| Shared BANK scope rebuild of template root | Migration 17 | Migration 18 |
| Canonical value-conversion policy triggers | Migration 16 | Migration 17 |
| Nullable CHECK integrity triggers for canonical period/facts and template lifecycle/scope | Migration 19 | Migration 20 |

The historical-v9 continuation does not replay the clean baseline or historical migrations 1–9. It reuses the same canonical and catalog migration functions with shifted migration numbers. Therefore the source defines the continuation operations, but does not independently establish the full pre-existing historical-v9 baseline shape. The shared-scope migration has explicit fail-closed checks for supported legacy root columns, constraints and FKs before rebuilding `company_table_template`.

### Findings / boundaries

1. **Polymorphic identity binding:** `canonical_identity_bindings.internal_id` is not protected by a relational FK. Do not treat an active binding as proof that the referenced internal row exists without the binding service/approval guards.
2. **Report type enforcement is trigger-backed:** `canonical_reports.report_type_id` is not an ORM FK. The catalog migration installs INSERT/UPDATE triggers against the canonical report-type table. Static metadata-only comparisons will miss this enforcement.
3. **Approval and extraction identifiers are not all registry FKs:** CanonicalReportVersion stores required source/extraction/template identities and hashes, but only approval references and the optional template_version_id are FK-linked. Other identity correctness depends on approval-scope triggers and application contracts.
4. **Canonical period date validity:** component CHECKs bound months to 1–12 and days to 1–31 and enforce ordering; they do not alone establish actual calendar-day validity. Migration 12's SQLite triggers are an additional enforcement layer.
5. **Template integrity is intentionally split between relational constraints and triggers:** composite FKs keep layout parents and worksheet/version scopes aligned; triggers enforce containment, inherited-header behavior, draft-only layout edits, approval/lifecycle transitions and extraction-span non-overlap/ownership.
6. **Migration 17/18 root rebuild is a physical-shape transition:** it replaces legacy company-only scope with COMPANY or shared BANK INDUSTRY scope and replaces the old natural-key uniqueness with two partial unique indexes. It checks legacy shape, preserves original rows and caller-owned SQL objects, and fails closed on unsupported schema drift.
7. **Nullable CHECK hardening is explicit:** Migration 19/20 adds INSERT/UPDATE triggers for six NULL-sensitive combinations. This is separate from the table CHECK declarations and must be included in any effective-constraint inventory.
8. No installed database state, historical-v9 baseline parity or live trigger presence is claimed by this static review.

**Status:** This completes the fourth source crosswalk segment only. Task 001 remains PARTIAL; other model families, full caller inventory, compiled-metadata comparison and owner-supplied installed-schema evidence remain outstanding. No code, tests, migration or database was changed or executed.


## Task 001 — Market / FX / Share / Forecast ORM–DDL–lineage crosswalk (2026-12-17)

### MarketDaily

- ORM table `market_daily`: integer autoincrement PK; required Company FK; nullable legacy Gregorian `trade_date`; nullable Jalali year/month/day; nullable OHLC, adjusted close, volume, value, trade count and source.
- ORM declares legacy UNIQUE(company_id, trade_date), Jalali month/day CHECKs, all-or-none Jalali identity CHECK, and partial unique `uq_market_daily_jalali_identity(company_id, jalali_year, jalali_month, jalali_day)` for complete Jalali tuples.
- Clean Migration 5 / historical-v9 Migration 11 add the three Jalali columns as nullable INTEGER via ALTER; they do not retrofit the ORM CHECK clauses. Clean Migration 10 / historical-v9 Migration 11 approval-scope migration adds the partial unique Jalali index and INSERT/UPDATE incomplete-tuple triggers. Clean Migration 12 / historical-v9 Migration 13 add full Jalali calendar-validity triggers, including leap-day validation.
- Disposition: the ORM CHECK-vs-DDL CHECK shape differs, but migration triggers provide stronger runtime enforcement for the Jalali tuple/date. Legacy Gregorian UNIQUE does not establish Jalali identity; the partial Jalali unique index does. Existing pre-migration duplicate and partial-tuple preflight is fail-closed.

### FXRate and FXConversionRule

- ORM `fx_rates`: integer PK; nullable legacy Gregorian `rate_date`; nullable Jalali components; required currency pair, Numeric(18,4) rate and rate_type; nullable source. Legacy UNIQUE(rate_date,currency_from,currency_to,rate_type), rate_type CHECK, Jalali component/all-or-none CHECKs, and partial unique Jalali identity index across date/currency pair/type.
- ORM `fx_conversion_rules`: integer PK; required metric_type, conversion_method and rate_type; optional description; CHECKs restrict metric_type to FLOW/STOCK/MARKET_VALUE and rate_type to the declared rate family.
- Clean Migration 6 / historical-v9 Migration 12 add nullable Jalali components. Clean Migration 10 / historical-v9 Migration 11 rebuild both FX tables to extend rate_type with EXCHANGE_CENTER, preserving table columns, inline constraints, SQL indexes and triggers; the same migration installs the Jalali partial unique index and incomplete-tuple triggers and adds canonical approval scope/source-token columns. Clean Migration 12 / historical-v9 Migration 13 install complete Jalali date-validity triggers.
- The rebuild rejects external FK dependencies and preserves SQL-backed objects; ORM Jalali CHECKs are not physically added by ALTER/rebuild, but trigger enforcement supplies stronger runtime validation. No FK is declared by either FX ORM model. The Gregorian nullable-key UNIQUE does not ensure uniqueness for Jalali rows; the partial Jalali index does.
- Model rate_type CHECK allows OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR in addition to the currently approved feed-level FREE_MARKET and EXCHANGE_CENTER types. Treat this as a model's broader technical enum, not permission to ingest those types absent owner-approved feed policy.

### Share history and CorporateAction

- Legacy ORM declarations in `src/models/share_action.py`: `share_count_history` has Company FK, effective Gregorian date, integer shares, Numeric capital and UNIQUE(company_id,effective_date); `corporate_actions` has Company FK, optional announcement date, required effective date/action type, optional old/new counts, Numeric ratio and UNIQUE(company_id,effective_date,action_type). These declarations do not themselves establish an append-only policy, source revision identity, Jalali date semantics, or a CorporateAction-to-share-count writer transaction.
- The current canonical implementation is separate: `CanonicalShareObservation` and `CompanySoftwareLifecycle` are created by clean Migration 11 / historical-v9 Migration 12. The canonical observation has Company CASCADE FK, nonnegative BigInteger shares, required Jalali effective date, server timestamp, optional self-supersedes FK, one successor per predecessor, and partial unique root identity per company/date. Migration triggers enforce append-only observations, lock lifecycle start after observations exist, reject observations before declared software-use start, and require supersession to stay within the same company/effective date with no existing successor. Clean Migration 12 / historical-v9 Migration 13 adds full Jalali date validity.
- No migration in the registered path copies or reconciles legacy `share_count_history` / `corporate_actions` rows into canonical observations. This is a confirmed dual-model / data-lineage disposition gap, not an instruction to migrate or delete legacy rows. Task 010's policy choice (manual audited action vs ingestion unit) and actual writer/caller/transaction boundary remain owner decisions; no silent writer policy is selected here.
- Canonical schema limitation: the supersedes FK is self-referential and UNIQUE prevents multiple successors, while the migration trigger enforces same company/date and no prior successor. The schema does not encode a general CorporateAction relationship; event storage remains a separate unresolved contract.

### Forecast output persistence

- `ForecastVersion` and `ForecastInputRefModel` are intentionally declared under isolated `LegacyForecastBase`, not active application `Base` metadata. The legacy schema includes series/version UNIQUE, horizon/scenario/version CHECKs, input-reference uniqueness and FK actions.
- Clean Migration 7 creates the two legacy output tables; clean Migration 8 drops them. Clean Migration 18 performs a final guarded removal. Historical-v9 continuation does not replay the clean v7/v8 create/drop pair; historical-v9 Migration 19 performs the final guarded removal. The final removal checks external FKs and view/trigger dependencies before dropping.
- Current active ORM metadata cannot recreate these output tables through generic `Base.metadata.create_all()`. The forecast ORM file is retained only to reproduce the historical migration-7 schema. No active persisted Forecast output model is intended by the current migration contract.

### Lineage summary and residuals

| Domain | Clean lineage | Historical-v9 continuation | Source-level result |
|---|---|---|---|
| Market Jalali columns | v5; identity index/guards v10; valid-date guards v12 | v11; identity index/guards v11; valid-date guards v13 | Runtime identity/date guarded; ORM CHECK DDL shape differs |
| FX Jalali + rate enum | v6; rebuild/identity v10; valid-date guards v12 | v12; rebuild/identity v11; valid-date guards v13 | Runtime guarded; rebuild preserves managed SQL objects |
| Canonical share | v11; date guards v12 | v12; date guards v13 | Canonical append-only model and triggers present |
| Forecast output removal | v7 create, v8 drop, v18 final guarded drop | v19 final guarded drop | Legacy-only persistence removed from active schema |
| Legacy ShareCountHistory / CorporateAction | Baseline metadata path only if their modules are registered/imported; no dedicated forward migration or canonical copy path identified | Pre-existing baseline dependency; continuation does not establish their physical presence | Unresolved legacy/canonical disposition and caller/transaction policy |

At the time of this dated crosswalk, registered terminal endpoints were clean v21 and historical-v9 v22; later dated addenda below record the current v22/v23 endpoints. This crosswalk is source-level only. It does not assert installed-schema parity, run tests/migrations, inspect an operational database, or authorize legacy share data migration. Task 001 remains PARTIAL pending the remaining compiled-metadata/caller and owner evidence gates.


## Task 001 — Consolidated current gap register and disposition (2026-12-17)

This section supersedes stale interim status wording in the earlier P-A entries where later W1 implementation has resolved the original finding. It separates source mismatches from actual remaining Task acceptance gates.

| ID | Current item | Status | Disposition / next action |
|---|---|---|---|
| G-01 | Migration-2 ALTER-added FKs on FinancialMetric.parent_metric_id and NormalizedFinancialFact.raw_fact_id / mapping_decision_id | **RESOLVED IN SOURCE; owner-verified** | F-01 forward retrofit is registered clean v20 / historical-v9 v21. W1 owner suite: 198 passed; orphan preflight, exact FK actions, preservation and rollback covered. Historical P-A01 is superseded. |
| G-02 | Canonical approval server-default parity | **RESOLVED IN SOURCE; owner-verified** | W1 F-03 parity correction and final 198-pass owner suite supersede P-A03's earlier mismatch disposition. |
| G-03 | Nullable CHECK / NULL-sensitive integrity cases | **RESOLVED IN SOURCE; owner-verified** | W1 F-02 six NULL guards and final owner suite supersede the earlier P-A06 candidate. |
| G-04 | Market/FX Jalali CHECK DDL shape vs trigger enforcement | **DOCUMENTED; no unmitigated gap established** | ALTER paths do not reproduce all ORM CHECK clauses, but migration guards enforce complete and valid Jalali dates. Keep as metadata-vs-physical-DDL shape difference; do not add redundant migration without a demonstrated contract failure. |
| G-05 | Legacy ShareCountHistory/CorporateAction vs canonical share observations | **PARTIAL — owner policy clarified; no data bridge authorized** | Owner confirms manual entry of changed total share counts and user-managed history. The UI appends canonical observations with explicit supersession; default Stage 5 now uses canonical observations visible at the forecast cutoff, retaining the legacy reader only when no canonical observation is visible and failing closed on incomplete canonical coverage. No migration/dual-write bridges the stores. Future Excel consumption is possible but not confirmed as deployed. Legacy retention/data disposition and any external consumers remain unresolved. |
| G-06 | Market/FX actual Feed profiles and source caller/revision evidence | **OPEN — source/owner evidence required** | Domain and persistence contracts are mapped, but actual source column names/order, date/number formats, source revision/availability metadata and complete dynamic caller inventory are not established by ORM/DDL alone. Existing FX sample only establishes the approved EXCHANGE_CENTER feed choice; it does not establish a FREE_MARKET sample. |
| G-07 | Full compiled Base.metadata vs migration-created schema comparison across both lineages | **PARTIAL — normalized ORM-vs-physical comparator gate owner-verified; broader dispositions/acceptance remain** | `src/tests/test_task001_compiled_metadata_parity.py` compares ORM CHECK/UNIQUE/index/partial-predicate/server-default declarations with physical SQLite inventories on disposable clean-v22 and historical-v9-v23 fixtures; trigger/view SQL is inventoried separately as migration policy. Latest owner-provided `temp.md` run: **5 passed in 2.35s**; both `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` report `differences: []`. The exact table-qualified partial-index predicate normalization resolved the last comparator delta. This verifies the focused comparator on disposable fixtures, not deployed-schema parity or overall Task 001 acceptance. G-07 and Task 001 remain PARTIAL pending remaining policy/acceptance dispositions and owner evidence. |
| G-08 | Complete repository-wide read/write/import/downstream caller inventory | **PARTIAL — static in-repository paths mapped** | Added `DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md`: MarketDaily CSV writer/readers, FX XLSX writer, legacy and canonical share paths, Stage 5 consumers and retired Forecast output persistence are mapped. Dynamic imports, external hosts, scheduled jobs and deployed downstream consumers remain owner-confirmation scope. |
| G-09 | Installed-schema and live connection identity | **PARTIALLY SUPPLIED; residual owner evidence** | Owner supplied a read-only inventory for the declared local SQLite file and integrity/FK checks. This does not independently prove the live process connection identity or every deployment/environment. Do not repeat the same local inventory request unless scope changes; obtain only missing process/deployment evidence. |
| G-10 | Forecast output tables | **INTENTIONALLY REMOVED** | Legacy Forecast metadata exists only to reproduce historical Migration 7; clean v8 and v18, and historical-v9 v19 remove output persistence. This is not a request to recreate forecast output tables. |

### Task 001 remaining executable/owner gates

1. Produce the compiled metadata and exact migration DDL comparison artifact for clean and historical-v9 paths, using disposable fixtures only.
2. Finish the Market/FX/Share/Forecast static caller and downstream inventory, then isolate only genuinely dynamic/external caller questions.
3. Obtain only missing owner evidence: live process DB identity / additional deployment scope; approved legacy share-data disposition and writer policy; actual feed profiles/revision evidence where a real supported feed is claimed.
4. Map the above evidence to the authoritative Task 001 Outcome/AC source and complete the final acceptance reconciliation. No Wave or Task closure is implied by completion of this source crosswalk.

**Current disposition:** the five entity-level source crosswalk segments are complete in this matrix. Task 001 remains PARTIAL; W2 remains OPEN. No pytest, migration, operational database access, or data mutation was performed for this crosswalk.


## Task 001 — Compiled metadata structural parity test added (2026-12-17)

Added `src/tests/test_task001_compiled_metadata_parity.py`. It builds three isolated SQLite files under pytest `tmp_path`: direct `Base.metadata.create_all()`, the complete clean migration path (v21), and the historical-v9 continuation fixture (v22). For each, it compares the full application metadata table inventory, per-table column inventory, primary-key shape and normalized foreign-key signatures. The historical fixture creates the supported v1–v8 baseline, records the documented pre-existing v9 marker/source-metadata columns, then runs the registered historical continuation. The test uses no configured application engine or persistent database.

This is the first executable structural parity layer, not a claim of full DDL parity. A follow-up test now compares the final clean-v21 and historical-v9-v22 SQLite constraint inventories: column types/nullability/defaults, CHECKs, UNIQUE constraints, explicit/partial indexes, PK/FK signatures, and trigger/view definitions. This is cross-lineage equivalence, not proof that every physical constraint is represented in ORM metadata; a normalized ORM-vs-DDL comparison and approved expected-difference register remain. The test is in the existing W2 owner-run module; owner verification is pending. No tests were run by the assistant. Task 001 remains PARTIAL; W2 remains OPEN.


## Task 001 — Static Market / FX / Share / Forecast caller inventory (2026-12-17)

Added `database/reports/DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md`. It maps MarketDaily CSV parsing/persistence/read APIs, FX XLSX adapter and FXRate writer, Stage 5 legacy and canonical readers, manual canonical share writer/UI, canonical share read adapter, forecast in-memory runtime and intentionally retired output persistence. The key confirmed compatibility gap is that default Stage 5 still reads legacy ShareCountHistory/CorporateAction, while the manual share UI writes only CanonicalShareObservation/CompanySoftwareLifecycle; canonical Stage 5 reads the latter only when explicitly opted in. No silent data migration, redirect or dual-write was made.

G-08 is PARTIAL: static in-repository Python paths are mapped; dynamic imports, external hosts, deployed entrypoints, scheduled jobs and downstream consumers remain unverified. G-05 remains OPEN for owner disposition; G-06 remains OPEN for source feed/revision evidence. Task 001 remains PARTIAL; W2 remains OPEN. No tests or DB operations performed.


## Task 001 — Cross-lineage SQLite constraint inventory parity (2026-12-17)

Extended `src/tests/test_task001_compiled_metadata_parity.py` with a disposable clean-v21 versus historical-v9-v22 comparison. The normalized inventory covers column type/nullability/default, CHECK constraints, UNIQUE constraints, explicit and partial indexes, primary keys, foreign keys, and SQLite trigger/view definitions. This tests that the two supported migration histories converge on the same inspected enforcement surface; it does not claim that every migration-owned trigger/index is declared in ORM metadata, nor does it provide a full canonical DDL snapshot. Owner run pending. No tests were run by the assistant. G-07 remains PARTIAL; Task 001 remains PARTIAL; W2 remains OPEN.


## Current-source and owner-evidence reconciliation — 2026-12-18

This addendum supersedes earlier dated statements in this matrix where current source or owner evidence has since advanced. Historical entries above are retained as history.

### Migration lineage and parity evidence

- Current registered terminal endpoints: **clean v22** and **historical-v9 v23**. Migration 22 / 23 adds the manual share-observation audit columns and insert guard.
- Owner-reported focused verification on 2026-12-18: **32 passed in 4.17s** across `test_canonical_share_history.py`, `test_share_history_ui.py`, and `test_task001_compiled_metadata_parity.py`.
- The earlier W2 corrected-module evidence remains separately recorded: `test_migration_2_foreign_key_retrofit.py` 7 passed; `test_canonical_writer.py` 37 passed; `test_task001_compiled_metadata_parity.py` 4 passed. These command results are not added together because the 32-pass focused command overlaps the parity/share-history coverage.
- The parity tests compare Base.metadata table/column/PK/FK shape with clean and historical-v9 disposable schemas, and compare the two migration lineages' physical SQLite constraint inventories. They do **not** yet establish complete normalized ORM-declaration-to-physical-DDL equivalence. G-07 therefore remains PARTIAL.
- The tested local Git revision/SHA was not supplied; no revision attribution is inferred. No configured or operational database was read or modified.

### Share-history reader and manual audit current state

- The default Stage 5 path now selects canonical manual share observations visible at the forecast cutoff. It retains the legacy ShareCountHistory/CorporateAction reader only when no canonical observation is visible; incomplete canonical coverage fails closed, and future-recorded observations cannot switch the source path for an earlier cutoff.
- Owner selected manual option A outside feed / `IngestionRun`. New observations require manually supplied `recorded_by` and `change_reason`; the service generates UTC `recorded_at`; UI owns the transaction; clean v22 / historical-v9 v23 enforce required audit fields on insert.
- Operator identifier is not authenticated. Legacy rows may retain NULL audit fields. No automatic CorporateAction writer, dual-write, backfill, or operational migration is implemented or authorized.
- G-05 is narrowed to legacy data disposition/retention and unverified external consumer policy. G-06 still needs real Market/FX feed profile and source revision/availability evidence. G-08 still needs owner confirmation of external/dynamic/deployed callers. Task 001 remains PARTIAL; W2 remains OPEN.

No new tests were run by the implementer. All test counts above are owner-reported; no operational database, migration, SQL or data mutation was performed.


## G-07 normalized ORM ↔ physical DDL comparison — source audit update (2026-12-18)

**Evidence boundary:** Static review of current Base.metadata model declarations, src/migrations/runner.py, and src/tests/test_task001_compiled_metadata_parity.py. No test, migration, SQLite fixture, PRAGMA, or operational database was executed during this review.

### What the current parity test proves — and does not prove

The current test module proves (1) table/column inventory, primary-key shape and foreign-key shape against compiled metadata for clean v22 and historical-v9 v23 fixtures; and (2) equality of the two migration lineages' physical SQLite inventory after excluding the two documented historical-v9 raw_financial_facts columns. Its physical inventory includes column type/nullability/default, CHECK, UNIQUE, explicit/partial indexes, PK/FK, triggers and views.

It does **not** compare that physical inventory to the ORM's declared CHECK/UNIQUE/index/server-default declarations. The test's own _sqlite_constraint_inventory docstring explicitly limits the comparison to clean-versus-historical lineage parity. Therefore, the 4-pass owner result is not evidence that G-07's normalized ORM-to-DDL comparison is complete.

### Confirmed source-level difference classes for the normalized comparison

| ID | ORM declaration | Migration / physical-schema source | Required disposition |
|---|---|---|---|
| G07-D01 | MarketDaily and FXRate declare Jalali month/day and all-or-none tuple CheckConstraints. | ALTER-added Jalali columns are not retrofitted with those CHECK clauses in the Market/FX migration path. Migration-owned INSERT/UPDATE triggers enforce tuple completeness and later date validity; partial unique indexes enforce natural keys. | Preserve as an explicit CHECK-vs-trigger difference. A comparator must not equate object shape; acceptance must compare effective rejection behavior and separately report the physical DDL difference. |
| G07-D02 | CanonicalApproval.scope_json and is_active have SQLAlchemy client-side defaults but no ORM server_default. | Migration DDL supplies DEFAULT '{}' for scope_json and DEFAULT 1 for is_active. | Confirmed server-default metadata mismatch. Decide whether to add matching server_default declarations or formally retain migration-only defaults; do not silently allowlist without owner/architecture disposition. |
| G07-D03 | CanonicalShareObservation.recorded_by and change_reason are nullable ORM columns to preserve legacy rows; no ORM declaration can express the new-insert audit requirement by itself. | Migration 22 / historical-v9 23 adds a SQLite BEFORE INSERT trigger requiring nonblank, bounded audit fields. | Intentional migration-owned enforcement. Keep nullable model fields for legacy compatibility, but include trigger requirement in the effective-contract comparison and test evidence. |
| G07-D04 | IndustryCatalogSeedHistory ORM declares PK/CHECK shape, not append-only or monotonic mutation semantics. | Migration 21 / historical-v9 22 creates UPDATE/DELETE immutability and monotonic INSERT triggers. | Intentional migration-owned behavior; document as trigger-only contract, not ORM parity. |
| G07-D05 | Several models use SQLAlchemy default= (for example ingestion counters, Company.status, mapping defaults and timestamps) rather than server_default=. | A metadata-created SQLite table does not necessarily encode a client-side Python default as a physical column default; migration-created DDL may also add defaults explicitly. | Comparator must classify client defaults separately from server defaults. The presence/absence of a physical DEFAULT must be compared only against server_default, while Python-side defaults are a separate application contract. |

### Safe next implementation boundary

A normalized comparator should produce three separate inventories rather than one boolean equality assertion:

1. **ORM physical declarations:** columns, nullability, PK/FK, CHECK, UNIQUE, indexes/partial predicates, and server defaults compiled from Base.metadata.
2. **Physical SQLite declarations:** the corresponding inspector/sqlite_master inventory from disposable clean-v22 and historical-v9-v23 fixtures.
3. **Application/migration enforcement:** triggers and other migration-owned behavior, with explicit identifiers and expected effects.

Every difference must be classified as either (a) unintended mismatch, (b) intentional migration-owned enforcement, (c) client-side-only default, or (d) unresolved. G07-D01 through D05 are the currently evidenced categories, not an exhaustive table-by-table diff. The repository has not yet supplied a normalized all-table result or a reviewed complete allowlist. In particular, P-A01's migration-2 FK omission and P-A06's nullable CHECK/preflight candidate remain separately tracked; this section does not close either finding.

**Disposition:** G-07 remains PARTIAL. The source audit narrows the expected comparison contract and prevents the existing lineage-equality test from being overstated. The source audit does not claim a test rerun.


## Current-source reconciliation — 2026-12-18 (G-07 follow-up)

**Evidence boundary:** static inspection of the current `master` model declarations and migration registry only. No tests, migrations, SQLite PRAGMA, or operational database were executed or inspected in this step.

### Corrections to prior discrepancy statements

- **P-A03 is resolved in current ORM source.** `CanonicalApproval.scope_json` now declares both the client-side default and `server_default=text("'{}'")`; `is_active` declares both the client-side default and `server_default=text("1")`. The earlier statement that neither field declares a server default is stale and must not be used as a current finding. The raw migration defaults for these two fields are now aligned at the declared server-default level. Historical migration snapshots remain immutable; this is a current-source reconciliation, not proof about any installed database.
- The current clean migration registry ends at **22** (`manual_share_observation_audit`). The historical-v9 continuation ends at **23** (`manual_share_observation_audit_after_legacy_v9`). Earlier matrix sections referring to clean v19 / historical-v9 v20 describe an older source revision and are superseded for current work.
- The prior report's opening summary and consolidated table should be read with this dated correction: P-A03 is no longer an open ORM-vs-server-default discrepancy in current source.

### Current G-07 comparison layers

| Layer | What is compared | Current evidence / disposition |
|---|---|---|
| ORM declared structure | Tables, columns, PKs, FKs | Existing parity test covers table/column/PK/FK shape against clean-v22 and historical-v9-v23 fixtures; owner previously reported the focused suite passing. |
| ORM declared CHECK / UNIQUE / INDEX | Model `CheckConstraint`, `UniqueConstraint`, and `Index` declarations versus physical SQLite objects | Not yet covered by a complete normalized ORM-to-physical assertion. Existing test inventories physical objects across the two migration lineages only. |
| Physical migration-only enforcement | Triggers, partial indexes, raw migration defaults, and rebuild-created objects | Must remain a separate inventory. A trigger may intentionally enforce an ORM invariant without reproducing a table CHECK; do not treat it as identical DDL shape. |
| Defaults | Client-side `default` versus database `server_default` and migration-added SQL defaults | Must be compared as separate categories. Current CanonicalApproval server defaults are aligned in ORM source; Python-side defaults such as timestamp callables are not server defaults. |

### Confirmed distinctions to carry into the comparator

1. **MarketDaily / FXRate Jalali invariants:** ORM CHECK declarations and migration-created trigger enforcement are different physical mechanisms. Report both the absent physical CHECK and the corresponding trigger family; do not collapse them into a blanket “equivalent” result.
2. **CanonicalShareObservation audit fields:** ORM columns remain nullable to preserve historical rows; migration 22 / 23 adds a database INSERT trigger requiring nonblank `recorded_by` and `change_reason` for new writes. This is intentionally a trigger-enforced write policy, not a NOT NULL column contract.
3. **IndustryCatalogSeedHistory:** append-only / seed-version mutation policy is migration-trigger-owned. Its ORM CHECK declarations cover positive version and hash length, but do not express the full mutation policy.
4. **CanonicalApproval defaults:** current ORM server defaults for `scope_json` and `is_active` remove the earlier P-A03 source-level mismatch. Preserve client and server defaults as distinct comparator fields.
5. **Migration 2 FK retrofit:** P-A01 remains a separately documented legacy-lineage issue. The current clean registry includes migration 20 to retrofit the three FKs; historical-v9 continuation includes the corresponding migration 21. The earlier pre-v2 legacy shape acceptance fixture remains necessary to prove the old path is handled correctly.
6. **Template scope nullable CHECK:** P-A06 remains a separate SQL three-valued-logic / preflight question; do not mark it resolved merely because clean and historical migration inventories match.

### G-07 disposition

G-07 remains **PARTIAL**. The next implementation increment is a normalized comparator that emits three independent result sets—(a) ORM-declared constraints/indexes/defaults, (b) physical SQLite objects for each supported lineage, and (c) explicit trigger-enforced policies—with discrepancy IDs attached to each delta. It must not use a broad allowlist that suppresses unclassified differences. The comparator itself still requires owner-run verification on disposable metadata, clean-v22, and historical-v9-v23 fixtures before G-07 can advance.


## G-07 comparator implementation — 2026-12-18

A source change now adds a normalized ORM-to-physical SQLite contract inventory to `src/tests/test_task001_compiled_metadata_parity.py`:

- ORM layer: CHECK expressions, UNIQUE constraints, indexes (including SQLite partial predicates), and explicit `server_default` values.
- Physical layer: the corresponding SQLite inspector objects for each migrated table.
- Migration-policy layer: trigger/view SQL remains separately inventoried; triggers are not silently counted as equivalent CHECK constraints.
- Difference output: each table/contract delta records `orm_only`, `physical_only`, and an initial `UNCLASSIFIED` disposition. No blanket allowlist is applied. The test emits the categorized delta and trigger/view inventory as `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` JSON lines; run with `pytest -s` to retain the audit output.
- Client-side Python defaults are intentionally excluded from server-default comparison.

The added test creates disposable clean-v22 and historical-v9-v23 SQLite fixtures and exercises the comparator's inventory contract on both supported migration paths. It has **not** been run by the assistant or owner in this step. The first owner-run result must inspect the emitted differences and assign evidence-backed dispositions before any difference can be accepted.

**Status:** G-07 remains PARTIAL. Comparator source is committed; runtime behavior and the actual delta register are not yet verified.


## G-07 comparator reconciliation — 2026-12-18 (source increment 2)

The first owner-run comparator output from `temp.md` completed with 5 passing tests and reported three representation deltas. Source review classified and addressed them:

- **CanonicalApproval unnamed UNIQUE:** SQLite's table-level `UNIQUE` is represented internally as an `sqlite_autoindex`. The physical comparator now inspects `PRAGMA index_list/index_info` and reconciles unnamed unique constraints by column signature, rather than treating an Inspector omission as a schema mismatch.
- **DerivedFinancialFactInput partial uniqueness:** the two Migration 12 partial unique indexes are now declared in `DerivedFinancialFactInput.__table_args__` using SQLAlchemy `Index(..., unique=True, sqlite_where=...)`. The migration definitions remain unchanged; ORM-created metadata now carries the same SQLite partial-index contract.
- **ReportVersion boolean predicate:** SQL normalization now treats SQLite `IS TRUE` and `IS 1` (and corresponding false forms) as equivalent predicate spellings, while retaining the actual index name, uniqueness, columns, and predicate in the inventory.

The comparator now fails on any remaining ORM/physical contract delta after these narrowly scoped normalizations; it does not silently allowlist unknown differences. Both clean-v22 and historical-v9-v23 fixtures remain in scope.

**Verification status:** source changes are committed, but the updated comparator and metadata-created partial indexes have not yet been owner-run. G-07 remains PARTIAL until the focused suite passes and the new audit output shows no unresolved differences on both migration lineages. This is source-level alignment, not a claim about any deployed database.


### G-07 comparator predicate qualification correction — 2026-12-18

The latest owner-provided `temp.md` run still reported one unresolved delta in `report_versions.uq_report_current_version`: ORM predicate `report_versions.is_current_version is 1` versus SQLite Inspector predicate `is_current_version is 1`. The other four tests passed; the focused module result was **1 failed, 4 passed**. This is a repeated unresolved failure, not a passing verification.

A further narrow source correction is now committed in `src/tests/test_task001_compiled_metadata_parity.py` (commit `4e63bdb5ca7843d737c4bceaeeb62c82cee3c6eb`): index predicates alone now pass through `_normalize_index_predicate(value, table_name)`, which removes only the exact current table-name qualifier before comparison. The predicate expression, index identity, uniqueness and indexed columns remain compared. General CHECK/default normalization is unchanged; no broad SQL qualifier stripping or delta allowlist was introduced.

**Verification:** not run after this source correction. G-07 remains PARTIAL pending the owner rerun on both disposable lineages and confirmation that `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` contain no differences. This does not establish deployed-schema parity.


## G-07 normalized ORM ↔ physical DDL comparator — owner verification (2026-12-18)

The latest owner-provided `temp.md` records:

```text
pytest -s src/tests/test_task001_compiled_metadata_parity.py -q
5 passed in 2.35s
```

Both emitted audit summaries are clean:

- `ORM_DDL_AUDIT[clean]`: `differences: []`
- `ORM_DDL_AUDIT[historical_v9]`: `differences: []`

The audit output retains trigger/view inventory separately from ORM CHECK/UNIQUE/index/server-default comparison. The previously unresolved `report_versions.uq_report_current_version` partial-index predicate delta is resolved by the narrowly scoped table-qualifier normalization; the expression and index identity/signature remain compared.

**Disposition:** the focused normalized ORM-to-physical comparator verification gate is **PASSED on owner-reported disposable SQLite fixtures**. The tested local Git revision/SHA was not included in `temp.md`; no revision attribution is inferred. This does not prove deployed/operational schema parity and does not close G-07 or Task 001: remaining migration-policy/acceptance dispositions and owner-only evidence remain open.

No operational database, migration, PRAGMA, or data mutation was performed as part of this documentation reconciliation.


## Task 001 — migration endpoint refresh after Feed Profile, Market correction and authentication increments (2026-12-18)

A fresh static read of `src/migrations/runner.py` confirms the current registered endpoints have advanced beyond the v22/v23 endpoints used by the earlier G-07 owner verification:

- Clean-install lineage: **v1–v26**, terminal migration `application_user_authentication`.
- Historical-v9 continuation: **v1–v27**, with continuation migrations v10–v27, terminal migration `application_user_authentication_after_legacy_v9`.
- The intervening clean migrations are v23 `versioned_feed_profile_catalog`, v24 `market_csv_source_columns`, v25 `market_daily_correction_workflow`, and v26 `application_user_authentication`; the corresponding historical-v9 continuation is v24–v27.

The current `test_task001_compiled_metadata_parity.py` source has already been advanced to build and compare clean-v26 and historical-v9-v27 fixtures. This is a source-level test-scope update only. The previously recorded owner result of 5 passed with empty audit deltas was against disposable clean-v22 / historical-v9-v23 fixtures and **must not be carried forward as runtime verification of the new v26/v27 endpoint**. The normalized ORM-to-physical comparator therefore requires one focused owner rerun on the current endpoints, including review of both emitted audit summaries. No test, migration, PRAGMA, or operational database was executed during this static endpoint refresh.

**Disposition:** current source endpoints are reconciled; current v26/v27 comparator execution remains pending. Task 001 and W2 remain PARTIAL / OPEN.


## Task 001 — current v26/v27 owner comparator verification (2026-12-18)

Owner supplied `temp.md` with the command:

```powershell
python -m pytest -s src/tests/test_task001_compiled_metadata_parity.py -q
```

Result: **5 passed in 2.72s**. Both current disposable lineage summaries report `differences: []`:

- `ORM_DDL_AUDIT[clean]`: no normalized ORM-to-physical differences.
- `ORM_DDL_AUDIT[historical_v9]`: no normalized ORM-to-physical differences.

Each lineage emitted a separate trigger/view policy inventory containing **121 triggers and zero views**. The two inventories are exactly equal by normalized record, including names, target tables and SQL definitions. This is a separate policy inventory and is not conflated with the ORM-declaration difference list.

This owner result closes the focused current-endpoint comparator execution gate for clean v26 / historical-v9 v27. It does not by itself close all of G-07 or Task 001: outstanding policy dispositions (including P-A01/P-A06), legacy share-data decision, external/deployed caller and live-connection scope, Feed Profile/source revision evidence, and authoritative Task Outcome/AC reconciliation remain open. The local tested Git SHA was not included in `temp.md`; no commit-level attribution is inferred. This is owner-run disposable-fixture evidence, not an operational database migration or live-database inspection.


## P-A01 / P-A06 — current implementation and test-coverage reconciliation (2026-12-18)

A static review of current src/migrations/runner.py, src/tests/test_migration_2_foreign_key_retrofit.py, and src/tests/test_schema_integrity_parity.py narrows the remaining status of the two historical high-priority findings.

### P-A01 — Migration-2 foreign-key retrofit

- The original Migration 2 gap is addressed by the forward-only SQLite retrofit registered as clean migration v20 and historical-v9 continuation v21.
- The current dedicated test module constructs pre-retrofit tables with the three FK columns present but without FK declarations; it verifies the three FK definitions, ON DELETE SET NULL for financial_metrics.parent_metric_id, NO ACTION for the two normalized-fact references, row/index/trigger/view/sequence preservation, orphan rejection before rebuild, and rollback of schema plus migration ledger on interruption.
- The same module verifies the clean lineage reaches v26 and historical-v9 reaches v27, with the retrofit entries in their expected ledger positions.

**Boundary:** this is strong disposable-fixture implementation and source-test coverage. The latest temp.md does not contain an owner-run result for test_migration_2_foreign_key_retrofit.py; no runtime pass is claimed from the comparator's 5-pass output. A focused owner result for the dedicated retrofit module remains outstanding unless a separately supplied run artifact is added.

### P-A06 — nullable CHECK / UNKNOWN cases

- The nullable-integrity guard is registered as clean migration v19 and historical-v9 continuation v20.
- Current tests exercise six exact cases (INSTANT months length, DURATION basis, ZERO_FALLBACK value, INDUSTRY code, APPROVED actor, RETIRED actor) with direct-SQL INSERT and UPDATE rejection. The tests assert the specific F02_*_REQUIRED trigger error, remove unrelated lifecycle guards in isolated fixtures where needed to attribute the rejection, and include valid control inserts.
- The dedicated F-02 lineage fixture covers metadata-created, clean-v26 and historical-v9-v27 schemas. Migration preflight tests also verify existing violations and conflicting reserved trigger names fail without partial guard installation.

**Boundary:** source-level coverage is present across all three schema paths. The latest temp.md contains only the focused ORM/DDL comparator command and does not provide an owner-run result for the full test_schema_integrity_parity.py module. Do not treat the comparator's 5-pass output as P-A06 runtime evidence.

### Current disposition

The earlier descriptions of P-A01/P-A06 as wholly unimplemented are stale: both have forward migration guards/retrofit code and dedicated regression coverage. Their implementation/source-coverage work is substantially addressed; the remaining evidence gate is owner-run execution of the dedicated test modules on the current checkout, with tested SHA recorded. Neither finding is closed solely by static inspection. Task 001 and W2 remain PARTIAL / OPEN.


## P-A01 / P-A06 — owner-run focused regression verification (2026-12-18)

Owner supplied the following local checkout evidence:

- Tested Git HEAD: `fdf9026fd677c93eed66ef213e7b148a013d0b05`
- Command: `python -m pytest -q src/tests/test_migration_2_foreign_key_retrofit.py src/tests/test_schema_integrity_parity.py`
- Result: **57 passed in 9.35s**.

This run directly covers the dedicated Migration-2 foreign-key retrofit and nullable-integrity regression modules on the stated checkout. It closes the outstanding focused owner-run execution gate for P-A01/P-A06 source regression coverage. It does not establish operational/deployed database state, external caller scope, migration-policy approval, legacy Share disposition, Feed Profile/source revision evidence, or complete Task001 acceptance reconciliation.

**Disposition:** P-A01/P-A06 focused source regression verification PASSED on owner-reported local checkout `fdf9026fd677c93eed66ef213e7b148a013d0b05`. Task 001 remains PARTIAL and W2 remains OPEN pending the other explicitly listed acceptance/evidence items. No tests or database operations were executed by the assistant.

## G-06 — Feed Profile implementation versus source-provenance evidence (2026-12-18)

A static review of current src/models/feed_profile.py, src/ingestion/feed_profile_contract.py, src/ingestion/feed_profile_repository.py, the Market/FX profile ingestion entrypoints and their focused tests establishes the following boundary.

### What the current Feed Profile implementation proves

- Feed Profiles are versioned, approval-gated configuration records. A profile version stores a deterministic configuration digest, lifecycle/approval state and a typed MARKET or FX configuration.
- MARKET V1 fixes the Jalali CSV contract to the exact source header sequence and ignored columns; its typed config binds company, ticker, market identity and a caller-supplied source_identity.
- FX V1 fixes USD/IRR SELL semantics, rate type, units and multiplier. Both FREE_MARKET and EXCHANGE_CENTER are supported by the contract.
- Profile ingestion resolves an exact approved version, checks the parsed header/ticker or FX conversion semantics, and writes its profile-version ID into IngestionRun. Synthetic tests exercise these controls and audit binding.

### What it does not prove or persist

The current profile/config and ingestion models do not provide evidence fields for the acquired artifact itself:

- no source-issued record/publication ID or source revision/correction ID;
- no source_published_at or source_available_at;
- no artifact SHA-256 / immutable acquisition-manifest reference on IngestionRun or MarketDaily/FXRate;
- no verified download/export URL, request parameters, or transformation lineage;
- no per-row linkage to a publisher record/revision.

The configuration digest is a hash of the approved profile configuration, not a hash of the CSV/XLSX artifact and not a publisher revision identifier. The ingestion profile-version FK proves which approved configuration was selected for a run; it does not authenticate where the workbook/CSV came from.

### Focused test evidence boundary

The Market and FX profile ingestion tests construct temporary CSV/XLSX files and synthetic approved profiles. They prove contract enforcement and transactional/audit behavior, not provenance of the owner's real saman_price_history.csv or dollar-history.xlsx. The existing source-provenance dossier remains authoritative for those artifacts: their local hashes are observed, but publisher record identity, revision, publication/availability timestamps and acquisition transformation remain UNKNOWN/BLOCKED. In particular, FREE_MARKET has no representative real artifact in the current dossier; the existing FX workbook is owner-designated EXCHANGE_CENTER but not linked to an official export/profile.

### G-06 disposition

Feed Profile configuration/versioning is implemented and its synthetic contract tests exist. The remaining G-06 blocker is now more precisely classified as artifact/source provenance and temporal lineage, not absence of a versioned configuration catalog. Do not equate profile approval or config_sha256 with source authenticity.

A future schema/design increment should decide whether to add an immutable ingestion-artifact/acquisition-manifest entity (artifact hash, media type, byte length, acquisition URI/parameters or protected manifest reference, acquired_at, publisher identity/record ID, published_at, first_available_at, source revision/correction ID, transformation version, and row-to-source-record linkage where available). Do not implement this schema without the relevant owner/architecture decision because some publishers may not expose all fields; unavailable publisher fields must remain explicitly UNKNOWN rather than fabricated.

Owner evidence required to advance the current artifacts: (1) the exact non-secret acquisition script/configuration and invocation, or an acquisition manifest, linking the observed SHA-256 to source endpoint and parameters; (2) publisher record IDs/archive/export for the dates represented; (3) source-issued publication/availability/revision/correction metadata if supplied; (4) for FREE_MARKET, a representative original artifact and its source acquisition chain if that feed is claimed as supported in current operations. Task 025 / G-06 remains OPEN until the owner evidence is supplied or the feed is explicitly scoped out.


## G-05 / G-07 status correction after owner verification (2026-12-18)

- P-A01 / P-A06: focused owner-run regression evidence is recorded in this matrix: 57 passed in 9.35s on checkout fdf9026fd677c93eed66ef213e7b148a013d0b05. The dedicated implementation/source-regression execution gate is PASSED; do not retain earlier stale statements that these findings remain unimplemented or lack focused owner execution. This does not resolve unrelated operational/deployment acceptance.
- G-07: current clean-v26 / historical-v9-v27 comparator verification is recorded above: 5 passed in 2.72s, empty normalized differences on both paths, and equal 121-trigger/zero-view inventories. This closes the focused current-endpoint comparator gate, not all policy dispositions.
- G-05: the owner-selected manual audited-action option A is implemented: new canonical share observations require operator-supplied recorded_by/change_reason, with UTC recorded_at, append-only supersession and caller-owned transaction. This is a manual workflow; it does not authenticate the manually entered actor, backfill legacy ShareCountHistory/CorporateAction, dual-write, or establish external consumer behavior. Remaining G-05 scope is legacy retention/data disposition and confirmation of external consumers, not an unselected A/B writer policy.



---

### Absorbed: WAVE_W2_REPORT.md — absorbed test-coverage/risk evidence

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


---

### Absorbed: WAVE_W2_REPORT.md — absorbed current lineage endpoint correction

# DB-AUD-001 Package A — migration lineage endpoint delta

**Date:** 2026-12-17  
**Task:** 001 / DB-AUD-001  
**Purpose:** Supersede only the stale terminal-version crosswalk in the historical Package A inventory. This is a source-level documentation delta, not a migration or installed-schema claim.

## Current registered migration endpoints

| Lineage | Exact registered prefix | Terminal migration identity | Source |
|---|---:|---|---|
| Clean install | v1–v20 | v20 `migration_2_foreign_key_retrofit` | `src/migrations/runner.py::_migration_list()` |
| Historical-v9 recovery | v1–v21 | v21 `migration_2_foreign_key_retrofit_after_legacy_v9` | `src/migrations/runner.py::_legacy_v9_recovery_migration_list()` |

The historical-v9 lineage has its own v9 identity (`codal_excel_source_metadata`) and therefore continues from v10. Its migration numbers are not interchangeable with clean-install migration numbers. The Runner validates an exact contiguous prefix and the exact registered name for each version before applying further migrations.

## Delta from the historical Package A endpoint

The prior Package A inventory recorded clean v1–v18 and historical-v9 v10–v19. Those endpoints are stale. The current source adds:

- Clean v19: `nullable_check_integrity_guards`
- Clean v20: `migration_2_foreign_key_retrofit`
- Historical-v9 v20: `nullable_check_integrity_guards_after_legacy_v9`
- Historical-v9 v21: `migration_2_foreign_key_retrofit_after_legacy_v9`

The historical-v9 sequence begins with the already recorded prefix through v9; the terminal continuation is v10–v21.

## Acceptance boundary

This delta corrects the source registry crosswalk only. It does not assert that any installed database has either terminal version, does not establish a live application connection identity, and does not replace owner-supplied installed-schema evidence. No database was opened, no migration was run, no data/schema was changed, and no pytest was executed by the assistant.


## Superseding endpoint correction — Industry seed history migration (2026-12-17)

The terminal endpoints in the original delta above are now superseded by the additive Industry seed-history migration:

| Lineage | Exact registered prefix | New terminal migration identity |
|---|---:|---|
| Clean install | v1–v21 | v21 `industry_catalog_seed_history` |
| Historical-v9 recovery | v1–v22 | v22 `industry_catalog_seed_history_after_legacy_v9` |

The previous retrofit migrations remain unchanged at clean v20 and historical-v9 v21. The new migration creates `industry_catalog_seed_history` and SQLite triggers that reject UPDATE and DELETE. No earlier migration identity or ledger row is rewritten. This remains source-registry evidence only; installed-schema identity requires owner-supplied read-only evidence. No pytest or migration was run by the assistant.


## 4. Current runner endpoint correction — 2026-12-21

**This section supersedes the endpoint tables in Sections 2–3 above.** Those sections remain as dated historical deltas and must not be used as the current migration registry.

The current source-level reconciliation in `DB_DES_050_CURRENT_RUNNER_PHASE0_RECONCILIATION_2026-12-21.md` establishes:

| Lineage | Current registered physical prefix | Current terminal migration | Next physical slot |
|---|---:|---|---:|
| Clean install | v1–v27 | v27 `historical_share_effective_dates_before_onboarding` | v28 |
| Historical-v9 recovery | v1–v28 (continuation v10–v28) | v28 `historical_share_effective_dates_before_onboarding_after_legacy_v9` | v29 |

The owner-reported operational database and its precautionary backup have matching recorded historical-v9 ledgers through v28. DB-DES-052 §13 records recovery of the authentic historical v1–v8 Runner source and changes the continuity classification to `PREFIX_SOURCE_VERIFIED`.

**Forward-upgrade boundary:** historical-v9 v29 remains on HOLD and is not allocated or authorized. The hold is no longer attributed to missing historical v1–v8 source; it remains because independent Preflight, schema-snapshot qualification, data-invariant coverage, runtime capability and authorization gates are not yet satisfied. The clean v28 slot is a source registry fact, not authorization to implement or apply a migration.

This correction is source/document reconciliation only. It does not allocate a migration, alter a ledger, authorize an upgrade, or claim installed-schema state beyond the owner-supplied evidence explicitly described in DB-DES-052. No tests or migrations were run for this documentation update.



---

### Absorbed: WAVE_W2_REPORT.md — absorbed Entity/Report/PIT audit

> **HISTORICAL / SUPERSEDED — 2026-11-21:** PDF-path observations and plans in this document describe the retired implementation and do not define current support or acceptance. File inputs are Excel/CSV only. See database/reports/DB_CODAL_RETIRE_001_EXCEL_CSV_ONLY_RETIREMENT.md.

# DB-AUD-003 / DB-AUD-004 — Entity, ReportVersion and PIT implementation audit

**Date:** 2026-11-19  
**Branch:** `master`  
**Scope:** Read-only inspection of current tracked implementation. No ORM, schema, migration, data, code, or test changes. Tests were not run.

## Executive result

- **DB-AUD-003 — PARTIAL:** the current ORM materially exceeds or differs from the approved V1 Company/Industry contract. Industry parent-child support remains in the model; Company contains several fields excluded from the V1 fixed-identity list. The migration runner bootstraps current metadata but has no inspected dedicated Entity reconciliation/catalog-seed migration. Runtime catalog/data state was not accessible.
- **DB-AUD-004 — PARTIAL:** Report and ReportVersion have basic version numbering, publication timestamp, restatement flag, supersession pointer, and a one-current-version-per-report partial unique index. However, Report still owns a mandatory single FinancialPeriod; identity/idempotency is incomplete when CODAL tracking ID is absent; version ingestion makes the latest-ingested version current without comparing publication chronology; and no compliant PIT selector was evidenced in the inspected paths.

## Evidence inspected

1. `src/models/entity.py`
2. `src/models/report.py`
3. `src/migrations/runner.py`
4. `src/ingestion/service.py`
5. `src/ingestion/codal/adapter.py`
6. `src/ingestion/codal/ingestion.py`
7. `database/reports/DB_DES_003_REPORT_PERIOD_CONTRACT.md`
8. Master Packet §3.1, §3.3, §4.1–4.2 and Task definitions.

## DB-AUD-003 — Entity / Industry

### Observed implementation

- `Industry`: `industry_id`, unique non-null `industry_code`, non-null `industry_name`, and nullable self-FK `parent_industry_id` with `ON DELETE SET NULL`.
- `Company`: `company_id`, nullable unique `national_id`, non-null `ticker`, non-null `company_name`, non-null FK `industry_id`, nullable `codal_symbol`, nullable `fiscal_year_end`, non-null `status` defaulting to ACTIVE, non-null `is_active` defaulting true, and `created_at`.
- The approved V1 fixed Company identity is exactly `company_id`, `company_name`, `ticker`, and `industry_id`. The current model therefore has extra fields and overlapping status concepts (`status` and `is_active`); `national_id` and `codal_symbol` are not part of the approved fixed list.
- Industry's self-reference permits parent/sub-industry hierarchy even though parent/sub-industry is out of V1 scope.
- The model has no industry active/status field, despite the logical catalog description including a status attribute. This is a contract-to-model discrepancy to resolve in physical design; it is not permission to add a column.
- No uniqueness constraint on Company ticker was observed. The approved contract does not state that ticker itself is a stable company key; `company_id` is the stable identity.
- `src/migrations/runner.py` imports both models and baseline migration creates `Base.metadata`; the inspected migration list contains no explicit industry catalog seeding or Entity-contract reconciliation migration.
- The inspected CODAL persistence service accepts `company_id` and relies on a FinancialPeriod company match plus database FK behavior. No explicit pre-admission validation of an approved industry catalog or exact Company V1 identity was evidenced in this path.

### Impact / required follow-up

1. Decide how to reconcile legacy extra Company fields and Industry parent relation with the strict V1 contract without destructive deletion.
2. Confirm the authoritative seven-industry catalog seed and whether existing DBs contain unrecognized codes.
3. Inspect all Company/Industry readers, writers, imports, API/DTOs and existing database rows before proposing migration.
4. Verify that every ingestion entry point rejects missing/invalid Company and Industry, not only the CODAL persistence path inspected here.

### Data limitation

No live SQLite file, configured environment, schema snapshot, or row sample was available through this read-only GitHub file inspection. Existing parent rows, Company field population, duplicate tickers, invalid industry references, and actual catalog coverage remain unknown.

## DB-AUD-004 — Report / ReportVersion / PIT

### Observed implementation

- `Report` has `company_id`, free-text `report_type`, optional unique `codal_tracking_id`, title, mandatory `financial_period_id`, source URL, optional self-reference `original_report_id`, `is_correction`, and creation timestamp.
- The mandatory Report-level `financial_period_id` conflicts with the approved multi-period contract: a single ReportVersion can publish multiple FinancialPeriods and each FinancialFact must attach to its own actual period. The Report primary period may remain descriptive only if separately reconciled; it cannot substitute for per-fact period identity.
- `ReportVersion` has `report_id`, `version_number`, non-null `publication_datetime`, `is_current_version`, `is_restated`, optional `supersedes_version_id`, and creation timestamp.
- A unique constraint exists on `(report_id, version_number)`; a partial unique index enforces at most one current version per report.
- Migration 4 checks for multiple current versions and fails rather than silently resolving them, then creates the partial unique index. This is a useful fail-closed migration guard.
- In `ingest_codal_report`, report lookup is by `codal_tracking_id` only when that ID is supplied. Without it, each call creates a new Report; no alternate logical identity/deduplication is applied in the inspected code.
- Existing-version replay detection requires a tracking ID and matches publication datetime; it does not compare a source payload fingerprint/content hash.
- When a new version is ingested, the previous current version is demoted and the newly ingested version is marked current. The code does not compare publication datetime against existing versions before changing current status. A late-arriving older publication can therefore become current.
- `supersedes_version_id` is assigned to the last version by version_number, not based on an explicit source correction/supersession identity check. `is_restated` is a caller-supplied boolean; the inspected adapter accepts it as metadata.
- The inspected paths did not establish a PIT query that first filters by `publication_datetime <= cutoff`, then applies the approved audit/restatement rank and publication-time tie-breaker, while selecting one coherent version per Report. No claim is made that no such query exists elsewhere; full repository call-site discovery remains open.
- `src/ingestion/codal/adapter.py` remains PDF-oriented and passes report metadata into the persistence facade; this audit does not alter the separate Excel-pivot work.

### Impact / required follow-up

1. Reconcile Report's primary-period field with the approved per-Fact FinancialPeriod contract.
2. Define and enforce stable logical Report identity when CODAL tracking ID is absent, and replay identity using source fingerprint/revision evidence.
3. Make current-version semantics independent from ingestion arrival order; preserve late-arriving historical versions without incorrectly replacing the current publication.
4. Audit all PIT/read/query consumers and prove cutoff-first filtering, quality ranking, publication tie-break, unknown-status handling, and coherent per-Report version selection.
5. Inspect existing report/version rows before any migration; retain all historical versions.

## Owner decisions required — consolidated batch

مالک در 2026-11-19 به موارد زیر پاسخ داده است؛ تصمیم‌ها در ادامه به‌عنوان قرارداد مالک ثبت می‌شوند.

1. **Company V1 strictness — DECIDED:** در کنار چهار فیلد هویتی ثابت (`company_id`, `company_name`, `ticker`, `industry_id`)، فقط `codal_symbol` و `fiscal_year_end` از فیلدهای اضافهٔ فعلی برای V1 حفظ شوند. `national_id`, `status`, `is_active`, `created_at` جزو قرارداد هدف V1 نیستند. این تصمیم مجوز حذف فوری داده/ستون نیست؛ پیش از هر migration باید مصرف‌کنندگان و دادهٔ موجود بررسی و برنامهٔ سازگاری/انتقال جداگانه تصویب شود.
2. **Industry catalog lifecycle — DECIDED:** seed نسخه‌دار و idempotent برای هفت کد اولیه تأیید شد؛ Industry فیلد active/status جداگانه نخواهد داشت. کدهای seed پس از استفاده نباید بی‌سروصدا تغییر معنا دهند.
3. **Company ticker uniqueness — DECIDED:** چون `company_id` کلید پایدار شرکت است و قرارداد V1 برای ticker تاریخچه/دامنهٔ بازار تعریف نکرده، طبق تأیید مالک، نمادهای بورسی کاملاً یکتا هستند؛ بنابراین `Company.ticker` باید در کل سامانه قید UNIQUE سراسری داشته باشد. `company_id` همچنان کلید اصلی/پایدار داخلی باقی می‌ماند، اما تکرار ticker برای دو Company مجاز نیست.
4. **Report primary period — DECIDED:** `Report.financial_period_id` در مدل هدف فقط به‌صورت اشاره‌گر اختیاری/توصیفی به دورهٔ اصلی گزارش باقی می‌ماند؛ دورهٔ هر مقدار فقط از FinancialFact/RawFact مربوط به همان مقدار تعیین می‌شود. این فیلد مرجع همهٔ Factهای گزارش نیست.
5. **Missing CODAL tracking ID — DECIDED BY TECHNICAL OWNER:** برای جلوگیری از ادغام اشتباه دو گزارش یا ساخت نسخهٔ تکراری، `codal_tracking_id` یا شناسهٔ یکتای پایدار و مستند منبع شرط پذیرش و replay خودکار است. اگر وجود نداشته باشد، سیستم نباید از عنوان/تاریخ/شرکت یک کلید ترکیبی حدسی بسازد؛ گزارش برای تعیین هویت متوقف و به صف بررسی/رفع نقص metadata هدایت می‌شود. پس از شناسایی شناسهٔ پایدار، replay باید علاوه بر شناسه و publication identity، fingerprint محتوای ورودی را نیز مقایسه کند تا payload متفاوت با replay یکسان اشتباه نشود.
6. **Late-arriving publication — DECIDED:** بله؛ نسخهٔ قدیمی‌تر که دیرتر دریافت شده حفظ می‌شود، اما صرفاً به‌دلیل زمان ingestion نباید current شود. انتخاب جاری/PIT بر اساس publication معتبر و رتبه‌بندی مصوب انجام می‌شود.
7. **Unknown audit/restatement metadata — DECIDED:** بله؛ اگر وضعیت نامعلوم بتواند نتیجهٔ رتبه‌بندی را تغییر دهد، انتخاب خودکار unresolved می‌ماند و حدس مجاز نیست.

## Completion criteria

DB-AUD-003 and DB-AUD-004 remain PARTIAL until repository-wide call-site/read-write inventory, actual DB/schema/data inspection, and PIT selector evidence are complete. No code, ORM, schema, migration, data, or test changes were made; tests were not run.


## Owner decision addendum — 2026-11-19

تصمیم‌های بالا از سوی مالک دریافت و نهایی شد. خلاصهٔ اجرایی:

- Company: فیلدهای ثابت هویتی چهارگانه به‌علاوهٔ فقط codal_symbol و fiscal_year_end در V1؛ سایر فیلدهای اضافهٔ فعلی جزو قرارداد هدف نیستند، اما حذف فیزیکی بدون inventory و migration plan مجاز نیست.
- Industry: seed نسخه‌دار/idempotent برای هفت کد تأیید؛ active/status جداگانه لازم نیست.
- Ticker: طبق تأیید مالک، نمادهای بورسی کاملاً یکتا هستند و ticker باید در سطح کل سامانه UNIQUE باشد؛ company_id کلید اصلی داخلی باقی می‌ماند.
- Report: primary period اختیاری و صرفاً توصیفی است؛ هر Fact دورهٔ مستقل خودش را دارد.
- Report identity: شناسهٔ پایدار منبع لازم است؛ در نبود آن fail-closed، بدون composite key حدسی. Replay باید fingerprint محتوا را نیز مقایسه کند.
- نسخهٔ دیررس: حفظ تاریخی، بدون ارتقای خودکار به current صرفاً بر مبنای زمان ورود.
- audit/restatement نامعلوم: در صورت اثرگذاری بر برنده، انتخاب unresolved.

این تصمیم‌ها قرارداد مستنداتی را می‌بندند، نه ممیزی پیاده‌سازی را. DB-AUD-003/004 تا تکمیل inventory تمام call-siteها، بررسی DB واقعی و اثبات PIT selector همچنان PARTIAL می‌مانند. هیچ کد، ORM، schema، migration یا داده‌ای تغییر نکرد و تستی اجرا نشد.


## Owner clarification — ticker uniqueness

مالک تصریح کرد نمادهای بورسی کاملاً یکتا هستند. این تصمیم، بند قبلی دربارهٔ عدم یکتایی سراسری ticker را صریحاً supersede می‌کند: قرارداد هدف Company باید یکتایی سراسری `ticker` را enforce کند. پیش از افزودن قید به دیتابیس موجود، باید رکوردهای فعلی برای NULL/blank و duplicate بررسی شوند؛ در صورت تعارض، migration باید fail-closed شود و هیچ رکوردی خودکار ادغام یا حذف نشود. این ثبت مستنداتی است و قید ORM/schema/migration هنوز تغییر نکرده است.


## PIT selector and production-consumer follow-up — 2026-11-19

A focused follow-up inspected `src/core/point_in_time.py`, `src/forecast/queries.py`, `src/ingestion/service.py`, and the Stage 6 cutoff/selection test files.

### Confirmed PIT paths

1. `src/core/point_in_time.py::select_report_version` exists. It filters `report_id` and `publication_datetime <= cutoff`, then orders by publication descending and `version_number` descending. It does not read `is_restated`, any audit-status/rank field, or a content/source identity. A tracked call-site to this helper has not yet been established.
2. The production forecast reader in `src/forecast/queries.py::_period_rows` filters normalized facts by company, requested metric codes, and `ReportVersion.publication_datetime <= cutoff`. It returns each candidate fact with its source ReportVersion and publication time.
3. `_latest_per_metric` then chooses the strictly latest publication per metric within each period. It does not select a report-version winner using audit/restatement rank. Equal publication timestamps are not resolved explicitly: the comparison uses only `>`, and the SQL query has no ordering, so equal-time candidates can be decided by row-return order. This is not a deterministic approved tie-break.
4. The Stage 6 tests `test_stage6_p25_selection.py` and `test_stage6_p25_adversarial.py` exercise evaluation-actual selection and restatement cases. They are not proof that the database PIT reader applies the owner-approved ReportVersion rank.
5. `ReportVersion.is_restated` is a non-null Boolean with default false, so the current ORM cannot distinguish an explicitly confirmed non-restated version from unknown restatement metadata. The owner has decided unknown rank-affecting metadata must remain unresolved; this needs a representable state and fail-closed selection before the contract can be considered implemented.

### Confirmed write-path gaps

The current `ingest_codal_report` still:
- accepts `codal_tracking_id=None` and creates a new Report when no tracking ID is supplied, contrary to the owner-approved stable-source-ID requirement for automated ingestion;
- treats a matching tracking ID + publication datetime as replay without comparing content fingerprint;
- demotes the existing current version and marks the newly ingested version current without comparing publication chronology, so a late-arriving older publication can replace the current flag;
- assigns the supplied single `period_id` to every RawFinancialFact in the call.

### Entity implementation gap

The latest owner decision requires global uniqueness for `Company.ticker`. The current `src/models/entity.py` still declares `ticker = Column(String(50), nullable=False)` without `unique=True` or a table-level unique constraint. No migration enforcing it is present in the inspected migration runner. This is a confirmed contract-to-ORM gap, not an instruction to add the constraint before checking existing duplicate/blank data.

### Status

DB-AUD-004 remains PARTIAL. A cutoff filter is confirmed in the forecast reader, but rank-aware, deterministic, unknown-safe version selection is not implemented by the inspected path. DB-AUD-003 remains PARTIAL; the ticker uniqueness requirement is now unambiguous, but the model/migration and full Company/Industry reader-writer/data inventory remain open. No code, ORM, schema, migration, database, or test was changed or run.


## Entity catalog and market-identity follow-up — 2026-11-19

Additional focused inspection covered `src/scripts/seed_data.py`, CODAL ingestion facades, and MarketDaily persistence.

- `LOCKED_V1_INDUSTRIES` contains the seven approved codes: BANK, INVESTMENT, PETROCHEMICAL, METALS, CEMENT, FOOD, PHARMACEUTICAL.
- `seed_initial_data()` is insert-if-missing by `industry_code`, so reruns do not create duplicate code rows. It is not yet a versioned seed: no seed version/history is stored, and an existing code with a changed `industry_name` is silently left as-is rather than checked against an immutable approved definition. The function catches exceptions, rolls back, and prints an error without re-raising, so automation may not receive a failing process status.
- The inspected migration runner has no dedicated industry catalog seed migration. Thus the seven codes exist in a script, but migration-controlled/versioned catalog state is not established.
- MarketDaily ingestion resolves each incoming CSV ticker with `Company.ticker` and `.one_or_none()`; unknown ticker produces a row error. This makes the owner's global ticker uniqueness decision operationally important: without a DB UNIQUE constraint, duplicate Company tickers can make resolution fail with a multiple-row exception rather than a controlled identity error.
- The inspected CODAL facades accept `company_id` and a single `period_id`; the lower-level persistence service validates that the FinancialPeriod belongs to the supplied company. The inspected paths do not establish a shared admission service that verifies Company existence, approved Industry membership, and ticker uniqueness before every ingestion type.

### Remaining DB-AUD-003 gates

The seven-code list and insert-if-missing behavior are evidenced. Versioned/immutable seed semantics, fail-visible seed execution, Company ticker constraint plus legacy-data preflight, and complete API/DTO/reader/writer/data inventory remain open. No code, ORM, schema, migration, database, or tests changed or ran.

## Current canonical-versus-legacy PIT revalidation — 2026-12-13

The 2026-11-19 findings above remain accurate for the legacy Report/ReportVersion and NormalizedFinancialFact path. A separate canonical Excel path has since been implemented and must not be conflated with the legacy path.

### Canonical path now present

- CanonicalReportVersion stores publication_datetime, is_audited, is_restated, append-only version number, supersedes link, source_identity, revision_identity, source artifact SHA-256 and extraction/template provenance.
- src/ingestion/canonical_writer.py::ingest_excel_source requires explicit source/revision and report metadata, runs approval/admission, then calls the transactional canonical writer.
- src/forecast/canonical_queries.py::load_canonical_financial_facts filters by publication cutoff before ranking. Its tuple (is_audited, is_restated, publication_datetime) implements the four approved quality levels and newest-publication tie-break; an equal business rank/time tie raises CANONICAL_VERSION_AMBIGUOUS.
- src/tests/test_canonical_writer.py contains owner-run synthetic coverage for audited/restated quality ordering, PIT publication selection, append-only correction, and unresolved ties. Owner evidence is limited to temporary SQLite fixtures and the recorded test revision.

### Remaining PIT gaps and questions

- Legacy src/core/point_in_time.py::select_report_version still orders only by publication_datetime and version_number; it does not apply audit/restatement quality rank.
- Legacy src/forecast/queries.py::_latest_per_metric still selects latest publication per metric, does not apply audit/restatement rank, and leaves equal-publication ties dependent on unordered row-return order.
- Legacy src/ingestion/service.py::ingest_codal_report still accepts a missing tracking ID, has no content-fingerprint replay comparison, and makes the latest-ingested version current even when its publication time is older. It also assigns one period to every raw fact in the report.
- The canonical version model stores audit/restatement as non-null booleans. The writer's metadata contract therefore requires explicit booleans; the model does not persist an UNKNOWN state. Admission must remain fail-closed when source status is unknown; the review did not find a persisted unresolved-status representation.
- The canonical query's fact grouping key is (report_type, scenario, metric, Jalali period, dimensions) rather than an explicit canonical_report_id. Because DB-DES-003 requires coherent version selection per Report, behavior when two distinct reports of the same type contain the same fact identity should be verified before treating this selector as fully conformant.
- src/forecast/queries.py::load_share_history currently uses coalesce(CorporateAction.announcement_date, cutoff_date) <= cutoff_date; a NULL announcement date is therefore treated as visible at the cutoff. This is inconsistent with the owner-approved fail-closed treatment of unknown rank-affecting/availability metadata and requires separate correction/evidence.
- The legacy Report model still has mandatory financial_period_id, despite the owner decision that primary period is optional descriptive metadata. The canonical Report path avoids imposing one period on all facts, but no migration/retirement of the legacy field is authorized here.

**Status:** DB-AUD-004 remains PARTIAL. The canonical path closes part of the new Excel version/PIT workflow, but legacy consumer parity, coherent per-Report grouping, unknown metadata handling and owner-run operational evidence remain open. DB-AUD-003 remains PARTIAL for the separate entity/catalog gaps. Static source review only; no code, ORM, schema, migration, database or test was changed or run.

## Current-source correction addendum — Company indexes and Industry seed (2026-12-17)

This addendum supersedes only the affected historical implementation observations above; the original audit snapshot and its date are retained.

### Company symbol uniqueness

Migration 9 already creates the globally unique `uq_company_ticker` index and partial unique `uq_company_codal_symbol` index (`codal_symbol IS NOT NULL`) after duplicate preflight. The earlier statement that the ticker UNIQUE constraint was absent was too broad when describing current physical migration enforcement. The actual metadata parity gap was that `src/models/entity.py` did not declare these migration-managed indexes. The ORM now declares both exact indexes, and `src/tests/test_stage1_database_architecture.py` contains an assertion for uniqueness and the CODAL partial predicate. Owner verification is pending.

### Industry seed behavior

`src/scripts/seed_data.py` now declares code-level `INDUSTRY_CATALOG_SEED_VERSION = 1`. Existing approved code/name pairs are preflighted before any inserts; name drift raises `INDUSTRY_CATALOG_SEED_DRIFT`, missing approved codes are inserted idempotently, and failures are rolled back and re-raised rather than swallowed after printing. `src/tests/test_industry_seed.py` adds disposable SQLite coverage for repeat-run idempotency and fail-closed drift.

**Residual:** the seed version is currently a code-level identifier only. Persistent seed-version history and registration through both clean and historical-v9 migration lineages remain unimplemented. This does not satisfy the full owner-approved versioned-seed lifecycle. Legacy Company fields, Industry parent hierarchy, repository-wide callers and owner-supplied catalog/data state remain open.

No pytest, migration, operational database access or data mutation was performed for this addendum.


## Superseding persistent seed-history implementation addendum — 2026-12-17

The earlier addendum above correctly described the first code-level seed guard but its residual statement that persistent seed-version history was unimplemented is now superseded.

Current source adds `IndustryCatalogSeedHistory` and forward-only migrations at clean v21 / historical-v9 v22. The table stores the seed version, catalog name, SHA-256 definition fingerprint and applied timestamp. Migration DDL validates the table's required columns, primary key and version/hash CHECK constraints, and validates all three SQLite trigger definitions. The triggers reject UPDATE, DELETE and non-monotonic INSERT; seed preflight independently requires a contiguous history beginning at version 1.

The seed rejects database history ahead of code, gaps, current-version hash/catalog mismatch, existing approved-code name drift and any Industry code outside the approved seven-code V1 set. Missing approved rows are inserted idempotently; no existing Industry row is deleted, renamed or merged. The history row and catalog/Metric seed writes commit atomically. Exceptions roll back and propagate.

Expanded disposable SQLite tests cover persisted version/hash, idempotency, immutable history, monotonic inserts, version-ahead, gap, hash drift, approved-name drift and unapproved-code rejection. Updated clean/historical-v9 lineage tests cover v21/v22. Owner test verification is pending after Sync; no pytest or migration was run by the assistant. Task 003 remains PARTIAL because catalog-state evidence, caller/API/DTO inventory and legacy field/hierarchy disposition remain open.

