# DB-EXIT-001 — Final Database Configuration Exit Assessment

> **Current-source limitation — 2026-12-21:** The latest full exit reassessment in this file is dated 2026-12-13. Its migration endpoints (clean v1–v19 / historical-v9 v10–v20), restore-through-v13 statement, and historical-v9 prefix-evidence limitation are superseded by the 2026-12-21 source/evidence reconciliation in `DB_DES_050_CURRENT_RUNNER_PHASE0_RECONCILIATION_2026-12-21.md` and `DB_DES_052_EXISTING_HISTORICAL_V9_DATABASE_CONTINUITY_AND_FORWARD_UPGRADE_HOLD_2026-12-21.md`. Current source endpoints are clean v1–v27 and historical-v9 v1–v28. The historical-v9 v1–v8 source prefix is now verified, but forward upgrade remains on HOLD for separate Preflight, schema-snapshot, data-invariant, runtime-capability and authorization gates. The ten exit criteria and Task 020 remain formally PARTIAL; this file has not yet received a complete 2026-12-21 reassessment. Consult the Master Packet for current Task status and the two dated reports for current lineage/hold evidence.

**Original assessment date:** 2026-11-21  
**Current reassessment:** 2026-12-13  
**Status:** PARTIAL — implementation advanced; owner validation, production approvals, and historical database reconciliation remain.
**Scope:** The ten global exit criteria in Section 6 of `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, updated after DB-IMPL-001 code changes.

## Current executive result — 2026-12-13

The database configuration is **not ready for final exit**. Current source now defines clean migrations v1–v19 and historical-v9 continuation v10–v20; the owner-recorded restore reaches v13 only. The canonical Excel writer and cutoff-first canonical PIT path are implemented, Market/FX Migration10/11 now provide EXCHANGE_CENTER and Jalali unique indexes, and Task 019 G1/G6 have code/test evidence. However, legacy CODAL still writes RawFinancialFact, BANK Stage5 G2 semantic mapping remains open, the shared BANK Template and Metric/Dimension candidates are not approved, Market/FX Feed provenance and Share/CorporateAction intake remain incomplete, and installed-schema/owner verification is pending.

All ten global exit criteria remain PARTIAL. Migration 18 clean / 19 historical drops forecast tables without a populated-row preflight; Migration 17/18 rebuilds company_table_template and requires target-specific preservation evidence. No source-defined lineage is treated as proof of installed database version. The complete current reassessment table is in the 2026-12-13 section at the end of this report.

No tests or migrations were run by the agent. No operational, staging, backup or recovery database was opened or modified.

## Historical executive result — 2026-11-21

An additive Jalali-native canonical schema, migration 9, transactional Excel writer, and canonical PIT read API were implemented in source at the time. The historical findings and table below are retained for audit trail; current source facts are superseded by the 2026-12-13 reassessment.

## Owner clarifications recorded after this assessment — 2026-11-21

The owner has confirmed that the current financial-report standardization and ingestion scope is **BANK only**. Other industries must not be pre-modeled with hypothetical report patterns, metrics, or extraction schemas; the shared core remains extensible and each new industry's standard is added after reviewing its real reports.

The BANK periodic financial reports reviewed to date follow the cumulative pattern: 3-, 6-, 9-, and 12-month values are YTD from the company's actual fiscal-year start. Standalone-quarter values needed by the frontend are runtime calculations from compatible cumulative periods, not presumed independent source inputs and not persisted. This clarification supersedes any generic wording in this assessment that suggests standalone source values should be anticipated for current BANK reports.

The approved Jalali calendar contract remains authoritative: FinancialPeriod identity and endpoints are Jalali. The current Gregorian SQL Date implementation is a code/schema gap to fix, not a reason to weaken or reinterpret the contract. The technical implementation decisions are delegated to ChatGPT; the assessment's previous request for further owner authorization of technical design is superseded. Any migration must still be non-destructive and must not be applied to a real database without a separately controlled deployment step.

## Historical ten-exit-criteria snapshot — 2026-11-21

| # | Exit criterion | Status | Evidence and reason |
|---|---|---|---|
| 1 | Architecture matches owner decisions and all in-scope sections are audited | **PARTIAL** | The logical contracts and owner decisions are extensively recorded in the Architecture and Master Packet. However, several logical contracts are not implemented physically; DB-AUD inventory and reconciliation work remains open. |
| 2 | ORM models and actual migrated schema match the target contract | **PARTIAL** | New canonical ORM tables and migration 9 define Jalali periods, integer facts, dimensions, approvals, and provenance; legacy tables remain unchanged. Migration 9 has not been run against an installed DB, and historical v9 lineage remains unresolved. |
| 3 | Jalali periods, YTD/standalone, runtime-only TTM, and multi-column period assignment work without inference | **PARTIAL** | Writer validates actual Jalali components and BANK YTD alignment against an explicit company start month. Runtime quarter derivation remains outside persistence. Legacy consumers still use the Gregorian period model; production report coverage and owner test evidence are pending. |
| 4 | ReportVersion correction/PIT behavior is correct and does not leak future data | **PARTIAL** | A canonical PIT reader selects by publication time and preserves appended report versions. Its new tests are unrun, and Stage 5/6 still read legacy normalized facts. |
| 5 | Only selected canonical inputs and minimum provenance are stored; no raw-row archive or calculated financial persistence remains in production | **PARTIAL** | The new writer stores only accepted canonical facts and minimal provenance. Existing legacy raw/derived tables and the old ingestion service are retained for compatibility; their transition is not part of this migration. |
| 6 | Entity/Industry admission, metric mapping, OTHER_*, NULL and ZERO_FALLBACK follow the contract | **PARTIAL** | The pure admission boundary checks explicit identities, approval references, batch consistency, NULL/zero/fallback distinctions, and OTHER_* approval requirements. However, the supplied approval references are not authenticated against an authoritative production catalog/resolver; production industry/company and metric mappings are not fully approved. |
| 7 | Market/FX/share foundations use valid dates/units and approved policies | **PARTIAL** | Task 034 adapter owner acceptance and Task 035 atomic-ingestion owner acceptance are recorded. Task 035 remains limited: `EXCHANGE_CENTER` is rejected by the current FX schema constraint, Jalali-key uniqueness is not guaranteed under concurrent sessions, and ShareCountHistory/CorporateAction publication/PIT foundations remain incomplete. |
| 8 | Migrations are safe, repeatable, and non-destructive for supported existing schemas | **PARTIAL** | Migration 9 is additive, preserves legacy fact/period data, is idempotent on the supported v8 layout, and refuses a conflicting historical v9 ledger name. Temporary-database tests are written but unrun; every real database still needs read-only lineage/schema inventory before deployment. |
| 9 | Ingestion is atomic/auditable and Excel financial reports use the canonical boundary | **PARTIAL** | `ingest_excel_source()` writes only an executable admitted plan; STARTED is durable before workbook reading, accepted data and COMPLETED audit commit together, and failures roll back. Production approval catalogs/templates are absent and owner integration tests have not run. |
| 10 | Focused and integrated tests are owner-run and PASS; limitations are explicit | **PARTIAL** | Previous owner-run suites remain accepted (Task 017: 23 passed; Task 018: 167 passed; Task 019: 115 passed). DB-IMPL-001 adds migration/writer/PIT tests but intentionally leaves execution to the owner. |

## Consolidated blockers and next executable work

The remaining work should be treated as two coherent implementation tracks, not as repeated audit-only tasks:

1. **Owner validation and database reconciliation.** Run the exact temporary-database test command in the new implementation report. Separately recover and reconcile the historical `codal_excel_source_metadata` migration-9 source and inventory each installed database read-only. Do not apply this migration to any existing database until its ledger/schema lineage is confirmed.

2. **Production Excel approval track.** Complete owner review of the Parsian template bounds/partitions and independent-period drift evidence; establish the authoritative approval catalog/resolver and the locale-specific Persian/Arabic digit and separator parsing contract; then run one representative real-workbook end-to-end acceptance through the canonical writer. Synthetic templates and caller-supplied approval references are not production approvals.

Market/FX follow-up (EXCHANGE_CENTER schema support and Jalali concurrent uniqueness) must be included in the same physical-schema authorization/reconciliation rather than patched around in application code.

## Task status and dashboard reconciliation

- Task 019 / DB-TEST-003 is **PARTIAL**, not OPEN: the owner accepted its focused integration suite (**115 passed in 2.75s**), while production approvals and the physical writer remain open.
- Task 020 / DB-EXIT-001 is **PARTIAL**: this assessment is complete, but the exit criteria themselves are not satisfied.
- DB-IMPL-001 is **PARTIAL**: source implementation and temporary-database tests are added; owner execution, production approvals, and historical v9 reconciliation remain.
- The cross-cutting PDF-retirement work is recorded in Sections 8.46 and 9.41 for traceability but is one activity, not two separate tasks in the dashboard denominator.
- Reconciled 36-task dashboard: **8 DONE / 25 PARTIAL / 3 OPEN = 57%** (DONE=100, PARTIAL=50, OPEN=0).
- DB-TEST / DB-EXIT group: **0 DONE / 4 PARTIAL / 0 OPEN = 50%**.

## Guardrails retained

- ORM/schema code and a source migration 9 were added; no migration was applied to a real database and no existing data was changed.
- No production ingestion or PDF path was reintroduced.
- `WORKFLOW_RULES.md` was not modified.
- No tests were run as part of this assessment.

**Conclusion:** Database Configuration is not complete. The critical next step is one authorized canonical physical-schema + migration + writer implementation, coordinated with production Excel approval. Additional report-only audits do not resolve these blockers.


## Consolidation reassessment ? 2026-11-21

The implementation now includes Migration 10 for FX `EXCHANGE_CENTER`, Jalali physical uniqueness, complete Jalali identities and canonical approval/source-token columns; a shared exact-scope approval resolver; a strict Decimal parser integrated with Excel/CSV canonical input; and runtime-only standalone-quarter derivation for compatible BANK periodic YTD facts. Market CSV resolution now checks the approved `codal_symbol` identity and rejects conflicts. Details and tests are in `DB_CONSOLIDATION_002_IMPLEMENTATION.md`.

The owner-accepted DB-IMPL-001 evidence is 94 successful focused tests (93 in the full run, plus the corrected isolated case, 1 passed in 1.11s). This does not cover the newly added consolidation tests, which were not run. Exit remains PARTIAL: production approvals and verified workbook evidence are absent, historical Migration 9 lineage remains unrecovered, and Stage 5/6 are not integrated with Jalali canonical reads. `excel/parsian_periodic.xlsx` is absent from this checkout. Dashboard remains 36 tasks, 8 DONE / 25 PARTIAL / 3 OPEN = 57%; DB-TEST/DB-EXIT remains 0 DONE / 4 PARTIAL / 0 OPEN = 50%. No real database was opened or migrated.

## Current-source exit reassessment — 2026-12-13

This dated update supersedes stale implementation descriptions in the 2026-11-21 assessment where later source and owner evidence exists. It does not change the ten global exit criteria or imply that any installed database is current.

| # | Current disposition | Updated evidence / remaining gate |
|---|---|---|
| 1 | PARTIAL | Architecture and cross-wave contracts are current through v19/v20 lineage and W1–W7 crosswalks. W0 still has the 38-slot vs 36-identity owner blocker; BANK semantic and template approvals remain open. |
| 2 | PARTIAL | Canonical schema and clean v1–v19 / historical-v9 v10–v20 source lineages exist. Owner restore evidence reaches v13 only; full installed-schema inventory is missing. Migration 18 clean / 19 historical drops forecast tables without populated-row preflight; Migration 17/18 rebuilds company_table_template. |
| 3 | PARTIAL | Canonical per-Fact Jalali periods, explicit period assignment and writer validation exist. Legacy FinancialPeriod remains Gregorian; CanonicalFinancialPeriod direct-SQL CHECKs do not enforce month-specific Jalali day/leap validity. Production fiscal calendars and full consumer parity remain open. |
| 4 | PARTIAL | Canonical PIT cutoff/ranking/tie rejection and owner-run regressions exist. Legacy ReportVersion/Forecast readers still do not uniformly apply the approved audit/restatement rank; real source availability/unknown metadata and full production reader parity remain open. |
| 5 | PARTIAL | Canonical Excel writer stores accepted canonical facts and minimum provenance transactionally. Legacy CODAL still writes RawFinancialFact; no approved legacy retirement or installed-data disposition exists. |
| 6 | PARTIAL | Company/Industry admission and conversion-policy controls exist. BANK Stage5 G2 semantic inputs/approvals remain open; monthly 18/7 and periodic 459-cell Metric/Dimension candidates are not approved; template candidate remains unapproved. |
| 7 | PARTIAL | Migration 10/11 and current models support EXCHANGE_CENTER and unique partial Jalali keys; current Market/FX adapters match V1 allowlists. Generic FX service accepts extra non-V1 types; Market/FX source provenance/revision, FREE_MARKET sample and ShareCountHistory/CorporateAction remain incomplete. |
| 8 | PARTIAL | Current source paths are clean v1–v19 and historical-v9 v10–v20. Owner-run restore through v13 does not prove later versions on installed targets. Migration 18/19 destructive drop and Migration 17/18 rebuild require target row counts, preservation evidence and explicit owner disposition. |
| 9 | PARTIAL | Market/FX and canonical Excel paths use durable STARTED and whole-unit transactions. Legacy CODAL still has durable-STARTED/replay/chronology gaps; canonical Excel is not proof of CODAL-specific production caller wiring. |
| 10 | PARTIAL | Owner-run results include Task 019 G1/G2 regression (420 passed), G6 weighted-share suite (366 passed), W2/W3/W4/W5/W7 focused suites and Task 016/033 evidence. These are bounded module/fixture results; production workbook, installed DB, semantic approval and cross-environment acceptance remain open. No tests were run by the agent. |

### Current Task 019 note

Task 019 / DB-TEST-003 remains PARTIAL. G1 unit-conversion policy is implemented and owner-tested at code level (419/420-pass reports); clean Migration 16 / historical-v9 Migration 17 have not been applied to installed databases. G6 weighted-share target range is implemented and owner-tested. G2 BANK Stage5 semantic input mapping remains open; a fail-closed guard prevents incomplete BANK Forecast output. The tracked eight-gap code/test subscore is 7/8 (87.5%) only; it is not Task 019 overall completion or project progress.

### Current exit decision

All ten global exit criteria remain PARTIAL. The assessment document itself is complete, but Database Configuration is not ready for final exit. W8 cannot close until owner evidence/decisions for W0 inventory, installed database lineages, migration preservation, BANK Metric/Dimension and Template approval, Feed provenance, CODAL caller integration and final owner-run acceptance are reconciled. No migration, test, SQLite/PRAGMA or operational database operation was performed for this update.
## Current-source exit reassessment — 2026-12-13 (W8 Discovery)

This reassessment supersedes stale source descriptions in the earlier assessment where later migrations, canonical Stage 5/6 adapters, owner test results or W7 findings have advanced. It does not change any formal Task status and does not claim that the installed database matches repository source.

| # | Exit criterion | Current disposition | Current evidence and unresolved gate |
|---:|---|---|---|
| 1 | Architecture matches owner decisions and all in-scope sections are audited | **PARTIAL** | Architecture and task reports now include current Excel canonical persistence, Stage 5/6 opt-in read boundaries, and clean v1–v19 / historical-v9 v10–v20 source lineages. Full caller, environment, data and cross-task audit remains incomplete. |
| 2 | ORM models and actual migrated schema match the target contract | **PARTIAL** | Current ORM and migrations define canonical Jalali/integer facts, provenance, approvals, Market/FX uniqueness and later template/integrity guards. Installed targets remain unverified; historical Migration 9 conflict remains unresolved; owner restoration evidence reaches v13 only. |
| 3 | Jalali periods, YTD/standalone, runtime-only TTM and multi-column period assignment work without inference | **PARTIAL** | Canonical writer and Stage 5/6 adapters validate Jalali identities, explicit fiscal month and supported periodic YTD spans; standalone quarter differences are runtime-only. Production workbook/mapping acceptance and full consumer coverage remain open. |
| 4 | ReportVersion correction/PIT behavior is correct and does not leak future data | **PARTIAL** | Canonical query applies publication cutoff before version ranking, uses audited/restated/publication priority and fails closed on unresolved ties. Owner-run writer/adapter regressions exist, but complete production caller and installed-target end-to-end acceptance is not established; legacy readers remain separate. |
| 5 | Only selected canonical inputs and minimum provenance are stored; no raw-row archive or calculated financial persistence remains in production | **PARTIAL** | New canonical writer stores selected canonical facts and minimal provenance; canonical calculations remain runtime-only. Legacy CODAL raw-row path and legacy raw/normalized/derived models remain in source and have not been safely retired or reconciled. No removal is authorized. |
| 6 | Entity/Industry admission, metric mapping, OTHER_*, NULL and ZERO_FALLBACK follow the contract | **PARTIAL** | Admission and writer require explicit bindings/approvals and preserve NULL/zero/fallback distinctions; canonical Stage 5/6 rejects ZERO_FALLBACK. Production BANK Metric/Dimension identities and Stage 5/6 semantic bindings are still not approved; W5 reports zero persisted canonical Metric IDs. |
| 7 | Market/FX/share foundations use valid dates/units and approved policies | **PARTIAL** | Current Migration 10/11 and source adapters support EXCHANGE_CENTER and Jalali-key uniqueness, superseding the older assessment's claim that EXCHANGE_CENTER is rejected by schema. Task 035 still has generic FX service scope leakage, post-migration owner regression/concurrency and installed-schema evidence pending; Share/CorporateAction intake and PIT semantics remain open. |
| 8 | Migrations are safe, repeatable and non-destructive for supported existing schemas | **PARTIAL** | Source has two distinct lineages: clean v1–v19 and historical-v9 v10–v20. Owner restoration evidence reaches historical-v9 v13 only. Migration 17/18 rebuilds `company_table_template`; Migration 18/19 drops `forecast_input_refs` and `forecast_versions` without a populated-row preflight. Target inventory, row disposition, owner approval and rehearsal are mandatory before any future rollout. |
| 9 | Ingestion is atomic/auditable and Excel reports use the canonical boundary | **PARTIAL** | `ingest_excel_source()` provides durable STARTED, whole-report canonical transaction, COMPLETED audit and rollback/FAILED handling. Stage 5/6 canonical readers are opt-in and fail closed; no in-repository production caller/binding package or approved real workbook/template is established. |
| 10 | Focused/integrated tests are owner-run and PASS; limitations are explicit | **PARTIAL** | Owner-reported evidence includes 370 passed for the six-suite canonical Stage 5/6/query/writer run and 345 passed in 9.50s for writer + Stage 5 adapter + Stage 5 Forecast suites; W6 also records its earlier adapter and structural matcher/catalog suites. These fixture suites do not establish production semantic approval, current installed schema, or the full production workflow. Agent did not run tests. |

### Current exit disposition

All ten global exit criteria remain PARTIAL. The previous Task 035 criterion-7 wording is superseded by Migration 10/11 source support; this is not a formal Task closure because post-migration owner acceptance and complete environment evidence remain outstanding. The former statements that Stage 5/6 have no canonical read bridge are also superseded: opt-in adapters exist, but they have no approved production binding package or in-repository application caller. Task 020 remains PARTIAL; the assessment artifact is updated, not the exit state.

**Safety boundary:** This is static source and owner-record review only. No pytest, migration, SQLite/PRAGMA, operational/staging/recovery database, workbook or user data was accessed or changed.