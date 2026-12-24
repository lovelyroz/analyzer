# Database Work Log

**Role:** Rolling execution log for Database work performed by the assistant.  
**Authority:** Informational only. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` is the sole authority for Task status, acceptance, dependencies and project progress.  
**Current cycle:** Cycle 02 — opened 2026-12-12.  
**Previous cycle:** Cycle 01 archived verbatim at `database/reports/بخش Cycle 01 در همین Work Log` and reconciled into Master Packet §9.219.

## Operating rules

- Record each meaningful Database operation in the same work cycle in which it occurs.
- Each entry identifies the date, Task ID(s), outcome, actual result, evidence source, unresolved issues and whether baseline promotion is proposed.
- Prefer outcome/batch records over one entry per file or tiny implementation operation.
- Distinguish assistant actions from owner-reported test results. Never imply that the assistant ran owner-side tests.
- Do not change official Task status or progress here; reconcile accepted changes into the Master Packet.
- Do not duplicate long technical history; link to implementation notes and record the decision/result.
- A work-log entry is not acceptance evidence by itself.
- Do not inspect or alter operational databases, backups, snapshots, WAL/SHM files, or perform unauthorized Recovery/Phase B work.
- At reconciliation, archive the completed cycle and reset this file only after the Master Packet has been updated and verified. Never discard unreconciled entries.

## Current cycle



## DB-WL-001 — Task 038 Amendment 2 cross-field enforcement batch (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2 primary, criterion 7/8 regression support.
- **Outcome:** Closed three concrete structural enforcement gaps in the current Amendment 2 implementation: history classification consistency (§14.8); Report limitation/result and integrity/data-invariant cross-field rules (§14.7, base §§4.7–4.9).
- **Implementation:** `src/preflight/recovery_artifact_schemas_v1.py` updated. History duplicate/malformed rows now force a partial/unknown classification; Report limitations have a closed-world typed schema and unique IDs; NOT_CHECKED requires limitation presence; NOT_RUN/UNSUPPORTED invariants and unavailable integrity evidence cannot yield EXACT_MATCH; integrity PASS requires exact `["ok"]`; integrity FAIL or DIFFERENT baseline cannot yield a matching result.
- **Regression files:** `src/tests/test_recovery_artifact_schemas_v1.py` extended with targeted positive/negative cases.
- **Current verified remote blobs:** schema `cab716c6c9b7414e75ab938195780fc363cc80ff`; tests `9f768aed16ebaf18ca1bc1677aa517b77cd104a1`.
- **Contract source:** `database/reports/DB_DES_039_RECOVERY_ARTIFACT_V1_SCHEMA_SUPPLEMENT.md` §§4.7–4.9 and Amendment 2 §§14.7–14.8.
- **Verification:** No tests run by assistant; owner-run focused suite pending. No criterion status or Master Packet dashboard change proposed yet.
- **Remaining issue in this slice:** the contract requires a corresponding limitation for each NOT_CHECKED object result, but does not expose a direct limitation-reference field; current code enforces presence only. Keep criterion 2 PARTIAL until the association rule is resolved and broader clause-to-code reconciliation is complete.
- **Baseline promotion:** Not proposed pending owner test result and review of remaining Amendment 2 clauses.


## DB-WL-002 — Preserve unknown SQLite index-origin evidence (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2.
- **Contract basis:** DB-DES-039 Amendment 2 §14.7; raw canonical definition evidence must not be coerced into an assumed supported form.
- **Change:** index `origin` is now validated as a string and preserved verbatim; known `u`/`pk` origins still require `unique=true`. Unknown values are not normalized to known values.
- **Regression:** `test_index_unknown_origin_is_preserved_without_coercion`.
- **Verified blobs:** schema `e95a3d492291b682886895a5e279e9c36011d57b`; tests `a1312d1ac6346e5d47bbafe4d736f5e5d599a95a`.
- **Verification:** no tests run by assistant; owner test result pending.
- **Authority:** no Task 038 criterion status or Master Packet dashboard change.


## DB-WL-003 — Amendment 2 Report result consistency gating (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2, with criterion 7 cross-artifact result consistency support.
- **Outcome:** Prevent internally contradictory Report claims: EXACT_MATCH now requires all object results MATCH, all data-invariant and integrity checks PASS, and an EXACT baseline. EXPLAINED_VARIANCE has a similarly bounded permitted result set. foreign_key_check PASS/FAIL status must agree with preserved rows.
- **Regression coverage:** five focused tests for object mismatch, failed data invariant, and foreign-key PASS/FAIL row consistency.
- **Verified blobs:** schema `eab386475b6c8d9e5731092279eeaffb3e25e2bd`; tests `7c4a0962b6ebd4d273dca7c512006b83db2d7bf1`.
- **Verification:** owner-run focused suite pending; no assistant test execution.
- **Task status:** unchanged pending owner verification and full Amendment 2 clause reconciliation.


## DB-WL-004 — Exact NOT_CHECKED limitation linkage (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2 and criterion 7.
- **Change:** each NOT_CHECKED object result must provide a diagnostic_code and match a distinct Report limitation with the same diagnostic_code; a generic unrelated limitation no longer satisfies the contract.
- **Regression:** matching, missing and mismatched diagnostic association cases.
- **Verified blobs:** schema `261e7485a38434d1a057669f82e462ebd8d44623`; tests `04a404e97c701951b350aabf070bd7e86160f0b6`.
- **Verification:** owner-run focused suite pending; no assistant test execution.


## DB-WL-005 — Table primary-key and FK deferral consistency (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2.
- **Change:** cross-validate primary_key_ordinal against the ordered PRIMARY_KEY key_terms projection; require unique contiguous one-based ordinals, at most one PRIMARY_KEY constraint, and reject initially_deferred without deferrable.
- **Regression coverage:** noncontiguous PK ordinal, mismatched PK term projection, and invalid FK deferral combination.
- **Verified blobs:** schema `ceb41ec292a501f8e81cca5d2d812b0879d93b3a`; tests `4a6944545feb63e86992688100cb9efb4ec39448`.
- **Verification:** owner-run focused suite pending; no assistant tests.


## DB-WL-006 — Align shared table fixture with PK metadata (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2 regression maintenance.
- **Change:** shared synthetic table fixture now includes the PRIMARY_KEY constraint corresponding to its existing primary_key_ordinal metadata; avoids internally inconsistent fixture inputs after the new cross-field check.
- **Current test blob at the subsequent PK-order correction:** `4a6944545feb63e86992688100cb9efb4ec39448`.
- **Verification:** no tests run by assistant; owner verification pending.


## DB-WL-007 — Amendment 2 clause-to-code matrix (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2 primary, criteria 6/7/8 boundary mapping.
- **Artifact:** `database/reports/DB_IMPL_002_AMENDMENT_2_CLAUSE_TO_CODE_MATRIX_V1.md`.
- **Outcome:** Mapped DB-DES-039 Amendment 2 §§14.1–14.10 to implementation locations, exact regression names, and explicit registry/runtime boundaries. The matrix distinguishes structural shape support from G1–G7/G10 semantic/operational dependencies.
- **Verified matrix blob:** `fdff13df409461a589b058e159fbbd915be4ff65`.
- **Latest code/test blobs at matrix creation:** schema `ceb41ec292a501f8e81cca5d2d812b0879d93b3a`; schema tests `6eb1faf24f377de395fbe61c628d3e7d7e8d6f0d`.
- **Verification:** matrix is a source-to-code traceability artifact, not owner test evidence. No tests run by assistant. Criteria 2/6/7 remain as previously reconciled pending test and boundary evidence.


## DB-WL-008 — Index rowid and Report variance-result consistency (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2 and criterion 7.
- **Change:** require null index-term name for SQLite rowid marker cid=-1; require object EXPLAINED_VARIANCE to carry variance IDs and Report EXPLAINED_VARIANCE to have at least one such object result with passing checks/exact baseline.
- **Regression:** `test_index_rowid_marker_requires_null_name`; `test_report_explained_variance_requires_matching_variance_evidence`.
- **Verified code/test blobs:** `37a1ca5e6531f35a9b93173bbd3a1be82a2e6f57`; `68e79d33b9a8926065577a2aef9ee67f05b7fc93`.
- **Verification:** owner test run pending; no assistant tests.


## DB-WL-009 — Integrity-check FAIL row consistency (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2/7.
- **Change:** integrity_check FAIL now requires a nonempty preserved result other than the success singleton ["ok"]; PASS already required exact ["ok"].
- **Regression:** `test_report_integrity_check_fail_requires_non_ok_result_rows`.
- **Verified blobs:** schema `9d2b331e4ad8a4826950c10767eecf174a7008c6`; tests `db12c3e7c06e80efbb0c1559f677b7a3e32ca0ab`.
- **Verification:** owner test run pending.


## DB-WL-010 — Canonical table fixture consistency follow-up (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criterion 2.
- **Change:** UNIQUE, FOREIGN_KEY and initially-deferred table fixtures now use matching PK ordinal metadata and raw DDL strings, isolating the intended assertion instead of relying on unrelated schema contradictions.
- **Latest verified schema/test blobs:** `9d2b331e4ad8a4826950c10767eecf174a7008c6`; `1ec5c33aa11d8486eafc11e43ec1f825d440dde8`.
- **Verification:** no tests run by assistant; owner test run pending.


## DB-WL-011 — Latest Amendment 2 matrix/hash reconciliation (2026-12-12)

- **Task:** 038 / DB-IMPL-002.
- **Outcome:** Matrix now points to the latest schema and test blobs after the rowid, variance-result, integrity FAIL and table fixture corrections.
- **Verified blobs:** schema `9d2b331e4ad8a4826950c10767eecf174a7008c6`; tests `1ec5c33aa11d8486eafc11e43ec1f825d440dde8`; matrix `bad5a96a1790a60c09948c4a366891a3f1123c8c`.
- **Verification:** documentation/hash reconciliation only; owner test run pending.


## DB-WL-012 — Scope reassessment for criteria 6 and 7 (2026-12-12)

- **Task:** 038 / DB-IMPL-002.
- **Artifact:** `DB_IMPL_002_CRITERIA_6_7_SCOPE_REASSESSMENT_V1.md`.
- **Outcome:** Compared exact Task acceptance wording with approved artifact-only scope. External deployment supervisor/telemetry and full semantic VALID are not explicit Task 038 acceptance requirements; the core interruption and structural-binding requirements are the actual gates.
- **Verified review blob:** `bebb6c4a9cc2e1fbaf31aae33fc67da1efc04e6a`.
- **Proposed only:** criteria 6 and 7 may close after the current owner-run focused suite passes and traceability review is confirmed. No formal status changed.

## DB-WL-013 — Task 038 regression-fixture and expectation alignment (2026-12-12)

- **Task:** 038 / DB-IMPL-002; criteria 2 and 7 regression evidence.
- **Trigger:** Owner-reported focused suite: 8 failed, 196 passed. All eight failures were in `test_recovery_artifact_schemas_v1.py`; parser and resource-boundary tests passed.
- **Changes:** Updated tests to distinguish structural invalidity from the separate `_UnsupportedComponent` registry gate; aligned Report assertions with the consolidated fail-closed match-result diagnostics; made the positive EXPLAINED_VARIANCE fixture satisfy its own integrity/baseline prerequisites before asserting the unavailable registry gate; made NOT_CHECKED linkage assert the registry gate only after the linkage checks pass; and repaired Authorization test Reports so they satisfy the Report structural prerequisites before testing the intended Authorization binding outcomes.
- **Implementation policy:** No production validator behavior was weakened or changed. No registry, trust, semantic execution, authorization, or Recovery capability was introduced.
- **Latest test blob:** `src/tests/test_recovery_artifact_schemas_v1.py` — `c0c840946a415f0c784c642c81480f38c0a05aea`.
- **Verification:** Assistant did not run tests. The owner must rerun the focused suite after Sync/Pull; this entry is not acceptance evidence and no Task criterion status is changed.


## DB-WL-014 — Owner verification and formal closure of Task 038 (2026-12-12)

- **Task:** 038 / DB-IMPL-002; all four outcome groups and eight formal criteria.
- **Owner-reported verification:** exact focused command returned **204 passed in 19.57s**:
  `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py`.
- **Evidence interpretation:** this verifies the current three-module Parser/Schema/Resource-Boundary collection only; it is not a full-project test run or deployment-supervisor test.
- **Criterion disposition:** criteria 2, 6 and 7 were closed after reviewing the exact §9.202 acceptance wording, the Amendment 2 §§14.1–14.10 clause-to-code matrix, the G9 production boundary/interruption coverage, the structural cross-artifact path and V01–V14 mapping. Criteria 1, 3, 4, 5 and 8 were already DONE. All eight are now DONE under the artifact-only Milestone A scope.
- **Official authority:** Master Packet §9.220 records Task 038 DONE (8/8), updates the task checklist and dashboard, and retains explicit limits. The overall Database dashboard is 12 DONE / 26 PARTIAL / 0 OPEN (38 Tasks), status-weighted 65.79% ≈ 66%.
- **Documentation reconciled:** Amendment 2 clause-to-code matrix now records the owner verification; criteria 6/7 reassessment is finalized as a non-authoritative technical note; implementation note records the final acceptance; Master Packet remains the only formal authority.
- **Stale evidence warning:** at reconciliation time, zErrors.md still contained the previous 8 failed / 196 passed output. The new 204-pass result is recorded from the owner's explicit chat report; the stale file was not overwritten.
- **Boundaries:** no G1–G7/G10 semantic registry, trusted identity/signature/expiry, external supervisor, full semantic VALID, Phase B, Final Authorization acceptance, or Operational Recovery capability is claimed. No tests were run by the assistant and no operational database/backup/snapshot/WAL/SHM/SQLite/SQL/ORM/migration/Runner/dispatch operation was performed.
- **Cycle status:** Cycle 02 remains open; do not archive/reset the rolling work log until the next deliberate reconciliation.


## DB-WL-015 — Owner approval and promotion of outcome-first Database task design (2026-12-12)

- **Decision:** Owner explicitly approved redesigning all remaining Database work using the outcome-first method after Task 038 closure.
- **Official promotion:** Master Packet §2.1 now defines the required Task shape (Outcome, acceptance groups/criteria, dependencies, constraints, evidence/exit), batching and split/merge rules, preservation of IDs, and authority boundaries. §9.221 records adoption.
- **Pilot evidence:** Task 038 closed at 8/8 with owner-reported 204 passed in 19.57s. Owner also reported a coherent batch that changed 56 files and represented work previously taking about a week. This is qualitative productivity evidence, not a benchmark or quality proof by itself.
- **Experiment status:** DB_TASK_REDESIGN_EXPERIMENT_V1.md is now an accepted rationale/pilot-history document, not a competing authority.
- **Inventory finding:** the dashboard reports 38 Tasks (12 DONE / 26 PARTIAL), while the currently extractable checklist snapshot contains 34 unique IDs (11 DONE / 23 PARTIAL). This three-task and DONE-count discrepancy must be reconciled before final redesign inventory; no missing IDs are invented and no dashboard count is silently changed.
- **Next outcome:** complete the authoritative task inventory and dependency-based redesign of every remaining Database Task, preserving IDs and approved scope.
- **No implementation change:** this entry records process/design decisions only; no code, ORM, schema, migration, operational data or tests were changed/run.


## DB-WL-016 — Initial outcome-first redesign inventory and workstream map (2026-12-12)

- **Artifact:** database/reports/DB_OUTCOME_FIRST_REMAINING_TASK_REDESIGN_V1.md.
- **Outcome:** Initial six-cluster execution map created for all identified remaining Database work: current-state evidence; BANK semantic/feed standards; canonical temporal/ingestion contracts; safe physical schema/migrations; real ingestion/downstream acceptance; final exit certification.
- **Identified partial IDs:** 001–005, 007–013, 016–017, 019–023, 025–027, 033, 035 (24 IDs). Task 034 is DONE; Task 038 is DONE.
- **Inventory discrepancy:** current checklist extraction found 34 IDs (11 DONE / 23 PARTIAL); additional full-text sections establish Task 034 DONE and Task 035 PARTIAL, producing 36 identified IDs (12 DONE / 24 PARTIAL). Dashboard still states 38 (12 DONE / 26 PARTIAL). Two task identities remain unlocated; final task-by-task rewrite is intentionally gated on resolving this discrepancy.
- **Corrections:** Master Packet §9.220 now accurately states that zErrors.md is an error-only log and the owner cleared it; successful test output is recorded in chat and not required in zErrors.md.
- **Official method:** outcome-first adoption is in Master Packet §2.1/§9.221; this entry and the redesign map do not change Task status.
- **No code or DB change:** no code, ORM, schema, migration, operational DB or data changed; no tests run by assistant.

## DB-WL-017 — Current ORM and migration source inventory (2026-12-12)

- **Outcome increment:** Began Batch A / Task 001 with a read-only source inventory against master tree `4a301abef040149a54517b346daf8b805455be59`.
- **Model inventory:** 44 mapped classes across 13 `src/models/` files; 42 active-Base tables and two isolated legacy Forecast tables (`forecast_versions`, `forecast_input_refs`) under `LegacyForecastBase`.
- **Migration inventory:** clean lineage v1–v18; separate historical-v9 continuation v10–v19. Runner selects lineage by exact v9 migration name and rejects unknown/mixed histories.
- **Important discrepancy:** historical Master Packet §4.3–§4.5 still describes 19 active tables and migrations 1–8; this is stale relative to current source and must be reconciled without treating source as proof of installed DB state.
- **Initial route map:** legacy CODAL/Market/FX service; canonical admission/writer; Excel adapter/template repository; Market/FX/Share paths; Forecast/KPI/Valuation/Decision/Market consumers. Not yet a complete repository-wide caller map.
- **Evidence blobs:** runner `aa22b39f6509f2e876cccca48c030fdfc4d2c217`; canonical models `08dc38c1d436a8314266f40de2134221936cac22`; normalized models `288c826ff960276d4127b129a30b806482a0e298`; template models `4b4dad9da98c772ee8f483c8565fbd326ef64c06`; canonical writer `37f5272b1e301823d9e2011880e40597af7570e7`; canonical admission `a1f2d02fcc296c7de83975e42f6b7348462febe2`.
- **Disposition:** Task 001 remains PARTIAL. No acceptance checkbox closed. Remaining work: complete constraint/index/FK inventory, repository-wide caller/consumer mapping, migration-to-model reconciliation, and separate owner-provided installed-schema evidence.
- **Safety/verification:** no DB files opened, no SQLite/SQL/ORM/migration operation, no code change, no tests run by assistant.

## DB-WL-018 — Static ORM declaration counts (2026-12-12)

- Reviewed all 12 active ORM model files, excluding isolated `LegacyForecastBase` Forecast models.
- Source declaration counts: 42 active tables, 355 `Column(...)` declarations, 70 `ForeignKey(...)` declarations, 116 named constraints/index declarations (`name=`), and 9 explicit `Index(...)` declarations.
- Counts are syntactic source counts, not SQLAlchemy metadata output or installed-schema evidence. Inline `unique=True`/`index=True`, unnamed declarations and dialect-specific compilation still require a separate cross-check.
- Task 001 remains PARTIAL; no checklist item closed. No tests, DB access, migration, code, schema or data changes.


## DB-WL-019 — Initial ORM constraint and data-path ownership crosswalk (2026-12-12)

- Task 001 / Batch A; evidence increment only.
- Model review: all 13 model files. Relationship families: Company/Industry; legacy Report/ReportVersion/FinancialPeriod and Raw/Normalized/Derived facts; canonical Report/ReportVersion/FinancialPeriod/Dimension/Fact/Provenance; Template → Version → Worksheet → LayoutNode → Range/Header/Column/ExtractionSpan; FX/Market; Canonical Share Observation → correction successor and Company Software Lifecycle.
- Constraint observations: canonical facts reference canonical report version, period, FinancialMetric and dimension set, with unique fact identity and value-state/origin/scenario/temporal checks; canonical report versions enforce per-report version and source/revision identity; canonical periods enforce company/temporal identity and temporal/date-order/month-length checks; share observations enforce nonnegative shares, Jalali component bounds and unique successor; template catalog has scope-specific partial unique indexes and version/layout/range/slot constraints; Market and FX have business-identity uniqueness and Jalali-key indexes/guards. Categorized crosswalk only, not yet exhaustive.
- Write ownership observed: src/ingestion/service.py writes legacy Report, ReportVersion, RawFinancialFact and IngestionRun; src/ingestion/canonical_writer.py writes canonical report/version/period/dimension/fact/provenance and audit/run transactionally, and explicitly does not write legacy normalized tables; src/ingestion/share_history.py writes canonical share observations and software-use lifecycle; company services write Company and canonical fiscal-calendar/identity/approval records. FX and Market ingestion paths are in the legacy ingestion service and their models.
- Read/consumer ownership observed: src/forecast/queries.py reads NormalizedFinancialFact, legacy FinancialPeriod, ReportVersion, ShareCountHistory and CorporateAction; opt-in src/forecast/canonical_queries.py and canonical_adapter.py read canonical facts/share history; src/kpi/canonical_adapter.py reads canonical facts and adapts them to Stage 6; Market service consumes persisted market history through its query boundary. Trend, Scoring, Valuation and Decision engines reviewed here primarily consume DTO/results rather than directly querying ORM tables.
- Implication: legacy normalized and canonical paths coexist. Canonical adapters do not prove all downstream callers migrated from legacy reads. Full call-site/entry-point search remains open.
- Evidence model blobs: audit 4d2c57bc95dc6ffeb0fcb9a12d3303da7030ffdb; canonical 08dc38c1d436a8314266f40de2134221936cac22; canonical_share 0bec9aa7fbfa161452fcb6f345857fdcec292501; entity d957b06725cbdfc85134a60bde2b5ae469a5c431; fx 28f30f952f1916ea0deb30d1a5acb7a4a1cabfc2; market a9d180be71544146aabf3d32f6f1253a3be0f758; normalized 288c826ff960276d4127b129a30b806482a0e298; normalized_provenance 105d665af9120d8f1587f4353cb06cd078debab0; period 31991c414906e31a6d80d52aefaa20beb0166069; report 7ce0bddf3deaa971d6746e3b57a42fea6ab9999e; share_action 8ce45fe0fa260788214db4985572810f2b218f15; template_catalog 4b4dad9da98c772ee8f483c8565fbd326ef64c06; legacy forecast model c874c8083c3b51909651354f1c7897b50a25d92f.
- Disposition: Task 001 remains PARTIAL; no acceptance checkbox closed. Open: exhaustive FK/constraint/index inventory including inline/unnamed declarations; active metadata cross-check without DB runtime; complete repository-wide callers/CRUD map; migration-by-migration table/column/constraint crosswalk; owner-provided installed-schema evidence.
- Safety: source review only. No DB access, SQL/ORM operation, migration, code change or tests performed by assistant.


## DB-WL-020 — Clean and historical migration-to-model crosswalk (2026-12-12)

- Task 001 / Batch A; source-only migration reconciliation increment.
- Clean lineage v1–v18 reviewed against runner migration declarations and apply functions: v1 frozen baseline creates non-canonical active Base tables while explicitly excluding canonical and template tables; v2 adds mapping/derived schema and related columns; v3 adds normalized multi-source provenance; v4 creates the one-current-report-version partial unique index; v5 adds Jalali components to Market; v6 adds Jalali components to FX; v7 creates the two LegacyForecastBase output tables; v8 removes those forecast output tables; v9 creates the canonical Jalali/Excel schema; v10 adds Market/FX approval-scope schema; v11 adds canonical share history and software-use lifecycle; v12 adds Jalali validity and derived-input uniqueness guards; v13 adds company/report template catalog; v14 hardens template structural guards; v15 hardens template mutation/ownership guards; v16 adds canonical value-conversion policy; v17 changes shared BANK template scope; v18 performs final guarded removal of retired Forecast output persistence.
- Historical-v9 continuation is a separate forward-only lineage: its v10–v19 names/functions correspond to clean-lineage v9–v18 work, because historical v9 was codal_excel_source_metadata rather than canonical_jalali_excel_writer. Runner checks exact v9 identity and rejects unknown/mixed post-v9 histories.
- Important migration semantics: v7's Forecast tables are isolated under LegacyForecastBase and v8 removes them; v18 repeats guarded final retirement logic to safely handle surviving legacy output tables. v14/v15 primarily install SQLite triggers and may not introduce new ORM tables. v5/v6 are additive column changes; v4 is a partial unique index with a duplicate-data preflight.
- Limits: this is a source-level migration purpose/order crosswalk, not a full table-by-table DDL/column/constraint delta matrix. Several functions use metadata-driven create_all, helper-based column addition or dynamically generated SQLite triggers; exact per-column/index/FK effects still need explicit expansion. No migration was executed and no installed schema was inspected.
- Evidence: src/migrations/runner.py blob aa22b39f6509f2e876cccca48c030fdfc4d2c217; source tree currently reviewed on master. Task 001 remains PARTIAL; no acceptance checkbox closed.


## DB-WL-021 — Active ORM constraint/FK/index inventory pass (2026-12-12)

- Task 001 / Batch A; static declaration inventory across 12 active model modules (forecast.py excluded from active Base).
- Enumerated 42 active `__tablename__` declarations and 42 explicit PK column declarations; 70 `ForeignKey(...)` declarations; 38 `UniqueConstraint(...)` declarations; 16 inline `unique=True` declarations; 75 `CheckConstraint(...)` declarations; 9 explicit `Index(...)` declarations; no inline `index=True` declarations found in the active model blocks.
- These are source declaration counts, not a compiled SQLAlchemy MetaData report or installed SQLite schema count. Inline unique declarations may compile to unnamed unique constraints; counts should not be added blindly as independent DB objects. Column type/nullable/default declarations are not exhaustively crosschecked here.
- FK families mapped by table source: entity self-reference and company→industry; legacy Report/ReportVersion/Period/Raw/Normalized/Mapping/Derived/Provenance graph; canonical approval/identity/report/version/period/dimension/fact/provenance graph; template version/layout/range/header/slot graph; FX/Market/Share and audit. Explicit `ondelete` actions include CASCADE, SET NULL and RESTRICT; omitted ondelete remains dialect/database default and must be preserved in detailed crosswalk.
- Partial unique indexes identified in model declarations include canonical share root observation, Jalali FX identity, Jalali Market identity, current ReportVersion, company-vs-industry template scope, and approved template version. `sqlite_where` predicates are part of the semantic contract and must be compared against migration DDL/runtime dialect support.
- Migration source also contains named index creation for company ticker/CODAL symbol and derived-input source-role guards. Template/share/date integrity includes dynamically composed SQLite triggers. Regex scan found static trigger-name literals and dynamic name templates; its raw match count is not a trustworthy created-trigger count, so no total is asserted.
- Known source-only warning: the two Forecast ORM tables are defined in isolated `LegacyForecastBase`, not among the 42 active Base tables; migrations v7/v8/v18 create/retire them. They must not be merged into active metadata counts.
- Still open: compile metadata in a safe source-only isolated process (without opening app DB), enumerate all FK local/referred columns and delete/update actions; extract exact Check/Unique expressions and partial-index predicates; enumerate static and dynamic triggers by migration; reconcile DDL deltas and both migration lineages; map all callers/CRUD; obtain owner evidence for installed schema. No DB, SQL or migration was run; no tests executed.


## DB-WL-022 — Repository-wide ORM caller and migration-guard expansion (2026-12-12)

- **Task:** 001 / Batch A; source-only, read-only increment.
- **Outcome:** Expanded the direct ORM ownership map across company onboarding, legacy ingestion, canonical ingestion, Share history, Excel template repository, Market ingestion/query, Forecast legacy/canonical readers, and canonical KPI adapter boundaries.
- **Direct write/read evidence:**
  - `src/companies/service.py` and `src/companies/fiscal_calendar_service.py`: write/read `Company`, `Industry`, `CanonicalCompanyFiscalCalendar`, `CanonicalApproval`, and `CanonicalIdentityBinding`.
  - `src/ingestion/service.py`: legacy path writes `IngestionRun`, `Report`, `ReportVersion`, `RawFinancialFact`, and `FXRate`; resolves `FinancialPeriod`.
  - `src/ingestion/canonical_writer.py`: reads/writes canonical Report/Version/Period/Dimension/Fact/Provenance and Identity/Approval/Fiscal Calendar records; writes `IngestionRun` and `CanonicalIngestionAudit`.
  - `src/ingestion/share_history.py`: reads/writes `CanonicalShareObservation` and `CompanySoftwareLifecycle`.
  - `src/ingestion/excel/template_repository.py`: resolves Company/Industry and company identity bindings; repository/catalog operations are in the Excel template subsystem.
  - `src/ingestion/market/ingestion.py` writes `MarketDaily` and `IngestionRun`; `src/ingestion/market/queries.py` reads MarketDaily history. FX ingestion has a separate adapter/ingestion path; its exact ORM callsites require a focused follow-up because the first name-token scan did not surface class references in that module.
  - `src/forecast/queries.py`: legacy consumer reads `NormalizedFinancialFact`, `FinancialPeriod`, `ReportVersion`, `ShareCountHistory`, and `CorporateAction`.
  - `src/forecast/canonical_queries.py`: canonical consumer reads `CanonicalFinancialFact`, canonical period/report/version/provenance, share observations, and software lifecycle. `src/forecast/canonical_adapter.py` resolves company/metric bindings and fiscal calendar. `src/kpi/canonical_adapter.py` is a canonical fact-to-KPI boundary; no direct class-name hit in the limited token scan, so its internal implementation remains to be verified separately.
- **Migration guard expansion:** inspected exact source locations in `src/migrations/runner.py` for explicit unique indexes (current ReportVersion, Company ticker/CODAL symbol, Jalali Market/FX identity, company/industry template scope, and derived-input source-role) and SQLite trigger families (Jalali component completeness, Share lifecycle/append-only/supersedes, canonical report-type integrity, template identity/version lifecycle/approval, layout parent/header inheritance, extraction-span bounds/overlap/slot linkage, and canonical period/fact guards). Dynamic operation-specific trigger names are generated from loops; raw textual matches are not treated as installed trigger counts.
- **Source blobs checked:** `src/companies/service.py` `0596dcae26440d4320098670abff75161ea34cdd`; `src/companies/fiscal_calendar_service.py` `4f73aa30ae91c82f6e1ac658318b56a3a2409c3e`; `src/ingestion/service.py` `1ad69b9ddaaffe37850b2975e214a74954ff8162`; `src/ingestion/canonical_writer.py` `37f5272b1e301823d9e2011880e40597af7570e7`; `src/ingestion/share_history.py` `9b6aa1b269118a4d8a8818091b0ff0de5a88911c`; `src/ingestion/market/ingestion.py` `8bc88b4cf98b720743ce1f1fc9d67b9e5f17ce78`; `src/ingestion/market/queries.py` `bc3d328dea070ec67f61f9e27822c858cf4e2d3c`; `src/forecast/queries.py` `da90d76270bcac4aca516227b83c2ae8d7b58ae1`; `src/forecast/canonical_queries.py` `b019b67f29ce674a652d0ae7fae10000642d70e3`; `src/forecast/canonical_adapter.py` `b446dbc90e4af458d4a427398ef0f0709fe91aa3`; migration runner `aa22b39f6509f2e876cccca48c030fdfc4d2c217`.
- **Limitations:** This is an expanded direct-callsite map, not yet a complete import/callgraph across all 220 Python files. It does not prove production reachability, and source declarations do not prove installed schema. Full per-table FK/Unique/Check/Index expression matrix, migration-by-migration DDL delta, FX-specific exact callers, and owner-provided installed-schema evidence remain open.
- **Disposition:** Task 001 remains PARTIAL; no acceptance checkbox or official status changed. No DB opened, no SQL/ORM/migration executed, no code changed, and no tests run by assistant.


## DB-WL-023 — FX/Market persistence and canonical KPI caller follow-up (2026-12-12)

- **Task:** 001 / Batch A; source-only caller/consumer and ownership expansion.
- **Outcome increment:** Closed the specific FX-path and KPI-adapter gaps called out in DB-WL-022; traced the FX DTO → adapter → core persistence → ORM identity path and the Market persistence/read path.
- **FX source path:**
  - `src/ingestion/fx/adapter.py:25` parses XLSX date/sell observations, preserves source cell references, rejects malformed rows and duplicate Jalali dates, and applies the documented FREE_MARKET ×10 / EXCHANGE_CENTER ×1 factor. `load_fx_xlsx_inputs` at line 99 raises on hard parser errors.
  - `src/ingestion/fx/ingestion.py:14` is a thin XLSX facade: it calls `load_fx_xlsx_inputs` then `ingest_fx_rates`.
  - `src/ingestion/service.py:302` is the core FX writer: creates STARTED audit, validates the complete batch, resolves existing identity with `find_fx_existing`, treats same-value rows as duplicates and changed-value same-key rows as conflicts, then stages all accepted rows and commits once. Failure rolls back the batch and records FAILED audit through the atomic helpers.
  - A second facade, `src/ingestion/service.py:429`, calls `parse_fx_xlsx` directly and routes parser errors into `ingest_fx_rates` as prevalidation errors. This differs from the `src/ingestion/fx/ingestion.py:14` facade, which calls the raising compatibility loader before entering the audited core. This is a source-level entrypoint divergence worth preserving in the caller map; it is not changed in this audit.
  - `src/models/fx.py:5-21`: FXRate has nullable Gregorian `rate_date`, optional complete Jalali identity, currency pair, rate/type/source; Gregorian uniqueness is `(rate_date,currency_from,currency_to,rate_type)`; Jalali uniqueness is a partial unique index over the Jalali date/currency/type when all Jalali components exist. CHECKs constrain rate type, month/day bounds and all-or-none Jalali components. `FXConversionRule` is a separate configuration table.
- **Market source path:**
  - `src/ingestion/market/ingestion.py:91` parses the complete OHLC CSV, creates an ingestion run, validates rows and company ticker/CODAL identity, resolves existing company/date identity, treats exact duplicates as duplicates and changed payloads as conflicts, then commits the prepared batch once; any invalid row rejects the full batch.
  - `src/models/market.py:5-25`: MarketDaily references Company; retains nullable Gregorian `trade_date` plus nullable Jalali components; enforces Gregorian company/date uniqueness, all-or-none Jalali components and a partial unique company/Jalali-date index.
  - `src/ingestion/market/queries.py:55` and `:139` provide explicit as-of price and history readers. They compare Jalali components without Gregorian conversion, reject duplicate same-date observations and preserve missing stored values as NULL.
- **Canonical KPI consumer:**
  - `src/kpi/canonical_adapter.py:138` validates BANK company/metric bindings and fiscal calendar, calls `load_canonical_financial_facts` with a cutoff and explicit metric set, checks each fact's value-conversion policy, builds explicit Stage 6 inputs, then invokes KPIEngine. This confirms a direct canonical DB read boundary in addition to the legacy Forecast reader and opt-in canonical Forecast adapter.
- **Evidence blobs:** FX adapter `d22a1f0422a7ab820ab2d71fe32f0857f24cab75`; FX facade `0d7511669900b7e61f960c9be8f82e168e5d0c0c`; core ingestion `1ad69b9ddaaffe37850b2975e214a74954ff8162`; Market ingestion `8bc88b4cf98b720743ce1f1fc9d67b9e5f17ce78`; Market queries `bc3d328dea070ec67f61f9e27822c858cf4e2d3c`; KPI adapter `3a79c446cf93f75f479ebfe699f99c83985cc453`; FX model `28f30f952f1916ea0deb30d1a5acb7a4a1cabfc2`; Market model `a9d180be71544146aabf3d32f6f1253a3be0f758`.
- **Disposition:** This closes the specifically named FX exact-caller and KPI implementation verification gaps from DB-WL-022, but does not close Task 001. Repository-wide import/callgraph and complete per-table constraint/migration DDL reconciliation remain open; source review does not establish installed-schema state. No Task acceptance checkbox or official status changed.
- **Safety/verification:** GitHub source files only; no DB opened, no SQL/ORM/migration executed, no code or schema changed, and no tests run by assistant.


## DB-WL-024 — Active ORM model constraint and relationship inventory expansion (2026-12-12)

- **Task:** 001 / Batch A; model-side schema evidence.
- **Scope:** Reviewed the 11 model modules below at the current `master` tree. This is a source-declaration inventory, not a claim about database-installed metadata.
- **Model modules and blob identities:**
  - `src/models/entity.py` — `d957b06725cbdfc85134a60bde2b5ae469a5c431`
  - `src/models/period.py` — `31991c414906e31a6d80d52aefaa20beb0166069`
  - `src/models/report.py` — `7ce0bddf3deaa971d6746e3b57a42fea6ab9999e`
  - `src/models/normalized.py` — `288c826ff960276d4127b129a30b806482a0e298`
  - `src/models/normalized_provenance.py` — `105d665af9120d8f1587f4353cb06cd078debab0`
  - `src/models/canonical.py` — `08dc38c1d436a8314266f40de2134221936cac22`
  - `src/models/canonical_share.py` — `0bec9aa7fbfa161452fcb6f345857fdcec292501`
  - `src/models/share_action.py` — `8ce45fe0fa260788214db4985572810f2b218f15`
  - `src/models/template_catalog.py` — `4b4dad9da98c772ee8f483c8565fbd326ef64c06`
  - `src/models/forecast.py` — `c874c8083c3b51909651354f1c7897b50a25d92f`
  - `src/models/audit.py` — `4d2c57bc95dc6ffeb0fcb9a12d3303da7030ffdb`
- **Entity and period declarations:**
  - `Industry`: unique non-null industry_code; nullable self-parent FK uses `ON DELETE SET NULL`.
  - `Company`: nullable unique national_id; non-null ticker/name/industry_id; Industry FK has no explicit ondelete in the model declaration. No model-level ticker uniqueness declaration was found in the inspected lines; ticker uniqueness is separately enforced in migration-runner DDL according to DB-WL-022.
  - `FinancialPeriod`: Company FK; non-null period type, Gregorian start/end, fiscal year and months_length; CHECK end >= start plus a months_length/period consistency CHECK; unique key (company_id, fiscal_year, period_type, end_date).
- **Legacy Report and normalized facts:**
  - `Report`: Company and FinancialPeriod FKs; nullable unique CODAL tracking ID; optional self-reference original_report_id; correction flag.
  - `ReportVersion`: Report FK and optional self-supersedes FK; unique (report_id, version_number); a named partial unique current-version index is declared in the model. Publication timestamp and current/restated flags are non-null.
  - `RawFinancialFact`: Company, ReportVersion and FinancialPeriod FKs.
  - `FinancialMetric`: unique metric_code; optional Industry and self-parent FKs both use SET NULL; flow/stock and value/sign policy CHECK declarations.
  - `MappingRule`: unique (rule_code, rule_version). `MappingDecision`: RawFact, optional Metric and MappingRule FKs, multiple CHECKs on mapping method/review semantics.
  - `NormalizedFinancialFact`: Company/Period/Metric and source ReportVersion FKs; optional RawFact and MappingDecision FKs; unique fact identity plus quality/value consistency CHECK.
  - `DerivedFinancialFact` and `DerivedFinancialFactInput`: source-version and fact-reference FKs; CHECKs enforce input-reference shape; unique formula identity and derived-input role identity are declared.
  - `NormalizedFinancialFactInput`: Fact/RawFact/MappingDecision FKs, role CHECK and unique input identity in the separate provenance module.
- **Canonical model declarations:**
  - Approval refs are unique; identity bindings have unique (identity_kind, external_identity) and FK to approval_ref.
  - Company fiscal calendar is a Company-PK/FK with CASCADE and month 1–12 CHECK. Canonical audit is an IngestionRun-PK/FK with CASCADE and nonnegative count CHECK.
  - Canonical Report has unique external_report_id and Company FK. Canonical ReportVersion has unique external_version_id, unique (report, version_number), unique (report, source_identity, revision_identity), approval FKs, optional template-version FK with RESTRICT, and self-supersedes FK.
  - Canonical FinancialPeriod has unique full company/temporal/start/end identity; CHECKs cover temporal type, component ranges, ordering, INSTANT/DURATION range semantics and months_length semantics.
  - Dimension set canonical_key is unique; DimensionMember has CASCADE FK to set, two approval FKs and unique (dimension_set_id, dimension_id).
  - CanonicalFinancialFact has ReportVersion/Period/Metric/DimensionSet FKs, unique four-part fact identity, and CHECKs for value state/origin, temporal type/basis and scenario. Fact provenance has unique Fact FK with CASCADE.
- **Share, corporate-action and forecast declarations:**
  - CanonicalShareObservation has Company FK with CASCADE, nonnegative share count and Jalali component CHECKs, unique successor reference, and partial unique root identity index. CompanySoftwareLifecycle uses Company as CASCADE PK/FK and Jalali start component CHECKs.
  - Legacy ShareCountHistory has Company FK and unique (company_id, effective_date). CorporateAction has Company FK and unique (company_id, effective_date, action_type).
  - ForecastVersion and ForecastInputRefModel belong to `LegacyForecastBase`, not active Base. Forecast has Company/FinancialPeriod FKs and declared series uniqueness/checks; input refs use CASCADE to ForecastVersion and SET NULL to ReportVersion.
- **Template catalog declarations:**
  - CompanyTableTemplate uses Company/Industry/CanonicalReportType FKs with RESTRICT and two mutually scoped partial unique indexes (company/report type; industry/report type); CHECKs constrain scope and non-empty template ID.
  - TemplateVersion has RESTRICT FK to parent template and optional RESTRICT approval FK; composite FK binds template/version scope; unique version number/label/scope/successor declarations; CHECKs constrain positive version, status, schema version and lifecycle/supersedes semantics; partial unique approved-version index and status lookup index.
  - Worksheet, LayoutNode, NodeRange, HeaderBinding, HeaderCell, ColumnSlot and ExtractionSpan declare scoped composite uniqueness, parent/same-worksheet FKs and CHECKs for ordinal, role, range bounds, binding mode, header level, column role and extraction policy. Several TemplateLayoutNode links are composite ForeignKeyConstraint declarations with RESTRICT.
- **Important interpretation:** This review records only explicitly visible ORM declarations. Missing ondelete in a ForeignKey declaration is not rewritten as a specific database action here; dialect defaults and migration DDL must be compared separately. SQLite trigger enforcement, migration-created indexes, partial-index predicates, exact CHECK SQL and FK onupdate behavior require the dedicated model↔migration crosswalk. The two LegacyForecastBase tables remain excluded from the 42 active Base-table count.
- **Remaining Task 001 work:** (1) extract every declaration's exact expression and column list into a normalized per-table matrix; (2) compare all declarations against clean-install migrations v1–v18 and legacy-v9 continuation v10–v19 without merging lineages; (3) inventory all 217 src Python files' actual DB imports/callers/consumers and dynamic paths; (4) register each current-vs-target gap with severity/dependency/evidence. This entry advances the ORM evidence but does not mark Task 001 complete.
- **Verification boundary:** GitHub source only. No database connection, SQL/ORM/migration execution, schema mutation or test execution was performed.


## DB-WL-025 — Migration lineage and model-to-DDL reconciliation map (source-level) (2026-12-12)

- **Task:** 001 / Batch A; migration crosswalk increment.
- **Migration source:** `src/migrations/runner.py`, blob `aa22b39f6509f2e876cccca48c030fdfc4d2c217` (1,400 lines).
- **Lineage identity is explicit in code:**
  - Clean-install `_migration_list()` at lines 1291–1311 is exactly v1–v18.
  - Historical-v9 continuation `_legacy_v9_recovery_migration_list()` at lines 1314–1327 is exactly v10–v19, with different migration identities and shared implementation functions for the post-v9 work.
  - `MigrationRunner.upgrade()` at line 1343 begins by checking schema migration history; the previously recorded guard in DB-WL-022 recognizes only the two documented v9 identities. The lineages must remain separate.
- **Clean-install mapping and effects:**
  - v1 `baseline_schema` → `_apply_baseline` (line 78): `Base.metadata.create_all` for sorted Base tables except the canonical and template table set; this is model-metadata-driven rather than a fully literal DDL snapshot.
  - v2 `mapping_and_derived_schema` → line 110: additive columns to FinancialMetric/NormalizedFinancialFact, then creates MappingRule, MappingDecision, DerivedFinancialFact and DerivedFinancialFactInput from Base metadata.
  - v3 `normalized_fact_multi_source_provenance` → line 126: creates NormalizedFinancialFactInput from Base metadata.
  - v4 `one_current_report_version` → line 132: preflights duplicate current versions and fails before creating partial unique index `uq_report_current_version` on report_id where is_current_version=1.
  - v5/v6 → lines 154/164: add nullable Jalali components to MarketDaily and FXRate respectively; rate_date remains Gregorian and Jalali-origin FX can leave it NULL.
  - v7/v8 → lines 175/183 and 313: create then remove legacy Forecast output persistence; v18 later repeats final removal as an explicit final-state guard.
  - v9 `canonical_jalali_excel_writer` → line 378: preflights duplicate Company ticker/CODAL symbols, creates corresponding unique indexes, then creates canonical approval/identity/report/version/period/dimension/fact/provenance tables. It deliberately does not create the v11 Share tables or v13 Template catalog.
  - v10 `market_fx_approval_scope_schema` → line 474: SQLite-only; requires v9 canonical/Market/FX tables; preflights duplicate Jalali natural keys and incomplete optional Jalali tuples; rebuilds FX rate_type CHECK when needed; adds approval scope/provenance source_token columns; creates partial unique Jalali natural-key indexes and completeness triggers.
  - v11 `canonical_share_history` → line 536: creates CanonicalShareObservation and CompanySoftwareLifecycle, then adds immutability, append-only, effective-date and supersedes guards.
  - v12 `valid_jalali_and_derived_input_guards` → line 1120: SQLite-only; validates required tables/columns and existing data before adding two partial unique derived-input source-role indexes; installs valid-Jalali INSERT/UPDATE guards and canonical-period order triggers.
  - v13 `company_report_template_catalog` → line 592: SQLite-only; creates Template catalog model tables within an explicit immediate transaction, seeds two canonical report types, adds canonical ReportVersion template-version FK and report-type/template identity guards.
  - v14/v15 → lines 762/860: harden Template catalog lifecycle and mutation guards; trigger definitions are extensive and operation-specific.
  - v16 `canonical_value_conversion_policy` → line 1256: SQLite-only; adds nullable policy column and triggers requiring policy/value_type agreement for new or updated canonical facts. Historical NULL values are intentionally not inferred or rewritten; canonical Forecast reader rejects them until re-ingested.
  - v17 `shared_bank_template_scope` → line 948: rebuilds template scope from company-only to COMPANY/INDUSTRY BANK scope, preflights invalid rows, creates two partial unique scope indexes, restores guards, and checks FK violations before commit.
  - v18 `forecast_output_persistence_removed_final` → line 313: final removal/guard for Forecast persistence.
- **Crosswalk conclusions and open details:**
  - Model metadata is a first-class DDL input in v1–v3, v9, v11 and v13; source comparison must therefore pair each migration's selected table set with the exact model blob at that commit, not just scan raw SQL.
  - Migration-only physical objects include partial unique indexes, SQLite triggers, selected ALTER TABLE additions, and the v17 template table rebuild. These cannot be inferred from ORM model declarations alone.
  - SQLite-only migration guards at v10, v12, v13 and v16 establish an explicit dialect boundary; support for another dialect must not be assumed from SQLAlchemy models.
  - v4/v9/v10/v12/v13/v17 contain explicit data preflights/stop conditions; these are compatibility controls, not evidence that a particular database passed them.
  - Exact exhaustive per-table column/nullability/FK/action/constraint/index reconciliation remains open, as does the full trigger-by-trigger inventory for v13–v17. This entry establishes lineage and implementation ownership, not a PASS for physical schema parity.
- **Verification boundary:** static review of GitHub source only; no migration was run and no database was opened or changed.


## DB-WL-026 — Downstream service and application persistence-boundary map (2026-12-12)

- **Task:** 001 / Batch A; downstream consumer/caller inventory increment.
- **Core database bootstrap:** `src/core/database.py` blob `ef9cd838ffabb55195abc45158388d3da9d5dff5` defines SQLite URL `sqlite:///./tehran_stock.db`, creates the SQLAlchemy Engine, enables SQLite `PRAGMA foreign_keys=ON` on connect, and exposes `SessionLocal` with autocommit/autoflush disabled plus a declarative Base. This is application configuration source, not evidence that a specific local DB file exists or has a given schema.
- **Stage 5 Forecast service:** `src/forecast/service.py` blob `ef714e6f72264fe30e4d21de989bc1723225bf2b` is explicitly a session-borrowing orchestration layer. It calls query helpers (`load_financial_fact_periods`, `load_financial_facts`, `load_industry_code`, `load_share_history`), builds in-memory forecast context and returns runtime results/provenance; its module contract says caller owns Session and no commit occurs. Canonical-vs-legacy behavior is delegated to the distinct query/adapter paths recorded in DB-WL-022.
- **Stage 8 Market service:** `src/market/service.py` blob `f49393030de108fca565417dc647fd57b1ef0db2` reads via `select_market_history_as_of`, maps stored observations field-for-field to MarketEngine inputs, preserves Jalali dates and NULLs, and persists nothing. It requires caller-provided optional benchmarks; no benchmark source is invented or loaded.
- **Stage 7 Valuation service:** `src/valuation/service.py` blob `b39adb3410a194d03a7dbd713a0a91d38606d243` reads a MarketDaily price through `select_market_price_as_of` using company + Jalali as-of date, checks forecast identity, rejects absent price, and passes selected market row provenance into ValuationEngine result metadata. No writes or commit.
- **Stage 9 Decision service:** `src/decision/service.py` blob `23bbe59760a9f84885224bef24200ef1252e4974` is an orchestration consumer of the same Forecast, Fundamental Score, Market Signal and Valuation results; it validates company/period identity and calls the Valuation service plus DecisionEngine. It does not independently query or persist DB state.
- **Manual Share History UI:** `src/ui/share_history.py` blob `15d972ee793761e9d6a626fd01c8fe50494c8282` is a direct application caller: imports SessionLocal, Company, CanonicalShareObservation and CompanySoftwareLifecycle; reads active companies and company-scoped lifecycle/observations with SQLAlchemy select/get; delegates writes to `record_share_observation` and `set_company_software_use_start` in `src/ingestion/share_history.py`. It exposes the correction/supersedes selection and presents persisted Jalali effective date, recorded timestamp and share count. The component itself documents that no application shell/navigation builder exists yet; it exports a menu-registration hook.
- **End-to-end consumer chain now evidenced:** persisted MarketDaily → Stage 8 Market service; persisted MarketDaily price + Stage 5 Forecast result → Stage 7 Valuation; Stage 5 Forecast + Stage 3 Fundamental Score + Stage 8 Market Signal + Stage 7 Valuation → Stage 9 Decision. These service boundaries pass result objects and do not persist derived analysis outputs in the inspected code.
- **Source blobs:** Forecast `ef714e6f72264fe30e4d21de989bc1723225bf2b`; Market `f49393030de108fca565417dc647fd57b1ef0db2`; Valuation `b39adb3410a194d03a7dbd713a0a91d38606d243`; Decision `23bbe59760a9f84885224bef24200ef1252e4974`; UI `15d972ee793761e9d6a626fd01c8fe50494c8282`; DB bootstrap `ef9cd838ffabb55195abc45158388d3da9d5dff5`.
- **Limitations:** The above is a targeted service-boundary trace, not a full import/callgraph of all 217 `src/` Python files. Query helper internals, app entrypoint reachability and other consumers (Trend, Scoring, KPI, CODAL, Excel, scripts, UI) remain subject to direct callsite cross-check. Absence of a direct model import in a service file does not prove absence of indirect DB use.
- **Disposition:** Adds concrete downstream read/consumer evidence to Task 001; no acceptance checkbox or official Task status changed.
- **Verification boundary:** Static source inspection only; no DB opened, no query/ORM/migration executed, no tests run and no application behavior changed.


## DB-WL-027 — Direct persistence callers and legacy/canonical write-boundary comparison (2026-12-12)

- **Task:** 001 / Batch A; source-level DB caller inventory increment.
- **Company and identity writes:**
  - `src/companies/service.py` blob `0596dcae26440d4320098670abff75161ea34cdd`: creates Company rows and flushes; also resolves Industry, writes CanonicalApproval and CanonicalIdentityBinding. It does not expose a commit in the inspected caller lines; transaction completion remains caller-owned.
  - `src/companies/fiscal_calendar_service.py` blob `4f73aa30ae91c82f6e1ac658318b56a3a2409c3e`: reads Company/Industry/identity bindings and creates approval + CanonicalCompanyFiscalCalendar rows with flushes. No commit in the inspected service; caller owns final transaction.
- **Canonical financial writer:**
  - `src/ingestion/canonical_writer.py` blob `37f5272b1e301823d9e2011880e40597af7570e7`: direct reads/writes across Company/Industry, FinancialMetric, template catalog, CanonicalReport/Version/Period/Dimension/Fact/Provenance, CanonicalIngestionAudit and IngestionRun. It contains explicit commit at line 375 in the main write path and a separate STARTED/audit helper path (lines 828–876). This is a DB-owning persistence boundary, unlike the session-borrowing downstream analytical services. The writer's exact transaction and failure-audit semantics remain to be cross-checked against its complete control flow and tests; do not infer all paths from the single commit site.
  - `src/ingestion/canonical_admission.py` blob `a1f2d02fcc296c7de83975e42f6b7348462febe2` has no direct ORM/session persistence calls in the inspected file; it is an admission/validation boundary, not itself evidence of DB writes.
- **Approval and template catalog persistence:**
  - `src/ingestion/approval_catalog.py` blob `da550b02ff5743366c7e7360dc6c3a41c1ebffdb` reads CanonicalApproval by approval_ref and scoped query.
  - `src/ingestion/excel/template_repository.py` blob `30159ccfb5931fadbbb09c8c6ac5f2df335863ba` is a broad direct repository for Template catalog entities. It reads and mutates TemplateNodeRange, TemplateColumnSlot, TemplateHeaderBinding, TemplateExtractionSpan, CompanyTableTemplate, CompanyTableTemplateVersion, TemplateWorksheet, TemplateLayoutNode, TemplateHeaderCell, CanonicalIdentityBinding, Company, Industry and CanonicalReportType. It flushes mutations but does not commit in the inspected methods; transaction owner is external.
  - `src/ingestion/excel/template_lifecycle.py` blob `9722a858791cdb6d98c750f1a3cea7b985b7602a` reads TemplateVersion and scope/identity rows, changes lifecycle state and flushes; no commit in the inspected service.
- **Legacy versus canonical financial paths:**
  - Legacy Forecast reader `src/forecast/queries.py` blob `da90d76270bcac4aca516227b83c2ae8d7b58ae1` directly reads Company/Industry, FinancialMetric, NormalizedFinancialFact, FinancialPeriod, ReportVersion, ShareCountHistory and CorporateAction.
  - Canonical Forecast reader `src/forecast/canonical_queries.py` blob `b019b67f29ce674a652d0ae7fae10000642d70e3` reads CanonicalCompanyFiscalCalendar, CanonicalShareObservation, CompanySoftwareLifecycle, CanonicalFinancialFact/Period and DimensionMember; it is a distinct read contract, not an automatic replacement of the legacy reader.
  - Canonical Forecast adapter `src/forecast/canonical_adapter.py` blob `b446dbc90e4af458d4a427398ef0f0709fe91aa3` additionally reads FinancialMetric, CanonicalIdentityBinding, CanonicalCompanyFiscalCalendar and Company to resolve metric/company identity and fiscal calendar.
  - Canonical KPI adapter `src/kpi/canonical_adapter.py` blob `3a79c446cf93f75f479ebfe699f99c83985cc453` accepts a Session and delegates canonical fact loading; it is a consumer boundary whose full underlying query ownership is in the canonical query helper.
- **Market/FX and legacy normalized persistence:**
  - Market query helper `src/ingestion/market/queries.py` blob `bc3d328dea070ec67f61f9e27822c858cf4e2d3` reads MarketDaily for Jalali as-of price/history.
  - Market writer `src/ingestion/market/ingestion.py` blob `8bc88b4cf98b720743ce1f1fc9d67b9e5f17ce78` resolves Company by CODAL symbol/ticker, writes IngestionRun and MarketDaily, and has explicit rollback/commit paths around prepared batch persistence.
  - Legacy ingestion `src/ingestion/service.py` blob `1ad69b9ddaaffe37850b2975e214a74954ff8162` directly writes IngestionRun, FinancialPeriod-associated Report/ReportVersion, RawFinancialFact and FXRate. It contains multiple commit/rollback sites (including report/version/fact and FX flows), so its atomicity boundary is not assumed identical to the canonical writer or Market/FX atomic helpers.
  - The FX adapter/parser files are DTO/parser boundaries; DB persistence is in the core service already mapped in DB-WL-023.
- **Manual Share History and seed path:**
  - Share writer `src/ingestion/share_history.py` blob `9b6aa1b269118a4d8a8818091b0ff0de5a88911c` reads Company/lifecycle/observations and writes CanonicalShareObservation or CompanySoftwareLifecycle. It explicitly rolls back on IntegrityError after flush for the observation path; final commit is not present in the inspected method, so caller transaction ownership must be retained.
  - `src/scripts/seed_data.py` blob `4d9275be8acb38f2dbb81f4b1921160bb5c6e895` opens SessionLocal and seeds Industry and FinancialMetric. This is a script entry path, distinct from runtime service reachability.
- **Persistence-boundary classification:** (A) DB-owning/commit-visible: legacy ingestion, Market ingestion, canonical writer, scripts; (B) session-borrowing flush/read repositories: Company/fiscal-calendar services, template repository/lifecycle, Share History writer; (C) read-only downstream: legacy/canonical Forecast queries, Market queries, approval catalog and analytical services. This classification is based on inspected source sites and is not a complete dynamic callgraph.
- **Newly explicit unresolved risks/gaps:** (1) transaction semantics differ between legacy Report/RawFact, canonical Fact and Market/FX; acceptance must compare batch atomicity, audit durability, rollback and replay for each path; (2) legacy Forecast still reads NormalizedFinancialFact/FinancialPeriod/ReportVersion while canonical Forecast and KPI use separate canonical readers; consumer cutover is not proven; (3) template and Company services flush without owning commit, so application caller/transaction boundary must be identified; (4) Share UI menu hook is not proof of registered/production-reachable UI; (5) seed and audit/recovery scripts are operational DB access paths but are not necessarily production callers.
- **Inventory coverage statement:** This increment directly inspected a targeted subset of production modules and identified direct ORM callsites in the named files. It does not claim that all 217 Python files, dynamic imports, reflection, CLI entrypoints, tests or runtime callgraphs have been exhaustively classified. The remaining files must be classified explicitly as runtime DB caller, migration/bootstrap, script/preflight, test/fixture, pure transform/engine, or unresolved.
- **Source blob identities:** companies service `0596dcae26440d4320098670abff75161ea34cdd`; fiscal calendar `4f73aa30ae91c82f6e1ac658318b56a3a2409c3e`; canonical writer `37f5272b1e301823d9e2011880e40597af7570e7`; admission `a1f2d02fcc296c7de83975e42f6b7348462febe2`; approval catalog `da550b02ff5743366c7e7360dc6c3a41c1ebffdb`; share history `9b6aa1b269118a4d8a8818091b0ff0de5a88911c`; template repository `30159ccfb5931fadbbb09c8c6ac5f2df335863ba`; template lifecycle `9722a858791cdb6d98c750f1a3cea7b985b7602a`; legacy Forecast queries `da90d76270bcac4aca516227b83c2ae8d7b58ae1`; canonical Forecast queries `b019b67f29ce674a652d0ae7fae10000642d70e3`; canonical Forecast adapter `b446dbc90e4af458d4a427398ef0f0709fe91aa3`; Market queries `bc3d328dea070ec67f61f9e27822c858cf4e2d3`; Market ingestion `8bc88b4cf98b720743ce1f1fc9d67b9e5f17ce78`; legacy ingestion `1ad69b9ddaaffe37850b2975e214a74954ff8162`; seed `4d9275be8acb38f2dbb81f4b1921160bb5c6e895`.
- **Disposition:** Advances Task 001's read/write and consumer mapping evidence; does not close the all-217-file inventory or any Task 001 acceptance checkbox.
- **Verification boundary:** Static GitHub source inspection only. No DB opened, no SQL/ORM/migration executed, no tests run and no schema or application code changed.


## DB-WL-028 — Task 001 current-state gap register (severity, impact and dependencies) (2026-12-12)

- **Task:** 001 / Batch A; explicit gap register against the source-level evidence gathered in DB-WL-022 through DB-WL-027.
- **Scope and confidence:** The items below are source-evidenced gaps or unverified acceptance conditions. They are not assertions that a deployed database is corrupt, that a production path is active, or that an observed code path has failed at runtime.

| ID | Gap / evidence | Severity | Impact | Dependency / closure evidence |
|---|---|---|---|---|
| G-001 | Legacy Report/ReportVersion/RawFinancialFact ingestion and CanonicalReport/CanonicalReportVersion/CanonicalFinancialFact writer coexist; legacy Forecast reader and canonical Forecast/KPI readers are separate. Evidence: DB-WL-022, DB-WL-026, DB-WL-027. | **High** | Consumer results can be sourced from different persistence contracts; full cutover, equivalence and deprecation boundary are not proven. | Depends on Task 004 versioning, Task 008 temporal contract, Task 010 ingestion atomicity and Task 026 canonical pipeline. Close with complete caller map, explicit supported reader ownership and owner-approved cutover evidence. |
| G-002 | Legacy ingestion has multiple commit/rollback sites; canonical writer and Market writer have distinct commit/audit flows; FX parser facades differ before entering audited core. Evidence: DB-WL-023, DB-WL-027. | **High** | Atomicity, failure audit durability, retry and replay guarantees cannot be treated as uniform across feeds. | Depends on Task 009 feed identity and Task 010 atomic ingestion; close with per-path transaction state diagrams plus owner-run success/failure/rollback/replay/concurrency tests (Task 017/019/035). |
| G-003 | Exact model↔DDL parity remains incomplete, especially FK ondelete/onupdate, CHECK expressions, partial-index predicates, migration-only indexes and SQLite trigger bodies. Evidence: DB-WL-024, DB-WL-025. | **High** | ORM metadata alone cannot establish physical enforcement or clean/legacy lineage equivalence. | Depends on immutable model/migration source identities for both lineages; close with normalized per-table matrix and migration-by-migration DDL/trigger crosswalk, followed by owner evidence for each supported DB. |
| G-004 | Migration v10/v12/v13/v16 use explicit SQLite-only paths and v17 performs a template-scope rebuild. Evidence: DB-WL-025. | **High** | Other SQL dialects or unsupported baselines cannot be presumed migratable; rebuild/preflight behavior is compatibility-sensitive. | Depends on declared supported dialect/baselines and Task 011/012 migration approval. Close with owner decision on supported platform plus tested upgrade/recovery evidence for each supported lineage. |
| G-005 | Company/fiscal-calendar/template/share service methods flush but do not own the final commit in inspected paths; application-level transaction callers are not fully traced. Evidence: DB-WL-026, DB-WL-027. | **Medium** | Transaction ownership and failure handling may depend on callers not yet fully inventoried. | Depends on full callsite/entrypoint inventory; close with call graph to every UI/CLI/service caller and tests of caller-managed commit/rollback. |
| G-006 | Share History UI exposes a menu-registration hook, while its own module says no application shell/navigation builder exists yet. Evidence: DB-WL-026. | **Medium** | Feature implementation is not equivalent to application registration or user-reachable operation. | Depends on UI entrypoint/host integration inventory and owner product decision; close with registered navigation and an owner-verified application workflow, or classify as non-runtime utility. |
| G-007 | Direct caller review covers named production paths but not all 217 Python files, dynamic imports, reflection, CLI dispatch or runtime reachability. Evidence: DB-WL-026, DB-WL-027. | **High** | An unreviewed path may still read/write legacy or canonical entities; absence from the targeted list is not evidence of absence. | Close by classifying all 217 files into runtime caller, migration/bootstrap, script/preflight, test/fixture, pure transform/engine or unresolved; trace all DB imports and dynamic entrypoints. |
| G-008 | **RESOLVED 2026-12-13:** the two previously unlinked PARTIAL workstreams are registered as Task 036/DB-IMPL-001 and Task 037/DB-IMPL-003 from Master Packet §§9.45–§9.50. | **Closed** | All 38 Task identities reconcile; 12 DONE / 26 PARTIAL / 0 OPEN remains unchanged. | W0 closed; Master Packet, Task Checklist, Wave Plan, W7/W8 reports and current-state summary updated. |
| G-009 | No installed-database schema version, migration history, FK pragma, integrity result or data snapshot was examined. | **High / acceptance-blocking** | Source-level model/DDL review cannot satisfy any acceptance condition that requires physical schema or environment-specific evidence. | Depends on authorized owner-provided inventory artifact with path/size/hash/snapshot time and per-environment schema/migration/integrity evidence (Task 005). Assistant does not open or mutate operational DBs. |
| G-010 | No owner-run regression output was supplied or executed in this review. | **High / acceptance-blocking where test evidence is required** | Static inspection cannot prove DB constraint behavior, migration success, concurrency safety, rollback or end-to-end ingestion. | Depends on Task 017/019/035 owner-run tests and exact command/output tied to code revision and environment. |

- **Disposition:** The gap register now records impact, severity and closure dependency for the source-evidenced Task 001 findings. It is not a waiver of any open acceptance criterion and does not change official Task status.
- **Remaining Task 001 closure sequence:** (1) exhaustive 217-file classification and callsite graph; (2) exact per-table model declaration matrix; (3) full two-lineage migration DDL/trigger crosswalk; (4) owner-provided per-environment schema inventory if required; (5) Task 036/037 identity reconciliation — **CLOSED in W0 on 2026-12-13**; (6) only then assess each of the four Task 001 acceptance bullets independently.
- **Verification boundary:** GitHub source and plan/log documents only. No installed DB was opened, no migration/query/test executed, no operational data accessed and no code/schema changed.


## DB-WL-029 — Explicit Python script-path classification: database audits, migration/recovery utilities and seed/preflight (2026-12-12)

- **Task:** 001 / Batch A; first bounded tranche of the 217-file `src/**/*.py` source inventory. This entry classifies all 23 files under `src/scripts/` by their source-visible role; it does not claim the remaining 194 files have been reviewed.
- **Inventory basis:** Recursive Git tree for `master` returned 217 Python blobs under `src/` (tree response was not truncated). Each of the 23 script files below was fetched from the repository and inspected for imports, entrypoint, database connection mode, mutation calls and stated purpose.
- **Read-only DB audit utilities (8):**
  - `audit_historical_v9_recovery_candidate.py` — standalone SQLite read-only audit; inspects schema objects, indexes, triggers and integrity.
  - `audit_legacy_numeric_storage.py` — SQLite read-only numeric-column/raw-fact inspection.
  - `audit_legacy_raw_fact_links.py` — SQLite read-only raw-fact linkage audit.
  - `audit_legacy_raw_fact_provenance.py` — SQLite read-only provenance audit.
  - `audit_migration_9_column_usage.py` — SQLite read-only column-use inspection.
  - `audit_migration_9_database_state.py` — SQLite read-only migration/schema state audit; imports a model for source metadata but uses sqlite3 for inspection.
  - `audit_normalized_derived_fact_links.py` — SQLite read-only normalized/derived linkage audit.
  - `inspect_legacy_fractional_fact_semantics.py` — SQLite read-only semantic inspection of selected legacy facts.
- **Read-only configured-schema / source probes (3):**
  - `inspect_database_migration_state.py` — statically reads configured SQLite URL and opens an existing file read-only; does not import the application or MigrationRunner.
  - `compare_database_schema_v1_v8.py` — reads configured SQLite DB read-only and compares against frozen historical schema; builds expected schema in memory.
  - `audit_migration_9_source.py` — Git/subprocess source-history inspection; no database connection observed.
- **Non-DB input/preflight utilities (3):**
  - `audit_codal_fiscal_year_metadata.py` — CODAL HTTP metadata probe; docstring explicitly says no DB access.
  - `excel_reader_feature_spike.py` — synthetic workbook/library capability spike; temporary workbook and stdout report, not a pytest module or runtime ingestion path.
  - `excel_template_annotation_audit.py` — template-authoring workbook audit through Excel Reader; not runtime report extraction.
  - `market_fx_preflight.py` — Market/FX artifact preflight; CLI explicitly documents no DB access.
- **Schema/migration bootstrap and execution (2):**
  - `init_db.py` — imports model modules and calls `Base.metadata.create_all(bind=engine)`; this is a schema-creation entrypoint, not proof that it has been run against any installed DB.
  - `migrate_db.py` — calls `MigrationRunner(engine).upgrade()`; explicit migration execution entrypoint, not proof of migration success or current schema state.
- **Recovery, cleanup and staging mutation utilities (5):**
  - `cleanup_incomplete_migration_9.py` — dry-run by default; `--apply` creates a backup, then transactionally drops two columns and deletes the version-9 ledger row after fail-closed preconditions. Destructive-capable utility; not executed in this review.
  - `recover_historical_v9_database.py` — preflight-only by default; `--apply` copies a protected working DB to an external candidate and applies migrations 10–13 to that candidate, with source/backup immutability checks. Not executed.
  - `restore_audited_recovery_candidate.py` — promotes a hash-pinned candidate over the main DB using a staged atomic replacement, with safety copy and rollback logic. This is a destructive-capable operational restore script; not executed.
  - `run_staging_migrations_9_11.py` and `run_staging_migrations_9_12.py` — owner-run rehearsals that apply migrations to a new staging copy and verify source/backup hashes and retained data. They are staging mutation tools, not runtime callers; not executed here.
- **Seed/data utility (1):**
  - `seed_data.py` — opens `SessionLocal`, inserts/ensures Industry and FinancialMetric seed records, and has explicit commit/rollback; script path, not evidence of production invocation.
- **Classification totals for this tranche:** 8 read-only DB audits; 3 read-only schema/source probes; 4 non-DB probes/preflights (including CODAL, Excel spike, template annotation and Market/FX); 2 schema/migration entrypoints; 5 recovery/cleanup/staging mutation utilities; 1 seed utility. The groups total 23 files. The script paths therefore include DB readers and owner-invoked mutation tools, but are not to be counted as ordinary application service callers.
- **Task 001 implications:** This tranche sharpens G-007 by separating script/operational access from application runtime. It also identifies explicit high-impact mutation entrypoints that must remain owner-controlled. It does not establish whether any script has been invoked in a target environment, nor does it establish installed schema state.
- **Source blob identities:** `audit_codal_fiscal_year_metadata.py` `5d27d65da100880e54acfb1779be4b3e66a84cac`; `audit_historical_v9_recovery_candidate.py` `36315cbb347158d25dab48bed13bb2121145a780`; `audit_legacy_numeric_storage.py` `7b7cd446fbe37a2142768c543904dbe833730573`; `audit_legacy_raw_fact_links.py` `3506e3913eda82a9b45c63aa38cd4db6d526aa2d`; `audit_legacy_raw_fact_provenance.py` `f1fe1c20e0a3689cd3f308b3bad81cb97c026488`; `audit_migration_9_column_usage.py` `6623b27d2a6f216bec00f05c2d48b0524f8cebd0`; `audit_migration_9_database_state.py` `6200a0adba0684daf54abf56292145947f96c20c`; `audit_migration_9_source.py` `ce8e34b108c67cbc569a0f2ac71b85f83a7cffec`; `audit_normalized_derived_fact_links.py` `9c4fcc0bb91b5e740afbff9ad947065988a1a062`; `cleanup_incomplete_migration_9.py` `9931c924ccd6a3dd4dff62e1971a4bb784454f28`; `compare_database_schema_v1_v8.py` `5de1a4ccfc61542f9f95ed09eb97ab5ddb80c66c`; `excel_reader_feature_spike.py` `d7411e6fb0ae671779bbca223e38f16ba75d26bf`; `excel_template_annotation_audit.py` `19b553724001e3f3b2d66bb0d4ee6d62497cd54d`; `init_db.py` `60786c1f2059e005089ca42e112f070f47ff4d94`; `inspect_database_migration_state.py` `c6cc0ff6d2a45e46174c104a9dc797d52a7cb3f8`; `inspect_legacy_fractional_fact_semantics.py` `1a763283175fe71e76a34a5a250dfe7b55f9676a`; `market_fx_preflight.py` `c49f834b7ce82adc2573c46dc8698c3e11940cda`; `migrate_db.py` `563aa7ab9b40d9beae7ae452bd63b6a0d9ec4524`; `recover_historical_v9_database.py` `6544d2f9ea159f5a0f7ab049e8170c1225030757`; `restore_audited_recovery_candidate.py` `5fa272c1d22ae98284af93bdf00f4b6e28ebcc61`; `run_staging_migrations_9_11.py` `0e8f6a1dbb9f85d56948b740b22a6260824b3bc7`; `run_staging_migrations_9_12.py` `62f1fc580649379ae130fa237426005a76757cf3`; `seed_data.py` `4d9275be8acb38f2dbb81f4b1921160bb5c6e895`.
- **Disposition:** Adds an explicit 23-file script classification tranche to Task 001 evidence; no Task status or acceptance checkbox is changed.
- **Verification boundary:** GitHub source inspection only. No local/installed DB opened, no script or migration executed, no test run, and no schema/data changed by this review.


## DB-WL-030 — Ingestion common-layer persistence and pure-helper classification (2026-12-12)

- **Task:** 001 / Batch A; explicit classification of all 8 Python files in `src/ingestion/common/`.
- **DB-bound read/write helpers (3):**
  - `atomic.py` — SQLAlchemy Session helper for Market/FX audit boundaries. `create_started_run` rejects caller-pending changes, rolls back before creating STARTED, flushes and commits the run; on failure it rolls back and attempts a separately committed FAILED audit row. `finish_failed_run` also starts from rollback and owns audit persistence. This helper is not a passive utility: it imposes transaction ownership and commit/rollback semantics.
  - `run_tracker.py` — legacy/general IngestionRun helper. `start_run` adds and flushes without commit; `complete_run` mutates the passed row; `fail_run` creates a FAILED row and commits. Its transaction behavior differs from `atomic.py`.
  - `identity.py` — SQLAlchemy Session query helpers for FXRate and MarketDaily identity lookups; read-only query boundary, no commit/write observed.
- **Pure contract/transform helpers (5):**
  - `financial_numbers.py` — strict locale-aware financial token parsing to Decimal; no DB/session dependency observed.
  - `idempotency.py` — documents domain-specific identity keys; explicitly says lookups are implemented in `identity.py`; no DB access.
  - `parsing.py` — source-string/Jalali validation and Decimal parsing composition; no DB/session dependency.
  - `sha256.py` — shared SHA-256 normalization/validation; no DB/session dependency.
  - `validation.py` — shared FX rate type/value validation; no DB/session dependency.
- **Task 001 implications:** This tranche provides direct source evidence for G-002: the shared ingestion layer itself contains more than one audit/transaction policy. In particular, Market/FX atomic helpers can commit a STARTED audit record independently, whereas the general run tracker exposes a flush-only start and a commit-owning FAILED path. Callers must be traced before claiming end-to-end atomicity or uniform failure durability. The identity helper is a read-only DB caller; the remaining five files are pure support logic.
- **Source blob identities:** `atomic.py` `2664a3e6219e469547c55bb2a9a210de907c361e`; `financial_numbers.py` `98086b7edbb9f7319fe7a2c7243c26710d112dea`; `idempotency.py` `2120e76af139c574eea128d111375709fda71c71`; `identity.py` `ba2c7118a22881188a4d7efe0f689515f9af0136`; `parsing.py` `f29bc58b0f2fc3074b221de65ef1f6c4b3e99148`; `run_tracker.py` `964397a8569ab7e7a24544fbc8f639cd7b554abb`; `sha256.py` `2e434dfd0a28580f7040f897072587c630a8a974`; `validation.py` `dc4ff368aeb3d98b6ceca3eafe113a1c1e387930`.
- **Disposition:** Advances the explicit source classification and sharpens the ingestion transaction-boundary comparison; does not close G-002 or any Task 001 acceptance checkbox.
- **Verification boundary:** GitHub source inspection only. No DB, script, migration or test was executed; no code/schema/data changed.


## DB-WL-031 — Excel ingestion observation, matching and approval-gate boundary classification (2026-12-12)

- **Task:** 001 / Batch A; explicit classification of 8 Excel ingestion modules fetched from `master`.
- **Transient source/transform boundary (6):**
  - `reader.py` — read-only XLSX literal observation; module explicitly rejects unsupported/formula cells and does not persist observations.
  - `dto.py` — immutable transient source-observation DTOs; not ORM/persistence models.
  - `canonical_input.py` — pure fail-closed construction of transient canonical input candidates from approved observations; no DB/session dependency observed.
  - `period_assignment.py` — transient coordinate-to-period assignment using caller-supplied evidence; no DB/session dependency observed.
  - `deterministic_matcher.py` — pure structural matching for explicitly versioned/approved templates; no DB/session dependency observed.
  - `report_types.py` — controlled report-type constants shared with runtime layers and migration trigger/table contract; no DB/session dependency.
- **Adapter orchestration (1):**
  - `adapter.py` — connects Reader, approved-template matcher, candidate builder and optional admission callback; module states no persistence/logging. It accepts an injected template session/repository boundary and verifies repository/session identity, so its collaborators—not this adapter—own catalog reads or persistence.
- **DB-bound approval read boundary (1):**  - `approval_gate.py` — injected SQLAlchemy session factory; opens a short session/transaction and calls `resolve_plan_approvals` to read the canonical approval catalog. It explicitly does not persist data and owns no long-lived session.
- **Task 001 implications:** The Excel path separates observation/DTO/structural matching/transient candidate creation from approval lookup and later persistence. These files alone do not prove the complete path is production reachable or that a workbook has been accepted end-to-end. The approval gate is a DB read caller; the remaining seven modules are non-persisting runtime components/contracts.
- **Source blob identities:** `adapter.py` `de2f4320484738855f4b61b27a198810594977f2`; `approval_gate.py` `0785f600eb4c798ff13c76cc7daeb52f8735f4a0`; `canonical_input.py` `431b3ad69415ce4ef397ec7ca46e5620ed87b9f1`; `deterministic_matcher.py` `96d6fc1a63471654116cf649256afcb83b5788b1`; `dto.py` `179243dcade1dc1693f63f9ad879e80da3801263`; `period_assignment.py` `74d53fae227e953e252dc9d98b4c1155584b0b34`; `reader.py` `25c5418050afec8e96492fea13c6d9f5120b7d26`; `report_types.py` `a1816359d0f482475d742f7357e65e63068d18c4`.
- **Disposition:** Adds an explicit Excel source/transform/approval classification tranche; no Task status or acceptance checkbox changes.
- **Verification boundary:** GitHub source inspection only. No workbook processed, DB opened, script/migration/test executed, or code/schema/data changed.


## DB-WL-032 — CODAL, FX and Market adapter/query/persistence classification (2026-12-12)

- **Task:** 001 / Batch A; explicit classification of 8 feed modules.
- **Persistence entrypoints / writers (3):**
  - `codal/ingestion.py` — Session-accepting, format-neutral facade that delegates to `src.ingestion.service.ingest_codal_report`; persistence therefore occurs in the legacy core service, not in the facade itself.
  - `fx/ingestion.py` — Session-accepting XLSX facade; invokes the FX adapter/parser and passes resulting inputs to `ingest_fx_rates` in the core service. Parser failure may precede the core audited ingestion boundary; do not assume every parser error creates an IngestionRun.
  - `market/ingestion.py` — DB-owning MarketDaily writer. Resolves Company identities, creates audit run through `common.atomic`, queries existing MarketDaily identity, stages rows, and has explicit rollback/FAILED handling and final flush/commit.
- **DB read/query helper (1):**
  - `market/queries.py` — SQLAlchemy Session read-side selection for MarketDaily; iterates selected rows, no persistence/commit observed.
- **Non-persisting feed adapters/validators (4):**
  - `fx/adapter.py` — read-only workbook parser producing FX input DTOs with Jalali/source-cell metadata; no Session or persistence.
  - `fx/validator.py` — pure FX input validation; no Session or persistence.
  - `market/adapter.py` — CSV/OHLC parser producing typed observations; no Session or persistence.
  - `codal/numbers.py` — Persian/Arabic-Indic digit normalization; no DB dependency.
- **Task 001 implications:** The feed boundary has distinct orchestration layers: adapters parse, facades route to a core service, and only the core writer owns DB persistence. FX parser invocation occurs before core writer entry in the XLSX facade, so the audited failure contract needs explicit parser-failure coverage. Market writer is a DB-owning caller and uses the separate atomic audit helper documented in DB-WL-030. This supports G-001/G-002/G-007 but does not prove actual feed acceptance or runtime reachability.
- **Source blob identities:** `codal/ingestion.py` `07c5f531e101c39e2423420f06c0f5b19fb155f5`; `codal/numbers.py` `9ed7d1cebdee3a4d8ea2606016d582d9058e3d9e`; `fx/adapter.py` `d22a1f0422a7ab820ab2d71fe32f0857f24cab75`; `fx/ingestion.py` `0d7511669900b7e61f960c9be8f82e168e5d0c0c`; `fx/validator.py` `795d09d533f47997d9d054f4b1a234519974710a`; `market/adapter.py` `ddb745ba13820017770fbe75a550dac01e1fc4c4`; `market/ingestion.py` `8bc88b4cf98b720743ce1f1fc9d67b9e5f17ce78`; `market/queries.py` `bc3d328dea070ec67f61f9e27822c858cf4e2d3c`.
- **Disposition:** Adds eight feed modules to the explicit file classification; no Task status or acceptance checkbox changes.
- **Verification boundary:** GitHub source inspection only. No feed artifact parsed, DB opened, migration/test/script executed, or code/schema/data changed.


## DB-WL-033 — Desktop UI entrypoint, direct DB callers and preflight pure-logic classification (2026-12-12)

- **Task:** 001 / Batch A; explicit classification of 8 UI/preflight modules.
- **UI entrypoint and application shell (2):**
  - `ui/__main__.py` — `python -m src.ui` entrypoint delegates to `src.ui.application.main`.
  - `ui/application.py` — Tkinter shell registers Company Registration, Company Fiscal Calendar and Share History menu actions. Its docstring explicitly leaves DB lifecycle to operational responsibility and does not initialize/migrate/seed the DB.
- **Direct UI DB callers (2 newly inspected; Share History caller previously mapped in DB-WL-026):**
  - `ui/company_fiscal_calendar.py` — injects `SessionLocal` by default; performs Company/calendar reads and invokes fiscal-calendar service; explicitly commits or rolls back the caller transaction.
  - `ui/company_registration.py` — injects `SessionLocal`; reads Industry choices and invokes company registration; explicitly commits or rolls back the transaction.
  - `ui/share_history.py` — previously classified in DB-WL-026 as a direct SessionLocal caller for Company, CanonicalShareObservation and CompanySoftwareLifecycle reads/writes; this UI component is also registered by the now-confirmed application shell.
- **Preflight/validation-only modules (4):**
  - `preflight/market_fx.py` — validates Market/FX artifacts and composes the FX workbook parser; no DB/session access observed.
  - `preflight/recovery_artifact_schemas_v1.py` — closed-world structural validation of recovery artifact schema; its module contract explicitly excludes SQLite inspection and recovery authorization.
  - `preflight/recovery_artifacts.py` — deterministic, side-effect-free parsing primitives; module explicitly excludes paths, databases, backups, sockets, subprocesses and clock access.
  - `preflight/__init__.py` — package marker for read-only artifact preflight; no DB behavior.
- **Correction to DB-WL-028 G-006:** Source review now confirms an application shell exists at `src/ui/application.py`, its menu builder registers the Share History action, and `src/ui/__main__.py` exposes the shell entrypoint. Therefore the earlier statement that the module itself says no shell/navigation builder exists is not a valid current gap. G-006 is narrowed: **source-level registration is present**, but actual UI launch, user reachability and end-to-end workflow remain unverified because no application was run and no owner workflow evidence was supplied. This is a correction of evidence, not proof of production deployment.
- **Task 001 implications:** The UI is not merely an isolated menu hook: a source-visible shell and entrypoint register three DB-backed screens. The UI itself owns some caller transactions, which resolves part of G-005 for these two screens; other flush-only service callers remain to be traced. Preflight recovery modules are pure validation logic, not live DB access.
- **Source blob identities:** `ui/__main__.py` `d1b87db5cd0c350ecf234fdf01f5cf8026dfa6bd`; `ui/application.py` `ffba07b9e51c1474c99c5af343fdf9eb1634d9e6`; `ui/company_fiscal_calendar.py` `9fb4213957f426a63cbfeda1c72126fe7995c514`; `ui/company_registration.py` `5fdc14c1e7644115d34156b0c9ce04999b40d36f`; `preflight/market_fx.py` `d90ea22268428e99345d5a5193f195c06f905977`; `preflight/recovery_artifact_schemas_v1.py` `9d2b331e4ad8a4826950c10767eecf174a7008c6`; `preflight/recovery_artifacts.py` `8632d375890155bf6ca18f578d31a7d9084606b3`; `preflight/__init__.py` `275a19ca2197498540a4f6c81bee78812e00a28b`.
- **Disposition:** Adds eight modules and corrects G-006 to reflect the actual source tree; Task 001 remains open because physical DB evidence, exhaustive caller inventory, full model/DDL crosswalk and owner acceptance evidence remain incomplete.
- **Verification boundary:** GitHub source inspection only. No UI launched, DB opened, preflight executed, migration/test run, or code/schema/data changed.


## DB-WL-034 — Complete ingestion-package Python source classification (2026-12-12)

- **Task:** 001 / Batch A; closes the source-file classification pass for the complete `src/ingestion/` subtree as enumerated by the recursive Git tree.
- **Inventory reconciliation:** The subtree contains 39 Python files. The prior DB-WL-030/031/032 entries classified the common helpers, Excel reader/DTO/matcher/admission support, and CODAL/FX/Market feed adapters and query modules. This entry classifies the remaining 15 files; together the entries cover all 39 paths, including six package initializers.
- **Canonical approval/admission/writer (3):**
  - `approval_catalog.py` — Session-injected, read-only exact-scope lookup of `CanonicalApproval`; no mutation/commit observed.
  - `canonical_admission.py` — explicitly pure, all-or-nothing admission and persistence-plan preparation; no SQLAlchemy/session dependency.
  - `canonical_writer.py` — owns a session from injected `sessionmaker` and wraps the write in `with session.begin()`; rechecks approval/identity/catalog state in-transaction, writes canonical report/version/period/dimension/fact/provenance and ingestion audit state, and does not write legacy normalized tables. It is a separate transaction owner from the caller-session legacy service.
- **Template catalog/lifecycle/repository (3):**
  - `excel/template_catalog.py` — pure fail-closed runtime template-scope resolver; explicitly does not persist or approve catalog definitions.
  - `excel/template_repository.py` — Session-injected SQLAlchemy repository for BANK template catalog; all writes participate in caller transaction and it never commits; performs explicit flushes.
  - `excel/template_lifecycle.py` — Session-injected lifecycle service over the repository/approval boundary; updates template version lifecycle and flushes, leaving commit to caller.
- **Legacy core service and Market validator (2):**
  - `service.py` — caller-Session legacy CODAL and FX persistence plus Market facade. CODAL path creates/updates IngestionRun, Report, ReportVersion and RawFinancialFact with multiple explicit commit/rollback branches; FX path delegates to shared identity/audit helpers and commits staged records; this remains distinct from canonical writer semantics. Market function delegates to the Market-specific writer.
  - `market/validator.py` — pure OHLC consistency validation; no DB/session dependency.
- **Share-history writer (1):**
  - `share_history.py` — Session-injected service for CanonicalShareObservation and CompanySoftwareLifecycle. It validates Company/lifecycle/Jalali identity, queries current/superseded observations, adds and flushes; caller owns commit. IntegrityError path explicitly rolls back and raises a stable conflict error. Software-use-start updates also flush without committing.
- **Package initializers/public API surfaces (6):**
  - `ingestion/__init__.py` — re-exports stable legacy ingestion DTOs and persistence entrypoints; not a separate persistence implementation.
  - `codal/__init__.py` — re-exports CODAL persistence facade.
  - `common/__init__.py` — re-exports parse/validation helpers and DB identity lookups.
  - `excel/__init__.py` — re-exports transient Excel observation DTOs and Reader API.
  - `fx/__init__.py` — re-exports FX adapter and persistence entrypoints.
  - `market/__init__.py` — re-exports OHLC adapter, writer and Market read-query API.
- **Cross-cutting transaction finding:** The ingestion subtree contains at least four distinct transaction ownership patterns: (1) legacy caller-Session services with internal commit/rollback branches; (2) canonical writer with an internally owned session and transaction context; (3) caller-owned repositories/services that flush but never commit (template repository/lifecycle and share history); and (4) common Market/FX audit helpers that independently commit STARTED/FAILED audit records. This is not yet a unified ingestion transaction contract and reinforces G-002. Caller boundaries differ by UI/service entrypoint and must be traced before making end-to-end atomicity claims.
- **Task 001 implications:** The 39-file ingestion subtree is now explicitly source-classified, reducing the G-007 inventory gap for this subtree. It does not resolve legacy/canonical coexistence, transaction policy divergence, full 217-file classification, model-to-DDL reconciliation, installed-schema evidence or owner-run acceptance tests. No Task status or acceptance checkbox changes.
- **Source blob identities:** `approval_catalog.py` `da550b02ff5743366c7e7360dc6c3a41c1ebffdb`; `canonical_admission.py` `a1f2d02fcc296c7de83975e42f6b7348462febe2`; `canonical_writer.py` `37f5272b1e301823d9e2011880e40597af7570e7`; `excel/template_catalog.py` `bf383f69387e911eb24ac0aeda5c25dbf3c50bf3`; `excel/template_lifecycle.py` `9722a858791cdb6d98c750f1a3cea7b985b7602a`; `excel/template_repository.py` `30159ccfb5931fadbbb09c8c6ac5f2df335863ba`; `market/validator.py` `0a14c757b688e36741a96aa38f5167d1d10b85d3`; `service.py` `1ad69b9ddaaffe37850b2975e214a74954ff8162`; `ingestion/__init__.py` `ec80c8801c38b6c5a954f4975689467b7975ac27`; `codal/__init__.py` `30b0b7b39819359bd7da822ead6afb0a4033d506`; `common/__init__.py` `82e806bf53cacec28650e0d8ac50412b5b71cf89`; `excel/__init__.py` `e5c8b5bc92fc2a9bccc4799910a186468e631182`; `fx/__init__.py` `859de010d2b27cfd310d3c2fcd154162ff4f0ae6`; `market/__init__.py` `78d4583308a4918629ac1c8645f0f99375123cb5`; `share_history.py` `9b6aa1b269118a4d8a8818091b0ff0de5a88911c`.
- **Disposition:** Explicit classification of all 39 `src/ingestion/` Python files is complete across DB-WL-030/031/032/034. No Task status or acceptance checkbox changes.
- **Verification boundary:** GitHub source inspection only. No DB opened, ingestion invoked, workbook processed, migration/test/UI executed, or code/schema/data changed.


## DB-WL-035 — Company/core/decision/evaluation service-boundary classification (2026-12-12)

- **Task:** 001 / Batch A; explicit classification of 16 Python modules outside ingestion.
- **Company configuration (3):**
  - `companies/fiscal_calendar_service.py` — Session-injected DB service; reads Company/Industry/identity/approval state, creates or updates canonical fiscal-calendar/approval records and flushes. Explicitly caller-transaction-owned; no commit.
  - `companies/service.py` — Session-injected onboarding service; creates Company, identity binding and approval records and delegates fiscal-calendar configuration; flushes but leaves commit to caller.
  - `companies/fiscal_year.py` — pure deterministic Jalali fiscal-year interval calculation; no DB dependency.
- **Core infrastructure/policy (4):**
  - `core/database.py` — declares SQLite engine URL, connect-time foreign-key PRAGMA, declarative Base and SessionLocal. This is configuration source only; it does not establish that a DB file exists or any schema is installed.
  - `core/financial_value_policy.py` — pure versioned value-type/conversion-policy mapping.
  - `core/jalali.py` — shared Jalali date validation/arithmetic and UTC/timezone helpers; no DB dependency.
  - `core/point_in_time.py` — Session-injected read helper selecting ReportVersion by publication/availability cutoff; no persistence observed.
- **Decision layer (5):**
  - `decision/__init__.py` — package re-exports schemas, rules, engine and service.
  - `decision/engine.py`, `decision/rules.py`, `decision/schema.py` — pure analytical decision integration, classification rules and result contract; no SQLAlchemy/session access.
  - `decision/service.py` — Session-injected orchestration that composes upstream Forecast, Fundamental Score, Market Signal and Valuation inputs into Stage 9; no direct DB write/commit observed.
- **Evaluation layer (4):**
  - `evaluation/__init__.py` — deliberately exports no legacy evaluation API; documents authorized P18–P21 modules.
  - `evaluation/aggregate.py` — computes evaluation metrics and baseline comparisons from caller-supplied observations/values; no DB dependency observed.
  - `evaluation/artifact.py` — constructs versioned evaluation artifact identity/provenance carriers; no DB persistence observed.
  - `evaluation/metrics.py` — pure statistical metric/regime helpers; no DB dependency observed.
- **Task 001 implications:** This tranche identifies the company setup transaction owner as the UI/caller, consistent with DB-WL-033; the core DB module defines SQLite configuration but is not runtime-state evidence. Decision and evaluation code are consumers/computational layers, not persistence owners. The PIT helper is a direct DB read boundary. This reduces ambiguity in the non-ingestion source inventory but does not establish downstream end-to-end behavior.
- **Source blob identities:** `companies/fiscal_calendar_service.py` `4f73aa30ae91c82f6e1ac658318b56a3a2409c3e`; `companies/fiscal_year.py` `da88d04bfb2de9ba9eb42263c47a1522ee37f4f8`; `companies/service.py` `0596dcae26440d4320098670abff75161ea34cdd`; `core/database.py` `ef9cd838ffabb55195abc45158388d3da9d5dff5`; `core/financial_value_policy.py` `c5110076e69430b034e089a85e0826f8d0673ee2`; `core/jalali.py` `d9d88c9a000dbc4644f578d3b9bcd79995dea8be`; `core/point_in_time.py` `d41af8d76d485d644d04d5fbf6ebaa5db8383938`; `decision/__init__.py` `ae96300acadd1317f02a581cb840cb335d29db3f`; `decision/engine.py` `b15bb1ff0f030b0547b105893d500aac704ec688`; `decision/rules.py` `af7e3df2d0820828429ad47537f78cf03bf66738`; `decision/schema.py` `4aeade3e8c16218535e1dce7c00a818fcabb2b76`; `decision/service.py` `23bbe59760a9f84885224bef24200ef1252e4974`; `evaluation/__init__.py` `e0d5e03b8632449db8c15ef19ef9021d34de4caf`; `evaluation/aggregate.py` `0a4d4505f556e90ad7f7501e5aded9b68404750b`; `evaluation/artifact.py` `0d23e8231915fd4e1377675d6db557cf31c7923b`; `evaluation/metrics.py` `cc9b5c4cb8e523ac51ac3ed926fc7ae2088df46f`.
- **Disposition:** Adds 16 modules to the explicit source classification. Task 001 remains open; no status or acceptance checkbox changes.
- **Verification boundary:** GitHub source inspection only. No DB opened, UI launched, analytics executed, migration/test run, or code/schema/data changed.


## DB-WL-036 — Evaluation pipeline and Forecast/KPI read-boundary classification (2026-12-12)

- **Task:** 001 / Batch A; explicit classification of 16 modules across Evaluation, Forecast and KPI.
- **Evaluation completion (4):**
  - `evaluation/observation.py` — constructs immutable evaluation observation carriers and first-known-outcome/PIT-safe binding logic; no DB/session dependency.
  - `evaluation/pipeline.py` — composes authorized observation, aggregation and reliability layers from caller-supplied data; no DB/session dependency observed.
  - `evaluation/reliability.py` — fail-closed reliability/calibration governance and OOS boundary; no DB persistence.
  - `evaluation/schema.py` — result/provenance dataclasses and selection contract; no DB dependency.
- **Forecast package and computation (5):**
  - `forecast/__init__.py` — re-exports Stage 5 schema, driver, engine and service API.
  - `forecast/adapter.py` — pure Stage 4 TrendResult-to-Stage 5 context adapter; no DB dependency.
  - `forecast/builder.py` — pure weighted-average share-count builder over supplied model-shaped records; no session ownership.
  - `forecast/drivers.py` and `forecast/engine.py` — pure Stage 5 scenario/forecast computation and result construction; no DB/session dependency observed.
- **Forecast DB reads and orchestration (4):**
  - `forecast/canonical_adapter.py` — Session-injected canonical BANK bridge; reads approved metric/company identity, fiscal calendar, canonical share history and canonical facts, then builds forecast inputs; no writes/commit observed.
  - `forecast/canonical_queries.py` — Session-injected Jalali-native PIT readers for canonical share history and canonical financial facts/period/dimension data; read-only.
  - `forecast/queries.py` — Session-injected legacy Stage 1 readers for Company/Industry, FinancialMetric, NormalizedFinancialFact, FinancialPeriod, ReportVersion, ShareCountHistory and CorporateAction; read-only.
  - `forecast/service.py` — caller-Session orchestration for both forecast path composition and computation; docstring explicitly says it returns results without persistence and caller owns transaction.
- **Forecast contract (1):**
  - `forecast/schema.py` — dataclass/result/input-reference contract; no DB dependency.
- **KPI package and canonical bridge (2):**
  - `kpi/__init__.py` — public exports of KPI engines/schema/helpers.
  - `kpi/canonical_adapter.py` — Session-injected opt-in canonical BANK bridge; reads canonical forecast inputs/approved bindings and adapts them for KPI computation; no persistence observed.
- **Task 001 implications:** Forecast still has parallel legacy and canonical read paths. The canonical adapter is opt-in and its presence does not prove that the legacy path has been de-authorized or that downstream callers have migrated. Forecast service owns no transaction and writes no forecast outputs. Evaluation is computation/governance, not persistence. These observations reinforce G-001 and reduce ambiguity in the Forecast downstream caller map.
- **Source blob identities:** `evaluation/observation.py` `95b1441ab7648746b3e2aae639005fd4bdf33bae`; `evaluation/pipeline.py` `c18ab9a742c9a8ce0d8365e9bb7149de29304b18`; `evaluation/reliability.py` `29ba5ba9692d32ea27a32b53059f4401bdbf9144`; `evaluation/schema.py` `9991d5c1410de845b29a300f84e7611a8fdb748f`; `forecast/__init__.py` `7e11bbb784a5718fc7fccf94e02eafb19b3b5e7f`; `forecast/adapter.py` `1e2e80d85911435f86591434caa307497f2fd879`; `forecast/builder.py` `d2229fa0ab419fbb69b72aee3c64c005c07ee797`; `forecast/canonical_adapter.py` `b446dbc90e4af458d4a427398ef0f0709fe91aa3`; `forecast/canonical_queries.py` `b019b67f29ce674a652d0ae7fae10000642d70e3`; `forecast/drivers.py` `a95509c45046116bccb4c8d192d4855869e3bc8a`; `forecast/engine.py` `de14a46be640fb742deb4fba7829619ca97bf921`; `forecast/queries.py` `da90d76270bcac4aca516227b83c2ae8d7b58ae1`; `forecast/schema.py` `1b1d170e7da16417eb0dad63b22637a7f70948b6`; `forecast/service.py` `ef714e6f72264fe30e4d21de989bc1723225bf2b`; `kpi/__init__.py` `f1406378ed3197540137a4d5a8d9ee8e8ea3577e`; `kpi/canonical_adapter.py` `3a79c446cf93f75f479ebfe699f99c83985cc453`.
- **Disposition:** Adds 16 modules to the explicit source classification. Task 001 remains open; no status or acceptance checkbox changes.
- **Verification boundary:** GitHub source inspection only. No DB opened, forecast/evaluation/KPI computation executed, migration/test run, or code/schema/data changed.


## DB-WL-037 — Valuation, migration-source and Share History UI classification (2026-12-12)

- **Task:** 001 / Batch A; explicit classification of 10 modules (6 Valuation, 3 Migration, 1 Share History UI), including current-blob recheck of Share History UI.
- **Valuation computation/contract (5):**
  - `valuation/__init__.py` — public re-exports of valuation schema, parameters, pure model functions, engine and service.
  - `valuation/engine.py` — pure Stage 7 scenario/fair-value computation from caller-supplied forecast/benchmark evidence; no DB/session dependency observed.
  - `valuation/models.py` — pure forward P/E, fair-value, margin-of-safety and peer-median calculations.
  - `valuation/parameters.py` — versioned parameter/benchmark hierarchy and validation structures; no DB persistence.
  - `valuation/schema.py` — valuation result dataclasses; no DB dependency.
- **Valuation DB read boundary (1):**
  - `valuation/service.py` — Session-injected service reads a Jalali as-of MarketDaily price through `select_market_price_as_of`, then invokes the engine; no writes/commit observed.
- **Migration source (1):**
  - `migrations/__init__.py` — exports MigrationRunner.
  - `migrations/historical_v1_v8_schema.py` — frozen DDL snapshot tied to a historical commit; source artifact, not an executable migration or live-schema observation.
  - `migrations/runner.py` — SQLite-specific migration engine and ordered migration definitions; performs connection-level DDL/data transformations, preflights, triggers, lineage identity checks and upgrade orchestration. It is the migration implementation source, not proof any migration ran. The two migration lineages remain distinct as recorded in DB-WL-025.
- **Share History UI current-source recheck (1):**
  - `ui/share_history.py` — current branch blob `15d972ee793761e9d6a626fd01c8fe50494c8282` (the earlier DB-WL-026/033 inventory cited a prior blob). It injects SessionLocal by default, reads Company/lifecycle/CanonicalShareObservation, invokes caller-Session share-history service and explicitly commits each UI action or rolls back on failure. It is registered by `ui/application.py` per DB-WL-033. This confirms source-level UI transaction ownership for these actions; no UI execution/reachability is asserted.
- **Task 001 implications:** The Stage 7 valuation service is a read-only downstream consumer of MarketDaily, while the engine/parameter layers are computational. MigrationRunner is explicitly SQLite-only and remains a major portability/acceptance consideration. The Share History UI's current source owns commit/rollback around flush-only service calls, narrowing the transaction-owner gap for this caller.
- **Source blob identities:** `valuation/__init__.py` `9f3239b7519eadad6474efde590ec453f6a87b2b`; `valuation/engine.py` `f92c4b9a47af6e4f1b611835763223d08b4a698e`; `valuation/models.py` `b12e73d7ff6b84e35774f0f0cb51c5cf9f2f8faa`; `valuation/parameters.py` `4f96928a20d5a67cc0608b426c1eaff40efa81d6`; `valuation/schema.py` `5f2ca9166aa57b1e997f3af47875ab3ca9ba7bbb`; `valuation/service.py` `b39adb3410a194d03a7dbd713a0a91d38606d243`; `migrations/__init__.py` `25849fdad07a9931ce5796b75d37062011a69b1b`; `migrations/historical_v1_v8_schema.py` `05769654e11cf468768310bc6647323c623f29f9`; `migrations/runner.py` `aa22b39f6509f2e876cccca48c030fdfc4d2c217`; `ui/share_history.py` `15d972ee793761e9d6a626fd01c8fe50494c8282`.
- **Disposition:** Adds the listed modules to source classification; Task 001 remains open. No acceptance checkbox or Task status changes.
- **Verification boundary:** GitHub source inspection only. No migration, UI, DB, valuation computation or test executed; no schema/data/code changed.


## DB-WL-038 — Test-suite inventory and first 16 test modules classified (2026-12-12)

- **Task:** 001 / Batch A; begins explicit classification of the 70 Python test files under `src/tests/`.
- **Inventory basis:** Current recursive Git tree contains 217 Python files under `src/`: 147 non-test source files and 70 test files. The 147 non-test files have been covered by the prior source-classification tranches and earlier model/migration inventories; this entry starts the separate test evidence inventory. No test is executed as part of this source review.
- **Pure contract/unit tests (7):**
  - `test_adapter_status_contract.py` — pure adapter status vocabulary/derivation.
  - `test_canonical_ingestion_admission.py` — synthetic pure admission/DTO validation; includes a sentinel object to assert commit is not invoked.
  - `test_canonical_queries.py` — pure canonical fact carrier and standalone-quarter derivation.
  - `test_canonical_stage5_adapter.py` — pure canonical Stage 5 mapping/temporal/unit validation and mocked opt-in orchestration checks.
  - `test_canonical_stage6_adapter.py` — pure canonical Stage 6 input mapping and mocked BANK-only loader checks.
  - `test_codal_digit_normalization.py` — pure Persian/Arabic-Indic digit normalization.
  - `test_company_fiscal_year.py` — pure Jalali fiscal-year boundary calculations.
- **SQLite-backed DB/model/service tests (5):**
  - `test_approval_catalog.py` — in-memory SQLite with a narrowly created CanonicalApproval table; tests exact-scope approval lookup and fail-closed states.
  - `test_canonical_share_history.py` — in-memory SQLite, full MigrationRunner upgrade, FK/trigger/append-only behavior, share history writes and canonical downstream reads; also constructs a v17 DB for a legacy-lineage case.
  - `test_codal_extraction.py` — in-memory SQLite, metadata create_all plus MigrationRunner, caller-session legacy CODAL persistence/PIT reads and commit-failure audit behavior.
  - `test_company_fiscal_calendar.py` — in-memory SQLite and selected canonical tables; tests company onboarding, identity/approval/calendar invariants.
  - `test_company_fiscal_calendar_service.py` — temporary file-backed SQLite, selected table creation and FK PRAGMA; tests caller-owned fiscal-calendar service transaction behavior.
- **UI contract/integration tests with fakes or temporary SQLite (3):**
  - `test_application_shell.py` — fake Tk widgets/menus; verifies shell composition and menu registration without launching desktop UI.
  - `test_approval_gate.py` — fake session factory/writer stub; verifies one read transaction, no persistence, error propagation and close behavior. File explicitly says owner-run only and no DB/migration.
  - `test_company_fiscal_calendar_ui.py` — menu fake plus temporary in-memory SQLite/MigrationRunner for the UI read/update path; tests explicit selection/update behavior.
- **Test evidence interpretation:** These files define test cases and fixtures only. Their presence is not a test result; no pytest command or test body was executed in this review. In particular, the owner-run labels in test modules remain operative and no execution authorization is inferred.
- **Source blob identities:** `test_adapter_status_contract.py` `7af31da982bb91c1d94d9932d87c7c483ed6fd5e`; `test_application_shell.py` `8ece912adae85197d829201111dd4b48191ff3e2`; `test_approval_catalog.py` `a9bb378052cbfc4df09a6ae77798b2846badda00`; `test_approval_gate.py` `7da6dd7a06c7e44fcde88371069aae00c5ab54eb`; `test_canonical_ingestion_admission.py` `184a3055628d2246c1ba840034ea6b74244ac98e`; `test_canonical_queries.py` `cc5f485d1a4b1a040d29179301952e724cf74e6c`; `test_canonical_share_history.py` `81ae44cf1bcbc04af096bf22cf9be68ef1a5cf9b`; `test_canonical_stage5_adapter.py` `bacc78ba1d47359702be3e27e2de0386e4cd5c9c`; `test_canonical_stage6_adapter.py` `494dade8a04ebaf7e76aaab0b3fc0880ee329fce`; `test_canonical_writer.py` `2b288bf2aa9cdb018cbcbd087530ee1d3b109b0d`; `test_codal_digit_normalization.py` `3806052a39565178437da497d42c1dd1c2c3051c`; `test_codal_extraction.py` `783ccbdf6ea40984e1c38d9224aeaa04368fb457`; `test_company_fiscal_calendar.py` `eb9f8d9f115ad55c2693b30bd813b6fa101fd20b`; `test_company_fiscal_calendar_service.py` `5202f09cdab3f62e5fef6e62d882718eaa9924ba`; `test_company_fiscal_calendar_ui.py` `3c820d8d750760393e61a07e7e69a109fda5d89e`; `test_company_fiscal_year.py` `333f2eec8bc8078400d40193e01c57f6d3f0718c`.
- **Disposition:** 16 of 70 test files explicitly classified; no test status/acceptance checkbox changed.
- **Verification boundary:** GitHub source inspection only. No pytest command, test, DB migration or UI execution performed; no DB/schema/data/code changed.


## DB-WL-039 — Company/Excel/Market-FX and migration test classification (16 modules) (2026-12-12)

- **Task:** 001 / Batch A; classifies the next 16 files in the 70-file test inventory.
- **UI-backed company registration (1):**
  - `test_company_registration_ui.py` — fake menu plus in-memory SQLite/MigrationRunner UI workflow test; checks caller commit of Company, identity binding and fiscal calendar.
- **Excel source/adapter/template tests (7):**
  - `test_excel_adapter.py` — synthetic workbook adapter tests; creates only a narrow in-memory table subset for selected repository-boundary cases, not a full installed DB.
  - `test_excel_canonical_ingestion_integration.py` — real in-process Reader/matcher/candidate/adapter/admission composition with injected approval lookup; explicitly stops at CANONICAL_PLAN_READY and does not call Writer or persist.
  - `test_excel_canonical_input.py` — pure candidate validation tests over synthetic workbooks.
  - `test_excel_observation_dto.py` — immutable DTO contract tests; docstring identifies owner-run validation and says assistant did not execute.
  - `test_excel_source_reader.py` — pure literal-value workbook Reader tests; explicitly owner-run only.
  - `test_excel_template_catalog.py` — pure template scope/lifecycle resolution.
  - `test_excel_template_matching.py` — synthetic workbook structural matcher tests; no DB dependency.
- **Pure numeric and calendar contracts (2):**
  - `test_financial_numbers.py` — isolated Decimal/token parsing and provenance contract; explicitly no DB/workbook/session.
  - `test_jalali_contract.py` — pure Jalali date parsing/validation and shared date-contract checks.
- **Migration lineage/recovery (1):**
  - `test_historical_v9_recovery_lineage.py` — disposable file-backed SQLite DBs and MigrationRunner; checks both known lineage continuation, idempotent upgrade and fail-closed unknown lineage. Docstring explicitly excludes configured application DB.
- **Feed adapter and persistence tests (4):**
  - `test_ingestion_fx.py` — in-memory SQLite, Base metadata and MigrationRunner; FX writer and XLSX adapter/persistence tests.
  - `test_ingestion_ohlc.py` — in-memory SQLite, Base metadata, Market writer, Jalali query and replay/whole-batch rejection behavior.
  - `test_market_fx_adapters.py` — temporary CSV/XLSX artifacts; Market/FX parser and preflight validation, no DB.
  - `test_market_fx_atomic_ingestion.py` — temporary file-backed SQLite and Base metadata; Market/FX batch persistence, replay/conflict and injected commit-failure rollback/audit behavior.
- **Preflight utility (1):**
  - `test_market_fx_preflight.py` — temporary CSV/XLSX artifacts and a subprocess check for preflight CLI behavior; no DB.
- **Test evidence interpretation:** SQLite fixtures are disposable in-memory or tmp_path databases. They are not evidence of a user-installed database schema or production migration result. Test code may assert MigrationRunner return values, but those assertions are not executed results in this review.
- **Source blob identities:** `test_company_registration_ui.py` `79b0802da53b3a70f896fe6717dce82a1f279c1b`; `test_excel_adapter.py` `c1eb274fbeaf42ad168355aaef06e8ee1aaf0267`; `test_excel_canonical_ingestion_integration.py` `f4823d3df5e37e946675a5bf4833298a1eb84d90`; `test_excel_canonical_input.py` `b23adb72b307353069edba4da7a9e45140fb006a`; `test_excel_observation_dto.py` `72640a74c92531c2c2f27016b9e3f92a4f11a848`; `test_excel_source_reader.py` `faa3ab14ff84a6e65d070d554f53014fb153fe68`; `test_excel_template_catalog.py` `c446317833cd81c77cc3a85c3413f37d8defddeb`; `test_excel_template_matching.py` `b17444f409721a6e1d2b06e1256fd73f1cf9f98a`; `test_financial_numbers.py` `4f9437265348037cf79a7af46de90a97d30280ff`; `test_historical_v9_recovery_lineage.py` `ecb0ed6ca233492eb6962ef229e2e91d47a3d496`; `test_ingestion_fx.py` `1abd8fd2588ef016aefb7b08013b8abcf70e8e02`; `test_ingestion_ohlc.py` `fb719f1497f8a822dcb2c0585ba380e1c725664d`; `test_jalali_contract.py` `9bd6437b97a8b507d94e95f7d274f1705a0a2998`; `test_market_fx_adapters.py` `de25f0239b1c1cc016026dd1a2f36375fe612c9f`; `test_market_fx_atomic_ingestion.py` `8d1d8f9e3b00a00ade06669523ea133a6b9f8054`; `test_market_fx_preflight.py` `f43f70dbf8459ff115378643868c87b37f6ab967`.
- **Disposition:** 32 of 70 test files explicitly classified across DB-WL-038/039; no test result or Task status is inferred.
- **Verification boundary:** GitHub source inspection only. No pytest command, migration, DB operation, workbook test or subprocess test executed.


## DB-WL-040 — Stage 1 integrity, analytics and Stage 6–7 test classification (32 additional modules) (2026-12-12)

- **Task:** 001 / Batch A; classifies 32 more files from the 70-test inventory, bringing explicit test-file coverage to 64/70.
- **Market query and migration constraints (2):**
  - `test_market_history_query.py` — in-memory SQLite and selected Base metadata; tests MarketDaily Jalali as-of filtering, ordering, company isolation and preservation of missing values.
  - `test_migration_12_constraints.py` — disposable file-backed SQLite and MigrationRunner; tests migration guards, preflight rejection and Jalali CHECK semantics. No configured DB.
- **Pure Excel/recovery contracts (6):**
  - `test_period_assignment.py` — pure period-assignment group resolution and validation.
  - `test_recovery_artifact_parser.py` — synthetic parser/canonicalizer, digest and resource-limit tests; no filesystem/DB dependency observed.
  - `test_recovery_artifact_resource_boundaries_v1.py` — synthetic resource-limit boundary tests over parser primitives.
  - `test_recovery_artifact_schemas_v1.py` — synthetic closed-world Recovery Artifact V1 structural-schema and binding tests; SQLite strings are payload fields, not DB connections.
  - `test_report_type_contract.py` — pure controlled report-type and fail-closed admission/writer-envelope tests; SQL guard is explicitly outside this file's scope.
  - `test_sha256_contract.py` — pure shared SHA-256 normalization/validation contract.
- **Share UI and Stage 1 database foundation (4):**
  - `test_share_history_ui.py` — fake menu plus in-memory SQLite/MigrationRunner UI workflow; checks explicit commit for lifecycle and share observation across reopened sessions.
  - `test_stage1_database_architecture.py` — in-memory SQLite and Base.metadata; tests normalized fact/provenance relationship structure and persistence invariants.
  - `test_stage1_database_integrity.py` — in-memory SQLite, both model metadata and MigrationRunner; tests constraints, legacy Forecast output removal and final migration data sentinels. It invokes private migration helper paths as test cases, not as this review's execution.
  - `test_stage1_rules.py` — in-memory SQLite/ORM plus MigrationRunner; tests Stage 1 schema, CODAL ingestion, audit, FK and PIT rules.
- **Pure analytical regression suites (4):**
  - `test_stage2_kpis.py` — pure KPI formulas/engine and timestamp contract.
  - `test_stage3_scoring.py` — pure scoring weights, aggregation and result semantics.
  - `test_stage4_trend.py` — pure Stage 4 trend utility/engine calculations and deterministic timestamp behavior.
  - `test_stage5_forecast.py` — predominantly pure Forecast engine/driver/schema tests; includes selected in-memory SQLite/MigrationRunner legacy query fixtures for PIT data loading. No configured DB.
- **Stage 6 evaluation governance/identity (8):**
  - `test_stage6_artifact_boundary.py` — pure pipeline/artifact presence contract.
  - `test_stage6_artifact_identity.py` — pure artifact identity/provenance, sensitivity and pipeline wiring.
  - `test_stage6_evaluation.py` — pure legacy methodology de-authorization and authorized-path regression checks.
  - `test_stage6_evaluation_foundation.py` — pure P18 forecast/actual identity, PIT leakage, duplicates and data-quality carriers.
  - `test_stage6_evaluation_metrics.py` — pure P19 error/accuracy/bias/baseline metric rules.
  - `test_stage6_p25_adversarial.py` — pure P25 pipeline adversarial selection/eligibility/duplicate cases.
  - `test_stage6_p25_selection.py` — pure first-known-outcome selection and evaluation-key semantics.
  - `test_stage6_p38_closure.py` — pure cutoff, actual-zero, MAPE/Bias eligibility and adversarial closure tests.
- **Stage 6–7/9 and reliability (8):**
  - `test_stage6_p39_cutoff.py`, `test_stage6_p40_duplicates.py`, `test_stage6_p41_cutoff_identity.py`, `test_stage6_production_pipeline.py`, `test_stage6_reliability_governance.py`, and `test_stage6_scenario_isolation.py` are actually six files, all pure in-memory evaluation path contracts. (Counted in the 24 total above with the other modules in this entry.)
  - `test_stage789_service_interface.py` — in-memory SQLite/ORM test of the real Stage 7 market-price query, ValuationEngine and Stage 9 DecisionEngine handoff; Stage 8 market signal is caller-supplied and is not tested as a DB-produced result here.
  - `test_stage7_valuation.py` — in-memory SQLite/ORM market-price fixture plus broad pure valuation-engine/model/parameter behavior; no configured DB.
- **Test evidence interpretation:** All DB-backed tests use in-memory or disposable `tmp_path` SQLite engines. They are test definitions only. Their assertions, including MigrationRunner expected versions and rollback behavior, were not executed in this review and cannot establish installed-schema or production behavior.
- **Source blob identities:** `test_market_history_query.py` `ad016b22cc2eab09e21086c49955d3fe1585bed0`; `test_migration_12_constraints.py` `ff922bc6d234deac6a541f6f5122c1f726066a36`; `test_period_assignment.py` `ca80ef040dd8271b22d495d9558b3bd5a31daa78`; `test_recovery_artifact_parser.py` `93533c4bfe6c2777b92b2b7b730ec2253b2d843b`; `test_recovery_artifact_resource_boundaries_v1.py` `689920cf6d77753dbaaeb0741a3a6dca9c6e458a`; `test_recovery_artifact_schemas_v1.py` `c0c840946a415f0c784c642c81480f38c0a05aea`; `test_report_type_contract.py` `f036d6a7dcd95b283ff4788d5bb7566f4e94cb86`; `test_sha256_contract.py` `6ebed7161421e77eab1395ffac0a7cf42c2cef56`; `test_share_history_ui.py` `503a9c5a622927ff012727be837f458ba207cb54`; `test_stage1_database_architecture.py` `5ca9f233820fc88bf96dbed7352c395e2ae40fa1`; `test_stage1_database_integrity.py` `38b364ff89fb5c18096439d76eb5ba01e9a65f8a`; `test_stage1_rules.py` `7e2e013e31f7144f1c2cd4955225fe50435d4ff9`; `test_stage2_kpis.py` `a30f2b146867d17fc23fe731af827257754b58e8`; `test_stage3_scoring.py` `77d1122fade8ecbe55b8c2fd1136e6152b6297b2`; `test_stage4_trend.py` `4998b60e991a7beacf07423f9577eaff03963ce0`; `test_stage5_forecast.py` `792d73ee6f406bc3c40eaf334736dff49c1b9017`; `test_stage6_artifact_boundary.py` `bf0436f9878226e366317ea09cb34d727b3a8299`; `test_stage6_artifact_identity.py` `edf4f7544032fc887163f05c6433ee400dfe31eb`; `test_stage6_evaluation.py` `a81de4bd2ad944176bd5215d6a579949271fb8b4`; `test_stage6_evaluation_foundation.py` `6f9233dc7e221268186af8a5ddbfc367caea524d`; `test_stage6_evaluation_metrics.py` `7950f379ef6b45d6357cf9e1146150ca1256c423`; `test_stage6_p25_adversarial.py` `25370faa992e87f1f9a29e0bc11bcca7cb062bab`; `test_stage6_p25_selection.py` `2c47572df819f44e7916156713f67093c46b86e5`; `test_stage6_p38_closure.py` `7aa672cab1e168a08d4553136b0aa75ec1521ab3`; `test_stage6_p39_cutoff.py` `2f309807c5162194fa026ed39d8cca7e0dc36191`; `test_stage6_p40_duplicates.py` `f776edb56029f1e43282cf5ccb6aa7e07262f683`; `test_stage6_p41_cutoff_identity.py` `64a13c37c14b7c08c8ded3878469c90ddd3f55ee`; `test_stage6_production_pipeline.py` `8d3a4f48bb2e76d678c2c14c9fa2f92de8965424`; `test_stage6_reliability_governance.py` `c041e0e8f03602f0ddf4d0e244239560ee4d6e7c`; `test_stage6_scenario_isolation.py` `674be53262e6b7787320171e0009277c962cfb0c`; `test_stage789_service_interface.py` `4f58aacd1eb34ebb694097076d8b1227e4f62531`; `test_stage7_valuation.py` `4c8ee362f3a7c1d6d7fba6e25961da60c1938588`.
- **Disposition:** Classifies 32 additional files in this entry; cumulative classified test files are 64/70 after DB-WL-038/039. No test result or Task status is inferred.
- **Verification boundary:** GitHub source inspection only. No pytest, DB, MigrationRunner, analytical engine or UI execution performed.


## DB-WL-041 — Final six test modules and complete 217-file Python inventory reconciliation (2026-12-12)

- **Task:** 001 / Batch A; completes the explicit test-file classification and reconciles the recursive `src/` Python inventory.
- **Remaining test modules (6):**
  - `test_stage8_market.py` — pure Stage 8 MarketEngine, indicator, parameter and schema contract suite; no DB/session dependency observed.
  - `test_stage8_market_parameters.py` — pure parameter-to-engine threshold contract.
  - `test_stage8_market_service.py` — in-memory SQLite and Base.metadata fixture for the real MarketDaily query-to-engine adapter; docstring explicitly says synthetic data and not proof of a full Stage 7–8–9 pipeline.
  - `test_stage9_decision.py` — pure Stage 9 decision rules and mocked orchestration/identity checks.
  - `test_task017_model_constraints.py` — temporary file-backed SQLite; model constraint assertions plus MigrationRunner empty/repeated/upgrade/failure behavior. Tests both declared ORM constraints and SQLite-specific NULL/UNIQUE behavior.
  - `test_template_catalog_repository.py` — temporary file-backed SQLite and MigrationRunner; owner-run repository/lifecycle persistence, approval and legacy-template-scope migration coverage. Explicit owner-run test file; not executed here.
- **Test inventory completion:** All 70 `src/tests/*.py` files are now explicitly classified across DB-WL-038 through DB-WL-041. Classification distinguishes pure unit/contract suites, mocked/in-process integration, temporary SQLite ORM/migration tests, and artifact/CLI preflight tests. This is source inventory completeness only, not execution evidence.
- **Recursive tree reconciliation:** Current GitHub recursive tree reports exactly 217 Python files under `src/`: 70 test files and 147 non-test files. The non-test set is accounted for by 23 `src/scripts/` files, 39 `src/ingestion/` files, and 85 files across the remaining application/core/model/migration/preflight/UI/analytics packages. The prior source inventory tranches cover those 147 non-test paths; the 70 test paths are now all classified. This closes the *file classification* portion of G-007 at source-tree scope, subject to rechecking if the branch changes.
- **Remaining G-007 boundary:** File classification does not equal exhaustive call-graph proof. Dynamic imports, external launchers, plugin wiring, deployment packaging and actual production reachability are not established solely by static file roles. The classification also does not close G-001 through G-005, G-008 through G-010, nor Task 001's full acceptance criteria.
- **Source blob identities:** `test_stage8_market.py` `84e6c28b565cf9821b3e3e3ab6e55c2b4289e2dd`; `test_stage8_market_parameters.py` `3a4ed42bf7536941cb96076dbb33a70f1743e521`; `test_stage8_market_service.py` `b78085960d55ef68046f4698d2b8d0dd1fa6f8d5`; `test_stage9_decision.py` `6e352ecfa290d8bf9fac4d12487c6b4776319b6c`; `test_task017_model_constraints.py` `55de6cfa28f9b41b4d6b2043e9348d8e7d7d15c9`; `test_template_catalog_repository.py` `c884e76b89d558c2807df7218d1aa7e3f3de06e7`.
- **Disposition:** 70/70 test files and 217/217 Python files under `src/` are classified at the source-file level. No Task status or acceptance checkbox changes.
- **Verification boundary:** GitHub tree/source inspection only. No pytest command or test, migration, DB, UI, engine or CLI was executed; no installed DB/schema/data/code changed.


## DB-WL-042 — Active ORM table inventory and model-to-migration lineage crosswalk (source-level) (2026-12-12)

- Task: 001 / Batch A; second-pass reconciliation of all 13 src/models/*.py modules against the two MigrationRunner lineages.
- Model inventory: the 13 model modules declare 44 mapped tables: 42 active tables on src.core.database.Base plus 2 historical Forecast tables on isolated LegacyForecastBase. The two legacy tables are forecast_versions and forecast_input_refs; they are intentionally not in active Base metadata and are created only by historical migration 7, then removed by migration 8 / final migration 18 or 19.
- 42 active table names by module:
  - audit.py (1): ingestion_runs.
  - canonical.py (11): canonical_approvals, canonical_identity_bindings, canonical_company_fiscal_calendars, canonical_ingestion_audits, canonical_reports, canonical_report_versions, canonical_financial_periods, canonical_dimension_sets, canonical_dimension_members, canonical_financial_facts, canonical_fact_provenance.
  - canonical_share.py (2): canonical_share_observations, company_software_lifecycle.
  - entity.py (2): industries, companies.
  - fx.py (2): fx_rates, fx_conversion_rules.
  - market.py (1): market_daily.
  - normalized.py (7): raw_financial_facts, financial_metrics, mapping_rules, mapping_decisions, normalized_financial_facts, derived_financial_facts, derived_financial_fact_inputs.
  - normalized_provenance.py (1): normalized_financial_fact_inputs.
  - period.py (1): financial_periods.
  - report.py (2): reports, report_versions.
  - share_action.py (2): share_count_history, corporate_actions.
  - template_catalog.py (10): canonical_report_types, company_table_template, company_table_template_version, template_worksheet, template_layout_node, template_node_range, template_header_binding, template_header_cell, template_column_slot, template_extraction_span.
  - forecast.py (2 legacy only): forecast_versions, forecast_input_refs on isolated metadata; not counted among 42 active tables.
- Clean-install lineage (v1–v18) model/DDL mapping:
  - v1 baseline_schema: Base.metadata.create_all for active non-canonical tables, explicitly excluding canonical, canonical-share and template-catalog tables.
  - v2 mapping_and_derived_schema: adds legacy mapping/derived columns and creates mapping_rules, mapping_decisions, derived_financial_facts, derived_financial_fact_inputs from Base metadata.
  - v3 normalized_fact_multi_source_provenance: creates normalized_financial_fact_inputs from Base metadata.
  - v4 one_current_report_version: migration-only partial unique index uq_report_current_version on report_versions(report_id) where is_current_version=1.
  - v5/v6: add Jalali component columns to market_daily and fx_rates; v6 also establishes the FX-side model/migration compatibility path.
  - v7: creates only forecast_versions and forecast_input_refs from LegacyForecastBase; v8 drops both in child-first order.
  - v9 canonical_jalali_excel_writer: creates canonical table set from active Base metadata, but creates canonical_approvals with explicit SQL; preflights duplicate Company ticker/CODAL symbols and adds migration-only Company unique indexes.
  - v10 market_fx_approval_scope_schema: SQLite-only FX table rebuild for EXCHANGE_CENTER check compatibility; adds approval scope/provenance compatibility columns when missing; creates Jalali Market/FX partial unique indexes and INSERT/UPDATE completeness triggers.
  - v11 canonical_share_history: creates canonical_share_observations and company_software_lifecycle from Base metadata; adds append-only, use-start immutability, effective-date and supersession triggers.
  - v12 valid_jalali_and_derived_input_guards: SQLite-only preflight of existing dates/duplicates; adds two source-role partial unique indexes for derived_financial_fact_inputs and Jalali validity/order triggers for Market, FX, canonical periods, share observations and software lifecycle.
  - v13 company_report_template_catalog: creates ten template/report-type tables from model metadata, seeds the two controlled ReportTypes, adds canonical_report_versions.template_version_id if missing, and installs report-type/template lifecycle/layout guards.
  - v14/v15: SQLite-only template catalog trigger hardening and mutation guards; no new ORM table declaration is introduced.
  - v16: adds canonical_financial_facts.value_conversion_policy if missing and INSERT/UPDATE triggers enforcing policy-to-Metric-type consistency.
  - v17: SQLite-only company_table_template rebuild to add COMPANY/INDUSTRY scope, BANK shared template scope, associated partial unique indexes and guards; preserves prior FK violation set and restores FK PRAGMA.
  - v18: final guarded removal of retired Forecast output tables after FK/view/trigger dependency inspection.
- Legacy-v9 continuation lineage (v10–v19): reuses the same migration functions but renumbers and renames them: canonical schema at v10, Market/FX scope at v11, share history at v12, Jalali/derived guards at v13, template catalog at v14, hardening at v15/v16, conversion policy at v17, shared BANK scope at v18, final Forecast removal at v19. This is a separate history identity; the two lineages must not be collapsed into one version-number assertion.
- Model declarations vs migration-only enforcement: model metadata expresses PK/FK, named UNIQUE/CHECK, partial indexes and selected SQLite predicates. Additional database behavior exists only in migration SQL: trigger-enforced append-only/lifecycle/approval/template immutability and cross-table rules, migration-only partial indexes, historical column ALTERs/rebuilds, report-type seed rows and Forecast output removal. Base.metadata.create_all alone is therefore not an equivalent substitute for MigrationRunner.
- Known schema-compatibility seams: canonical_approvals.scope_json is explicitly added/ensured by v10 although the model declares it; canonical_report_versions.template_version_id is introduced/ensured by v13 after the template version table exists; v10 compatibility/rebuild logic is dialect-specific; v12/v13/v16/v17 explicitly reject non-SQLite. These are source-defined migration seams, not evidence of any installed database's current columns or constraints.
- Constraint declaration inventory cross-reference: prior DB-WL-024 source counts remain the model-declaration baseline (42 PK declarations, 70 FK declarations, 38 named UniqueConstraint, 16 inline unique=True, 75 CheckConstraint, 9 explicit Index declarations). This entry maps table and migration ownership; it does not claim a live PRAGMA/Inspector inventory or exhaustive semantic review of every expression.
- Source blob identities: audit.py 4d2c57bc95dc6ffeb0fcb9a12d3303da7030ffdb; canonical.py 08dc38c1d436a8314266f40de2134221936cac22; canonical_share.py 0bec9aa7fbfa161452fcb6f345857fdcec292501; entity.py d957b06725cbdfc85134a60bde2b5ae469a5c431; forecast.py c874c8083c3b51909651354f1c7897b50a25d92f; fx.py 28f30f952f1916ea0deb30d1a5acb7a4a1cabfc2; market.py a9d180be71544146aabf3d32f6f1253a3be0f758; normalized.py 288c826ff960276d4127b129a30b806482a0e298; normalized_provenance.py 105d665af9120d8f1587f4353cb06cd078debab0; period.py 31991c414906e31a6d80d52aefaa20beb0166069; report.py 7ce0bddf3deaa971d6746e3b57a42fea6ab9999e; share_action.py 8ce45fe0fa260788214db4985572810f2b218f15; template_catalog.py 4b4dad9da98c772ee8f483c8565fbd326ef64c06; MigrationRunner aa22b39f6509f2e876cccca48c030fdfc4d2c217.
- Disposition: reconciles all 44 ORM table declarations and both migration lineages at source level. Does not close physical schema verification, Task 013, migration acceptance or Task 001. No Task status or acceptance checkbox changes.
- Verification boundary: GitHub source inspection only. No DB opened, no MigrationRunner executed, no migration/test run, and no schema/data/code changed.


## DB-WL-043 — Writer transaction/audit boundary comparison across CODAL, FX, Market, Excel and manual Share History (2026-12-12)

- Task: 001 / Batch A, with direct relevance to G-001/G-002/G-005; source-only transaction tracing across writer entrypoints and shared audit helpers.
- Legacy CODAL (src/ingestion/service.py:123–278): caller supplies Session. STARTED IngestionRun is added/flushed in the same Session as Report, ReportVersion and RawFinancialFact. Successful duplicate/replay or new-write path commits the run and associated state. Exception path rolls back the entire caller transaction, then inserts a new FAILED run and commits it separately. This differs from Market/FX and canonical Excel because STARTED is not independently committed before business writes.
- FX core (src/ingestion/service.py:302 onward + src/ingestion/common/atomic.py): create_started_run first rejects any caller-pending session changes, rolls back, then commits STARTED in its own transaction. Batch validation/query/staging follows. On invalid batch it rolls back and finish_failed_run opens a fresh transaction on the same Session to persist FAILED; on success it commits prepared FXRate rows and COMPLETED status together. Unexpected errors roll back business work and then persist FAILED separately. The independent STARTED record survives business rollback.
- Market/OHLC (src/ingestion/market/ingestion.py:91–196): CSV parsing occurs before create_started_run; STARTED is committed independently. Whole parsed batch is validated before entity resolution/staging; invalid rows cause rollback then separate FAILED update; successful MarketDaily rows and COMPLETED state commit together. Commit/flush failure rolls back and records FAILED in a separate transaction. Parser failure is translated into a failed audit after STARTED; empty input is rejected.
- Canonical Excel writer (src/ingestion/canonical_writer.py:109–132 and :828–876): writer owns sessions from injected sessionmaker. If no ingestion_id is supplied, _start_run commits STARTED in its own session/transaction. The canonical report/version/fact/provenance write plus COMPLETED audit update run inside a separate session.begin() transaction. Failure invokes _mark_failed in another independent session/transaction. It does not write legacy normalized tables. If caller supplies ingestion_id, the STARTED lifecycle is externally owned and needs caller tracing.
- FX adapter facade divergence: src/ingestion/fx/ingestion.py calls load_fx_xlsx_inputs before ingest_fx_rates; parser exceptions may occur before the core audited boundary. By contrast src/ingestion/service.py:ingest_fx_xlsx catches parser exceptions and routes them to ingest_fx_rates as prevalidation errors, thereby creating an audit run. The two public XLSX paths do not have identical failure-audit coverage.
- Caller-owned flush-only services: share_history.py, companies/service.py, companies/fiscal_calendar_service.py, excel/template_repository.py and excel/template_lifecycle.py flush but do not commit; their caller must commit/rollback. Current UI caller files explicitly commit/rollback for Company Registration, Fiscal Calendar and Share History actions. Other non-UI callers require separate proof; service flush alone is not durable persistence.
- Read-only Session boundaries: approval_catalog.py, excel/approval_gate.py, forecast/queries.py, forecast/canonical_queries.py, forecast/canonical_adapter.py, kpi/canonical_adapter.py, market/queries.py, core/point_in_time.py, valuation/service.py and market/service.py use caller Sessions for reads/orchestration without writes/commit observed in the inspected methods.
- Transaction policy matrix: CODAL = STARTED/business same Session then separate FAILED on rollback; FX/Market = independently committed STARTED, one business+COMPLETED transaction, separate FAILED transaction; canonical Excel = internally owned STARTED transaction, one canonical write+COMPLETED transaction, separate FAILED transaction; Share History/Company/Template = caller-owned transaction after flush; downstream services = read-only caller Session.
- Risk/impact: these policies differ in when an audit row becomes durable, whether caller-pending work is rejected or rolled back, how parser failures enter audit, and which layer owns commit. A uniform claim of all-feed atomicity or uniform retry/failure semantics is unsupported. Reconciliation requires one approved contract plus owner-run success/failure/commit-failure/replay/concurrency tests per entrypoint.
- Source blob identities: service.py 1ad69b9ddaaffe37850b2975e214a74954ff8162; common/atomic.py 2664a3e6219e469547c55bb2a9a210de907c361e; market/ingestion.py 8bc88b4cf98b720743ce1f1fc9d67b9e5f17ce78; canonical_writer.py 37f5272b1e301823d9e2011880e40597af7570e7; fx/ingestion.py 0d7511669900b7e61f960c9be8f82e168e5d0c0c; share_history.py current UI caller blob 15d972ee793761e9d6a626fd01c8fe50494c8282.
- Disposition: sharpens G-002 and narrows G-005 only for inspected UI callers. No implementation changed, no Task status/acceptance checkbox changed.
- Verification boundary: GitHub source inspection only. No DB, writer, migration, test or UI executed; no code/schema/data changed.


## DB-WL-044 — ORM FK/UNIQUE/CHECK/INDEX declaration reconciliation (source-level counts) (2026-12-12)

- Task: 001 / Batch A; second-pass declaration count reconciliation across all 13 model modules. Counts are source declarations, not live database metadata.
- Active model declaration totals reconcile as follows: 42 primary-key declarations; 70 inline ForeignKey declarations plus 3 composite ForeignKeyConstraint declarations; 38 explicit UniqueConstraint declarations; 16 inline unique=True declarations; 75 CheckConstraint declarations; and 9 explicit Index declarations. The isolated LegacyForecastBase contributes an additional 4 inline ForeignKey, 2 UniqueConstraint, 3 CheckConstraint and 2 Index declarations for its two historical tables. It does not contribute to active Base totals.
- Per-module active declaration counts (inline FK / composite FKConstraint / UniqueConstraint / CheckConstraint / explicit Index / inline unique=True):
  - audit.py: 0 / 0 / 0 / 0 / 0 / 0.
  - canonical.py: 20 / 0 / 7 / 15 / 0 / 5.
  - canonical_share.py: 3 / 0 / 1 / 7 / 1 / 1.
  - entity.py: 2 / 0 / 0 / 0 / 0 / 2.
  - fx.py: 0 / 0 / 1 / 6 / 1 / 1.
  - market.py: 1 / 0 / 1 / 3 / 1 / 1.
  - normalized.py: 21 / 0 / 4 / 10 / 0 / 1.
  - normalized_provenance.py: 3 / 0 / 1 / 1 / 0 / 0.
  - period.py: 1 / 0 / 1 / 2 / 0 / 0.
  - report.py: 5 / 0 / 1 / 0 / 1 / 2.
  - share_action.py: 2 / 0 / 2 / 0 / 0 / 0.
  - template_catalog.py: 12 / 3 / 19 / 31 / 5 / 3.
  - forecast.py (isolated legacy only): 4 / 0 / 2 / 3 / 2 / 0.
- Explicit ondelete policy is not uniform. Active source explicitly declares CASCADE for canonical fiscal calendar/company, canonical ingestion audit/run, canonical dimension member/dimension set, canonical provenance/fact, share observation/company and software lifecycle/company; SET NULL for Industry parent and FinancialMetric industry/parent metric; RESTRICT for canonical report-version/template-version and the Template Catalog ownership/version/layout references. Most other inline FKs omit ondelete and therefore use database/SQLAlchemy default behavior. Legacy Forecast input refs separately declare CASCADE to ForecastVersion and SET NULL to ReportVersion.
- Important structural details: CanonicalShareObservation uses a self-FK for supersession plus a unique successor constraint and a partial unique root-identity index; Template Catalog contains three composite ForeignKeyConstraint declarations for same-template supersession and same-worksheet/same-version node ownership; these are not counted in the 70 inline ForeignKey declarations. Migration SQL adds additional cross-row/cross-table guards not represented by ordinary FK declarations.
- Crosswalk caveat: the counts confirm the prior DB-WL-024 inventory but do not prove the same constraints exist in a particular installed database. SQLite partial-index predicates and triggers are dialect-specific, and MigrationRunner may add or rebuild physical objects beyond model declarations. Exact per-column target/ondelete and per-constraint SQL-expression review remains a separate table-by-table deliverable.
- Source blob identities: all 13 model modules as recorded in DB-WL-042; the active declaration pass re-fetched current blobs, including canonical.py 08dc38c1d436a8314266f40de2134221936cac22, canonical_share.py 0bec9aa7fbfa161452fcb6f345857fdcec292501, normalized.py 288c826ff960276d4127b129a30b806482a0e298, template_catalog.py 4b4dad9da98c772ee8f483c8565fbd326ef64c06 and forecast.py c874c8083c3b51909651354f1c7897b50a25d92f.
- Disposition: declaration-count reconciliation complete; exact live DDL parity and Task 013 acceptance remain open. No Task status/acceptance checkbox changes.
- Verification boundary: GitHub source inspection only. No DB opened, no Inspector/PRAGMA executed, no migration/test run, and no schema/data/code changed.


## DB-WL-045 — Explicit 70-column active FK crosswalk and composite FK inventory (2026-12-12)

- Task: 001 / Batch A; generated a field-to-target crosswalk from the current 13 ORM model sources. This is a static declaration map, not a live PRAGMA foreign_key_list result.
- Active direct FK count: 70; composite ForeignKeyConstraint count: 3; isolated legacy Forecast direct FK count: 4. The 70 active direct references and 3 composite constraints are kept distinct to avoid conflating SQLAlchemy column-level and table-level FK declarations.
- Active direct FK matrix (source column → target column; source line shown):
- canonical_identity_bindings: approval_ref → canonical_approvals.approval_ref (L37)
- canonical_company_fiscal_calendars: company_id → companies.company_id (L45); approval_ref → canonical_approvals.approval_ref (L48)
- canonical_ingestion_audits: ingestion_id → ingestion_runs.ingestion_id (L54)
- canonical_reports: company_id → companies.company_id (L68)
- canonical_report_versions: canonical_report_id → canonical_reports.canonical_report_id (L77); scenario_approval_ref → canonical_approvals.approval_ref (L83); extraction_standard_approval_ref → canonical_approvals.approval_ref (L88); template_approval_ref → canonical_approvals.approval_ref (L92); template_version_id → company_table_template_version.template_version_id (L93); supersedes_version_id → canonical_report_versions.canonical_report_version_id (L95)
- canonical_financial_periods: company_id → companies.company_id (L107)
- canonical_dimension_members: dimension_set_id → canonical_dimension_sets.dimension_set_id (L136); dimension_approval_ref → canonical_approvals.approval_ref (L139); value_approval_ref → canonical_approvals.approval_ref (L140)
- canonical_financial_facts: report_version_id → canonical_report_versions.canonical_report_version_id (L147); period_id → canonical_financial_periods.period_id (L148); metric_id → financial_metrics.metric_id (L149); dimension_set_id → canonical_dimension_sets.dimension_set_id (L150)
- canonical_fact_provenance: fact_id → canonical_financial_facts.fact_id (L176)
- canonical_share_observations: company_id → companies.company_id (L14); supersedes_observation_id → canonical_share_observations.share_observation_id (L23)
- company_software_lifecycle: company_id → companies.company_id (L46)
- industries: parent_industry_id → industries.industry_id (L17)
- companies: industry_id → industries.industry_id (L27)
- market_daily: company_id → companies.company_id (L9)
- raw_financial_facts: company_id → companies.company_id (L27); report_version_id → report_versions.report_version_id (L28); period_id → financial_periods.period_id (L29)
- financial_metrics: industry_id → industries.industry_id (L47); parent_metric_id → financial_metrics.metric_id (L49)
- mapping_decisions: raw_fact_id → raw_financial_facts.raw_fact_id (L86); metric_id → financial_metrics.metric_id (L87); mapping_rule_id → mapping_rules.mapping_rule_id (L88)
- normalized_financial_facts: company_id → companies.company_id (L122); period_id → financial_periods.period_id (L123); metric_id → financial_metrics.metric_id (L124); raw_fact_id → raw_financial_facts.raw_fact_id (L125); mapping_decision_id → mapping_decisions.mapping_decision_id (L126); source_report_version_id → report_versions.report_version_id (L128)
- derived_financial_facts: company_id → companies.company_id (L148); period_id → financial_periods.period_id (L149); metric_id → financial_metrics.metric_id (L150); source_report_version_id → report_versions.report_version_id (L154)
- derived_financial_fact_inputs: derived_fact_id → derived_financial_facts.derived_fact_id (L175); normalized_fact_id → normalized_financial_facts.fact_id (L176); derived_input_fact_id → derived_financial_facts.derived_fact_id (L177)
- normalized_financial_fact_inputs: normalized_fact_id → normalized_financial_facts.fact_id (L14); raw_fact_id → raw_financial_facts.raw_fact_id (L19); mapping_decision_id → mapping_decisions.mapping_decision_id (L24)
- financial_periods: company_id → companies.company_id (L19)
- reports: company_id → companies.company_id (L26); financial_period_id → financial_periods.period_id (L30); original_report_id → reports.report_id (L32)
- report_versions: report_id → reports.report_id (L41); supersedes_version_id → report_versions.report_version_id (L46)
- share_count_history: company_id → companies.company_id (L9)
- corporate_actions: company_id → companies.company_id (L24)
- company_table_template: company_id → companies.company_id (L44); industry_code → industries.industry_code (L45); report_type_id → canonical_report_types.report_type_id (L47)
- company_table_template_version: template_id → company_table_template.template_id (L70); approval_ref → canonical_approvals.approval_ref (L83)
- template_worksheet: template_version_id → company_table_template_version.template_version_id (L141)
- template_node_range: node_id → template_layout_node.node_id (L209)
- template_header_binding: node_id → template_layout_node.node_id (L234); source_node_id → template_layout_node.node_id (L236)
- template_header_cell: node_id → template_layout_node.node_id (L252)
- template_column_slot: node_id → template_layout_node.node_id (L267)
- template_extraction_span: node_id → template_layout_node.node_id (L286)
- Composite FK constraints:
- company_table_template_version: (supersedes_version_id, template_id) → (company_table_template_version.template_version_id, company_table_template_version.template_id) (src/models/template_catalog.py:L89)
- template_layout_node: (worksheet_id, template_version_id) → (template_worksheet.worksheet_id, template_worksheet.template_version_id) (src/models/template_catalog.py:L178)
- template_layout_node: (parent_node_id, worksheet_id) → (template_layout_node.node_id, template_layout_node.worksheet_id) (src/models/template_catalog.py:L183)
- Isolated legacy Forecast references (excluded from active Base count):
- forecast_versions.company_id → companies.company_id (src/models/forecast.py:L48)
- forecast_versions.forecast_period_id → financial_periods.period_id (src/models/forecast.py:L49)
- forecast_input_refs.forecast_version_id → forecast_versions.forecast_version_id (src/models/forecast.py:L108)
- forecast_input_refs.report_version_id → report_versions.report_version_id (src/models/forecast.py:L114)
- Interpretation: this closes the source-level field-to-target map for every inline FK in active models. Explicit ondelete actions remain as inventoried in DB-WL-044; omitted ondelete uses default behavior. Composite FK scope restrictions in Template Catalog are material: same-template supersession, same-worksheet/version ownership and same-worksheet parent-node ownership cannot be reduced to independent scalar FK references.
- Remaining work: inspect all 38 active UniqueConstraint, 16 inline unique declarations, 75 CheckConstraint expressions and 9 Index declarations table-by-table against migration DDL and both lineages; then owner-provided physical schema inventory is still required for actual parity. This entry does not prove that the installed DB has these constraints.
- Source identity: current 13 model module blobs listed in DB-WL-042; current MigrationRunner blob aa22b39f6509f2e876cccca48c030fdfc4d2c217.
- Disposition: closes the active model FK source crosswalk only; Task 001 and Task 013 remain open. No Task status/acceptance checkbox changes.
- Verification boundary: GitHub source inspection only. No DB opened, no SQLAlchemy Inspector/PRAGMA or MigrationRunner executed, no tests run, no schema/data/code changed.


## DB-WL-046 — Named UNIQUE/CHECK/INDEX crosswalk and unique-declaration count correction (2026-12-12)

- Task: 001 / Batch A; table-level inventory of named model constraints and explicit indexes, with a correction to the shorthand count in DB-WL-024/042/044.
- Correct count interpretation: active models contain **9 Column(unique=True)** declarations, not 16. A raw search for unique=True returns 16 because it also counts the seven unique=True arguments inside Index declarations. The 9 explicit Index declarations comprise 7 unique indexes and 2 non-unique indexes. The active model total remains 38 UniqueConstraint + 9 Column unique + 9 explicit Index; do not double-count Index(unique=True) as inline column uniqueness.
- Active named UniqueConstraint declarations (38):
- uq_canonical_approval_identity [approval_kind, external_identity, approval_ref] @L28
- uq_canonical_binding_external [identity_kind, external_identity] @L39
- uq_canonical_report_version_number [canonical_report_id, version_number] @L98
- uq_canonical_source_revision [canonical_report_id, source_identity, revision_identity] @L99
- uq_canonical_period_identity [company_id, temporal_type, start_year, start_month, start_day, end_year, end_month, end_day] @L117
- uq_canonical_dimension_member [dimension_set_id, dimension_id] @L141
- uq_canonical_fact_identity [report_version_id, period_id, metric_id, dimension_set_id] @L163
- uq_share_observation_successor [supersedes_observation_id] @L32
- uq_fx_rate [rate_date, currency_from, currency_to, rate_type] @L22
- uq_company_trade_date [company_id, trade_date] @L26
- uq_mapping_rule_version [rule_code, rule_version] @L78
- uq_normalized_fact [company_id, period_id, metric_id, source_report_version_id] @L133
- uq_derived_financial_fact [company_id, period_id, metric_id, formula_code, formula_version, source_report_version_id] @L160
- uq_derived_fact_input [derived_fact_id, normalized_fact_id, derived_input_fact_id, input_role] @L186
- uq_normalized_fact_input [normalized_fact_id, raw_fact_id, mapping_decision_id] @L34
- uq_company_period [company_id, fiscal_year, period_type, end_date] @L34
- uq_report_version [report_id, version_number] @L50
- uq_company_share_date [company_id, effective_date] @L16
- uq_company_action_date_type [company_id, effective_date, action_type] @L34
- uq_template_version_number [template_id, version_number] @L96
- uq_template_version_label [template_id, version_label] @L97
- uq_template_version_exact_identity [template_version_id, template_id, version_label, template_sha256] @L98
- uq_template_version_scope_identity [template_version_id, template_id] @L102
- uq_template_version_successor [template_id, supersedes_version_id] @L103
- uq_template_worksheet_ordinal [template_version_id, sample_ordinal] @L148
- uq_template_worksheet_name [template_version_id, sample_name] @L149
- uq_template_worksheet_scope [worksheet_id, template_version_id] @L150
- uq_template_node_code [worksheet_id, node_code] @L188
- uq_template_node_order [worksheet_id, order_index] @L189
- uq_template_node_worksheet_identity [node_id, worksheet_id] @L190
- uq_template_node_range_order [node_id, range_role, range_order] @L219
- uq_template_header_cell_order [node_id, ordinal] @L257
- uq_template_header_cell_coordinate [node_id, cell_coordinate] @L258
- uq_template_column_slot_code [node_id, slot_code] @L274
- uq_template_column_slot_order [node_id, ordinal] @L275
- uq_template_column_slot_source [node_id, source_column_index] @L276
- uq_template_extraction_span [node_id, source_column_index, start_row, end_row] @L293
- uq_template_extraction_span_order [node_id, span_order] @L294
- Active CheckConstraint declarations (75), grouped by table:
- canonical_company_fiscal_calendars: chk_canonical_fiscal_start_month@49
- canonical_ingestion_audits: chk_canonical_audit_counts@60
- canonical_report_versions: chk_canonical_version_positive@100
- canonical_financial_periods: chk_canonical_period_temporal@118, chk_canonical_period_components@119, chk_canonical_period_order@120, chk_canonical_period_range@121, chk_canonical_period_months@122, chk_canonical_period_month_length_semantics@123
- canonical_financial_facts: chk_canonical_fact_value_state@164, chk_canonical_fact_origin_state@165, chk_canonical_fact_temporal@166, chk_canonical_fact_basis@167, chk_canonical_fact_origin@168, chk_canonical_fact_scenario@169
- canonical_share_observations: chk_share_observation_nonnegative@28, chk_share_observation_year@29, chk_share_observation_month@30, chk_share_observation_day@31
- company_software_lifecycle: chk_software_start_year@52, chk_software_start_month@53, chk_software_start_day@54
- fx_rates: chk_fx_rate_type@23, chk_fx_jalali_month@27, chk_fx_jalali_day@31, chk_fx_jalali_identity_complete@35
- fx_conversion_rules: chk_fx_metric_type@56, chk_fx_rule_rate_type@60
- market_daily: chk_jalali_month@27, chk_jalali_day@31, chk_market_jalali_identity_complete@35
- financial_metrics: chk_metric_flow_stock@56, chk_metric_statement_type@57, chk_metric_sign_convention@61
- mapping_decisions: chk_mapping_method@99, chk_mapping_review_status@103, chk_mapping_composition_role@107, chk_mapping_confidence@111
- normalized_financial_facts: chk_normalized_quality_status@137
- derived_financial_facts: chk_derived_quality_status@164
- derived_financial_fact_inputs: chk_derived_input_source@181
- normalized_financial_fact_inputs: chk_normalized_input_role@30
- financial_periods: chk_period_dates@29, chk_period_type@30
- canonical_report_types: chk_canonical_report_type_code@32
- company_table_template: chk_company_template_scope@56, chk_template_id_nonempty@61
- company_table_template_version: chk_template_version_positive@104, chk_template_version_label_nonempty@105, chk_template_version_status@106, chk_template_schema_version_positive@107, chk_template_source_sha256@108, chk_template_sha256@112, chk_template_version_lifecycle_fields@116, chk_template_version_not_self_superseding@122
- template_worksheet: chk_template_worksheet_ordinal_positive@151, chk_template_worksheet_identity_strategy@152
- template_layout_node: chk_template_node_kind@191, chk_template_node_order_positive@192, chk_template_node_bounds@193, chk_template_node_parent_title_marker@197
- template_node_range: chk_template_range_role@220, chk_template_range_order_positive@221, chk_template_range_bounds@222, chk_template_header_level@226, chk_template_header_range_level@227
- template_header_binding: chk_template_header_binding_mode@239, chk_template_header_binding_source@240, chk_template_header_definition_version@244
- template_header_cell: chk_template_header_cell_order_positive@259
- template_column_slot: chk_template_column_slot_positive@277, chk_template_column_role@278
- template_extraction_span: chk_template_extraction_span_bounds@295, chk_template_extraction_span_policy@296, chk_template_extraction_span_order_positive@297
- Active explicit Index declarations (9):
- uq_share_observation_root_identity [company_id, effective_jalali_year, effective_jalali_month, effective_jalali_day] WHERE supersedes_observation_id IS NULL (unique) @L33
- uq_fx_jalali_identity [jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type] WHERE Jalali tuple is complete (unique) @L40
- uq_market_daily_jalali_identity [company_id, jalali_year, jalali_month, jalali_day] WHERE Jalali tuple is complete (unique) @L40
- uq_report_current_version [report_id] WHERE is_current_version IS TRUE (unique) @L51
- uq_company_template_report_type [company_id, report_type_id] WHERE scope_type = 'COMPANY' (unique) @L52
- uq_industry_template_report_type [industry_code, report_type_id] WHERE scope_type = 'INDUSTRY' (unique) @L54
- uq_company_template_one_approved [template_id] WHERE status = 'APPROVED' (unique) @L126
- ix_company_template_version_status [template_id, status, version_number] (non-unique) @L132
- ix_template_extraction_span_column_row [node_id, source_column_index, start_row] (non-unique) @L298- Source-level check names and counts reconcile to 75 CheckConstraint declarations, 38 UniqueConstraint declarations and 9 explicit Index declarations. This is a declaration inventory; it does not evaluate every CHECK predicate's semantic correctness or prove migration parity.
- Corrections required when reusing earlier summaries: replace “16 inline unique=True” with “9 Column(unique=True) declarations; seven additional unique=True occurrences belong to Index declarations.” The total number of unique indexes remains seven across the nine explicit Index declarations.
- Remaining exact review: compare each CHECK expression and each named UNIQUE/index column set and partial predicate against the DDL in clean-install v1–v18 and legacy-v9 v10–v19; include migration-only indexes/triggers and owner-provided physical schema. No physical-schema inference is permitted.
- Source identity: current 13 model blobs as recorded in DB-WL-042; current MigrationRunner blob aa22b39f6509f2e876cccca48c030fdfc4d2c217.
- Disposition: corrects declaration terminology and completes named model UNIQUE/CHECK/INDEX source listing. Task 001 and Task 013 remain open; no Task status/acceptance checkbox changes.
- Verification boundary: GitHub source inspection only. No DB opened, no Inspector/PRAGMA, migration or test executed; no schema/data/code changed.


## DB-WL-047 — Historical Task-register count discrepancy audit (Task 001 / G-008) (2026-12-12)

- Task: 001 / Batch A; examined the authority packet, Outcome-first redesign blueprint and Git history of DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md to narrow the 38-versus-36 count discrepancy.
- Current authoritative packet evidence: the dashboard states 38 Tasks, currently 12 DONE / 26 PARTIAL / 0 OPEN. The Outcome-first blueprint's checklist extraction identifies 34 unique IDs (11 DONE / 23 PARTIAL), then separately finds Task 034 / DB-ING-007 DONE and Task 035 / DB-ING-008 PARTIAL, giving 36 identified Tasks (12 DONE / 24 PARTIAL). The blueprint explicitly says it found no Task 036 or 037 definition in current Master Packet text.
- Full-text ID scan of current Master Packet finds 33 unique literal “Task NNN” IDs (001–035 with gaps plus 038); the checklist subset has 34 unique IDs (001–033 plus 038), and the full-text-only additions are 034 and 035. No literal Task 036 or Task 037 is present.
- Historical context: Master Packet commit 55b8c17c974a74132e08a0807f51111c0ea7ca83 added Task 038 / DB-IMPL-002 and changed the dashboard from 11 DONE / 26 PARTIAL / 0 OPEN (37 counted) to 11 DONE / 26 PARTIAL / 1 OPEN (38 counted). Later §9.220 closes Task 038 and increments DONE to 12, retaining 38 total. This establishes when the dashboard denominator reached 38, but it does not identify the two additional PARTIAL task definitions missing from the 36-ID Outcome-first inventory.
- Historical search: inspected all five pages (471 commits) returned by the GitHub commit-history endpoint for DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md; no commit message identifies “Task 036” or “Task 037”. Repository code search for those exact task labels returned no results. DB-DES-036 and DB-DES-037 do exist as design artifacts, but current packet text treats them as design documents, not formal Task definitions; they must not be substituted as the missing task identities.
- Disposition: G-008 is narrowed but **not resolved**. Evidence supports 36 identified formal Task IDs and a dashboard total of 38; two formal task identities remain unsupported by the current packet and inspected history. No IDs are invented, no task status is altered, and the dashboard is not edited. Reconciliation still requires an owner-authoritative historical register or explicit owner decision that the denominator should be corrected.
- Source references: DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md current blob 7a94d46369d92222d814c7ede62f430d2ff05ccd; DB_OUTCOME_FIRST_REMAINING_TASK_REDESIGN_V1.md current blob 9a6baeb293fcff9de686eb4cba0a8d11690cffef; Task 038 registration commit 55b8c17c974a74132e08a0807f51111c0ea7ca83.
- Disposition impact: Task 001 remains PARTIAL. The source-file classification and ORM/migration crosswalk advances are evidence for Batch A, but the missing two Task identities, owner-only installed DB state and owner-run acceptance remain open.
- Verification boundary: GitHub document and commit-history inspection only. No Master Packet change, no task register mutation, no DB/test/migration execution, and no schema/data/code change.


## DB-WL-048 — CHECK NULL-semantics review and candidate enforcement gaps (Task 001 / Batch A) (2026-12-12)

- Scope: continued source-only semantic review of the 75 active ORM CheckConstraint declarations, focusing on nullable operands and SQLite CHECK three-valued logic; compared candidate gaps with the corresponding migration SQL and trigger families.
- SQLite semantic rule applied: a CHECK rejects a row when its expression evaluates to numeric zero; an expression evaluating to NULL is not a violation. Therefore nullable operands inside comparisons/functions must be handled explicitly when the constraint intends to require a value.
- Four concrete candidate gaps were identified in active model declarations:
  1. `canonical_financial_facts.chk_canonical_fact_basis` (`src/models/canonical.py`): the DURATION branch uses `duration_basis IN ('YTD','STANDALONE')` without an explicit `duration_basis IS NOT NULL`. For DURATION + NULL, the full OR expression can evaluate to NULL and pass SQLite CHECK. The model column is nullable. No matching dedicated trigger was found in MigrationRunner; migration 9 creates the canonical table from Base metadata, while later v16 triggers concern value-conversion policy, not duration basis.
  2. `canonical_financial_periods.chk_canonical_period_month_length_semantics` (`src/models/canonical.py`): the INSTANT branch uses `months_length = 0`; because `months_length` is nullable, INSTANT + NULL can make the full expression NULL and pass. The separate nonnegative check explicitly permits NULL. No migration trigger found that closes this case.
  3. `company_table_template.chk_company_template_scope` (`src/models/template_catalog.py`): the INDUSTRY branch compares nullable `industry_code = 'BANK'` without an explicit `industry_code IS NOT NULL`. INDUSTRY + company_id NULL + industry_code NULL can yield NULL for the full CHECK and pass SQLite. Migration 17's table rebuild reproduces the same CHECK expression; no corresponding scope trigger was found.
  4. `company_table_template_version.chk_template_version_lifecycle_fields` (`src/models/template_catalog.py`): APPROVED and RETIRED branches call `length(trim(approved_by)) > 0` / `length(trim(retired_by)) > 0` on nullable columns. If the actor is NULL while the other branch predicates are satisfied, the branch may evaluate to NULL and the whole CHECK can pass. The migration lifecycle/approval triggers inspected enforce transition and approval-reference conditions but do not visibly add explicit non-NULL actor checks.
- These are source-level semantic findings, not claims about a particular installed database. Their practical effect depends on the actual SQLite DDL installed and whether relevant migrations were applied. They should be treated as candidate defects requiring owner acceptance and regression cases before schema changes.
- Other nullable CHECK patterns reviewed in this pass were not automatically classified as defects where NULL is expressly valid or predicates use total IS NULL / IS NOT NULL tests. This entry does not claim that every one of the 75 expressions has completed semantic proof; remaining CHECKs and full lineage parity still require continued review.
- Migration context: clean-install v1–v18 and legacy-v9 continuation v10–v19 remain separate. Canonical schema creation is metadata-based in the canonical-writer migration; Template Catalog is created from metadata in its catalog migration and its shared-scope CHECK is recreated in migration 17. SQLite-only trigger enforcement in v10/v12–v17 is additive to ORM metadata and must not be inferred from Base.metadata alone.
- Source identities inspected: canonical.py blob 08dc38c1d436a8314266f40de2134221936cac22; template_catalog.py blob 4b4dad9da98c772ee8f483c8565fbd326ef64c06; MigrationRunner blob aa22b39f6509f2e876cccca48c030fdfc4d2c217.
- Disposition: records four candidate CHECK NULL-semantics gaps for owner review; no migration, model, plan, or task-status change. Task 001 remains PARTIAL.
- Verification boundary: GitHub source inspection only. No SQLite database opened, no DDL executed, no PRAGMA/Inspector run, no tests run, and no production or installed-schema state claimed.


## DB-WL-049 — Migration-only index and trigger inventory crosswalk (Task 001 / Batch A) (2026-12-12)

- Scope: enumerated explicit index and trigger DDL in MigrationRunner and mapped it to the clean-install v1–v18 sequence and the separate legacy-v9 v10–v19 continuation. This is a source-code inventory, not an installed-object count.
- Explicit migration-created indexes not represented as same-name explicit model Index declarations:
  - `uq_company_ticker` on `companies(ticker)` (unique; preflight rejects duplicate ticker values).
  - `uq_company_codal_symbol` on `companies(codal_symbol)` WHERE `codal_symbol IS NOT NULL` (unique partial; preflight rejects duplicate non-NULL values).
  - `uq_derived_input_normalized_source_role` on `derived_financial_fact_inputs(derived_fact_id, normalized_fact_id, input_role)` WHERE `normalized_fact_id IS NOT NULL`.
  - `uq_derived_input_derived_source_role` on `derived_financial_fact_inputs(derived_fact_id, derived_input_fact_id, input_role)` WHERE `derived_input_fact_id IS NOT NULL`.
- Migration-created indexes that do have model counterparts and must be compared by exact predicate/columns rather than counted as additional independent indexes:
  - `uq_report_current_version` (v4; partial current-version unique index).
  - `uq_market_daily_jalali_identity` and `uq_fx_jalali_identity` (v10; partial Jalali identity unique indexes).
  - `uq_company_template_report_type` and `uq_industry_template_report_type` (v13 metadata declarations and v17 explicit recreation after table rebuild).
  - Template Catalog's `uq_company_template_one_approved` and non-unique status/extraction-span indexes are declared in model metadata at catalog creation; they are not extra v17 indexes.
- Trigger families found in source:
  - v10: Market/FX Jalali tuple-completeness INSERT/UPDATE guards (4 triggers).
  - v11: Company software-use-start immutability and no-delete guards; share-observation append-only UPDATE/DELETE guards; share-observation insertion chronology and supersession identity guards (6 triggers).
  - v12: valid Jalali date INSERT/UPDATE guards for Market, FX, canonical-period start/end, share-observation effective date and software-use start (12 triggers); canonical-period date-order INSERT/UPDATE guards (2). These are additional calendar-validity checks beyond the simpler ORM month/day bounds.
  - v13: canonical report-type INSERT/UPDATE guards; template identity UPDATE/DELETE guards; report-type DELETE/UPDATE guards; template-version DELETE/immutability/lifecycle/approval/supersession guards; node-parent and header-binding INSERT/UPDATE guards; inherited-header local-range/slot guards; and DRAFT-only INSERT/UPDATE/DELETE guards across seven Template Catalog child tables. The DRAFT-only loop generates 21 triggers; the full v13 family generates 40 named trigger instances.
  - v14: replaces template-version immutability trigger and adds/recreates node-parent, header-binding and inherited-header guards, parent-bounds update guard, extraction-span overlap INSERT/UPDATE guards, span BODY-range INSERT/UPDATE guards and span-to-slot INSERT/UPDATE guards (16 trigger instances in this migration body).
  - v15: cross-node span ownership INSERT/UPDATE guards; BODY-range UPDATE/DELETE guards; slot-span UPDATE/DELETE guards; header-binding UPDATE/DELETE guards (8 trigger instances).
  - v16: canonical fact conversion-policy INSERT/UPDATE guards (2 triggers).
  - v17: drops/recreates the template identity UPDATE/DELETE guards and template-version approval guard after the shared-scope root-table rebuild (3 trigger instances; names overlap v13 and are replacements, not additional final names).
- Distinct lineages: clean install uses v1–v18; a legacy database whose v9 was source metadata uses v10–v19. The same migration functions are reused with shifted versions/names. Do not sum both paths as though one database executes both.
- Crosswalk caveats:
  - v10 rate-table rebuild preserves pre-existing table indexes/triggers by extracting and replaying their SQL; that is preservation logic, not a fixed list of repository-created objects.
  - Migration 12 and template migrations 10/13–17 explicitly reject non-SQLite dialects. Their trigger DDL is therefore conditional on the migration path/dialect and cannot be generalized to every DBMS.
  - Migration 18 removes retired Forecast output tables and does not add schema enforcement objects.
  - The source trigger count is not evidence of the installed trigger count; only an owner-provided DB catalog inventory can establish physical state.
- Source identity: MigrationRunner blob aa22b39f6509f2e876cccca48c030fdfc4d2c217; entity.py blob d957b06725cbdfc85134a60bde2b5ae469a5c431; model Index inventory as DB-WL-046.
- Disposition: completes a first source-level migration-only index/trigger family crosswalk. Exact DDL parity and final physical inventory remain open. Task 001 remains PARTIAL; no task status or migration code changed.
- Verification boundary: GitHub source inspection only. No DB opened, no migration run, no PRAGMA/Inspector executed, no tests run, and no installed-schema claim made.


## DB-WL-050 — Additional canonical fact CHECK NULL-semantics defect candidate (Task 001 / Batch A) (2026-12-12)

- Scope: extended the nullable-operand review beyond the four cases recorded in DB-WL-048, inspecting the active normalized/market/FX/template model CHECK expressions and their nullable column declarations.
- Fifth candidate gap identified: `canonical_financial_facts.chk_canonical_fact_value_state` in `src/models/canonical.py`. The expression is `(value_state = 'REPORTED_VALUE' AND value_integer IS NOT NULL) OR (value_state = 'ZERO_FALLBACK' AND value_integer = 0) OR (value_state = 'REPORTED_NULL' AND value_integer IS NULL)`, while `value_integer` is nullable. For `value_state='ZERO_FALLBACK'` with `value_integer=NULL`, the second branch evaluates to NULL; with the other branches false, the complete CHECK can evaluate to NULL and SQLite accepts it. The same expression can also yield NULL for `value_state='REPORTED_VALUE'` with a NULL integer, rather than rejecting that invalid state. The intended state/value matrix appears to require a non-NULL integer for REPORTED_VALUE and ZERO_FALLBACK, and zero specifically for ZERO_FALLBACK; the CHECK should make those requirements explicit (for example, by adding `value_integer IS NOT NULL` to those branches).
- Migration crosswalk: canonical tables are created from active Base metadata in the canonical-writer migration (v9 clean-install / v10 legacy-v9 continuation). The inspected later canonical triggers in v16 enforce value-conversion policy only; no dedicated trigger in MigrationRunner was found that adds the missing value-state/integer non-NULL rule. Thus the candidate is present in the model expression and is not visibly compensated by a later migration trigger.
- Additional negative review: the nullable CHECK operands in `chk_mapping_confidence`, `chk_mapping_composition_role`, `chk_template_header_level`, `chk_template_header_range_level`, `chk_template_header_binding_source`, and `chk_template_header_definition_version` are explicitly guarded with `IS NULL` / `IS NOT NULL` logic or intentionally allow NULL; they were not classified as the same defect. The market/FX Jalali completeness expressions use total NULL predicates, with stronger real-date validation supplied by v12 triggers on SQLite.
- Source identities inspected: canonical.py blob 08dc38c1d436a8314266f40de2134221936cac22; normalized.py blob 288c826ff960276d4127b129a30b806482a0e298; template_catalog.py blob 4b4dad9da98c772ee8f483c8565fbd326ef64c06; market.py blob a9d180be71544146aabf3d32f6f1253a3be0f758; fx.py blob 28f30f952f1916ea0deb30d1a5acb7a4a1cabfc2; MigrationRunner blob aa22b39f6509f2e876cccca48c030fdfc4d2c217.
- Disposition: DB-WL-048 now has a fifth candidate CHECK NULL-semantics gap to review with the owner. No schema/model/migration change is made; no regression test has been executed or claimed. Task 001 remains PARTIAL.
- Verification boundary: source-only GitHub inspection. No SQLite database opened, no DDL executed, no PRAGMA/Inspector run, no tests run, and no production/installed-schema state inferred.


## DB-WL-051 — CHECK-to-DDL parity spot-check for candidate gaps (Task 001 / Batch A) (2026-12-12)

- Scope: traced the previously identified nullable-CHECK candidates to their actual migration construction paths, distinguishing metadata-generated DDL from hand-written table-rebuild DDL.
- Canonical tables: `_apply_canonical_jalali_excel_schema` imports the canonical model declarations and calls metadata table creation; no independent hand-written canonical CHECK expression was found in that migration. Consequently, the five canonical candidate CHECKs recorded across DB-WL-048 and DB-WL-050 flow directly from the model metadata on both supported v9 lineages (clean-install v9; legacy-v9 continuation v10). This confirms source-path propagation, not the contents of any installed database.
- Template root scope: `_apply_shared_bank_template_scope` (clean-install v17 / legacy-v9 continuation v18) rebuilds `company_table_template` with a hand-written `chk_company_template_scope` expression. The SQL reproduces the model's nullable comparison `industry_code='BANK'` without an explicit `industry_code IS NOT NULL`; the candidate therefore persists across the explicit rebuild rather than being corrected there.
- Template version lifecycle: the catalog migration creates `CompanyTableTemplateVersion` from model metadata; no same-named CHECK text was found in the runner's raw SQL. The later lifecycle/approval triggers are separate transition guards and do not rewrite the table CHECK. The nullable actor expressions remain a candidate in the metadata-created CHECK.
- Exact evidence boundary: runner blob aa22b39f6509f2e876cccca48c030fdfc4d2c217; canonical model blob 08dc38c1d436a8314266f40de2134221936cac22; template model blob 4b4dad9da98c772ee8f483c8565fbd326ef64c06.
- Disposition: strengthens source-lineage evidence for the five canonical CHECK candidates and the Template Catalog scope/lifecycle candidates; no source schema change or test claim. Task 001 remains PARTIAL.
- Verification boundary: source-code and migration-path inspection only. No SQLite DB opened, no DDL executed, no migration/test run, and no installed-schema assertion made.


## DB-WL-052 — Completion pass on nullable CHECK operands and correction to value-state analysis (Task 001 / Batch A) (2026-12-12)

- Scope: reviewed all 75 active model CheckConstraint expressions against the nullability of their referenced columns, including the remaining canonical, normalized, period, share-history, market/FX and Template Catalog declarations.
- Confirmed nullable-operand cases requiring explicit semantic treatment:
  - `chk_canonical_period_month_length_semantics`: `months_length` is nullable and NULL is explicitly allowed for DURATION, but INSTANT + NULL makes the expression NULL and can pass; INSTANT requires exactly zero.
  - `chk_canonical_fact_basis`: `duration_basis` is nullable; DURATION + NULL can produce NULL for the CHECK and pass although the DURATION branch enumerates YTD/STANDALONE.
  - `chk_canonical_fact_value_state`: `value_integer` is nullable; ZERO_FALLBACK + NULL makes the expression NULL and can pass although ZERO_FALLBACK requires integer zero. REPORTED_NULL + NULL is explicitly valid.
  - `chk_company_template_scope`: nullable `industry_code) participates in equality to BANK in the INDUSTRY branch without an explicit non-NULL test; INDUSTRY with both scope references NULL can produce NULL and pass.
  - `chk_template_version_lifecycle_fields`: nullable `approved_by` / `retired_by` are used in `length(trim(...)) > 0`; APPROVED with NULL approved_by, or RETIRED with NULL retired_by under otherwise matching branch fields, can produce NULL and pass.
- Correction to DB-WL-050: the earlier sentence suggesting REPORTED_VALUE + NULL could pass was too broad. With the exact expression, REPORTED_VALUE + NULL makes its branch FALSE because `value_integer IS NOT NULL` is FALSE, while the other state branches are FALSE; the full expression is FALSE and is rejected. The actual candidate is ZERO_FALLBACK + NULL. DB-WL-050's broader description is superseded by this precise case.
- Remaining reviewed nullable patterns were not classified as defects where NULL is deliberately valid or explicitly guarded: mapping confidence/composition role, optional metric statement type, optional Template header level/definition version/source-node, optional supersession reference, and DURATION months_length. Non-nullable operands in the remaining CHECKs do not create this specific SQLite UNKNOWN-pass condition under the declared model schema.
- Review disposition: this is a complete source-level nullable-operand screening of the 75 active CHECK declarations, not a proof of every expression's business semantics or of installed DDL. Five candidate gaps remain (three canonical, two Template Catalog). The previously recorded candidate count in DB-WL-048 should be read together with this correction and DB-WL-050; the canonical fact value-state case is refined, not an additional sixth case.
- Source identities: canonical.py 08dc38c1d436a8314266f40de2134221936cac22; template_catalog.py 4b4dad9da98c772ee8f483c8565fbd326ef64c06; normalized.py 288c826ff960276d4127b129a30b806482a0e298; canonical_share.py 0bec9aa7fbfa161452fcb6f345857fdcec292501; market.py a9d180be71544146aabf3d32f6f1253a3be0f758; fx.py 28f30f952f1916ea0deb30d1a5acb7a4a1cabfc2; period.py 31991c414906e31a6d80d52aefaa20beb016606; normalized_provenance.py 105d665af9120d8f1587f4353cb06cd078debab0.
- Disposition: records the full nullable-operand pass and explicit correction; no model, migration, plan, or task status changed. Task 001 remains PARTIAL.
- Verification boundary: source-only GitHub inspection. No DB opened, no DDL executed, no migration or test run, and no installed-schema/production claim.


## DB-WL-053 — DDL parity and trigger-compensation review for nullable CHECK candidates (Task 001 / Batch A) (2026-12-12)

- Scope: traced all five candidate CHECK gaps from DB-WL-052 through the actual migration functions, including table creation/rebuild DDL, trigger guards, migration preflights, and both supported migration lineages.
- Canonical table construction:
  - `_apply_canonical_jalali_excel_schema` creates `canonical_financial_periods` and `canonical_financial_facts` from `Base.metadata`; it does not restate their CHECK expressions in raw SQL. The five canonical CHECK candidates (three distinct constraints: period month-length semantics, fact duration basis, and fact value state) therefore enter the clean-install path at migration 9 and the legacy-v9 continuation at migration 10.
  - Later canonical trigger families do not close these cases. Migration 12's canonical-period triggers validate Jalali date validity and start/end ordering, not `months_length` semantics. Migration 16's fact triggers validate `value_conversion_policy` against Metric value type, not `duration_basis` or the `value_state/value_integer` matrix. No matching INSERT/UPDATE trigger was found for these nullable CHECK operands.
- Template Catalog construction and guards:
  - `_apply_company_report_template_catalog` creates `company_table_template` and `company_table_template_version` from model metadata. This is clean-install migration 13 and legacy-v9 continuation migration 14.
  - The lifecycle transition trigger only restricts allowed status transitions; the immutability trigger freezes lifecycle fields after APPROVED/RETIRED; the approval guard validates approval reference/scope. None adds an explicit non-NULL check for `approved_by` when APPROVED or `retired_by` when RETIRED. Thus these triggers do not compensate for `chk_template_version_lifecycle_fields`.
  - `_apply_shared_bank_template_scope` is clean-install migration 17 and legacy-v9 continuation migration 18. Its hand-written table-rebuild DDL repeats `(scope_type='INDUSTRY' AND company_id IS NULL AND industry_code='BANK')` without `industry_code IS NOT NULL`, preserving the nullable CHECK candidate for `chk_company_template_scope`.
  - Additional preflight observation: the migration's existing-row validation uses `WHERE NOT (<scope expression>)`. Under SQLite three-valued logic, a NULL result makes `NOT(NULL)` remain NULL and does not select the row. Consequently, this preflight is not a reliable detector of an INDUSTRY row whose nullable `industry_code` is NULL; it is not a compensating guard for the CHECK gap. This is a source-level control-flow observation, not evidence that such a row exists.
- Lineage crosswalk confirmed from `_migration_list` and `_legacy_v9_recovery_migration_list`: clean install v1–v18; legacy-v9 continuation v10–v19. The shared migration functions have shifted version numbers and distinct names; the two histories must not be combined as one execution path.
- Candidate disposition after parity review:
  1. `canonical_financial_periods.chk_canonical_period_month_length_semantics`: no migration trigger compensation found.
  2. `canonical_financial_facts.chk_canonical_fact_basis`: no migration trigger compensation found.
  3. `canonical_financial_facts.chk_canonical_fact_value_state`: no migration trigger compensation found; the precise nullable candidate remains ZERO_FALLBACK + NULL only, as corrected in DB-WL-052.
  4. `company_table_template.chk_company_template_scope`: raw rebuild preserves the nullable comparison; no trigger compensation found; migration preflight has the same UNKNOWN blind spot.
  5. `company_table_template_version.chk_template_version_lifecycle_fields`: lifecycle/approval triggers do not enforce the missing actor non-NULL predicates.
- Source identity: MigrationRunner blob aa22b39f6509f2e876cccca48c030fdfc4d2c217; canonical.py blob 08dc38c1d436a8314266f40de2134221936cac22; template_catalog.py blob 4b4dad9da98c772ee8f483c8565fbd326ef64c06.
- Disposition: completes the targeted migration DDL/trigger-compensation pass for the five nullable CHECK candidates. This does not prove all CHECK semantics or installed DDL. No model, migration, plan, or task-status change. Task 001 remains PARTIAL.
- Verification boundary: GitHub source inspection only. No SQLite DB opened, no DDL executed, no PRAGMA/Inspector run, no migration/test executed, and no installed-schema or production-state claim.


## DB-WL-054 — Migration-only trigger/index inventory and lineage crosswalk (Task 001 / Batch A) (2026-12-12)

- Scope: inventoried literal and dynamically generated trigger/index DDL in `src/migrations/runner.py`; grouped enforcement by migration function and checked rebuild preservation/recreation behavior. Source blob: `aa22b39f6509f2e876cccca48c030fdfc4d2c217`.
- Migration-only explicit index DDL: 9 unique indexes found in the runner (no non-unique CREATE INDEX statement in this file):
  - v4: `uq_report_current_version` (partial; one current ReportVersion per report).
  - v9: `uq_company_ticker`, `uq_company_codal_symbol` (partial on non-NULL CODAL symbol).
  - v10: `uq_market_daily_jalali_identity`, `uq_fx_jalali_identity` (partial on complete Jalali tuples).
  - v12: `uq_derived_input_normalized_source_role`, `uq_derived_input_derived_source_role` (partial on non-NULL source FK).
  - v17: `uq_company_template_report_type`, `uq_industry_template_report_type` (partial by COMPANY / INDUSTRY scope).
  - The two template indexes are created again by the shared-scope table rebuild function; in the legacy-v9 continuation that function runs at v18 rather than v17. Metadata-declared indexes/unique constraints are outside this migration-only explicit-index count.
- Migration-only trigger families (dynamic INSERT/UPDATE/DELETE variants are listed by family, not counted as a single trigger):
  - v10 / legacy continuation v11: Market/FX Jalali identity completeness guards (`trg_market_jalali_identity_{insert,update}_complete`, `trg_fx_jalali_identity_{insert,update}_complete`).
  - v11 / legacy continuation v12: Company software-use-start immutability/no-delete; canonical share observations append-only UPDATE/DELETE guards; share-observation insert effective-date and supersession-identity guards.
  - v12 / legacy continuation v13: Jalali-valid INSERT/UPDATE guards for Market, FX, canonical period start/end, canonical share effective date, and company software-use-start date; canonical-period start/end ordering INSERT/UPDATE guards.
  - v13 / legacy continuation v14: canonical report-type INSERT/UPDATE support guards; template root identity UPDATE/DELETE guards; report-type catalog UPDATE/DELETE guards; template-version DELETE, immutable-field, lifecycle-transition, approval-scope, and supersession INSERT guards; template-node parent INSERT/UPDATE and inherited-header binding INSERT/UPDATE guards; local-header-range/column-slot prohibition under inherited bindings; DRAFT-only INSERT/UPDATE/DELETE guards for worksheet, layout node, node range, header binding, header cell, column slot, and extraction span.
  - v14 / legacy continuation v15: replaces template-version immutability guard; reasserts parent-node and inherited-header guards; adds parent-bounds UPDATE guard, extraction-span same-node overlap INSERT/UPDATE guards, extraction-span body-range and slot-binding INSERT/UPDATE guards.
  - v15 / legacy continuation v16: extraction-span cross-node overlap INSERT/UPDATE guards; body-range UPDATE/DELETE guards; column-slot UPDATE/DELETE guards; header-binding UPDATE/DELETE guards protecting persisted spans.
  - v16 / legacy continuation v17: canonical-fact conversion-policy INSERT/UPDATE guards. These are not guards for the other fact CHECK candidates identified in DB-WL-052.
  - v17 / legacy continuation v18: shared-scope rebuild recreates template-root identity UPDATE/DELETE guards and approval-scope UPDATE guard after replacing the root table.
- Rebuild behavior:
  - The FX table rebuild helper used by v10 captures existing SQL-backed indexes and triggers attached to each rebuilt FX table from `sqlite_master`, then replays those objects after table replacement. This is broader than only recreating migration-owned objects, but it is limited to the rebuilt table's SQL-backed objects.
  - The shared template-root rebuild does not generically snapshot/replay all attached indexes/triggers. It explicitly drops the approval guard before the rebuild, recreates the two scope-specific partial unique indexes, recreates the root identity UPDATE/DELETE guards, and recreates the approval guard. No evidence in source that arbitrary caller-created root-table triggers/indexes are preserved by this rebuild; do not assume preservation.
  - The final Forecast-output removal migration checks FK/view/trigger dependencies before dropping the two retired Forecast tables; it is a destructive-operation safety preflight, not a trigger/index inventory or recreation mechanism.
- Lineage: clean-install migration versions v1–v18; legacy-v9 continuation v10–v19. Function-level controls above are reused with shifted version numbers as shown; do not treat both sequences as one database history.
- Disposition: migration-only explicit index inventory and principal trigger-family crosswalk recorded. This is not a live `sqlite_master` inventory and does not establish which objects exist in any installed DB. No model/migration/plan/task-status change; Task 001 remains PARTIAL.
- Verification boundary: GitHub source inspection only. No database opened, no PRAGMA/index/trigger introspection against an installed file, no migration or tests run.


## DB-WL-055 — Explicit migration-index versus ORM declaration parity (Task 001 / Batch A) (2026-12-12)

- Scope: compared all nine explicit `CREATE [UNIQUE] INDEX` names in MigrationRunner with active ORM declarations and the corresponding migration function bodies. Source identities: runner `aa22b39f6509f2e876cccca48c030fdfc4d2c217`; report.py `7ce0bddf3deaa971d6746e3b57a42fea6ab9999e`; entity.py `d957b06725cbdfc85134a60bde2b5ae469a5c431`; market.py `a9d180be71544146aabf3d32f6f1253a3be0f758`; fx.py `28f30f952f1916ea0deb30d1a5acb7a4a1cabfc2`; normalized.py `288c826ff960276d4127b129a30b806482a0e298`; template_catalog.py `4b4dad9da98c772ee8f483c8565fbd326ef64c06`.
- Parity matrix:
  - `uq_report_current_version` (migration 4): parity exists as a named partial unique ORM Index in `ReportVersion`; runner additionally performs duplicate-current preflight before ensuring the index. On a clean current-model baseline the index can already be present; migration 4 is also the forward guard for schemas where it is absent.
  - `uq_company_ticker` (migration 9): no equivalent unique ORM declaration. `Company.ticker` is non-NULL but not declared unique in `entity.py`; the migration adds a unique index after duplicate preflight. This is a material migration-vs-model enforcement seam.
  - `uq_company_codal_symbol` (migration 9): no equivalent unique ORM declaration. `Company.codal_symbol` is nullable and not declared unique; migration adds a partial unique index for non-NULL values after duplicate preflight. This is a material migration-vs-model enforcement seam.
  - `uq_market_daily_jalali_identity` (migration 10): parity exists as a named partial unique ORM Index in `MarketDaily`; migration ensures it after checking complete-tuple duplicates/partial tuples. Migration 12 separately adds INSERT/UPDATE completeness and real-date triggers.
  - `uq_fx_jalali_identity` (migration 10): parity exists as a named partial unique ORM Index in `FXRate`; migration ensures it after duplicate/partial-tuple preflight. The FX rebuild helper preserves SQL-backed indexes/triggers attached to the rebuilt table.
  - `uq_derived_input_normalized_source_role` and `uq_derived_input_derived_source_role` (migration 12): neither named partial index exists in ORM metadata. The ORM has one four-column `uq_derived_fact_input` UniqueConstraint over both nullable source columns. Because SQLite UNIQUE permits multiple rows when any indexed component is NULL, that composite constraint does not independently enforce uniqueness for either populated source branch. The two migration partial unique indexes enforce branch-specific uniqueness on (derived_fact_id, source_id, input_role), after duplicate preflight. These are material migration-only invariants, not redundant duplicates.
  - `uq_company_template_report_type` and `uq_industry_template_report_type` (migration 17; legacy continuation 18): parity exists as the two named partial unique ORM Indexes in `CompanyTableTemplate`. The shared-scope rebuild recreates them explicitly after replacing the root table.
- Summary: of nine explicit migration index names, five have matching named ORM Index declarations (ReportVersion current-version; MarketDaily Jalali; FX Jalali; two template scope indexes). Four do not (Company ticker, Company CODAL symbol, and the two Derived-input source-branch indexes). The four gaps are not all the same kind: two are identity uniqueness rules added only by migration; two are NULL-aware source-branch uniqueness guards whose omission from ORM metadata means a metadata-only schema build is not equivalent to the migrated SQLite schema.
- Version lineage: clean install v1–v18; legacy-v9 continuation v10–v19. Migration 9 is v9 in clean lineage and v9 is the historical discriminator before the continuation begins at v10; migration 10 onward controls listed above shift by one in the legacy continuation where applicable.
- Disposition: records the source-level ORM/migration index parity seam. No claim that a metadata-only create_all database is an accepted deployment path; no schema/model changes proposed in this audit entry. Task 001 remains PARTIAL.
- Verification boundary: GitHub source inspection only. No live SQLite index_list/index_xinfo, no installed schema inventory, no migration/test execution, and no production-state claim.


## DB-WL-056 — Source-test coverage crosswalk for migration-only and ORM-parity indexes (Task 001 / Batch A) (2026-12-12)

- Scope: mapped the source-level index/trigger findings from DB-WL-054/055 to existing test definitions and documented what those tests do and do not prove. No tests were executed in this review.
- Existing focused coverage:
  - Company identity indexes from migration 9: `src/tests/test_task017_model_constraints.py::test_company_required_fields_industry_fk_and_supported_uniqueness` explicitly invokes `_apply_canonical_jalali_excel_schema`, then tests duplicate ticker rejection, duplicate non-NULL CODAL symbol rejection, and acceptance of multiple NULL CODAL symbols. This is direct behavioral coverage of both migration-created indexes, but it invokes the function directly rather than upgrading both full migration lineages.
  - Derived-input source-branch indexes from migration 12: `src/tests/test_migration_12_constraints.py::test_migration12_partial_indexes_enforce_both_source_branches` checks duplicate rejection independently for normalized and derived source branches; `test_migration12_fails_closed_on_preexisting_duplicate_inputs` checks duplicate preflight, no v12 ledger entry, no index installation, and preservation of existing rows. This is direct SQL-level behavioral coverage on the clean-install migration path.
  - Market/FX and Jalali guards: `src/tests/test_migration_12_constraints.py` covers existing-invalid-date preflight, accepted/rejected Jalali values, library parity across supported years, INSERT/UPDATE invalid-date guards across Market/FX/Canonical/Share/Lifecycle tables, period ordering, and migration idempotence/schema-object preservation. `src/tests/test_market_fx_atomic_ingestion.py` exercises duplicate/replay/conflict behavior through ingestion services and independent sessions, but its fixture uses `Base.metadata.create_all`; it is not by itself proof of the migration-created physical index DDL.
  - Current ReportVersion index: `src/tests/test_stage1_database_integrity.py` covers clean upgrade through v18, index presence on bootstrap, and rejection of two current versions. `src/tests/test_task017_model_constraints.py` also covers version/current uniqueness at the model level.
  - Template scope/lifecycle: `src/tests/test_template_catalog_repository.py` covers the shared-scope migration rebuild and preservation of the version FK, company/report scope uniqueness, approval/lifecycle behavior, and historical-v9 trigger guards. `src/tests/test_historical_v9_recovery_lineage.py` covers clean and historical-v9 migration-lineage behavior and fail-closed preflight.
- Coverage boundary / remaining test gaps from inspected files:
  - No test in the inspected set explicitly compares the complete `sqlite_master` index SQL / `PRAGMA index_list` / `index_xinfo` output against the nine-index source manifest across both lineages.
  - Market/FX duplicate tests are meaningful behavior tests, but the inspected atomic-ingestion fixture creates tables from current ORM metadata rather than running MigrationRunner; therefore it does not independently establish the migration-only path or the clean-vs-legacy physical index parity.
  - The migration-12 partial-index test exercises the clean-install lineage. The inspected historical-v9 lineage tests establish upgrade/trigger behavior generally, but this review did not find a dedicated historical-v9 direct-SQL duplicate test for both derived-input partial indexes.
  - The template and company identity test coverage is behavioral; a complete exact-expression/index-predicate audit remains distinct from passing these tests.
- Existing documentation cross-check: `database/reports/DB_TEST_001_MODEL_MIGRATION_TESTS.md` states Task 017 remains PARTIAL and records that its focused owner command had not been run at the time of that report; `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md` separately records owner-reported focused template/historical-lineage tests (20 passed on 2026-12-03), while retaining Task 013 PARTIAL pending physical schema acceptance and remaining criteria. Those historical test reports are not a claim that this audit executed tests or that the latest full suite passed.
- Disposition: test-definition crosswalk added. Source tests provide useful behavioral coverage for several identified index/trigger controls, but do not close exact installed-schema inventory or all-lineage parity acceptance. Task 001 remains PARTIAL.
- Verification boundary: GitHub source and report inspection only. No pytest command, migration, database, PRAGMA, or live schema inspection was run.


## DB-WL-057 — Behavioral-test coverage review for five nullable CHECK candidates (Task 001 / Batch A) (2026-12-12)

- Scope: cross-checked the five nullable-operand CHECK candidates recorded in DB-WL-052/053 against the current relevant test definitions. This is a source/test-definition audit; no tests were run.
- Candidate-by-candidate result:
  1. `canonical_financial_periods.chk_canonical_period_month_length_semantics` — candidate: `INSTANT` with `months_length=NULL`. Inspected canonical writer fixtures cover valid INSTANT periods with `months_length=0`; migration-12 direct-SQL coverage also inserts an INSTANT period with 0. No inspected test inserts INSTANT + NULL or asserts that the database rejects it. The duration NULL branch is explicitly permitted by the CHECK and is not a negative case.
  2. `canonical_financial_facts.chk_canonical_fact_basis` — candidate: `DURATION` with `duration_basis=NULL`. Writer/admission tests exercise valid YTD and rejection of standalone where the bank periodic contract disallows it. The inspected direct database constraint test does not insert DURATION + NULL; no test was found that isolates this CHECK's SQL-UNKNOWN behavior.
  3. `canonical_financial_facts.chk_canonical_fact_value_state` — candidate: `ZERO_FALLBACK` with `value_integer=NULL`. `test_database_fact_identity_and_value_state_constraints_reject_null_dimension_bypass` does test and reject `REPORTED_VALUE + NULL`, but that is a different branch. The inspected tests cover valid ZERO_FALLBACK with integer zero and do not test ZERO_FALLBACK + NULL directly.
  4. `company_table_template.chk_company_template_scope` — candidate: `scope_type='INDUSTRY'` with `industry_code=NULL`. Template tests cover BANK industry scope, invalid non-BANK scope, shared-scope migration rebuild, and scope uniqueness. No inspected test directly inserts INDUSTRY + NULL industry_code and expects an IntegrityError. Existing migration rebuild test verifies a valid COMPANY-scope legacy row.
  5. `company_table_template_version.chk_template_version_lifecycle_fields` — candidates: APPROVED + NULL approved_by, and RETIRED + NULL retired_by (with remaining branch fields otherwise populated). Lifecycle tests exercise successful approval/retirement, immutable approved structure, and immutable retired approval audit. Those do not establish rejection of NULL actor fields on direct INSERT; no inspected test targets either NULL actor case.
- Existing adjacent coverage must not be overstated: writer validation can reject an input before the database CHECK is reached; a trigger may reject a later UPDATE without proving the INSERT CHECK branch; valid-path fixtures do not prove NULL rejection. The five candidate cases therefore remain unclosed by the inspected tests.
- Suggested acceptance evidence (not implemented here): add focused direct-SQL or ORM-flush negative cases for each exact NULL combination against both clean-install and legacy-v9 upgraded databases, asserting the failure is attributable to the relevant CHECK (or an explicitly documented compensating trigger). For lifecycle cases, seed otherwise-valid branch fields and vary only the relevant actor field to NULL.
- Disposition: the five candidates have now been mapped to specific test-coverage gaps. This strengthens the source-level risk register but does not establish that any installed database contains affected rows or that the candidate data currently exists. No model/migration/test files changed. Task 001 remains PARTIAL.
- Verification boundary: GitHub source inspection only. No pytest execution, migration, SQLite database, PRAGMA, or installed-schema inspection was performed.


## DB-WL-058 — Migration 2 legacy ALTER-column foreign-key parity gap (Task 001 / Batch A) (2026-12-12)

- Scope: compared the migration-2 legacy additive column path with current active ORM declarations and clean-install table creation. Source identities: runner `aa22b39f6509f2e876cccca48c030fdfc4d2c217`; normalized.py `288c826ff960276d4127b129a30b806482a0e298`; active test file test_stage1_database_integrity.py `38b364ff89fb5c18096439d76eb5ba01e9a65f8a`.
- Finding: `_apply_mapping_and_derived_schema` calls `_add_column_if_missing` for six legacy columns. Three current ORM columns carry ForeignKey declarations, but their migration-added SQL definitions do not:
  - `financial_metrics.parent_metric_id`: ORM declares `ForeignKey("financial_metrics.metric_id", ondelete="SET NULL")`; migration adds only `INTEGER`.
  - `normalized_financial_facts.raw_fact_id`: ORM declares `ForeignKey("raw_financial_facts.raw_fact_id")`; migration adds only `INTEGER`.
  - `normalized_financial_facts.mapping_decision_id`: ORM declares `ForeignKey("mapping_decisions.mapping_decision_id")`; migration adds only `INTEGER`.
- Consequence: on a legacy database where any of these columns is absent at migration 2, SQLite's additive ALTER path creates the column without the ORM-declared FK. Later `Base.metadata.create_all` calls do not retrofit constraints onto an existing table. The clean-install v1 path is different: `_apply_baseline` creates active non-canonical tables from current `Base.metadata`, so these FK declarations are present from table creation. Thus this is a lineage / pre-existing-schema-dependent DDL parity gap, not a claim that every database has missing FKs.
- Other migration-2 additions reviewed: `financial_metrics.statement_type`, `sign_convention`, `is_derived` and the above three columns. The first, third, and sign-convention definitions have no ORM FK counterpart; no FK parity issue is alleged for them. `normalized_financial_facts.raw_fact_id` and `mapping_decision_id` are nullable in the ORM and migration additions; the discrepancy is specifically referential enforcement.
- Test crosswalk: inspected `src/tests/test_stage1_database_integrity.py` covers clean-install through v18, legacy-v9 continuation through v19, Forecast removal, and current-report-version uniqueness. The inspected test definitions do not create a pre-migration-v2 legacy `financial_metrics` / `normalized_financial_facts` schema missing these columns and then assert the three FK definitions after upgrade. The inspected tests therefore do not close this migration-2 parity gap.
- Acceptance evidence needed: build a minimal pre-v2 legacy schema with the affected columns absent, run the migration path, then assert `PRAGMA foreign_key_list(financial_metrics)` and `PRAGMA foreign_key_list(normalized_financial_facts)` contain the three expected references and delete actions. Also test orphan insert rejection for each FK. This is a source-level recommendation only; no migration or test change was made.
- Disposition: confirmed source-level migration/model FK mismatch on the additive legacy path. Do not generalize to clean installs or all historical databases without physical inventory. Task 001 remains PARTIAL.
- Verification boundary: GitHub source and test-definition inspection only. No database, migration, pytest, PRAGMA, or installed-schema execution was performed.


## DB-WL-059 — Task 001 Package A ORM/migration parity closeout (2026-12-13)

- **Task/package:** Task 001 / DB-AUD-001; Package A.
- **Outcome:** Completed the planned source-level ORM ↔ migration comparison for clean-install migrations 10/13/17 and the historical-v9 continuation equivalents 11/14/18. Consolidated matrix: `database/reports/WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`.
- **Confirmed / conditional findings:** (1) migration-2 ALTER-added legacy FK omission on three columns, previously recorded in DB-WL-058; (2) Market/FX Jalali CHECK clauses declared by ORM are not added by migrations 5/6 ALTER statements, with migration-12 INSERT/UPDATE triggers providing compensating and stronger date validation; (3) migration-created `canonical_approvals` has server defaults for `is_active` and `scope_json` that ORM metadata does not declare; (4) migration-13 `canonical_report_versions.template_version_id` FK and ON DELETE action match ORM; (5) migration-17 template-root rebuild matches declared columns/FKs/CHECKs/partial unique indexes and recreates managed triggers, but does not generically preserve arbitrary external root indexes/triggers. Existing nullable CHECK / SQL-NULL candidates remain open for Package B.
- **Lineage:** Clean install 1–18; historical-v9 continuation 10–19 with the relevant function offsets documented in the matrix.
- **Source evidence:** `src/migrations/runner.py` functions `_apply_mapping_and_derived_schema`, `_apply_market_fx_approval_scope_schema`, `_apply_company_report_template_catalog`, `_apply_shared_bank_template_scope`, and `_apply_canonical_value_conversion_policy`; models `src/models/fx.py`, `src/models/market.py`, `src/models/canonical.py`, `src/models/template_catalog.py`.
- **Documentation:** Package A checklist marked complete in `DB_AUD_001_EXECUTION_PACKAGES_V1.md`; parity matrix created and committed. Package B is next. Official Task 001 status remains PARTIAL; no Master Packet status change is proposed in this package.
- **Verification boundary:** Source inspection and documentation only. No tests/migrations/SQLite DDL were executed; no local or operational database was inspected; no code/model/migration/test files were modified.
- **Baseline promotion:** Not proposed; findings and acceptance evidence move to Package B.


## DB-WL-060 — Task 001 Package B test-coverage and integrity-risk assessment (2026-12-13)

- **Task/package:** Task 001 / DB-AUD-001; Package B.
- **Outcome:** Completed source review mapping every Package A discrepancy to exact test evidence or an explicit coverage absence. Consolidated matrix: `database/reports/WAVE_W2_REPORT.md — absorbed test-coverage/risk evidence`.
- **Strong existing coverage:** clean-lineage direct-SQL Jalali INSERT/UPDATE triggers and date validity in `test_migration_12_constraints.py`; both derived-input partial-index branches and duplicate preflight; company ticker/CODAL uniqueness; template catalog repository/lifecycle behavior; synthetic historical-v9 continuation and template rebuild row/FK preservation.
- **Major uncovered cases:** no pre-v2 missing-column fixture for migration-2 FK additions and orphan rejection; no exact direct-SQL negative tests for the five nullable CHECK/SQL-UNKNOWN candidates; no historical-v9 direct-SQL Jalali invalid-date matrix; no explicit migrated-vs-metadata server-default comparison for canonical_approvals; incomplete rebuild-specific assertions for every template-root constraint/index/trigger and FX attached-object replay; no full FK/index inventory comparison across both lineages.
- **Risk prioritization:** P1/High — migration-2 FK gap, five nullable CHECK exact-NULL candidates, historical-v9 Jalali trigger parity. P2/Medium — P-A02 CHECK/trigger inventory and cross-lineage evidence, P-A03 server defaults, P-A05 template rebuild contract, post-migration direct-SQL partial-index parity. P3/Low–Medium — P-A04 ON DELETE action proof, unsupported external-object policy, full schema inventory. No Critical label assigned on source evidence alone.
- **Acceptance specification:** The matrix defines ten grouped acceptance requirements, including pre-v2 ALTER lineage fixture + PRAGMA FK/orphan/delete tests; exact nullable CHECK NULL INSERT/UPDATE cases; historical-v9 direct-SQL Jalali guard tests; server-default comparison; full template-root rebuild checks; FX custom SQL index/trigger survival; and complete schema inventory.
- **Documentation:** Package B checklist marked complete in `DB_AUD_001_EXECUTION_PACKAGES_V1.md`; Package C is next. Official Task 001 status remains PARTIAL.
- **Verification boundary:** Repository test-source review only. No tests were executed and no pass result is claimed. No migrations or SQLite DDL were executed; no operational/local database was inspected; no code/model/migration/test files were modified.
- **Baseline promotion:** Not proposed. Package C must reconcile these findings with Task 001's official acceptance criteria and decide which items require implementation, owner-run test evidence, or explicit deferral.


## DB-WL-061 — Task 001 Package C final consolidation and closure decision (2026-12-13)

- **Task/package:** Task 001 / DB-AUD-001; Package C.
- **Outcome:** Completed the consolidated decision report: `database/reports/WAVE_W2_REPORT.md — absorbed Task 001 closure decision`.
- **Decision:** Packages A, B and C are complete as source-audit/documentation packages. Official Task 001 remains **PARTIAL**; no Master Packet status or acceptance checkbox was changed.
- **Reconciliation:** Compared Package A/B with the official Task 001 acceptance criteria in the Master Packet and outcome-first checklist. The bounded parity and test crosswalk advance the schema/migration evidence, but do not complete exhaustive metadata/migration inventory, repository-wide read/write/caller/downstream consumer mapping, or owner-supplied installed-schema/environment evidence.
- **Deduplicated dispositions:** (1) Migration-2 legacy ALTER path omits three ORM-declared FKs — confirmed source-level, lineage-dependent defect; (2) five nullable CHECK/SQL-UNKNOWN combinations — confirmed expression-level integrity weaknesses requiring database-boundary rejection/compensating-guard proof; (3) `canonical_approvals` server-default mismatch — confirmed metadata-vs-migration contract mismatch; (4) Market/FX Jalali CHECK DDL difference — source mismatch with compensating Migration-12 triggers, not established as an unmitigated hole; (5) template-root rebuild external-object behavior — conditional on whether arbitrary external objects are supported; (6) `canonical_report_versions.template_version_id` FK — aligned, not a defect.
- **Remaining outcome workstreams:** integrity-semantics/remediation decisions; one consolidated clean + historical-v9 migration acceptance suite (including a true pre-v2 fixture); completion of exhaustive schema and repository-wide caller/consumer inventory plus any required owner-supplied installed-schema evidence.
- **Master Packet decision:** no formal update made because no official acceptance criterion is fully closed and no status change is justified. The Master Packet remains authoritative and Task 001 remains PARTIAL.
- **Plan:** Package C checklist and A/B/C package status updated in `DB_AUD_001_EXECUTION_PACKAGES_V1.md`.
- **Verification boundary:** GitHub source/document inspection only. No tests, migrations, SQLite, PRAGMA, local/operational DB or runtime environment were inspected; no source/model/migration/test files changed.


## DB-WL-062 — Consolidate Database documentation and current-state guide (2026-12-13)

- **Outcome:** Created `database/Master Packet §1.1` as the concise entry point for the database project. It summarizes the official status dashboard, verified completed outcomes, major remaining work, technical boundaries, source-of-truth hierarchy, and next starting point.
- **Authority preserved:** `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` remains the only official Task status/acceptance register; `12_Database_Architecture_V1.1.md` remains the architecture contract; `DB_WORK_LOG.md` remains execution history. Added a navigation link from the Master Packet and simplified `database/README.md`.
- **Documentation reconciliation:** The previous outcome-first redesign blueprint and Task 001 A/B/C execution-checklist file were control documents that duplicated or confused the authority/sequence. Their valid evidence remains in the parity matrix, coverage/risk matrix, final closure report, Master Packet and Work Log. The two superseded control files are removed after this consolidation.
- **Preserved:** Technical audit reports, source evidence, candidate artifacts, the accepted Task Design experiment/rationale, the historical Work Log archive and the old architecture archive. They remain supporting evidence, not parallel status authorities.
- **Important unresolved issue retained:** Master Packet's official dashboard says 38 Tasks (12 DONE / 26 PARTIAL), while the prior outcome-first extraction identified only 36 IDs and could not identify 036/037. This was not silently reconciled or altered; it remains an explicit register-reconciliation item.
- **No technical state changed:** No application source, model, migration, test, database, SQLite file or operational data was modified. No tests or migrations were run. Task statuses were not changed.


## DB-WL-063 — Architecture ↔ Master Packet alignment review (2026-12-13)

- **Outcome:** Compared the normative Database Architecture document with the official Master Working Packet and recorded the role hierarchy, aligned contracts, material conflicts, internal stale wording, version/migration snapshot drift, and a safe reconciliation sequence.
- **Temporary review artifact:** `database/reports/DB_REFERENCE_ALIGNMENT_REVIEW_V1.md` (deleted after its findings were applied directly to the existing Architecture and Master Packet; no parallel review document is retained).
- **Material conflicts identified:** FX unit/conversion differs by rate_type in later owner decisions versus Architecture's older all-Toman rule; CODAL monetary scale has a later million-Rial-to-Rial persistence decision not reflected in Architecture's no-rescale rule; Excel formula/cache wording is stale in both documents; Company master attributes conflict inside Master §3.1 versus §3.12; Architecture migration/version metadata is outdated against later source-lineage evidence.
- **Authority interpretation:** Architecture is the normative architecture contract; Master Packet is the official Task/acceptance/progress tracker; Work Log and specialized reports are supporting history/evidence.
- **No reference contract changed:** Neither Architecture nor Master Packet was modified by this review. No code, model, migration, test, database or operational data was changed. No tests or migrations were run.


## DB-WL-064 — Apply newer owner decisions to normative references and retire temporary review (2026-12-13)

- **Outcome:** Reconciled the existing Architecture and Master Packet in place; no new document was created.
- **Architecture updates:** superseded the 2026-11-14 all-Toman FX wording with the 2026-11-19 type-specific rule (`EXCHANGE_CENTER` Rial/no conversion; `FREE_MARKET` Toman ×10); added the 2026-12-06 CODAL million-Rial-to-Rial canonical persistence rule; replaced cached-formula acceptance with formula-cell rejection; updated source migration lineage to clean v1–v18 and historical-v9 continuation v10–v19, explicitly separating source lineage from installed database evidence.
- **Master Packet updates:** replaced stale cached-formula acceptance; corrected §3.12 Company master fields to the exact four-field contract; added the newer CODAL monetary-scale rule next to the older integer precision policy.
- **Retirement:** removed the temporary alignment review file and its README navigation link. DB-WL-063 remains as historical record that the review occurred; its artifact reference now states that the file was retired after incorporation.
- **Boundaries:** no code, ORM, migration, tests, SQLite database, or operational data changed; no tests or migrations were run. Task statuses and dashboard counts were not changed.


## DB-WL-065 — Task 013 architecture and execution-prompt redesign (2026-12-13)

- **Task:** 013 / DB-MIG-003.
- **Outcome:** Created قرارداد جذب‌شدهٔ Task 013 در W1 Report as the single task-specific design reference, consolidating Outcome, authority, F-01 decision gate, F-02 NULL matrix, F-03 server-default parity, F-04 Jalali parity, AC1–AC6, dependencies, safety, execution sequence, owner command and reusable prompt contract.
- **Architecture decision:** F-01 remains BLOCKED pending an explicit owner decision for any actual SQLite FK retrofit/rebuild. F-02–F-04 remain independently actionable. A trigger is not accepted as an actual FK substitute.
- **Lineage reconciliation:** source-defined clean endpoint is v19; historical-v9 endpoint is v20. The historical-v9 ledger assertion now includes v19 forecast_output_persistence_removed_final_after_legacy_v9 and v20 nullable_check_integrity_guards_after_legacy_v9. Architecture §15 now states clean 1–19 and historical-v9 10–20.
- **Official status:** Task 013 remains PARTIAL. No acceptance criterion or dashboard count was advanced by this design/documentation update.
- **Verification boundary:** Static GitHub source/document review and edits only. No pytest, migration, SQLite DDL, local/operational/backup/staging/recovery database access, or data operation. Owner test execution remains pending; src/tests/test_schema_integrity_parity.py was not created in this phase.
- **Next:** Implement/review consolidated F-02–F-04 parity tests and source corrections justified by them; keep F-01 gated until a separate owner decision is recorded.


## DB-WL-066 — Task 013 parity test implementation (2026-12-13)

- **Task:** 013 / DB-MIG-003.
- **Outcome:** Added `src/tests/test_schema_integrity_parity.py` with disposable-SQLite direct-SQL coverage for all six F-02 NULL cases (INSERT and UPDATE), valid controls, idempotent trigger installation and preflight fail-closed behavior; F-03 raw-SQL server-default comparison between ORM metadata and clean migration schema; and F-04 invalid/valid Jalali date behavior for `market_daily` and `fx_rates` on both clean v1–v19 and historical-v9 v10–v20 lineages.
- **Implementation boundary:** No production model or migration source change was justified by static review at this stage. F-01 remains blocked pending a separate owner decision.
- **Verification boundary:** Test source was authored by static inspection only. No pytest, migration, SQLite execution, or operational/persistent database access occurred. Owner execution and any resulting fixes remain pending.
- **Status:** Task 013 remains PARTIAL; no acceptance criterion was closed by test authoring alone.


## DB-WL-067 — Task 013 static review: incomplete Jalali tuple coverage (2026-12-13)

- **Task:** 013 / DB-MIG-003.
- **Review:** Cross-checked the focused test module against the current migration runner and ORM definitions. Confirmed F-02 preflight/trigger names and six predicates; confirmed F-03 `scope_json` is added by migration 10 and both it and `is_active` have server defaults in the respective schema paths; confirmed clean v1–v19 and historical-v9 v10–v20 migration endpoints.
- **Test refinement:** Extended F-04 direct-SQL coverage to assert that partial Jalali tuples are rejected on both INSERT and UPDATE for both `market_daily` and `fx_rates`, in both migration lineages. This covers the explicit incomplete-tuple contract in addition to impossible dates and leap-year controls.
- **Verification boundary:** Static source review only. No pytest, migration, SQLite execution, or operational/persistent database access. No production model/migration change was made.
- **Status:** Task 013 remains PARTIAL; owner-run test results and F-01 owner decision remain outstanding.


## DB-WL-068 — Project-wide Wave execution control and Task checklist framework (2026-12-13)

- **Outcome:** Added a project-wide Wave execution protocol, a 38-slot Task Checklist Register, a Wave report index and one living report skeleton for each proposed Wave W0–W8.
- **Progress control:** Task progress is calculated from MET authoritative ACs / total authoritative ACs. Wave progress pools MET ACs across all member Tasks. A numeric Wave percentage is withheld until all member AC inventories are baselined. Discovery/Delivery/Reconcile administrative checklists are reported separately.
- **Authority:** Wave Reports maintain operational checklists, evidence, blockers and percentages. The Master Packet remains the sole formal authority for Task Outcome, AC and status. Task checklists do not create or change ACs.
- **Inventory boundary:** The Master Packet declares 38 Tasks; 36 IDs are identifiable in the current inventory. Tasks 036 and 037 remain unresolved and no title, Outcome, AC or status has been invented. Task 035 is assigned to W0 for reconciliation only; its known schema/Jalali blockers remain owner-gated.
- **Wave plan:** W0–W8 assignment is provisional until W0 verifies IDs, original ACs, dependencies and shared-resource conflicts. Completed Tasks are not reopened by this plan.
- **Verification boundary:** Documentation-only changes. No tests, migrations, SQLite/operational DB access, data operations or production source changes were performed.

## 2026-12-13 — Database Configuration Wave allocation baseline

- Established `database/WAVE_EXECUTION_PLAN_V1.md` as the consolidated allocation map for all 38 official Database Configuration Task IDs.
- Allocation: W0 inventory/reconciliation; W1 (013, 017); W2 (001, 003, 027); W3 (002, 004, 008, 010); W4 (005, 011, 012); W5 (007, 022, 023); W6 (016, 033); W7 (009, 021, 025, 035); W8 (019, 020, 026).
- The 12 DONE Tasks are carried in W0 for coverage only and are not reopened or re-executed.
- Task 035 is retained as a W7 delivery Task; W0 performs placement/status preflight only.
- Task IDs 036 and 037 remain UNRESOLVED; no title, Outcome, AC or status was invented.
- Updated Task Checklist Register to assign all 12 DONE carry-forward Tasks to W0; updated W0 report and Wave Reports README.
- Wave AC percentages remain NOT BASELINED until each active Wave completes authoritative Outcome/AC reconciliation. No Task formal status or AC was changed.
- No tests, migrations, operational databases or persistent databases were run/opened/modified. No push or merge performed.
- Baseline Master Packet commit inspected: `cfb551e17b0f44b5a5c34e1b467077ae6cf09819`.
- Plan commit: `5afe898d5fda4524a7d5aa69e46d11c5d9503332`; final documentation commit in this update: `546edc8ed8caf1ef43c3d7f961a2949d810e8089`.

## 2026-12-13 — W0 inventory reconciliation and Task 035 placement

- Re-read the current Master Packet and its task map/status evidence.
- Confirmed 12 DONE carry-forward Tasks and 24 identified active Task identities (including Task 035); the dashboard still declares 38 total / 12 DONE / 26 PARTIAL, leaving two undefined slots.
- Confirmed no authoritative Task 036 or Task 037 Outcome/AC contract in the Master Packet. Repository artifacts DB-DES-036 and DB-DES-037 are design documents, not proof of Task definitions.
- Earlier exact-label search of the Master Packet and repository task artifacts did not correlate the unnumbered DB-IMPL-001 and DB-IMPL-003 workstreams. This finding is superseded by W0 closure on 2026-12-13: Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003. Existing workstream scopes/statuses were registered; no technical Outcome or status was invented.
- Verified Task 035 / DB-ING-008 is PARTIAL in Master Packet §9.33, has owner-run focused evidence of 13 passed, and retains two residual boundaries: EXCHANGE_CENTER schema support and physical Jalali-key concurrency uniqueness.
- Corrected Task 035 delivery membership to W7 (009, 021, 025, 035); W0 performs preflight reconciliation only.
- Updated Wave Plan, Task Checklist Register, W0 report, W7 report and Wave Reports README.
- W0 Discovery is complete, but W0 is NOT CLOSED pending owner disposition of the two undefined dashboard slots. Wave progress remains NOT BASELINED.
- No Master Packet status/dashboard value changed; no code, tests, migrations, operational/persistent databases or data were touched.
## 2026-12-13 — W1 Discovery baseline

- Began W1 Discovery for Tasks 013 and 017 as a coordinated review batch while preserving separate Task Outcomes and acceptance scopes.
- Task 013: confirmed authoritative AC1–AC6 in `قرارداد جذب‌شدهٔ Task 013 در W1 Report`. Owner-reported `pytest src/tests/test_schema_integrity_parity.py -q` result is 13 passed in 4.66s; the agent did not run pytest.
- Task 013 AC1/F-01 remains BLOCKED pending explicit owner decision for actual SQLite FK retrofit/rebuild. F-02–F-04 have focused owner-run test evidence; AC5 lineage/source review and final AC reconciliation remain pending.
- Task 017: confirmed PARTIAL status, source test module, task-specific report, residual Jalali/supported-schema/production limitations, and Master Packet owner-run result of 23 passed in 76.32s.
- Task 017's current authoritative records do not expose a complete numbered AC set; no acceptance denominator or percentage was fabricated.
- Confirmed shared test/source area permits coordinated review and one owner verification batch, but does not merge Task Outcomes or statuses. No dependency requires Task 017 to wait for Task 013 F-01.
- W1 acceptance percentage remains NOT BASELINED. Discovery is incomplete until Task 017's original Outcome/AC source and Task 013 AC2–AC5 evidence crosswalk are reconciled.
- No code/tests changed, no pytest/migration run by agent, no operational/persistent/backup/staging/recovery DB accessed.

## 2026-12-13 — W1 static integrity crosswalk

- Reviewed `src/migrations/runner.py`, `src/models/canonical.py`, `src/core/jalali.py`, Architecture §15, and the focused Task 013/017 test modules.
- F-02 implementation contains all six nullable predicates, fail-closed table/column and existing-row preflight, and idempotent INSERT/UPDATE trigger installation. However, the Task 013 fixture creates minimal tables manually and calls the guard helper directly. Static review found no F-02 behavioral matrix in `test_stage1_database_integrity.py` or `test_historical_v9_recovery_lineage.py`. The required metadata-created, clean v1–19 and historical-v9 v10–20 behavioral coverage remains a real AC2 gap despite the owner-reported 13-pass focused run.
- F-03: `CanonicalApproval` model defaults are `is_active=1` and `scope_json='{}'`; the focused raw-SQL test compares metadata-created and clean migration-created schemas after upgrade to v19.
- F-04: focused tests cover impossible/incomplete Jalali tuples and valid/invalid leap-year boundary cases for both `market_daily` and `fx_rates`, using clean v1–19 and historical-v9 v10–20 fixtures. Architecture §15 and migration runner endpoint names align at source level.
- Updated Task 013 checklist and W1 report to keep AC2 PARTIAL until the full three-schema matrix is added and owner-verified.
- Reconciled `DB_TEST_001_MODEL_MIGRATION_TESTS.md` with the later owner-run result in Master Packet §9.39 (23 passed in 76.32s); removed the stale statement that the owner had not run the tests.
- Task 013 remains PARTIAL with F-01 blocked and AC2 coverage incomplete. Task 017 remains PARTIAL. W1 acceptance remains NOT BASELINED because Task 017's complete authoritative AC denominator is not found.
- No tests/migrations were run by agent; no operational/persistent/backup/staging/recovery database was accessed or modified.


## DB-WL-069 — W1 coordinated integrity parity delivery and source reconciliation (2026-12-13)

- **Wave / Tasks:** W1; Task 013 / DB-MIG-003 and Task 017 / DB-TEST-001. Formal Task statuses remain PARTIAL.
- **Discovery reconciliation:** Task 013's authoritative Outcome and AC1–AC6 were cross-walked against the task architecture, runner, ORM metadata, clean and historical-v9 lineage definitions, Architecture §15 and focused tests. Task 017's available authoritative legacy scope is Master Packet §9.39, corroborated by DB_TEST_001_MODEL_MIGRATION_TESTS.md and the Task Checklist Register. These sources describe test scope and residuals but contain no explicit Outcome-first contract or numbered AC set; no denominator was invented.
- **F-02 coverage delivery:** Expanded src/tests/test_schema_integrity_parity.py with full-schema direct-SQL INSERT/UPDATE coverage for all six NULL variants across metadata-created, clean v1–19 and historical-v9 v10–20 schemas. The matrix checks both guard-trigger identities, invalid-write rejection, six valid controls, and repeat application of the guard helper. Existing preflight fail-closed coverage remains.
- **F-03 coverage delivery:** Extended raw-SQL omitted-column server-default comparison and ORM client-default regression for CanonicalApproval across metadata-created, clean v1–19 and historical-v9 v10–20 schemas.
- **Static crosswalk:** F-04 Jalali invalid/incomplete tuple, leap-boundary and valid/invalid INSERT/UPDATE tests cover market_daily and fx_rates on both final lineages. Clean v1–19 and historical-v9 v10–20 migration names/endpoints agree across runner, lineage tests and Architecture §15.
- **F-01 boundary:** Remains BLOCKED pending the owner's separate decision on a real forward-only SQLite FK retrofit/rebuild. No Migration 2 edit, table rebuild, orphan repair, data rewrite, or trigger-as-FK substitution was made.
- **Owner verification:** One consolidated command is recorded in database/reports/waves/WAVE_W1_REPORT.md. Prior owner results (Task 013: 13 passed; Task 017: 23 passed) predate the expanded test revision and do not verify it. Owner rerun is pending.
- **Progress:** W1 Discovery 7/7; Delivery 6/6; Reconcile 4/6. Acceptance percentage remains NOT BASELINED because Task 017 has no numbered AC denominator in the current authoritative records.
- **Changed artifacts:** src/tests/test_schema_integrity_parity.py; database/reports/waves/WAVE_W1_REPORT.md; database/گزارش موج مربوط در `reports/waves/`; this Work Log.
- **Verification boundary:** Static source review only. The agent did not run pytest, migrations, SQLite operations or access any operational/persistent/backup/staging/recovery database. No production code, ORM model, migration or database file changed. No push/merge performed.


## DB-WL-070 — W2 coordinated schema/entity/CODAL readiness audit (2026-12-13)

- **Wave / Tasks:** W2; Task 001 / DB-AUD-001, Task 003 / DB-AUD-003, Task 027 / DB-AUD-006. All three formal statuses remain PARTIAL.
- **Task 001:** Reused the existing ORM/migration parity and test-risk Packages A/B plus the final decision report; did not repeat their completed work. Identified that Package A documents clean v1–18 / historical-v9 v10–19, while current runner/Task 013 evidence now extends to clean v1–19 / historical-v9 v10–20. The current delta must be reconciled before treating the older crosswalk as current. Task 001 remains open for exhaustive per-object DDL/metadata/caller inventory and owner-supplied installed-schema evidence.
- **Task 003:** Revalidated owner decisions from 2026-11-19: Company V1 field boundary, seven approved Industry codes, versioned/idempotent seed semantics, and global ticker uniqueness. Current source still lacks global ticker UNIQUE; Company retains excluded legacy fields; Industry retains parent FK; seed_data.py is insert-if-missing but not versioned, does not detect definition drift, and suppresses failures after rollback/print. No migration or schema edit was authorized by this audit.
- **Task 027:** Revalidated current source after PDF retirement. ingest_excel_source orchestrates durable STARTED audit, Excel reader/adapter, template repository, approval gate, admission and transactional write_canonical_plan(). The synthetic writer/readback test covers this path. The older DB-AUD-006/013 statement that no canonical writer existed is superseded; the adapter-only integration test that stops at PLAN_READY is not the only integration evidence. The inspected desktop UI shell has no ingestion screen/caller; this limited observation is not a repository-wide proof of no external/dynamic caller.
- **Task 027 boundary:** Excel canonical writer persists CanonicalFinancialFact, not legacy NormalizedFinancialFact. The legacy parsed-row CODAL facade still writes RawFinancialFact. Do not conflate these data paths or infer legacy table retirement.
- **Owner request:** Owner-run read-only installed schema/catalog/data evidence for relevant environments; non-sensitive Company/Industry counts and duplicate/blank ticker evidence; and an approved representative Excel/CSV source with source/revision identity. Existing 2026-11-19 owner decisions are not re-asked.
- **Owner verification:** One consolidated test command is recorded in database/reports/waves/WAVE_W2_REPORT.md. No tests were run by the agent. No operational/persistent/backup/staging/recovery database was opened or inspected.
- **Progress:** W2 Discovery 6/6; Delivery 5/5; Reconcile 4/6. Acceptance progress remains NOT BASELINED because no complete formal numbered AC denominator exists for all member Tasks and owner evidence is pending.
- **Changed artifacts:** database/reports/waves/WAVE_W2_REPORT.md; database/reports/DB_AUD_013_EXCEL_CANONICAL_PERSISTENCE_READINESS.md (current-source addendum); database/گزارش موج مربوط در `reports/waves/`; this Work Log.
- **Safety boundary:** No source, ORM, test, schema, migration, database or data changed. No pytest, migration, SQLite/PRAGMA or runtime command was run. No push/merge performed.

## DB-WL-071 — W3 Report/Period/PIT/atomicity crosswalk (2026-12-13)

- Wave / Tasks: W3; Task 002 / DB-AUD-002, Task 004 / DB-AUD-004, Task 008 / DB-DES-003, Task 010 / DB-DES-005. All formal statuses remain PARTIAL.
- Task 002/008: revalidated legacy Gregorian FinancialPeriod and mandatory Report.financial_period_id against the newer canonical per-Fact Jalali period path. Excel period assignment requires explicit evidence-backed groups and exact coordinate coverage; canonical writer validates company fiscal calendar and persists a period per CanonicalFinancialFact. CanonicalFinancialPeriod direct-SQL CHECKs do not independently enforce month-specific Jalali day/leap validity; writer validation is not schema enforcement.
- Task 004: current canonical query filters publication cutoff then ranks audited/restated quality and publication time, failing closed on equal rank/time. Legacy point_in_time.select_report_version and forecast._latest_per_metric still omit the owner-approved quality rank and deterministic equal-publication tie handling. Legacy CODAL still lacks stable-ID/payload-fingerprint replay and makes latest ingestion current. Canonical query grouping key and UNKNOWN metadata representation require further verification.
- Task 010: current Market/FX code now uses durable STARTED and whole-batch rollback/FAILED for hard errors; current Excel canonical orchestration persists the whole report version transactionally. These findings supersede older DB-DES-005 partial-acceptance and DB_TEST-002 no-writer statements. Legacy CODAL still does not commit STARTED independently or transition the same Run; manual ShareHistory has a caller-owned transaction without IngestionRun, and no CorporateAction batch writer was established.
- Updated supporting crosswalks: DB_DES_003_REPORT_PERIOD_CONTRACT.md; DB_DES_005_INGESTION_ATOMICITY_CONTRACT.md; WAVE_W2_REPORT.md — absorbed Entity/Report/PIT audit; DB_TEST_002_INGESTION_PIT_TESTS.md. Updated گزارش موج مربوط در `reports/waves/` and WAVE_W3_REPORT.md.
- Owner verification: one consolidated command is in database/reports/waves/WAVE_W3_REPORT.md. No tests were run by the agent; prior owner results remain bounded to their dated test revisions and temporary SQLite fixtures.
- Progress: W3 Discovery 6/6; Delivery 5/5; Reconcile 4/6. Acceptance progress remains NOT BASELINED because formal numbered AC denominators are not registered for all member Tasks and owner-only evidence is pending.
- Safety boundary: no source, ORM, test, schema, migration, database or data changed. No pytest, migration, SQLite/PRAGMA or runtime command was run. No operational/persistent/backup/staging/recovery database was accessed. No push/merge performed.
## DB-WL-072 — W4 migration/environment source reconciliation (2026-12-13)

- **Wave / Tasks:** W4; Task 005 / DB-AUD-005, Task 011 / DB-MIG-001, Task 012 / DB-MIG-002. All formal statuses remain PARTIAL.
- **Task 005:** Current application URL remains relative SQLite and therefore depends on working directory. Owner §9.59 records controlled restore to historical-v9 v13; §9.60 records a bounded numeric audit of 505 raw values (497 INTEGER, 8 REAL). This does not establish resolved application path, full schema_migrations ledger, all schema objects, or inventory across every environment.
- **Task 011:** Updated DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md from the old v1–12 / historical-v9 v10–13 snapshot to current source clean v1–19 / historical-v9 v10–20. Added preservation gates for Migration 18 clean / 19 historical forecast_versions and forecast_input_refs DROP, which checks dependencies but has no populated-row preflight; and Migration 17 clean / 18 historical company_table_template SQLite rebuild.
- **Task 012:** Owner-run recovery/restoration evidence remains through historical-v9 v13. Current source now includes later v14–v19 clean / v14–v20 historical migrations, but owner-run target/rehearsal evidence for these versions was not located. No assumption that the restored operational database is at v20 was made.
- **Master/current-state reconciliation:** Updated Master Packet task descriptions for 002/004/005/008/010/011/012/027 with current source facts while preserving all formal statuses and dashboard counts. Updated Architecture's source-lineage snapshot to v19/v20 and Master Packet §1.1 to v19/v20 source lineages and W1–W4 execution position. Updated گزارش موج مربوط در `reports/waves/` and WAVE_W4_REPORT.md.
- **Owner request:** Full read-only inventory per environment from the actual application connection; explicit row counts/disposition for forecast_versions and forecast_input_refs before any future Migration 18/19; target-specific Migration 17/18 rebuild evidence; owner-run current-lineage rehearsal and tests for clean v14–v19 / historical-v9 v14–v20.
- **Progress:** W4 Discovery 6/6; Delivery 5/5; Reconcile 4/6. Acceptance percentage remains NOT BASELINED because no complete numbered Master Packet AC denominator exists for all three Tasks and owner evidence/approval is pending.
- **Verification boundary:** Static source/document review only. No pytest, migration, SQLite/PRAGMA or operational/staging/recovery database action was performed. No source, migration definition, schema or data changed. No push/merge performed.
## DB-WL-073 — W5 BANK standards and semantic mapping crosswalk (2026-12-13)

- **Wave / Tasks:** W5; Task 007 / DB-DES-002, Task 022 / DB-STD-002, Task 023 / DB-STD-003. All formal statuses remain PARTIAL.
- **Task 007:** Reconciled Architecture §7.2/§7.3 and current model/execution boundary. Raw Header→Standard Header is structural; Standard Header/context→Metric/Dimension is semantic. FinancialMetric, MappingRule/MappingDecision, CanonicalDimensionSet/Member, CanonicalIdentityBinding and scoped CanonicalApproval exist; adapter selections are caller-supplied and writer requires active scoped approvals. No candidate BANK Metric/Dimension is thereby approved or executable.
- **Task 022:** The six-category taxonomy remains approved for monthly BANK reports only. The integrated register remains 18 candidate Metrics / 7 candidate Dimensions, not a final catalog. Open cases remain A28/A29 economic nature, finance-expense classification, profit/loss sign/dual nature, FX vs net open position/rate date, net movement vs gross activity, implicit adjustments and coverage.
- **Task 023:** The 17-header dictionary is approved as structural identity only. DB-ING-010 remains a 459-cell candidate: 227 cells classified across measure/row/temporal dimensions, 232 candidate/unresolved and zero canonical Metric IDs. DB-ING-011 read-only review and the Farvardin/YTD supplement are report-only; the machine-readable JSON remains unchanged due the recorded approval block. D211 remains misclassified in that unchanged JSON. No overwrite or workaround was attempted.
- **Cross-task dependency:** W6 shared BANK template/adapter may reuse approved structural headers, but semantic mapping, metric/dimension approval and candidate matrix state remain hard gates before executable mapping/Writer acceptance.
- **Owner request:** Resolve the monthly semantic cases and approve/reject the 18/7 register; provide authenticated independent 3/9/12-month BANK workbooks, corrected hash-linked Parsian workbook geometry, restatement bridge, supplementary/multilevel scope, comprehensive-income output reproduction and Postbank issuer identity; separately authorize a policy-compliant route for the blocked DB-ING-010 candidate update. Do not re-review the same samples or infer metric identities.
- **Owner verification:** One consolidated regression command is recorded in WAVE_W5_REPORT.md. The agent did not run tests or open any XLSX/CSV workbook.
- **Progress:** W5 Discovery 6/6; Delivery 5/5; Reconcile 4/6. Acceptance percentage remains NOT BASELINED because no complete formal numbered AC denominator exists for the three Tasks.
- **Changed artifacts:** WAVE_W5_REPORT.md; DB_STD_002_003_CROSS_TASK_RECONCILIATION_2026-11-19.md addendum; Master Packet descriptions for Tasks 007/022/023; گزارش موج مربوط در `reports/waves/`; this Work Log.
- **Safety boundary:** No workbook, candidate JSON, source, ORM, test, schema, migration, database or data changed. No tests, migrations or database operations were run. No push/merge performed.
## DB-WL-074 — W6 shared BANK Template and Excel Adapter discovery (2026-12-13)

- **Wave / Tasks:** W6; Task 016 / DB-ING-003 and Task 033 / DB-ING-006. Both formal statuses remain PARTIAL.
- **Authoritative acceptance baseline:** Master Packet §1.3 gives Task 016 = 4/7 and Task 033 = 6/8. The W6 pooled denominator is 15 ACs, with 10 met: 10/15 = 66.7%. Administrative Discovery/Delivery/Reconcile checklists are tracked separately.
- **Task 016:** Existing Reader→Matcher→Candidate→Admission, persistent shared-BANK Catalog/lifecycle, Writer FK, explicit evidence-backed period groups and owner-run regression are accepted. Remaining: owner-approved real shared Template, semantic/temporal mapping plus financial CSV contract, independent later-period workbook acceptance.
- **Task 033:** Candidate definition records 17 tables, 15 subtables, 94 header anchors and 60 exact spans; 17 title crosswalk, shared-BANK catalog mapping, merged-range fingerprints and exact 60-span DRAFT batch have owner-run fixture evidence (59 and 60 passes respectively). Remaining: semantic mapping/approval and independent later-period workbook acceptance.
- **Provenance gate:** Current candidate workbook hash 552667… is not owner-approved; historical annotation artifacts contain different hashes 95f94… and 69186…. No hash was selected by preference. Candidate JSON/Template remains CANDIDATE_ONLY_NOT_APPROVED; no operational DRAFT or approval was created.
- **Dependencies:** W5 Tasks 007/022/023 semantic catalog and mapping approval are hard prerequisites for W6 semantic delivery. Owner confirmation of the exact common BANK workbook/template, CSV scope and independent later-period source is also required.
- **Progress:** W6 Discovery 6/6; Delivery 0/5; Reconcile 0/6; acceptance 10/15 = 66.7%.
- **Safety boundary:** Read-only report/source review only. No XLSX/CSV workbook was opened, no candidate JSON or source was changed, no tests/migrations/database operations were run. No push/merge performed.
## DB-WL-075 — W7 Market/FX/Share current-source reconciliation (2026-12-13)

- **Wave / Tasks:** W7; Task 009 / DB-DES-004, Task 021 / DB-STD-001, Task 025 / DB-STD-005, Task 035 / DB-ING-008. All formal statuses remain PARTIAL.
- **Task 035 correction:** The 2026-11-20 §9.33 residuals saying EXCHANGE_CENTER and Jalali unique indexes were absent are historical. Current models and clean Migration 10 / historical-v9 Migration 11 add EXCHANGE_CENTER, preflight duplicate/partial Jalali tuples, create unique partial Jalali indexes for MarketDaily/FXRate and install tuple guards. Owner §9.59 restore through historical-v9 v13 includes this migration by lineage. No agent database inspection was performed.
- **Current adapters:** Market CSV adapter is restricted to J-Date/Ticker/Close/Volume/No/Value and ignores Open/High/Low/Final. Market ingestion is whole-batch and non-overwriting. FX XLSX adapter accepts only FREE_MARKET/EXCHANGE_CENTER, reads sell-only, and applies ×10 only for FREE_MARKET.
- **New remaining implementation gap:** generic ingest_fx_rates accepts OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR in addition to the two owner-approved V1 feed types. The file adapter is narrower than the generic DTO/service boundary; a Feed-profile guard or explicit owner disposition is required.
- **Task 021/025 evidence:** MarketDaily owner mapping and J-Date are approved; publication/availability and revision/correction remain open. EXCHANGE_CENTER artifact is observed/hash-verified but source-profile linkage and timestamps remain unverified. FREE_MARKET sample remains absent. ShareCountHistory/CorporateAction intake method and temporal/provenance semantics remain open.
- **Task 009:** physical Jalali indexes and EXCHANGE_CENTER source gaps are superseded by Migration10/11; source/profile/revision, Share/CorporateAction and full caller crosswalk remain open.
- **Updated artifacts:** DB_DES_004_MARKET_FX_SHARE_CONTRACT.md addendum; DB_ING_008_MARKET_FX_ATOMIC_INGESTION.md addendum; DB_STD_005_AND_DB_AUD_001_MARKET_FX_EVIDENCE_REVIEW.md addendum; Master Packet §9.33 and Task 009/025 descriptions; W0 report; W7 report; گزارش موج مربوط در `reports/waves/`.
- **Owner verification:** The 13-pass Task035 run is dated 2026-11-20 and predates Migration10/11. A post-migration owner-run regression/concurrency command and full installed-schema inventory are recorded as pending in WAVE_W7_REPORT.md. No tests were run by the agent.
- **Progress:** W7 Discovery 6/6; Delivery 5/5; Reconcile 4/6. Acceptance percentage remains NOT BASELINED because no complete formal numbered AC denominator exists for all four member Tasks.
- **Safety boundary:** No code, ORM, test, migration, schema, database or data changed. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database operations were run. No push/merge performed.
## DB-WL-076 — W8 Canonical Forecast / pipeline / exit reconciliation (2026-12-13)

- **Wave / Tasks:** W8; Task 019 / DB-TEST-003, Task 020 / DB-EXIT-001, Task 026 / DB-DES-006. All formal statuses remain PARTIAL.
- **Task 019:** Current evidence reconciles G1 monetary conversion policy as code/test closed (owner 419/420-pass runs; Migration16 clean / 17 historical-v9 still not applied to installed DBs), G6 weighted-share explicit Jalali target range as closed (owner 366-pass suite), and G2 fail-closed BANK Stage5 guard as implemented/tested but semantic Metric/Dimension mapping/approval still open. The tracked eight-gap code/test subscore is 7/8 (87.5%) only; it is not Task 019 overall completion.
- **Task 026:** Current canonical Excel writer exists: ingest_excel_source→adapter/template/approval/admission→write_canonical_plan→readback. The generic DB→query→adapter→Forecast service integration test exists with only the final ForecastEngine boundary stubbed. Legacy CODAL ingest_codal_report still writes RawFinancialFact; CODAL-specific acquisition/caller wiring, source identity/replay/late-arrival and production mapping remain open.
- **Task 020:** Updated DB_EXIT_001_FINAL_ASSESSMENT.md with current W0–W7 evidence. All ten global exit criteria remain PARTIAL; the assessment artifact is complete but final exit is not met.
- **Master Packet:** Updated Task026 descriptive source facts and added current Task019 gap subscore/Task020 exit reassessment; no formal Task status or dashboard count changed.
- **Progress:** W8 Discovery 6/6; Delivery 5/5; Reconcile 4/6. Acceptance percentage remains NOT BASELINED because Task019's eight-gap register is not its formal AC denominator, Task020's ten global exit criteria are not a Task AC denominator, and Task026 has no numbered Master Packet AC set.
- **Owner request:** Resolve BANK Stage5 G2 semantic input/approval; execute/verify Migration16/17 only under approved controlled deployment; provide production Template/Metric mapping and independent workbook; complete CODAL-specific caller and installed schema/data evidence; re-evaluate ten global exit criteria after W0–W7 owner gates close.
- **Changed artifacts:** DB_TEST_003_CANONICAL_FORECAST_GAP_CLOSURE_PLAN.md; DB_DES_006_CODAL_CANONICAL_INGESTION_PIPELINE.md; DB_EXIT_001_FINAL_ASSESSMENT.md; Master Packet Task026/Task019/Task020 updates; گزارش موج مربوط در `reports/waves/`; WAVE_W8_REPORT.md; this Work Log.
- **Safety boundary:** No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database actions were run. No source, schema, migration definition, database or data was changed. No push/merge performed.
## DB-WL-077 — W8 evidence precision and owner package consolidation (2026-12-13)

- **Wave / Tasks:** W8; 026 / DB-DES-006, 019 / DB-TEST-003, 020 / DB-EXIT-001. Formal statuses remain PARTIAL.
- **Current Task 019 evidence:** reconciled owner 420-pass G1/G2 guard/conversion regression (§§9.89–9.96), owner 366 passed in 13.40s for canonical share/Stage5 integration (§9.86), and 7/8 code/test gap subscore. G1 is code/test closed but installed Migration16/17 and old-fact marker reconciliation remain; G2 semantic BANK Stage5 mappings/approval remain open. The 7/8 subscore is not Task completion.
- **Task 026 / 019 report corrections:** current-source addenda document generic Excel canonical writer, canonical query and opt-in Stage5/Stage6 adapters; preserve the distinction that legacy CODAL acquisition/caller still writes RawFinancialFact and is not proven wired to the generic writer. Canonical mode remains opt-in and no production binding/caller is inferred.
- **Task 020:** DB_EXIT_001 now reassesses all ten criteria against current source: all remain PARTIAL. Corrected stale source claims for Stage5/Stage6 bridges and Migration10/11 FX/Jalali support; retained migration lineage and installed-target gates.
- **W8 report:** consolidated duplicate owner verification sections into one command; clarified the ten DB_EXIT_001 criteria versus the seven higher-level exit conditions in Master Packet §6; updated historical reconciliation text to distinguish the completed documentation Delivery from still-pending owner/production acceptance.
- **Progress:** W8 Discovery 6/6; Delivery 5/5; Reconcile 4/6. Acceptance remains NOT BASELINED: Task 019's eight-gap subscore, Task 020's ten global criteria and Task 026's logical clauses are not a common authoritative Task AC denominator.
- **Verification boundary:** Static source/document review only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database actions were run. No source, ORM, schema, migration definition, database or data changed; no push/merge performed.
## DB-WL-079 — W2 Task001 package and integrity-test cross-reconciliation (2026-12-13)

- **Wave / Task:** W2; Task 001 / DB-AUD-001 remains PARTIAL.
- **Package A:** Updated ORM/migration parity matrix to clean v1–v19 and historical-v9 v10–v20. Corrected Jalali enforcement attribution: Migration10/11 adds EXCHANGE_CENTER, unique partial Jalali identity indexes and incomplete-tuple guards; Migration12/13 adds full date-validity triggers. Added current migration16/17, 17/18, 18/19 and 19/20 operations.
- **Package B:** Added current source crosswalk for `test_schema_integrity_parity.py`: F-02 six NULL/UNKNOWN cases across metadata-created/clean/historical schemas, F-03 default parity across those paths, and F-04 Jalali direct-SQL invalid/incomplete matrix across both lineages. New test source is not owner-run yet.
- **F-01:** Still no pre-v2 fixture with the three FK columns absent before Migration2; remains a confirmed source-level historical FK gap and owner decision gate.
- **Final consolidation / Master Packet:** Current Task001 status remains PARTIAL. The report and Master Packet now distinguish source test coverage from owner-run acceptance; complete active schema/caller inventory and installed-schema evidence remain open.
- **W2 report/checklist:** Updated to reflect current Package A/B lineages and test matrix. No formal status or Task AC denominator changed.
- **Progress:** W2 Discovery 6/6; Delivery 6/6; Reconcile 4/6; acceptance NOT BASELINED because no complete numbered AC denominator exists for all W2 Tasks.
- **Safety boundary:** Static source/document review only. No pytest, migration, SQLite/PRAGMA or operational database operation was run. No source code, ORM, migration or database changed.
## DB-WL-078 — W0 inventory closure and Task 036/037 registration (2026-12-13)

- **Owner instruction:** The user directed that missing inventory items be corrected. The two unnumbered implementation workstreams already present in the Master Packet were identified as the missing records; no new technical scope or status was invented.
- **Task 036 / DB-IMPL-001:** Registered the canonical database and Excel Writer implementation using Master Packet §§9.45–9.49 and `DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md`. Status remains PARTIAL. Residuals: historical Migration 9 lineage, owner-run target inventory/controlled migration acceptance, real workbook/Template/Metric/temporal approvals and production caller integration.
- **Task 037 / DB-IMPL-003:** Registered canonical share-count history using Master Packet §9.50 and `DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`. Status remains PARTIAL. Owner-run regression is 405 passed in 712.59s; residuals are application-host navigation integration and installed Migration 11/schema evidence.
- **Identity mapping:** Task 036 = DB-IMPL-001; Task 037 = DB-IMPL-003; Task 038 remains DB-IMPL-002. DB-DES-036/037 remain design-document IDs and were not used as Task identities.
- **Wave placement:** Task 037 added to W7 (Market/FX/Share); Task 036 added to W8 (canonical database/Excel Writer and downstream exit). W7 now has five members; W8 has four. Existing Task outcomes/statuses remain PARTIAL.
- **Inventory/dashboard:** W0 closed. All 38 Task identities now reconcile: 12 DONE + 26 PARTIAL + 0 OPEN. The two workstreams were already included in the 26 PARTIAL and in the Migration/physical implementation category; dashboard denominator and 65.79% status-weighted score do not change.
- **Updated artifacts:** Master Packet §1.1 and §5; گزارش موج مربوط در `reports/waves/`; WAVE_EXECUTION_PLAN_V1.md; WAVE_W0_REPORT.md; WAVE_W7_REPORT.md; WAVE_W8_REPORT.md; waves/README.md; Master Packet §1.1; this Work Log.
- **Verification boundary:** Static document/source review only. No tests, migrations, SQLite/PRAGMA or operational/staging/recovery database actions were run. No source, ORM, schema, migration definition, database or data changed; no push/merge performed.
## DB-WL-080 — W7 Task 037 canonical share-history wave registration (2026-12-13)
- **Wave / Task:** W7 now has five members: 009, 021, 025, 035 and 037. Task 037 / DB-IMPL-003 remains PARTIAL.
- **Implementation evidence:** Owner-approved manual total-share-only model, clean Migration11 / historical-v9 Migration12, append-only observation and software-use lifecycle, service, UTC recorded-at PIT query, explicit correction/supersession, Stage5 weighted-share adapter and explicit Jalali target range. Owner-run regression: 405 passed in 712.59s (2026-11-29).
- **Installed-target boundary:** Master Packet §9.59 owner inventory through historical-v9 v13 reports canonical share-history tables absent. The owner 405-pass suite is fixture regression, not proof that Migration12 is installed. No target migration was run or inferred.
- **UI boundary:** No application root/navigation host exists in this checkout. `register_share_history_menu_action()` is the host hook; real navigation remains unimplemented until a host is available.
- **W7 progress:** Discovery 6/6; Delivery 6/6; Reconcile 4/6; acceptance NOT BASELINED because no common numbered Task AC denominator exists.
- **Safety:** No tests, migrations, SQLite/PRAGMA or database operations were run by the agent. No source, schema or data changed.

## DB-WL-081 — W8 Task 036 canonical database and Excel Writer wave registration (2026-12-13)

- **Wave / Task:** W8 now has four members: 019, 020, 026 and 036. Task 036 / DB-IMPL-001 remains PARTIAL.
- **Implementation evidence:** Canonical Jalali schema and Migration9 source, explicit approvals/bindings, transactional Excel writer, replay/conflict behavior, per-Fact periods, provenance and canonical PIT query are implemented. Owner-run focused regression is recorded in DB_IMPL_001; later G1/G2/G6 owner suites are separately documented in Master Packet §§9.86–9.96.
- **Remaining gates:** Historical `codal_excel_source_metadata` Migration9 lineage remains unrecovered; owner target inventory and controlled deployment are pending. Production Template/Metric/Dimension/temporal approvals, real workbook acceptance and CODAL-specific caller integration are not proven. Generic `ingest_excel_source()` is not evidence that legacy `ingest_codal_report()` is wired to the canonical Writer.
- **W8 progress:** Discovery 7/7; Delivery 6/6; Reconcile 4/6; acceptance NOT BASELINED because Task 019 gap score, Task 020 global exit criteria and Task 036 implementation clauses are not a common formal AC denominator.
- **Safety:** No tests, migrations, SQLite/PRAGMA or database operations were run by the agent. No source, schema or data changed.
## DB-WL-015 — W6 delegated technical decisions and report reconciliation (2026-12-13)

- **Tasks:** 016 / DB-ING-003 and 033 / DB-ING-006.
- **Outcome:** Recorded delegated technical decisions in `database/reports/waves/W6_DELEGATED_TECHNICAL_DECISIONS_2026-12-13.md` and reconciled the living W6 report.
- **Decisions:** Current Parsian candidate hash is a structural review baseline only, not production approval; financial-statement CSV is excluded from canonical financial ingestion V1 (Market/FX CSV is unaffected); semantic/temporal mapping remains evidence-driven and fail-closed; approved mappings remain scoped/versioned/immutable; protected candidate JSON is not rewritten; independent later-period workbook evidence remains mandatory.
- **Acceptance:** W6 remains 10/15 (66.7%); Task 016 remains 4/7 PARTIAL and Task 033 remains 6/8 PARTIAL. No AC was closed, removed, or weakened. If Task 016's authoritative AC explicitly requires financial CSV, it remains unaccepted until the Master Packet is explicitly reconciled.
- **Verification boundary:** Documentation-only. No source, ORM, schema, migration, seed, candidate JSON, workbook, database, or production catalog changed or was accessed. No tests or migrations were run.
- **Changed files:** delegated decision record, `WAVE_W6_REPORT.md`, and this Work Log.
- **Baseline promotion:** Not proposed. No Master Packet status/progress change; no merge to `master`.


## DB-WL-082 — W1 consolidated owner verification and reconciliation update (2026-12-14)

- **Wave / Tasks:** W1; Task 013 / DB-MIG-003 and Task 017 / DB-TEST-001.
- **Owner-run command:** `.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w1 src\tests\test_schema_integrity_parity.py src\tests\test_migration_12_constraints.py src\tests\test_historical_v9_recovery_lineage.py src\tests\test_stage1_database_integrity.py src\tests\test_task017_model_constraints.py src\tests\test_canonical_writer.py src\tests\test_template_catalog_repository.py`
- **Owner-reported result:** **179 passed in 3092.75s; 0 failed.** This follows the earlier 166 passed / 13 failed run; all 13 earlier failures were traced to test-fixture setup and corrected in test-only changes before the successful rerun.
- **Attribution:** Supplied by the owner. The assistant did not run pytest. Exact local commit SHA corresponding to the run was not supplied, so no SHA-level claim is made.
- **Task 013:** AC2–AC4 now have successful owner-run evidence; AC5 retains the static clean/historical lineage crosswalk and successful test evidence; AC6 records the exact command/result. AC1 remains BLOCKED pending the explicit owner decision on any forward-only SQLite FK retrofit/rebuild. Task 013 remains PARTIAL.
- **Task 017:** Consolidated run includes its model/migration tests and passed. FinancialPeriod Jalali, complete supported-schema and production-behavior limitations remain. Authoritative §9.39 still has no numbered AC denominator; Task 017 remains PARTIAL and percentage NOT BASELINED.
- **Wave:** Owner verification received; W1 reconciliation 6/6 administrative items complete after recording the NOT BASELINED disposition for Task 017's missing numbered AC denominator. Wave acceptance remains NOT BASELINED because Task 017 lacks a numbered authoritative AC denominator. No formal Task status, Outcome or AC changed.
- **Updated artifacts:** `database/reports/waves/WAVE_W1_REPORT.md`, `database/گزارش موج مربوط در `reports/waves/``, this Work Log.
- **Safety:** Documentation-only reconciliation. No tests, migrations, database access, schema or production code were executed or changed by the assistant.


## DB-WL-083 — W1 reconciliation and wave closure (2026-12-14)

- **Wave:** W1 — Integrity parity and model/migration tests.
- **Closure:** Discovery 7/7, Delivery 6/6 and Reconcile 6/6. W1 is CLOSED / RECONCILED.
- **Acceptance percentage:** remains NOT BASELINED. Task 017's authoritative §9.39 scope is narrative and contains no numbered AC denominator; this is a documented source limitation, not an invitation to invent criteria or a percentage.
- **Task residuals:** Task 013 remains PARTIAL; AC1 is owner-blocked pending a separate decision on any forward-only SQLite FK retrofit/rebuild, while AC2–AC6 have current source/static and owner-run evidence. Task 017 remains PARTIAL; FinancialPeriod Jalali contract, full supported-schema coverage and production/concurrency behavior remain unproven. The consolidated owner test run passed 179/179 in 3092.75s.
- **Formal status:** No Task status, Outcome or AC was changed. Wave closure means the coordinated work and evidence reconciliation are complete; it does not imply Task closure.
- **Updated artifacts:** W1 report, Task Checklist Register, Database Current State, Master Working Packet and this Work Log.
- **Safety:** Documentation-only. No tests, migrations, database access, schema or production code were executed or changed by the assistant.


## DB-WL-084 — Reuse W1 owner verification evidence in W2 / Task 001 (2026-12-14)

- **Wave / Task:** W2; Task 001 / DB-AUD-001.
- **Evidence reused:** Owner-reported W1 consolidated result **179 passed in 3092.75s; 0 failed**. The command included `test_schema_integrity_parity.py`, `test_migration_12_constraints.py`, `test_historical_v9_recovery_lineage.py` and `test_stage1_database_integrity.py`, which are the Task 001 parity/lineage regression subset also present in the W2 command.
- **Boundary:** This verifies only the overlapping Task 001 test subset. It is not evidence that the full W2 command ran; Company onboarding/fiscal calendar, Excel adapter/admission/template and related integration tests remain pending. Owner-only installed-schema, catalog and representative-source evidence also remains pending.
- **Disposition:** Task 001's owner-run test checkbox is now evidenced; Task 001 remains PARTIAL. Task 003 and Task 027 remain PARTIAL. W2 remains open; no formal status or AC changed. No code, tests, database or migrations were run/changed by the assistant.
- **Updated artifacts:** W2 report, Task Checklist Register, Master Working Packet §9.230, and this Work Log.

## DB-WL-085 — Register permanent Wave prompt protocol and assess next-wave eligibility (2026-12-14)

- **Registration:** Promoted `بخش کنترل اجرای Wave در همین Wave Plan` from draft to governing standard for all remaining Database Waves. Added the pre-execution design gate and AC traceability matrix, one comprehensive delivery prompt/one owner command target, owner-action specifications, one conditional corrective cycle, objective closure rules, and denominator-based progress reporting.
- **Project records:** Linked the standard and its gate in the Master Working Packet, Wave Plan, Task Checklist Register and Database Current State. Added a dated eligibility note to the W3 report.
- **W2 protection:** Left W2 report, test command and implementation/test files untouched; current owner verification is preserved as in progress per the active instruction.
- **Next-wave assessment:** W3 is next in the ordered plan, but its delivery is already complete and its owner verification remains pending. Its AC denominator is also NOT BASELINED. No new delivery or corrective prompt is eligible before owner evidence; no additional execution prompt was created to avoid repeating delivery or pre-authoring a corrective cycle.
- **Verification boundary:** Documentation-only diff reviewed. No pytest, migration, database, source-code or test operation was performed. No Task/Wave formal status or acceptance criterion changed.


## DB-WL-086 — W3 owner-result and acceptance-baseline reconciliation (2026-12-14)

- **Wave / Tasks:** W3; 002 / DB-AUD-002, 004 / DB-AUD-004, 008 / DB-DES-003, 010 / DB-DES-005. All four formal Task statuses remain PARTIAL.
- **Owner-run test evidence:** `reply.md` records three disjoint six-module partitions: 104 passed in 1257.15s; 93 passed in 409.71s; 385 passed in 6.55s. Total 582 passed / 0 failed across 18 unique modules. Exact commands and lists are in `WAVE_W3_REPORT.md`. The tested local SHA was not provided; assistant did not run pytest.
- **Isolation:** Static review found in-memory or per-test-temp SQLite/files for the principal fixtures and no shared operational DB, fixed port, or network service in the source scan. Shared checkout/default `.pytest_cache` and missing process timestamps mean simultaneous overlap/full isolation are not established; the reported successful runs are not invalidated.
- **Baseline:** Master Packet §1.1 has narrative Task summaries, not distinct Outcome/numbered AC sets for 002/004/008/010. DB-DES-003 §12's six closure requirements and DB-DES-005 §11's ten acceptance criteria are mapped as linked contract requirements, not promoted to formal Task ACs. Formal Task/W3 percentages remain NOT BASELINED pending owner authority.
- **Current-source crosswalk:** W3 report records located legacy/canonical period, fiscal calendar, report/PIT, ingestion writer/caller and downstream paths; remaining dynamic/external reachability, installed data and production evidence are bounded explicitly.
- **Owner package:** Read-only inventory per configured environment; redacted approved multi-period source/revision and Company fiscal-calendar values; prospective-only versus effective-dated fiscal-calendar change policy; sanitized Report/ReportVersion identity/revision rows; explicit manual ShareHistory unit decision; actual CorporateAction batch path or confirmation none exists; formal baseline authority for all four Tasks.
- **Disposition:** W3 remains DELIVERY COMPLETE with owner tests reconciled, but is not CLOSED. No implementation prompt is eligible while formal acceptance authority and owner-only evidence are unresolved. No Task Outcome, AC or status changed.
- **Updated artifacts:** W3 report, Task Checklist Register, Master Working Packet §9.232, this Work Log.
- **Safety:** Documentation/source review only. No pytest, migration, ORM write, SQL, database access, production code or test file changed or executed by the assistant; W2 work was not altered.


## DB-WL-087 — W2 successful owner partition verification (2026-12-15)

- **Wave / Tasks:** W2; Tasks 001 / DB-AUD-001, 003 / DB-AUD-003, 027 / DB-AUD-006.
- **Owner-run evidence:** The owner supplied `temp.md` containing the actual output of all three non-overlapping W2 PowerShell partitions: Part 1 **116 passed**, Part 2 **84 passed**, Part 3 **124 passed**. Total **324 passed / 0 failed across 19 unique modules**. Durations: 6640.34s, 4973.98s and 2509.46s.
- **Supersession:** This complete successful post-fix partition run supersedes the earlier consolidated 323 passed / 1 failed attempt for current W2 test acceptance. The earlier failure was a stale expected migration version (17); the test now expects the current migration endpoint (19).
- **Coverage:** Part 1 verifies schema/migration/lineage/architecture regressions, including Task 001's overlap subset. Part 2 verifies Company onboarding, fiscal calendar and canonical writer regressions. Part 3 verifies Excel adapter/reader/admission/template and canonical ingestion regressions.
- **Disposition:** W2 owner-test verification is complete. Tasks 001, 003 and 027 remain PARTIAL because exhaustive schema/caller/catalog/installed-schema/representative-source evidence is not supplied by these tests. W2 remains OPEN; Wave acceptance remains NOT BASELINED because formal AC denominators are incomplete. No Task status, Outcome or AC changed.
- **Execution boundary:** Tests were run by the owner; the assistant did not run pytest or migrations. No source, schema or database operation was performed by the assistant.
- **Updated artifacts:** W2 Wave Report, Task Checklist Register, Master Working Packet §9.233, and this Work Log.


## DB-WL-088 — W4 regression evidence reuse and next owner gate (2026-12-15)

- **Wave / Tasks:** W4; Tasks 005 / DB-AUD-005, 011 / DB-MIG-001, 012 / DB-MIG-002.
- **Evidence:** The seven modules in W4's prepared regression command are all included in the owner's successful W2 partitions: Part 1 includes historical-v9 lineage, migration constraints, schema parity and stage-1 integrity; Part 2 includes canonical writer; Part 3 includes template catalog repository and Excel template catalog. These modules passed within the aggregate **324 passed / 0 failed across 19 unique modules**.
- **Disposition:** W4 owner regression-test verification is reconciled by reuse; no duplicate run is requested. This does not prove installed DB state or migration rollout safety. W4 remains open for owner-run read-only inventory per configured environment, explicit retention/disposition of forecast tables before Migration 18/19 drops, target-specific Migration 17/18 rebuild preservation evidence, and isolated clean/historical-v9 v14–v20 rehearsal.
- **Formal status:** Tasks 005, 011 and 012 remain PARTIAL; W4 acceptance remains NOT BASELINED because formal Task AC denominators are incomplete. No Task Outcome, AC or formal status changed.
- **Execution boundary:** Owner ran the tests. The assistant did not run pytest, SQLite inspection, SQL, ORM writes or migrations.
- **Updated artifacts:** W4 report, Task Checklist Register, Master Packet §9.234, DATABASE_CURRENT_STATE and this Work Log.


## DB-WL-089 — W4 owner read-only configured SQLite inventory (2026-12-15)

- **Wave / Tasks:** W4; Tasks 005 / DB-AUD-005, 011 / DB-MIG-001, 012 / DB-MIG-002.
- **Owner evidence:** `temp.md` contains the output of `src/scripts/inspect_database_migration_state.py`. The configured relative SQLite URL resolved from `D:\\winprojects\\analyzer` to `D:\\winprojects\\analyzer\\tehran_stock.db`; SQLite 3.45.3; journal mode `delete`; read-only `query_only=1`; historical-v9 ledger through v13; full DDL and PRAGMA inventory; foreign_key_check returned `[]`; integrity_check returned `['ok']`.
- **Data state:** 1 Company, 7 Industries, 8 FinancialMetrics, 2 FinancialPeriods, 2 Reports, 2 ReportVersions, 2 IngestionRuns, 505 RawFinancialFacts. Canonical fact/report/provenance/approval/share-history tables are present but empty; normalized facts and Market/FX data are empty. `forecast_versions` and `forecast_input_refs` are absent on this target.
- **Lineage interpretation:** The three `unexpected_version_names` warnings are false positives from `inspect_database_migration_state.py` checking only clean-install names. `src/migrations/runner.py` explicitly supports the observed historical-v9 chain: v9 `codal_excel_source_metadata`, v10–v13 `*_after_legacy_v9`. The observed ledger is a valid historical-v9 prefix, not a mixed or corrupted ledger.
- **Limits:** The inventory identifies the configured DB file using the static URL and supplied working directory; it does not independently capture the live SQLAlchemy engine connection or establish additional environments. Database remains at v13; no v14–v20 migration was run or accepted. Migration 17/18 rebuild preservation and isolated clean/historical-v9 rehearsal remain open.
- **Disposition:** Local configured DB inventory reconciled. Tasks 005/011/012 remain PARTIAL; W4 remains OPEN; acceptance NOT BASELINED. No pytest, SQL write, migration, schema change or data mutation was performed by the assistant.
- **Updated artifacts:** W4 report, Task Checklist Register, Master Packet §9.235, DATABASE_CURRENT_STATE and this Work Log.


## DB-WL-090 — W4 forecast-trigger dependency regression correction (2026-12-15)

- **Wave / Tasks:** W4; Tasks 011/DB-MIG-001 and 012/DB-MIG-002, regression support.
- **Issue:** Owner's first focused run reported 14 passed / 2 failed because SQLite rejected `INSERT ... DEFAULT VALUES` in the two trigger fixture definitions before dependency inspection ran.
- **Correction:** Updated only `src/tests/test_stage1_database_integrity.py` to use explicit Forecast target columns and VALUES in both INSERT-trigger fixtures. The Migration 19/20 implementation was not changed in this correction.
- **Verification:** Owner reran `.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_forecast_trigger src\tests\test_stage1_database_integrity.py`; result **16 passed / 0 failed in 1.25s** (2026-12-15). Assistant did not run pytest.
- **Boundary:** Focused regression success does not establish full migration rehearsal, target-specific Migration 17/18 rebuild preservation, or rollout approval. Tasks 005/011/012 remain PARTIAL; W4 OPEN; acceptance NOT BASELINED.
- **Code commit:** `b3361e17755cc8a7a42be8d621180309ff70a9ae`; updated test blob verified by refetch.


## DB-WL-091 — W4 Migration 17/18 rebuild-preservation hardening (2026-12-15)

- **Wave / Tasks:** W4; Tasks 005/011/012, Migration 17/18 preservation and rollout-safety evidence.
- **Review finding:** The shared BANK template root rebuild (clean lineage v17; historical-v9 lineage v18) dropped caller-created SQL indexes/triggers attached to `company_table_template` because only migration-owned objects were recreated.
- **Implementation:** `src/migrations/runner.py` now snapshots/recreates SQL indexes and triggers, compares every copied legacy field row-for-row, verifies exact post-rebuild FK definitions, and fails closed for unsupported legacy columns, CHECK/UNIQUE constraints, FK definitions, and reserved index-name collisions.
- **Regression:** `src/tests/test_template_catalog_repository.py` now verifies a custom index survives and a custom AFTER INSERT audit trigger remains behaviorally active after rebuild.
- **Commits:** Runner cumulative hardening `7f4de583df20aada2fe1e2e1cdace156a57a0789`; regression `7a438d703077b270aea91e78b0b7cc7749b0ad93`. Both files were refetched and exact-content verified.
- **Verification boundary:** Owner has not yet run the new test. No pytest, migration, operational SQL, or database write was performed by the assistant. No test pass is claimed. Isolated clean v14–v19 and historical-v9 v14–v20 rehearsal remains open.
- **Status:** Tasks 005/011/012 PARTIAL; W4 OPEN; acceptance NOT BASELINED.


## DB-WL-092 — Owner verification of template rebuild preservation regression (2026-12-16)

- **Wave / Tasks:** W4; Tasks 005/011/012.
- **Command scope:** Focused test `test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk` in `src/tests/test_template_catalog_repository.py`.
- **Owner-reported result:** **1 passed / 26 deselected in 35.41s**.
- **Evidence meaning:** The targeted legacy-root rebuild scenario passed, including custom index retention, custom trigger behavior, retained version linkage, and no FK violations as asserted by the test.
- **Boundary:** This is not a full test-module run, both-lineage migration rehearsal, rollback-path proof, or installed operational DB safety evidence. No additional tests or migrations were run by the assistant.
- **Status:** W4 OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.


## DB-WL-093 — W4 atomic rollback regression added (2026-12-16)

- **Scope:** Migration 17 clean / Migration 18 historical-v9 shared BANK template-root rebuild.
- **Test added:** `test_shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails` in `src/tests/test_template_catalog_repository.py`.
- **Fault injection:** SQLite authorizer denies creation of a specific preserved custom trigger during replay, after the replacement table has been renamed into place.
- **Assertions:** Legacy table columns and complete row values are restored; custom trigger remains; temporary replacement table is absent; original `foreign_keys=ON` connection setting is restored.
- **Commit:** `ab542ce129259b5dcd7ea063b8af66b24c010765`; refetched and exact-content verified.
- **Verification:** Owner has not run this new regression. No test pass is claimed; no migration or operational DB action was performed by the assistant.
- **Status:** W4 OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## DB-WL-094 — W4 owner verification: atomic template rebuild rollback (2026-12-16)

- **Scope:** The two focused shared BANK template-root rebuild regressions in `src/tests/test_template_catalog_repository.py`.
- **Owner command:** `pytest -q --basetemp .pytest_w4_rebuild_atomic ... -k "shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk or shared_bank_scope_migration_rolls_back_when_custom_trigger_restore_fails"`.
- **Owner-reported result:** **2 passed / 26 deselected in 77.35s**.
- **Evidence meaning:** Both targeted preservation and injected rollback/fail-closed cases passed. Assertions cover preserved custom schema behavior, retained version/FK linkage, restoration of original legacy schema/data and trigger after injected replay failure, absence of temporary replacement table, and restoration of FK pragma state.
- **Boundary:** Focused helper-level tests only; not full clean/historical-v9 migration rehearsals, installed operational DB evidence, or rollout authorization. No migrations or operational DB writes were performed by the assistant.
- **Status:** W4 OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## DB-WL-095 — Historical-v9 end-to-end migration rehearsal coverage (2026-12-16)

- **File:** `src/tests/test_historical_v9_recovery_lineage.py`.
- **Change:** The historical-v9 lineage test now pauses at v18, creates real Forecast output tables plus a linked `forecast_input_refs` row, and creates an unrelated sentinel table/row before resuming through v20.
- **Assertions:** Forecast output tables are removed by historical-v9 migration 19; unrelated sentinel data survives; legacy CODAL source metadata columns remain; the expected v9–v20 migration ledger and final schema markers remain correct.
- **Why:** Previously the historical-v9 test reached v20 with Forecast tables already absent since the v8→v9 history, so migration 19 was effectively tested as a no-op in that lineage.
- **Commit:** `e98b600c20376a0f0bddfdfb2e1543929650cf82`; file refetched and exact-content verified.
- **Owner verification:** Pending. No pass is claimed; no operational DB or migration was run by the assistant.
- **Status:** W4 OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## DB-WL-096 — Owner verification: migration lineage rehearsal tests (2026-12-16)

- **Owner command scope:** Selected tests from `src/tests/test_historical_v9_recovery_lineage.py` and `src/tests/test_stage1_database_integrity.py`.
- **Owner-reported result:** **3 passed / 17 deselected in 22.79s**.
- **Evidence:** Strengthened historical-v9 continuation through v20 passed with actual Forecast output tables/input reference present before the v19 removal and unrelated sentinel data retained; selected clean-lineage checks also passed.
- **Boundary:** Disposable SQLite regression tests only. No claim of live operational DB identity, other-environment parity, or rollout authorization.
- **Status:** W4 OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.


## DB-WL-090 — Migration 19/20 nullable guard collision hardening (2026-12-16)
Reviewed the nullable guard helper, used as clean Migration 19 and historical-v9 Migration 20. It has no table rebuild; it preflights schema and six invalid legacy data predicates, then installs 12 triggers transactionally. Identified IF NOT EXISTS name-collision fail-open risk. Changed helper to validate existing reserved trigger SQL against exact expected DDL, fail closed before partial installation on mismatch, and retain idempotent acceptance of exact existing guards. Added a collision regression test. Commits: 0efc97535cb11da21deaf7e11f5d09ba7866d991 and e3dfcbdd8dc3ad0c9ed1b1cb2969d69f2e035464. Awaiting owner-run tests; no test execution or operational DB migration by assistant.


## DB-WL-091 — Owner verification of nullable integrity guards (2026-12-16)
Owner-reported runs:
- `src/tests/test_schema_integrity_parity.py` (`--basetemp .pytest_w4_nullable_guards`): **50 passed, 0 failed** in 1256.58s.
- `src/tests/test_historical_v9_recovery_lineage.py src/tests/test_stage1_database_integrity.py -k "historical_v9_metadata_lineage_continues_forward_without_losing_columns or clean_install_lineages or nullable"` (`--basetemp .pytest_w4_nullable_lineages`): **1 passed, 19 deselected** in 61.58s. Only the strengthened historical-v9 lineage test was selected by this expression; do not treat it as a full clean/historical lineage suite.
The 50-test parity module run verifies the nullable guard collision hardening, no-partial-install preflight, idempotence, and valid-row acceptance. No operational DB migration. W4 remains OPEN/PARTIAL; other W4 task criteria remain open.


## DB-WL-097 — W4 Task 005: read-only inventory inspector lineage fix (2026-12-16)

- **Finding:** `src/scripts/inspect_database_migration_state.py` compared only clean-lineage names for migrations 9–11, causing false-positive warnings on the historical-v9 lineage.
- **Change:** Added complete clean v9–v19 and historical-v9 v9–v20 migration-name maps. Classification is based on the exact v9 ledger entry; subsequent names are compared only with that lineage. Missing, duplicated, or unknown v9 history is reported as UNKNOWN rather than inferred.
- **Regression tests:** Added `src/tests/test_inspect_database_migration_state.py` for clean, historical-v9, and unknown/ambiguous histories.
- **Commits:** source `793247f468f508f10eceaf3d5e89451fc259d0de`; tests `2d654c9a000660a6f0cc837d5441dae10ec2e440`. Both files refetched and exact-content verified.
- **Verification boundary:** Owner-run test and fresh read-only inventory output are pending. No tests were run by the assistant; no database was opened, modified, or migrated.
- **Remaining limitation:** the inspector reads the static `DATABASE_URL` assignment and depends on the launch working directory; it does not prove live process connection identity or enumerate externally configured deployment targets.
- **Status:** Task 005 PARTIAL; W4 OPEN; Tasks 011/012 PARTIAL; acceptance NOT BASELINED.


## W4 Task 005 — owner verification of lineage-aware inventory (2026-12-16)

Owner supplied `temp.md` with the focused test and read-only inventory output:

- `src/tests/test_inspect_database_migration_state.py`: **3 passed in 0.47s**.
- Working directory: `D:\\winprojects\\analyzer`; configured URL: `sqlite:///./tehran_stock.db`; resolved file and `PRAGMA database_list` both identify `D:\\winprojects\\analyzer\\tehran_stock.db`.
- SQLite 3.45.3; `query_only=1`; journal mode `delete`; file size 688,128 bytes; last modified 2026-12-01 15:38:02 UTC.
- Migration ledger is contiguous v1–v13 and correctly classified `HISTORICAL_V9`; no missing/duplicate/invalid versions, and `unexpected_version_names=[]`.
- `PRAGMA foreign_key_check` returned no violations; `PRAGMA integrity_check` returned `ok`.
- `raw_financial_facts` has 505 rows; both `source_sheet` and `source_column_header` are populated for all 505. `reports` and `report_versions` each have 2 rows; `ingestion_runs` has 2; `industries` has 7.
- `forecast_versions` and `forecast_input_refs` are absent from this inspected file. The 2 report rows both use `CODAL_XLSX_TEMP_TEST` as `report_type`.
- Canonical and share-history structures are present but their inspected tables are empty; Market/FX tables are present and empty. The output also confirms Jalali identity indexes and validation/identity triggers are installed.

**Evidence boundary:** this verifies one configured local file reached through a statically declared URL and the supplied working directory. It does not prove that a running application process uses this exact connection, discover environment-variable/launcher overrides, or inventory other deployment targets. Therefore Task 005 remains PARTIAL. The Forecast tables are absent in this one target, but this observation alone is not the owner's explicit per-target retention/deletion decision required by Task 011. Full disposable clean v14–v19 and historical-v9 v14–v20 rehearsals remain outstanding under Task 012. No migration or database write was performed.


## DB-WL-098 — W4 final lineage rerun and declared database scope (2026-12-16)

Owner reran the selected post-hardening migration regressions: **3 passed, 17 deselected in 42.87s**. The command selected the clean-install path without Forecast output tables, clean v17 sentinel preservation, and historical-v9 continuation with Forecast output tables/input references present before removal. These were disposable-SQLite tests; no operational database migration was run.

Owner confirmed that the application has one database only and the main application will not be used for development. The previously inventoried configured file is the sole application database in the declared scope; development/test checks use isolated disposable fixtures rather than a second application development database. The inventory is still a read-only inspection of the configured file and does not independently observe a live process connection.

Scope reconciliation: Task 005's database-count question is resolved, retaining the live-connection identity caveat. The sole inventoried application database has no Forecast output tables or rows; the historical-v9 disposable test confirms their removal when legacy Forecast tables and linked input rows are present. Task 012 remains PARTIAL for any full-lineage rehearsal criteria beyond the three selected tests. W4 remains OPEN. No operational migration or write was performed.


## DB-WL-099 — W4 clean-lineage data-backed Migration 17 rehearsal test (2026-12-16)

- **Task / Wave:** Task 012 / DB-MIG-002; W4.
- **Gap found:** Existing clean fresh-install completion and clean v17→v19 Forecast/sentinel tests were separate from the helper-level custom-schema rebuild regression. The actual clean Migration 17 boundary had not yet been exercised in one data-backed forward path with pre-existing legacy root/version rows and caller-created schema objects.
- **Change:** Added `test_clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects` to `src/tests/test_template_catalog_repository.py`. It pauses a disposable clean lineage at v16, seeds a BANK company, legacy company-scoped template and linked version, adds a custom index and INSERT audit trigger, resumes through v19 twice, and asserts root scope/identity, version linkage, custom index/trigger retention and behavior, exact v1–v19 ledger, Forecast table absence, and empty FK check.
- **Commit:** `3b2967e5e52705c1513fc094a11fb207be3b9eaf`; refetched and exact-content verified.
- **Owner command:** `pytest -q --basetemp .pytest_w4_clean_lineage_rebuild src/tests/test_template_catalog_repository.py -k clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects`.
- **Verification:** Pending owner run. No pytest was run by the assistant; no operational database was opened, written, or migrated.
- **Status:** Task 012 PARTIAL; W4 OPEN.


## DB-WL-100 — Correct clean-lineage test expectation after owner failure (2026-12-16)

Owner ran the new Task 012 clean-lineage Migration 17 regression: **1 failed, 28 deselected in 35.88s**. The failing assertion expected the original root row's `created_by` to change to `after-v17`, but the fixture exercises an `AFTER INSERT` audit trigger by inserting a separate second row. The original row is not updated and must retain `before-v17`.

Corrected the expected value to `before-v17`; commit `c83e8a9c6ead062fc73f5f8c40f07c328a46b81c`, refetched and exact-content verified. Corrected test rerun pending. No claim of pass and no operational database migration.


## DB-WL-101 — Corrected clean-lineage Migration 17 regression passed (2026-12-16)

Owner reran the corrected test:
`pytest -q --basetemp .pytest_w4_clean_lineage_rebuild src/tests/test_template_catalog_repository.py -k clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects`

Result: **1 passed, 28 deselected in 40.15s**. The test covers the actual disposable clean v16→v19 path with existing template root/version data, custom index and INSERT trigger preservation and behavior, idempotent repeat upgrade, exact ledger, Forecast output table absence, and empty FK check. The earlier failed run was due to an incorrect assertion expectation and is superseded by this passing corrected run. No operational database migration was run. Task 012 remains PARTIAL pending complete AC reconciliation; W4 OPEN.


## DB-WL-102 — Task 012 cross-lineage rehearsal coverage reconciliation (2026-12-16)

- **Clean lineage:** corrected data-backed v16→v19 Migration 17 regression owner result **1 passed, 28 deselected in 40.15s**. This joins the earlier clean install/Forecast sentinel tests and verifies the actual root rebuild with existing root/version data and caller-created schema objects.
- **Historical-v9 lineage:** strengthened v8→v20 continuation test owner result **1 passed** in the recorded filtered run; it creates real Forecast output/input rows before the v19 drop and checks unrelated/source metadata sentinels.
- **Nullable guard:** post-hardening parity module **50 passed** and selected historical continuation **1 passed**; post-hardening three-path lineage rerun **3 passed, 17 deselected in 42.87s**.
- **Reconciliation:** the clean Migration 17 full-forward-path test gap is closed. This is isolated SQLite rehearsal evidence, not an operational migration. Task 012 remains PARTIAL for rollout/backup/rollback acceptance, owner approval boundaries, and formal original-AC reconciliation. W4 OPEN.


## DB-WL-103 — Task 012 operational migration and recovery protocol design (2026-12-16)

- **Task / Wave:** Task 012 / DB-MIG-002; W4.
- **Source review:** `MigrationRunner.upgrade()` applies each migration and records its ledger row in a separate transaction; there is no transaction spanning the whole upgrade or the apply-plus-ledger pair. An interruption can therefore leave schema state ahead of the ledger. The safe default is STOP and whole-file restore from a verified pre-migration backup, not blind retry or manual ledger editing.
- **Protocol drafted:** exact target/lineage freeze; writer quiescence and sidecar checks; SQLite backup API into a new immutable external destination; hash + read-only integrity/FK/ledger/data verification; fresh disposable candidate rehearsal; explicit owner authorization; one controlled target invocation; post-migration acceptance; atomic same-volume restore from verified backup while connections are closed; preservation of failed DB and backup; disposable recovery drill.
- **Existing recovery precedent:** the 2026-12-01 v1–v13 historical-v9 workflow demonstrated backup-API candidate creation, independent audit, pinned-hash safety copy and same-volume atomic replacement. Its scripts are pinned to the old candidate and hashes and are not a reusable v20 rollout tool.
- **Unclosed evidence:** no current v20 operational backup/restore drill, no generic guarded v19/v20 rollout invocation, no new operational backup, no migration and no owner approval. No files/database outside GitHub documentation were changed.
- **Status:** Task 012 PARTIAL; W4 OPEN; acceptance NOT BASELINED.


## DB-WL-104 — Reusable SQLite backup/restore utility added (2026-12-16)

- **Files:** `src/scripts/sqlite_migration_safety.py`; `src/tests/test_sqlite_migration_safety.py`.
- **Implementation:** explicit-path CLI for SQLite online backup and hash-pinned whole-file restore; exclusive destinations; sidecar refusal; read-only integrity/FK/ledger verification; pre-restore safety copy; same-directory staging and atomic replacement; failed-target preservation and rollback attempt after injected post-replacement verification failure.
- **Safety scope:** no implicit app path, no migration execution, no ledger mutation, no downgrade, no operational target authorization.
- **Tests added:** backup/overwrite, non-empty sidecar, successful restore, hash mismatch, existing safety-copy collision, and injected post-replace failure with rollback.
- **Commits:** script `d92e1948e86d19c3facde7359aeec2177fe55afa`; tests `4f7adb8dba199f9ebbdbb27a34bfe12e8f648508`; both refetched and exact-content verified.
- **Owner verification:** pending. Suggested command:
  `.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_sqlite_safety src\tests\test_sqlite_migration_safety.py`
- **Status:** Task 012 PARTIAL; W4 OPEN. No operational DB access, backup, restore, or migration was performed.


## DB-WL-105 — Lineage-aware disposable migration rehearsal tool (2026-12-16)

- Added `src/scripts/rehearse_sqlite_migration_candidate.py`: explicit source/candidate/lineage arguments; exact contiguous source-ledger validation against clean or historical-v9 migration sequence; source integrity/FK preflight; SQLite Backup API candidate creation; migration execution only on candidate; exact final ledger/integrity/FK verification; fail-closed destination collision and wrong-lineage behavior.
- Added `src/tests/test_rehearse_sqlite_migration_candidate.py`: clean v19 no-op rehearsal and source immutability; wrong-lineage refusal before candidate creation; existing-candidate refusal.
- Script commit `db700ce2c2620d7a7afe298b65f725a6502216cf`; test commit `60c9aed9a951d3e9c6ebd460058bae7e166ef2c2`; both fetched and exact-content verified.
- Safety utility connection-close correction commit `9212598715b9913c61fe8d15c7751d762e07043f`, fetched and exact-content verified.
- **Owner verification:** `test_sqlite_migration_safety.py` **6 passed in 5.87s**; `test_rehearse_sqlite_migration_candidate.py` **3 passed in 113.46s**. Historical-v9 candidate rehearsal is not yet verified.
- No tests run by assistant; no operational DB access, backup, restore, or migration. Task 012 PARTIAL; W4 OPEN.


## DB-WL-106 — Owner verification of SQLite safety and candidate rehearsal tools (2026-12-16)

- Owner ran `src/tests/test_sqlite_migration_safety.py`: **6 passed in 5.87s**.
- Owner ran `src/tests/test_rehearse_sqlite_migration_candidate.py`: **3 passed in 113.46s**.
- Combined result: **9 passed, 0 failed**. This verifies the focused safety utility tests and the clean-lineage candidate rehearsal test cases, including source immutability and fail-closed lineage/destination checks.
- Not yet verified: historical-v9 v13→v20 candidate rehearsal; end-to-end disposable restore/recovery drill; operational rollout authorization. No operational database was opened, backed up, restored, or migrated.
- **Status:** Task 012 PARTIAL; W4 OPEN.


## DB-WL-107 — Restore rollback path and exact-hash hardening (2026-12-16)

- Source review found that pre-existing `.failed-restore` or `.rollback.tmp` artifacts should stop restore before any target replacement. Added preflight refusal for both paths.
- Strengthened rollback acceptance: after restoring the pre-restore safety copy, verify the target against that safety copy's exact SHA-256, not integrity alone.
- Added parameterized regression coverage for both artifact collisions and an exact-hash assertion in the injected post-replacement failure test.
- Source commit `89e5aa2a8bb282da93a7c7f3e31ff62856b24b24`; test commit `be2f3e945d20d5634cf1a92a106c12a0311f33f8`; both refetched and exact-content verified.
- Owner rerun of `test_sqlite_migration_safety.py` is pending. The prior 6-pass result predates this hardening.
- No operational DB access, backup, restore, or migration. Task 012 PARTIAL; W4 OPEN.


## DB-WL-108 — Hardened SQLite safety module owner verification (2026-12-16)

- Owner reran `src/tests/test_sqlite_migration_safety.py` after restore rollback hardening.
- Result: **8 passed in 10.44s**.
- This confirms the focused module including pre-existing `.failed-restore` / `.rollback.tmp` collision refusal and exact SHA-256 verification of the restored safety copy after an injected post-replacement failure.
- This is not the end-to-end disposable restore/recovery drill. Historical-v9 v13→v20 candidate rehearsal, full recovery drill, and explicit operational authorization remain outstanding.
- No operational database was opened, backed up, restored, or migrated. Task 012 PARTIAL; W4 OPEN.


## DB-WL-109 — Historical-v9 candidate rehearsal validator and regression (2026-12-16)

- Found and corrected a lineage-validation defect: the historical-v9 continuation list contains only v10–v20, while source validation must compare against the full v1–v20 ledger. The validator now builds the expected prefix from clean v1–v8, historical marker v9 `codal_excel_source_metadata`, and historical-v9 v10–v20.
- Added a disposable end-to-end regression that constructs a historical-v9 v13 source and rehearses a separate candidate to v20. It checks exact source/final ledger boundaries, byte-identical source immutability, sentinel survival, and legacy source metadata column preservation.
- Script commit `853ffe6272b7eca81065de2401d12c32677624f3`; test commits `3e886bc44c3b9e2aa7cd584d75409d17529c4f10` and engine cleanup `89ad6192bfeec297020e6c961c311a9847883b51`. All files refetched and exact-content verified.
- Owner test pending; run the focused command recorded in WAVE_W4_REPORT.md. Earlier 3-pass candidate suite predates this change.
- No operational DB access, backup, restore, or migration. Task 012 PARTIAL; W4 OPEN.

## DB-WL-110 — Historical-v9 v13→v20 candidate rehearsal verified (2026-12-16)

- Owner ran the focused candidate rehearsal regression: **1 passed, 3 deselected in 41.41s**.
- Verified assertions cover historical-v9 v13 source acceptance, v20 final ledger, byte-for-byte source immutability, sentinel preservation, and legacy source metadata column preservation.
- This is disposable candidate regression evidence only. No operational DB migration or restore/recovery drill occurred.
- Task 012 remains PARTIAL; W4 OPEN.


## DB-WL-111 — Disposable SQLite backup/restore recovery drill regression added (2026-12-16)

- Added an end-to-end disposable test that creates a v13 historical-v9 source with FK-linked data, creates a SQLite online backup, restores it over a separate disposable target with a different state, and verifies source immutability, exact backup/restored hash, safety-copy retention, exact ledger, row-level data, integrity and FK checks.
- Test commits: `6aa3c8bfd71b41a977adebfceb934914301aae45` and assertion correction `69e1c0cfc627db77eac81c66b293d35380448e06`. Refetched test file contains corrected assertions.
- Owner must run full `src/tests/test_sqlite_migration_safety.py`; previous 8-pass run predates this test.
- No operational DB was backed up, restored, or migrated. Task 012 PARTIAL; W4 OPEN.

### Recovery-drill test correction after owner run (2026-12-16)

Owner ran the full SQLite safety module and reported **8 passed, 1 failed in 12.42s**. The sole failure was in the new disposable recovery-drill test: it compared the online-Backup-API safety-copy file hash with the original target file hash. That byte-for-byte equality is not a valid expectation because SQLite backup can produce a logically equivalent database file with different physical bytes. The restore implementation itself completed; the failing assertion was the test's hash assumption.

Corrected the test to compare the safety-copy hash with the safety_copy_sha256 returned by restore_database, then independently verify the safety-copy's pre-restore payload and migration ledger. Removed the now-obsolete original-target hash snapshot. Test commit: 036fd5f56f00e747831fdef30b52d8de69de55b2; cleanup commit: 102381897b71e9fea6a2db46bcb80baa0aaa3ee6. The updated test file was refetched and exact-content verified after both commits. Owner rerun is pending:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_recovery_drill src\tests\test_sqlite_migration_safety.py
```

No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


### Owner verification — disposable SQLite backup/restore recovery drill (2026-12-16)

Owner reran the full safety module after correcting the recovery-drill test's invalid file-hash assumption. Result: **9 passed in 12.39s**. This includes the disposable backup→restore drill, source immutability, hash-pinned restored target, safety-copy verification, migration-ledger and row-level data checks, SQLite integrity/FK checks, plus the prior backup/restore refusal and rollback regressions. The safety copy is validated against the SHA-256 returned by its own SQLite Backup API operation and its pre-restore payload/ledger are independently asserted; physical byte identity with the original target is not assumed.

This closes the owner-run disposable recovery-drill test gate. It does not constitute a recovery drill against the application database, live-writer quiescence proof, or operational migration authorization. No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN pending remaining task acceptance criteria and explicit owner-only operational decisions.


## DB-WL-113 — W4 final reconciliation and W6 coordinated source audit (2026-12-16)

- **W4 / Task 012:** owner supplied **9 passed in 12.39s** for the full test_sqlite_migration_safety.py module. This closes the disposable backup/restore recovery-drill regression gate.
- **W4 assistant-executable scope:** current code, focused regressions and documentation are complete for the identified inventory classification, migration rebuild preservation/rollback, clean/historical-v9 candidate rehearsal, and disposable backup/restore safety work.
- **W4 owner-only residuals:** Task 005 live connection/deployment identity evidence if required; Task 011 explicit destructive Forecast disposition approval; Task 012 specific operational migration authorization, maintenance window, verified target backup and rollback operator. No operational database action was taken. W4 delivery is complete, but formal acceptance remains OPEN / NOT BASELINED; Tasks 005/011/012 remain PARTIAL.
- **W6 / Tasks 016 and 033:** completed coordinated current-source review of template_repository.py, template_lifecycle.py, adapter.py, canonical_writer.py, models/template_catalog.py and existing catalog/matcher/adapter tests. Current code enforces shared BANK industry scope without company fallback, scoped template approval, deterministic matching, explicit template-owned period groups, source-hash validation and independent Writer validation.
- No source defect was established; no speculative implementation/test was added. Real workbook/template identity and geometry, semantic Metric/Dimension approval and independent later-period workbook remain owner-gated.
- **W6 baseline unchanged:** 10/15 ACs met = **66.7%**; Task 016 4/7, Task 033 6/8. Existing owner-run test evidence is reused; no new tests were run by the assistant.

## DB-WL-114 — W4 final synchronized owner verification and reconciliation (2026-12-17)

- Owner ran the synchronized current-master command across migration connection transactions, BANK template catalog/rebuild, historical-v9 lineage, stage-1 integrity and schema parity: **104 passed in 14.17s, 0 failed**.
- This supersedes the two earlier 102 passed / 2 failed runs. Both failures were test callers of the removed _apply_shared_bank_template_scope(engine) compatibility entry point. Restored a transactional wrapper in commit 04d1268317958e4f632fef3f3723a7c86101c5ee; exact file refetched and verified. Production MigrationRunner remains on the connection-native callback.
- Together with the already recorded 9-pass disposable recovery drill, clean/historical-v9 candidate rehearsal, BANK rebuild preservation/rollback, and read-only inventory, all assistant-executable W4 delivery is complete.
- Owner confirmed one application DB and no separate application development DB. The sole inventoried target lacks Forecast output tables; no operational Forecast drop is needed on that target.
- **Wave:** CLOSED / RECONCILED. **Tasks 005/011/012:** remain PARTIAL under their broader original outcomes. Live connection identity caveat retained; any future operational migration requires separate explicit target/window/backup/rehearsal/rollback authorization. No operational DB action occurred. Wave acceptance remains NOT BASELINED.

## DB-WL-115 — W2 final owner evidence reconciliation and Wave closure (2026-12-17)

- Owner's three W2 partitions remain verified: **116 + 84 + 124 = 324 passed, 0 failed across 19 unique modules**. No rerun requested.
- Reused the owner's W4 read-only inventory for W2 Task 001 installed-schema evidence: sole configured application DB, SQLite 3.45.3, historical-v9 ledger v1–v13, full table/column/FK/index inventory, integrity_check=ok and no FK violations. Owner confirmed no second application development DB. Live process connection identity caveat remains.
- Task 001 PARTIAL: exhaustive per-object ORM/DDL/lineage crosswalk, complete caller inventory and compiled metadata comparison remain incomplete; do not re-request the already supplied installed DB inventory.
- Task 003 PARTIAL: 1 Company / 7 Industries counts known; sanitized approved code/name list, blank/duplicate ticker counts and legacy-field consumer disposition remain unproven.
- Task 027 PARTIAL: current Excel/CSV orchestration and synthetic writer/readback test coverage are established; representative real workbook/revision identity and owner-run ingestion acceptance remain open.
- **Wave:** CLOSED / RECONCILED. Discovery 6/6, Delivery 5/5, Reconcile 6/6; owner test verification 324/0. Tasks 001/003/027 remain PARTIAL. Acceptance NOT BASELINED; no AC denominator inferred. No schema/migration/data mutation occurred.

## DB-WL-116 — W3 final owner-test and source-audit reconciliation (2026-12-17)

- Owner-run W3 partitions verified: **104 + 93 + 385 = 582 passed, 0 failed across 18 distinct modules**. The tested local revision SHA was not supplied.
- Current-source crosswalk and documentation delivery for Tasks 002/004/008/010 is complete. No further assistant-executable read-only delivery work is identified.
- Reconcile stage resolved as NOT BASELINED; no numeric Wave percentage inferred because the authoritative Task AC denominator is incomplete. DB-DES-003 §12 and DB-DES-005 §11 remain linked contract criteria, not formal Task baselines absent owner confirmation.
- Owner residuals retained: fiscal-calendar change policy and approved multi-period workbook; sanitized Report/ReportVersion identity/revision rows; manual ShareHistory policy; CorporateAction active writer/caller or explicit no-path confirmation; formal AC source/clarification for Tasks 002/004 and baseline promotion decision for Tasks 008/010.
- **Wave:** CLOSED / RECONCILED as source-audit/delivery workstream. Tasks 002/004/008/010 remain PARTIAL. Implementation remains gated by owner decisions and evidence. No operational DB, SQL, migration or data mutation occurred.

## DB-WL-117 — W5 owner policy and regression evidence reconciliation (2026-12-17)

- Incorporated owner decision: one shared BANK periodic/interim structure across 3/6/9/12-month reports; Parsian current-hash workbook is reference template; monetary amounts use million Rial, non-monetary units retain actual units; monthly activity taxonomy remains separate.
- Reconciled all 11 W5 prepared test modules against successful owner-run W2 and W3 partitions. W2 covers template catalog/matching, adapter, canonical input, admission, writer and repository; W3 covers canonical queries, period assignment, canonical Stage5 adapter and Stage5 Forecast. No duplicate test run requested; no separate W5 aggregate pass count claimed.
- Reconfirmed semantic boundary: monthly 18 Metric / 7 Dimension inventory remains candidate; periodic 459-cell candidate remains 227 classified/partially mapped, 232 candidate/unresolved, zero canonical Metric IDs. D211 correction and nine temporal updates remain report-only; candidate JSON unchanged.
- Owner-only residuals remain: monthly A28/A29 and expense/sign/FX/net-vs-gross/source-adjustment semantics; approved canonical Metric/Dimension identities; independent 3/9/12-month evidence and corrected source revision; Restatement Bridge, supplementary/multi-level scope, Comprehensive Income defect reproduction and Postbank identity.
- **Wave:** CLOSED / RECONCILED as a standards/evidence delivery workstream. Tasks 007/022/023 remain PARTIAL; acceptance NOT BASELINED. No workbook, JSON, code, schema, migration or DB was changed.

## DB-WL-118 — W1 final cross-wave reconciliation (2026-12-17)

- Reconfirmed W1's existing CLOSED / RECONCILED status and owner-run result **179 passed in 3092.75s**.
- Later W2/W3/W4 regression results reuse or extend overlapping schema, lineage, PIT, ingestion and migration modules; they do not reopen W1 or justify a duplicate test run.
- Task 013 remains PARTIAL with AC1 owner-blocked; Task 017 remains PARTIAL with Jalali FinancialPeriod, supported-schema, nullable composite UNIQUE/concurrency and production behavior limitations.
- W1 checklists remain Discovery 7/7, Delivery 6/6, Reconcile 6/6. Acceptance remains NOT BASELINED due Task 017's narrative scope without numbered AC denominator.
- No formal Task status/AC changed; no operational DB or migration was accessed.

## DB-WL-119 — Task 017 SQLite/Jalali regression correction (2026-12-17)

- Source review found Migration 12 already creates partial unique indexes for non-NULL normalized and derived source IDs on DerivedFinancialFactInput. The old Task 017 test incorrectly exercised only metadata's nullable composite UNIQUE and treated SQLite's NULL-distinct behavior as an unresolved runtime gap.
- Commit 1d05e68cd97385ea576d45e889deacbc1538139f updates the test to apply Migration 12 and require duplicate source-role rows to fail; it also adds direct-SQL canonical Jalali period INSERT/UPDATE tests for leap-year acceptance and non-leap Esfand-30 rejection.
- No migration, operational DB or existing data changed; only the isolated test source was updated.
- Owner must run after Sync: pytest src/tests/test_task017_model_constraints.py -q. Until the result is received, the new coverage is UNVERIFIED and Task 017 remains PARTIAL.
- Legacy FinancialPeriod remains Gregorian SQL Date; Jalali-native behavior is tested on CanonicalFinancialPeriod, avoiding a semantic conflation.


## DB-WL-120 — W2–W5 premature Wave-closure correction (2026-12-17)

- Reconciled the current status corrections in all four detailed Wave reports against the Master Packet, checklist register and rolling Work Log.
- Found that older administrative reconciliation entries in the Master Packet/checklist/Work Log still described W2–W5 as CLOSED even though the member Tasks remained PARTIAL and the detailed Wave reports explicitly superseded those closures.
- Added Master Packet §9.258 as the current status authority and appended a checklist correction. **W2, W3, W4 and W5 are OPEN** until every member Task reaches its authoritative Outcome/Acceptance Criteria or receives a formally approved scope disposition.
- No member Task status changed. Existing owner-reported test evidence is preserved; no duplicate test run is requested solely for this documentation correction. Wave acceptance remains NOT BASELINED where formal AC denominators are incomplete.
- Documentation-only change. No source code, tests, workbook, candidate JSON, ORM, schema, migration, operational database or data was changed or accessed. No pytest was run.


## DB-WL-121 — Task 003 Company symbol index metadata parity (2026-12-17)

- Revalidated the approved global ticker uniqueness requirement against current migration source. Migration 9 already creates uq_company_ticker and the partial uq_company_codal_symbol index with duplicate preflight; the earlier audit statement that ticker uniqueness was absent was imprecise.
- Corrected the actual ORM parity gap: src/models/entity.py now declares both migration-managed unique indexes, including the codal_symbol IS NOT NULL predicate. Added a regression assertion in src/tests/test_stage1_database_architecture.py; this module is already part of W2 Part 1.
- Owner verification is pending after Sync. The assistant did not run pytest. No extra preliminary test command is requested; verify through the coordinated W2 partition run when the W2/W5 source batch is ready.
- Task 003 remains PARTIAL for versioned/fail-visible seed lifecycle, legacy Company/Industry schema disposition, full caller inventory and actual catalog/data evidence. No migration or operational database was accessed or changed.


## DB-WL-122 — Coordinated W2/W5 owner input package (2026-12-17)

- Created database/reports/W2_W5_CONSOLIDATED_OWNER_INPUT_PACKAGE.md to consolidate the remaining owner-only evidence and decisions for Tasks 003/027/007/022/023.
- Preserved already approved Company identity/ticker and shared BANK periodic scope/unit decisions; they are not re-asked. Separated source artifacts, semantic decisions, catalog state and acceptance-baseline authority.
- Included the new Company symbol metadata parity test in the existing W2 Part 1 verification boundary; no isolated preliminary test is requested. Existing W5 module evidence is reused from W2/W3; no duplicate W5 test run is requested.
- W2/W5 remain OPEN and all member Tasks remain PARTIAL. No Task acceptance, schema, migration, workbook, candidate JSON, operational DB or data changed. No pytest was run.


## DB-WL-123 — Task 003 Industry seed drift hardening (2026-12-17)

- Added INDUSTRY_CATALOG_SEED_VERSION = 1 to the approved seven-industry seed definitions.
- Added `_seed_locked_industries()` preflight: exact existing approved code/name definitions are retained; missing approved codes are inserted; changed approved names raise INDUSTRY_CATALOG_SEED_DRIFT before any seed writes. No existing rows are renamed, merged or deleted.
- Changed seed failure handling to rollback and re-raise rather than swallow exceptions after printing.
- Added src/tests/test_industry_seed.py with disposable in-memory SQLite coverage for idempotency, exact seven-code catalog creation, base Metric seed compatibility, and drift failure without partial writes.
- Added the new module to the W2 Part 1 owner-run partition. The prior 324-pass/19-module W2 result predates this module and the Company symbol metadata parity assertion. No pytest was run by the assistant.
- **Residual:** the version is code-level only. Persistent seed-version history and migration registration across clean and historical-v9 lineages remain unimplemented; Task 003 remains PARTIAL. No operational database, migration or data was accessed or changed.


## DB-WL-124 — Task 001 Package A lineage endpoint delta (2026-12-17)

- Corrected the stale Package A migration endpoint crosswalk against the current Migration Runner source.
- Current registered endpoints: clean v1–v20 (terminal `migration_2_foreign_key_retrofit`); historical-v9 v1–v21 (continuation v10–v21, terminal `migration_2_foreign_key_retrofit_after_legacy_v9`).
- Created `database/reports/WAVE_W2_REPORT.md — absorbed current lineage endpoint correction`; linked it from W2 and the Task Checklist Register. Historical v9 identity remains distinct; no lineage renumbering or migration identity reinterpretation was performed.
- This is source-only evidence, not proof of installed schema version or live DB target. Task 001 remains PARTIAL. No pytest, migration, database or data operation was performed.


## DB-WL-125 — Persistent Industry seed history and lineage extension (2026-12-17)

- Added ORM model `IndustryCatalogSeedHistory` with version, catalog name, SHA-256 definition fingerprint and applied timestamp.
- Added clean v21 `industry_catalog_seed_history` and historical-v9 v22 `industry_catalog_seed_history_after_legacy_v9`; both use the same connection-level DDL. The table is excluded from baseline bootstrap and is introduced only by the explicit migration.
- Added SQLite append-only triggers rejecting UPDATE/DELETE of history rows.
- Updated seed execution to validate database version ordering, reject DB-ahead-of-code, verify the current version hash, and persist the version atomically with catalog insertion. Existing catalog name drift guard and rollback/re-raise behavior remain.
- Expanded seed tests for idempotency, persistent version/fingerprint, immutable history, hash drift, version-ahead and catalog drift. Updated clean/historical-v9 lineage tests and endpoint assertions.
- Updated Package A lineage delta and W2/Master Packet/Checklist references: current source endpoints are clean v1–21 and historical-v9 v1–22. Earlier clean v1–20 / historical-v9 v1–21 endpoint statement is superseded.
- No pytest or Migration was run; owner verification pending after Sync. No operational DB or data was accessed or changed. Task 003 remains PARTIAL; W2 remains OPEN.


## DB-WL-126 — Monotonic Industry seed history insert guard (2026-12-17)

- Added `trg_industry_catalog_seed_history_monotonic_insert` to both lineage migrations through the shared DDL function. It rejects inserting any seed version less than or equal to the latest recorded version.
- Added disposable SQLite regression coverage for out-of-order version insertion and expanded migration assertions to require all three immutable/monotonic triggers.
- Updated W2 and Master Packet descriptions. No pytest or migration was executed; owner verification remains pending. No operational database or data was accessed or changed.


## DB-WL-127 — Seed history continuity validation (2026-12-17)

- Added a contiguous-version preflight requiring history versions to equal 1..latest; a missing predecessor fails closed with `INDUSTRY_CATALOG_SEED_HISTORY_GAP`.
- Added a disposable SQLite test for a version-2-only history ledger.
- Updated W2 and Master Packet. No pytest, migration, operational DB or data operation was performed; owner verification pending.


## DB-WL-128 — Reject unapproved Industry codes during seed (2026-12-17)

- Added a fail-closed preflight for existing Industry codes outside the approved seven-code V1 catalog. The seed raises `INDUSTRY_CATALOG_SEED_UNAPPROVED_CODE` and does not delete/rename/merge rows or partially write Metrics/history.
- Added disposable SQLite regression coverage and documented that any existing unapproved code requires owner disposition.
- No pytest, migration, operational DB or data operation was performed; owner verification pending.


## DB-WL-129 — Task 003 Company/Industry caller inventory (2026-12-17)
- Created `database/reports/DB_AUD_003_COMPANY_INDUSTRY_CALLER_INVENTORY_2026-12-17.md` with static Company/Industry write/read paths, UI consumers, template lifecycle, forecast/KPI branches, model FKs and legacy field usage.
- Confirmed current code writes optional national_id during Company registration, reads Company.is_active in fiscal-calendar UI, persists user-entered codal_symbol as canonical external identity, and uses Industry code in BANK template and Stage 5 selection.
- No REST/API router or Industry administration UI was found in the inspected src tree. The report separates static repository evidence from dynamic/external caller and live catalog/data evidence.
- No source code, schema, migration, operational DB or data changed. No pytest was run. Task 003 remains PARTIAL; W2 remains OPEN.


## DB-WL-130 — Seed-history schema parity assertions (2026-12-17)

- Extended the clean/historical-v9 lineage regression to assert exact seed-history columns, primary key, version/hash CHECK constraints and all three SQLite trigger names on both paths.
- The module is included in W2 Part 1; no new module or separate test command is added. No pytest or migration was executed by the assistant; owner verification pending.


## DB-WL-131 — Seed migration prerequisite and init_db bootstrap guard (2026-12-17)

- Updated `src/scripts/init_db.py` to exclude `industry_catalog_seed_history` from generic metadata bootstrap so the migration remains the sole creator/guard installer.
- Updated `seed_initial_data()` to require the table and all three migration-owned SQLite triggers before any catalog or Metric write; metadata-only table creation without triggers fails with `INDUSTRY_SEED_HISTORY_MIGRATION_REQUIRED`.
- Added disposable SQLite tests for bootstrap exclusion and seed refusal without migration guards.
- No pytest or migration was executed; owner verification pending. No operational DB or data was accessed or changed.


### DB-WL-131 addendum — Trigger body validation

- Seed prerequisite validation now checks the three installed trigger SQL bodies and required abort codes, not only their names.
- Added a disposable SQLite tampered-trigger test proving seed writes are refused without partial rows.


## DB-WL-132 — Task 001 Company/Industry ORM–DDL–lineage crosswalk (2026-12-17)

- Added a source-level crosswalk for Company, Industry and IndustryCatalogSeedHistory to `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`.
- Reconciled baseline model declarations, Company symbol unique indexes in clean v9 / historical-v9 v10, and persistent seed-history table/guards in clean v21 / historical-v9 v22.
- Explicitly distinguished database-enforced constraints from the seven-code application seed policy; recorded the historical-v9 pre-existing-baseline limitation and owner installed-schema evidence boundary.
- Updated W2, Master Packet and Task Checklist references. This is the first entity segment only; remaining ORM entities, compiled metadata comparison and owner verification remain open. Task 001 and W2 remain PARTIAL/OPEN.
- No source code or migration was changed. No pytest, migration, PRAGMA, operational database or data operation was performed.


## DB-WL-133 — Task 001 FinancialPeriod / Report / ReportVersion crosswalk (2026-12-17)

- Added the second entity segment to `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence` covering FinancialPeriod constraints, Report identity/FKs, ReportVersion version identity/supersedes FK, and the current-version partial unique index.
- Mapped clean Migration 1 metadata bootstrap and Migration 4 duplicate-current preflight/index creation; documented historical-v9 pre-existing-baseline dependency and owner-only installed-index evidence.
- Explicitly distinguished client-side ORM defaults from server defaults and at-most-one current-version enforcement from an at-least-one requirement.
- Updated W2, Master Packet and Task Checklist. Task 001 remains PARTIAL; remaining entity crosswalk and physical-schema evidence remain open.
- No code, tests, migrations, PRAGMA, operational database or data operation was performed.


## DB-WL-134 — Task 001 Financial / Mapping / Normalized provenance crosswalk (2026-12-17)

Static source audit of `src/models/normalized.py`, `src/models/normalized_provenance.py` and `src/migrations/runner.py`. Added third entity segment to WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence and synchronized W2 report, Master Packet §9.270 and Task Checklist. Traced clean Migration 1 baseline fact tables, Migration 2 mapping/derived creation plus six ALTER additions, Migration 3 normalized multi-source provenance bridge, and F-01 repair at clean v20 / historical-v9 v21. Recorded historical-v9 baseline dependency, SQLite nullable composite-UNIQUE duplicate-edge candidate, NUMERIC fractional capability versus BANK integer policy, and normalization_rule_id lacking an FK target. No code/test/migration/PRAGMA/DB action performed. Task 001 and W2 remain PARTIAL / OPEN.


## DB-WL-135 — Task 001 Canonical and Template Catalog crosswalk (2026-12-17)

Static source audit of `src/models/canonical.py`, `src/models/template_catalog.py` and `src/migrations/runner.py`. Added fourth crosswalk segment to WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence and synchronized W2 report, Master Packet §9.271 and Task Checklist. Mapped canonical schema clean v9 / historical-v9 v10; catalog clean v13 / historical-v9 v14; guard and shared BANK scope migrations through clean v19 / historical-v9 v20. Recorded polymorphic identity binding, trigger-enforced report types, Jalali date guards, template composite-FK/trigger integrity, root rebuild preservation and nullable-CHECK hardening. No code, tests, migration or database operation performed. Task 001 and W2 remain PARTIAL / OPEN.


## DB-WL-136 — Task 001 Market / FX / Share / Forecast crosswalk (2026-12-17)

Completed the fifth entity-level source crosswalk in `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence`. Reconciled MarketDaily and FXRate Jalali ALTER additions, partial natural-key indexes, FX enum rebuild and calendar triggers; canonical share-observation/lifecycle DDL and append-only/supersession guards; legacy ShareCountHistory/CorporateAction declarations; and isolated legacy Forecast output persistence/removal across clean and historical-v9 lineages. Recorded the key unresolved item: no registered migration copies legacy share-history/corporate-action rows into the canonical share model, and Task 010's writer policy/caller/transaction decision remains owner-controlled. No code, tests, migration or database operation performed. Task 001 and W2 remain PARTIAL / OPEN.


## DB-WL-137 — Task 001 consolidated current gap register (2026-12-17)

Added the consolidated G-01–G-10 current gap/disposition register to the ORM–Migration Parity Matrix and synchronized Task Checklist, Master Packet §9.273 and W2 report. Superseded stale interim discrepancy states where W1 owner-verified F-01/F-02/F-03 resolved the Migration-2 FK, nullable-integrity and server-default findings. Distinguished the remaining Market/FX DDL-shape difference with compensating triggers from actual open acceptance gates. Recorded the unresolved legacy ShareCountHistory/CorporateAction-to-canonical disposition, Feed profile evidence, compiled metadata comparison, remaining caller inventory and live-process/deployment identity evidence. Task 001 remains PARTIAL; W2 remains OPEN. No tests, migrations or database operations performed.


## DB-WL-138 — Task 001 compiled metadata structural parity test (2026-12-17)

Added `src/tests/test_task001_compiled_metadata_parity.py`. The test constructs metadata-only, clean v21 and historical-v9 v22 SQLite fixtures exclusively under pytest tmp_path and asserts exact table/column inventory, PK and FK parity between compiled Base.metadata and each migrated schema. The historical fixture reproduces the supported v1–v8 baseline plus documented v9 marker/source-metadata columns before applying continuation migrations. Added the module to the W2 consolidated owner-run suite and marked G-07 PARTIAL rather than complete: CHECK/UNIQUE/index/server-default/trigger parity and a serialized complete DDL snapshot remain. No pytest, migration or operational DB was run by the assistant. Task 001 remains PARTIAL; W2 remains OPEN.


## DB-WL-139 — Market / FX / Share / Forecast static caller inventory (2026-12-17)

Created `database/reports/DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md`. Mapped MarketDaily CSV parser/writer/facade/readers; FX XLSX parser/facade and FXRate writer; legacy Stage 5 share reads; canonical manual share writer/UI and canonical PIT reader/opt-in Stage 5 consumer; forecast in-memory runtime and isolated legacy output ORM/retirement. Confirmed default Stage 5 still reads legacy ShareCountHistory/CorporateAction while the manual UI writes only canonical observations/lifecycle; no migration bridges the two stores. Updated G-05/G-08 dispositions and linked the report from the parity matrix. G-08 is PARTIAL pending external/dynamic/deployment caller confirmation; G-05 remains OPEN for owner policy. No tests, migrations or database operations performed.


## DB-WL-140 — Task 001 cross-lineage constraint inventory regression (2026-12-17)

Extended `src/tests/test_task001_compiled_metadata_parity.py` with a disposable SQLite final-schema inventory comparison between clean v21 and historical-v9 v22. It inspects column type/nullability/default, CHECK constraints, UNIQUE constraints, explicit/partial indexes, PK/FK signatures, and trigger/view SQL definitions after whitespace normalization. This provides a cross-lineage convergence regression, not full ORM-to-DDL equivalence; migration-owned enforcement may intentionally exceed ORM declarations. Owner execution pending. No tests, migrations or operational DB actions performed. G-07 and Task001 remain PARTIAL; W2 remains OPEN.

## DB-WL-141 — Owner-run W2 test failure remediation (2026-12-18)

Reviewed the owner's temporary test transcript and corrected three test defects: (1) aligned the Migration-2 retrofit test with the baseline-created industry seed-history table and Migration-21 trigger-installation boundary; (2) changed the Migration-9 duplicate legacy fixture from globally unique ticker to duplicate CODAL symbol across distinct tickers; and (3) made Task001 clean-vs-historical parity explicitly account for the two documented historical-v9-only raw-fact source metadata columns, while preserving all remaining schema comparisons. Updated the three affected test modules in master. Owner rerun pending; no tests or operational DB actions were performed by the implementer. W2 remains OPEN; Task001 remains PARTIAL.

## DB-WL-142 — Follow-up owner-run W2 test corrections (2026-12-18)

Corrected the literal escaped-newline syntax error in the Task001 parity test. Corrected the Migration-9 duplicate-symbol regression fixture by dropping the baseline unique ticker/CODAL indexes only inside its disposable SQLite test database before inserting duplicate legacy rows; this simulates the intended pre-retrofit schema and tests the migration's duplicate preflight. Owner's latest run independently confirmed Migration-2 retrofit module: 7 passed. The two corrected modules require owner rerun. No pytest or operational DB action performed by implementer.


## DB-WL-143 — W2/W3 manual share audit and parity verification reconciliation (2026-12-18)

Reconciled the owner-reported corrected W2 modules: Migration-2 retrofit 7 passed in 22.40s, canonical writer 37 passed in 189.77s, and Task001 compiled metadata parity 4 passed in 29.79s. Reconciled the later focused manual share audit command across canonical share history, share-history UI and Task001 parity: 32 passed in 4.17s. These are separate owner command results with overlapping modules and are not summed. Updated W2/W3 reports, Task Checklist and Task001 parity matrix to current clean v22 / historical-v9 v23 lineage and the current Stage 5 canonical-first reader behavior. G-07 remains PARTIAL because cross-lineage physical constraint convergence and structural metadata parity do not yet constitute a normalized full ORM-declaration-to-physical-DDL disposition. Owner-only feed/revision, external caller, installed/live connection and fiscal/report evidence remain open. No tested local revision/SHA was supplied. No assistant-run tests, operational DB access, migration execution or data mutation occurred. W2/W3 remain OPEN; affected Tasks remain PARTIAL.


## DB-WL-144 — Owner full-project regression verification (2026-12-18)

Owner supplied the repository-wide command `python -m pytest -q` with **2768 passed in 102.05s (0:01:42)**. Recorded the exact command/result in WAVE_W2_REPORT.md as broad regression evidence, superseding the note that the updated W2 module suite awaited owner execution. No tested local Git SHA was supplied, so the result is not attributed to a specific commit. The run does not close W2 or Tasks 001/003/027: sanitized Company/Industry catalog and legacy-field disposition, representative Excel/CSV source and revision evidence, and remaining ORM/DDL/caller/installed-schema/live-process evidence remain owner gates. No migration, operational DB access, or data mutation was performed or authorized.


## DB-WL-145 — Task 003 privacy-safe owner evidence collector (2026-12-18)

Added `src/scripts/inspect_company_industry_state.py` and `src/tests/test_inspect_company_industry_state.py`. The script reads the approved Industry V1 definition directly from the seed source, resolves the existing configured SQLite path, opens it with `mode=ro`, and enables `PRAGMA query_only=ON`. Its output is restricted to aggregate evidence: observed Industry code/name counts and drift, blank/null ticker rows, duplicate ticker/CODAL-symbol groups, non-NULL counts for legacy Company fields, Industry parent-link population, and expected Company index definitions. It does not emit company names, ticker values, national IDs or row-level data, and it creates no output file or database changes. Added the run instructions to the W2/W5 owner input package, W2 report and Task Checklist.

Owner execution is pending; the helper has not been run against the configured database and its tests have not been executed by the implementer. The owner must also state whether the seed script is used only for development/bootstrap or in deployed environments. Existing W4 installed-schema inventory is not being requested again. Task 003 remains PARTIAL; W2 remains OPEN. No operational database was accessed, no migration was run, and no data was changed.


## DB-WL-146 — Task 003 owner collector result and seed invocation-path review (2026-12-18)

- Owner supplied `temp.md` with execution output: `test_inspect_company_industry_state.py` **4 passed in 0.88s**; the privacy-safe collector then ran against configured `tehran_stock.db` with `query_only=true`.
- Snapshot result: seven approved Industry code/name pairs, one row each; no unexpected codes; one Company; zero blank/NULL ticker rows; zero duplicate ticker/CODAL-symbol groups; legacy non-NULL counts national_id=0, status=1, is_active=1, created_at=1; zero Industry parent links; both expected unique indexes present. No row-level identifiers or company data were emitted.
- Static caller review: `seed_data.py` calls its seed function only when directly executed. `src/scripts/init_db.py` does not call it, and the inspected desktop UI entry point does not invoke it. The repository's located Industry writer is this script. Conclusion is limited to checked in-repository paths; external deployment wrappers, scheduled jobs and operator procedures remain unverified.
- Updated W2 report and Task Checklist. Collector evidence is now recorded; external/deployment caller confirmation and remaining Task 003 acceptance criteria remain open. Task 003 remains PARTIAL; W2 remains OPEN.
- No operational DB access by the assistant, no migration, no database write and no data mutation. The database inspection was owner-run in read-only mode. The four tests were owner-run, not assistant-run.


## DB-WL-147 — Task 003 startup and CI seed-call cross-check (2026-12-18)

- Traced `run_app.py`, `src/ui/application.py`, `src/scripts/init_db.py`, `src/scripts/seed_data.py` and `.github/workflows/tests.yml`.
- No call to `seed_initial_data()` was located in desktop startup, metadata DB bootstrap or CI test execution. The seed remains directly executable via its `__main__` guard; the checked repository has no automatic startup/test invocation.
- External deployment wrappers, scheduled jobs and operator procedures are not represented in the checked repository; no claim is made about those systems.
- Updated the Task 003 caller inventory and W2 report. Task 003 remains PARTIAL; W2 remains OPEN. Static source review only; no tests, migrations, database access or data mutation.
 

## DB-WL-148 — Task 001 current migration endpoint refresh (2026-12-18)

Re-read the current migration registry after the Feed Profile, Market CSV, Market correction and application-authentication increments. The registered terminal endpoints are now clean v26 and historical-v9 v27 (continuation v10–v27). Confirmed that `test_task001_compiled_metadata_parity.py` has advanced its disposable fixture comparison to clean-v26 / historical-v9-v27. The previously recorded owner-run 5-pass normalized ORM↔physical comparator result, with empty audit deltas, was for clean-v22 / historical-v9-v23 only and is not runtime verification of the new endpoints. Updated the Task001 parity matrix and checklist to require a focused owner rerun on v26/v27 and review of both audit summaries. No tests, migrations, PRAGMAs or operational database actions were performed. Task001 remains PARTIAL; W2 remains OPEN.


## DB-WL-149 — Task 001 current v26/v27 ORM-to-physical comparator verification (2026-12-18)

Reviewed owner-provided `temp.md`. The focused command `python -m pytest -s src/tests/test_task001_compiled_metadata_parity.py -q` completed with **5 passed in 2.72s**. Both current disposable lineage audits (clean v26 and historical-v9 v27) report empty normalized ORM-to-physical `differences` arrays. Each lineage emitted 121 triggers and zero views; the normalized trigger/view inventories are exactly equal across the two lineages, including names, target tables and SQL definitions. Updated the Task001 parity matrix and checklist, closing the focused current-endpoint comparator execution gate. G-07 and Task001 remain PARTIAL for remaining migration-policy and owner-acceptance evidence. Tested local Git SHA was not supplied; no revision attribution is inferred. Owner-run disposable-fixture evidence only; no operational database access, migration or data mutation by the assistant.


## DB-WL-150 — P-A01 / P-A06 implementation and test coverage audit (2026-12-18)

Static source review of the current migration runner and dedicated tests confirms P-A01 is addressed by the SQLite FK retrofit (clean v20 / historical-v9 v21), with tests for the three FK definitions and delete actions, orphan preflight, data/index/trigger/view/sequence preservation, clean/historical ledger placement and interruption rollback. P-A06 is addressed by nullable-integrity guards (clean v19 / historical-v9 v20), with six direct-SQL NULL cases tested for INSERT and UPDATE, specific trigger error attribution, valid controls, metadata-created/clean-v26/historical-v9-v27 fixture coverage, and preflight atomicity checks.

The latest owner-provided temp.md contains only the current ORM/DDL comparator run (5 passed in 2.72s); it does not include execution results for test_migration_2_foreign_key_retrofit.py or test_schema_integrity_parity.py. Therefore this entry records implementation and source-test coverage, not owner runtime acceptance. The two dedicated module runs with tested SHA remain pending. Task001 remains PARTIAL; W2 remains OPEN. No tests, migrations, PRAGMAs or operational DB actions were performed by the assistant.


## DB-WL-151 — Owner-run P-A01 / P-A06 regression verification (2026-12-18)

Owner supplied local checkout SHA `fdf9026fd677c93eed66ef213e7b148a013d0b05` and reported command `python -m pytest -q src/tests/test_migration_2_foreign_key_retrofit.py src/tests/test_schema_integrity_parity.py` completing with **57 passed in 9.35s**. This satisfies the focused owner-run execution gate for the dedicated Migration-2 FK retrofit and nullable-integrity guard modules. Evidence is scoped to the supplied checkout and disposable/test fixtures; it is not operational database or deployment evidence. P-A01/P-A06 focused source regression verification is PASSED. Task001 remains PARTIAL; W2 remains OPEN because other policy and owner-only acceptance items remain unresolved. Assistant did not run tests or perform database operations.


## DB-WL-152 — Feed Profile versus source-artifact provenance audit (2026-12-18)

Static inspection of FeedProfile/FeedProfileVersion models, the deterministic V1 config contract, repository resolution/approval, Market/FX profile ingestion paths and focused synthetic tests confirms the versioned profile catalog is implemented. MARKET V1 fixes its CSV header contract and binds company/ticker/source identity; FX V1 fixes USD/IRR SELL, rate type and conversion semantics. Approved profile-version IDs are linked to IngestionRun.

The same review identifies the remaining G-06 gap precisely: config_sha256 is a profile-configuration digest, not an artifact hash or publisher revision. IngestionRun, MarketDaily and FXRate do not persist acquired-artifact SHA-256/manifest reference, publisher record/revision identity, source_published_at/source_available_at, or transformation lineage. Existing profile-ingestion tests use synthetic temporary files; they verify contract behavior, not the provenance of the real Market CSV or FX workbook. DB_AUD_011 records the local artifact hashes but leaves publisher identity, revision/timestamps and acquisition transformation UNKNOWN/BLOCKED; no representative FREE_MARKET artifact is established.

Updated Task001 parity matrix and caller inventory to distinguish configuration governance from artifact provenance. Recommended any future immutable acquisition-manifest schema as a design decision only; no schema change was made. Owner evidence needed: non-secret acquisition script/configuration+invocation or manifest linking each artifact hash to source endpoint/parameters, publisher record/archive and timestamps/revision where available, plus a representative FREE_MARKET artifact or explicit out-of-scope decision. G-06 remains OPEN; Task001 PARTIAL; W2 OPEN. No tests or DB operations performed.


## DB-WL-153 — G-05 canonical/legacy share policy conflict and decision gate (2026-12-18)

Static source audit of Stage 5 service, legacy share query, canonical PIT query, ShareCountHistory/CorporateAction/CanonicalShareObservation models and focused regression tests confirms the current source behavior: default Stage 5 uses canonical observations if any are visible at recorded-at cutoff; incomplete canonical coverage fails closed; only when none are visible does it call the legacy ShareCountHistory/CorporateAction reader. The manual writer writes only canonical observations/lifecycle. No migration/backfill, dual-write or active CorporateAction writer was found.

The acceptance contract is contradictory: Master Packet §9.50 requires canonical-only Stage 5 and prohibits legacy fallback, while §9.278 and current code document the compatibility fallback. No explicit owner supersession of §9.50 was found. Legacy ShareCountHistory also stores capital/source fields and CorporateAction has action/ratio/announcement metadata absent from the canonical company-total observation model; a naive migration is not a lossless semantic mapping.

Added a formal A/B owner decision and separate legacy-retention lifecycle gate to DB_AUD_004: A = canonical-only/no fallback (matching §9.50); B = current canonical-if-visible, otherwise legacy fallback (matching §9.278/current source). Owner must separately choose retain/read-disabled, retain/read-enabled, archive under verified retention controls, or a separately approved retirement path. Also request confirmation of any independent consumers of legacy capital/source/CorporateAction fields. No code, migration, backfill, dual-write, export, archive, deletion, tests or DB operations performed. G-05 remains OPEN; Task001 PARTIAL; W2 OPEN.


## DB-WL-154 — Owner decision: mandatory company pre-registration before report intake (2026-12-18)

Owner clarified and settled the onboarding requirement: every company must pass a dedicated pre-registration/initial-setup step before any report can be uploaded or ingested. Required initial inputs are company name, trading ticker, Industry, user-entered CODAL identity, fiscal-year starting month, initial total shares outstanding and the Jalali effective date for that initial share count. National ID remains optional.

The first total-share value must be persisted as the first manual CanonicalShareObservation under the existing V1 contract. Until the complete required setup is valid, the company must be blocked from every report upload/import/ingestion and ReportVersion-creation path, with enforcement at service/writer boundaries as well as UI. Existing companies must pass the same gate before new report intake. The final setup/eligibility transition and initial share observation must be atomic. No share count is to be inferred from report data, capital or CorporateAction.

Static source comparison confirms the current CompanyRegistrationWindow does not collect the initial share count/effective date, and register_company() does not write the initial canonical share observation. This is an accepted requirement, not an implementation claim. The separate legacy ShareCountHistory/CorporateAction retention and historical-forecast disposition remains distinct and is not authorized by this decision.

Updated Master Packet §9.302 and the Company/Industry and Market/FX/Share caller inventories. No code, test, migration, operational database or data was changed; no test was run. Next assistant-executable step: enumerate all report intake/admission/writer entrypoints and design one shared server-side company-eligibility guard before changing code.

## DB-WL-155 — Pre-registration report-writer boundary audit (2026-12-18)

Inspected the two located report persistence paths. Legacy CODAL facade src/ingestion/codal/ingestion.py delegates to src/ingestion/service.py::ingest_codal_report, which persists Report, ReportVersion and RawFinancialFact after validating only the FinancialPeriod/company relationship; no initial canonical share/lifecycle readiness check exists. Canonical Excel persistence in src/ingestion/canonical_writer.py::write_canonical_plan resolves company identity, Company/Industry, approvals and fiscal calendar, but does not require a canonical initial share observation or CompanySoftwareLifecycle.

Both transactional writers therefore need the same shared server-side company-readiness guard. UI/adapter checks alone are not sufficient. The guard must run before report/version/fact writes and reject incomplete legacy and canonical company intake. The initial pre-registration completion must atomically establish Company identity/configuration, software-use lifecycle and first canonical share observation.

Updated Master Packet §9.303 and DB_AUD_004. Static source review only; no code, tests, migration, operational DB or data changed. Next step is to design the shared readiness contract and atomic onboarding transaction, then implement both writers and the registration UI with regression coverage.

## DB-WL-156 — Implement mandatory company pre-registration and report gate (2026-12-18)

Implemented the first source slice of the owner-approved requirement. The registration UI now requires initial share count, Jalali effective date, software-use start date and operator identifier. register_company() now writes the Company, canonical company binding, fiscal calendar, lifecycle start and first CanonicalShareObservation in the caller's transaction. A shared fail-closed readiness check validates company identity/configuration, Industry, active matching identity binding, fiscal calendar, lifecycle date and initial share baseline.

Both located report writers now enforce readiness server-side: legacy CODAL ingest_codal_report() before Report/ReportVersion/fact persistence, and canonical Excel resolve_plan_approvals() inside the canonical writer transaction. Updated the registration UI and canonical writer fixtures, updated Stage 1 company fixtures, and added incomplete-company rejection tests for CODAL and canonical Excel.

No migration, DB operation, data modification, or test execution by implementer. Owner-run tests and desktop workflow verification remain pending. External/deployed ingestion routes are not ruled out by repository inspection.

Owner verification command is:
```powershell
python -m pytest -q src/tests/test_company_registration_ui.py src/tests/test_stage1_rules.py src/tests/test_canonical_writer.py src/tests/test_canonical_share_history.py
```
Request the complete result and exact local HEAD SHA; then perform a desktop workflow check.

## DB-WL-157 — Correct lifecycle/share fixture ordering (2026-12-18)

Reviewed owner-run output from temp.md: 50 passed, 32 errors. The repeated failure was SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE during canonical writer fixture setup. Inspection of the actual SQLite trigger showed same-day share effective date is valid; the fixture was inserting lifecycle and initial share observation in one flush without an ORM ordering dependency. Added an explicit flush after CompanySoftwareLifecycle creation and before CanonicalShareObservation creation in both src/tests/test_canonical_writer.py and src/tests/test_stage1_rules.py.

Commits: 7dd5e2ea43667dfa60e8497054b600df676d3f30; 959c9b8507676a737cb3708a5d88966e027ccda1. No production code, migration, operational DB or data changed. Tests have not yet been rerun; owner verification remains pending.


## DB-WL-158 — Follow-up fixes after 77-pass/5-fail onboarding run (2026-12-18)

Owner-run focused suite reported 77 passed, 5 failed. Corrected the test that attempted to delete an immutable lifecycle row after a share observation: it now builds a separate company with valid identity, fiscal calendar and lifecycle but no share baseline, then checks the shared readiness guard. Added missing lifecycle flushes to two second-company fixtures. Preserved FISCAL_YEAR_START_UNKNOWN instead of masking it as generic onboarding incomplete. Removed duplicate lifecycle insertion from the forecast integration fixture and retained its PIT-dated share observation.

Commits: 0dec372946bf03016ea1f1cfbc39792f4530cb5d; ce5bfc2113929ddacff7ae5f9bce6ce436c56fcc; 2cb86128a4299cf7392c65973787cb8f765b59c1. No trigger, migration, operational DB or data changes. Tests not rerun; owner verification pending.

## DB-WL-159 — Fix remaining two onboarding regression failures (2026-12-18)

Owner-run focused suite reported 80 passed, 2 failed. Canonical writer had collapsed all readiness errors to COMPANY_PRE_REGISTRATION_INCOMPLETE; it now preserves the stable specific CompanyConfigurationError code, including FISCAL_YEAR_START_UNKNOWN, in CanonicalWriteError. Forecast integration test duplicated the common fixture's initial share observation at the same effective date; removed that insert and made the common fixture's recorded_at timestamp deterministic and before the PIT cutoff.

Commits: 1e2720b734cf85d02194ce430e50f6de445855c0; 9dbd9efc5bd2ab7340b42403ed64f867791b01bc; da17a8255cb8a610a0af8b17117692bb1fc1d15a. No migrations, triggers, operational DB or production data changed. Tests have not been rerun; owner verification pending.


## DB-WL-160 — Align forecast integration assertion with canonical initial baseline (2026-12-18)

Owner rerun of the focused onboarding suite reported 81 passed and one failure in `test_generate_forecast_runs_real_canonical_query_adapter_and_service`: the test expected weighted-average shares of 1,234 although the canonical fixture now contains only the mandatory initial baseline of 1,000. The prior 1,234 value came from an additional same-effective-date observation that was removed to avoid violating the canonical share observation uniqueness/initial-baseline contract. Updated the assertion to 1,000, matching the actual PIT query result from the remaining initial observation. No production forecast behavior, migration, trigger, operational database or data changed. Awaiting owner rerun. Commit: 5b8da557e5c3a56e3fc302959a2e4a63b59c9e44.

## DB-WL-161 — Desktop Excel report selection and read-only preflight (2026-12-19)

Added a Reports menu available to all authenticated roles and a dedicated Tkinter window to select a pre-registered BANK company, controlled report type, and local XLSX file. The window filters out companies that fail the mandatory shared pre-registration/readiness guard, resolves the approved active BANK template, invokes the existing literal-value XLSX reader, and displays deterministic structural-match status plus source fingerprint and diagnostic codes. It does not persist observations or financial facts and does not call the canonical writer.

This is the first UI milestone only. Explicit semantic selections, Jalali period assignment, report/version metadata and approval collection remain required before the existing atomic `ingest_excel_source` pipeline can safely be enabled. No migration, operational DB, or production data was touched.

Files: `src/ui/application.py`, `src/ui/report_import.py`, `src/tests/test_application_shell.py`, `src/tests/test_report_import_ui.py`.

Commits: `90f014814016f583bc91b7555723bdb40ffd4483`; `34cb94fa0da60635e44865b979ed4132487778ab`; `02a84ae02388934c8ab27e4d592b15c649030aa2`; `e5b778b5d3d5205caddc049975cf0c0854a704b1`.

No tests were run by the implementer. Owner-run focused and desktop workflow verification are pending. Task status/dashboard percentages are unchanged.

## DB-WL-162 — Template-owned source-cell preview in report selection UI (2026-12-19)

Extended the read-only Excel preflight to display observed cells only when their coordinates are owned by exactly one approved extraction range on the matched worksheet. The preview includes coordinate, owner node, source value kind and literal source representation. Out-of-scope cells are omitted; BLANK is not silently treated as zero; native floats without an exact lexical token are marked precision-unavailable. Non-matching templates return no preview.

No financial semantics are inferred and no candidate is admitted or persisted. The explicit mapping, report/version metadata and confirmation UI remain outstanding. Files: `src/ui/report_import.py`, `src/tests/test_report_import_ui.py`. Commits: `9a8e859e06d390bd638fd7369cc8e08bc845c1a8`, `765201a567d29feff081a5c3bedaa4e77c553a25`. No tests run by implementer, no migration or DB/data operation.

## DB-WL-163 — Report metadata, revision identity and Jalali-period draft UI (2026-12-19)

Added a non-persisting report-draft stage to the desktop Excel import window. It collects explicit report ID/version ID, title, version number, timezone-aware publication timestamp, source and revision identities, audited/restated flags, scenario, extraction-standard identity, temporal type and Jalali period endpoints. Scenario and extraction-standard choices are sourced from active canonical approvals; scenario choices are restricted to ACTUAL/FORECAST/PLAN, extraction-standard choices are restricted to the exact BANK + selected report-type scope, and duplicate identity/scope approvals are not offered. Pure validation constructs RevisionContext, ReportWriteMetadata and JalaliPeriod DTOs and rejects invalid identities, version number, timestamp, Jalali dates/ranges, and non-YTD BANK PERIODIC_FINANCIAL duration.

This stage deliberately does not invoke adapter admission, approval gate or writer. It is not yet a complete import workflow: explicit per-coordinate metric/unit/currency/scale/period-mapping and conditional source-label/header/dimension/fallback approvals are still outstanding, followed by full adapter+approval-gate validation and final operator confirmation. No migration, operational DB access, data mutation or tests were performed by the assistant.

Files: src/ui/report_import.py, src/tests/test_report_import_ui.py, database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md.
Commits: 3842e604ac332c6f692e895cde478d4da4695721; 5e45ab4743df2ed4a68363a4c3c3530bf14541f7; 49717387663ba008f4cabb51ae0b9a327041dd4a.
Owner test and desktop verification pending.

Follow-up hardening in the same work batch: introduced list_unambiguous_approvals() in src/ingestion/approval_catalog.py to enumerate active approvals under one exact canonical scope and explicitly report ambiguous identities. The report UI now uses this resolver for scenario and extraction-standard choices, restricts extraction standards to the currently selected BANK report type, and invalidates a prior structural match if company/report type changes. Added focused catalog tests and additional draft validation tests for unsupported scenarios and instant-period rules. Additional commits: b077c09818ec8e68bbbd13d89af5c5ca457fef9a; fe9e6a3cc6006b24e9eb46295b6a83f540bb759b; 73ab16511e1d3b3b977e64680a9bae59841ae095; 6509817dd7858a713b171b60d6b96a7008e79d1b; 7046e2a21c1de5aa73d652ae305ee3f60acae0e7. Updated Master Packet commit: e1111721e82c9785047e1d80d8438f308ebacc99. Tests remain unrun by assistant.

Final source-doc update in this batch: refreshed the report-import module docstring to describe the actual metadata/period draft boundary and its remaining semantic-mapping gap. Commit: e4bd45b5e468b1f6b818bc41b600ed663974c49d. Master Packet follow-up commit: 1be17313bb3d7e00edb4ff36af1c2e7bcaf82a59.

## DB-WL-164 — Exact-scope per-coordinate mapping and non-persisting admission (2026-12-19)

Added build_catalog_backed_specs() in src/ingestion/excel/catalog_mapping.py. It resolves the report company, controlled report type, report version, BANK metric, metric-scoped source unit/currency/scale, period mapping under exact temporal scope, and optional source label/header against active unique CanonicalApproval rows. It creates CanonicalInputSpec values with approval references from the catalog, never from free-form user-supplied refs. Wrong-scope, inactive, missing and ambiguous approvals fail closed. SHA-256 is validated using the shared contract.

The desktop report-import flow now opens a per-coordinate catalog mapping window. Metric options are restricted to unique active BANK approvals; dependent unit/currency/scale, period mapping and optional exact-template label/header options are loaded from exact scopes. Submission constructs the specs, invokes adapt_excel_source(admit=True) and the real Approval Gate, and displays a CANONICAL_PLAN_READY summary when successful. The canonical writer is deliberately not called: no financial facts or ingestion audit rows are persisted by this UI stage.

Explicit remaining gaps: blank cells need approved zero-fallback support; OTHER_ metrics need their specific approval selection; dimensions are not yet exposed; one report-level period is currently applied to every owned coordinate. These are not auto-filled and remain rejected by admission. Final operator review/confirmation and transactional writer integration remain separate steps. No schema migration, operational DB access, data mutation or tests were performed by the assistant.

Files: src/ingestion/excel/catalog_mapping.py; src/ui/report_import.py; src/tests/test_excel_catalog_mapping.py; database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md.
Commits: 5bbec8a9b4b3208ba3b2ae0c05c9a845945e8ddd; 7475e589b1bf443d375c89add055f3be0771802e; c0f5a920726954beb1be9b81b1027b02eb7144d0; 32c0db479967287b865a1d754d12f4d0b19c7acc; 63af60116f1402445b54e9a04ec6eca61d0db455; 7c018111e2806e0e1f33b6173d1b12c79b94a326; 480f6c047c50dbb0eccbdcc12d46493a2de58e46; 9334423e2ed8a454ceac37898f56984019a5523f.
Owner test and desktop verification pending.


Final cleanup: removed an unused typing import from catalog_mapping.py. Commit: 26a82f89e3e455546ab2732f18723d47996add59. Master Packet update: ff0a6fb563759d74da4cf126fa12965283f74856.


## DB-WL-163 — Excel admission review and source fingerprint guard (2026-12-19)

- **Task:** Desktop Excel report intake; report admission workflow.
- **Outcome:** The semantic admission stage now rechecks the original matched workbook SHA-256 while invoking the real adapter. A file changed after structural preflight is rejected instead of reusing stale mapping state. Successful non-persisting admission now renders a deterministic review from the exact canonical plan, including report/version IDs, fingerprint, fact count, duplicate count, source worksheet/coordinate, metric, Jalali period/basis, source value, unit/currency/scale, value origin, and dimensions.
- **Safety boundary:** This remains a review-only stage. The canonical writer is not called, and no financial facts are persisted. Explicit operator confirmation and writer integration remain separate.
- **Files:** `src/ui/report_import.py`; `src/tests/test_report_import_ui.py`.
- **Commits:** `6695be1b320782682d1b1b0460b33ef956729630`; `dfa32972ec6e9327a6dce800ab701b63a29cc9dd`; `21ef5e8a76281aa18f782d3facf954fd142a874d`.
- **Verification:** No tests run by assistant. Owner-run tests pending. No schema migration, operational DB access, production-data change, or Writer invocation.
- **Baseline promotion:** Not proposed.


## DB-WL-165 — Explicitly confirmed atomic Excel report persistence (2026-12-19)

- **Task:** Desktop Excel report intake; final writer integration.
- **Outcome:** The per-coordinate mapping window now keeps the final confirmation control disabled until the real adapter and live approval gate produce a `CANONICAL_PLAN_READY` plan. Changing a mapped selection invalidates the plan and disables confirmation. A distinct operator confirmation dialog precedes the call to `ingest_excel_source`.
- **Write boundary:** The existing writer re-reads and rematches the workbook, repeats admission and approval validation, rechecks company readiness, and owns the durable ingestion audit plus atomic REPORT_VERSION transaction. The reviewed SHA-256 is passed as a required expected-source fingerprint. UI code performs no direct SQL writes.
- **Success/failure UX:** Success shows ingestion ID, canonical version ID, inserted count and identical-duplicate count. Writer errors are surfaced as stable error codes.
- **Fail-closed limitations:** UI support for approved zero-fallback, OTHER_ metric approvals and dimensions remains outstanding; all mapped coordinates currently share the explicitly entered report period. Admission/writer rejection remains authoritative; no values are inferred.
- **Files:** `src/ui/report_import.py`; `src/tests/test_report_import_ui.py`.
- **Commits:** code `ab08f723d9c3856935c4fba355fb385ca8fb4a44`; tests `1bb44d6aa6991c9761c77c153878608b53f563b3`.
- **Verification:** Assistant did not run tests or access the operational DB. Owner should run the focused suite and verify one sanitized report end-to-end before treating the workflow as operational.
- **Schema/migration/data:** No migration, operational DB access, or data mutation. Task status and dashboard percentages are unchanged.

## DB-WL-166 — ثبت تصمیم ورود گروهی شرکت‌ها از CSV (2026-12-19)

ثبت شد تصمیم مالک محصول برای افزودن مسیر ورود گروهی شرکت‌ها از CSV در پنجره ثبت شرکت، در کنار حفظ فرم دستی. الزام اصلی این است که قرارداد CSV دقیقاً با داده‌های ورودی پیش‌ثبت‌نام فعلی و سرویس `register_company` منطبق باشد؛ CSV نباید ستون‌های پژوهشی اضافه مانند `source_url` یا `source_as_of_date` داشته باشد. منابع و تعارض‌های پژوهش در گزارش همراه جداگانه نگهداری می‌شوند. قرارداد ثبت‌شده شامل ticker، company_name، codal_symbol، national_id اختیاری، industry_code با نگاشت داخلی به industry_id، fiscal_year_start_month، initial_shares_outstanding، initial_share_effective_date، software_use_start_date و recorded_by است. تاریخ‌ها شمسی و با قالب YYYY/MM/DD هستند.

الزامات ثبت‌شده: استخراج بدون حدس، اعتبارسنجی کامل پیش از نوشتن، پیش‌نمایش و تشخیص duplicate/conflict، عدم ادغام یا overwrite خودکار، تأیید صریح اپراتور، استفاده از مسیر canonical موجود، ثبت تراکنشی all-or-nothing و حفظ فرم دستی. تاریخ شروع استفاده از نرم‌افزار تصمیم عملیاتی صریح است و نباید از اینترنت حدس زده شود. این commit صرفاً نیازمندی را مستند می‌کند؛ کد قابلیت CSV، schema، DB و داده عملیاتی تغییری نکرده‌اند.

Master Packet: §9.314. Implementation pending.

## DB-WL-167 — Initial implementation of CSV bulk company onboarding (2026-12-19)

Implemented strict company CSV parsing and batch registration. Exact ordered headers follow the existing pre-registration service contract: ticker, company_name, codal_symbol, national_id (optional), industry_code, fiscal_year_start_month, initial_share_count, initial_share_effective_jalali_date, software_use_start_jalali_date, recorded_by. CSV industry_code is resolved to the existing Industry catalog; no database ID is accepted from the external file. UTF-8 and UTF-8-BOM are supported.

The preview rejects malformed/missing fields, unknown industries, invalid fiscal month/share count/Jalali dates, duplicate identities within the file, and conflicts with existing ticker/CODAL/national ID. Any issue blocks the full batch. UI requires explicit confirmation and calls the existing register_company service for every row in one transaction; exceptions roll back the batch. Manual single-company registration remains intact.

Files: src/companies/csv_import.py, src/ui/company_registration.py, src/tests/test_company_csv_import.py. Commits: 1828e6c9fc7f15a9e1fb9dd0fc44d699e805e347; a18fe71832d20e4a67213a450794b23a6edf9330; a3858de8627d311d0a785c2c070ffac4922005f9; 1ff5f7cbe415d500dcf49aeb6686a615399f02a8; d9998e189f8f816c624deca80bbbcd4b10b660d5; b4311096d0fef49e9a48afb5d468cc43c4b1187b. No migration or operational DB changes. Owner-run test and desktop verification pending.



## DB-WL-168 — Fail-closed validation hardening for company CSV onboarding (2026-12-19)

- **Task:** Prevent incomplete or placeholder research output from being mistaken for valid company pre-registration data.
- **Outcome:** Required fields and any supplied optional national ID now reject common English/Persian placeholders such as UNVERIFIED, N/A and «نامشخص»; formula-like values are rejected; malformed CSV quoting, extra/missing columns and header-only files fail closed. Persian/Arabic-Indic digits and correctly grouped integer share counts are accepted; decimals, scientific notation and malformed grouping are rejected. Existing-company ticker/CODAL/national-ID conflicts are checked case-insensitively.
- **UX:** The registration UI shows stable issue codes plus actionable Persian explanations. Any issue blocks the entire batch.
- **Invariant:** The existing service rule that the initial share observation date cannot precede software-use start remains in force. Research provenance remains in the separate research report, never in the registration CSV.
- **Files:** `src/companies/csv_import.py`, `src/ui/company_registration.py`, `src/tests/test_company_csv_import.py`.
- **Commits:** `387c276f6820feb0cfc3cc943a7cd13e9e245518`, `ca0d7359f6a7247711638c4848f79faa29ece9d6`, `5e503425a7b1f28d8ded0e09b871f6a8674f9f8f`, `a9a23103f0b44de56bd98e8a4ad3ddd608b1e113`, `ce303d431b4606665864c52249208c94baeb6caf`, `fdf7e09a975f01923194706592c7cc657c418a79`.
- **Verification:** Owner reported 8 passing tests before this hardening. New tests are pending owner execution; assistant did not run tests or access the operational database. No schema migration or DB data change.


## DB-WL-169 — Durable V2 research-agent prompt and import-readiness gate (2026-12-19)

Reviewed the current root-level `companies_research_report.csv`. It covers only سامان، وبملت and وپارس and confirms that required official evidence remains missing: CODAL issuer identity, national ID, fiscal-year start month, explicit initial share count and its legal effective date. It also records an unresolved national-ID conflict for وپارس. Software-use start date and recorded_by are owner/operator inputs, not researchable facts. Therefore the existing report is not an import file and no company is currently established as ready for registration.

Created `database/prompts/COMPANY_BULK_RESEARCH_AGENT_PROMPT_V2.md`. The prompt directs the local agent to produce exactly three separate files: `companies.csv` using the exact ten-column application header and only complete verified rows; `companies_research_report.csv` with field-level direct official evidence and unresolved conflicts; and `companies_owner_inputs.csv` with blank owner-only values pending explicit input. It explicitly forbids guessing, using secondary sources as proof of legal identity/share data, calculating shares from capital, adding provenance columns to the import CSV, modifying code/database, or registering companies. Header-only `companies.csv` is required if no company is fully ready.

The owner reported **13 passed in 1.98s** for the focused CSV-import and company-registration UI tests after the latest validation hardening. This confirms that test subset only; it does not validate research facts or the desktop workflow. No code, schema, migration, operational DB or production data changed. Await agent deliverables before reviewing or importing.


## DB-WL-170 — Owner correction: ticker equals CODAL symbol (2026-12-19)

Owner clarified that for the three banks in the current research scope (سامان، وبملت، وپارس), `ticker` and `codal_symbol` are identical. Corrected `database/prompts/COMPANY_BULK_RESEARCH_AGENT_PROMPT_V2.md`: the research agent should verify the market ticker once and copy it exactly into both columns, without a separate CODAL lookup or false conflict. This rule is explicitly scoped to these three companies and must not be generalized to unrelated issuers. Research report notes should identify this as the owner's explicit project rule.

The CSV's ten-column structure and importer code remain unchanged. The correction does not resolve or waive the need to verify other required fields such as company name, fiscal start month, initial share count/effective date, and optional national ID. No code, schema, migration or operational DB changed.


## DB-WL-171 — Decouple Analyzer onboarding date from historical share-effective dates (2026-12-19)

- **Owner decision:** For the current three-bank task, `software_use_start_jalali_date` is the actual system date on which the agent performs the initial Analyzer registration preparation, converted to Jalali. `recorded_by=AI`; `fiscal_year_start_month=1` (Farvardin); `national_id` is optional and its absence does not block import.
- **Code correction:** Removed the invalid assumption that an initial/legal share-effective date must be on or after the date Analyzer starts maintaining the company. Updated company registration service, canonical manual share writer, CSV preview, and readiness validation. Historical share observations remain stored with their original effective dates. The lifecycle start date remains required and persisted as the Analyzer onboarding/audit boundary.
- **UI and prompt:** Clarified the manual registration label/help text. Updated V2 research-agent prompt to populate the current Jalali execution date and literal `AI`, use month 1 for the three scoped banks, and leave an unavailable optional national ID blank without blocking.
- **Tests:** Added CSV batch coverage for a historical share-effective date before the Analyzer onboarding date; changed the canonical share-history test to assert the same independent-date behavior. Tests were not run by the implementer; owner-run verification is pending.
- **Files:** `src/companies/service.py`, `src/ingestion/share_history.py`, `src/companies/csv_import.py`, `src/ui/company_registration.py`, `src/tests/test_company_csv_import.py`, `src/tests/test_canonical_share_history.py`, `database/prompts/COMPANY_BULK_RESEARCH_AGENT_PROMPT_V2.md`, `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.
- **Commits:** `cba592c9045348e30525c4dad3b882f457005271`; `893e9786c5297d46af17bdd3468119265bf6cd6d`; `4be18f98e42606fc645348ff7832e27d338188bb`; `b99cdee90e0936ae8a32e0677f3adb25953b32f8`; `ba84f6d9dd62a5960fb17e6859d1f8743af0468d`; `2b091d3ed6121b081ed30f9fc6ac268b5b3b8187`; `fb20e11bcd6df93fd1e1b41791cf67b726db2ca2`; Master Packet: `0be4d99598d17a1469320df9ce01511ef50b1985`.
- **Database boundary:** No schema migration, operational DB access, or operational data changes.

### DB-WL-171 follow-up

Resolved the stale contradictory sentence in the prompt's `companies_owner_inputs.csv` subsection. The owner-input file now uses the same automatically generated Jalali execution date and `AI` value as `companies.csv`, with `owner_action_required=NO`. Removed unused validation-result locals while preserving lifecycle-date validation. Commits: `9665ffb35b184e9467c1208d40dec401a8459865`; `5687d5fc1ec4c2bab510e480c55903702e253c9d`; `5c81f5191b19a29fee681a2f9b1e94119e70dd0b`.


## DB-WL-172 — رفع تعارض Trigger تاریخ مؤثر سهام با تاریخ شروع Analyzer (2026-12-19)

- **گزارش مبنا:** اجرای تست‌های مالک در `temp.md` نشان داد ۳۸ تست موفق و ۲ تست ناموفق بوده‌اند. هر دو شکست با خطای SQLite یعنی `SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE` از Trigger قدیمی ثبت مشاهده سهام ایجاد شده بودند.
- **علت ریشه‌ای:** اصلاح قبلی فقط اعتبارسنجی Python و CSV را تغییر داده بود؛ Trigger دیتابیس هنوز تاریخ مؤثر سهام را به تاریخ شروع استفاده از Analyzer محدود می‌کرد.
- **اصلاح:** تابع migration جدید Trigger را به‌صورت forward-only جایگزین می‌کند. اکنون وجود ردیف lifecycle الزامی است، اما تاریخ مؤثر سهام می‌تواند پیش از تاریخ شروع Analyzer باشد. اعتبارسنجی مستقل تاریخ شمسی، append-only، audit fields و قواعد supersession حفظ شده‌اند.
- **نسخه migration:** نسخه 27 در lineage نصب تمیز و نسخه 28 در lineage بازیابی legacy-v9.
- **تست‌ها:** دو تست جدید برای پذیرش تاریخ تاریخی و رد observation بدون lifecycle اضافه شد. انتظار نسخه migration در تست‌های مرتبط نیز به‌روزرسانی شد.
- **فایل‌ها:** `src/migrations/runner.py`، `src/tests/test_migration_12_constraints.py`، `src/tests/test_schema_integrity_parity.py`، `src/tests/test_stage1_database_integrity.py`، `src/tests/test_migration_2_foreign_key_retrofit.py`.
- **کامیت‌ها:** `8e125d0a0037bca4038bc425743911b4fa1b8d77`، `6208d324c9be8fbf23c9a3539018ebc777ae119d`، `8c513bc1eff8e147bc7ffcfc3e67eaedffb6fcff`، `23212b1399df4f2c35015791ceed6afe5b0b55d1`، `a8cce0ebdb151ff970f008191e47a51c58b8dfbb`، `d0695c956bf1d0c76c7dd9527b8ee887f7e87413`، `487ff26883edf2ad5f1b5c45b251834d86f13c42`، `201509c192947acdf59e5708aa9049d4e550f6c5`.
- **وضعیت راستی‌آزمایی:** تست‌ها توسط پیاده‌ساز اجرا نشده‌اند؛ اجرای مالک پس از pull لازم است. به دیتابیس عملیاتی دسترسی داده نشد و هیچ داده عملیاتی تغییر نکرد.

### DB-WL-172 follow-up

Migration-test idempotency coverage now explicitly permits the one intentional replacement of `trg_share_observation_insert_guard` while requiring all unrelated pre-existing schema objects to remain unchanged. Corrected both lineage suites so clean installs terminate at version 27 and legacy-v9 recovery terminates at version 28. Commits: `31e2d7170b81c35b790c816e80a3df122d2b5346`, `6959e6bd3aa0b5a6417d8595066763e77b529911`, `14d552a992d586a19489667a9ee32ee5325a0dbc`, `e161829d054d45c599288cd45af88aabd69a8904`, `47c318c5cb89a9d9ecd1f595bd0af8e551067828`. Tests remain unexecuted by the implementer.


### DB-WL-172 follow-up 2 — همگام‌سازی انتظار نسخه migration در تست‌ها

- **گزارش مبنا:** اجرای مالک در `temp.md` پس از اصلاح Trigger: `16 failed, 119 passed, 12 errors`.
- **علت ریشه‌ای:** تعدادی از fixtureهای تست هنوز نسخه 26 را برای نصب تمیز انتظار داشتند، در حالی که lineage تمیز اکنون به‌درستی در نسخه 27 پایان می‌یابد. دو helper مربوط به بازیابی historical-v9 نیز نسخه 27 را انتظار داشتند، در حالی که نسخه صحیح این lineage برابر 28 است. همین assertionهای قدیمی باعث شکست و خطای setup شده بودند.
- **اصلاح:** انتظار نسخه clean به 27 در تست‌های CSV، canonical share history و UI ثبت شرکت تغییر کرد. انتظار هر دو helper تاریخی در `test_schema_integrity_parity.py` به 28 تغییر یافت؛ انتظارهای clean در همان فایل 27 باقی ماندند.
- **فایل‌ها:** `src/tests/test_company_csv_import.py`، `src/tests/test_canonical_share_history.py`، `src/tests/test_company_registration_ui.py`، `src/tests/test_schema_integrity_parity.py`.
- **کامیت‌ها:** `a42107bb040e66ef09c5687e0b9d540099979610`، `d68d3d04da15c487ac13ddd2147e310e8dc6295a`، `62e06dceaee61b2adec7527edd531743db27a448`، `c8f4843ea04737f517f4e4780697e01aa0c6f60e`.
- **وضعیت راستی‌آزمایی:** این اصلاحات هنوز در اجرای مجدد تست‌ها تأیید نشده‌اند. اجرای مجدد همان مجموعه تست لازم است. به دیتابیس عملیاتی دسترسی داده نشد و هیچ داده عملیاتی تغییر نکرد.


## DB-WL-173 — آماده‌سازی بسته ثبت اولیه سه بانک و بستن ورودی‌های مالک (2026-12-19)

- **پیش‌شرط:** مالک نتیجه اجرای تست‌ها را `147 passed in 19.44s` اعلام کرد. این نتیجه از گزارش مالک ثبت می‌شود و اجرای تست توسط پیاده‌ساز ادعا نمی‌شود.
- **دامنه:** سامان، وبملت و وپارس؛ بدون افزودن شرکت جدید.
- **اصلاح فایل ورود:** به‌دلیل ناسازگاری داده‌های موجود در `companies.csv` با گزارش شواهد، ردیف‌های اثبات‌نشده از فایل ورود خارج شدند. فایل اکنون فقط header دقیق 10 ستونی دارد؛ تعداد ردیف‌های آماده ورود صفر است.
- **ورودی مالک:** سه ردیف `companies_owner_inputs.csv` تکمیل شد. تاریخ روز اجرای عملیات 2026-12-19 برابر `1405/09/28` ثبت شد؛ `recorded_by=AI` و `owner_action_required=NO`.
- **گزارش پژوهش:** `companies_research_report.csv` به schema دوازده‌ستونی provenance ارتقا یافت و 30 ردیف (10 فیلد برای هر شرکت) دارد. تعداد سهام از سرمایه ثبتی/ارزش اسمی استنتاج نشد؛ شناسه‌های ملی فاقد سند اولیه یا متعارض خالی ماندند؛ سرنخ‌های ثانویه به‌عنوان شواهد رسمی علامت‌گذاری نشدند.
- **وضعیت شرکت‌ها:** آماده ورود: 0؛ متوقف: 3. دلایل اصلی: تأیید اولیه هویت نماد/نام ناشر، احراز شناسه ملی در موارد نیاز، و مهم‌تر از همه سند اولیه‌ای که تعداد صریح سهام و تاریخ مؤثر قانونی آن را اثبات کند. مقدار ماه شروع سال مالی 1 و قواعد codal_symbol/ticker بر اساس دستور مالک در دامنه این سه بانک تعیین شده‌اند، اما به‌تنهایی جایگزین شواهد هویت رسمی نیستند.
- **کنترل ساختاری CSV:** `companies.csv`: 10 ستون، 0 ردیف داده؛ `companies_owner_inputs.csv`: 6 ستون، 3 ردیف؛ `companies_research_report.csv`: 12 ستون، 30 ردیف. تعداد ستون تمام ردیف‌ها با header منطبق است. این کنترل parser، اجرای تست برنامه نیست.
- **فایل‌ها:** `companies.csv`، `companies_owner_inputs.csv`، `companies_research_report.csv`.
- **مرز داده:** هیچ کد برنامه، migration، دیتابیس عملیاتی یا داده عملیاتی تغییر نکرده و هیچ شرکتی در برنامه ثبت نشده است.
- **کامیت‌ها:** `ab4c9fe6e6406f0ae928e3d0cb66980b81dce473`، `f76c192131cc5509ccaff02a365089a6c24f45bd`، `958aaf6c174b02440cec033c7c099aeb9b3ac8c1`.


## DB-WL-174 — افزودن سرنخ‌های ثانویه تعداد سهام و کنترل افزایش سرمایه بعدی وپارس (2026-12-19)

- **پژوهش تکمیلی:** تعداد سهام گزارش‌شده در منابع ثانویه: سامان `158000000000`، وبملت `3382000000000`، وپارس `500000000000`. تاریخ‌های ثبت متناظر گزارش‌شده: `1404/08/20`، `1405/01/22`، `1405/06/16`.
- **کیفیت شواهد:** Tindex برای سامان و وبملت اعداد را با انتساب به TSETMC نمایش می‌دهد؛ Shakhesban برای وپارس آخرین سرمایه ثبت‌شده را فهرست می‌کند. بازنشرهای ثانویه اطلاعیه‌های کدال نیز برای سامان/وبملت پیدا شدند، اما فایل مستقیم کدال در این بررسی قابل بازشدن نبود. وضعیت گزارش برای این فیلدها `SECONDARY_ONLY` باقی ماند؛ اعداد در CSV ورود درج نشدند.
- **نکته وپارس:** Shakhesban افزایش سرمایه 23 درصدی دیگری را در 1405/08/30 با سرمایه جدید 612.871 هزار میلیارد ریال و بدون تاریخ ثبت نشان می‌دهد؛ وضعیت ثبت آن باید از سند اولیه کدال/ناشر احراز شود. عدد 500 میلیارد سهم برای ورود نهایی کافی نیست.
- **فایل تغییرکرده:** `companies_research_report.csv`؛ `companies.csv` دست‌نخورده و با صفر ردیف داده باقی ماند.
- **نتیجه:** تعداد شرکت‌های آماده ورود همچنان صفر؛ هیچ داده ثانویه‌ای به‌عنوان داده رسمی تأییدشده پذیرفته نشد. هیچ کد، migration، دیتابیس عملیاتی یا داده عملیاتی تغییر نکرد.
- **کامیت:** `749f03cfb0f375f021bb192e8782ea079da0bb14`.


## DB-WL-175 — اصلاح تعداد سهام جاری و تفکیک تاریخ تغییر سهام از تاریخ ثبت حقوقی (2026-12-19)

- **یافته جدید از Bourseeye (منبع ثانویه با برچسب TSETMC·کدال):** سامان `158000000000` سهم؛ تاریخ تغییر تعداد `1404/08/05`، در مقابل تاریخ ثبت افزایش سرمایه بازنشرشده `1404/08/20`. وبملت `3382000000000` سهم؛ تاریخ تغییر تعداد `1405/01/16`، در مقابل تاریخ ثبت ثانویه `1405/01/22`. وپارس `612870765000` سهم؛ تاریخ تغییر تعداد `1405/09/02`، پس از مرحله 500 میلیارد سهمی با تاریخ تغییر `1405/05/05` و تاریخ ثبت `1405/06/16`.
- **اصلاح مهم:** برای جلوگیری از اشتباه گرفتن تاریخ تغییر تعداد سهام با تاریخ مؤثر قانونی، مقدار `initial_share_effective_jalali_date` در گزارش برای هر سه بانک خالی شد؛ تاریخ‌های تغییر تعداد صرفاً در evidence_excerpt/notes به‌عنوان تاریخ پیشنهادی ثانویه درج شده‌اند.
- **تغییر فایل:** `companies_research_report.csv`؛ تعداد سهام وپارس به‌روز شد؛ هر سه مقدار همچنان `SECONDARY_ONLY` هستند. `companies.csv` همچنان صفر ردیف داده دارد.
- **نتیجه:** ورود همچنان مسدود است تا سند اولیه رسمی تعداد صریح سهام و تاریخ مؤثر قانونی هر شرکت را اثبات کند. برای وپارس عدد 500 میلیارد سهم دیگر آخرین تعداد گزارش‌شده نیست؛ مقدار ثانویه جدید 612,870,765,000 است.
- **هیچ کد، migration، دیتابیس عملیاتی یا داده عملیاتی تغییر نکرد.**
- **کامیت:** `16d0b093920a6e111dd4710d94a78d34c9d8eeb1`.


## DB-WL-176 — تثبیت منبع مجاز CODAL برای دو فیلد باقی‌مانده (2026-12-20)

- **تصمیم صریح مالک:** `fiscal_year_start_month` و `initial_share_effective_jalali_date` فقط از CODAL رسمی استخراج شوند؛ سایر فیلدهای بیرونی فقط از TSETMC رسمی. هیچ منبع ثالث یا جایگزین مجاز نیست.
- **دامنه جاری:** ۱۳ نماد موجود در `companies.csv`. این فایل تنها ورودی ثبت گروهی در Analyzer است. `companies_research_report.csv` صرفاً provenance/دفتر شواهد است و `companies_owner_inputs.csv` ورودی برنامه نیست.
- **روش اثبات:** ماه شروع سال مالی از تاریخ شروع دوره در سند رسمی CODAL؛ تاریخ مؤثر سهام فقط از سندی که همان تعداد سهام CSV و تاریخ مؤثر قانونی آن را صریحاً به هم پیوند دهد. تاریخ انتشار/مجمع/تصویب به‌تنهایی کافی نیست.
- **وضعیت اجرا:** دسترسی مستقیم ابزار وب به `codal.ir` و زیردامنه جست‌وجوی رسمی ناموفق بود. در این نوبت هیچ مقدار CODAL را VERIFIED نکردم و از منبع ثانویه استفاده نکردم. مقادیر فعلی CSV برای این دو فیلد تا ارائه/دسترسی به سند CODAL، candidate هستند.
- **تغییرات:** فقط اسناد قرارداد/پرامپت به‌روزرسانی شدند؛ هیچ کد، migration یا دیتابیس عملیاتی تغییر نکرد و هیچ ثبت شرکتی اجرا نشد.

## DB-WL-177 — تأیید مالکیت و کفایت مقادیر companies.csv (2026-12-20)

- **تصمیم صریح مالک:** فایل companies.csv را خود مالک طبق استاندارد مصوب تهیه می‌کند؛ وجود مقدار در فایل، تأیید مالک محسوب می‌شود و برای ثبت اولیه کافی است. این تصمیم تمام ستون‌ها، از جمله fiscal_year_start_month و initial_share_effective_jalali_date را پوشش می‌دهد.
- **اثر عملیاتی:** برای مقادیر موجود CSV، ارائه سند جداگانه CODAL، بازتأیید یا تکمیل companies_research_report.csv شرط ثبت نیست. هیچ عامل مجاز نیست مقادیر CSV را صرفاً به‌علت نبود evidence پیوست، خالی یا candidate کند.
- **مرز منبع:** CODAL فقط در صورت درخواست صریح مالک برای استخراج مستقل، بررسی یا اصلاح دو فیلد فوق لازم است؛ در آن صورت CODAL رسمی تنها منبع مجاز است. تاریخ شروع سال مالی موجود در CSV برای مقدار ماه شروع کافی است و تاریخ پایان دوره مطالبه نمی‌شود.
- **وضعیت:** این ثبت، قرارداد داده و مستندات را اصلاح می‌کند؛ به‌خودی‌خود به معنی اجرای ثبت شرکت‌ها در دیتابیس نیست.


## DB-WL-178 — تأیید موفقیت Migration 28 و ثبت اولیه ۱۳ بانک (2026-12-21)

- **گزارش مالک:** مالک اجرای محلی `python -m src.scripts.migrate_db` را با موفقیت انجام داد؛ خروجی دقیق: `Database schema upgraded to version 28.`
- **ثبت شرکت‌ها:** مالک تأیید کرد داده‌های ثبت اولیه در دیتابیس قرار گرفته‌اند و آن‌ها را در دیتابیس بررسی کرده است. دامنه، ۱۳ ردیف تأییدشده در `companies.csv` است.
- **اثر migration:** اصلاح Trigger اجازه می‌دهد تاریخ مؤثر حقوقی/تاریخی مشاهده اولیه سهام مستقل از تاریخ شروع نگهداری شرکت در Analyzer باشد. CSV دست‌نخورده باقی ماند.
- **وضعیت عملیاتی:** ثبت اولیه شرکت‌ها تکمیل است؛ همان CSV نباید دوباره ثبت شود.
- **مرز شواهد:** اجرای migration و بررسی دیتابیس توسط مالک گزارش شده است. دستیار به دیتابیس محلی دسترسی نداشته و اجرای محلی یا query مستقل را ادعا نمی‌کند.
- **گام بعدی:** آماده‌سازی ingestion گزارش مالی دوره‌ای BANK. Parsian Template در DB-ING-006 هنوز candidate و ثبت/تأییدنشده است؛ semantic matrix 459 سلولی DB-ING-010 نیز candidate است و canonical Metric/Dimension mapping کامل و مصوب نیست. DB-ING-012 crosswalk دوره را مستند می‌کند اما مجوز ingestion نیست. بنابراین تا تکمیل قرارداد Semantic Mapping نسخه‌دار، تصویب Template/Mapping و پذیرش Workbook مستقل دوره بعد، ورود canonical گزارش مالی متوقف می‌ماند.
- **مرز تغییر:** این یادداشت صرفاً وضعیت عملیاتی گزارش‌شده و گام بعدی را ثبت می‌کند؛ هیچ Task status، AC، درصد پیشرفت، ORM، schema، migration، approval، Catalog یا داده مالی تغییر نمی‌کند.


## DB-WL-179 — ممیزی فعلی MigrationRunner و تعیین گیت پیش از Semantic Mapping (2026-12-21)

- سند جدید: `database/reports/DB_DES_050_CURRENT_RUNNER_PHASE0_RECONCILIATION_2026-12-21.md`؛ commit: `2b4d0f717fde5e9fc17f3cc24f5fd7029a9e90de`.
- سورس فعلی، مسیر clean را تا v27 و مسیر historical-v9 را تا v28 تعریف می‌کند؛ بنابراین اولین شماره آزاد برای migration منطقی آینده به‌ترتیب clean v28 و historical-v9 v29 خواهد بود.
- تمام callbackهای migration در دو فهرست فعلی connection-native هستند؛ متن قدیمی DB-DES-029 که بخشی از Migrationها را Engine-bound معرفی می‌کرد، superseded است.
- transaction executor هنوز کامل harden نشده: PRAGMA restore بدون read-back و invalidate صریح اتصال است؛ exact BEGIN/DBAPI transaction behavior و ambiguous commit نیازمند تست‌اند؛ تست موجود فقط دو سناریوی synthetic را پوشش می‌دهد.
- validator prefix، v1–v8 historical-v9 را با نام‌های clean تطبیق می‌دهد؛ این با DB-DES-033 که prefix تاریخی را بدون artifact معتبر غیرقابل‌اثبات می‌داند، تعارض policy دارد. مسیر auto-adopt برای `legacy_baseline` نیز هنوز در کد وجود دارد.
- این یادداشت فقط ممیزی سورس است؛ هیچ کد، migration، ORM، دیتابیس یا داده عملیاتی تغییر نکرد و هیچ تستی اجرا نشد. هیچ Task یا درصد پیشرفتی بسته/تغییر داده نشد.
- گام بعدی: حل policy تاریخچه، hardening transaction executor و تست‌های disposable SQLite، سپس logical migration registry. Migration بعدی Semantic Mapping تا عبور از این گیت‌ها شروع نمی‌شود.

## DB-WL-180 — سخت‌سازی Transaction Executor و تست‌های adversarial (2026-12-21)

- سند: `database/reports/DB_DES_051_MIGRATION_TRANSACTION_EXECUTOR_HARDENING_2026-12-21.md`.
- Runner commit: `48f86ac0d5c06da8b176b1e75dd0b513199e73bf`.
- Test commit: `7ee729c7b6897af36e88af798ce44f41a15633af`.
- Executor اکنون شروع فیزیکی `BEGIN IMMEDIATE` را در سطح DBAPI verify می‌کند؛ PRAGMA `foreign_keys` را پیش/پس از تغییر read-back می‌کند؛ در صورت cleanup ناموفق اتصال را invalidate می‌کند؛ و وضعیت ambiguous commit و committed-but-cleanup-failed را با کدهای مجزا گزارش می‌دهد.
- پنج سناریوی تست جدید: rollback در failure درج ledger، تک‌بار بودن BEGIN IMMEDIATE، restore FK پس از commit، restore FK پس از callback failure، و invalidate اتصال پس از restore failure.
- تمام تست‌ها بر اساس temporary SQLite و بدون استفاده از دیتابیس عملیاتی طراحی شده‌اند.
- هنگام ثبت این یادداشت، GitHub Actions اجرای کامل `pytest src/tests -v` را آغاز کرده بود ولی نتیجه نهایی هنوز در دسترس نبود؛ نتیجه باید پس از اتمام run ثبت شود.
- **مرز تغییر:** هیچ migration جدید، شماره نسخه، logical registry، تغییر lineage validator، تغییر auto-adopt baseline، ORM، schema، trigger، catalog، approval یا داده عملیاتی ایجاد/تغییر نشد. Task status و درصد پیشرفت تغییر نکرد.

### تکمیل DB-WL-180 — نتیجه CI

- GitHub Actions run: `50680315250`، workflow run 3891، commit آزموده‌شده `7ee729c7b6897af36e88af798ce44f41a15633af`.
- نتیجه کل suite: **43 failed, 2733 passed, 45 errors**؛ بنابراین CI کلی failure است.
- هر پنج تست جدید در `test_migration_connection_transactions.py` موفق شدند.
- شکست‌های خارج از فایل‌های تغییر‌یافته عمدتاً شامل assertionهای قدیمی head نسخه Migration (انتظار clean 26 و historical-v9 27، در حالی که کد فعلی 27 و 28 برمی‌گرداند) و fixtureهای company registration/readiness است. بدون baseline run از parent commit، این‌ها pre-existing قطعی اعلام نمی‌شوند.
- نتیجه: transaction-specific coverage در اجرای کامل PASSED؛ اما کل CI سبز نیست و این تفاوت باید در هر گزارش بعدی حفظ شود.

## DB-WL-181 — Historical-v9 موجود: طبقه‌بندی تداوم و توقف ارتقای بعدی (2026-12-21)

- سند: `database/reports/DB_DES_052_EXISTING_HISTORICAL_V9_DATABASE_CONTINUITY_AND_FORWARD_UPGRADE_HOLD_2026-12-21.md`.
- مالک قبلاً گزارش کرده که دیتابیس محلی به v28 ارتقا یافته و ثبت 13 شرکت در آن مشاهده شده است. این گزارش به‌عنوان evidence اجرای موفق مسیر فعلی ثبت می‌شود، نه اثبات اصالت تاریخی prefix v1–v8.
- Runner فعلی برای historical-v9، نام v1–v8 را از CLEAN می‌گیرد؛ DB-DES-033 این انتساب را فاقد شواهد تاریخی کافی می‌داند.
- سیاست موقت پیشنهادی/ثبت‌شده: عدم اجرای schema upgrade بعدی روی دیتابیس مالک تا بازیابی evidence یا تصویب continuity route مستقل؛ عدم تخصیص v29؛ عدم بازنویسی ledger؛ حفظ استفادهٔ عادی از برنامه.
- این hold در سورس enforce نشده و هیچ کد یا دیتابیسی تغییر نکرده است.
- گام evidence بعدی: capture فقط‌خواندنی زوج‌های دقیق `schema_migrations` از backup/copy پایدار به‌همراه hash و provenance؛ این capture به‌تنهایی اصالت تاریخی را ثابت نمی‌کند.
- هیچ Task/Gate status یا درصد پیشرفت تغییر نکرد.



## DB-WL-182 — دریافت و تطبیق ledger دیتابیس Historical-v9 (2026-12-21)

- مالک خروجی read-only جدول `schema_migrations` را ارائه کرد؛ exact output در DB-DES-053 ثبت شد.
- ردیف‌های نسخه ۱ تا ۲۸ پیوسته‌اند و زوج‌های version/name با validator فعلی historical-v9 تطابق دارند: CLEAN names در v1–v8، marker در v9 و continuation مخصوص از v10 تا v28.
- این نتیجه consistency دفتر ثبت فعلی با قرارداد سورس را تأیید می‌کند؛ اصالت تاریخی نام‌های v1–v8 را مستقل اثبات نمی‌کند.
- provenance capture، منشأ فایل (operational یا backup/copy)، SHA-256 و نسخه SQLite مشخص نشده است؛ گیت تاریخی DB-DES-033 همچنان باز است.
- طبقه‌بندی continuity بدون تغییر حفظ شد؛ forward schema-upgrade hold صرفاً با این خروجی برداشته نشد. هیچ ledger، دیتابیس یا کدی تغییر نکرد و هیچ تستی اجرا نشد.
- سند: `database/reports/DB_DES_053_OWNER_SUPPLIED_HISTORICAL_V9_LEDGER_CAPTURE_2026-12-21.md`.


### تکمیل DB-WL-182 — روشن‌شدن منشأ capture

- مالک تأیید کرد پیش از اجرای دستور از `tehran_stock.db` یک کپی پشتیبان در مسیر دیگری تهیه کرده است.
- دستور با مسیر نسبی `tehran_stock.db` از PowerShell در ریشه پروژه اجرا شده؛ بنابراین خروجی ledger از دیتابیس عملیاتی `D:\\winprojects\\analyzer\\tehran_stock.db` است، نه از backup.
- وجود backup گزارش شده، اما مسیر دقیق و SHA-256 آن هنوز ارائه نشده است.
- DB-DES-053 و DB-DES-052 و Master Packet با این توضیح تکمیل شدند. این clarification اصالت تاریخی v1–v8 را اثبات نمی‌کند و hold ارتقای schema را تغییر نمی‌دهد.


### تکمیل DB-WL-182 — تطبیق نسخه پشتیبان با دیتابیس عملیاتی

- مالک فایل `D:\\winprojects\\analyzer\\tehran_stock_backup.db` را با URI فقط‌خواندنی SQLite بررسی و خروجی کامل `schema_migrations` را ارائه کرد.
- SHA-256 اعلام‌شده توسط مالک: `C74089CBCB3A73AA4720C7F02943356BC7146D103C6ED049983A5EF788B84EEF`.
- هر ۲۸ ردیف ledger نسخه پشتیبان با capture قبلی دیتابیس عملیاتی دقیقاً منطبق است؛ version، name و applied_at همگی یکسان‌اند.
- این نتیجه برابری ledger ثبت‌شده را ثابت می‌کند، نه byte-for-byte بودن فایل‌ها یا اصالت تاریخی نام‌های v1–v8. هش و query توسط مالک اجرا شده‌اند؛ دستیار فایل محلی را مستقلاً نخوانده است.
- محدودیت DB-DES-033 و forward schema-upgrade hold پابرجاست؛ v29 تخصیص/اجرا نمی‌شود. هیچ دیتابیس، کد، migration یا تستی توسط دستیار تغییر/اجرا نشد.
- جزئیات: DB-DES-053 Addendum 7 و DB-DES-052 Addendum 12.


## DB-WL-183 — تطبیق read-only نسخه پشتیبان با دیتابیس عملیاتی (2026-12-21)

- فایل بررسی‌شده از سوی مالک: `D:\\winprojects\\analyzer\\tehran_stock_backup.db`؛ query با SQLite URI دارای `mode=ro` اجرا شده است.
- SHA-256 اعلام‌شده از PowerShell مالک: `C74089CBCB3A73AA4720C7F02943356BC7146D103C6ED049983A5EF788B84EEF`.
- خروجی کامل `schema_migrations` در نسخه پشتیبان با capture دیتابیس عملیاتی دقیقاً در هر ۲۸ ردیف منطبق است؛ هر سه ستون version/name/applied_at یکسان‌اند.
- نتیجه فقط برابری ledger ثبت‌شده را ثابت می‌کند؛ نه برابری بایت‌به‌بایت فایل‌ها و نه اصالت تاریخی prefix v1–v8 را. دستیار به فایل محلی دسترسی مستقیم نداشته و hash/query توسط مالک اجرا شده‌اند.
- DB-DES-033 و G1-LEGACY-PREFIX همچنان باز/مسدودند. نسخه پشتیبان فعلی صرفاً هم‌تاریخچه بودن با دیتابیس عملیاتی را نشان می‌دهد و artifact تاریخیِ اثبات‌کننده نام‌های اصلی v1–v8 محسوب نمی‌شود.
- طبقه‌بندی continuity و forward schema-upgrade hold بدون تغییر باقی می‌ماند؛ historical-v9 v29 تخصیص/اجرا نمی‌شود. استفاده عادی از برنامه و داده‌های ثبت‌شده مشمول این hold نیست.
- جزئیات فنی: DB-DES-053 Addendum 7، DB-DES-052 Addendum 12 و Master Packet §9.331. هیچ کد، migration، دیتابیس یا تستی توسط دستیار تغییر/اجرا نشد.


## DB-WL-184 — بازیابی منبع تاریخی واقعی legacy-v9 prefix (2026-12-21)

- commit تاریخی: `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`؛ فایل `src/migrations/runner.py`؛ blob: `ac30993810182898b0333ab9eb744bc43b520149`.
- Runner تاریخی دقیقاً migrationهای v1–v8 و نام‌های ثبت‌شده در ledger مالک را تعریف می‌کند.
- Git compare با recovery commit `3c76860cd8d27a87c4441ddcec70b23c4629793b`، همان commit تاریخی را merge-base نشان می‌دهد؛ recovery در همان ancestry با 996 commit جلوتر قرار دارد.
- frozen schema module و DB-AUD-019 در parent recovery نیز commit تاریخی را pin کرده‌اند.
- هر هشت زوج version/name با ledger دیتابیس عملیاتی و backup مالک منطبق‌اند. G1-LEGACY-PREFIX اکنون SOURCE-VERIFIED / CLOSED است.
- این closure فقط اصالت منبع prefix است؛ Phase B، schema/data/snapshot/runtime preflight و authorization همچنان gateهای مستقل‌اند. forward migration hold پابرجاست؛ v29 اجرا یا تخصیص نشده است.
- هیچ source code، migration، database یا test توسط دستیار تغییر/اجرا نشد.


## DB-WL-185 — موجودی source-level نامزدهای Data Invariant برای G2 (2026-12-21)

- ORMهای فعلی master بازبینی و CHECK/UNIQUE/partial UNIQUE/FKهای قابل مشاهده از candidateهای بین‌جدولی/تجاری تفکیک شدند.
- candidateها شامل company ownership cross-consistency، report current-version cardinality، supersedes graph، mapping/provenance completeness، approval active/scope، fiscal period alignment، market OHLC، FX rate semantics، ingestion count reconciliation و dimension-set cardinality هستند.
- هیچ candidate به invariant اجرایی تبدیل نشده؛ semantics و exceptionها هنوز نیازمند evidence از migration DDL/service/writer یا تصمیم مالک‌اند.
- G2 OPEN/BLOCKED باقی است؛ هیچ query_id/SQL/expected result یا comparator ثبت نشد.
- DB-DES-054 ایجاد شد؛ هیچ دیتابیس، کد، migration یا تستی توسط دستیار تغییر/اجرا نشد.


## DB-WL-186 — تطبیق G2 با service/write-path evidence (2026-12-21)

- CODAL service: company/financial-period ownership equality و company readiness را enforce می‌کند.
- Report services/writer: version append-only، current-version transition، same-report supersession و canonical report identity را کنترل می‌کنند؛ partial unique فقط حداکثر یک current را تضمین می‌کند.
- Canonical writer: exact-scope active approvals و BANK periodic YTD/fiscal alignment را برای writeهای جدید کنترل می‌کند.
- Share service: correction باید به observation همان company/date متصل شود و predecessor قبلاً superseded نشده باشد.
- Market ingest: Jalali date/key/company identity، required close/value، integer nonnegative volume/trade_count و no-overwrite را کنترل می‌کند؛ رابطه algebraic OHLC از کد دیده‌شده ثابت نیست.
- FX ingest: rate مثبت finite، rate_type/date/currency identity معتبر و batch conflict policy را enforce می‌کند.
- Audit count semantics بین CODAL/MARKET/FX/EXCEL یکسان فرض نمی‌شود. Admission rules بدون cutoff/legacy exception به کل تاریخ تعمیم نمی‌یابند.
- DB-DES-055 ایجاد شد؛ G2 همچنان OPEN و بدون executable query است. هیچ دیتابیس، کد، migration یا تستی اجرا/تغییر نشد.


## DB-WL-187 — تطبیق migration introduction برای candidateهای G2 (2026-12-21)

- migration runner در master و دو lineage clean / historical-v9 بررسی شد.
- crosswalk شماره‌ها ثبت شد: market/FX scope clean10/hist11؛ share history clean11/hist12؛ Jalali/derived guards clean12/hist13؛ template catalog/hardening clean13–15/hist14–16؛ FK retrofit clean20/hist21؛ historical share-date correction clean27/hist28.
- برای هر candidate، تفاوت source introduction، service admission policy، SQLite enforcement و historical row creation توضیح داده شد.
- DB-DES-056 ایجاد شد و DB-DES-041 و Master Packet به‌روزرسانی شدند.
- G2 باز است؛ هیچ query اجرایی، SQLite connection، دیتابیس، migration، code change یا test اجرا نشد. hold ارتقای historical-v9 v28 برقرار است.


## DB-WL-188 — بررسی تناسب ابزار audit موجود برای backup فعلی (2026-12-21)

- `src/scripts/audit_historical_v9_recovery_candidate.py` بررسی شد.
- اسکریپت به hash/pathهای ثابت staging، ledger تا historical-v9 v13، object set ثابت و expectation خاص 505 raw facts وابسته است؛ برای backup فعلی v28 generic یا معتبر نیست.
- تصمیم: روی operational DB یا backup فعلی اجرا نشود؛ hash/path/ledger constants برای force-pass تغییر نکنند.
- DB-DES-057 ثبت شد؛ Phase B برای ابزار مستقل versioned نیازمند Task/authorization جداگانه است و NOT READY باقی ماند.
- هیچ دیتابیس، backup، script یا test اجرا نشد؛ هیچ کد یا schema تغییر نکرد.


## DB-WL-189 — پیشنهاد اجرای محدود synthetic-only برای Schema Inventory (2026-12-21)

- پس از بررسی DB-DES-034/036/037/047، مشخص شد implementation حتی برای prototype نیازمند Task اجرایی ثبت‌شده و authorization مستقل است؛ Phase B و Recovery از آن نتیجه نمی‌شوند.
- DB-DES-058 به‌عنوان proposal برای prototype schema/catalog inventory فقط روی synthetic/in-memory/disposable fixtures تهیه شد.
- scope پیشنهادی شامل capability probes، catalog/raw DDL، table/index/FK introspection، integrity/FK checks مستقل، fixture-only hash stability و deterministic fail-closed report است.
- تمام project DB/backup/snapshot/WAL/SHM، filesystem discovery، data invariant query، virtual-table content reads، Phase B production acceptance و Recovery خارج از scope هستند.
- Task رسمی یا شناسه رسمی ثبت نشد؛ Task Checklist/Master Packet formal task status تغییر نکرد؛ implementation authorization داده نشد.
- هیچ کد، تست، fixture، دیتابیس، backup، snapshot یا migration ساخته/باز/اجرا/تغییر نشد.


## DB-WL-190 — ثبت Task 039 و آغاز prototype موجودی Schema مصنوعی (2026-12-21)

- با تفویض تصمیمات فنی از سوی مالک، پیشنهاد DB-DES-058 به Task رسمی 039 / DB-IMPL-004 تبدیل شد؛ وضعیت PARTIAL و 8 معیار پذیرش در Master Packet §9.338 و Task Checklist ثبت شد.
- قرارداد اجرایی DB-DES-059 تثبیت شد: API فقط روی اتصال SQLite از پیش بازشده، CLI بدون ورودی و متکی به fixture موقت خودساخته، PRAGMA query_only اجباری، queryهای ثابت/allowlist، catalog و table/index/FK metadata، integrity/FK diagnostics مستقل، گزارش deterministic و statusهای محدود.
- پیاده‌سازی اولیه در src/preflight/sqlite_schema_inventory.py و CLI در src/scripts/inventory_synthetic_sqlite_schema.py ثبت شد.
- تست‌های synthetic در src/tests/test_phaseb_synthetic_schema_inventory.py اضافه شدند: runtime/catalog، read-only، composite FK، partial/expression index، generated column، FK violation، fail-closed capability، deterministic serialization و ردکردن path ورودی CLI.
- چند اصلاح source/test پس از بازبینی ایستا ثبت شد: حذف sqlite_ internal tables از فهرست ساختاری، معتبرسازی composite-FK fixture، هماهنگ‌سازی trigger fixture، ردکردن هر آرگومان CLI و سازگاری با حذف احتمالی sqlite3.version.
- GitHub Actions برای pushهای پی‌درپی آغاز شده است؛ در زمان این ثبت نتیجه نهایی تست‌ها هنوز در دسترس نیست. هیچ نتیجه PASS ادعا نمی‌شود.
- تمام کد و تست‌ها محدود به synthetic/in-memory/temp fixtures هستند. هیچ operational DB، backup، snapshot، WAL/SHM، migration، data invariant query یا Recovery باز/اجرا/تغییر نشد.
- Task 039 همچنان PARTIAL تا دریافت نتیجه CI نهایی، بازبینی آن و تکمیل traceability هر AC. Phase B NOT READY؛ G1–G10 مستقل باقی می‌مانند؛ hold ارتقای historical-v9 v28 بدون تغییر.


### DB-WL-190 Addendum — تقویت مرز اتصال fixture (2026-12-21)

بازبینی ایمنی نشان داد API صرفاً با دریافت connection نمی‌تواند synthetic بودن فایل متصل را فرض کند. بنابراین پیش از تغییر query_only یا خواندن catalog، PRAGMA database_list به allowlist ثابت اضافه شد: فقط main in-memory یا فایل واقع در یک پوشه مستقیم با پیشوند analyzer-synthetic-sqlite- زیر temp root پذیرفته می‌شود. اتصال دارای attachment یا فایل خارج از این namespace با FIXTURE_CONNECTION_OUTSIDE_ALLOWED_SCOPE متوقف می‌شود. تست منفی اضافه شد که ثابت می‌کند اتصال خارج از namespace نه inventory می‌شود و نه query_only آن تغییر می‌کند. قرارداد DB-DES-059 نیز با این شرط به‌روزرسانی شد.


### DB-WL-190 Addendum — نتیجه نخستین CI و اصلاح fixture (2026-12-21)

GitHub Actions run 50684296829 روی commit c85dffbda575a1494c3cbc4151c0b9cfbfb7344 کل suite را با 43 failed، 2733 passed و 45 errors گزارش کرد. چهار تست تازهٔ inventory نیز fail شدند؛ علت در fixture ترکیبی FK بود: پس از تبدیل parent به composite primary key، عبارت REFERENCES هنوز به نام ستون‌های قبلی اشاره می‌کرد و SQLite در foreign_key_check آن را mismatch می‌دانست. تعریف FK به parent_a,parent_b و کنترل read-only به نام‌های صحیح اصلاح شد. سایر شکست‌های همان CI شامل assertهای قدیمی migration head (clean 26 در برابر 27 و historical-v9 27 در برابر 28) و fixtureهای Company/readiness بود؛ این‌ها خارج از دامنه تغییرات Task 039 هستند، اما بدون baseline parent نمی‌توان آن‌ها را قطعی pre-existing نامید. نتیجه اجرای commit اصلاح‌شده هنوز pending است؛ هیچ PASS برای تست‌های جدید اعلام نمی‌شود.


### DB-WL-190 Addendum 2 — نتیجه دومین CI و اصلاح فراخوانی CLI در تست (2026-12-21)
Run 50684677511 روی commit 447e4683bf69fc4a76edf1bdabc0034948feeb6f نشان داد چهار تست اصلی inventory، generated-column، composite-FK/index، read-only، fail-closed، serialization و تست مرز فایل خارج از temp namespace PASSED شدند. تنها تست CLI fail شد، چون main() درون pytest آرگومان‌های خود pytest را از sys.argv دریافت کرد و argparse آن‌ها را به‌درستی رد کرد. خود CLI در اجرای مستقیم باید آرگومان‌ها را رد کند؛ اصلاح فقط در تست انجام شد تا main([]) را برای فراخوانی درون‌پردازه‌ای صدا بزند. تست مستقل ردکردن آرگومان path همچنان برقرار است. CI نهایی روی commit اصلاح‌شده pending است.


### DB-WL-190 Addendum 3 — همهٔ تست‌های inventory در CI پاس شدند و فرمان متمرکز به CI افزوده شد (2026-12-21)

Run 50684874367 روی commit 34f6449fc45aa4d1cff937f8948cd2ea1e68203f نشان داد هر **10 تست** از ماژول test_phaseb_synthetic_schema_inventory PASSED شدند؛ این شامل capability، catalog، object metadata، composite FK، generated column، integrity/FK diagnostics، read-only، deterministic serialization، CLI و مرز مسیر fixture است. کل suite همان run به‌علت 43 failed و 45 errors در تست‌های دیگر repository شکست خورد (2743 passed، 41.83s). موارد قابل مشاهده شامل assertionهای migration head قدیمی clean 26/historical-v9 27 و fixtureهای Company/readiness است؛ بدون baseline از parent نمی‌توان آن‌ها را قطعی pre-existing نامید. برای داشتن شاهد مستقل و دقیق، CI workflow اکنون قبل از full suite یک step متمرکز با دستور pytest -q src/tests/test_phaseb_synthetic_schema_inventory.py اجرا می‌کند. نتیجهٔ این step در run جدید pending است. هیچ‌یک از تست‌های این ماژول به DB عملیاتی یا backup دسترسی ندارد.


### DB-WL-190 Addendum 4 — اجرای متمرکز CI و پوشش ATTACH (2026-12-21)

GitHub Actions run 50685130312 روی commit 093d49e3024128a1220190e4fe6d364d073be1a9، step مستقل «Run Task 039 synthetic inventory tests» را با conclusion=success تکمیل کرد. این step دقیقاً دستور متمرکز pytest -q src/tests/test_phaseb_synthetic_schema_inventory.py را اجرا کرد. تست منفی جداگانه برای ATTACH database نیز افزوده شد تا هر اتصال دارای attached DB پیش از query_only و inventory با BLOCKED متوقف شود؛ اجرای CI این تست جدید در run 50685170185 pending است. Full-suite همان workflow هنوز در حال اجراست و نتیجه نهایی آن جداگانه ثبت می‌شود.


### DB-WL-190 Addendum 5 — گسترش ماتریس capability output-shape (2026-12-21)

سه regression مصنوعی دیگر افزوده شد: حذف فیلد الزامی از table_list باید BLOCKED شود؛ افزودن ستون ناشناخته به خروجی table_list باید با قرارداد forward-compatible پذیرفته شود؛ حذف فیلد الزامی از table_xinfo باید BLOCKED شود. این موارد مرزهای تغییر نسخه SQLite را بدون حدس‌زدن خروجی PRAGMA پوشش می‌دهند. CI برای commit این تست‌ها هنوز pending است؛ تست‌های قبلی در focused CI موفق شده‌اند.

### DB-WL-190 Final acceptance — Task 039 closed (2026-12-21)

- Dedicated CI step in run 50685265790, tested commit 2f12786b8debfa022d732399467db84c4bf9d5f9: pytest -q src/tests/test_phaseb_synthetic_schema_inventory.py — **14 passed, 13 warnings in 0.11s**.
- All 14 tests also passed within the subsequent full-suite step.
- Full repository CI on the same commit: **43 failed, 2747 passed, 13 warnings, 45 errors in 40.02s**. The observed failures are outside the Task 039 files (including migration-head expectation drift and Company/readiness fixtures). No parent baseline was run; therefore they are recorded as observed unrelated failures, not asserted pre-existing.
- All 8 Task 039 acceptance criteria are met for the synthetic-only prototype. Master Packet §9.338–§9.339 and Task Checklist mark Task 039 DONE.
- No operational DB/backup/snapshot/WAL/SHM access, no project database operations, no migrations or Recovery. Phase B remains NOT READY, G1–G10 remain independently open/blocked, historical-v9 v28 forward-upgrade hold unchanged.


## DB-WL-191 — آغاز Task 040: تطبیق test fixtures با migration head و pre-registration فعلی (2026-12-21)

- از روی CI run 50685265790، شکست‌های full suite به سه خوشهٔ روشن تقسیم شدند: endpoint assertions قدیمی clean-v26/historical-v9-v27، فراخوانی‌های ناقص register_company، و CODAL fixtures موفق که Company را بدون pre-registration کامل ایجاد می‌کردند.
- Task 040 / DB-TEST-001 در Master Packet §9.340 و Task Checklist ثبت شد؛ دامنه فقط تست/fixture و CI است و production behavior نباید تضعیف شود.
- Migration expectations در فایل‌های test_canonical_writer، company_fiscal_calendar_ui، feed_profile_migration، historical_v9_recovery_lineage، rehearse_sqlite_migration_candidate، share_history_ui، stage1_rules، task001_compiled_metadata_parity، task017_model_constraints و template_catalog_repository با تفکیک clean-v27 و historical-v9-v28 تطبیق داده شدند. Intermediate migration tests حفظ شدند.
- test_company_fiscal_calendar.py اکنون برای register_company فیلدهای الزامی share baseline، legal effective date، software-use start و recorded_by را می‌دهد و schema fixture شامل canonical share/lifecycle tables است.
- test_codal_extraction.py از helper صریح _register_test_company استفاده می‌کند تا fixtureهای ingestion موفق، identity binding، fiscal calendar، lifecycle و initial share observation داشته باشند. تست‌های منفی readiness حذف یا تضعیف نشده‌اند.
- CI workflow یک step متمرکز برای 12 ماژول متأثر از Task 040 اضافه کرد. نتیجه اجرای این step و full suite هنوز pending است.
- هیچ production service/model/migration code تغییر نکرد؛ هیچ DB عملیاتی/backup/snapshot/WAL/SHM باز یا migrate نشد.


### DB-WL-191 Addendum 1 — نتیجه نخستین اجرای Task 040 و اصلاح fixture UI (2026-12-21)

Run 50686340725 برای 12 ماژول متمرکز، **153 passed / 1 failed in 21.40s** گزارش کرد. تنها شکست در test_company_fiscal_calendar_ui بود؛ آن fixture نیز یک register_company call بدون چهار فیلد الزامی داشت. این fixture اکنون initial share count، effective date، software-use start و recorded_by صریح دریافت می‌کند. هیچ production code تغییر نکرد. اجرای مجدد Task 040 focused step روی commit بعدی pending است.


### DB-WL-191 Addendum 2 — اجرای متمرکز 14 ماژول Task 040 موفق شد (2026-12-21)

GitHub Actions run 50686640027 روی commit 8b92dae93048f20c0ec1efbefc8d3964e583c905، هر دو step متمرکز Task 039 و Task 040 را با conclusion=success گذراند. Task 040 اکنون 14 ماژول شامل authentication و market_daily_correction را نیز پوشش می‌دهد؛ این دو ماژول در نخستین فهرست متمرکز جا افتاده بودند و assertionهای clean head آن‌ها به v27 اصلاح شد. Full repository suite در همین run هنوز در حال اجراست؛ Task 040 تا ثبت نتیجه آن PARTIAL باقی می‌ماند.


## DB-WL-191 Final acceptance — Task 040 closed (2026-12-21)

- Run 50686640027 on commit 8b92dae93048f20c0ec1efbefc8d3964e583c905: dedicated Task 040 focused step across 14 modules — **163 passed in 17.69s**.
- The same run's full repository suite — **2835 passed, 13 warnings in 62.32s**, zero failures/errors.
- The 13 warnings were traced to deprecated sqlite3.version usage in the new inventory runtime profile. This was removed in favor of Python runtime version plus SQLite runtime version; the API contract and test assertion were updated. A subsequent CI run is verifying that warning cleanup and Task 039 focused tests.
- Task 040 is DONE (4/4) for test/fixture/CI reconciliation. No production service/model/migration logic changed.
- Overall dashboard: 14 DONE / 26 PARTIAL / 0 OPEN across 40 Tasks; weighted progress 67.50%.
- No operational DB/backup/snapshot/WAL/SHM access or migration/Recovery operation occurred. Phase B remains NOT READY; G1–G10 remain independently governed; historical-v9 v28 forward-upgrade hold unchanged.

### DB-WL-190/191 Final CI re-verification (2026-12-21)

Latest GitHub Actions run 50687060482 on commit b765d051758af3d4782fe04a0e47805ddb6e3542:
- Task 039 focused suite: **14 passed in 0.10s**, no warnings.
- Task 040 affected modules: **163 passed in 19.25s**.
- Full repository suite: **2835 passed in 65.72s**, zero failures, zero errors, zero warnings.
The sqlite3.version deprecation warning was eliminated by recording platform.python_version() and sqlite3.sqlite_version instead. Task 039 remains DONE (8/8), Task 040 remains DONE (4/4). Dashboard remains 14 DONE / 26 PARTIAL / 0 OPEN across 40 Tasks.


## DB-WL-192 — تثبیت قرارداد پذیرش Registry برای G2 (2026-12-21)

- DB-DES-060 ایجاد شد تا انتقال candidate از inventory شواهد به Registry اجرایی، دارای admission state و 14 شرط الزامی باشد؛ از جمله cutoff، legacy policy، typed parameters، result contract، read-only proof، expected-result provenance و version immutability.
- candidateها به NATIVE_CONTROL، EVIDENCE_INCOMPLETE، OWNER_POLICY_REQUIRED و CONTRACT_READY_FOR_REVIEW تفکیک شدند؛ هیچ query اجرایی یا SQL ثبت نشد.
- DB-DES-061 با بازبینی مستقیم `src/migrations/runner.py` و Market/FX write paths، migrationهای clean v10/v12 و historical-v9 v11/v13 را به trigger/index و semantics تاریخ جلالی تطبیق داد.
- روشن شد FX positivity/finite در مسیر اصلی `ingest_fx_rates` enforce می‌شود، اما از source بررسی‌شده constraint دیتابیسی برای آن اثبات نشد. همچنین helper اعتبارسنجی OHLC در مسیر CSV persistence بررسی‌شده فراخوانی نمی‌شود؛ بنابراین invariant جبری OHLC را نمی‌توان مفروض گرفت.
- این دو سند source/design-only هستند. هیچ دیتابیس، backup، WAL/SHM یا snapshot باز نشد؛ هیچ SQL invariant یا تست/مهاجرتی اجرا نشد؛ هیچ کد اجرایی یا داده‌ای تغییر نکرد.
- G2 همچنان OPEN؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.


## DB-WL-193 — قرارداد query مصنوعی Market/FX Jalali (2026-12-21)

- DB-DES-062 تعریف شد: `G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE` نسخهٔ draft 1.0.0 برای طبقه‌بندی current-state سه جزء تاریخ جلالی در `market_daily` و `fx_rates`.
- semantics دقیق شد: tuple کاملاً NULL برابر NOT_APPLICABLE؛ tuple ناقص برابر VIOLATION؛ tuple کامل و معتبر COMPLIANT؛ tuple کامل و نامعتبر VIOLATION. ردیف FX با Gregorian-only identity صریحاً از این بررسی مستثنا است.
- قرارداد فقط وضعیت فعلی fixture مصنوعی را پوشش می‌دهد و migration v12/v13 را cutoff ردیف‌ها تلقی نمی‌کند؛ هیچ ادعای تاریخی/عملیاتی ندارد.
- result envelope، reason codes، ordering قطعی، status derivation، comparator پیشنهادی و 14 گروه synthetic regression تعریف شد. comparator تا تطبیق با allowlist DB-DES-039 و review مستقل pending است.
- این مرحله صرفاً مستندسازی contract است: هیچ SQL یا تست اجرا نشد، هیچ implementation یا Registry executable ساخته نشد، هیچ DB/backup/WAL/SHM/snapshot باز نشد و هیچ کد/داده/migration تغییر نکرد.
- G2 OPEN؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.

## DB-WL-194 — تکمیل Expected Results برای Query مصنوعی Market/FX Jalali (2026-12-21)

- DB-DES-064 به‌عنوان supplement مستقل DB-DES-062 ایجاد شد و semantics شمارش را اصلاح کرد: ردیف‌های all-NULL در predicate انتخاب نمی‌شوند؛ بنابراین `not_applicable_count` از result حذف شد و `rows_scanned` فقط ردیف‌های دارای حداقل یک جزء غیرNULL را می‌شمارد.
- نوع ستون اعلام‌شدهٔ ناسازگار به BLOCKED تفکیک شد؛ runtime storage class غیر INTEGER در ردیف به VIOLATION با reason code مستقل `JALALI_COMPONENT_TYPE_INVALID` تبدیل شد. محدودیت SQLite در تفکیک Boolean از INTEGER مستند شد؛ هیچ coercion مجاز نیست.
- comparator پیشنهادی `EXACT_VIOLATION_SET` با enum مجاز `SET_EQUALS` در DB-DES-041 §5 جایگزین شد؛ ordering مستقل از comparator بررسی می‌شود. تطبیق نهایی با DB-DES-039 §3.5 هنوز لازم است.
- برای هر 14 گروه regression، status و expected counts/violation tuples دقیق ثبت شد؛ برای BLOCKED/ERROR انتشار partial result ممنوع شد.
- F-01 تا F-03 در سطح طراحی برطرف شدند؛ F-04 جزئاً برطرف است؛ F-05 تا ساخت و اجرای harness مصنوعی read-only باز می‌ماند.
- این مرحله فقط مستندسازی است: هیچ SQL یا تست اجرا نشد، هیچ implementation/Registry entry ساخته نشد، و هیچ operational DB/backup/WAL/SHM/snapshot باز یا تغییر داده نشد.
- G2 OPEN؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.


## DB-WL-195 — ثبت Task 041 برای Synthetic Market/FX Jalali Query Harness (2026-12-21)

- Task 041 / DB-IMPL-005 در Master Working Packet §9.342 و database/گزارش موج مربوط در `reports/waves/` ثبت شد؛ وضعیت آغازین OPEN و 0/8 AC است.
- دامنه Task به harness مصنوعی current-state محدود است: فقط SQLite in-memory disposable، query ثابت و allowlisted، بدون caller SQL/path/connection و بدون operational DB/backup/snapshot/WAL/SHM.
- DB-DES-062 و DB-DES-064 باید در یک نسخه immutable جدید تلفیق شوند؛ دو سند قبلی overwrite نمی‌شوند.
- F-04 هنوز مانع ورود به implementation است: enum و semantics comparator باید با allowlist authoritative تطبیق داده شود و cross-reference میان DB-DES-041 §5 و DB-DES-039 §3.5 روشن شود. اگر منبع authoritative قابل اثبات نباشد، implementation متوقف می‌ماند.
- F-05 با تست runtime read-only در AC-6 پوشش داده شد. 14 case مستقل C01–C14 در AC-5 به expected-result tests تبدیل می‌شوند.
- هیچ کد اجرایی، SQL، تست، CI، Registry entry یا database تغییر نکرد؛ هیچ operational DB/backup/WAL/SHM/snapshot باز نشد.
- G2 OPEN؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.
- Dashboard پس از ثبت: 14 DONE / 26 PARTIAL / 1 OPEN از 41 Task؛ weighted progress برابر 65.85% (تقریباً 66%).


## DB-WL-196 — تطبیق comparator و بستن F-04 در سطح قرارداد (2026-12-21)

- سند DB-DES-065 در مسیر `database/reports/DB_DES_065_MARKET_FX_JALALI_COMPARATOR_ALLOWLIST_RECONCILIATION_V1.md` ایجاد شد.
- تطبیق مستقیم DB-DES-039 §3.5 نشان داد enumهای مجاز دقیقاً شامل EXACT، EQUALS، COUNT_EQUALS و SET_EQUALS هستند؛ DB-DES-041 §5 نیز همین allowlist را تکرار می‌کند.
- DB-DES-039 §14.6 الزام می‌کند comparator/tolerance دقیقاً مطابق Registry entry همان query باشد. برای query حاضر semantics برابر set equality روی violation tupleهای کامل است؛ ترتیب خروجی با assertion مستقل row_key صعودی کنترل می‌شود.
- F-04 در سطح قرارداد RESOLVED شد. این به معنی تکمیل Task 041، ثبت Registry entry، مجوز implementation یا پذیرش query نیست.
- Master Packet و Task Checklist Register برای ثبت همین وضعیت اصلاح شدند؛ معیار consolidated immutable contract همچنان باز است. ACهای Task 041 هنوز 0/8 کامل‌اند؛ تطبیق allowlist یک prerequisite حل‌شده است، نه پذیرش کل AC تلفیق قرارداد.
- F-05 همچنان OPEN؛ هیچ implementation، SQL، test، CI یا Registry entry ایجاد/اجرا نشد. هیچ operational DB/backup/WAL/SHM/snapshot باز یا تغییر داده نشد.
- G2 OPEN؛ Registry admission NOT APPROVED؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.


## DB-WL-197 — انتشار قرارداد consolidated و تکمیل AC1 از Task 041 (2026-12-21)

- DB-DES-066 ابتدا نسخهٔ یکپارچهٔ draft.2 را منتشر کرد؛ پیش از پذیرش AC1، ماتریس subcaseها و diagnosticهای failure دقیق‌تر شد و نسخهٔ immutable superseding با نام DB-DES-067 و query_version برابر 1.0.0-draft.3 منتشر شد. DB-DES-062، DB-DES-064 و DB-DES-066 دست‌نخورده باقی ماندند.
- DB-DES-067 schema synthetic fixture را صریح کرد: فقط ستون‌های لازم با declared type INTEGER؛ بدون CHECK/UNIQUE/PRIMARY KEY برای تزریق malformed tuples و duplicate-key failure. این fixture عمداً DDL production را بازنمایی نمی‌کند و هیچ ادعای parity با دیتابیس واقعی ندارد.
- قرارداد به validator موجود `src.core.jalali.is_valid_jalali_components` متصل شد؛ validator موازی یا منطق leap-year جدید تعریف نشد.
- C10 برای TEXT و REAL expected tuple دقیق دارد؛ C11/C12/C14 نیز diagnosticهای مستقل و دقیق برای subcaseها دارند. BLOB/non-lossless serialization، duplicate key، truncation و query exception بدون partial result به ERROR ختم می‌شوند.
- Task 041 AC1 از 8 به 1 بسته شد؛ formal Task همچنان OPEN. Task Checklist و Master Packet به 1/8 به‌روزرسانی شدند.
- داشبورد وضعیت اکنون 14 DONE / 26 PARTIAL / 1 OPEN از 41 Task و امتیاز وزنی 65.85% (≈66%) است. Task 041 در ردیف معیارمحور 1/8 (12.5%) دارد.
- هیچ query implementation، SQL execution، test، CI یا Registry entry ساخته/اجرا نشد. هیچ operational DB/backup/snapshot/WAL/SHM یا owner data باز/تغییر داده نشد.
- F-01 تا F-04 در سطح قرارداد حل شده‌اند؛ F-05 باز است. G2 OPEN؛ Registry admission NOT APPROVED؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.


## DB-WL-198 — تثبیت نسخهٔ واحد DB-DES-068 و تحویل اولیهٔ synthetic harness (2026-12-21)

- به‌دلیل ناسازگاری شماره نسخه در draft.3، سند immutable جدید DB-DES-068 منتشر شد؛ query_version در تمام ارجاعات آن به‌صورت یکنواخت 1.0.0-draft.4 است و draftهای DB-DES-066/067 بدون تغییر به‌عنوان تاریخچه باقی ماندند.
- ماژول `src/preflight/market_fx_jalali_query.py` ایجاد شد. API عمومی بدون argument است؛ connection داخلی `:memory:` می‌سازد، schema/type را بررسی می‌کند، فقط SELECT ثابت اجرا می‌کند، از validator اصلی Jalali استفاده می‌کند و result را fail-closed می‌سازد.
- تست‌های مستقل C01–C14 در `src/tests/test_market_fx_jalali_query.py` اضافه شدند؛ شامل boundary/leap year، TEXT/REAL، schema blockers، exception/truncation/duplicate/BLOB، ordering، read-only authorizer و رد ورودی SQL/path/connection.
- CI workflow در `.github/workflows/tests.yml` یک focused step مستقل برای Task 041 اضافه کرد.
- این تغییرات هنوز runtime-verified نیستند؛ هیچ pytest محلی اجرا نشده و نتیجهٔ GitHub Actions هنوز باید بررسی شود. بنابراین فقط AC1 بسته است و Task همچنان OPEN با 1/8 AC می‌ماند.
- هیچ operational DB/backup/snapshot/WAL/SHM، فایل دیتابیس، migration یا داده‌ای باز یا تغییر داده نشد. فقط fixtureهای SQLite in-memory در کد/test تعریف شده‌اند.
- G2 OPEN؛ Registry admission NOT APPROVED؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.


## DB-WL-199 — تحویل implementation اولیه و نتیجهٔ CI نسخهٔ پیشین (2026-12-21)

- implementation اولیهٔ query با identity ثابت `stmt.market_fx_jalali_current_state.v1` و allowlist خصوصی `(query_id, query_version)` اضافه شد. API عمومی هیچ argumentی برای SQL، path یا connection نمی‌پذیرد؛ connection داخلی فقط `:memory:` است.
- ماژول تست C01–C14 و focused CI step ایجاد شد. بعد از اجرای اولیه، تست‌های external-file/attached-DB rejection و assertion روی private statement allowlist نیز افزوده شدند؛ query version به draft.4 همگام شد.
- GitHub Actions run **50762057644** روی commit workflow **b1b73d62af7c673afc97670b1d66eacb35a9c147** موفق بود: Task039 focused **14 passed / 0.17s**؛ Task040 focused **163 passed / 12.02s**؛ Task041 draft اولیه **22 passed / 0.06s**؛ full repository suite **2857 passed / 39.70s**.
- این run پیش از patchهای نهایی draft.4، allowlist، external-file/attached-connection tests و اصلاح test resource cleanup اجرا شده است؛ بنابراین فقط evidence مقدماتی است و برای بستن AC2–AC7 قابل استفاده نیست.
- پس از آن run، آخرین کد در commitهای `240818a125cdb55a16773f715169cb56586862e7`, `642117bdd8f250144ed5e5dc01c11b8e926e378f` و `2c8d613ed755b88ecc9d27d235545f7df1d34edf` اصلاح شد؛ workflow در `405fc5f7e3cfeebbf7df4ee120a5cc96eb6de32c` نیز به‌روزرسانی شد. برای این head، run تازه‌ای در دسترس نیست.
- Task 041 همچنان OPEN و 1/8 AC است؛ AC1 تنها معیار بسته‌شده است. AC2–AC7 تا اجرای تست روی آخرین commit و AC8 تا independent review باز می‌مانند.
- هیچ operational DB/backup/snapshot/WAL/SHM، migration یا داده‌ای باز یا تغییر داده نشد.
- G2 OPEN؛ Registry admission NOT APPROVED؛ Phase B NOT READY؛ historical-v9 v28 forward-upgrade HOLD.


## DB-WL-200 — هم‌ترازی Checklist با هشت AC رسمی Task 041 (2026-12-21)

- چک‌لیست Task 041 در `database/گزارش موج مربوط در `reports/waves/`` بازآرایی شد تا دقیقاً با 8 معیار رسمی Master Packet هم‌تراز باشد؛ comparator reconciliation زیر AC1/contract consolidation ادغام شد و focused CI/verification از runtime read-only proof جدا شد.
- وضعیت رسمی همچنان OPEN · 1/8 است. فقط قرارداد consolidated DB-DES-068 بسته شده؛ implementation، isolation، semantics، tests، read-only runtime proof، CI verification و independent review هنوز برای پذیرش نهایی evidence لازم دارند.
- هیچ کد یا دیتابیسی در این مرحله تغییر نکرد؛ هیچ operational DB/backup/WAL/SHM/snapshot باز نشد.

## DB-WL-201 — Task 041 owner verification and current CI reconciliation (2026-12-21)

- Owner-run on the updated local checkout: python -m pytest -q src/tests/test_market_fx_jalali_query.py — **25 passed in 0.60s**.
- Owner-run full suite: python -m pytest -q src/tests — **2861 passed in 119.22s**.
- Corrected the syntax error in src/preflight/market_fx_jalali_query.py (initialized table_results as an empty list); correction commit: 1cac72f002125c21faaca87ee5eb01a7adb69d50.
- GitHub Actions run **50762891684** on the exact correction commit completed successfully. Focused Task 041 step: **25 passed in 0.08s**; full repository suite: **2860 passed in 63.37s**. No pytest failures. Runner emitted a Node.js 20 deprecation warning for workflow actions.
- Reconcile AC2–AC7 as complete for the fixed synthetic-only implementation, expected-result tests, runtime read-only/isolation checks, and dedicated CI verification. Task 041 is now **OPEN · 7/8 AC**; AC8 independent review and DB-DES-060 admission reconciliation remains open.
- No operational database, backup, snapshot, WAL/SHM, owner data, migration, restore or Recovery was accessed or changed. G2 OPEN; Registry admission NOT APPROVED; Phase B NOT READY; historical-v9 v28 forward-upgrade HOLD.


## DB-WL-202 — Task 041 latest-head owner/CI verification and independent-review hardening (2026-12-21)

- Latest tested master commit: `fcd46fd665363b82c84567ccc0826f265554ff72`.
- Owner-reported local verification on that checkout: `python -m pytest -q src/tests/test_market_fx_jalali_query.py` — **26 passed in 0.49s**; `python -m pytest -q src/tests` — **2862 passed in 114.48s**. These are owner-provided results; the assistant did not run local tests.
- GitHub Actions run **50764915958** (job **156653147633**) checked out the exact same commit and completed successfully: Task 039 focused **14 passed in 0.10s**; Task 040 focused **163 passed in 12.18s**; Task 041 focused **26 passed in 0.06s**; full repository suite **2861 passed in 40.14s**. No pytest failures. Runner emitted Node.js 20 deprecation warnings for the workflow actions.
- Independent implementation review identified and fixed two gaps before this verification: (1) ordinary caller-created `:memory:` SQLite connections could pass the filename-only private-memory check; the implementation now requires the internal `_SyntheticConnection` factory type and has a regression proving rejection before query_only is enabled; (2) the query allowlist and nested fixed-SQL map were mutable; they are now wrapped in `MappingProxyType`, with regression assertions that mutation raises `TypeError`. Commits: `fde127b006b8baeb8b10426ba4c0172239a875dc`, `e84abe1d5f6d84cc76125cdf3fe44e7ad16594ad`, `c20a86bc05e008bbfb1cc1750585e97de6eaf2fb`, and latest `fcd46fd665363b82c84567ccc0826f265554ff72`.
- AC2–AC7 remain complete on the verified latest head; Task 041 remains **OPEN · 7/8 AC**. AC8 remains open: the exact DB-DES-060 admission package has not yet been located/reconciled, and the C14 distinction between the public no-argument API's Python-level argument rejection and the contract's BLOCKED result-envelope expectation still requires explicit disposition. Do not silently treat either issue as resolved.
- Owner local full-suite count (2862) differs by one from CI (2861); both runs passed. Preserve both exact counts; do not normalize or infer a cause without further evidence.
- No operational database, backup, snapshot, WAL/SHM, owner data, migration, restore or Recovery was accessed or changed. G2 OPEN; Registry admission NOT APPROVED; Phase B NOT READY; historical-v9 v28 forward-upgrade HOLD.


## DB-WL-203 — DB-DES-060 admission-package reconciliation review (2026-12-21)

- Located the exact governing artifact: `database/reports/DB_DES_060_G2_QUERY_REGISTRATION_ADMISSION_CONTRACT_2026-12-21.md`; reviewed its §4 list of 14 mandatory admission requirements against DB-DES-068 V1.2, `src/preflight/market_fx_jalali_query.py`, focused tests, and latest owner/CI evidence.
- Reconciliation: invariant identity, fixed implementation identity/allowlist, object/schema dependency checks, runtime read-only/isolation proof, zero-data-parameter contract, result envelope, SET_EQUALS comparator, fail-closed semantics, C01–C14 regression vectors, and query-version immutability are evidenced for the synthetic-only harness. DB-DES-068 is the normative expected-result matrix. The 26 focused tests and latest successful CI run provide execution evidence.
- Scope limitations remain explicit: DB-DES-068 is `SYNTHETIC_CURRENT_STATE` only. No historical cutoff, lineage-specific migration mapping, retroactivity decision, or legacy-row policy is established. Historical coverage requests remain INDETERMINATE; these missing requirements block operational Registry promotion and are not defects to paper over in a synthetic-only task.
- **Open C14 discrepancy:** DB-DES-068 C14 specifies a BLOCKED envelope for caller-supplied SQL/path/connection attempts. The public API has a zero-argument Python signature; extra args/kwargs are rejected by Python with TypeError before function entry. Tests prove pre-entry rejection and that no supplied connection is used, but do not produce the specified BLOCKED envelope. Fail-closed intent is met; exact result-envelope conformance is not. No equivalence is claimed.
- **Review independence:** this is an assistant-side cross-contract/source review, not a separate independent reviewer sign-off. AC8 explicitly requires independent review; that sign-off remains outstanding.
- Therefore Task 041 remains **OPEN · 7/8 AC**; AC8 is not closed. Registry admission NOT APPROVED; G2 OPEN; Phase B NOT READY; historical-v9 v28 forward-upgrade HOLD. No operational database, backup, snapshot, WAL/SHM, migration, restore, Recovery or owner data was accessed or changed.
- Latest owner-run results on commit `fcd46fd665363b82c84567ccc0826f265554ff72`: focused `26 passed in 0.49s`; full `src/tests` `2862 passed in 114.48s`. Latest CI run `50764915958` on the same commit: Task 041 `26 passed in 0.06s`; full suite `2861 passed in 40.14s`. Both passed; one-test count difference retained without inferred cause.

## DB-WL-204 — C14 BLOCKED-envelope conformance correction (2026-12-21)

- Reconciled the DB-DES-068 C14 mismatch at the public API boundary. Previously, Python rejected extra positional/keyword arguments with a pre-entry TypeError, so no query result envelope was returned.
- The public entry point now catches all caller-supplied positional/keyword attempts and returns the exact failure envelope: `status=BLOCKED`, `tables=[]`, `total_violations=0`. SQL/path/connection values are not opened, executed, forwarded, or used to create a connection.
- A private test-side classifier preserves the contract's diagnostic labels outside the result envelope. Regression coverage now asserts exact BLOCKED envelopes for SQL, path and connection attempts and proves a supplied connection remains untouched and writable.
- Implementation commit: `abd62883dff9aa682c0f543c47359c58d4238587`; test commit: `101e4edcabcbdd03e89b3e5ffeef97d5985d6bd7`.
- This is source/test delivery only. The new head has not yet been run locally or by GitHub Actions; focused and full test evidence is pending. Do not yet claim latest-head AC2–AC7 verification.
- C14 source-level discrepancy is addressed; Task 041 remains OPEN · 7/8 because AC8 still requires a separate independent reviewer sign-off. Registry admission NOT APPROVED; G2 OPEN; Phase B NOT READY; historical-v9 v28 forward-upgrade HOLD.
- No operational database, backup, snapshot, WAL/SHM, migration, restore, Recovery or owner data was accessed or changed.


## DB-WL-205 — Documentation authority and status reconciliation (2026-12-21)

- Updated `Master Packet §1.1`, `database/README.md` and `فهرست موج‌ها در همین Wave Plan` to establish a single document hierarchy and reflect the 41-Task dashboard, the current Task 041 gate, and the separate W0–W8 versus Task 039–041 scopes.
- Reconciled the Master Packet's top dashboard and criterion-progress row with its latest Task 041 record: 14 DONE / 26 PARTIAL / 1 OPEN; Task 041 OPEN · 7/8 AC. Corrected W1–W5 and W7–W8 descriptions to OPEN where member Task Outcomes/ACs remain incomplete; preserved W6 at 10/15 (66.7%) and W0 as the original inventory/control wave.
- Corrected the Checklist Register's baseline, which incorrectly said Task 041 was 1/8 despite its detailed 7/8 checklist. Explicitly retained the verification boundary: C14 correction commits `abd62883dff9aa682c0f543c47359c58d4238587` / `101e4edcabcbdd03e89b3e5ffeef97d5985d6bd7` still require focused/full tests and CI on the corrected head; prior passing results are tied to `fcd46fd665363b82c84567ccc0826f265554ff72` only.
- No Task identity, Outcome, AC, dependency, Wave allocation or formal Task status was changed. No new report, checklist or work log was created; the existing Work Log received this single consolidated entry.
- Verification boundary: documentation edits and read-back only. No tests, source code, migration, SQLite/operational database, backup, WAL/SHM, restore or Recovery operation was performed.


## DB-WL-206 — Wave plan and disposition reconciliation (2026-12-21)

- Updated `WAVE_EXECUTION_PLAN_V1.md` to distinguish the 41-Task project dashboard (14 DONE / 26 PARTIAL / 1 OPEN) from the original 38-Task W0–W8 allocation. Tasks 039–041 remain separately tracked and are not inserted into Wave denominators.
- Added the current W0–W8 disposition snapshot: W0/W1 CLOSED; W2–W5 and W7–W8 OPEN; W6 10/15 AC (66.7%).
- Clarified the W6/W7/W8 report state lines as OPEN where delivery or final owner evidence remains outstanding. No Task Outcome, AC, dependency, or formal Task status changed.
- Corrected stale status headers in the specialized W1 evidence reports: DB-TEST-001 now leads with Task 017 DONE / W1 CLOSED and marks intermediate run states as historical; DB-MIG-003 now identifies its PARTIAL label as the 2026-12-02 historical baseline and points to the current DONE disposition. The detailed audit history was preserved.
- Annotated the first BANK monthly sample review as the preliminary pass and linked its follow-up review as the more complete record for overlapping findings; both files remain because the first preserves the initial evidence trail. Similar-looking DB-DES-007 and DB-DES-027 pairs were inspected and retained because they have distinct contract/implementation and current-audit/lineage-inventory scopes.
- Preserved specialized audit/test reports because they contain distinct historical evidence; no report was deleted or archived. No tests, migrations, operational database, backup, WAL/SHM, restore, or Recovery operations were performed.


# Cycle 01 — archived history (preserved verbatim during consolidation)

# Database Work Log

**Role:** Rolling execution log for Database work performed by the assistant.  
**Authority:** Informational only. The Database Master Working Packet remains the sole official authority for Task status, acceptance, dependencies, and project progress.  
**Reset policy:** After a batch of work, reconcile supported changes into the Master Packet. Archive the reconciled log with a dated filename, then reset this file to a fresh cycle. Never discard unreconciled entries.

## Operating rules

- Record each meaningful Database operation in the same work cycle in which it occurs.
- Each entry identifies the date, Task ID(s), objective, files/areas changed or inspected, actual result, evidence source, unresolved issues, and whether baseline promotion is proposed.
- Distinguish assistant actions from owner-reported test results. Never imply that the assistant ran owner-side tests.
- Do not change official Task status or progress here.
- Do not duplicate long technical history; link to implementation notes and record the decision/result.
- A work-log entry is not acceptance evidence by itself.
- Do not inspect or alter operational databases, backups, snapshots, WAL/SHM files, or perform unauthorized Recovery/Phase B work.
- At reconciliation, only evidence-backed changes are copied into the Master Packet. Keep the archived log as an audit trail.

## Current cycle

### 2026-12-12 — Cycle start / task-design experiment

- **Task scope:** Database Master Packet task-structure review; pilot Task 038 (DB-IMPL-002).
- **Objective:** Test an outcome-first Task definition without modifying the authoritative Master Packet.
- **Actions:** Reviewed the baseline packet's authority rules, progress dashboard, task-management rules, and representative Task definitions. Identified operation-oriented and multi-domain Task patterns, alongside examples with clearer outcome boundaries.
- **Result:** Created the separate experimental design document `database/reports/DB_TASK_REDESIGN_EXPERIMENT_V1.md`. It proposes an Outcome + Acceptance Groups + Dependencies + Constraints + Evidence format and applies it to Task 038.
- **Baseline changes:** None. The authoritative Database Master Packet was not modified. No Task ID, status, acceptance criterion, or progress figure changed.
- **Test evidence:** Owner reported `136 passed in 6.23s` for the focused Parser/Schema/Resource-Boundary suite in the conversation. This is owner-reported evidence only; the assistant did not run tests. The result does not close any of Task 038's eight formal criteria.
- **Unresolved:** The pilot format has not yet been exercised through multiple implementation cycles. Need to evaluate prompt size, work-batch size, reporting overhead, and acceptance traceability before promoting the method.
- **Promotion:** Not proposed yet; experimental only.

### 2026-12-12 — DB-IMPL-002 / Task 038: Supervisor-interruption propagation regression

- **Batch:** DB-WORK-038-B02.
- **Outcome:** Ensure interruption at the parser boundary propagates to the supervising process and is never translated into an Artifact validation result.
- **Files inspected:** `src/preflight/recovery_artifacts.py` (parser exception boundaries), `src/tests/test_recovery_artifact_parser.py` (existing parser and resource tests), Task 038 G9 acceptance notes and §9.202 resource-profile decisions.
- **Finding:** The parser catches expected JSON/input exceptions but does not catch `BaseException`; therefore `KeyboardInterrupt` and `SystemExit` naturally propagate. This behavior was not explicitly protected by a regression test in the parser suite.
- **Change:** Added a parameterized synthetic regression that injects `KeyboardInterrupt` and `SystemExit` at `json.loads`, then verifies both single-artifact and bundle parser entry points propagate the interruption rather than returning a value or converting it to `ArtifactInputError`. No production code or G9 limit changed.
- **File changed:** `src/tests/test_recovery_artifact_parser.py` (commit `891d633337692007634676f73b29cc2082f57368`).
- **Tests:** Not run by the assistant. Owner should run the focused Parser/Schema/Resource-Boundary command after syncing.
- **Owner-reported baseline clarification:** The conversation's latest owner result is `136 passed in 6.23s`, after the §9.218 correction. The official Master Packet still cites the earlier `134 passed in 6.25s` (§9.216), so this discrepancy is not yet reconciled into the authoritative packet. The new interruption regression is not included in either reported result.
- **Unresolved:** This test proves Python-level interruption propagation at the parser boundary; it does not implement or prove an external process supervisor's timeout/memory enforcement. Those controls remain outside this module as specified by G9. Criterion 6 cannot be closed from this test alone.
- **Promotion:** No Master Packet change proposed in this operation. Task 038 remains OPEN, 0/8 formal criteria; no official status or progress changed.

### 2026-12-12 — DB-IMPL-002 / Task 038: Owner verification after interruption regression

- **Batch:** DB-WORK-038-B02 verification.
- **Objective:** Record the owner's focused test result after syncing the parser interruption regression.
- **Owner-reported result:** `138 passed in 6.89s`. This is reported by the owner in the conversation; the assistant did not run the tests.
- **Interpretation:** The focused Parser/Schema/Resource-Boundary suite passed with the two parameterized interruption cases included. The increase from the previously reported 136 to 138 is consistent with the two new parameter cases; this does not independently prove which exact test collection was run beyond the owner's stated result.
- **Unresolved:** External supervisor deadline/memory enforcement remains unproven by the parser regression. Other Task 038 acceptance groups and semantic registry dependencies remain open. This result alone does not close any formal criterion or justify changing Task 038's status.
- **Promotion:** No Master Packet update proposed in this entry; retain the owner result for the next evidence reconciliation.

### 2026-12-12 — DB-IMPL-002 / Task 038: Production G9 resource-boundary matrix

- **Batch:** DB-WORK-038-B03.
- **Outcome:** Replace the remaining reliance on reduced-profile boundary tests with synthetic tests at the adopted production G9 constants.
- **Contract reviewed:** DB-DES-048 §§3.2–3.4 and the adopted G9 decision in §9; implementation note §20 now records the new evidence boundary.
- **Finding:** Existing tests exercised most enforcement branches by monkeypatching smaller profile values. The implementation note explicitly identified the absence of a complete production-limit max−1/max/max+1 matrix. The exact G9 dimensions are per-artifact bytes, aggregate bundle bytes, per-artifact canonical bytes, depth, per-artifact and bundle nodes, direct/aggregate array items, direct/aggregate object members, and UTF-8 string bytes.
- **Changes:** Added production-sized synthetic boundary tests for all listed dimensions. The aggregate bundle byte test uses three individually compliant artifacts for the bundle max+1 case. The bundle node test now checks exact aggregate totals 499,999 / 500,000 / 500,001. Canonical-output cases are constructed from bounded 1 MiB keys to reach the 20 MiB boundary without breaching other profile constraints. Every rejection asserts the relevant stable diagnostic ID.
- **Files changed:**
  - `src/tests/test_recovery_artifact_resource_boundaries_v1.py` — commits `3dac8d510ecbd1fcdb52e4e2ddebce049cd09fdf` and `6be51c3d38be1cf95034a6a78560e4a6334602d7`.
  - `database/reports/DB_IMPL_002_MILESTONE_A_IMPLEMENTATION_NOTE_V1.md` — commit `a57663e93e3fdadb9f725997c4d9d0ad36389032`, §20.
- **Tests:** Not run by the assistant. The owner's prior `138 passed in 6.89s` predates these additions and does not verify them. The focused Parser/Schema/Resource-Boundary command is recorded in implementation note §20.
- **Operational impact:** No production code or resource limit changed; all fixtures are synthetic/in-memory. No operational DB, backup, snapshot, filesystem, SQL, ORM, migration, Runner, Phase B, or Recovery action was performed.
- **Unresolved:** Owner execution is required. External supervisor deadline/memory-ceiling enforcement and telemetry remain outside this deterministic core and unproven. Passing this matrix alone cannot close G9 or Task 038.
- **Promotion:** No Master Packet update or formal criterion closure proposed before owner verification.

### 2026-12-12 — DB-IMPL-002 / Task 038: Owner verification of production G9 matrix

- **Batch:** DB-WORK-038-B03 verification.
- **Owner-reported result:** `170 passed in 19.97s` for the focused Parser/Schema/Resource-Boundary suite. The owner supplied this result after syncing the production-size G9 matrix; the assistant did not execute the tests.
- **Interpretation:** This verifies the newly authored production-profile boundary vectors together with the existing focused suite, subject to the owner's stated command. Compared with the previous 138-pass result, the collection now reports 32 additional passing cases; no failed tests were reported.
- **Scope:** Evidence is limited to deterministic in-process parser/resource-boundary behavior. It does not establish external supervisor deadline enforcement, process memory ceilings, supervisor telemetry, semantic registry closure, or the remaining Task 038 acceptance groups.
- **Promotion:** Preserve as owner-reported evidence for later reconciliation. Do not change Task 038's official status or close G9 solely from this run; no Master Packet update is made in this entry.

### 2026-12-12 — DB-IMPL-002 / Task 038: G9 contract-to-test review after owner pass

- **Batch:** DB-WORK-038-B04.
- **Owner verification:** `170 passed in 19.97s` was reported for the focused Parser/Schema/Resource-Boundary suite and is recorded above. The assistant did not run tests.
- **Review performed:** Compared DB-DES-048 §§3.2–3.4 with the production-profile constants in `src/preflight/recovery_artifacts.py` and the new production boundary vectors. Confirmed the test matrix now covers every numeric dimension in §3.2: per-artifact and aggregate raw bytes; per-artifact canonical bytes; depth; per-artifact and aggregate bundle nodes; direct and per-artifact aggregate array items; direct and per-artifact aggregate object members; and UTF-8 bytes per decoded string/key. Inclusive max boundaries and the corresponding stable diagnostic IDs are asserted.
- **Important interpretation:** DB-DES-048 §3.3 deliberately places wall-clock deadline and memory ceiling outside the deterministic core. No such control should be fabricated inside the parser. Deployment supervisor policy and its termination telemetry remain separate evidence requirements; they cannot be established by this unit-test suite.
- **Counting-convention resolution:** The adopted profile defines the limit as JSON *value* nodes. A JSON object member name is a property-name string, not a value node; it is independently subject to the 1 MiB UTF-8 string/key limit. Therefore the implementation's value-node counter correctly counts each object/array/value exactly once and validates keys separately. No change is required.
- **Files inspected:** DB-DES-048 decision packet; `src/preflight/recovery_artifacts.py`; `src/tests/test_recovery_artifact_resource_boundaries_v1.py`.
- **Promotion:** No Master Packet update proposed in this pass. Task 038 remains OPEN, 0/8. No production code, operational DB, backup, snapshot, filesystem, SQL, ORM, migration, Runner, Phase B, or Recovery operation was performed.

### 2026-12-12 — DB-IMPL-002 / Task 038: G8/G9 validator-path integration review

- **Batch:** DB-WORK-038-B05.
- **Objective:** Determine whether the adopted G8 composite digests and DB-DES-035 envelope digest are exercised through a single raw-input validation path under the G9 resource profile, or only through independent helpers.
- **Files inspected:** `src/preflight/recovery_artifacts.py`, `src/preflight/recovery_artifact_schemas_v1.py`, `src/tests/test_recovery_artifact_parser.py`, `src/tests/test_recovery_artifact_schemas_v1.py`.
- **Confirmed behavior:** `parse_artifact_bundle` enforces per-artifact and aggregate raw-byte limits, parses/canonicalizes each artifact, and enforces aggregate bundle value-node count. `validate_artifact_envelope` verifies the closed-world envelope and DB-DES-035 digest. `validate_report_manifest_binding` verifies Report→Manifest identity/version/artifact/digest references. `validate_authorization_artifact_binding` validates the three envelopes, invokes local closed-world payload validators, then computes and compares the complete ordered operations array, complete ordered postconditions array, and complete `backup_restore` object composite digests.
- **Integration gap:** There is no single public orchestration function in the inspected modules that accepts raw named artifact bytes/text, parses the bundle under G9, selects the required artifact roles, and then invokes the envelope/schema/cross-artifact checks in a fixed mandatory sequence. The schema/binding APIs accept already-materialized `Mapping` objects, so callers can bypass the raw-input G9 parsing boundary if they call those APIs directly. Current binding tests use synthetic in-memory mappings and do not prove a raw-bytes-to-binding path.
- **Security interpretation:** This is an API/orchestration coverage gap, not evidence that the digest calculations themselves are wrong. Do not claim full G8/G9 integration or Task 038 completion. Any orchestration must preserve the current fail-closed result: registry-dependent components remain unsupported; a structural binding match is not full Artifact VALID, approver authentication, authorization, or Recovery permission.
- **Changes:** No production code or tests changed in this review. No operational DB, backup, snapshot, filesystem, SQL, ORM, migration, Runner, Phase B, or Recovery operation was performed.
- **Next action:** Inspect the approved Task 038/DB-DES contracts and implementation note for an existing prescribed bundle-role/API contract. If none exists, define the smallest internal orchestration boundary consistent with those contracts before implementation; do not invent artifact-role names, return statuses, or trust semantics.
- **Tests:** No tests run by the assistant. The latest owner-reported result remains `170 passed in 19.97s`; it does not cover this integration gap.
- **Promotion:** No Master Packet change proposed. Task 038 remains OPEN, 0/8 formal criteria; no official status or progress changed.

### 2026-12-12 — DB-IMPL-002 / Task 038: Raw bundle orchestration boundary

- **Batch:** DB-WORK-038-B06.
- **Contract check:** Reviewed Master Packet §9.202 and Task 038 criteria, the prior §9.211 Report→Manifest increment, §9.214 Authorization binding increment, and implementation note sections describing parser/schema/binding boundaries. The approved scope requires Artifact-only structural binding and G9 bounded input, but the inspected materials do not prescribe a public function signature or raw bundle role-key convention. Artifact types themselves are explicit in the existing schema contract.
- **Decision:** Add a narrow supported entry point that accepts the existing named in-memory mapping of raw bytes/text, parses it through `parse_artifact_bundle` first, identifies exactly one each of the three already-defined `artifact_type` values, then invokes the existing Authorization→Report/Manifest structural-binding path. Do not invent a new trust status or claim that lower-level Mapping APIs are technically inaccessible; document that callers choosing those lower-level APIs remain responsible for their own input boundary.
- **Implementation:** Added `validate_artifact_bundle(raw_artifacts)` to `src/preflight/recovery_artifact_schemas_v1.py`. It rejects non-object roots, unsupported artifact types, duplicate artifact types, and missing required artifact types; then delegates to the existing binding verifier. Its only successful result is the existing `STRUCTURAL_AUTHORIZATION_BINDING_MATCH`. It does not return full `VALID`, authenticate an approver, evaluate expiry, or authorize Recovery. The raw bundle parse enforces the frozen G9 profile before schema/binding work.
- **Tests added:** Four synthetic integration tests in `src/tests/test_recovery_artifact_schemas_v1.py`: successful raw-text bundle path; stale envelope digest rejected before binding; missing Authorization rejected; duplicate Manifest type rejected.
- **Files changed:** `src/preflight/recovery_artifact_schemas_v1.py` (commits `836cbe5312dd7bd9706c477e82761d79e092c4fb` and `69599d901ff795186ab807d5d143c23e1cc4dc2b`); `src/tests/test_recovery_artifact_schemas_v1.py` (commit `f20f76b0bea123e6c01754ecf885b159c0fbb527`).
- **Verification:** Both changed files were fetched back from GitHub and their resulting contents inspected. No tests were run by the assistant. Owner verification is required after sync.
- **Remaining limitations:** The lower-level Mapping validators remain callable and are intentionally retained for focused tests/internal use; the new function is the supported raw-input route, not a language-enforced prohibition on bypass. Semantic registries remain unavailable and fail-closed. The new integration tests do not replace the full V01–V14 traceability review or external supervisor evidence.
- **Promotion:** No Master Packet update proposed before owner verification. Task 038 remains OPEN, 0/8 formal criteria; no official status or progress changed.

### 2026-12-12 — Owner verification: raw bundle orchestration

- **Batch:** DB-WORK-038-B06 verification.
- **Owner-reported command:** `python -m pytest -q src/tests/test_recovery_artifact_parser.py src/tests/test_recovery_artifact_schemas_v1.py src/tests/test_recovery_artifact_resource_boundaries_v1.py` (owner reports running the focused three-suite command after syncing).
- **Owner-reported result:** **174 passed in 19.71s**.
- **Interpretation:** This verifies the current Parser/Schema/Resource-Boundary suite, including the four newly added raw-bundle orchestration tests, in the owner's synced working copy. The assistant did not run the tests. The result is not, by itself, sufficient to close any of the eight end-to-end Task 038 criteria.
- **Promotion:** No Master Packet update yet. Task 038 remains OPEN, 0/8 formal criteria pending criterion-by-criterion evidence reconciliation.

### 2026-12-12 — Task 038 V01–V14 traceability gap review and targeted vectors

- **Batch:** DB-WORK-038-B07.
- **Sources reviewed:** DB-DES-038 §§9–10 and Amendment 1 §§14.3–14.5; DB-DES-036 §8 V01–V14; current Parser, Schema and Resource-Boundary test inventories.
- **Coverage disposition:** V04–V06 have direct parser tests; V08/V09 have explicit closed-world and digest-mutation tests; V11 has Report→Manifest stale-reference/digest regressions; V12 has Authorization binding mismatch/fail-closed regressions; V13 has non-Z/invalid UTC timestamp rejection. V01 cannot be a positive full-VALID fixture while semantic registries remain unavailable; current Manifest structural fixture correctly fails closed. V02 and V03 have structural binding coverage but are not full authorization acceptance. V07 was enforced in production code but lacked a direct unknown-schema-version regression. V10 had composite-prefix terminal-LF vectors but lacked a direct envelope wrong-artifact-domain regression. V14 was enforced for the explicitly source-defined expected-inventory sort key, but lacked a direct regression for that exact collection.
- **Targeted tests added:** (1) V07 parameterized negative test for unsupported artifact type and schema version; (2) V10 negative test supplying a Manifest digest generated with the Report domain prefix and expecting `DIGEST_MISMATCH`; (3) V14 negative test for expected-inventory descriptors not sorted by the exact source-defined `(object_type, object_name)` key.
- **Files changed:** `src/tests/test_recovery_artifact_parser.py` (commit `c4fa6e3c6527a12c2885552ddbec058c5263d112`); `src/tests/test_recovery_artifact_schemas_v1.py` (commit `6e44060ce25ba8b11d81ceb073961c03081e2945`).
- **Verification:** Both changed files were fetched back and the new test definitions inspected. No tests were run by the assistant. Owner verification is pending.
- **Important boundary:** This is targeted traceability improvement, not completion of V01–V14 as a whole. V01 positive full-valid acceptance, expiry semantics, complete nested-schema support, external supervisor evidence, and any V12 fields not explicitly typed by the adopted source remain blocked/unsupported. No generic sorting was introduced; only the exact source-defined expected-inventory sort key is tested.
- **Promotion:** No Master Packet status/progress change. Task 038 remains OPEN, 0/8 formal criteria pending full traceability and owner verification.


### 2026-12-12 — Owner verification: V07/V10/V14 targeted traceability regressions

- **Batch:** DB-WORK-038-B07 verification.
- **Owner-reported result:** **178 passed in 20.58s** for the focused Parser/Schema/Resource-Boundary suite after syncing the B07 additions.
- **Interpretation:** The result verifies the current focused test collection, including the two V07 parameter cases, the V10 wrong-domain-prefix regression, and the V14 expected-inventory ordering regression, subject to the owner's stated command. The assistant did not run tests.
- **Scope limitation:** Passing targeted vectors strengthens V07/V10/V14 traceability but does not establish complete V01–V14 acceptance. V01 full-VALID positive acceptance remains blocked by unavailable semantic registries; V02/V03 remain structural rather than full authorization acceptance; external supervisor deadline/memory evidence and other unsupported semantics remain open.
- **Promotion:** Preserve as owner-reported evidence for later reconciliation. No Master Packet change and no formal criterion closure proposed. Task 038 remains OPEN, 0/8; official progress unchanged.


### 2026-12-12 — DB-IMPL-002 criteria 2/7/8 traceability review

- **Batch:** DB-WORK-038-B08.
- **Owner-reported verification:** Owner reported **178 passed in 20.58s** for the focused Parser/Schema/Resource-Boundary suites after syncing the B07 V07/V10/V14 additions. This is owner-reported; the assistant did not run tests.
- **Review objective:** Consolidate the current evidence for formal Task 038 criteria 2 (closed-world typed schemas), 7 (cross-artifact binding/fail-closed/V01–V14), and 8 (negative/regression fixtures and implementation documentation).
- **Sources inspected:** Official Master Packet §9.202 Task 038 criteria; experimental outcome-first Task 038 definition (non-authoritative); src/preflight/recovery_artifact_schemas_v1.py; focused schema test inventory; implementation note; prior B07 V01–V14 review and current work-log evidence.
- **Findings — criterion 2:** Exact-member helpers and dedicated Manifest/Report/Authorization validators implement substantial closed-world structural checks; nested canonical object definitions and typed JSON values are shape-checked. Unknown/missing member regressions exist. However, this pass did not independently retrieve and line-compare the complete authoritative DB-DES-039 Amendment 2 text against every validator branch. Registry-dependent canonicalization, invariants, variance allowlists, identity and capability membership remain unsupported and fail closed. Criterion 2 remains PARTIAL/open.
- **Findings — criterion 7:** Report→Manifest binding, Authorization→Report/Manifest binding and the raw bounded-bundle entry point are present. Success is limited to STRUCTURAL_AUTHORIZATION_BINDING_MATCH, never VALID or authorization. V01 full-VALID remains blocked by unavailable registries; V02/V03 are structural only; trusted identity/expiry and unsupported variance semantics remain blocked. V07/V10/V14 direct negative regressions have now been owner-run in the 178-pass suite. Criterion 7 remains PARTIAL/open.
- **Findings — criterion 8:** Implementation note, owner command and synthetic parser/schema/resource/binding tests are documented. The 178-pass owner result verifies the focused collection as reported, but does not prove every mandatory contract fixture, external supervisor enforcement/telemetry, or full V01–V14 acceptance. Criterion 8 remains PARTIAL/open.
- **Artifact created:** database/reports/DB_IMPL_002_CRITERIA_2_7_8_TRACEABILITY_REVIEW_V1.md (commit ab5773184cd821a56254af7cd4c4d986cc648b69).
- **Baseline impact:** None. No Master Packet status/progress/acceptance changed. Task 038 remains OPEN, 0/8. The experimental task-design document remains non-authoritative.
- **Next bounded outcome:** Retrieve and compare the authoritative DB-DES-039 Amendment 2 source clause-by-clause against the three payload validators, then produce one consolidated correction/regression batch for actual mismatches and a complete criterion-8 fixture index. Do not weaken fail-closed behavior to create artificial positive acceptance.
- **Safety boundary:** No operational DB, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, Runner, Phase B, Final Authorization or Recovery operation was performed.
- **Promotion:** No Master Packet update proposed in this pass; retain this evidence for deliberate reconciliation only.


### 2026-12-12 — DB-WORK-038-B09: Amendment 2 structural gap correction batch

- **Source reconciliation:** Retrieved the authoritative current DB-DES-039 supplement (`database/reports/DB_DES_039_RECOVERY_ARTIFACT_V1_SCHEMA_SUPPLEMENT.md`, blob SHA `030ec07d010cad9acac2cb3889dcbc0509b48efd`) and reviewed Amendment 2 §§14.1–14.10 against the current validator and the Master Packet's prior implementation evidence §§9.205–9.214. This corrected the B08 review's overly broad statement that the complete Amendment 2 comparison had not previously been carried out: the packet records earlier direct comparison and several subsequent implementation batches.
- **Confirmed prior implementation:** Backup-set validation, raw/parsed history invariants, structural error accumulation, canonical object-type shapes, table-constraint cross references, index raw metadata consistency, Report→Manifest binding and Authorization→Report/Manifest binding are already present. These were not redundantly reimplemented.
- **Gap 1 fixed:** Variance `field_path` now must consist of dot-separated identifier segments before the separate G4 allowlist gate. No array index, wildcard, pointer or dynamic path grammar was introduced.
- **Gap 2 fixed:** `observed_inventory.raw_capture.raw_capture_sha256` is now recomputed against RFC8785/JCS bytes of `canonical_json`; mismatch returns `DIGEST_MISMATCH`. The nested and outer capture-complete flags must agree.
- **Gap 3 fixed:** Manifest `data_invariants[]` now receives exact closed-world field/type validation, unique invariant IDs, read_only=true, typed parameters/expected result, comparator and tolerance constraints before the G2 registry gate. Report data result IDs are unique. Cross-artifact binding now requires Report object result pairs to cover exactly the union of Manifest expected descriptors and Report observed objects, and requires Report data-invariant results to bind one-to-one to Manifest invariant IDs and query identity/version.
- **Additional correction:** Report object-result `object_type` now uses the defined seven-value SQLite taxonomy rather than accepting any non-empty string.
- **Code:** `src/preflight/recovery_artifact_schemas_v1.py`, commit `5db5852fbeebfb63ec139a2826f32611690f642f`, verified blob SHA `2e78a867b401f79e4fa20d64ebcf559316511a43`.
- **Tests:** `src/tests/test_recovery_artifact_schemas_v1.py`, commit `43e5f5811b322b2a012e9e867007560716cf31c0`, verified blob SHA `ccf8e2577b0dfb59c88c7b9c09f11fc6d3015887`. Added 3 pytest cases: invalid variance field-path grammar, raw-capture JCS digest mismatch, and missing expected object result. Existing synthetic Report fixture now computes its actual raw-capture digest.
- **Expected owner test delta:** The previously reported 178-case focused suite should gain 3 cases, yielding 181 if all pass. This is a prediction only; the new code/tests have not been run by the assistant or owner yet.
- **Remaining limitations:** G1/G2/G3/G4/G5/G6/G7/G10 registries/trust/time semantics remain unavailable; schema structural validation does not authorize or return VALID. G8/G9 constraints and external supervisor evidence remain separate criteria. No positive semantic acceptance was manufactured.
- **Baseline impact:** Master Packet untouched; Task 038 remains OPEN, 0/8. This log is informational evidence only.
- **Safety boundary:** Synthetic in-memory fixtures only. No operational DB, backup, snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, Runner, Phase B, Final Authorization or Recovery operation.


### 2026-12-12 — Owner verification: Amendment 2 structural gap corrections

- **Batch:** DB-WORK-038-B09 verification.
- **Owner-reported command:** Focused Parser/Schema/Resource-Boundary suite (the same three-suite command recorded in the preceding verification entries).
- **Owner-reported result:** **181 passed in 20.54s**.
- **Interpretation:** The owner reports a clean pass after syncing B09. The increase from 178 to 181 matches the three added regression cases for variance field-path grammar, raw-capture JCS digest mismatch, and missing expected object-result coverage. This is owner-reported evidence; the assistant did not run the tests.
- **Evidence boundary:** This pass verifies the focused collection as reported. It does not, by itself, establish full Amendment 2 acceptance, semantic Registry closure, external supervisor deadline/memory enforcement or telemetry, full V01–V14 acceptance, or completion of any formal Task 038 criterion.
- **Next outcome:** Build a consolidated criterion-8 contract-to-test index: map each applicable mandatory structural requirement and V01–V14 scenario to exact test names, distinguish directly exercised behavior from indirect/code-only coverage, and list blocked/unimplemented semantics explicitly. Use that index to assess whether criterion 8 can be closed independently; do not infer closure from the aggregate pass count.
- **Baseline impact:** No Master Packet update or formal criterion closure in this entry. Task 038 remains OPEN, 0/8; official status and progress remain unchanged.
- **Promotion:** Retain this owner-reported result for the next deliberate evidence reconciliation.


### 2026-12-12 — DB-WORK-038-B11: Criterion 8 contract-to-test traceability matrix

- **Outcome:** Created `database/reports/DB_IMPL_002_CRITERION_8_CONTRACT_TO_TEST_MATRIX_V1.md`, a non-authoritative evidence index mapping mandatory parser/envelope, G8, G9, schema/binding requirements and all V01–V14 scenarios to exact current test function names.
- **Coverage classification:** Each row distinguishes direct coverage, indirect coverage, blocked positive acceptance, and requirements for which no acceptable fixture was identified. The matrix separately lists the three focused test modules, implementation note, exact owner command, and the latest owner-reported **181 passed in 20.54s** result.
- **Key findings:** Direct regressions exist for V04–V14 in the applicable structural/parser scope; V01 positive full-VALID acceptance remains intentionally blocked by missing semantic registries; V02/V03 are structural-only; G9 core boundaries have production-size vectors, while external supervisor deadline/memory enforcement and telemetry are not evidenced by the focused modules. The interruption test verifies propagation, not supervisor integration.
- **Criterion 8 disposition:** Retain PARTIAL / not formally accepted pending an explicit decision whether supervisor integration evidence is a mandatory criterion-8 fixture or a separate G9 dependency, plus final criterion-level reconciliation. The matrix does not certify exhaustive Amendment 2 clause-to-code conformance.
- **Files:** Added the matrix only; no source code, test code, implementation note, or official Master Packet changed in this batch.
- **Verification:** Fetched back the current source/test inventory and the new matrix was created successfully. No tests were run by the assistant. The 181-pass result is owner-reported and remains limited to the exact focused command.
- **Baseline:** Task 038 remains OPEN, 0/8 formal criteria. No Master Packet status/progress update. No operational DB, backup/snapshot, WAL/SHM, filesystem discovery, SQL, ORM, migration, Runner, Phase B, Final Authorization, or Recovery operation.


### 2026-12-12 — DB-WORK-038-B12: Criterion 8 acceptance-boundary correction

- **Review correction:** Re-read the exact formal wording of Task 038 criterion 8 in Master Packet §9.202. Its deliverables are negative/regression fixtures, implementation documentation, explicit limitations, and the exact owner test command. External supervisor deadline/memory enforcement and interruption telemetry are G9/supervisor obligations, notably criterion 6; they are not stated as criterion-8 deliverables.
- **Disposition refined:** The B11 matrix's initial recommendation to retain criterion 8 PARTIAL solely pending supervisor evidence was too restrictive. With the current direct test-name mapping, implementation note, limitations, exact command, and owner-reported 181-pass run, criterion 8 is now **EVIDENCE-COMPLETE / RECOMMENDED FOR FORMAL CLOSURE** independently.
- **V01/V02/V03 boundary:** V01 positive full-VALID remains correctly blocked by missing semantic registries, while its negative fail-closed behavior is tested and documented. V02/V03 are direct structural-binding fixtures only, consistent with Milestone A; neither is misrepresented as full semantic acceptance or authenticated authorization.
- **Matrix revised:** `database/reports/DB_IMPL_002_CRITERION_8_CONTRACT_TO_TEST_MATRIX_V1.md` now recommends closing criterion 8 only, while retaining supervisor evidence under criterion 6 and all semantic/authorization limitations separately.
- **Formal status:** No Master Packet update in this batch. Task 038 remains officially OPEN, 0/8 until the deliberate official reconciliation is performed. This entry is a technical recommendation, not a status change.


## DB-WL-207 — Consolidate database documentation into three control files (2026-12-21)

- **Outcome:** Establish the agreed three-file control structure: Master Packet, Wave Execution Plan and Work Log at `database/`; keep the nine living Wave Reports under `database/reports/waves/`.
- **Consolidation:** Current State and formal Task checklists are reconciled into the Master Packet and existing Wave Reports; the governing execution protocol, wave index/progress rules and navigation guidance are absorbed into the Wave Execution Plan. Task 013's former standalone execution prompt is being reconciled into W1 evidence.
- **History:** Cycle 01 archive is appended verbatim above so no execution history is lost when the separate archive file is removed.
- **Boundary:** This is documentation-only. No source code, tests, migration, operational database or owner data changed.
- **Cleanup:** Delete each former control/report file only after destination readback and reference reconciliation; preserve actual data dictionaries and source evidence until code/use references are checked.


# Legacy Task Checklist Register snapshot — absorbed 2026-12-21

The following is retained as a historical source snapshot only. It is not a live register and does not supersede current Task Outcomes/AC/status in the Master Packet or current operational checklists/evidence in the Wave Reports. The standalone register is being retired to prevent a second checklist authority.

# Task Checklist Register — Database Configuration (V1)

**Authority:** This is a traceability/checklist index. The Master Packet remains the only formal Task status and acceptance register. Checklists below summarize the current Master Packet scope and must be reconciled against the exact AC text before each Wave Contract is frozen.

**Baseline:** Master Packet reconciled on 2026-12-21. It declares 41 Tasks: 14 DONE / 26 PARTIAL / 1 OPEN. W1 is CLOSED under Master Packet §9.257; Tasks 013 and 017 are DONE. Task 041 / DB-IMPL-005 is OPEN (7/8 AC); AC8 remains open for independent reviewer sign-off and final admission reconciliation. The C14 BLOCKED-envelope correction (implementation `abd62883dff9aa682c0f543c47359c58d4238587`, test `101e4edcabcbdd03e89b3e5ffeef97d5985d6bd7`) is committed but requires fresh focused/full tests and CI on that corrected head; previous passing results belong to commit `fcd46fd665363b82c84567ccc0826f265554ff72` and must not be attributed to the new head. Task 039 = DB-IMPL-004 is DONE (8/8 AC); Task 040 = DB-TEST-001 is DONE (4/4 AC; Master Packet §9.340–§9.341). Tasks 036 and 037 remain PARTIAL. DB-DES-036/037 remain design-document identifiers and are not used as task definitions.

## Common control checklist — applies to every Task

- [ ] Confirm immutable Task ID, title and formal status against Master Packet.
- [ ] Copy the current Outcome and every existing AC verbatim into the Wave Contract.
- [ ] Map each AC to observable evidence and an explicit verification method.
- [ ] Confirm genuine dependencies, shared resources and owner-only inputs.
- [ ] Before delivery, freeze the full AC traceability matrix: `Task / AC → Source or Contract → Required Change → Test → Evidence → Closure Rule`; mark NOT READY / NOT BASELINED and do not launch if any design input is missing.
- [ ] Identify one consolidated owner-run final verification command and every owner-only action, environment/input, expected output, threshold and criterion it verifies.
- [ ] Freeze in-scope/out-of-scope boundaries and safety constraints.
- [ ] Deliver the complete in-scope result in one comprehensive agent batch and review the full diff.
- [ ] Obtain owner-run test/acceptance output where required; record exact command and result.
- [ ] If owner verification fails, map every failure to an AC and allow at most one consolidated corrective prompt for all actionable items.
- [ ] Reconcile each AC, update this checklist and the relevant Wave Report.
- [ ] Update formal status only in the Master Packet when closure evidence is sufficient.

## Task-specific checklists

### Task 001 — DB-AUD-001 — Schema and database-path inventory
**Formal status:** PARTIAL · **Wave:** W2
- [x] Initial ORM/schema and migration inventory; selected downstream consumer review recorded.
- [x] Reused existing Packages A/B and final consolidation decision; retained formal PARTIAL status.
- [x] Updated Package A/B and final consolidation to the current registered clean v1–v22 / historical-v9 v1–v23 endpoints; corrected Migration10/11 vs Migration12/13 Jalali enforcement attribution. Older endpoint references in historical report sections are superseded by the dated current-source reconciliation.
- [x] Reconciled current Task013 F-02 six-case direct-SQL matrix, F-03 defaults parity and F-04 Jalali tests across the supported schema fixtures.
- [x] Obtain owner-run result for the expanded Task 001 parity/lineage matrix: W2 Part 1 passed **116 tests, 0 failed** across six schema/lineage/architecture modules (2026-12-15), including all four parity/lineage overlap modules. Historical result remains scoped to its exact six-module revision.
- [x] Reconcile the current migration registry endpoints: clean v1–v26; historical-v9 v1–v27 (continuation v10–v27). The FK retrofit remains clean v20 / historical-v9 v21; seed-history is clean v21 / historical-v9 v22; manual-share audit is clean v22 / historical-v9 v23; Feed Profile, Market CSV, Market correction and application authentication advance the endpoints through v26/v27. See the 2026-12-18 endpoint refresh in WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence.
- [x] Supersede the pending updated W2 Part 1 request with the owner-reported repository-wide run on 2026-12-18: `python -m pytest -q` — **2768 passed in 102.05s**. This includes the then-current test suite; no separate partition timing or tested SHA is inferred, and no duplicate partition rerun is requested.
- [x] Complete the five current-source entity-level ORM ↔ DDL ↔ lineage crosswalk segments; see WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence.
- [x] Add disposable SQLite structural parity tests for Base.metadata and current migration lineages in `src/tests/test_task001_compiled_metadata_parity.py`; current fixture endpoints are clean-v26 and historical-v9-v27. Owner runtime verification of these newest endpoints remains pending.
- [x] Historical owner-run normalized ORM-to-physical comparator on disposable clean-v22 and historical-v9-v23 fixtures: 5 passed in 2.35s; both audit difference arrays were empty (owner-reported `temp.md`, 2026-12-18; tested SHA not supplied). This is not runtime verification of the now-current v26/v27 endpoints. Trigger/view policy remains separately inventoried.
- [x] Reconcile the current static in-repository Market/FX/Share/Forecast caller inventory and desktop entrypoint wiring; checked-in desktop shell exposes Company, Fiscal Calendar and Share History only, while ingestion APIs remain package callables. [ ] Obtain owner confirmation for separate CLI/scheduler/external host/deployed downstream callers (or explicit out-of-scope confirmation); static repository search cannot prove their absence.
- [x] Record owner-supplied read-only inventory for the declared local SQLite database. [ ] Resolve only remaining live-process connection identity/additional deployment scope; do not repeat the same local inventory request.
- [x] Reconcile W1 owner-verified F-01/F-02/F-03 corrections and final 198-pass suite as evidence for the relevant migration/constraint controls. [ ] Map remaining evidence to the authoritative Task 001 Outcome/AC source and reconcile all original ACs.
- [x] Owner-run current focused normalized ORM↔physical comparator against disposable clean-v26 and historical-v9-v27 fixtures: **5 passed in 2.72s**; both `ORM_DDL_AUDIT` summaries report `differences: []`. Each lineage emitted 121 triggers / 0 views; the two normalized trigger/view inventories are exactly equal. Owner output is in `temp.md` (2026-12-18); tested SHA not supplied.

### Task 002 — DB-AUD-002 — FinancialPeriod and Report/Period audit
**Formal status:** PARTIAL · **Wave:** W3
- [x] Logical multi-period contract evidence exists in DB-DES-003.
- [x] Revalidated current split: legacy FinancialPeriod/Report still use one Gregorian Report period; canonical Excel path assigns a Jalali period per CanonicalFinancialFact through explicit evidence-backed coordinate groups.
- [x] Identified direct-SQL gap: CanonicalFinancialPeriod CHECKs do not enforce month-specific Jalali day/leap validity; application writer validates but does not prove schema enforcement.
- [x] Reconciled owner-reported W3 regression partitions: 104 + 93 + 385 = 582 passed, 0 failed across the 18 contracted modules; exact commands/durations and isolation limits are in WAVE_W3_REPORT.md. Revision SHA was not supplied.
- [x] Complete the in-repository static crosswalk of located period consumers, DTOs, adapters and contracted tests; dynamic/external deployment reachability is explicitly bounded in the W3 report.
- [x] Reconcile Report primary-period metadata with Fact-level period ownership against the settled owner decision: optional descriptive metadata; each Fact owns its actual period.
- [ ] Determine operational fiscal-calendar and existing-data evidence with owner input.
- [ ] Freeze safe implementation/verification scope against the original ACs.

**Baseline limitation:** The original Master Packet §1.1 narrative scope/outcome remains authoritative, but no separate Outcome field or numbered Task AC set is registered. DB-DES-003 §12 provides linked closure requirements; they are mapped in the W3 report and are not treated as formal Task ACs. Task percentage remains NOT BASELINED.

### Task 003 — DB-AUD-003 — Entity/Industry audit
**Formal status:** PARTIAL · **Wave:** W2
- [x] Initial read-only review of Entity/Industry models, migration runner and CODAL resolution recorded.
- [x] Revalidated the 2026-11-19 owner decisions: Company V1 field boundary, seven Industry codes, versioned/idempotent seed, and global ticker uniqueness. No decisions are re-asked.
- [x] Corrected the symbol-index crosswalk: Migration 9 already creates uq_company_ticker and partial uq_company_codal_symbol after duplicate preflight; ORM metadata declarations were missing and are now aligned in src/models/entity.py, with a regression assertion added to test_stage1_database_architecture.py. Owner test verification is pending.
- [x] Hardened Industry seed behavior: code-level seed version constant, idempotent insert of missing approved rows, preflight drift rejection, and rollback/re-raise on failure. Added disposable SQLite regression module src/tests/test_industry_seed.py.
- [x] Implement persistent Industry seed-version history and terminal forward-only migrations in both lineages (clean v21 / historical-v9 v22), including SHA-256 definition fingerprint, immutable UPDATE/DELETE triggers, monotonic INSERT trigger and contiguous-version preflight. Owner verification remains pending.
- [ ] Owner-run updated W2 Part 1 after Sync for seed-history migration/immutability and Company symbol metadata parity.
- [x] Record static in-repository Company/Industry writers, readers, UI/template/forecast/KPI consumers, relationship constraints and legacy-field usage in DB_AUD_003_COMPANY_INDUSTRY_CALLER_INVENTORY_2026-12-17.md.
- [ ] Complete dynamic/external API/DTO/deployment caller inventory and obtain confirmation of any external deployment command, scheduled job or operator procedure that invokes seed_data.py. Static in-repository review found no automatic call from desktop UI startup or init_db.py; direct script execution is the only located invocation path.
- [x] Record W2 regression evidence: Part 2 passed 84 tests across Company onboarding, fiscal-calendar and canonical-writer modules; this is historical evidence for the prior revision and does not verify the newly added metadata assertion.
- [x] Include Company symbol metadata parity assertion in the updated W2 Part 1 owner-run partition; verification is pending under the combined item above.
- [x] Add privacy-safe, read-only Company/Industry evidence collector and disposable SQLite tests: `src/scripts/inspect_company_industry_state.py` / `src/tests/test_inspect_company_industry_state.py`. This is tooling only, not a database observation.
- [x] Owner ran the privacy-safe collector after Sync and supplied aggregate JSON; result is recorded in WAVE_W2_REPORT.md (2026-12-18).
- [x] Obtain owner-run aggregate catalog/data evidence for the configured local SQLite database; seven approved Industry rows, one Company row, zero blank/duplicate ticker groups and both expected indexes are reported. This snapshot does not establish all deployment environments.
- [x] Resolve legacy-field retention and lifecycle questions through explicit owner decisions; any physical removal/change still requires a separate approved migration plan.
- [ ] Reconcile all original ACs.

### Task 004 — DB-AUD-004 — Report/ReportVersion/PIT audit
**Formal status:** PARTIAL · **Wave:** W3
- [x] Initial model/ingestion/PIT findings recorded.
- [x] Revalidated owner-approved four-level audit/restatement rank and canonical cutoff-first selector; canonical query fails closed on equal rank/time tie.
- [x] Confirmed legacy selector/query still omit quality rank and deterministic equal-publication tie-break; legacy CODAL still accepts missing source ID, lacks payload fingerprint and makes late-arriving versions current.
- [x] Identified canonical selector review risks: report-level grouping key does not explicitly include canonical_report_id, and persisted audit/restatement fields cannot represent UNKNOWN.
- [x] Reconciled owner-reported W3 regression partitions: 582 passed, 0 failed across the exact 18-module union; the result is fixture evidence and is not tied to a supplied Git SHA.
- [x] Complete the in-repository static Report identity, replay/fingerprint and located reader/query crosswalk; external/deployment reachability remains explicitly bounded.
- [x] Analyze late-arriving publication and current-version selection across the located legacy and canonical consumers.
- [x] Reconcile primary period versus Fact-level period against the settled owner decision and DB-DES-003.
- [ ] Obtain owner-supplied installed Report/ReportVersion identity evidence; test fixtures do not substitute for real rows.
- [ ] Reconcile all original ACs.

**Baseline limitation:** The original Master Packet §1.1 narrative scope/outcome remains authoritative, but no separate Outcome field or numbered Task AC set is registered. Settled owner decisions remain in force and are not re-asked. Task percentage remains NOT BASELINED.

### Task 005 — DB-AUD-005 — Existing data and environment audit
**Formal status:** PARTIAL · **Wave:** W4
- [x] Source-level database configuration and migration-ledger behavior reviewed.
- [x] Reconciled owner §9.59 historical-v9 restore through v13 and §9.60 bounded numeric-storage audit (505 raw values; 497 INTEGER / 8 REAL).
- [x] Revalidated current source lineages: clean v1–v19 and historical-v9 v10–v20; relative SQLite URL still makes actual target identity working-directory dependent.
- [x] Obtain owner-run read-only inventory for the configured local SQLite database: `D:\\winprojects\\analyzer\\tehran_stock.db`, SQLite 3.45.3, journal `delete`, historical-v9 ledger v1–v13, DDL/PRAGMA/counts, `foreign_key_check=[]`, `integrity_check=['ok']` (2026-12-15).
- [x] Reuse successful owner-run W2 regression evidence for the four schema/lineage modules in W4's test set: all passed within Part 1 (116 passed, 0 failed).
- [x] Record target data disposition: canonical writer tables empty; `raw_financial_facts` has 505 rows; `forecast_versions` and `forecast_input_refs` absent on this target.
- [ ] Establish any additional environment and live SQLAlchemy-connection identity; complete target-specific migration-safety evidence.
- [ ] Reconcile each original AC and any explicit environment limitations.

### Task 006 — DB-DES-001 — Canonical financial input logical contract
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Canonical FinancialFact identity and required relationships.
- [x] Metric versus source-label/mapping boundaries and OTHER_* handling.
- [x] Value/unit/NULL/ZERO_FALLBACK and numeric policy.
- [x] Uniqueness, dimensions, immutable versions and PIT/comparative facts.
- [x] Provenance, standards/data separation, audit, atomicity and idempotency.
- [x] Logical-design boundary and independent follow-up Tasks preserved.

### Task 007 — DB-DES-002 — Metric identity and Mapping contract
**Formal status:** PARTIAL · **Wave:** W5
- [x] Metric identity and separation of Raw Header, Standard Header, Label/Category, Metric and Mapping Rule documented.
- [x] BANK periodic structural dictionary and sample crosswalk evidence recorded.
- [x] Revalidated current FinancialMetric/MappingRule/MappingDecision and canonical approval/binding model; writer requires caller-supplied metric/dimension selections and scoped approval.
- [x] Confirmed DB-ING-010/011 assigns zero canonical Metric IDs; all BANK Metric/Dimension candidates remain non-executable.
- [ ] Complete semantic row/column mapping and dimension identity/reconciliation.
- [ ] Obtain valid workbook/hash-linked structural evidence where required.
- [ ] Resolve ambiguous mappings only through approved owner decisions; preserve fail-closed behavior.
- [ ] Reconcile original ACs.

### Task 008 — DB-DES-003 — Report/Period and multi-period contract
**Formal status:** PARTIAL · **Wave:** W3
- [x] Logical Jalali, INSTANT/DURATION, Fact-level basis, comparative, PIT and runtime-derived contract documented.
- [x] Revalidated explicit period-assignment groups, evidence refs, exact coordinate coverage and canonical writer's per-Fact period persistence.
- [x] Identified physical CHECK gap for impossible Jalali day/month/leap tuples under direct SQL; writer-level validation alone is insufficient.
- [x] Reconciled owner-reported W3 regression partitions: 582 passed, 0 failed across the exact 18-module union; installed-schema and real-source acceptance remain open.
- [x] Mapped all six existing DB-DES-003 §12 closure requirements in the W3 report without promoting them to formal Task ACs.
- [x] Reconcile contract with DB-AUD-002 and all located in-repository consumers; dynamic/external paths remain a stated limit.
- [ ] Resolve operational fiscal calendar and physical constraints.
- [ ] Close remaining selector/date questions and define executable acceptance evidence.
- [ ] Reconcile original ACs.

**Baseline limitation:** DB-DES-003 §12 has six explicit linked closure requirements and an acceptance paragraph, but Master Packet §1.1 does not register them as numbered Task ACs. Formal Task percentage remains NOT BASELINED pending owner authority.

### Task 009 — DB-DES-004 — Market/FX/Share contract
**Formal status:** PARTIAL · **Wave:** W7
- [x] Logical MarketDaily, FXRate, ShareCountHistory, CorporateAction and FX conversion contract documented.
- [x] Owner-approved MarketDaily field/unit and FX conversion rules recorded.
- [x] Revalidated current source: Migration10/11 and models provide EXCHANGE_CENTER plus unique partial Jalali indexes; current Market/FX adapters enforce the approved V1 fields/types.
- [ ] Resolve publication/availability and revision/correction contracts.
- [x] G-06 design: define the source-backed Feed Profile-to-service admission contract proposal (server-resolved active/versioned profile, immutable V1 context, domain-specific bindings, fail-closed validation, and generic FX compatibility boundary); see DB_AUD_004 §9.284 and Master Packet §9.284. [ ] G-06 implementation/acceptance remains open: complete front-end Feed Profile linkage and owner-approved revision/time semantics; implement/prove V1 admission so file feeds are restricted to FREE_MARKET/EXCHANGE_CENTER while generic six-value FX persistence remains compatible pending owner disposition; run owner preflight on tracked Market/EXCHANGE_CENTER artifacts (FREE_MARKET sample is a test fixture, not a distinct schema prerequisite under §9.31). OPERATIONAL is intentionally covered by test_ingestion_fx.py; do not remove enum values or narrow ORM/migrations without caller/FXConversionRule row inventory and explicit approval.
- [x] G-06 persistence/revision design review: recommend persistent FeedProfile/FeedProfileVersion catalog using the template-catalog lifecycle and CanonicalApproval for scoped approval; preserve duplicate/conflict behavior until an append-only revision store/read policy is owner-approved. See DB_AUD_004 §9.285 and Master Packet §9.285. This is design only, not implementation authorization.
- [x] G-06 schema design: specify FeedProfile, immutable FeedProfileVersion, typed Market/FX configuration subtypes, lifecycle/supersession/immutability constraints, nullable IngestionRun version binding, and dual-lineage forward-migration/rehearsal contract. Design only; owner decisions and implementation remain open. See DB_AUD_004 §9.286 and Master Packet §9.286.
- [x] G-06 scope/approval refinement: align Feed Profile approval with exact-scope CanonicalApproval resolution; define Market/FX V1 scope constraints, digest canonicalization boundaries and conservative source-grounded defaults. Owner confirmation remains pending; no implementation. See DB_AUD_004 §9.287 and Master Packet §9.287.
- [x] G-06 implementation test plan: map Feed Profile unit, approval, lifecycle, Market/FX admission, IngestionRun binding, clean-v23/historical-v9-v24 migration parity and disposable rehearsal coverage onto existing repository test harnesses. Design only; no tests executed. See DB_AUD_004 §9.288 and Master Packet §9.288.
- [ ] Define ShareCountHistory/CorporateAction entry and effective/publication semantics.
- [ ] Reconcile model/readers/writers, legacy migration constraints and atomicity.
- [ ] Reconcile original ACs.

### Task 010 — DB-DES-005 — IngestionRun and atomicity contract
**Formal status:** PARTIAL · **Wave:** W3
- [x] Logical ingestion unit, lifecycle, validation-before-persistence, atomicity, audit, idempotency, duplicate/conflict and retry/concurrency contracts documented.
- [x] Revalidated current Market/FX whole-batch rejection and durable STARTED/FAILED audit helpers; old partial-acceptance findings are superseded.
- [x] Revalidated Excel canonical STARTED + whole-report transactional writer/readback path.
- [x] Confirmed legacy CODAL durable-STARTED/same-Run transition gap and single-period/raw-fact boundary; manual ShareHistory has no IngestionRun and CorporateAction batch writer was not established.
- [x] Reconciled owner-reported W3 regression partitions: 582 passed, 0 failed across the exact 18-module union; this does not close production/caller or concurrency evidence.
- [x] Mapped all 10 DB-DES-005 §11 contract criteria in the W3 report without promoting them to formal Task ACs.
- [x] Reconcile the located service writers/callers and IngestionRun model against DB-DES-005; external/deployment callers remain a stated limit.
- [ ] Determine real feed fingerprint/revision identity.
- [x] Review transaction ownership and caller/session boundaries for the located source paths; manual ShareHistory policy and external callers remain owner-gated.
- [ ] Complete concurrency uniqueness and atomicity/idempotency/failure/retry test evidence.
- [ ] Reconcile original ACs.

**Baseline limitation:** DB-DES-005 §11 provides 10 linked contract acceptance criteria, but Master Packet §1.1 does not register them as numbered Task ACs. Manual ShareHistory boundary, CorporateAction path, remaining CODAL gaps and owner verification remain open; Task percentage stays NOT BASELINED.

### Task 011 — DB-MIG-001 — Migration and data compatibility plan
**Formal status:** PARTIAL · **Wave:** W4
- [x] Forward-only migration and data-compatibility plan artifact exists.
- [x] Updated the plan to current clean v1–v19 / historical-v9 v10–v20 source paths.
- [x] Identified Migration 18/19 forecast table DROP without populated-row preflight and Migration 17/18 company_table_template rebuild as explicit owner-evidence/approval gates.
- [x] Obtain configured local target inventory and resolve its migration-9 lineage as historical `codal_excel_source_metadata`, followed by valid historical-v9 migrations 10–13.
- [x] Establish forecast table disposition on this target: both tables absent; no rows to retain here. Other targets remain unverified.
- [ ] Obtain remaining owner decisions and exact ambiguous-record dispositions for any other target.
- [x] Record regression evidence for migration/lineage/template/writer modules: all seven W4 test modules passed within W2's 324/0 owner run.
- [ ] Complete safe migration/backup/rollback acceptance plan; no migration execution by agent.
- [ ] Reconcile original ACs.

### Task 012 — DB-MIG-002 — Approved migration implementation
**Formal status:** PARTIAL · **Wave:** W4
- [x] Historical v9 recovery and controlled migrations 10–13 recorded on isolated candidate/rehearsal paths; owner restored target at v13 in §9.59.
- [x] Reconciled that current source now defines clean v14–v19 and historical-v9 v14–v20; runtime evidence for these later migrations is not yet located.
- [x] Record owner-run regression evidence from W2: historical-v9 lineage, migration guards, schema parity, architecture/template catalog and canonical writer modules passed; this is not a substitute for isolated v14–v20 migration rehearsal.
- [ ] Complete owner-run isolated rehearsal and cross-lineage acceptance for v14–v19 / v14–v20.
- [ ] Reconcile owner evidence and operational rollout boundaries.
- [ ] Preserve immutable historical migrations and no unapproved data rewrite.
- [ ] Reconcile original ACs.

### Task 013 — DB-MIG-003 — Database integrity parity
**Formal status:** DONE · **Wave:** W1
- [x] F-02 six NULL/SQL-UNKNOWN cases, valid controls, idempotency and preflight coverage authored.
- [x] Expanded F-02 direct-SQL INSERT/UPDATE matrix authored across metadata-created, clean v1–19 and historical-v9 v10–20 fixtures in `test_schema_integrity_parity.py`.
- [x] F-03 raw-SQL server-default parity authored across metadata, clean and historical-v9 schemas.
- [x] F-04 Jalali validity/incomplete-tuple direct-SQL coverage authored for clean and historical-v9 lineages.
- [x] Historical owner-run focused result recorded: 13 passed in 4.66s; this predates the expanded three-schema matrix and is not its pass result.
- [x] Owner supplied the initial consolidated W1 output: 166 passed / 13 failed / 179 total (2876.79s); all failures were traced to fixture setup and corrected in test-only changes.
- [x] Owner reran the consolidated W1 command after those fixture corrections: **179 passed in 3092.75s; 0 failed**. Owner-run evidence; exact local commit SHA was not supplied. No pytest was run by the agent.
- [x] Owner-approved forward-only FK retrofit implemented and owner-verified: clean v20 / historical-v9 v21; exact FK metadata/actions, orphan preflight, preservation and rollback.
- [x] Reconcile AC1–AC6 against the final owner-run eight-module result: 198 passed in 1037.62s, 0 failed (2026-12-17); separate rollback-interruption test: 1 passed. Task 013 DONE per Master Packet §9.257.

### Task 014 — DB-ING-001 — Canonical Excel input candidate boundary
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Immutable candidate boundary, source provenance, explicit approval selections and Jalali/temporal validation.
- [x] Exact Decimal/source-literal preservation, explicit zero and ZERO_FALLBACK distinctions.
- [x] Ownership/exclusion and matcher-bound coordinate controls.
- [x] Owner acceptance evidence recorded; remaining locale/production resolver work stays outside this Task's closed scope.

### Task 015 — DB-ING-002 — Canonical admission and persistence plan
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Pure all-or-nothing admission and non-executable persistence plan.
- [x] Explicit context, approval, value, period, duplicate/conflict and correction checks.
- [x] Signed-64-bit conversion and ZERO_FALLBACK semantics.
- [x] Owner acceptance evidence recorded; physical persistence compatibility remains in separate Tasks.

### Task 016 — DB-ING-003 — Excel adapter readiness
**Formal status:** PARTIAL (4/7 = 57%) · **Wave:** W6
- [x] Reader → deterministic matcher → Candidate → Admission chain and scope controls.
- [x] Persistent shared-BANK Catalog/lifecycle and Writer FK integration.
- [x] Explicit period grouping on Template-owned coordinates and adapter evidence.
- [x] Existing owner-run regression evidence recorded.
- [ ] Register and approve a real shared Template.
- [ ] Complete semantic/temporal mapping and financial CSV contract.
- [ ] Accept an independent real Workbook end-to-end through Adapter and Writer.

### Task 017 — DB-TEST-001 — Model and migration tests
**Formal status:** DONE · **Wave:** W1
- [x] Focused SQLite model/migration tests and historical owner-reported 23-pass command recorded; that result predates the current consolidated W1 revision.
- [x] Owner supplied initial consolidated W1 output: 166 passed / 13 failed / 179 total; fixture-only causes were corrected.
- [x] Owner reran the consolidated W1 command after fixture corrections: **179 passed in 3092.75s; 0 failed**. Exact local commit SHA was not supplied; no pytest was run by the agent.
- [x] Reconciled the available authoritative legacy scope in Master Packet §9.39, task-specific report and this checklist.
- [x] Complete direct-SQL Jalali-native CanonicalFinancialPeriod INSERT/UPDATE coverage through both supported full migration lineages, including leap-year and month/day boundaries.
- [x] Verify Migration 12 nullable-source partial unique indexes across independent SQLite connections.
- [x] Reconcile the finite narrative scope in Master Packet §9.39; no numbered AC denominator is invented. The final eight-module owner run passed 198 tests in 1037.62s (2026-12-17). Task 017 DONE per Master Packet §9.257.

### Task 018 — DB-TEST-002 — Ingestion and PIT tests
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Multi-period Excel interpretation/admission coverage.
- [x] Report-version PIT selection and replay/conflict coverage.
- [x] Canonical Writer persistence/readback and approval resolution.
- [x] Transaction rollback and owner-run regression evidence.
- [x] Test scope closed; production template/mapping, operational migration and Stage 5 consumer integration remain separate Tasks.

### Task 019 — DB-TEST-003 — Excel integration and downstream contracts
**Formal status:** PARTIAL · **Wave:** W8
- [x] Canonical Excel adapter→admission→writer→readback path exists and has owner-run synthetic regression evidence; final ForecastEngine boundary in DB→query→adapter integration is stubbed.
- [x] G1 monetary conversion policy and marker are implemented and owner-tested at code level; G6 explicit Jalali weighted-share target range is implemented and owner-tested.
- [x] G2 fail-closed BANK Stage5 guard is implemented and owner-tested (420 passed), but semantic Metric/Dimension mapping and approval remain open.
- [ ] Apply/verify clean Migration16 / historical-v9 Migration17 on installed targets; old facts remain NULL-marker.
- [ ] Complete BANK Stage5 semantic mapping/approval and real production workbook/template acceptance.
- [x] Explicitly exclude retired PDF test scope.

### Task 020 — DB-EXIT-001 — Final Database Configuration exit assessment
**Formal status:** PARTIAL · **Wave:** W8
- [x] Evaluate all ten global exit criteria as PARTIAL with current evidence and explicit blockers in DB_EXIT_001_FINAL_ASSESSMENT.md (2026-12-13).
- [x] Reconcile architecture, ORM/schema, period, PIT, provenance, market/FX, migration, atomicity and integration boundaries against W0–W7 reports.
- [x] Record owner-run focused/integration test evidence and retain fixture/installed-DB limitations.
- [ ] Close only when all critical exit criteria are evidenced; all ten remain PARTIAL.

### Task 021 — DB-STD-001 — Input type inventory
**Formal status:** PARTIAL · **Wave:** W7
- [x] Shared base information and two CODAL ReportTypes fixed.
- [x] DB-STD-004 input selection contract completed.
- [x] MarketDaily sample field meanings/units and CODAL/script/Jalali date facts recorded.
- [x] Revalidated the V1 input boundary: Market adapter uses J-Date/Ticker/Close/Volume/No/Value; FX XLSX adapter permits only FREE_MARKET/EXCHANGE_CENTER.
- [ ] Resolve MarketDaily publication/availability and revision/correction.
- [ ] Resolve FX calendar/provenance and FREE_MARKET sample.
- [ ] Determine ShareCountHistory/CorporateAction intake method.
- [ ] Reconcile original ACs without reopening superseded owner decisions.

### Task 022 — DB-STD-002 — Monthly activity report standard
**Formal status:** PARTIAL · **Wave:** W5
- [x] Six-category parent taxonomy and three BANK samples reviewed.
- [x] Candidate Metric/Dimension register and key NULL/zero/sign/ambiguity rules recorded.
- [x] Reconciled the 18 Metric / 7 Dimension register as draft-only; six-category taxonomy applies to monthly BANK reports only.
- [x] Reconfirmed the open semantic set: A28/A29, finance-cost classification, profit/loss sign and dual nature, FX versus net open position, net change versus gross movement, and implicit adjustments.
- [ ] Resolve ambiguous/dual-nature metrics, sign semantics, A28/A29, finance-cost classification, FX, net change and implicit adjustments.
- [ ] Complete Metric/Dimension approval and reconciliation.
- [ ] Expand/close remaining sample coverage; absence of a row is not zero.
- [ ] Keep scope limited to monthly BANK reports.

### Task 023 — DB-STD-003 — Periodic annual financial report standard
**Formal status:** PARTIAL · **Wave:** W5
- [x] 3/6/9/12-month family and BANK dictionary v1.1 with 17 Standard Headers fixed.
- [x] Parsian title-to-header structural mapping and temporal crosswalk documented.
- [x] Reconciled DB-ING-010 459-cell candidate: 227 fully classified only across measure/row/temporal roles, 232 candidate/unresolved, zero canonical Metric IDs.
- [x] Recorded DB-ING-011 report-only review and Farvardin/YTD supplement; machine JSON remains unchanged due approval block and D211 correction is not persisted.
- [ ] Complete restatement bridge.
- [ ] Resolve supplementary/multilevel table structures and comprehensive income output defect.
- [ ] Validate independent 3- and 9-month samples and annual behavior.
- [ ] Independently establish Postbank sample identity and reconcile hash-linked workbook evidence.

### Task 024 — DB-STD-004 — Input selection and frontend admission contract
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Independent contract for CODAL and Market/FX/Share/CorporateAction domains.
- [x] Required context, source/company/industry resolution and active-standard controls.
- [x] UI versus server validation, Reject/clarification and no auto-reclassification.
- [x] Contract-only boundary preserved; UI/API implementation remains elsewhere.

### Task 025 — DB-STD-005 — Non-financial input standards
**Formal status:** PARTIAL · **Wave:** W7
- [x] MarketDaily, FXRate, ShareCountHistory and CorporateAction domain contract recorded.
- [x] MarketDaily field/unit decisions and EXCHANGE_CENTER/FREE_MARKET conversion semantics recorded.
- [x] Current adapter crosswalk matches the approved MarketDaily fields; current FX XLSX adapter matches the two approved V1 types and sell-only/×10 rules.
- [x] Identified generic ingest_fx_rates scope leak: VALID_FX_RATE_TYPES also accepts OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR beyond V1.
- [ ] Resolve MarketDaily publication/availability and revision/correction.
- [ ] Obtain FREE_MARKET sample and close FX calendar/provenance.
- [ ] Determine ShareCountHistory/CorporateAction intake method.
- [ ] Reconcile Feed profile with company/ticker and Market identity.
- [ ] No ingestion/mapping to another feed without a valid profile.

### Task 026 — DB-DES-006 — CODAL to canonical FinancialFact pipeline
**Formal status:** PARTIAL · **Wave:** W8
- [x] Target Excel adapter-to-canonical path and validation/admission stages documented.
- [x] Current canonical Excel writer orchestration and synthetic writer/readback path verified in source/tests; generic canonical Excel persistence exists.
- [x] Distinguished generic Excel writer from legacy CODAL acquisition/caller, which still writes RawFinancialFact and retains replay/late-arrival/single-period gaps.
- [ ] Complete CODAL-specific call-site and installed schema/data audit.
- [ ] Resolve safe disposition of Raw/Normalized/Derived legacy models and consumers.
- [ ] Determine real workbook fingerprint/revision and approved mappings.
- [ ] Complete physical design and non-destructive migration plan; no unapproved deletion/rewrite.
- [ ] Reconcile original ACs.

### Task 027 — DB-AUD-006 — CODAL canonical implementation readiness audit
**Formal status:** PARTIAL · **Wave:** W2
- [x] Current CODAL adapter/pipeline, DTO, writer, ReportVersion/Period and mapping evidence reviewed.
- [x] Revalidated PDF retirement and the current `ingest_excel_source()` → `write_canonical_plan()` orchestration; synthetic writer/readback integration test exists. Older DB-AUD-006/013 statements that no canonical writer exists are superseded by current source.
- [x] Confirmed the desktop UI shell has no ingestion entrypoint in the inspected tree; do not claim a complete production caller inventory from this limited finding.
- [ ] Complete call-site/dynamic-reference inventory.
- [x] Record W2 regression evidence: Part 3 passed 124 tests across Excel ingestion, admission and template-catalog modules; this does not replace representative production-source/revision or production-caller evidence.
- [ ] Obtain schema/data and source-revision evidence from authorized owner-run sources.
- [ ] Reconcile migration/legacy boundaries before any removal or schema change.
- [ ] Reconcile original ACs.

### Task 028 — DB-DES-007 — Excel source observation DTO
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Immutable DTO/Reader contract and implementation.
- [x] Literal text/native numeric, blank/zero, axes, merged ranges, diagnostics and unsupported-cell rejection.
- [x] Owner-run validation evidence recorded; template matching remains separate.

### Task 029 — DB-AUD-007 — Excel DTO evidence fit assessment
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Four workbook pattern crosswalk and DTO refinements documented.
- [x] Owner-run five-workbook validation evidence recorded.
- [x] Hash/version and independent-workbook limitations preserved; template approval remains separate.

### Task 030 — DB-AUD-008 — Excel library capability assessment
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Library inventory, feature spike, owner-run synthetic benchmark and workbook report crosswalk.
- [x] Final V1 Reader profile and unsupported cell kinds documented.
- [x] No Calamine/pandas selection or unapproved dual-pass parsing introduced.

### Task 031 — DB-ING-004 — Excel DTO literal-value correction
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Literal text and native numeric represented separately.
- [x] Blank distinct from zero; bool separated from numeric.
- [x] Owner-run combined regression evidence recorded.

### Task 032 — DB-ING-005 — openpyxl native numeric reader correction
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Literal text and native numeric accepted without stringification/coercion/rounding.
- [x] Formula rejected; unsupported Boolean/date/error cells explicitly bounded.
- [x] Owner-run workbook and focused regression evidence recorded.

### Task 033 — DB-ING-006 — Company Table Layout Template
**Formal status:** PARTIAL (6/8 = 75%) · **Wave:** W6
- [x] Workbook fingerprint and structural Candidate definition (17 tables, 15 subtables, 94 header anchors, 60 spans).
- [x] 17 title crosswalk to BANK Header dictionary.
- [x] Shared-BANK Catalog compatibility and deterministic table-level matcher.
- [x] Owner-run structural regression and 60-span/459-cell DRAFT batch evidence.
- [ ] Complete semantic mapping and owner approval.
- [ ] Accept an independent later-period Workbook through Adapter/Writer.

### Task 034 — DB-ING-007 — Market/FX file adapter alignment
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution)
- [x] Owner UAT acceptance recorded (24 tests; MarketDaily/EXCHANGE_CENTER warnings accepted under owner decision).
- [x] Historical proposed scope explicitly superseded; do not reopen without regression evidence.

### Task 035 — DB-ING-008 — Atomic Market/FX ingestion
**Formal status:** PARTIAL · **Wave:** W7
- [x] Application-level fail-closed batch validation and atomic transaction/audit behavior implemented.
- [x] Owner-run focused acceptance evidence recorded (13 passed; 2026-11-20).
- [x] Revalidated current source: clean Migration10 / historical-v9 Migration11 and current models support EXCHANGE_CENTER and unique partial Jalali indexes; owner §9.59 restore through v13 includes that migration by lineage.
- [x] Current MarketDaily adapter allowlist and FX XLSX two-type boundary match the owner-approved V1 input contract.
- [ ] Obtain post-Migration10 owner regression/concurrency output and full installed-schema inventory across environments; the 13-pass run predates the migration.
- [ ] Restrict generic ingest_fx_rates to V1 types or obtain explicit owner disposition for non-V1 direct callers.
- [ ] Keep source-defined indexes distinct from proof of installed schema in every environment.

### Task 036 — DB-IMPL-001 — Canonical database and Excel writer implementation
**Formal status:** PARTIAL · **Wave:** W8
- [x] Reconciled identity to Master Packet §9.45–§9.49 and `reports/DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md`; this was one of the two implementation workstreams included in the dashboard but omitted from the numbered Task register.
- [x] Canonical Jalali ORM/schema and additive Migration 9 source exist; legacy tables/rows are preserved and historical alternate-v9 ledger names fail closed.
- [x] Canonical Excel Writer implements explicit bindings/approvals, report/version/period/fact/provenance persistence, durable STARTED, atomic completion, rollback/FAILED audit, replay/conflict/correction behavior and canonical PIT query.
- [x] Owner-run focused evidence in the implementation report: 94 successful tests; later owner evidence for conversion and Stage5/6 integration is separately recorded in Master Packet §§9.86, 9.89–9.96.
- [ ] Reconcile historical `codal_excel_source_metadata` Migration 9 lineage and obtain owner-run read-only inventory for each installed target.
- [ ] Obtain explicit owner approval and controlled target verification for the clean/historical migration lineage; no agent migration is authorized.
- [ ] Obtain production workbook, Template, Metric/Dimension, temporal/unit approvals and complete real caller integration.
- [ ] Reconcile original acceptance scope; no numbered Task AC denominator is registered, so Task/Wave percentages remain NOT BASELINED.

### Task 037 — DB-IMPL-003 — Canonical share-count history implementation
**Formal status:** PARTIAL · **Wave:** W7
- [x] Reconciled identity to Master Packet §9.50 and `reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`; this was the second implementation workstream included in the dashboard but omitted from the numbered Task register.
- [x] Owner-approved V1 scope preserved: manual total company shares only, effective Jalali date, no historical backfill before software-use start, no share-class split and no CorporateAction/CODAL feed.
- [x] Append-only canonical observation and software lifecycle models, clean Migration 11 / historical-v9 Migration 12 guards, transactional recording service, UTC recorded-at PIT visibility, explicit correction/supersession chain and canonical history query implemented.
- [x] Canonical Stage5 weighted-share adapter uses explicit target Jalali range and full-window coverage; no fallback to legacy ShareCountHistory/CorporateAction. Owner-run regression: 405 passed in 712.59s on 2026-11-29.
- [x] Owner §9.59 target inventory through historical-v9 v13 reports canonical share-history tables absent; this does not prove installation of the new historical Migration12.
- [ ] Integrate `register_share_history_menu_action()` with an actual application host/navigation entrypoint; none is present in the current repository checkout.
- [ ] Obtain owner-run target-specific inventory and controlled verification/deployment of clean Migration11 / historical-v9 Migration12 on each supported target; no agent migration is authorized.
- [ ] Complete UI/application-host acceptance and reconcile original acceptance scope; no numbered Task AC denominator is registered, so Task/Wave percentages remain NOT BASELINED.
### Task 038 — DB-IMPL-002 — Recovery Artifact V1 Milestone A
**Formal status:** DONE · **Wave:** W0 (baseline carry-forward; no re-execution) (8/8)
- [x] Artifact-only validator for Manifest/Report/Authorization with strict parsing and closed-world schemas.
- [x] JCS, envelope, G8/G9 digest checks and cross-artifact structural binding.
- [x] Eight official ACs reconciled with owner-run result 204 passed.
- [x] Hard exclusions retained: no SQLite, filesystem discovery, backup/snapshot, SQL, module loading, clock/trusted time, authentication, ORM, migration, DB writes, Runner or dispatch.

## Wave assignment index

| Wave | Tasks | Purpose |
|---|---|---|
| W0 | 12 DONE carry-forwards; inventory reconciliation now CLOSED | Preserve DONE evidence; register Task 036/DB-IMPL-001 and Task 037/DB-IMPL-003 from existing Master Packet workstreams. Task 035 preflight only; delivery is W7. |
| W1 | 013, 017 | Integrity parity and model/migration test evidence |
| W2 | 001, 003, 027 | Schema/entity inventory and CODAL readiness audit |
| W3 | 002, 004, 008, 010 | Report/Period/PIT/atomicity contracts and audits |
| W4 | 011, 012, 005 | Migration plan/implementation acceptance and installed-environment evidence |
| W5 | 022, 023, 007 | BANK monthly/periodic standards and semantic mapping |
| W6 | 016, 033 | Shared BANK Template, Adapter, semantic approval and independent workbook acceptance |
| W7 | 009, 021, 025, 035, 037 | Market/FX/Share contracts, input standards, atomic ingestion and canonical share history |
| W8 | 019, 020, 026, 036 | Canonical database/Excel Writer, end-to-end integration, downstream contracts and final exit |

**Wave assignment is reconciled and W0 is CLOSED.** All 38 numeric Task identities are now accounted for, including Task 036/DB-IMPL-001 in W8 and Task 037/DB-IMPL-003 in W7. Each execution Wave still verifies original Outcomes/ACs, dependencies and mutable-resource conflicts before Delivery. Completed Tasks are not scheduled for rework. Task 035 is assigned to W7 for delivery; W0 performed inventory/status preflight only. Its historical EXCHANGE_CENTER/Jalali-index source residuals are superseded by Migration10/11; W7 still requires post-migration owner verification, all-environment schema inventory and generic FX service V1-scope reconciliation.



## W2 owner test verification — 2026-12-15

The owner supplied successful output for the three non-overlapping W2 partitions in `temp.md`: Part 1 **116 passed**, Part 2 **84 passed**, Part 3 **124 passed**. Total: **324 passed / 0 failed across 19 unique modules**. Durations: 6640.34s, 4973.98s and 2509.46s respectively. This supersedes the earlier 323 passed / 1 failed consolidated attempt for current W2 test verification; the stale migration-version expectation was corrected to 19 before these successful runs.

Task 001's owner-run test subset is verified; Tasks 003 and 027 have successful relevant regression coverage, but their broader catalog/caller/source evidence remains open. All three Tasks remain formally PARTIAL. W2 remains OPEN pending non-test owner evidence and source-inventory closure. Wave acceptance remains NOT BASELINED; no formal AC denominator or percentage is invented. The assistant did not run pytest or migrations.


## W4 regression-test evidence — 2026-12-15

All seven modules in the W4 prepared regression command were already executed successfully in the owner's W2 partitions: four in Part 1, one in Part 2 and two in Part 3. Their results are included in **324 passed / 0 failed across 19 unique modules**. The W4 regression-test evidence is therefore reconciled; no duplicate test run is requested. Tasks 005/011/012 remain PARTIAL because installed-environment inventory, migration data disposition/rebuild safety and isolated later-lineage migration rehearsal remain open.


## W4 focused forecast-trigger regression evidence — 2026-12-15

- [x] Correct invalid INSERT-trigger fixture syntax (explicit target columns and VALUES; SQLite does not accept DEFAULT VALUES in trigger bodies).
- [x] Record owner rerun of `test_stage1_database_integrity.py`: **16 passed / 0 failed in 1.25s** after the fixture correction.
- [ ] Continue owner evidence for Migration 17/18 rebuild preservation and isolated clean/historical-v9 v14–v20 rehearsal; this focused test does not close those gates.

Tasks 005/011/012 remain PARTIAL; W4 remains OPEN and acceptance NOT BASELINED.


## W4 Migration 17/18 rebuild-preservation follow-up — 2026-12-15

- [x] Harden shared BANK template rebuild to preserve caller-created SQL indexes/triggers and fail closed on unsupported legacy schema extensions.
- [x] Add regression coverage for custom index retention and custom trigger behavior after rebuild.
- [x] Verify changed GitHub files by refetching exact content.
- [ ] Owner runs the focused regression module and reports the result; no pass is assumed before that run.
- [ ] Complete isolated clean v14–v19 and historical-v9 v14–v20 migration rehearsals and remaining installed-environment evidence.

Runner commit: `7f4de583df20aada2fe1e2e1cdace156a57a0789`; test commit: `7a438d703077b270aea91e78b0b7cc7749b0ad93`. Tasks 005/011/012 remain PARTIAL; W4 OPEN; acceptance NOT BASELINED.


## W4 owner test result — template rebuild preservation (2026-12-16)

- [x] Owner ran the focused `test_shared_bank_scope_migration_rebuilds_legacy_root_and_preserves_version_fk` regression: **1 passed / 26 deselected in 35.41s**.
- [ ] Full clean v14–v19 and historical-v9 v14–v20 migration rehearsals remain outstanding.
- [ ] Installed-environment/connection identity and remaining rollout evidence remain outstanding.

W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.


## W4 rollback regression — owner run pending (2026-12-16)

- [x] Add deterministic fault-injection test for failure during custom-trigger restoration after the template table replacement.
- [x] Assert original legacy schema/data, custom trigger, no temporary table, and original FK pragma state after rollback.
- [x] Refetch and exact-content verify the test file.
- [ ] Owner runs the rollback regression together with the previously passing preservation regression.

Test commit: `ab542ce129259b5dcd7ea063b8af66b24c010765`. W4 remains OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## W4 owner verification — atomic template rebuild rollback (2026-12-16)

- [x] Owner ran both focused rebuild regressions together: **2 passed / 26 deselected in 77.35s**.
- [x] Preservation regression passed for the targeted legacy-root rebuild scenario.
- [x] Injected custom-trigger-restore failure regression passed, including rollback assertions for original schema/data, trigger, temporary-table cleanup, and FK pragma restoration.
- [ ] Complete isolated clean v14–v19 and historical-v9 v14–v20 migration rehearsals.
- [ ] Complete installed-environment/connection identity and remaining rollout evidence.

This closes the owner-run verification item for the two focused regressions only. W4 remains OPEN; Tasks 005/011/012 remain PARTIAL; acceptance NOT BASELINED.

## W4 historical-v9 end-to-end rehearsal — owner verification pending (2026-12-16)

- [x] Strengthen historical-v9 lineage test to pause at v18 and seed Forecast output tables plus a linked input-reference row before migration 19.
- [x] Add an unrelated sentinel table/row and assert it survives the complete v18→v20 continuation.
- [x] Assert Forecast output tables are removed, legacy source metadata columns remain, and the complete migration ledger/final schema markers are correct.
- [x] Refetch and exact-content verify the test file.
- [ ] Owner runs the strengthened historical-v9 lineage test and reports the result.
- [ ] Complete clean-lineage end-to-end rehearsal with equivalent data-backed assertions and remaining installed-environment evidence.

Test commit: `e98b600c20376a0f0bddfdfb2e1543929650cf82`. W4 remains OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.

## W4 owner verification — lineage rehearsal tests (2026-12-16)

- [x] Owner ran selected historical-v9 and clean-lineage rehearsal/integrity tests: **3 passed / 17 deselected in 22.79s**.
- [x] Strengthened historical-v9 v18→v20 path passed with Forecast output tables and linked input reference present before removal.
- [x] Unrelated sentinel data and legacy source metadata preservation assertions passed.
- [ ] Complete remaining clean-lineage data-backed rebuild coverage and any untested migration boundary cases.
- [ ] Complete installed-environment/connection identity and remaining rollout evidence.

W4 remains OPEN; Tasks 005/011/012 PARTIAL; acceptance NOT BASELINED.


### W4 — Migration 19/20 nullable guard collision hardening (2026-12-16)
- [x] Inspect shared helper and both lineage mappings (clean v19; historical-v9 v20).
- [x] Confirm no rebuild; existing rows are preflighted and trigger DDL is transactional.
- [x] Fix reserved trigger-name collision fail-open: compare expected SQL and fail closed before adding missing guards.
- [x] Add collision regression test asserting no partial installation.
- [x] Owner-run nullable guard regression and idempotence tests (50 passed); selected historical-v9 continuation passed; selected clean-lineage rehearsal evidence is recorded separately above. Full clean v14–v19 rehearsal remains a separate W4 gate.
- Status: PARTIAL; W4 remains OPEN. No live database migration.


### W4 — nullable integrity guard owner verification (2026-12-16)
- [x] Owner: `test_schema_integrity_parity.py` — 50 passed, 0 failed (1256.58s).
- [x] Owner: filtered historical-v9/Stage1 lineage run — 1 passed, 19 deselected (61.58s); selected test was historical-v9 continuation.
- [ ] Do not infer full clean/historical lineage coverage from the filtered run; retain earlier selected clean-lineage evidence separately.
- Status: nullable guard implementation/regression owner-verified; W4 remains OPEN/PARTIAL because Tasks 005/011/012 and remaining evidence are outstanding.


## W4 — Task 005 read-only inventory inspector correction (2026-12-16)

- [x] Identify and correct clean-only migration-name checks that generated false positives for historical-v9 lineage.
- [x] Add full known clean v9–v19 and historical-v9 v9–v20 name maps with fail-unknown classification for absent/ambiguous/unrecognized v9 history.
- [x] Add regression tests for clean, historical-v9, and unknown/ambiguous lineage classification.
- [x] Refetch and exact-content verify the inspector and test files.
- [ ] Owner runs the focused inspector tests.
- [ ] Owner reruns the read-only inventory and supplies its output for the configured local database.
- [ ] Establish actual live application connection identity and inventory every deployment/environment target; static `DATABASE_URL` inspection alone is insufficient.

Source commit: `793247f468f508f10eceaf3d5e89451fc259d0de`; test commit: `2d654c9a000660a6f0cc837d5441dae10ec2e440`. No database access or migration was performed by the assistant. Task 005 remains PARTIAL; W4 OPEN; Tasks 011/012 PARTIAL; acceptance NOT BASELINED.


## W4 Task 005 — owner verification of lineage-aware inventory (2026-12-16)

Owner supplied `temp.md` with the focused test and read-only inventory output:

- `src/tests/test_inspect_database_migration_state.py`: **3 passed in 0.47s**.
- Working directory: `D:\\winprojects\\analyzer`; configured URL: `sqlite:///./tehran_stock.db`; resolved file and `PRAGMA database_list` both identify `D:\\winprojects\\analyzer\\tehran_stock.db`.
- SQLite 3.45.3; `query_only=1`; journal mode `delete`; file size 688,128 bytes; last modified 2026-12-01 15:38:02 UTC.
- Migration ledger is contiguous v1–v13 and correctly classified `HISTORICAL_V9`; no missing/duplicate/invalid versions, and `unexpected_version_names=[]`.
- `PRAGMA foreign_key_check` returned no violations; `PRAGMA integrity_check` returned `ok`.
- `raw_financial_facts` has 505 rows; both `source_sheet` and `source_column_header` are populated for all 505. `reports` and `report_versions` each have 2 rows; `ingestion_runs` has 2; `industries` has 7.
- `forecast_versions` and `forecast_input_refs` are absent from this inspected file. The 2 report rows both use `CODAL_XLSX_TEMP_TEST` as `report_type`.
- Canonical and share-history structures are present but their inspected tables are empty; Market/FX tables are present and empty. The output also confirms Jalali identity indexes and validation/identity triggers are installed.

**Evidence boundary:** this verifies one configured local file reached through a statically declared URL and the supplied working directory. It does not prove that a running application process uses this exact connection, discover environment-variable/launcher overrides, or inventory other deployment targets. Therefore Task 005 remains PARTIAL. The Forecast tables are absent in this one target, but this observation alone is not the owner's explicit per-target retention/deletion decision required by Task 011. Full disposable clean v14–v19 and historical-v9 v14–v20 rehearsals remain outstanding under Task 012. No migration or database write was performed.


## W4 — final lineage rerun and database-scope confirmation (2026-12-16)

- [x] Owner confirmed the application has one database only; the main application will not be used for development. Disposable test fixtures remain isolated and are not a second application database.
- [x] Owner reran the selected post-hardening migration-lineage tests: **3 passed, 17 deselected in 42.87s** (clean-install path without Forecast outputs; clean v17 sentinel preservation; historical-v9 continuation with legacy Forecast output/input rows before removal).
- [x] Sole inventoried application database has no `forecast_versions` or `forecast_input_refs` tables; no Forecast output rows exist in that inspected target. Historical-v9 disposable regression covers removal when those legacy tables and linked rows are present.
- [ ] Complete any remaining full-lineage rehearsal criteria under Task 012; the three selected tests do not by themselves establish every possible v14–v20 rehearsal criterion.

Task 005 target-count/scope question is resolved for the declared application scope; retain the limitation that static inventory does not independently prove a live process's connection identity. Task 011's sole target contains no Forecast output tables/rows; the legacy drop path is covered by the selected disposable historical-v9 test. Task 012 remains PARTIAL; W4 remains OPEN. No operational migration or write was performed.


## W4 Task 012 — clean-lineage data-backed Migration 17 test

- [x] Add an end-to-end disposable clean-lineage regression that pauses at v16, seeds a legacy company-scoped template and linked version, adds a custom index and INSERT trigger, and resumes the actual v17→v19 path.
- [x] Assert root identity/scope conversion, linked version preservation, custom index/trigger retention and trigger behavior, exact v1–v19 ledger, Forecast output table absence, and empty FK check.
- [x] Commit and refetch/verify the test source: `3b2967e5e52705c1513fc094a11fb207be3b9eaf`.
- [ ] Owner runs: `pytest -q --basetemp .pytest_w4_clean_lineage_rebuild src/tests/test_template_catalog_repository.py -k clean_lineage_runs_scope_rebuild_with_data_and_custom_schema_objects`.

Task 012 remains PARTIAL pending owner verification and any remaining formal exit criteria. No operational migration or write was performed.


## Task 012 — correction after clean-lineage regression failure (2026-12-16)

- [x] Reviewed owner failure: 1 failed, 28 deselected. Failure was a test assertion mismatch, not a reported migration exception.
- [x] Corrected original template row expectation from `after-v17` to `before-v17`; the audit trigger is exercised by inserting a separate second row and does not update the original.
- [x] Commit `c83e8a9c6ead062fc73f5f8c40f07c328a46b81c`; refetched and exact-content verified.
- [ ] Owner reruns the corrected test. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — corrected clean-lineage Migration 17 verification (2026-12-16)

- [x] Owner reran corrected regression: **1 passed, 28 deselected in 40.15s**.
- [x] Clean disposable v16→v19 path with pre-existing template root/version data, custom index/INSERT trigger preservation and behavior, idempotent repeat upgrade, exact ledger, Forecast table absence, and empty FK check.
- [x] Initial failed run was a test expectation defect; corrected passing run supersedes it.
- [ ] Reconcile all remaining formal Task 012 exit criteria before closure.

Task 012 remains PARTIAL; W4 OPEN. No operational database migration or write was performed.


## Task 012 — cross-lineage rehearsal reconciliation (2026-12-16)

- [x] Clean lineage: owner-run data-backed actual v16→v19 path including Migration 17 rebuild with pre-existing root/version rows and custom index/trigger; **1 passed, 28 deselected in 40.15s**.
- [x] Historical-v9 lineage: owner-run v8→v20 continuation with actual Forecast output/input rows present before controlled removal and source/unrelated sentinel preservation; selected test passed in the recorded owner run.
- [x] Post-hardening selected clean/historical lineage rerun: **3 passed, 17 deselected in 42.87s**.
- [x] Nullable guard parity/lineage evidence separately recorded: **50 passed** and selected historical continuation **1 passed**.
- [ ] Complete safe operational migration, backup, rollback and recovery acceptance plan; no operational migration is authorized.
- [ ] Obtain explicit owner approval for rollout boundary and reconcile original Task 012 ACs.

The isolated cross-lineage test-coverage gap is closed. Task 012 remains PARTIAL; W4 remains OPEN.


## W4 Task 012 — operational migration and recovery protocol design (2026-12-16)

- [x] Review `MigrationRunner.upgrade()` transaction boundary and record the apply/ledger split-transaction interruption risk.
- [x] Draft target freeze, writer quiescence, immutable SQLite backup, read-only backup verification, disposable candidate rehearsal, explicit owner approval, post-migration checks, and atomic whole-file rollback sequence.
- [x] Reconcile the 2026-12-01 historical-v9 v1–v13 recovery scripts as precedent only; they are pinned to old hashes/candidate and are not reusable v20 rollout tools.
- [ ] Implement/review a lineage-aware guarded v19/v20 rollout and restore invocation with explicit target path.
- [ ] Owner-run disposable backup/restore failure drill; verify hash, ledger, data snapshot, integrity and FK recovery.
- [ ] Owner approval of exact target, backup, rehearsal report, maintenance window and rollback operator before any operational migration.

Protocol design is recorded in WAVE_W4_REPORT.md and Master Packet. No backup, restore drill, or operational migration was executed. Task 012 remains PARTIAL; W4 OPEN; acceptance NOT BASELINED.


## Task 012 — reusable SQLite backup/restore utility (2026-12-16)

- [x] Add explicit-path SQLite Backup API utility with exclusive destination and read-only integrity/FK verification.
- [x] Add hash-pinned restore with verified pre-restore safety copy, same-volume staging/atomic replacement, failed-target preservation, and rollback attempt.
- [x] Add focused safety tests including wrong hash, non-empty sidecar, overwrite collision, and injected post-replacement verification failure.
- [x] Refetch and exact-content verify source/test files (script commit `d92e1948`; test commit `4f7adb8d`).
- [x] Owner ran `test_sqlite_migration_safety.py`: **6 passed in 5.87s**.
- [ ] Add lineage-aware disposable candidate migration/rehearsal and v19/v20 final-ledger verification.
- [ ] Run owner-controlled disposable restore drill and obtain explicit operational authorization before any app DB operation.

The utility does not migrate a database and does not infer the configured app target. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — lineage-aware candidate rehearsal tooling (2026-12-16)

- [x] Add explicit-path disposable candidate rehearsal for clean and historical-v9 lineages.
- [x] Validate full contiguous source ledger before creating a candidate; reject wrong/mixed lineage and existing candidate paths.
- [x] Run MigrationRunner only on a fresh SQLite-backup-API candidate; verify exact final ledger, integrity and FK checks.
- [x] Add focused clean-lineage/source-immutability and fail-closed tests.
- [x] Refetch and exact-content verify script, tests, and SQLite connection-close correction.
- [x] Owner ran safety utility tests (**6 passed**) and candidate rehearsal tests (**3 passed**).
- [ ] Owner verifies historical-v9 v13→v20 candidate rehearsal from a disposable copy.
- [ ] Complete operational recovery drill and obtain explicit authorization before any app DB operation.

No operational database was accessed or changed. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — owner verification of safety tooling (2026-12-16)

- [x] SQLite backup/restore safety module: **6 passed in 5.87s**.
- [x] Lineage-aware candidate rehearsal module: **3 passed in 113.46s**.
- [x] Combined owner-run result: **9 passed, 0 failed**.
- [ ] Owner verifies historical-v9 v13→v20 candidate rehearsal from a disposable source copy.
- [ ] Complete the disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

No operational database was accessed or changed. Task 012 remains PARTIAL; W4 OPEN.


## Task 012 — restore rollback hardening (2026-12-16)

- [x] Refuse restore before target replacement when `.failed-restore` or `.rollback.tmp` evidence paths already exist.
- [x] Verify rollback target against the exact SHA-256 of the pre-restore safety copy.
- [x] Add collision and exact-hash rollback regression coverage; source/test commits recorded in W4 report and DB-WL-107.
- [x] Owner reran `test_sqlite_migration_safety.py` against the hardened implementation: **8 passed in 10.44s**.

Task 012 remains PARTIAL; W4 OPEN. No operational database operation was performed.


## Task 012 — hardened SQLite safety module verified (2026-12-16)

- [x] Owner reran the safety module after restore rollback hardening: **8 passed in 10.44s**.
- [x] New artifact-collision preflight and exact safety-copy hash rollback assertions are covered by the passing module.
- [ ] Owner verifies historical-v9 v13→v20 candidate rehearsal from a disposable source copy.
- [ ] Complete the separate end-to-end disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational database operation was performed.


## Task 012 — Historical-v9 v13→v20 candidate rehearsal coverage (2026-12-16)

- [x] Correct candidate validator to compare full historical ledger v1–v20, including v1–v8 prefix and exact historical v9 marker.
- [x] Add disposable v13→v20 candidate rehearsal regression with source immutability, final ledger, sentinel and metadata preservation assertions.
- [x] Refetch and exact-content verify script/test changes; commits recorded in DB-WL-109.
- [ ] Owner runs the focused historical-v9 candidate rehearsal regression.
- [ ] Complete the separate disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational application database was accessed or changed.

## Task 012 — Historical-v9 candidate rehearsal owner verification (2026-12-16)

- [x] Owner-run historical-v9 v13→v20 candidate rehearsal regression: **1 passed, 3 deselected in 41.41s**.
- [ ] Complete the separate disposable restore/recovery drill, including exact pre/post hash, ledger, data, integrity and FK acceptance.
- [ ] Obtain explicit operational authorization before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational application database was migrated or restored.


## Task 012 — Disposable backup/restore recovery drill regression (2026-12-16)

- [x] Add end-to-end disposable backup→mutate→restore test with hash, source immutability, pre-restore safety-copy, ledger, data, integrity and FK assertions.
- [x] Refetch test source and verify corrected assertions are present.
- [x] Owner ran full `src/tests/test_sqlite_migration_safety.py`: **9 passed in 12.39s**; disposable backup/restore recovery-drill gate closed.
- [ ] Complete separate owner-controlled operational readiness and authorization gates before any application DB operation.

Task 012 remains PARTIAL; W4 OPEN. No operational application database was backed up, restored or migrated.

### Recovery-drill test correction after owner run (2026-12-16)

Owner ran the full SQLite safety module and reported **8 passed, 1 failed in 12.42s**. The sole failure was in the new disposable recovery-drill test: it compared the online-Backup-API safety-copy file hash with the original target file hash. That byte-for-byte equality is not a valid expectation because SQLite backup can produce a logically equivalent database file with different physical bytes. The restore implementation itself completed; the failing assertion was the test's hash assumption.

Corrected the test to compare the safety-copy hash with the safety_copy_sha256 returned by restore_database, then independently verify the safety-copy's pre-restore payload and migration ledger. Removed the now-obsolete original-target hash snapshot. Test commit: 036fd5f56f00e747831fdef30b52d8de69de55b2; cleanup commit: 102381897b71e9fea6a2db46bcb80baa0aaa3ee6. The updated test file was refetched and exact-content verified after both commits. Owner rerun is pending:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_w4_recovery_drill src\tests\test_sqlite_migration_safety.py
```

No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN.


### Owner verification — disposable SQLite backup/restore recovery drill (2026-12-16)

Owner reran the full safety module after correcting the recovery-drill test's invalid file-hash assumption. Result: **9 passed in 12.39s**. This includes the disposable backup→restore drill, source immutability, hash-pinned restored target, safety-copy verification, migration-ledger and row-level data checks, SQLite integrity/FK checks, plus the prior backup/restore refusal and rollback regressions. The safety copy is validated against the SHA-256 returned by its own SQLite Backup API operation and its pre-restore payload/ledger are independently asserted; physical byte identity with the original target is not assumed.

This closes the owner-run disposable recovery-drill test gate. It does not constitute a recovery drill against the application database, live-writer quiescence proof, or operational migration authorization. No operational application database was opened, backed up, restored, or migrated. Task 012 remains PARTIAL; W4 OPEN pending remaining task acceptance criteria and explicit owner-only operational decisions.


## W4 / W6 consolidated reconciliation — 2026-12-16

- [x] W4 Task 012 disposable recovery-drill test owner result recorded: **9 passed in 12.39s**. This closes the assistant-buildable safety regression, not operational migration approval.
- [x] W4 remaining gates explicitly separated as owner-only: live connection/deployment identity evidence (Task 005), destructive Forecast disposition approval (Task 011), and specific operational migration authorization/rollback operator (Task 012).
- [x] W6 current-source audit completed for shared BANK catalog resolution, lifecycle approval scope, deterministic matching, adapter period groups, canonical Writer enforcement and existing fixture tests.
- [x] W6 delivery checklist reconciled: independently executable source review is complete; no code change or extra test was justified without approved source workbook/semantic mapping.
- [ ] W6 complete Wave Contract and close remaining ACs only after owner supplies authenticated shared-template revision/geometry, semantic Metric/Dimension approvals and independent later-period workbook evidence.

W4 delivery work is complete but Wave acceptance remains OPEN / NOT BASELINED pending owner-only operational gates. W6 remains 10/15 ACs met (66.7%); Task 016 remains 4/7 and Task 033 6/8. No formal Task status or acceptance percentage was changed.

## W4 final reconciliation — 2026-12-17

- [x] Owner synchronized current-master regression run: **104 passed in 14.17s, 0 failed** across the five migration/schema/template modules.
- [x] Prior owner evidence reconciled: disposable recovery drill (9 passed), clean and historical-v9 candidate rehearsal, BANK rebuild preservation and rollback, and read-only sole-database inventory.
- [x] Owner scope confirmed: one application database; no separate application development database; Forecast output tables absent from the sole inventoried target.
- [x] No assistant-executable W4 work remains. Future operational migration is a separately authorized operation, not a pending Wave delivery item.
- [x] **W4 CLOSED / RECONCILED.** Tasks 005/011/012 retain PARTIAL status under their broader original Outcomes. Live connection identity caveat and future operational approval gates remain explicit.
- [x] Wave percentage reconciled as NOT BASELINED because no complete authoritative numbered AC denominator has been established.

No operational application database was opened, backed up, restored or migrated.

## W2 final reconciliation — 2026-12-17

- [x] Three owner-run partitions reconciled: **324 passed, 0 failed across 19 unique modules**.
- [x] Reused the current owner read-only inventory for Task 001 configured installed-schema evidence; one application DB and no separate application development DB confirmed.
- [x] No duplicate test run or repeated database inventory requested.
- [x] Task 001 residual source crosswalk/caller/metadata gaps retained as PARTIAL.
- [x] Task 003 sanitized catalog/ticker/legacy-field evidence retained as PARTIAL.
- [x] Task 027 real representative workbook/revision and owner-run ingestion acceptance retained as PARTIAL.
- [x] **W2 CLOSED / RECONCILED.** Discovery 6/6, Delivery 5/5, Reconcile 6/6; Tasks 001/003/027 remain PARTIAL.
- [x] Wave percentage reconciled as NOT BASELINED because authoritative numbered AC denominators are incomplete.

No schema, migration or data mutation was authorized or performed.

## W3 final reconciliation — 2026-12-17

- [x] Owner-run three-part test evidence reconciled: **582 passed, 0 failed across 18 distinct modules**.
- [x] Current-source crosswalk and documentation delivery for Tasks 002/004/008/010 complete.
- [x] Final reconcile criterion resolved as NOT BASELINED; no percentage inferred without formal Task AC denominators.
- [x] Owner-only residuals carried forward: fiscal-calendar policy and approved multi-period workbook; sanitized Report/ReportVersion identity evidence; ShareHistory boundary; CorporateAction writer/caller or explicit no-path confirmation; formal AC baseline authority.
- [x] **W3 CLOSED / RECONCILED** as a source-audit/delivery workstream. Tasks 002/004/008/010 remain PARTIAL.
- [ ] No implementation begins until owner decisions/evidence and formal baseline authority are supplied.

No operational database, migration, SQL or data mutation occurred.

## W5 final reconciliation — 2026-12-17

- [x] Owner-approved shared BANK periodic template scope and million-Rial monetary unit recorded; non-monetary units remain distinct.
- [x] Monthly activity and periodic financial statement standards kept separate.
- [x] All 11 W5 regression modules mapped to successful owner-run W2/W3 partitions; no duplicate rerun required.
- [x] 18/7 monthly Metric/Dimension candidates and 459-cell periodic candidate reconciled without fabricating canonical IDs or bypassing approval.
- [x] D211 correction and nine temporal resolutions explicitly remain report-only; machine-readable candidate JSON unchanged.
- [x] Independent 3/9/12-month samples, Restatement Bridge, supplementary/multi-level scope, Comprehensive Income defect and Postbank identity remain owner evidence gates.
- [x] **W5 CLOSED / RECONCILED.** Tasks 007/022/023 remain PARTIAL; Wave acceptance NOT BASELINED.

No candidate JSON, workbook, code, schema, migration or database was modified.

## W1 final cross-wave reconciliation — 2026-12-17

- [x] Reconfirmed W1 CLOSED / RECONCILED with owner result **179 passed in 3092.75s**.
- [x] Reconciled later W2/W3/W4 overlapping regression evidence without reopening W1 or requesting duplicate tests.
- [x] Reconciled Task 013 AC1–AC6 and Task 017's complete narrative scope to the final owner-verified result; both Tasks are DONE per Master Packet §9.257.
- [x] W1 checklists: Discovery 7/7, Delivery 6/6, Reconcile 6/6; W1 CLOSED. Acceptance remains NOT BASELINED because Task 017 has no numbered AC denominator.

No formal Task status or AC changed; no operational DB or migration was accessed.

## W1 / Task 017 remediation — historical steps superseded by final closure (2026-12-17)

- [x] Corrected the stale nullable-UNIQUE test: it now applies Migration 12 and verifies the partial unique indexes reject duplicate nullable-source rows.
- [x] Added direct-SQL canonical Jalali period INSERT/UPDATE coverage for leap-year and non-leap Esfand 30.
- [x] The final consolidated owner run after F-01 implementation passed 198 tests / 0 failures; the separate rollback-interruption regression passed 1 test.
- [x] Task 013 AC1/F-01 owner decision and forward-only FK parity disposition completed; exact lineage endpoints are clean v20 / historical-v9 v21.
- [x] Task 017 narrative scope and final acceptance matrix reconciled; both member Tasks DONE and W1 CLOSED under Master Packet §9.257. The pending items below are historical and superseded.


## Task 017 — consolidated coverage expansion (2026-12-17)

- [x] Corrected the migration-4 fixture to seed the exact supported migration identities; owner confirmed the preceding revision at 19 passed / 0 failed.
- [x] Expanded CanonicalFinancialPeriod Jalali direct-SQL INSERT/UPDATE coverage to execute through full clean v1–v19 and historical-v9 v1–v20 migration paths.
- [x] Added leap-year, non-leap Esfand 30, invalid month/day, INSERT and UPDATE boundaries.
- [x] Added cross-connection duplicate-source checks for both partial unique indexes installed by Migration 12.
- [x] Asserted exact contiguous migration ledger for both supported histories.
- [x] Final consolidated owner run on the post-F-01 revision: 198 passed / 0 failed in 1037.62s; separate rollback-interruption test: 1 passed.
- [x] Reconcile the final result against Task 013 AC1–AC6 and Task 017's narrative scope. Task 017 remains without a numbered AC denominator; no percentage is inferred.

Task 017 and Task 013 are DONE and W1 is CLOSED under Master Packet §9.257. No operational DB access, migration or write was performed.

## W2–W5 current-status correction — 2026-12-17

The historical final-reconciliation checklist entries above that mark W2, W3, W4 or W5 as CLOSED are superseded by the dated Status correction at the end of each corresponding Wave report and by Master Packet §9.258.

- [x] Preserve the historical owner-test results and completed Discovery/Delivery/Reconcile evidence; do not rerun overlapping modules merely to restate those results.
- [x] Correct the current Wave disposition: **W2, W3, W4 and W5 are OPEN** until every member Task reaches its authoritative Outcome/Acceptance Criteria or receives a formally approved scope disposition.
- [x] Keep all member Task statuses unchanged at PARTIAL; this correction does not promote or close any Task.
- [x] Keep Wave acceptance NOT BASELINED wherever the authoritative numbered Task AC denominator is incomplete.
- [x] Retain owner-only decision/evidence gates and all operational database safety restrictions.

This entry supersedes the older CLOSED / RECONCILED checklist statements for W2–W5; it does not delete or rewrite the historical records.

- [x] Owner-run corrected W2 modules reconciled: `test_migration_2_foreign_key_retrofit.py` **7 passed in 22.40s**, `test_canonical_writer.py` **37 passed in 189.77s**, and `test_task001_compiled_metadata_parity.py` **4 passed in 29.79s** (owner-reported 2026-12-18; tested revision/SHA not supplied).
- [ ] Remaining Task 001 acceptance evidence and owner decisions; do not rerun these corrected modules solely to restate their passing results.


## Task 001 — Company / Industry crosswalk segment (2026-12-17)

- [x] Reconcile Company and Industry ORM columns, nullability, primary keys, foreign keys and delete actions against baseline migration source.
- [x] Reconcile Company ticker and partial codal-symbol unique indexes against clean v9 / historical-v9 v10 migration source; current ORM metadata is aligned.
- [x] Reconcile persistent Industry seed history and mutation/monotonic guards against clean v21 / historical-v9 v22.
- [x] Separate SQL-enforced constraints from application-level seven-code seed policy; no SQL catalog CHECK or FK is claimed.
- [ ] Complete equivalent crosswalk for remaining ORM entities and compiled metadata-vs-physical DDL comparison.
- [ ] Obtain installed-schema evidence for all relevant targets and owner-run verification.
- [ ] Task 001 remains PARTIAL; no AC denominator or Task closure is inferred.

No tests, migrations, PRAGMA or operational database operations were performed.


## Task 001 — FinancialPeriod / Report / ReportVersion crosswalk segment (2026-12-17)

- [x] Reconcile FinancialPeriod columns, FK, date/type CHECKs and compound uniqueness against clean baseline metadata.
- [x] Reconcile Report company/period/self FKs, nullable unique CODAL tracking identity and client-side defaults.
- [x] Reconcile ReportVersion composite version uniqueness, supersedes self-FK and partial current-version index.
- [x] Map clean Migration 1 baseline and Migration 4 duplicate-current preflight/index installation.
- [x] Record historical-v9 baseline dependency and missing continuation-level Migration 4 evidence gate.
- [ ] Verify installed historical-v9 indexes/FKs and complete remaining ORM entity crosswalk / compiled metadata comparison.
- [ ] Obtain owner-run verification; Task 001 remains PARTIAL.

No tests, migrations, PRAGMA or operational database operations were performed.


### Task 001 — current-source crosswalk progress (2026-12-17)

Third entity segment completed in source documentation: RawFinancialFact, FinancialMetric, MappingRule, MappingDecision, NormalizedFinancialFact, NormalizedFinancialFactInput, DerivedFinancialFact and DerivedFinancialFactInput. See `database/reports/WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence` and Master Packet §9.270. Clean Migration 1–3 creation and clean v20 / historical-v9 v21 F-01 FK retrofit are mapped. Remaining: other model families, repository-wide caller inventory, compiled-metadata comparison, historical-v9 foundational-schema evidence and owner installed-schema evidence. Open candidates (derived-input nullable UNIQUE behavior; fractional-capable Numeric columns versus BANK integer policy; normalization_rule_id without FK target) are recorded for approved disposition. Task 001 remains PARTIAL.


### Task 001 — canonical and template source crosswalk progress (2026-12-17)

Fourth segment completed in static source documentation: canonical approvals, identity bindings, reports/versions, fiscal calendars, ingestion audits, periods, dimensions, facts/provenance, and all Template Catalog entities. See `WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence` and Master Packet §9.271. Clean canonical/catalog creation is v9/v13; historical-v9 is v10/v14; later guards/scope operations map through clean v19 / historical-v9 v20. Remaining: other model families, full caller inventory, compiled metadata comparison and owner installed-schema evidence. Task 001 remains PARTIAL.

- [x] Complete current-source entity crosswalk segments for Company/Industry, FinancialPeriod/Report/ReportVersion, financial/mapping/provenance, Canonical/Template Catalog, and Market/FX/Share/Forecast in WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence.
- [x] Consolidate historical ORM/DDL discrepancy dispositions against W1 owner-verified F-01/F-02/F-03 corrections; do not carry resolved findings as open defects.
- [x] Add reproducible disposable compiled Base.metadata ↔ migration structural-parity and clean/historical-v9 constraint-inventory tests; owner-reported `test_task001_compiled_metadata_parity.py`: **4 passed in 29.79s** (2026-12-18).
- [x] Complete and owner-verify the focused normalized physical-constraint inventory ↔ compiled ORM declaration comparator on disposable clean-v22 and historical-v9-v23 fixtures: **5 passed**, both `differences` arrays empty. Trigger/view policies remain a separate inventory. Overall G-07 remains PARTIAL for policy and acceptance dispositions.
- [ ] Finish Market/FX/Share/Forecast repository-wide reader/writer/import/downstream caller inventory; separate static findings from dynamic/external deployment callers.
- [ ] Owner evidence still required: live process DB identity/additional deployment scope; explicit G-05 decision resolving §9.50 canonical-only versus §9.278/current-code legacy fallback and legacy retention; G-06 front-end Feed Profile linkage plus changed-payload/revision and time semantics. External publisher/URL proof and a separate FREE_MARKET schema/parser are NOT prerequisites under §9.31; FREE_MARKET sample bytes may still be supplied as an owner-run test fixture.
- [ ] Map final evidence to the authoritative Task 001 Outcome/AC source and reconcile all closure criteria. Task 001 remains PARTIAL.

- [x] Map static in-repository MarketDaily, FXRate, legacy/canonical ShareHistory and Forecast read/write callers; see DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md.
- [ ] Obtain owner confirmation for external hosts, dynamic imports, scheduled jobs and deployed downstream consumers not visible in repository source.
- [x] Implement the owner-authorized Stage 5 default reader selection: use canonical manual observations visible at the forecast cutoff; retain the legacy ShareCountHistory/CorporateAction path only when no canonical observation is visible; fail closed on incomplete canonical coverage. Focused owner run: 24 passed in 3.03s (2026-12-18).
- [x] Owner selected Task 010 option A: manual audited share action outside the feed/IngestionRun lifecycle; require operator identifier, reason and service-generated UTC time; caller/UI owns transaction.
- [x] Add `recorded_by` and `change_reason`, database insert guard (clean migration 22 / historical-v9 migration 23), UI inputs/display, service validation and focused regression tests. Operator identifier is manually supplied, not authenticated; no active CorporateAction writer was found.
- [x] Owner-run focused verification of migration lineage, service validation and UI tests: **32 passed in 4.17s** across `test_canonical_share_history.py`, `test_share_history_ui.py`, and `test_task001_compiled_metadata_parity.py` (owner-reported 2026-12-18; tested revision/SHA not supplied).
- [ ] Remaining cross-feed lifecycle/retry acceptance and owner-only evidence; Task 010 remains PARTIAL. Operator identifier is manually supplied, not authenticated.

- [x] Add and owner-verify disposable clean-v22 versus historical-v9-v23 SQLite constraint inventory comparison covering defaults, CHECK/UNIQUE, indexes, PK/FK, triggers and views; focused comparator result is 5 passed in 2.35s, with both ORM_DDL_AUDIT difference arrays empty.
- [x] Compare normalized physical constraint inventory directly against compiled ORM declarations; focused owner verification passed with no unresolved ORM/physical deltas in either disposable lineage. Retain G-07 PARTIAL for migration-policy disposition and remaining owner acceptance evidence.

## 2026-12-18 — W2 owner test remediation

- [x] Review owner-provided temp.md failures.
- [x] Correct Migration-2 test expectation: baseline seed-history table exists before Migration 21; guard triggers are the Migration-21 delta.
- [x] Correct Migration-9 duplicate fixture to use distinct globally unique tickers with duplicate CODAL symbols.
- [x] Correct Task001 clean/historical-v9 parity to explicitly allow only the two documented historical-v9 raw_financial_facts source metadata columns.
- [x] Owner rerun reconciled for all three corrected modules: Migration-2 retrofit **7 passed in 22.40s**; canonical writer **37 passed in 189.77s**; Task001 compiled metadata parity **4 passed in 29.79s**.
- [x] No duplicate rerun requested; results are owner-reported and tested local revision/SHA was not supplied.
- Status unchanged: Task001 PARTIAL; W2 OPEN. No operational database operation performed.


## 2026-12-18 — Task 010 manual share audit verification

- [x] Owner-reported focused verification: **32 passed in 4.17s** across canonical share history, share-history UI, and Task 001 compiled metadata parity modules.
- [x] Clear the focused migration/service/UI test gate for the clean-v22 / historical-v9-v23 manual audit implementation.
- [ ] Retain Task 010 PARTIAL for remaining cross-feed lifecycle/retry acceptance and owner-only evidence; manually entered operator identifiers are not authenticated.
- [x] No operational database migration, backup/restore, or data mutation is implied or recorded.

The tested local Git revision/SHA was not supplied; no revision attribution is inferred.


## 2026-12-18 — W2 corrected-module owner verification reconciliation

- [x] Reconcile owner-reported corrected Migration-2 retrofit result: **7 passed in 22.40s**.
- [x] Reconcile owner-reported corrected canonical-writer result: **37 passed in 189.77s**.
- [x] Reconcile owner-reported corrected Task001 compiled metadata parity result: **4 passed in 29.79s**.
- [x] Supersede the prior pending-rerun checklist item; no duplicate run is requested for these same corrected modules.
- [ ] Keep Task 001 PARTIAL / W2 OPEN for remaining ORM/DDL difference dispositions, external/deployed caller evidence, share policy and feed profile/revision evidence, and authoritative Task outcome reconciliation.

The tested local Git revision/SHA was not supplied. These are owner-reported disposable-test results only; no operational database was accessed or changed.


## 2026-12-18 — G-07 source audit refinement

- [x] Review current compiled-metadata parity test boundary: structural table/column/PK/FK checks plus clean-v22 vs historical-v9-v23 physical inventory equality; no direct normalized ORM-to-physical comparison is currently implemented.
- [x] Record source-evidenced G-07 difference classes in WAVE_W2_REPORT.md — absorbed ORM/migration parity evidence: Market/FX CHECK-vs-trigger enforcement; migration-owned share-audit and Industry seed-history triggers; client-side defaults versus physical server defaults. CanonicalApproval server defaults are aligned in current ORM source (P-A03 corrected).
- [ ] Implement and owner-verify normalized all-table ORM declaration ↔ physical DDL inventory for both disposable migration lineages, with a reviewed disposition for every delta.
- [ ] Keep G-07 PARTIAL; do not treat clean-vs-historical lineage equality or the existing 4-pass owner run as ORM-vs-DDL equivalence.
- [ ] Separately resolve/accept P-A01 migration-2 FK omission and P-A06 nullable CHECK/preflight candidate; this source audit does not close either.
- No tests, migrations, PRAGMAs or operational database actions were performed for this source audit.


### G-07 source reconciliation — 2026-12-18

- Corrected the current ORM parity matrix: the prior P-A03 CanonicalApproval server-default mismatch is resolved in current `src/models/canonical.py` because both `scope_json` and `is_active` now declare `server_default` matching migration DDL. Do not retain P-A03 as an open current-source discrepancy.
- Reconfirmed current migration endpoints: clean lineage v22; historical-v9 continuation v23. Older v19/v20 references in historical report sections are superseded for current execution.
- G-07 remains PARTIAL: existing tests compare structural shape and cross-lineage physical inventories, but do not yet provide a complete normalized comparison of ORM CHECK/UNIQUE/INDEX/server-default declarations against physical DDL plus a separately classified trigger-policy inventory.
- Known distinctions remain separately tracked: Market/FX Jalali CHECK-vs-trigger enforcement; canonical share audit trigger with nullable legacy-compatible columns; IndustryCatalogSeedHistory mutation guards; P-A01 legacy FK retrofit/pre-v2 fixture; P-A06 nullable CHECK/preflight behavior.
- No test, migration, PRAGMA, or operational database was executed or inspected during this source-only reconciliation. Owner-run verification is still required for any new comparator implementation.


### G-07 comparator source increment — 2026-12-18

- Added a normalized ORM-vs-physical SQLite inventory helper to `src/tests/test_task001_compiled_metadata_parity.py`: CHECKs, UNIQUE constraints, indexes/partial predicates, and server defaults are compared independently.
- Trigger/view SQL remains a separate physical policy inventory; it is not treated as an equivalent CHECK constraint.
- Deltas remain explicitly `UNCLASSIFIED` until evidence-based disposition; no broad allowlist was introduced. The test prints categorized JSON audit lines for both lineages; use `pytest -s` to capture them.
- Added a disposable comparator test for both clean-v22 and historical-v9-v23 fixtures. It has not been run in this increment; owner review of emitted differences remains pending.
- G-07 remains PARTIAL until the owner runs the focused parity suite, reviews every emitted delta, and approves or corrects the individual dispositions.


### G-07 comparator reconciliation — 2026-12-18

- [x] Reconcile SQLite unnamed table-level UNIQUE constraints via `PRAGMA index_list/index_info` so they compare by column signature with ORM-declared unnamed UniqueConstraints.
- [x] Declare the two Migration 12 `DerivedFinancialFactInput` partial unique indexes in ORM metadata with matching SQLite predicates.
- [x] Normalize SQLite boolean predicate spellings `IS TRUE/IS FALSE` against `IS 1/IS 0` without dropping index identity, uniqueness, columns, or predicate from comparison.
- [x] Make the comparator fail if any unexplained ORM/physical contract deltas remain after those explicit equivalence rules.
- [x] Owner-run focused verification on clean-v22 and historical-v9-v23 disposable fixtures: `pytest -s src/tests/test_task001_compiled_metadata_parity.py -q` — **5 passed in 2.35s**; both `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` report `differences: []`. The tested local revision/SHA was not supplied.


### G-07 comparator predicate qualification correction — 2026-12-18

- [x] Reconcile the latest owner-provided `temp.md` output: one repeated failure remains in `report_versions.uq_report_current_version`; four other tests passed (focused result: **1 failed, 4 passed**).
- [x] Add table-specific normalization for SQLite partial-index predicates only; strip the exact current table qualifier without changing the predicate expression or other index signature fields.
- [x] Keep general CHECK/default SQL normalization unchanged; do not introduce a broad qualifier-removal rule or allowlist.
- [x] Reconcile the post-correction owner rerun: **5 passed in 2.35s**, with zero comparator differences on both clean-v22 and historical-v9-v23 fixtures; the `report_versions.uq_report_current_version` predicate mismatch is resolved.
- [x] Close the focused normalized ORM↔physical comparator verification gate based on owner-reported disposable-fixture evidence.
- [ ] Keep overall G-07 and Task 001 PARTIAL pending remaining policy dispositions, owner-only evidence, and authoritative Task acceptance reconciliation.

No tests, migrations, PRAGMAs or operational database actions were performed by this source update.


## 2026-12-18 — G-07 comparator owner verification reconciliation

- [x] Reconcile `temp.md`: `pytest -s src/tests/test_task001_compiled_metadata_parity.py -q` — **5 passed in 2.35s**.
- [x] Confirm `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` each report an empty `differences` array.
- [x] Supersede the prior pending-rerun item and clear the focused normalized ORM-to-physical comparator verification gate.
- [ ] Keep overall G-07 / Task 001 PARTIAL for remaining migration-policy/acceptance dispositions, external/deployed caller confirmation, legacy share-data disposition, actual Market/FX feed profile/revision evidence, and authoritative Task Outcome/AC reconciliation.
- [x] Record that the tested local Git revision/SHA was not supplied; no revision attribution is inferred.

Owner-reported disposable-fixture test evidence only. No operational database, migration, PRAGMA, or data mutation was performed.


## 2026-12-18 — G-06 owner decisions: Market CSV and historical imports

- [x] Owner confirmed one `market_identity` per company for V1; profile identity fields accepted.
- [x] Owner designated repository file `saman_price_history.csv` as the standard real-world price-history CSV.
- [x] Persist all CSV columns except `Final` and `Market`: `J-Date, Open, High, Low, Close, Volume, Value, No, Ticker, Name`. Reconcile parser, ORM and writer; prior non-persistence assumption for optional OHLC fields is superseded.
- [x] Permit historical reports and missing-date backfills regardless of whether their dates precede the latest stored date; no latest-date watermark.
- [x] Reject any already-existing economic key/date as duplicate-key error regardless of payload equality; never persist a Duplicate row/history entry.
- [x] Route changed payload for an existing key only through approved correction workflow (prior-record reference, reason, authorized actor, server UTC recorded time).
- [ ] Implement and test out-of-order historical imports, gap filling, duplicate-key rejection and correction flow. No code/schema/tests changed or executed by this decision record.


## 2026-12-18 — G-06 implementation increment: Feed Profile and Market/FX V1

- [x] Add FeedProfile / FeedProfileVersion ORM catalog and typed Market/FX subtype models.
- [x] Enforce one logical Market profile per company, immutable profile identity, one approved version, explicit same-profile supersession, and immutable approved config.
- [x] Add deterministic config canonicalization/fingerprint and exact-scope CanonicalApproval lifecycle/resolver. Resolution requires explicit version number; no implicit latest selection.
- [x] Add server-generated UTC approval/retirement timestamps and actor injection contract. Authenticated host-principal integration remains OPEN; repository does not authenticate actor strings.
- [x] Add nullable IngestionRun profile-version FK and SQLite guards for approved, non-revoked profile/domain binding. Legacy rows remain NULL; no backfill or profile seeding.
- [x] Add profile-bound Market CSV and FX XLSX V1 entrypoints. Market profile company_id is authoritative and ticker mismatch rejects without redirect. FX V1 permits only FREE_MARKET/EXCHANGE_CENTER USD/IRR SELL with TOMAN×10 / RIAL×1; generic six-type FX contract preserved.
- [x] Reconcile Market CSV persistence: raw J-Date and Jalali components, Open/High/Low/Close, Volume, Value, No, Ticker, Name; Final and Market excluded. Add MarketDaily source_jalali_date/source_ticker/source_name.
- [x] Normal Market ingestion rejects every existing economic key regardless of payload equality and still accepts historical missing-key dates without a latest-date watermark.
- [x] Add tests for pure contract, repository/approval/supersession, Market/FX profile admission, historical backfill, duplicate rejection and migration guards.
- [x] Register clean migrations v23-v24 and historical-v9 continuation v24-v25; update metadata-parity endpoints to clean v24 / historical-v9 v25.
- [ ] Run disposable migration rehearsals on both clean and historical-v9 lineages; record FK/integrity checks, ledger continuity and trigger inventory.
- [ ] Owner-run focused Feed Profile, Market/FX and Task001 parity tests, then full pytest suite; record tested source SHA and outputs. No tests have been run in this increment.
- [ ] Integrate authenticated approver principal and UI/entrypoint registration.
- [ ] Implement approved changed-payload correction workflow for existing Market keys (prior-row reference, reason, authorized actor, server UTC time).
- [ ] Supply actual approved profile definitions and activation evidence; no profile seeds or historical run backfill are authorized.

G-06 and Tasks 009/025 remain PARTIAL. Source implementation is not migration execution, test pass, authenticated approval, or production activation evidence.

 
## 2026-12-18 — G-06 audited Market correction workflow source increment

- [x] Add append-only `MarketDailyCorrection` referencing the exact prior MarketDaily row.
- [x] Capture exact prior/corrected payload snapshots, mandatory reason, injected authorized actor and server-generated UTC recorded time.
- [x] Add explicit `correct_market_daily` transaction service; normal ingestion remains duplicate-key rejecting.
- [x] Add SQLite guards for exact audited payload updates, immutable economic identity and append-only correction history.
- [x] Register clean migration v25 and historical-v9 continuation v26; exclude correction table from baseline bootstrap.
- [x] Add focused correction tests and advance Task001 parity endpoints.
- [ ] Integrate host authentication and authorization for the actor principal; current actor is caller-injected, not authenticated.
- [ ] Run owner-side focused correction/profile tests, both disposable migration rehearsals, parity comparison and full pytest; record exact tested SHA/results. No tests or migrations have been executed for this increment.
- [ ] Review complete diff and resolve any owner-run failures before considering G-06 closure.

G-06 and Tasks 009/025 remain PARTIAL. Source implementation does not constitute migration execution, test pass, authenticated approval or production activation.


## 2026-12-18 — G-06 correction authorization boundary

- [x] Remove free-form `authorized_actor` argument from Market correction service.
- [x] Require `MarketCorrectionAuthorizer` protocol and derive actor identity from its authorization call.
- [x] Fail closed on denied authorization and blank actor identity.
- [x] Add tests for authorization denial, missing actor identity and caller-forged actor argument.
- [ ] Implement a concrete authorizer backed by the host's authenticated principal and permission policy.
- [ ] Run focused tests, migration rehearsals, parity comparison and full pytest; record tested source SHA.
- [ ] Do not enable correction workflow in production before concrete host authorization exists.

Current repository shell has no authentication/session/role subsystem. The protocol is an integration boundary only, not production authentication evidence. G-06 remains PARTIAL.


## 2026-12-18 — In-app authentication foundation for G-06

- [x] Add local application-user model with PBKDF2-HMAC-SHA256 salted password hashes.
- [x] Add database-backed random 8-hour login sessions; persist only token SHA-256 digests.
- [x] Add five-failure / 15-minute account lockout.
- [x] Add one-time first-ADMIN bootstrap command with hidden password prompt and migration upgrade.
- [x] Add modal desktop login before exposing the application shell.
- [x] Add ADMIN-only user provisioning UI with ADMIN / MARKET_APPROVER / VIEWER roles.
- [x] Revalidate live session, active account and current role for user provisioning and Market correction authorization.
- [x] Add logout revocation and database guards for immutable session identity/expiry and one-way revocation.
- [x] Register clean migration v26 and historical-v9 continuation v27; exclude auth tables from metadata bootstrap.
- [x] Add authentication and UI tests; advance migration parity expectations.
- [ ] Owner runs authentication/UI/correction focused tests, both migration rehearsals, parity comparison and full pytest; record tested SHA/results.
- [ ] Owner performs first-admin bootstrap only after verifying SQLite file permissions and backup/recovery procedure.
- [ ] Add password reset/recovery and account disable/role-change workflows with audit trail before broader operational rollout.
- [ ] Add the Market correction UI; the correction service is authorized but not yet exposed as an application screen.

G-06 remains PARTIAL. The code is not yet validated by an executed test run or migration rehearsal.


## 2026-12-18 — Feed Profile service authorization integration

- [x] Require a live ADMIN principal for Feed Profile creation and draft-version creation (`feed_profile.manage`).
- [x] Require a live ADMIN or MARKET_APPROVER principal for approval and retirement (`feed_profile.approve`).
- [x] Derive Feed Profile audit actor IDs from the current database user; do not accept caller-asserted actor strings for lifecycle operations.
- [x] Revalidate session digest, expiry, revocation, account active state and current role at each privileged repository operation.
- [x] Add/adjust repository tests for missing principal, VIEWER denial and MARKET_APPROVER least-privilege behavior.
- [ ] Owner runs `pytest -q src/tests/test_authentication.py src/tests/test_feed_profile_repository.py src/tests/test_application_shell.py` and reports output plus tested source SHA.
- [ ] Owner runs clean/historical migration rehearsals, parity comparison and full pytest after focused tests pass.

No Feed Profile administration UI was added. These source and test changes have not been executed by the assistant. G-06 remains PARTIAL.


## 2026-12-18 — Task 001 migration endpoint refresh

- [x] Re-read the current migration registry after the Feed Profile, Market CSV, Market correction and application-authentication increments.
- [x] Update Task 001's current source endpoint record to clean v26 / historical-v9 v27.
- [x] Confirm the parity test source now targets clean-v26 / historical-v9-v27 disposable fixtures.
- [ ] Obtain the focused owner-run normalized comparator result for these current endpoints. The prior 5-pass / empty-delta output is retained as historical v22/v23 evidence and is not promoted to v26/v27 verification.
- Task 001 remains PARTIAL; W2 remains OPEN. Static source inspection only; no tests, migrations, PRAGMAs or operational database actions were performed.


## 2026-12-18 — Task 001 current v26/v27 comparator owner verification

- [x] Reconcile owner-run `python -m pytest -s src/tests/test_task001_compiled_metadata_parity.py -q`: **5 passed in 2.72s**.
- [x] Confirm clean-v26 and historical-v9-v27 `ORM_DDL_AUDIT` summaries both report empty `differences` arrays.
- [x] Confirm each lineage emits 121 triggers and zero views, and both normalized trigger/view inventories are exactly equal.
- [x] Close the focused current-endpoint comparator execution gate; prior v22/v23 evidence is superseded for current endpoint verification.
- [ ] Keep G-07 / Task 001 PARTIAL for remaining migration-policy dispositions, P-A01/P-A06, owner-only data/feed/caller/live-connection evidence, and authoritative Outcome/AC reconciliation.
- Tested local Git SHA was not supplied; no revision attribution is inferred. Owner-run disposable-fixture test only; no operational DB access, migration or data mutation.


## 2026-12-18 — P-A01 / P-A06 source coverage reconciliation

- [x] Confirm P-A01 forward retrofit exists as clean v20 / historical-v9 v21; current dedicated tests cover all three FK definitions/actions, orphan preflight, object/data/sequence preservation, clean/historical migration ledger placement and interruption rollback on disposable fixtures.
- [x] Confirm P-A06 nullable-integrity guards exist as clean v19 / historical-v9 v20; dedicated tests cover six exact NULL cases with direct-SQL INSERT/UPDATE, trigger-specific error attribution, valid controls, metadata-created/clean-v26/historical-v9-v27 fixtures, and preflight no-partial-install behavior.
- [ ] Obtain owner-run current-checkout results for pytest -q src/tests/test_migration_2_foreign_key_retrofit.py and pytest -q src/tests/test_schema_integrity_parity.py, with tested source SHA. The latest temp.md comparator result (5 passed) does not cover these modules.
- Implementation/source coverage is reconciled; do not mark P-A01/P-A06 runtime acceptance closed until the dedicated owner-run evidence and remaining Task001 acceptance dispositions are complete. Task001 PARTIAL; W2 OPEN.


## 2026-12-18 — P-A01 / P-A06 owner regression evidence

- [x] Owner-run dedicated regression modules on checkout `fdf9026fd677c93eed66ef213e7b148a013d0b05`: `python -m pytest -q src/tests/test_migration_2_foreign_key_retrofit.py src/tests/test_schema_integrity_parity.py` — **57 passed in 9.35s**.
- [x] Focused runtime evidence gate for P-A01/P-A06 source regression coverage satisfied on the stated local checkout.
- [ ] Remaining Task001/G-07 policy, legacy Share, Feed Profile/source revision, external/deployed caller/live-connection scope, and authoritative Outcome/acceptance-criteria reconciliation remain open. Task001 PARTIAL; W2 OPEN.


### Task 039 — DB-IMPL-004 — Synthetic SQLite Schema Inventory Prototype
**Formal status:** DONE · **Wave:** Phase B tooling foundation (synthetic-only) · **AC: 8/8**
- [x] Freeze DB-DES-059 implementation contract and explicit exclusions.
- [x] Implement capability profile from the active SQLite connection.
- [x] Implement read-only catalog inventory API with fixed SQL and safe identifier quoting.
- [x] Capture table/index/FK metadata using supported introspection interfaces.
- [x] Separate integrity_check and foreign_key_check diagnostics.
- [x] Implement bounded no-input CLI using only a self-created disposable fixture.
- [x] Add deterministic report serialization and fail-closed unsupported-capability behavior.
- [x] Add synthetic-only safety/regression tests; enforce in-memory/private-temp connection scope and reject user-supplied DB paths and ATTACH.
- [x] Latest GitHub Actions run 50687060482 on commit b765d051758af3d4782fe04a0e47805ddb6e3542: 14 passed in 0.10s, no warnings.
- [x] Review complete Task 039 diff and reconcile all eight ACs against DB-DES-059 and §9.339.

**Boundary:** this DONE status applies only to the synthetic prototype. No project DB/backup/snapshot/WAL/SHM, filesystem discovery, data invariant execution, virtual-table content reads, migration, restore, Recovery or production Phase B acceptance. G1–G10 and historical-v9 v28 forward-upgrade hold remain unchanged.

**Explicit boundary:** no project database, backup, snapshot, WAL/SHM, filesystem discovery, data invariant execution, virtual-table content read, migration, restore, Recovery or production Phase B acceptance. G1–G10 and historical-v9 v28 forward-upgrade hold remain unchanged.


### Task 040 — DB-TEST-001 — Current Migration Head and Company Pre-registration Test Reconciliation
**Formal status:** DONE · **AC: 4/4** · **Wave:** CI contract reconciliation
- [x] Inventory stale migration-head assertions; preserve intermediate-version tests.
- [x] Update clean/historical expected endpoints to clean-v27 / historical-v9-v28 where they target current heads.
- [x] Update register_company tests with explicit required onboarding/share fields and required fixture tables.
- [x] Update successful CODAL ingestion fixtures to use complete user-entered company pre-registration.
- [x] Preserve negative readiness tests and validation-order/atomicity assertions.
- [x] Add a dedicated CI step for the 14 affected modules.
- [x] Latest focused modules: 163 passed in 19.25s on commit b765d051758af3d4782fe04a0e47805ddb6e3542.
- [x] Full repository suite: 2835 passed in 65.72s, zero warnings/failures/errors on the same commit.
- [x] Confirm no production behavior was weakened; no production service/model/migration code changed.

**Boundary:** test/fixture/CI reconciliation only. No operational DB/backup/snapshot/WAL/SHM access or migration execution.

**Explicit boundary:** tests/fixtures only unless a separately evidenced source defect is found. No operational DB/backup/snapshot/WAL/SHM access or migration execution.


### Task 041 — DB-IMPL-005 — Synthetic Market/FX Jalali Query Harness
**Formal status:** OPEN · **AC: 7/8** · **Wave:** G2 / synthetic verifier tooling
- [x] Consolidate DB-DES-062 and DB-DES-064 into immutable DB-DES-068 query contract version 1.0.0-draft.4, including exact envelope, 14 expected case families/subcases, type semantics, SET_EQUALS allowlist/equality semantics (DB-DES-065), ordering and fail-closed behavior; preserve all prior drafts.
- [x] Implement only the fixed query ID/version through the private statement allowlist and fixed SQL; reject caller SQL, identifiers, fragments, comparator and filesystem paths. Verified by source review and focused tests.
- [x] Enforce synthetic-only disposable in-memory SQLite; reject caller connections, operational/backup/WAL/SHM paths, ATTACH and external files. Verified by focused rejection tests.
- [x] Implement exact schema/runtime-type/tuple/calendar/result semantics from DB-DES-068, with no coercion and no partial output on failure. Verified by focused expected-result and fail-closed tests.
- [x] Add independent C01–C14 expected-result tests, including exact violation sets and deterministic ordering. Owner-run focused module: 25 passed.
- [x] Prove read-only behavior at runtime (DDL/DML/PRAGMA mutation/extension loading/ATTACH and caller-controlled SQL/path rejection); prove the fixture is unchanged. Owner-run focused module passed all 25 tests, including read-only and isolation rejection cases.
- [x] Add a dedicated focused CI step; run the focused synthetic suite and full repository suite. GitHub Actions run **50762891684**, tested commit **1cac72f002125c21faaca87ee5eb01a7adb69d50**: Task 041 focused **25 passed / 0.08s**; full suite **2860 passed / 63.37s**; no pytest failures; runner emitted a Node.js 20 deprecation warning. Owner-run local results on the same updated checkout: focused **25 passed / 0.60s**; full src/tests **2861 passed / 119.22s**.
- [ ] Complete independent review and DB-DES-060 admission reconciliation; keep Registry admission and all operational gates closed unless separately approved.

**Boundary:** synthetic current-state only. No operational database, backup, snapshot, WAL/SHM, owner data, migration, restore or Recovery. No historical cutoff/retroactivity inference; missing temporal/lineage evidence remains INDETERMINATE. G2 OPEN; Phase B NOT READY; historical-v9 v28 forward-upgrade HOLD.

**Dashboard:** 14 DONE / 26 PARTIAL / 1 OPEN across 41 Tasks; weighted progress 65.85% (≈66%).


**Task 041 verification note (2026-12-21):** syntax correction committed as 1cac72f002125c21faaca87ee5eb01a7adb69d50. GitHub Actions run **50762891684** completed successfully on that commit; its focused Task 041 step passed 25 tests and the full repository suite passed 2860 tests. Owner reported local focused 25 passed and full src/tests 2861 passed. AC2–AC7 are closed for the synthetic implementation and test/CI scope; AC8 independent review and DB-DES-060 admission reconciliation remain open. This does not authorize Registry admission, operational queries, Phase B, migrations, restore or Recovery.

**Task 041 latest-head verification note (2026-12-21; supersedes the earlier 25-test evidence):** On master commit `fcd46fd665363b82c84567ccc0826f265554ff72`, owner reported focused **26 passed in 0.49s** and full `src/tests` **2862 passed in 114.48s**. GitHub Actions run **50764915958** on the exact commit passed Task 039 (**14/0.10s**), Task 040 (**163/12.18s**), Task 041 (**26/0.06s**) and the full suite (**2861/40.14s**). Both environments passed; preserve the one-test total-count difference without inventing a cause. Independent review fixes on this head reject ordinary caller-created in-memory SQLite connections before query-only activation and make the query allowlist/fixed SQL mappings immutable under normal module use. AC2–AC7 remain complete; AC8 remains open because the exact DB-DES-060 admission package is not yet reconciled and C14's public API argument rejection versus BLOCKED-envelope expectation needs explicit disposition. Formal status remains **OPEN · 7/8**; Registry admission NOT APPROVED; G2 OPEN; Phase B NOT READY; historical-v9 v28 HOLD.


**DB-DES-060 reconciliation update (2026-12-21):** Assistant-side cross-review located `database/reports/DB_DES_060_G2_QUERY_REGISTRATION_ADMISSION_CONTRACT_2026-12-21.md` and reconciled all 14 §4 admission requirements against DB-DES-068, source, tests and latest evidence. Fixed identity/allowlist, schema dependency checks, runtime read-only/isolation tests, zero-parameter dispatch, result/failure contracts, C01–C14 vectors, comparator and version immutability are evidenced for the synthetic-only harness. Historical cutoff and legacy policy are deliberately unresolved and cannot be inferred; therefore no operational Registry promotion. **AC8 remains open**: C14's contract calls for a BLOCKED envelope, while extra args to the public zero-argument Python API currently produce a pre-entry TypeError; a separate independent reviewer sign-off is also not evidenced. This review does not mark AC8 complete.

**C14 implementation update (2026-12-21; test/CI verification pending):** The public API now converts attempted caller SQL, path or connection inputs into the exact empty `BLOCKED` envelope required by DB-DES-068 C14. The inputs are not used or forwarded; diagnostic labels remain test-side. Implementation commit `abd62883dff9aa682c0f543c47359c58d4238587`; regression test commit `101e4edcabcbdd03e89b3e5ffeef97d5985d6bd7`. This addresses the previously recorded C14 result-envelope discrepancy at source level. Re-run focused and full tests plus CI on the new head before claiming AC2–AC7 remain verified. AC8 remains open for independent reviewer sign-off; Task 041 stays OPEN · 7/8 and Registry admission remains NOT APPROVED.


## W1 current-status reconciliation — 2026-12-21

The final owner-run evidence and acceptance disposition in Master Packet §9.257 supersede the earlier W1 checklist statements that kept Task 013/017 PARTIAL or W1 OPEN. Task 013 / DB-MIG-003 is DONE (AC1–AC6); Task 017 / DB-TEST-001 is DONE against its finite narrative scope; W1 is CLOSED. The final eight-module owner run was 198 passed / 0 failed in 1037.62s, with a separate rollback-interruption test of 1 passed. W1 acceptance remains NOT BASELINED because Task 017 has no numbered AC denominator. This is a status reconciliation only; no test or database operation was performed here.


# Legacy Current State snapshot — absorbed 2026-12-21

This dated navigation/status summary is retained as historical provenance only; its current facts are consolidated in Master Packet §§1.1–1.3.

# وضعیت فعلی پروژهٔ Database

**آخرین بازبینی مستندات:** 2026-12-21  
**نقش این سند:** خلاصهٔ مدیریتی و نقطهٔ شروع مطالعه؛ این سند جایگزین قرارداد معماری یا مرجع رسمی وضعیت Taskها نیست.

## 1. از کجا شروع کنیم؟

برای ادامهٔ کار، این مراجع را به‌ترتیب بخوانید:

1. [این سند — وضعیت فعلی Database](Master Packet §§1.1–1.3): خلاصهٔ مدیریتی و نقطهٔ شروع.
2. [Database Architecture](../12_Database_Architecture_V1.1.md): قراردادها و تصمیم‌های معماری مصوب.
3. [Master Working Packet](DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md): تنها مرجع رسمی Outcome، AC، وابستگی و وضعیت Taskها.
4. [Task Checklist Register](legacy checklist snapshot in this Work Log; live checklists are in Wave Reports): چک‌لیست اجرایی Taskها؛ بدون اختیار تغییر وضعیت رسمی.
5. [Wave Execution Plan](WAVE_EXECUTION_PLAN_V1.md): تخصیص و ترتیب Waveها.
6. [Wave Reports](Wave Plan §5): شواهد و تاریخچهٔ اجرای هر Wave.
7. [DB Work Log](DB_WORK_LOG.md in database root): تاریخچهٔ عملیات؛ نه مرجع وضعیت یا پذیرش.

**قاعده:** اگر این خلاصه با Architecture یا Master Packet اختلاف داشت، Architecture برای قرارداد مصوب و Master Packet برای وضعیت رسمی Taskها مرجع است. گزارش‌های دیگر فقط شواهد تخصصی‌اند.

## 2. تصویر کلی وضعیت

آخرین داشبورد رسمی Master Packet در 2026-12-21:

- 41 Task رسمی
- 14 DONE
- 26 PARTIAL
- 1 OPEN
- امتیاز وضعیت‌وزنی: 65.85% (تقریباً 66%)

روش محاسبه: DONE = 100، PARTIAL = 50 و OPEN/BLOCKED/STALLED = صفر. این شاخص درصد تکمیل واقعی پروژه یا درصد پذیرش Waveها نیست. Task 039 و Task 040 در دامنهٔ محدود خود DONE هستند؛ Task 041 / DB-IMPL-005 در وضعیت OPEN · 7/8 AC قرار دارد.

**تطبیق نهایی شمارش (2026-12-13):** دو شناسهٔ 036 و 037 در فهرست شماره‌دار اولیه جا افتاده بودند، اما دو workstream اجرایی متناظر در Master Packet وجود داشتند: Task 036 = DB-IMPL-001 (§9.45–§9.49؛ canonical database و Excel Writer) و Task 037 = DB-IMPL-003 (§9.50؛ canonical share history). هر دو به‌عنوان PARTIAL در فهرست رسمی و Waveهای W8/W7 ثبت شدند. داشبورد 12 DONE / 26 PARTIAL / 0 OPEN از 38 Task بدون تغییر ماند؛ DB-DES-036/037 همچنان فقط شناسهٔ سند طراحی‌اند.

## 3. چه چیزهایی تا امروز به دست آمده‌اند؟

### 3.1 قراردادها و تصمیم‌های پایه
- قرارداد منطقی canonical financial input در DB-DES-001 تدوین و در Architecture تثبیت شده است.
- تمایز Source Header، Standard Header، Label/Category، Metric و Mapping Rule تعریف شده است.
- قرارداد دورهٔ مالی شامل تقویم جلالی، INSTANT/DURATION، YTD/STANDALONE، دورهٔ اختصاصی هر Fact، comparative و PIT مستند شده است.
- قراردادهای Market، FX، Share و CorporateAction و قواعد واحد/تبدیل ارز تدوین شده‌اند.
- قرارداد اتمیک بودن ingestion، چرخهٔ IngestionRun، idempotency و رفتار failure/retry تعریف شده است.
- مسیر هدف Excel/CSV تا canonical FinancialFact، همراه با مرزهای structural، semantic، temporal، value validation، provenance و admission تعریف شده است.
- دامنهٔ جاری ورودی صورت‌های مالی روی Excel/CSV است؛ مسیر PDF بازنشسته شده است.

### 3.2 پیاده‌سازی و اعتبارسنجی انجام‌شده
- DTO مشاهدهٔ Excel و Reader مبتنی بر openpyxl پیاده‌سازی شده‌اند؛ متن literal و مقدار عددی native حفظ می‌شوند و formula رد می‌شود.
- مرز Candidate، parsing، کنترل period و approval/catalog در مسیرهای مرتبط پیاده‌سازی شده‌اند.
- canonical ORM و Writer تراکنشی، persistence نسخه/دوره/fact/provenance و rollback/audit مسیر canonical پیاده‌سازی شده‌اند.
- مسیر source-defined فعلی شامل clean lineage تا v27 و historical-v9 continuation تا v28 است؛ این دو lineage یکسان یا قابل ادغام فرض نمی‌شوند. خروجی read-only مالک برای دیتابیس عملیاتی و backup، ledger تاریخی-v9 را تا v28 نشان داده و prefix تاریخی v1–v8 نیز با commit منبع تاریخی تطبیق داده شده است (§§9.330–9.332). این تطبیق به معنی مجوز forward migration نیست: ارتقای historical-v9 v28 همچنان HOLD است و هیچ v29 تخصیص یا اجرا نشده است.
- کاتالوگ پایدار Template مشترک BANK و ساختار candidate پارسیان پیاده‌سازی/بررسی شده‌اند؛ candidate ساختاری هنوز به معنی approval معنایی یا پذیرش workbook مستقل نیست.
- Task 038 (Recovery Artifact V1 Milestone A، فقط artifact validator) با 8/8 معیار DONE شده است؛ این نتیجه مجوز SQLite، Recovery یا Phase B نیست.

### 3.3 پیشرفت‌های معیارمحور مهم
- Task 016: چهار معیار از هفت معیار (4/7)؛ Template واقعی approved، semantic/temporal mapping، قرارداد مالی CSV و پذیرش workbook مستقل باقی است.
- Task 033: شش معیار از هشت معیار (6/8)؛ semantic mapping/approval و پذیرش workbook مستقل دورهٔ بعد باقی است.
- Task 038: هشت معیار از هشت معیار؛ DONE.
- Task 041 / DB-IMPL-005: هفت معیار از هشت معیار؛ OPEN. اصلاح C14 در source/test ثبت شده، اما focused/full tests و CI روی head اصلاح‌شده هنوز تأیید نشده‌اند؛ AC8 به independent reviewer sign-off نیاز دارد.
- سایر وضعیت‌ها فقط از Master Packet خوانده شوند؛ این سند فهرست موازی Taskها ایجاد نمی‌کند.

## 4. کارهای مهم باقی‌مانده

این موارد خلاصهٔ محورهای باز هستند، نه Task ID یا معیار پذیرش جدید:

1. **تکمیل ممیزی وضعیت واقعی و مسیرهای مصرف:** تکمیل inventory قیود/ایندکس/FK و تطبیق دو lineage، نقشهٔ کامل read/write/caller/downstream و تفکیک شواهد source از schema نصب‌شده. Task 001 / DB-AUD-001 همچنان PARTIAL است.
2. **تثبیت رابطهٔ Report، ReportVersion، FinancialPeriod و Fact:** قرارداد منطقی وجود دارد، اما تطبیق کامل مدل، adapter، writer، query و مصرف‌کننده‌ها باز است.
3. **تکمیل استانداردهای واقعی BANK:** رفع ابهام Metric/Dimension، نهایی‌سازی استاندارد ماهانه و دوره‌ای، تأیید semantic mapping و پذیرش workbook مستقل.
4. **تکمیل physical schema و migration acceptance:** اختلاف‌های ORM و migration باید با اصلاحات مجاز و تست‌های واقعی در هر دو lineage تعیین تکلیف شوند؛ گزارش ممیزی به‌تنهایی این کار را انجام نمی‌دهد.
5. **تکمیل end-to-end و downstream:** پذیرش Excel/CSV واقعی و اثبات حفظ معنا، دوره، واحد، provenance، PIT و atomicity در مصرف‌کننده‌ها.
6. **دریافت شواهد محیط نصب‌شده از مالک:** هر ادعای مربوط به دیتابیس محلی/عملیاتی باید بر خروجی read-only مالک متکی باشد؛ از روی GitHub source قابل اثبات نیست.

## 5. مهم‌ترین مرزهای فنی و اجرایی

- دامنهٔ صورت‌های مالی فعلی BANK است؛ برای صنایع دیگر استاندارد واقعی جداگانه لازم است.
- ورودی‌های جاری Excel/CSV هستند؛ PDF در دامنهٔ فعال نیست.
- دادهٔ گزارش‌شده باید به‌عنوان منبع حفظ شود؛ خروجی تحلیل مشتق‌شده در دیتابیس ذخیره نمی‌شود.
- هیچ migration مخرب، حذف جدول/ستون یا بازنویسی داده بدون بررسی سازگاری و مجوز صریح مالک انجام نمی‌شود.
- تست‌ها را مالک اجرا می‌کند؛ گزارش pass فقط با خروجی واقعی مالک ثبت می‌شود.
- وجود مدل یا adapter در source به‌تنهایی اثبات استفادهٔ production یا مهاجرت همهٔ مصرف‌کننده‌ها نیست.
- هیچ فایل گزارش قدیمی به‌تنهایی وضعیت رسمی Task را تعیین نمی‌کند.

## 6. سامان‌دهی مستندات

### مرجع‌های جاری
| فایل | نقش |
|---|---|
| `12_Database_Architecture_V1.1.md` | قرارداد معماری مصوب |
| `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` | وضعیت و پذیرش رسمی Taskها |
| `database/Master Packet §§1.1–1.3` | خلاصهٔ قابل‌فهم وضعیت فعلی |
| `database/DB_WORK_LOG.md in database root` | تاریخچهٔ عملیات و شواهد پیشرفت |
| `database/dictionaries/header_dictionary.json` | دیکشنری ساختاری Header |

### گزارش‌های تخصصی که باید حفظ شوند
گزارش‌های DB-AUD، DB-DES، DB-ING، DB-MIG، DB-TEST و خروجی‌های نمونهٔ Excel شواهد تخصصی‌اند. آن‌ها ممکن است قدیمی، provisional یا صرفاً تاریخی باشند؛ این وضعیت باید از متن هر گزارش خوانده شود. صرف قدیمی بودن، دلیل حذف شاهد فنی نیست.

### اسناد تاریخی
- `database/archive/` برای معماری‌های جایگزین‌شده و تاریخی است.
- `Cycle 01 archive section in DB_WORK_LOG.md` سابقهٔ ثبت‌شده است و نباید با Work Log جاری ادغام یا حذف شود.
- گزارش بازنشستگی PDF و ممیزی‌های مرتبط صرفاً سابقهٔ تصمیم‌اند؛ PDF دیگر پیش‌نیاز کار جاری نیست.

### اسناد کنترلی منسوخ‌شده
دو فایل موقتِ طراحی/کنترل اجرای Task 001 که باعث دوگانگی بین «بسته‌های ممیزی» و «بسته‌های تکمیل Task» شده بودند، پس از انتقال نتیجهٔ معتبرشان به گزارش‌های نهایی و این خلاصه حذف شدند:
- `DB_OUTCOME_FIRST_REMAINING_TASK_REDESIGN_V1.md`
- `DB_AUD_001_EXECUTION_PACKAGES_V1.md`

گزارش‌های اصلی parity، coverage/risk و closure decision حفظ شده‌اند؛ بنابراین شواهد فنی حذف نشده‌اند.

## 7. روش ادامهٔ کار از این نقطه

1. قبل از شروع هر کار، Outcome و معیار پذیرش همان Task از Master Packet استخراج شود.
2. اگر معیار پایان قابل اثبات نیست یا دامنه باز است، ابتدا همان Task بازطراحی شود؛ بسته‌های اجرایی قبل از تثبیت Outcome ساخته نشوند.
3. کارهای مستقلِ کشف‌شده به Task مستقل ارجاع شوند و به‌صورت خودکار دامنهٔ Task جاری را گسترش ندهند.
4. گزارش‌ها فقط در صورت داشتن نتیجه یا شاهد جدید به‌روزرسانی شوند؛ فایل موازی برای وضعیت Task ایجاد نشود.
5. پس از هر بستهٔ بزرگ، Master Packet و Work Log در یک reconciliation واحد به‌روز شوند.

**نقطهٔ شروع اجرایی فعلی (بازبینی 2026-12-21):** گیت جاری Task 041 / DB-IMPL-005 است. قرارداد DB-DES-068 با query version 1.0.0-draft.4 و synthetic harness برای C01–C14 ثبت شده‌اند. Master Packet و Checklist Register وضعیت OPEN · 7/8 AC را نشان می‌دهند. AC8 به independent reviewer sign-off نیاز دارد. اصلاح C14 برای بازگرداندن BLOCKED envelope در source ثبت شده، اما اجرای focused/full tests و CI روی commit اصلاحی هنوز در اسناد وضعیت جاری اثبات نشده است؛ نتایج اجرای قبلی را به commit جدید نسبت ندهید. گام بعدی، ثبت نتیجهٔ تست و CI روی head اصلاح‌شده و سپس تکمیل independent review است. G2 باز، Registry admission تأییدنشده، Phase B آماده‌نشده و ارتقای historical-v9 v28 همچنان HOLD است. Taskهای 039–041 workstreamهای مستقل‌اند و نباید به‌زور داخل درصد W0–W8 ادغام شوند.
## 8. کنترل سراسری اجرا با Wave و Task Checklist

- چارچوب اجرا در [Wave Plan §5](Wave Plan §5) است.
- [legacy checklist snapshot in this Work Log; live checklists are in Wave Reports](legacy checklist snapshot in this Work Log; live checklists are in Wave Reports) چک‌لیست Taskها را نگه می‌دارد؛ [WAVE_EXECUTION_PLAN_V1.md](WAVE_EXECUTION_PLAN_V1.md) تخصیص و ترتیب موج‌ها را.
- گزارش‌های زندهٔ W0–W8 در [Wave Plan §5](Wave Plan §5) فهرست شده‌اند. Wave Report منبع اجرایی شواهد برای به‌روزرسانی Checklist Register است؛ پس از reconciliation، وضعیت رسمی فقط در Master Packet تعیین می‌شود.
- آخرین داشبورد رسمی: W0 و W1 بسته‌اند؛ W1 همچنان از نظر درصد پذیرش NOT BASELINED است، اما Taskهای 013 و 017 طبق §9.257 DONE هستند. W2–W5 و W7–W8 نیز NOT BASELINED و بازند؛ W6 برابر 10/15 AC (66.7%) است. جزئیات و محدودیت محاسبه در Master Packet و Wave README است.
- Taskهای 039–041 workstreamهای جداگانه‌اند و نباید به‌زور داخل درصد W0–W8 ادغام شوند.
- تست، تکمیل چک‌لیست یا بسته‌شدن اداری Wave به‌تنهایی معیار پذیرش Task نیست. عدد درصد فقط با denominator رسمی و قابل‌ردیابی منتشر می‌شود.



## DB-WL-207 — Consolidate miscellaneous database reports and evidence (2026-12-21)

- Consolidated the remaining standalone audit/design reports into their owning W0/W3/W4/W5/W6/W7/W8 wave reports; preserved full historical text and marked draft/proposal evidence as non-authoritative where applicable.
- Consolidated the archived Stage 1 architecture principles into the Master Working Packet as historical provenance, explicitly subordinate to the current physical architecture and owner decisions.
- Moved W6 delegated technical decisions into WAVE_W6_REPORT.md.
- Moved large Parsian candidate/extraction/audit artifacts into WAVE_W6_SOURCE_ARTIFACTS_1.md through _4.md under `database/reports/waves/`; JSON was compactly serialized without changing parsed values/structure, and text artifacts were preserved verbatim.
- The standalone reports directory now contains only the `waves/` directory. The three root-level database control documents remain the Master Working Packet, Wave Execution Plan, and DB Work Log.
- Two PNG screenshots remain in `database/review/`: binary visual evidence cannot be meaningfully merged as text. They were not deleted to avoid losing evidence; they are not standalone report documents.
- No Task/AC/status/denominator was changed. No source code, database, migration, test, backup, WAL/SHM or recovery operation was performed.

## DB-WL-208 — W2 company pre-registration and report-intake reconciliation (2026-12-21)

- Re-reviewed current Company onboarding, bulk CSV registration, desktop report-import UI, canonical Excel writer, and legacy CODAL persistence against the W2 Task 003 / Task 027 residuals.
- Confirmed that mandatory company pre-registration is implemented as one caller-owned transaction: company identity, Industry, fiscal calendar, software-use lifecycle, and the initial canonical total-share observation are all required before report intake.
- Confirmed that the report-import UI filters and rechecks company readiness, and both canonical Excel persistence and legacy CODAL persistence repeat the readiness check at their writer boundary.
- Added test_incomplete_company_pre_registration_cannot_create_codal_report_version to src/tests/test_codal_extraction.py to cover the legacy CODAL intake gate and assert no partial Report, ReportVersion, or RawFinancialFact rows remain.
- Reconciled W2's stale source description: the desktop Excel report-import entrypoint and full company pre-registration workflow now exist. W2 remains OPEN because Task 001 current clean-v27 / historical-v9-v28 verification and remaining policy/deployment evidence, Task 003 external/deployment and legacy-field disposition, and Task 027 representative source/revision acceptance are not yet closed.
- No operational database, migration, PRAGMA, workbook, or data was accessed or changed. The new regression test has not yet been owner-run.



## DB-WL-209 — W2 full-suite verification and fixture-path repair (2026-12-22)

- Recorded owner-run full-suite result: 2865 passed, 0 failed in 2346.00s after repairing the stale Parsian candidate fixture path.
- Preserved the candidate JSON under `src/tests/fixtures/` and updated the test path; no assertion was relaxed. Commits: `5cbfe2c65216635181f244b4c0cbbce40d6f0058` and `14b47f708169cc3c23dab16b3a33592191eb3e11`.
- W2 full-suite verification gate is satisfied; W2 remains OPEN pending Task 001/003/027 owner-only evidence and dispositions listed in `database/reports/waves/WAVE_W2_REPORT.md`.
- No operational database, schema, migration, or user data was changed.


## DB-WL-210 — Task 001 current comparator and template rebuild policy reconciliation (2026-12-22)

- Reconciled current Task 001 comparator source: clean v27 and historical-v9 v28. Its tests assert Base.metadata table/column/PK/FK shape, cross-lineage physical inventory equality, and zero ORM-vs-physical CHECK/UNIQUE/index/partial-index/server-default deltas on both lineages.
- The owner full-suite result of 2865 passed / 0 failed includes the current comparator module; current disposable-fixture comparator execution is therefore verified. Tested local SHA was not supplied; no commit attribution or installed-schema claim is made.
- Reconciled P-A05 for the shared BANK template-root rebuild: custom attached indexes/triggers are snapshotted and replayed; unsupported legacy shapes fail closed; tests cover preservation and rollback on restore failure. This disposition is scoped to this rebuild path, not every table rebuild.
- Recorded residual Task 001 gates: legacy share consumer/retention disposition (G-05), real feed artifact provenance (G-06), external/dynamic/deployed callers (G-08), live process/deployment identity (G-09), and exhaustive migration-operation crosswalk/policy dispositions (G-07).
- Task 001 and W2 remain PARTIAL / OPEN. No operational database, migration, PRAGMA or user data was accessed or changed.


## DB-WL-211 — Task 001 G-08 owner environment confirmation (2026-12-22)

- Owner confirms that the current installed environment has no deployment script, scheduled job, background service, or separate external application connecting to the database beyond manual desktop-app use.
- This satisfies the owner confirmation for those external installed-caller categories. It does not by itself exclude in-process dynamic imports or undocumented wrappers within the desktop application; source inventory remains necessary before G-08 can be treated as globally closed.
- No operational database, schema, migration, or user data was accessed or changed.


## DB-WL-212 — Task 001 G-05 legacy share consumer audit (2026-12-22)

- Source inspection confirms `ShareCountHistory` and `CorporateAction` remain active Stage 5 compatibility inputs: `forecast.queries.load_share_history` reads both; `forecast.builder.build_weighted_average_shares` consumes the records; and `forecast.service` selects the legacy reader when no canonical observation is visible at the data cutoff.
- The canonical path is preferred when visible and does not silently fall back on incomplete canonical coverage. Both legacy models remain imported into migration metadata, and a regression test asserts the legacy tables remain present.
- Technical disposition: retain both tables and the compatibility reader for now. Do not drop tables, bridge/backfill data, or remove fallback absent a separately verified transition. Source review cannot establish whether the installed database contains legacy rows or whether every historical company has canonical coverage.
- G-05 remains open pending owner evidence/disposition about installed legacy rows and the desired retention/transition policy. No operational database, schema, migration, or user data was accessed or changed.


## DB-WL-213 — Task 001 G-05 owner confirmation on installed legacy rows (2026-12-22)

- Owner confirms the current database contains no old share-count or capital-increase records awaiting migration into canonical share history.
- This resolves the installed-data question for those legacy records as owner-provided evidence; the database was not independently accessed.
- The source audit still finds active Stage 5 compatibility reads from `share_count_history` and `corporate_actions` when no canonical observation is visible. The tables and reader remain in place; no drop, fallback removal, backfill, or data bridge is authorized.
- G-05 is narrowed to the retention/transition policy for the still-active compatibility path. No operational database, schema, migration, or user data was accessed or changed.


## DB-WL-214 — G-06 owner decision on administrator attribution (2026-12-22)

- Owner confirms that Market/FX imports may be recorded simply as **added by an administrator**; source website, download URL, acquisition method, parameters, and acquisition chain are not required.
- Record attribution at import-batch/run level where the existing model supports it, with an administrator actor/role label (e.g. `entered_by = ADMIN`) and timestamp (`entered_at`). Reuse existing audit fields/mechanisms after source inspection; do not invent a person's identity or imply that the actor label authenticates the human operator.
- This is a requirement decision only. Implementation status is not asserted; no source, schema, migration, operational database, or user data was changed.


## DB-WL-215 — G-06 administrator-attribution implementation boundary (2026-12-22)

- `IngestionRun.started_at` already supplies the import timestamp; do not add a duplicate timestamp.
- Market CSV and FX XLSX ingestion share `create_started_run()` in `src/ingestion/common/atomic.py`; attribution can be persisted centrally and retained for failed runs.
- `IngestionRun` currently has no actor field. Authenticated ADMIN principals exist, but the desktop app currently registers no Market CSV/FX XLSX import UI and the ingestion functions do not accept a principal.
- A hard-coded `ADMIN` marker would not prove an administrator initiated the import. Do not label arbitrary direct/service calls as admin activity.
- Next implementation boundary: add an actor/role attribution field and migration (both migration lineages); pass a live ADMIN principal from an authenticated Market/FX entry point; reject non-ADMIN/missing actors at that boundary; test successful and failed-run audit retention. Keep legacy/system calls explicitly nullable and distinguish them from administrator-attributed imports.
- This entry records source inspection and design only; no code, schema, migration, operational database, or data was changed.


## DB-WL-216 — Market/FX administrator attribution implementation (2026-12-22)

Implemented ingestion actor fields, clean/historical migration paths, live ADMIN validation at the shared audit boundary, principal propagation through Market CSV and FX XLSX ingestion, and administrator-only desktop menu actions that require an exact approved feed-profile key/version. Added focused regression coverage for successful/failed admin runs, non-admin rejection, and revoked sessions. Migration parity terminal expectations updated to clean v28 / historical-v9 v29.

Owner verification is pending. Do not mark G-06 complete until targeted tests, both migration-lineage parity, and the full test suite pass. Legacy/system calls without a principal remain unattributed rather than being mislabeled as admin.


## DB-WL-217 — Corrected focused Market/FX attribution test result (2026-12-22)

- The owner confirms the current `temp.md` output is the authoritative final result: **29 passed, 2 failed in 16.60s**.
- Both failures are stale terminal-version assertions in `test_task001_compiled_metadata_parity.py`: the tests expect clean migration version 27, but `MigrationRunner.upgrade()` returns 28. The 26-passed/14.99s result previously reported in chat was incorrect and is superseded.
- Fix the two stale expectations, then rerun the focused test selection. G-06 and W2 remain OPEN; the full-suite gate has not been reached.
- The tested local commit SHA was not supplied.


## DB-WL-218 — Market/FX administrator-attribution focused tests pass (2026-12-22)

- Owner-run focused selection passed: **31 passed, 0 failed in 16.54s** after correcting the two stale clean-lineage migration terminal-version expectations from 27 to 28.
- This supersedes DB-WL-217's 29 passed / 2 failed result. The focused selection covers Market/FX atomic ingestion, Task 001 compiled metadata parity, and Market/FX feed-profile ingestion.
- G-06 and W2 remain OPEN until the full test suite passes on the corrected source revision and remaining Task 001/W2 owner-only evidence and dispositions are closed. No operational database or user data was accessed or changed.


## DB-WL-219 — Full-suite stale migration-head assertions and test repair (2026-12-22)

- Owner's latest `temp.md` full-suite result: **2725 passed, 46 failed, 99 errors in 113.02s**.
- Failure/error review identified stale terminal migration-version expectations across 18 test modules. Clean lineage now terminates at v28; historical-v9 continuation terminates at v29. Updated affected test assertions, historical ledger inventories/cardinalities, and candidate rehearsal expectations accordingly.
- No production migration logic, operational database, schema, or user data was changed as part of this repair. The corrected test suite has **not yet been rerun**; this is not a passing verification result.
- Next gate: owner reruns `python -m pytest -q` after syncing `master`. Keep G-06 and W2 OPEN until that result and the remaining owner-only evidence/dispositions are reconciled.
## DB-WL-220 — Market/FX administrator attribution and full-suite verification (2026-12-22)

- Owner-run focused Market/FX selection: **31 passed, 0 failed in 16.54s**.
- Owner-run full suite after correcting the three stale migration-lineage assertions: **2870 passed, 0 failed in 109.78s (1:49)**. This supersedes DB-WL-219's 2725 passed / 46 failed / 99 errors.
- Corrected test-only expectations: clean-lineage ledger cardinality 28 and missing-version inventory includes v28 in `test_historical_v9_recovery_lineage.py`; clean candidate terminal migration identity is `(28, "ingestion_actor_attribution")` in `test_rehearse_sqlite_migration_candidate.py`.
- G-06 administrator-attribution implementation and regression-execution gate is verified: actor ID/role snapshot, existing run timestamp, ADMIN principal validation, Market/FX principal propagation, and both clean/historical migration lineages are covered by the passing tests. G-06 remains PARTIAL only for the distinct owner-approved representative feed artifact/source revision evidence requirement; acquisition-path provenance remains waived.
- W2 and Task 001 remain OPEN/PARTIAL because the remaining G-05/G-07/G-08/G-09 and Task 003/027 owner-only evidence/disposition gates are not closed by this test result.
- No operational database, schema migration execution, PRAGMA inspection, or user data was accessed or changed. Test results are owner-reported; the assistant did not run pytest.



## DB-WL-221 — W2 consolidated migration crosswalk and closure reconciliation (2026-12-22)

- Completed a source-level crosswalk of all 28 clean-lineage migrations and the corresponding historical-v9 continuation v10–v29, including ORM-owned schema, migration-owned triggers/guards, table rebuilds, and explicit Forecast persistence retirement.
- Reconciled G-05 to the owner's current retention decision: no installed legacy share records await migration; retain `ShareCountHistory`, `CorporateAction`, and the compatibility reader until a separately approved transition. No backfill, bridge, drop, or fallback removal is authorized. G-05 is closed for this current retention policy.
- G-07 is now source-crosswalk complete but remains PARTIAL pending explicit policy dispositions for migration-owned trigger/guard families; the existing comparator inventories trigger/view definitions but does not yet bind every trigger to a stable approved policy ID.
- G-06 administrator attribution remains implementation/test verified by the owner-reported 2870-pass full suite; representative feed artifact/source-contract evidence remains open.
- G-08 external installed caller categories are owner-confirmed absent; in-process dynamic import/wrapper inventory remains. G-09 live-process connection identity remains runtime evidence. Task 003 installed catalog/legacy-field disposition and Task 027 approved representative source/revision evidence remain owner-only gates.
- W2 remains OPEN / NOT BASELINED. The owner-reported 2870 passed / 0 failed result is verification of disposable/source tests, not proof of installed/live database state.
- No operational database, migration, PRAGMA inspection, or user data was accessed or changed during this documentation/source crosswalk batch.
- Updated `database/reports/waves/WAVE_W2_REPORT.md` in commit `f16aeee2c34ca4c1a592dc16b2f33b1383db6cc6`.


## DB-WL-222 — W2 trigger-policy registry and application caller mapping (2026-12-22)

- Added stable DB-POL-* identifiers for migration-owned trigger families and an executable policy-coverage test in src/tests/test_task001_compiled_metadata_parity.py. The test exercises both clean v28 and historical-v9 v29 disposable lineages and rejects unclassified trigger/view objects.
- Mapped the desktop startup path (run_app.py -> src.ui.application.main -> src.core.database.SessionLocal) to one SQLAlchemy engine factory using sqlite:///./tehran_stock.db. Confirmed the desktop shell does not invoke migration or metadata initialization at startup.
- Separated manual migration/init scripts, candidate recovery/staging utilities, and the root read-only database diagnostic from the desktop application's connection path. The root diagnostic reads the main DB and a named historical backup read-only; it is not a desktop caller.
- G-08 is closed for the owner-defined installed-caller scope (no external installed jobs/services/apps; manual desktop application only), with source-level connection-path findings documented. The inspection did not execute every Python module or undocumented operator procedure.
- G-07 remains PARTIAL pending owner execution of the new trigger-policy coverage test and existing parity module. G-09 remains runtime evidence; G-06 source-contract artifact evidence and Task 003/027 owner evidence remain.
- W2 remains OPEN. No operational database, migration, PRAGMA inspection or user data was accessed or changed.
- Updated W2 report in commit 480ad8e33554ad43d5e508d8aada71e414995056; added policy coverage test in commit 40b08a82e73c40d7cc7ebe598d0bfbcca83983fa.


## DB-WL-223 — Complete trigger-policy registry from owner test feedback (2026-12-22)

- Owner-run focused result exposed ten unclassified triggers on three tables: `fx_rates`, `template_header_cell`, and `template_worksheet`.
- Added explicit policy IDs `DB-POL-FX-01`, `DB-POL-TEMPLATE-10`, and `DB-POL-TEMPLATE-11` describing FX Jalali identity/validity enforcement and draft-only template header-cell/worksheet lifecycle enforcement.
- Kept the coverage test strict across clean v28 and historical-v9 v29; no trigger was excluded and no assertion was weakened.
- Code commit: `762ac1fc50f3a4245fb4898a718f45aea992b85c`. Owner rerun is pending; G-07 remains PARTIAL and W2 remains OPEN.
- No operational database, migration execution, PRAGMA inspection, or user data was accessed or changed.


## DB-WL-224 — Owner verification of W2 trigger-policy registry (2026-12-22)

- Owner-run focused selection after adding the missing FX/template trigger policies: **32 passed, 0 failed in 17.13s**.
- The selection covers `test_task001_compiled_metadata_parity.py`, Market/FX atomic ingestion, and Market/FX feed-profile ingestion. The new trigger-policy coverage test passed across clean v28 and historical-v9 v29 disposable lineages.
- G-07 trigger-policy execution gate is verified. W2 remains OPEN / NOT BASELINED: G-06 representative feed artifact/source-contract evidence, G-09 live-process connection identity, Task 003 installed catalog/legacy-field disposition, and Task 027 representative source/revision acceptance remain outstanding.
- This is owner-reported test evidence; the assistant did not execute pytest. No operational database, migration execution, PRAGMA inspection, or user data was accessed or changed.



## DB-WL-225 — G-09 live-process SQLite identity instrumentation (2026-12-22)

- Added `get_runtime_database_identity()` to `src/core/database.py`. It queries `PRAGMA database_list` through a session created by the supplied/default application session factory and returns the current PID, configured URL, and actual SQLite file path; the probe session is always closed.
- Wired the authenticated desktop application to emit one structured `ANALYZER_DB_RUNTIME_IDENTITY` line at startup, before constructing the main screens. This is executed inside the real desktop process and uses the same `SessionLocal` factory as the application; it is not a separate diagnostic process.
- Added tests for the startup diagnostic output and for matching the helper's reported path to the file returned by a disposable SQLite connection.
- G-09 is IMPLEMENTED but remains OPEN pending owner-run test verification and capture of the exact runtime line from the running desktop app. G-09 must not be closed from static source evidence alone.
- W2 remains OPEN / NOT BASELINED. G-06 representative feed source-contract evidence, Task 003 catalog/legacy-field evidence, and Task 027 representative source/revision acceptance remain outstanding.
- Code commits: `4336355f88725528a370f40c82176a011bf291e5` (runtime probe), `37bb4eab3378109dcdf02d6be0b16bb0b250706d` (desktop emission), `1f99b12653f017c235ebd0b408ab561bc941472e` (tests). W2 report updated in the subsequent documentation commit.
- No operational database, migration, or user data was accessed or changed.



## DB-WL-226 — Cross-platform runtime path assertion correction (2026-12-22)

- Owner execution of `src/tests/test_application_shell.py` reported 4 passed and 1 failed. The failure was isolated to the test comparing SQLite's Windows-native `PRAGMA database_list` path (`\\` separators) against a POSIX-formatted expected path (`/` separators); the runtime probe itself returned the opened database path.
- Updated the test to compare resolved `pathlib.Path` values while retaining explicit assertions for exactly one database entry, sequence 0, and database name `main`.
- Fix commit: `f350d993587bfacc4d83e86b69b76594100e1095`. Owner rerun is pending. No runtime application database was inspected or modified.


## DB-WL-227 — Owner confirmation of live desktop SQLite identity (2026-12-22)

- Owner supplied the exact `ANALYZER_DB_RUNTIME_IDENTITY` line from the running desktop process: PID **6948**, configured URL `sqlite:///./tehran_stock.db`, and one SQLite `main` database at `D:\\winprojects\\analyzer\\tehran_stock.db`.
- The live connection path matches the expected project database. This closes G-09 for the owner-confirmed current desktop runtime; it does not assert identity for other machines or deployments.
- Updated `database/reports/waves/WAVE_W2_REPORT.md` with the evidence and bounded disposition. W2 remains OPEN / NOT BASELINED because G-06 representative feed/source-contract evidence, Task 003 installed catalog/legacy-field disposition, and Task 027 approved representative source/revision acceptance remain outstanding.
- This was a documentation-only reconciliation. The assistant did not open, inspect, migrate, or modify the operational database; the runtime line is owner-supplied evidence.


## DB-WL-228 — G-06 representative source-contract boundary review (2026-12-22)

- Reviewed the current Market CSV and FX XLSX profile contracts and their production ingestion paths.
- Market profile ingestion enforces the approved CSV header tuple and binds company/ticker/market/source identity/Jalali calendar. FX profile ingestion binds USD/IRR SELL semantics, rate type, unit conversion and calendar, but the parser still discovers date/sell columns from recognized Persian header text rather than an exact owner-confirmed workbook layout.
- Feed Profile SHA-256 fingerprints the canonical profile configuration, not the uploaded source artifact. IngestionRun records the exact profile-version ID; neither fact substitutes for representative source-file evidence.
- The owner previously waived source website/download/acquisition-chain provenance. That waiver remains intact; no publisher authentication or acquisition metadata is being requested.
- G-06 remains PARTIAL pending owner-approved representative `saman_price_history.csv` and the actual FX XLSX workbook/layout (or separate samples if the two FX rate types have different layouts). These files are for read-only contract validation, not operational import.
- Updated `database/reports/waves/WAVE_W2_REPORT.md`. No production file was imported; no operational database, schema, migration or user data was accessed or changed.


## DB-WL-229 — Repository representative feed files located; Market CSV validated (2026-12-22)

- Owner pointed to repository-root `saman_price_history.csv` and `dollar-history.xlsx`; both were fetched from `master` through the GitHub connector.
- Market CSV blob SHA `ba2066309f3918eb194a94697fcc00b186b5fed7`: exact 12-column header matches `MARKET_CSV_SOURCE_COLUMNS`; BOM is compatible with the adapter's `utf-8-sig` reader; 21 rows contain one ticker (`سامان`), one company name (`بانک سامان`), 21 distinct Jalali dates (`1402-01-08` to `1402-02-12`), and no repeated date. `Final` and `Market` are ignored as previously decided.
- FX workbook blob SHA `cc5529434f0dd8fc50c7e22ae7200e06ddb8712c` was retrieved as base64 bytes, but the available connector response did not expose workbook cells/sheets for parsing. Sheet/header/date/sell layout and sample observations remain unverified; do not infer them from the filename.
- G-06 Market sample/header evidence is satisfied; FX internal-layout evidence remains pending, so G-06 remains PARTIAL and W2 remains OPEN / NOT BASELINED.
- No import, operational database access, schema change, or migration was performed.
- Updated `database/reports/waves/WAVE_W2_REPORT.md` with the bounded evidence and remaining FX limitation.


## DB-WL-230 — Owner-supplied FX CSV observation evidence (2026-12-22)

- Owner clarified that `dollar-history.csv` is to be used only for its data values; the existing `dollar-history.xlsx` structure and production XLSX contract must not be changed. CSV blob SHA: `5e7a57ee2f60376038c32b7ce4d264afa384b73a`.
- Read-only validation: header is `date,buy(Rial),sell(Rial)`; 19 rows; 19 distinct Jalali dates, descending from 1405-08-28 to 1405-08-10; no duplicate dates; positive integer sell values explicitly denominated in RIAL.
- SELL is the relevant field under the existing sell-only ingestion policy. BUY is not admitted. These CSV values are already expressed in RIAL and must not be multiplied by 10 as TOMAN input. The repeated sell values on two pairs of adjacent but distinct dates are valid observations, not duplicate-date collisions.
- The CSV alone does not identify FREE_MARKET versus EXCHANGE_CENTER and does not prove the XLSX sheet/header/cell layout, formulas/types or workbook revision semantics. Source identity remains profile-controlled; no source type is inferred from value magnitude.
- G-06 now has representative FX data-semantic evidence but remains PARTIAL for XLSX structural/revision evidence. No parser, XLSX contract, ingestion path, database, schema, migration or operational data was changed. No production import or test execution was performed.


## DB-WL-231 — Owner-provided installed Industry/Company aggregate evidence (2026-12-22)

- Owner-reported read-only query against the current `tehran_stock.db`: seven installed Industry codes exactly match the locked V1 code/name catalog; no missing or extra codes. Company distribution: BANK 13, METALS 1, and zero in the other five industries.
- 14 Companies total; no blank ticker/codal_symbol; zero duplicate ticker groups and zero duplicate nonblank codal_symbol groups.
- `national_id` and `fiscal_year_end` are NULL/blank on all 14 Company rows. This means no installed values in these fields need data migration, but it does not authorize dropping columns: national_id is still written by the current registration UI/service, and fiscal_year_end remains a retained owner-approved extra.
- The output did not include installed population counts for `status`, `is_active`, `created_at`, or `industries.parent_industry_id`. Task 003 remains PARTIAL pending those remaining counts and final owner disposition. No database connection, data change, migration, or schema modification was performed by the assistant; the evidence is owner-reported.


## DB-WL-232 — Owner-provided completion of Company legacy-field and Industry hierarchy counts (2026-12-22)

- Owner-reported read-only aggregate result: 14 Companies total; status populated on 14; is_active=1 on 14 and is_active=0 on 0; created_at populated on 14.
- Seven Industry rows total; parent_industry_id is non-NULL on 0.
- All requested installed-state field counts are now available when combined with DB-WL-231: national_id and fiscal_year_end empty on all 14 Companies; status and created_at populated on all 14; all 14 active; no Industry parent links. Prior evidence confirms the exact seven-code catalog, 13 BANK/1 METALS Company distribution, and populated unique ticker/codal_symbol values.
- Disposition remains conservative: is_active has a current fiscal-calendar UI consumer; national_id has an active optional registration write path; populated status/created_at cannot be treated as empty; and zero parent_industry_id links do not authorize dropping the field without an approved external/deployment caller and schema disposition. fiscal_year_end remains a retained owner-approved extra.
- Task 003 remains PARTIAL pending final owner disposition of the retained fields and the boundary of any external/deployment consumers beyond the in-repository caller inventory. W2 remains OPEN / NOT BASELINED. No database connection, schema/data change, or migration was performed by the assistant; counts are owner-reported.


## DB-WL-233 — Task 003 consolidated Company/Industry field disposition (2026-12-22)

- Reconciled the owner-approved 2026-11-19 Company V1 contract with current source consumers and the complete owner-provided installed aggregate counts.
- Recorded a field-by-field disposition in database/reports/waves/WAVE_W2_REPORT.md: core identity fields and owner-approved codal_symbol/fiscal_year_end remain retained; national_id remains physically retained because it is still an optional UI/service/CSV write path; is_active remains retained because the fiscal-calendar UI reads it; populated status and created_at remain physically retained pending explicit data disposition; parent_industry_id remains for compatibility despite no installed parent links and no in-repository hierarchy consumer found.
- Recommendation: no field/column removal, data rewrite, migration or schema change in Task 003. Distinguish non-V1 classification from permission to remove physical storage.
- Static in-repository Company/Industry caller review and installed aggregate evidence are recorded. No REST/API router or Industry administration UI was found in the inspected source tree. Separately maintained deployment wrappers, external API/DTOs, scheduled jobs, plugins or other processes cannot be ruled out by repository inspection; owner confirmation or an identified external-caller inventory remains the final owner-only boundary.
- Task 003 remains PARTIAL pending that external/deployment boundary confirmation and any authoritative numbered Task AC reconciliation. W2 remains OPEN / NOT BASELINED. No code, ORM, migration, schema, operational DB or data was changed. No tests were run by the assistant.


## DB-WL-234 — Owner-defined API boundary and current UI integration finding (2026-12-22)

- Owner clarified the intended architecture: frontend communicates with backend through the application's API; owner has no additional technical inventory of DTOs, jobs, plugins or separate processes. This is recorded as the owner-defined system boundary, not as proof that no external deployment integration exists.
- Recursive repository-tree inspection plus direct reads of `src/ui/application.py`, `src/ui/company_registration.py`, `src/ui/company_fiscal_calendar.py` and `run_app.py` found a Tkinter desktop UI. UI modules import backend service functions, SQLAlchemy models and `SessionLocal`; application session validation/revocation also opens DB sessions directly. No API server package, router registration, HTTP endpoint or API client path was found in the inspected tree.
- Finding: API-mediated frontend/backend communication is the stated architecture rule, but it is not evidenced as implemented in the current repository snapshot. Current desktop UI is a direct in-process caller of backend services/database sessions. This is an architectural implementation gap, not an instruction to create an API during the Task 003 data/catalog audit.
- Task 003's open-ended external-caller question is narrowed to the owner's stated architecture boundary. Task 003 remains PARTIAL because no complete authoritative numbered AC denominator is present in the records reviewed. W2 remains OPEN / NOT BASELINED.
- Documentation/source-tree review only. No code, DB, migration, schema or data changes; no tests run by assistant.


## DB-WL-235 — Task 027 current XLSX entrypoint and CSV/legacy boundary revalidation (2026-12-22)

- Re-read the current repository tree and the live source path: `run_app.py` → `src/ui/application.py` → `ReportImportWindow` → `CatalogMappingWindow` → `persist_admitted_excel_import()` → `ingest_excel_source()` → `write_canonical_plan()`. This proves an in-repository desktop report-import caller exists and corrects stale W2 notes that claimed the shell had no ingestion screen/caller.
- The current UI selects XLSX only, resolves the approved BANK template, computes the source SHA-256, gathers report/version/source/revision/period metadata, maps cells through approved catalog identities, performs canonical Admission, then requires explicit operator confirmation before persistence.
- `ingest_excel_source()` creates a durable STARTED IngestionRun, re-runs reader/matcher/admission against the expected source hash, then calls the transactional canonical writer. `test_canonical_writer.py::test_synthetic_xlsx_runs_reader_match_admission_writer_and_readback` covers synthetic reader→matcher→admission→writer→readback; UI tests cover selected menu/helper behavior, not a full owner-accepted operational GUI run.
- Canonical reader/UI are XLSX-only. No file-based CODAL CSV parser or CSV-to-canonical caller was found. The legacy `ingest_codal_report()` path accepts already-parsed rows and writes `RawFinancialFact`; it is not a CSV file parser and does not write canonical facts. This distinction and the unresolved owner disposition on canonical CODAL CSV scope are now explicit in W2 and Master Packet §9.346.
- Source/revision labels are operator-entered; the selected file SHA-256 is computed and checked again at admission. This binds processing to exact file bytes but does not authenticate a publisher or independently prove that a revision label is publisher-issued. Publisher/acquisition-chain provenance remains waived.
- The current Tkinter UI opens SQLAlchemy sessions and directly calls backend services/models, inconsistent with the owner-defined Frontend → API → Backend boundary. No API server/router/client path was found. This is a separate architecture gap, not an API implementation authorized by Task 027.
- **Disposition:** Task 027 remains PARTIAL. Remaining gates: owner-approved representative real XLSX/source-revision evidence; owner-run acceptance through the actual supported import UI and canonical path; owner disposition on whether canonical CODAL CSV ingestion is required. No code, ORM, schema, migration, operational DB or data changed. No tests were run by the assistant.


## DB-WL-236 — Complete current Tkinter UI direct-database caller inventory (2026-12-22)

- Enumerated all current Python modules under `src/ui/` and inspected each for direct `SessionLocal`/session use and backend-service/ORM/ingestion imports.
- Direct database/backend coupling exists in `application.py` (principal validation/revocation), `login.py` (authentication), `user_management.py` (user creation), `company_registration.py` (Company/Industry registration and CSV batch import), `company_fiscal_calendar.py` (company/fiscal calendar), `report_import.py` (template/catalog/Excel canonical ingestion), `market_fx_import.py` (profile-backed Market CSV and FX XLSX ingestion), and `share_history.py` (share history). Several screens own sessions and commits directly.
- `src/core/database.py` constructs SQLAlchemy engine/SessionLocal; `run_app.py` launches the Tkinter shell. No API package/router/endpoint/client path appears in the enumerated `src/` tree.
- This establishes a cross-cutting mismatch with the owner-defined Frontend → API → Backend boundary. It is not a single-screen defect. The UI module inventory is complete for current `src/ui/`; dynamic imports, indirect wrappers, external deployment entrypoints and separately maintained processes remain outside this bounded pass.
- **Disposition:** API compliance is not implemented; G-08 remains open for remaining dynamic/wrapper/factory caller inventory. No API migration is authorized in W2. A cross-cutting separation needs its own approved architecture scope. No code, tests, schema, migration, operational DB or data changed; no tests were run by the assistant.


## DB-WL-237 — G-08 bounded repository-wide caller/factory scan and CODAL format correction (2026-12-22)

- Owner correction accepted: CODAL reports are Excel workbooks, not CSV. The previous Task 027 CODAL CSV-scope gate was erroneous and is withdrawn. Task 027 CODAL canonical intake is XLSX-only; its remaining owner gates are representative real workbook/source-revision evidence and owner-run acceptance through the supported import UI/canonical path. CSV feeds elsewhere (Market history/company batch registration) are separate workflows.
- Completed the bounded source review across all current production packages under `src/`, every `src/ui/` module, all `src/scripts/` entrypoints and root launch/diagnostic Python files. The recursive tree contains 258 Python files under `src/`; test modules were treated as test-owned fixtures/callers rather than installed application entrypoints.
- `src/core/database.py` is the sole application SQLAlchemy engine/SessionLocal factory. The eight UI modules use it or an injected factory. Canonical writer receives a session factory from its caller; other ingestion/query services receive caller-owned Sessions. MigrationRunner accepts an Engine; ordinary migration/bootstrap/admin utilities pass the shared engine, while staging/recovery utilities construct explicit engines for named disposable candidates.
- No production `importlib.import_module`, runtime module loader, plugin/entry-point loader, `runpy`, dynamic DB-module import, DB-routing wrapper or alternate hidden application engine/session factory was found. The only `__import__` occurrence is an `os.open/os.close` use in the guarded historical recovery script. Production `getattr` usages are ordinary DTO/model field or SQLite capability access.
- Direct `sqlite3.connect` occurrences are confined to diagnostic/preflight or operator-invoked migration/recovery tools; the synthetic preflight inventory constrains itself to a test-owned in-memory fixture. Manual scripts are not imported by the desktop entrypoint. Two historical diagnostics (`inspect_databases_readonly.py` and `src/scripts/audit_migration_9_column_usage.py`) do read-only DB inspection at import time; the latter also writes `reply.md`. No in-repository import caller was found; accidental import would trigger side effects, so these remain cleanup candidates, not deployed app callers.
- Owner confirmation of no separately installed deployment script, scheduled job, background service or separate database-consuming application remains controlling. **G-08 is CLOSED for the defined installed-caller scope.** This does not imply API compliance: Tkinter screens still call backend services/ORM/session factories directly, and Frontend → API → Backend remains a separate architecture gap requiring approved scope.
- Docs synchronized in W2 report and Master Packet §§9.348–9.349. No code, tests, migration, schema, operational DB or data changed; no tests were run by the assistant.


## DB-WL-238 — Frontend → API → Backend target architecture plan (2026-12-22)

- Mapped the current UI operation groups to API responsibilities: authentication/session; company/catalog/CSV batch registration; fiscal calendar; CODAL XLSX import; Market CSV and FX XLSX import; share history; user management.
- Confirmed current `requirements.txt` has no API framework, ASGI server or HTTP client. Recommended FastAPI + Uvicorn and a typed HTTP client as the Python-native API stack.
- Defined the target ownership boundary: API process alone owns `SessionLocal`, ORM, auth principal resolution, permissions, service calls and transactions; Tkinter UI uses typed HTTP DTOs and must not import SQLAlchemy, models or backend services.
- Recommended an application-managed local API child process bound only to `127.0.0.1`, with health/startup/shutdown supervision. This avoids introducing a separately installed external service and respects the owner's current desktop-only installed scope.
- Preserved the existing DB-backed ApplicationSession token model; proposed bearer-token validation on every protected API request without an initial schema rewrite. CODAL report flow is XLSX-only and must preserve server-computed SHA-256, Admission, atomic canonical write and IngestionRun audit. Market CSV/FX XLSX are separate upload workflows.
- Recorded six migration phases: API foundation; auth/company vertical slice; company/fiscal/user/share workflows; ingestion workflows; full UI cutover with structural import guard; Windows lifecycle and owner-run end-to-end acceptance.
- Master Packet §9.350 contains target endpoint areas, upload contract, security/ownership boundaries and acceptance gates. This is a plan only: no API code, dependency, schema, migration, operational DB or data was changed. No tests were run by the assistant.


## DB-WL-239 — Initial FastAPI authentication/health foundation committed (2026-12-22)

- Added `src/api/` package: FastAPI app factory, `/health`, versioned auth routes, typed Pydantic DTOs, request-scoped DB dependency, bearer-token/permission dependencies, Uvicorn loopback server entrypoint and synchronous HTTP client.
- Added `resolve_session_principal()` to existing authentication service. It hashes the supplied opaque bearer token, resolves only non-revoked/non-expired DB sessions, verifies the active user and reuses the existing live-principal validation. No auth schema change.
- Added `fastapi`, `uvicorn`, `httpx` to requirements.
- Added `src/tests/test_api_auth.py` for health, login, principal lookup, logout/revocation, missing/invalid bearer and invalid credentials. Tests are authored but not executed/verified in this update.
- Updated W2 and Master Packet: API foundation exists, but no business endpoints, launcher process supervision or UI cutover exist. Architecture remains IN PROGRESS / NOT COMPLETE. UI continues direct database/service access.
- No operational database, schema, migration or data was changed. No tests were run by the assistant.



## DB-WL-240 — Company/catalog/fiscal-calendar API vertical slice (2026-12-22)

- Added `src/api/routes/companies.py` and registered it in the FastAPI app.
- Added authenticated Industry catalog and active-company read endpoints.
- Added `company.manage`-protected company registration through the existing `register_company()` service. The request contract includes the initial share baseline and software-use start date required by current onboarding rules; actor attribution is derived from the authenticated principal.
- Added authenticated canonical fiscal-calendar read and `company.manage`-protected explicit update endpoints through the existing fiscal-calendar service.
- Added Pydantic DTOs in `src/api/schemas.py` and focused tests in `src/tests/test_api_companies.py`.
- Owner reported `src/tests/test_api_auth.py`: **4 passed, 1 warning in 5.70s**. Warning: Starlette deprecation notice for `httpx` use with `starlette.testclient`; no test failure. New company API tests are not yet owner-run.
- Updated W2 and Master Packet §9.352. API migration remains incomplete: UI still uses direct service/ORM/session access; API process is not supervised by the desktop launcher; user/share/ingestion endpoints and end-to-end acceptance remain.
- No schema, migration, operational DB or data changed. Assistant did not run tests.


## DB-WL-241 — Current API inventory and W2 verification (2026-12-22)

- Reconciled the API state against current master source. In addition to health/auth and company/catalog/fiscal-calendar routes, the app registers user-management and share-history routes. The HTTP client exposes these workflows. Earlier W2 addenda that said user/share endpoints were absent or their tests had not run are superseded.
- Confirmed the remaining architecture gap from current source: the UI screens still include direct database/backend imports or session ownership; run_app.py does not supervise an API child process; CODAL XLSX, Market CSV and FX XLSX API upload routes are not registered. No structural UI/API guard or Windows lifecycle evidence currently closes these gates.
- Ran focused API modules test_api_auth.py, test_api_companies.py, test_api_users_shares.py and test_api_client.py with -W error: **15 passed**, zero warnings.
- Ran the reconstructed W2 selection of 29 modules (the current 25-module W2 list plus four additional API modules): **418 passed in 59.07s**, zero failures and zero warnings, with -W error. Both commands used separate basetemp directories under system temp. No operational DB, migration or real data was accessed.
- No code, schema, migration or data changed in this update. Task 003 and Task 027 remain PARTIAL; Wave remains OPEN / NOT BASELINED. Owner inputs still needed for approved representative CODAL XLSX/source-revision evidence and owner-run acceptance through the supported UI. The API cutover and lifecycle work remains an implementation gap, not an owner-only evidence gate.


## DB-WL-242 — API/UI migration, CODAL API and final W2 verification (2026-12-22)

- Completed authenticated UI-over-HTTP cutover for login/session, company registration and CSV onboarding, fiscal calendar, user management, share/lifecycle, Market/FX ingestion and CODAL report import. Added a structural UI import guard.
- Added Windows API lifecycle supervision: loopback server selection, health wait, startup timeout/early-exit handling and child cleanup on app shutdown. Added tests for occupied-port timeout and child cleanup.
- Added bounded server-owned CODAL XLSX drafts with server hash, random ID, TTL cleanup, template matching, scoped catalog options, metadata/period validation, Admission, exact payload binding, commit hash recheck, permission check and canonical writer call. Draft lifecycle and API metadata validation have synthetic regression tests. No owner workbook was supplied or used.
- Reconstructed and ran 34 W2/API/UI test modules with pytest -q -W error: 449 passed in 66.18s; zero failures and zero warnings. compileall passed. UI prohibited-import scan returned no matches. git diff --check returned no whitespace errors (Git printed only line-ending normalization notices).
- Tests used a disposable system-temp basetemp and test-owned DB fixtures only. No production database, real data file or migration was accessed.
- Task 001 and Task 027 remain PARTIAL; Task 003 implementation is present but formal/owner acceptance remains open. Task 001 comparator coverage is current for table/column/PK/FK, CHECK/UNIQUE/index/defaults, lineage inventory and trigger policy; its remaining migration-policy and G-05/G-06/G-09 gates are not claimed closed. Owner inputs still needed: the residual Task 001 migration-operation policy disposition and G-05/G-06/G-09 evidence; representative CODAL workbook/revision evidence plus owner-run UI acceptance. AC denominator remains NOT BASELINED.
- Local branch remains master and currently matches origin/master. Existing user modifications to prompt.md and ztest.txt were preserved. Staging/commit and upstream integration were not performed because automatic review rejected consequential Git operations; no retries or workarounds were attempted.
- No schema, migration, operational DB or data changed.


## DB-WL-243 — Source-verified W2 implementation and owner-test reconciliation (2026-12-23)

- Inspected current `master` source. The API routers and client workflows for company/catalog/onboarding, fiscal calendar, users, shares/software lifecycle, company CSV, Market CSV, FX XLSX and CODAL XLSX are present and registered. Current Tkinter screens use the shared HTTP client; the managed loopback API process lifecycle and server-owned CODAL draft/Admission/canonical-writer path are present. The UI structural import guard is included in the W2 test selection.
- The prior DB-WL-242 statement that staging/commit/upstream integration had not occurred is stale and withdrawn. The owner has committed the changes; this reconciliation performs no additional Git operation.
- Owner-provided raw pytest transcript: **449 passed in 66.24s**, zero failures and zero pytest warnings, with `pytest -q -W error` over 34 explicitly listed modules. This is owner-run evidence, not an assistant-run test. It supersedes 66.18s in DB-WL-242 and the final W2 addendum.
- The same transcript records successful compileall, no prohibited UI backend/database imports and no whitespace errors from `git diff --check` apart from Git line-ending normalization notices. Disposable test fixtures only; no production DB, migration or real owner CODAL workbook was used.
- The 449-test result and current source close the API/UI implementation and regression-test gap. They do not by themselves close independent Task 001 migration-policy / G-05/G-06/G-09 evidence, Task 003 owner/deployment-boundary or AC-denominator disposition, or Task 027 representative-workbook/revision and owner-acceptance gates. Reconcile those against existing owner decisions and evidence; do not ask again for evidence already supplied, and do not infer acceptance from synthetic tests.
- No schema, migration, operational DB or data changed.

## DB-WL-244 - W2 final gate and denominator reconciliation (2026-12-23)

- Inspected current committed `master` implementation and matching tests for auth/session/permissions, business routes, Company/Market/FX/CODAL workflows, shared HTTP client and Tkinter cutover, UI structural guard, managed loopback lifecycle, and CODAL draft/hash/validation/Admission/canonical writer.
- Accepted the owner-provided 34-module result: **449 passed, 0 failed, 0 pytest warnings**, `pytest -q -W error`; compileall, UI boundary guard and whitespace check were also reported successful. The assistant did not run tests.
- Closed G-05 on the owner's legacy-retention decision; G-06 on owner-approved Market/FX samples, direct read-only inspection of `dollar-history.xlsx` (SHA-256 `eb85250100438335accb06ca1fdf364304887a71e361258b93836d3a90dd6fcf`, Rial date/buy/sell header at row 3, 19 nonblank observations), and the owner's provenance waiver; G-09 on the exact live-process identity line; and the W2-scoped Task 003 evidence gate on owner aggregate counts, retained-field dispositions and bounded installed-caller confirmation.
- P-A01/P-A06 source and owner-run regression gates are verified. G-07 remains open only for owner review/acceptance or correction of the stable migration-owned policy semantics/dispositions in `src/tests/test_task001_compiled_metadata_parity.py`.
- Task 027 remains open for owner-approved representative CODAL XLSX/source-revision evidence and owner acceptance through the supported UI/canonical path in an approved nonproduction environment. Explicit authorization is required before any real-workbook ingestion. No such workbook or acceptance record was found; `excel/parsian_periodic.xlsx` is a template.
- No authoritative numbered AC set exists for all W2 member Tasks. The 17 checklist steps and eight supporting Task 001 gates are not an AC denominator; acceptance remains NOT BASELINED.
- Appended the final reconciliation to the W2 report and Master Packet and updated the W2 dashboard row. `reply.md` remains empty. No production database was accessed, migration executed or schema/operational data changed.

## DB-WL-245 — W2 scoped close-out (2026-12-23)

- Updated the W2 report and Master Working Packet to supersede the prior OPEN decision. The owner clarified that all representative monthly and quarterly CODAL report samples have already been standardized and stabilized; this work is accepted as complete, not retained as a pending sample-preparation gate.
- Closed Task 027 for the defined W2 scope: CODAL report intake is XLSX-only; the current API/UI draft, server-side SHA-256 binding, metadata/catalog validation, Admission and canonical-writer path are implemented; synthetic pipeline/API lifecycle regression coverage is included in the owner-provided 34-module result (**449 passed, 0 failed, 0 pytest warnings**, `pytest -q -W error`). No claim is made that a real workbook was imported during that test run or this documentation update. No additional publisher/acquisition-chain provenance gate is introduced.
- Closed G-07 for W2 scope: the migration-operation crosswalk and stable trigger-policy registry are present, and strict policy-coverage verification is included in the accepted owner-run suite. The current registered policy descriptions and intentional-extra dispositions are adopted as the W2 policy disposition under the owner's explicit instruction to finish the remaining work. No migration or behavior change was performed.
- G-05/G-06/G-08/G-09, Task 001 structural/lineage and P-A01/P-A06, Task 003 W2-scoped evidence, and API/UI/lifecycle gates remain closed as previously reconciled.
- W2 is **CLOSED for its defined scope**. Formal Task labels remain PARTIAL where their separate authoritative numbered AC denominators are absent. No complete W2 AC denominator exists, so the percentage remains NOT BASELINED; no checklist count or test count is substituted as an AC denominator.
- No tests were run by the assistant. No production DB was accessed, no migration was executed, no schema/operational data changed, and no real CODAL workbook was ingested. `reply.md` remains empty.

## DB-WL-246 — W3 current-caller and authority reconciliation (2026-12-23)

- Read the current W3 source paths at HEAD `17a83e3355b4f384a6980a5844f19a0689959ef0` without changing application code: CODAL XLSX API draft/commit → canonical writer; Market/FX API routes → profile services; authenticated ShareHistory API route → manual observation service and route-owned commit; separate legacy CODAL raw writer; legacy and canonical PIT readers/adapters.
- Corrected the W3 report's stale current-caller description. No production-source caller of legacy `ingest_codal_report()` was found; its limitations remain relevant to the compatibility surface. Canonical ReportVersion currently stores audit/restatement flags as non-null booleans, so UNKNOWN cannot be represented; canonical selection groups by report type/fact identity and does not include logical Report identity. These were recorded as source gaps, not changed.
- Reconciled owner inputs: fiscal-calendar changes are out of scope; manual ShareHistory is owner-selected and current API attribution uses the authenticated principal; no in-repository CorporateAction writer was found. Installed-schema/calendar, approved multi-period source, sanitized ReportVersion evidence and formal Task-level AC authority remain open.
- Prepared one owner-run W3 regression command covering the 18 previously contracted modules plus the current API/CODAL, fiscal-calendar and share-route modules. No tests were added or run, and the prior 582-pass report was not attributed to the current HEAD.
- W3 remains OPEN / NOT BASELINED; Tasks 002, 004, 008 and 010 remain PARTIAL. The governing Wave design gate blocks implementation until formal AC baseline authority is resolved. No Master Packet AC/status, source, schema, migration, database or operational data changed. No commit or push was performed.

### DB-WL-246 continuation — W3 source-level implementation delivery (2026-12-23)

- Implemented the bounded legacy CODAL fixes in `src/ingestion/service.py`: stable tracking identity, normalized full-payload replay comparison, duplicate accounting, fail-closed older late arrivals, explicit per-fact period validation/persistence, and later-version supersession history. The path remains legacy; the supported XLSX API continues through the canonical writer.
- Implemented fail-closed legacy PIT selection in `src/core/point_in_time.py` and `src/forecast/queries.py`. A single visible legacy version can be selected, while multiple candidates with unknown audit status or tied publication time raise stable errors. Forecast queries select one version per logical report and reject ambiguous duplicate facts.
- Updated canonical PIT selection in `src/forecast/canonical_queries.py` to preselect one ranked version per logical report, prevent fact fallback across versions, and reject collisions across distinct logical reports.
- Added/updated regression cases in `src/tests/test_codal_extraction.py`, `src/tests/test_stage1_rules.py`, `src/tests/test_canonical_writer.py`, and `src/tests/test_stage5_forecast.py`. They were not run per owner instruction; no gate or Git command was run.
- No migration, schema, database, or operational data changed. Canonical audit/restatement UNKNOWN remains unrepresentable without schema-owner authorization. Tasks 002/004/008/010 remain PARTIAL / NOT BASELINED pending owner evidence and formal AC authority; the package is ready for owner-run verification using the consolidated command in `database/reports/waves/WAVE_W3_REPORT.md`.

### DB-WL-246 owner result follow-up — 2026-12-23

- Reviewed `zErrors.md`: the initial run reported 640 passed and 3 failed. Corrected the canonical cross-report fixture's report-version approval scope, adjusted canonical report-level selection to reject only ties at the maximal rank, and decoupled CODAL datetime type validation from a monkeypatchable module clock. The owner subsequently reported **643 passed, 0 failed**.
- The owner ran the tests; the assistant did not rerun them. No commit or push was performed.

## DB-WL-247 — W3 final evidence and closure-rule reconciliation (2026-12-23)

- Reconciled W3 against Wave Execution Plan §10, §11, and its current execution-status rule. §10 keeps Wave closure separate from Task closure, while the current rule explicitly keeps a Wave OPEN while any member Task is PARTIAL/OPEN or an authoritative Outcome/AC remains unmet. Since Tasks 002, 004, 008, and 010 remain PARTIAL, W3 is **OPEN — OWNER BLOCKED** under that explicit rule. The W3 administrative reconcile checklist is complete (6/6), but that does not supersede the Wave exit rule.
- Current source includes the W3 delivery in `src/ingestion/service.py`, `src/core/point_in_time.py`, `src/forecast/queries.py`, and `src/forecast/canonical_queries.py`, plus the related regression updates. `CanonicalReportVersion.is_audited` and `.is_restated` remain non-null booleans and cannot represent UNKNOWN; treating unknown as false would alter quality ranking without evidence. No schema change was authorized or made. No active CorporateAction writer/caller was found. The owner-selected manual ShareHistory boundary is settled.
- The owner initially reported 640 passed / 3 failed and subsequently reported **643 passed / 0 failed** after the three documented corrections. The available repository record has no raw follow-up transcript, exact command, duration, or tested SHA. Current HEAD is `94e4ce5062d240876f85bd2cdeeb746e87c87687` and contains the corrections, but the 643 result is not attributed to that revision. The earlier 582-pass partition result remains separate historical evidence. No tests were run by the assistant.
- Task 002 remains PARTIAL / NOT BASELINED pending formal AC authority plus installed calendar and approved multi-period source evidence. Task 004 remains PARTIAL / NOT BASELINED pending formal AC authority and sanitized real ReportVersion identity evidence; UNKNOWN cannot be represented in the canonical schema without an owner-authorized schema decision. Task 008 remains PARTIAL / NOT BASELINED pending formal AC authority, installed temporal evidence, and disposition of direct-SQL Jalali enforcement. Task 010 remains PARTIAL / NOT BASELINED pending formal AC authority and broader acceptance; the owner-selected manual ShareHistory policy and absence of an active CorporateAction writer are recorded, not re-requested.
- The W3 report and Master Packet now record the evidence matrix, precise unknowns, owner request, and the single consolidated owner-run command. The current Wave Execution Plan status snapshot reports W3 as OPEN / NOT BASELINED and contains no per-Wave administrative checklist count. The W3 Report records Reconcile 6/6; there is no supported 5/6-versus-6/6 discrepancy, so no checklist-count edit is required in the Wave Plan. No Task status or AC was changed or invented. No migration, schema, operational database, or data was changed; no commit or push was performed.

### DB-WL-247 owner test-result addendum — 2026-12-23

- The owner subsequently reported **644 passed in 448.15s (7:28)**. This supersedes the earlier owner-reported 643-pass count as the latest reported aggregate. The exact command, raw transcript, and tested SHA were not supplied; record it as owner-reported evidence without revision attribution. The current source also contains a canonical PIT guard that raises `CANONICAL_VERSION_FLAGS_UNKNOWN` for non-boolean audit/restatement flags, with regression coverage in `test_canonical_queries.py::test_unknown_canonical_report_version_flags_fail_closed`; the owner-reported 644-test command included that module.
- The assistant did not run tests. Task-level evidence limitations and statuses remain as stated above; the aggregate test result does not by itself establish formal AC completion or installed-environment evidence.

## DB-WL-248 — CODAL full-payload replay metadata guard (2026-12-23)

- Updated `src/ingestion/service.py` so exact-publication replays compare normalized report title and source URL alongside restatement state and all raw-fact fields. A metadata-only difference now fails closed with `CODAL_REPLAY_CONFLICT`.
- Added two parameterized cases in `src/tests/test_codal_extraction.py` for title and source-URL replay conflicts. Focused command: `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`. It was not run at the user's instruction.
- Reconciled the W3 report, Wave Plan status snapshot and Master Packet. The requested Task Checklist Register path does not exist in this checkout; no new documentation file was created. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; formal Task statuses and acceptance authority are unchanged. No schema, migration, operational database or data changed; no commit or push was performed.

### DB-WL-248 owner verification addendum — 2026-12-23

- Owner supplied the focused `src/tests/test_codal_extraction.py` result: **15 passed in 2.98s** for the command `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`. The output did not provide warning details or tested SHA; no SHA attribution is made.
- The assistant did not run or repeat the test. The focused result covers the new report-title/source-URL replay-conflict cases but does not close W3's formal AC or owner-evidence dependencies.

## DB-WL-249 — ShareHistory caller transaction preservation (2026-12-23)

- Changed `record_share_observation()` to use a nested transaction for its insert/refresh. An integrity conflict no longer rolls back unrelated work owned by the caller; the caller still owns the outer commit or rollback.
- Corrected the service contract note: API attribution is derived from the authenticated principal; trusted direct callers supply actor identity.
- Added `test_share_observation_integrity_conflict_preserves_caller_transaction` in `src/tests/test_canonical_share_history.py`.
- Test not run as instructed. Suggested command: `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py`.
- Task 010 remains PARTIAL / NOT BASELINED pending formal AC and broader acceptance evidence. W3 remains OPEN. No schema, migration, operational database, or data change; no commit or push.
### DB-WL-249 owner verification addendum — 2026-12-23

- Owner supplied **27 passed in 4.72s** for `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py`, including the new caller-transaction preservation regression.
- No tested SHA was supplied; no revision attribution is made. The agent did not run or repeat the test.
- Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN pending formal acceptance and owner evidence.

## DB-WL-250 — W3 ShareHistory pre-savepoint flush isolation (2026-12-23)

- Follow-up source review found that SQLAlchemy `Session.begin_nested()` flushes pending caller state before opening its savepoint. Leaving that implicit flush inside the `IntegrityError` handler could mislabel an unrelated caller-owned flush failure as `SHARE_OBSERVATION_CONFLICT`.
- Updated `record_share_observation()` to call `session.flush()` before the `try`/nested-transaction block. Only an integrity failure from the observation's savepoint operation is translated to the stable ShareObservation conflict code; caller-owned pending work is flushed outside that translation boundary.
- The earlier owner-reported 27-pass test result predates this correction. Focused verification is pending; command: `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py`. The assistant did not run tests.
- No test result or tested-SHA attribution is claimed. No schema, migration, operational database, or data changed. Task 010 remains PARTIAL / NOT BASELINED; W3 remains OPEN.

### DB-WL-250 owner verification addendum — 2026-12-23

- Owner ran `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py` after the pre-savepoint flush correction: **27 passed in 3.34s**.
- No tested SHA was supplied; the result is not attributed to an exact revision. The assistant did not run or repeat the test.
- Focused ShareHistory regression verification passed. Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN pending formal acceptance and remaining owner evidence.

### DB-WL-250 latest owner verification addendum — 2026-12-23

- Owner subsequently supplied **27 passed in 4.47s** for `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py`, superseding the earlier 3.34s timing.
- No raw transcript or tested SHA was supplied; the result is not attributed to an exact revision. The assistant did not run or repeat the test.
- Task 010 remains PARTIAL / NOT BASELINED and W3 remains OPEN pending formal acceptance and remaining owner evidence.

## DB-WL-251 — W3 caller-flush regression coverage (2026-12-23)

- Recorded the latest owner-provided focused ShareHistory result as **27 passed in 4.47s**. No tested SHA or raw transcript was provided; the result remains owner-reported and is not attributed to a specific revision.
- Added `test_share_observation_does_not_translate_unrelated_caller_flush_failure` to ensure an unrelated caller-owned uniqueness failure propagates as `IntegrityError`, before ShareObservation conflict translation.
- The new regression was not run, per user instruction. Command: `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py`.
- W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; Task 010 remains PARTIAL. No schema, migration, database, or operational data changed; no commit was created.

### DB-WL-251 owner verification addendum — 2026-12-23

- Owner subsequently supplied **28 passed in 4.29s** for the focused ShareHistory test module after the new caller-flush regression was added. This supersedes earlier reported counts for that module.
- No command transcript or tested SHA was supplied; the result is owner-reported and is not attributed to an exact revision. The assistant did not run or repeat the test.
- W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; Task 010 remains PARTIAL pending formal acceptance and remaining owner evidence.

### DB-WL-251 regression boundary refinement — 2026-12-23

- Tightened `test_share_observation_does_not_translate_unrelated_caller_flush_failure` to bypass query autoflush and exercise the explicit pre-savepoint `session.flush()` boundary directly.
- The owner-reported **28 passed in 4.29s** result predates this test refinement; it does not verify the current test body. The refined test was not run. Command: `.\\.venv\\Scripts\\python.exe -m pytest -q src\\tests\\test_canonical_share_history.py`.
- No application code changed in this refinement. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; Task 010 remains PARTIAL.

## DB-WL-252 — CODAL later-version metadata identity guard (2026-12-23)

- Source review found that a later publication under an existing CODAL tracking ID could change `Report.title` or `Report.source_url`, although those fields are not versioned. The ingest path accepted the new version while retaining the original metadata.
- `ingest_codal_report()` now rejects changed metadata on a later publication with `CODAL_TRACKING_ID_CONFLICT`; same-publication replay conflicts keep `CODAL_REPLAY_CONFLICT`.
- Added parameterized tests for later-publication title and URL changes in `src/tests/test_codal_extraction.py`. Not run per user instruction. Command: `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`.
- No schema or migration change. Task 002 and W3 remain PARTIAL / OPEN pending regression evidence and formal/owner acceptance dependencies.

### DB-WL-253 — latest focused owner verification (2026-12-23)

- Owner supplied `\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py`: **28 passed in 3.60s**.
- Owner supplied `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`: **17 passed in 3.12s**.
- These are the latest reported results for those modules and supersede earlier counts/timings, including results that predated the refined caller-flush regression and the later-publication metadata cases. Tested SHA values were not supplied; no exact revision attribution is made. The assistant did not run or repeat the test.
- Focused module success does not establish full W3-suite completion or resolve formal AC and owner-evidence dependencies. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No commit was created.

## DB-WL-254 — CODAL caller transaction isolation (2026-12-23)

- Fixed a legacy CODAL boundary gap: `ingest_codal_report()` previously flushed its `STARTED` run and could later rollback the whole Session, affecting unrelated caller-owned pending changes.
- The service now rejects Sessions with pending, dirty, or deleted objects before adding the run row, with `CODAL_SESSION_HAS_PENDING_CALLER_CHANGES`.
- Added `test_codal_ingestion_refuses_pending_caller_changes` in `src/tests/test_codal_extraction.py`. It verifies the unrelated pending object remains pending and the CODAL run is not staged. Not run per user instruction. Command: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`.
- The latest owner-reported CODAL result (**17 passed in 3.12s**) predates this change and does not cover this regression. No schema/migration/data change and no commit. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.

## DB-WL-255 — Market/FX clean-session guard ordering (2026-12-23)

- Moved `create_started_run()`'s pending/dirty/deleted Session guard ahead of DB-backed principal validation. This prevents auth queries from autoflushing unrelated caller work before the ingestion boundary rejects it.
- Added `test_market_fx_refuses_pending_work_before_principal_validation` in `src/tests/test_market_fx_atomic_ingestion.py`. It uses a live authenticated admin principal and confirms unrelated pending state remains staged with no ingestion run staged. Not run per user instruction.
- Suggested command: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_market_fx_atomic_ingestion.py`. Historical aggregate and focused results predate this change. No schema/migration/data change and no commit. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.

### DB-WL-255 owner verification addendum (2026-12-23)

- Owner supplied `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`: **18 passed in 4.19s**.
- Owner supplied `\.venv\Scripts\python.exe -m pytest -q src\tests\test_market_fx_atomic_ingestion.py`: **20 passed in 10.17s**.
- These results follow the CODAL pending-Session guard and Market/FX pre-authentication guard, and supersede earlier counts for those modules. No tested SHA was supplied; results are not tied to a specific revision. The assistant did not run or repeat tests.
- They verify focused modules only, not the complete W3 suite or formal/owner-only gates. Task 010 remains PARTIAL and W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No commit was created.

## DB-WL-256 — reconcile live CODAL crosswalk and owner results (2026-12-23)

- Updated the W3 report's current-source interpretation so older matrix/crosswalk statements no longer describe CODAL as accepting a missing tracking ID, using arrival order for current version, or lacking exact-publication persisted-payload comparison. Clarified the remaining artifact-fingerprint and durable-STARTED/same-Run gaps and the legacy primary-period/fact-override behavior.
- Recorded owner-run `test_codal_extraction.py` (**18 passed in 4.19s**) and `test_market_fx_atomic_ingestion.py` (**20 passed in 10.17s**) as latest focused module results. SHA values were not supplied; no exact revision attribution is made. Assistant did not run tests.
- The historical 582-pass/18-module owner run predates these changes and remains historical only. Full current W3 verification and formal/installed-environment evidence remain open. No schema, migration, data, commit, or push.

## DB-WL-257 — fail-closed legacy CorporateAction PIT (2026-12-23)

- Removed the cutoff coalesce in `load_share_history()`: CorporateAction rows now require a known `announcement_date` on or before the cutoff.
- Hardened `build_weighted_average_shares()` to independently skip actions with an unknown announcement date when a historical cutoff is supplied, with a diagnostic note.
- Changed the production-path test that had asserted unknown announcement dates were knowable and added a builder regression for direct calls. Tests were not run by the assistant; owner-run verification is pending. Suggested command: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py`.
- Updated W3 Task 004 crosswalk and current-source addendum. ShareCountHistory still lacks publication/availability metadata, leaving a separate PIT limitation. No schema/migration/data change or commit. Task 004 and W3 remain PARTIAL / OPEN / OWNER BLOCKED / NOT BASELINED.

### DB-WL-257 fixture correction from `zErrors.md` (2026-12-23)

- The owner-provided Stage5 output in `zErrors.md` recorded **302 passed, 12 failed in 5.48s** after the PIT change. Failures were in arithmetic fixtures whose actions omitted announcement dates and were consequently excluded by the new rule.
- Updated those fixtures with explicit announcement dates on or before the cutoff. The dedicated missing-announcement tests still expect fail-closed exclusion. This correction has not been test-run by the assistant; owner rerun is pending. Suggested command: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py`.
- No exact tested SHA was included in `zErrors.md`; the prior run does not verify the corrected fixtures. W3/Task 004 remain open/partial and no commit was created.

### DB-WL-257 owner verification addendum (2026-12-23)

- Owner supplied `\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py`: **314 passed in 4.99s**, after arithmetic fixtures were given explicit announcement dates and the unknown-announcement cases remained fail-closed.
- This supersedes the earlier 302-pass/12-failure run in `zErrors.md` for the corrected fixture revision. No tested SHA was supplied; the result is not tied to an exact revision. The assistant did not run or repeat the test.
- Stage5 focused verification is now owner-reported green. It does not establish the full W3 suite or resolve Task 004 identity evidence and the remaining Task/owner gates. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.

## DB-WL-258 — reconcile existing installed-schema evidence into W3 (2026-12-23)

- Static repository review found the owner-provided configured-local SQLite inventory already recorded in Master Packet §9.235: SQLite 3.45.3, migration v13 on historical-v9 lineage, `query_only=1`, integrity `ok`, and no foreign-key violations. The inspected canonical calendar and canonical data tables are empty. No operational database was opened by the assistant.
- Corrected the W3 dashboard, Task 002/008 owner-input row, and consolidated evidence matrix so they no longer request the same inventory for this target. Approved multi-period source/revision evidence remains absent; a separate inventory is only needed if another configured environment or changed target exists.
- Removed stale requests for a fiscal-calendar change-policy decision because DB-WL-246 records that policy as out of W3 scope. Restated ShareHistory option A as settled and limited any CorporateAction owner request to an external/deployed path, since no in-repository writer/caller was found.
- No tests, SQL, migration, database access, or commits were performed. Formal Task acceptance authority, approved multi-period evidence, sanitized real ReportVersion identity and current full-W3 test attribution remain open.

## DB-WL-259 — verify CODAL failure-audit sanitization (2026-12-23)

- Reviewed `src/ingestion/service.py::_codal_failure_code()`: only explicitly allowlisted domain codes are persisted; all other exception messages become `CODAL_PERSISTENCE_FAILED`.
- Confirmed existing `test_commit_failure_rolls_back_business_rows_and_records_failed_run` passes an exception with free-form text and asserts the generic persisted code. No additional regression was needed.
- Updated the W3 report and `reply.md` to close this source/test audit item while retaining the separate durable-STARTED/same-Run limitation. The owner-reported CODAL result remains 18 passed in 4.19s without tested-SHA attribution. No tests were run, no schema/data changed, and no commit was created.

## DB-WL-260 — reconcile current focused evidence in W3 dashboard (2026-12-23)

- Replaced the Task 010 dashboard's stale presentation of the 2026-12-18 32-test owner result as its sole verification with the latest 2026-12-23 focused owner results: ShareHistory 28 passed in 3.60s, CODAL 18 passed in 4.19s, and Market/FX 20 passed in 10.17s.
- Kept the older result as historical evidence and stated that the latest runs have no tested-SHA attribution. They do not establish the current full-W3 gate or formal Task acceptance. No tests were run and no commit was created.


## DB-WL-261 — reconcile committed W3 delivery and remaining exit work (2026-12-23)

- Reconciled the W3 report and delivery record against repository HEAD `1168a3fbbc6a9d7bd4c7fcf428c3cb5c0df831e0` (parent `69897d7d686cbb4b8bd53c476c1685ad3e3d5b58`). This commit changes 13 files: five documentation/prompt files, four runtime source files, and four test files. It is incorrect to describe this delivered revision as uncommitted/local-only.
- Source changes include fail-closed handling of unknown CorporateAction announcement dates in historical Stage5 paths; a Market/FX pending-Session guard before DB-backed principal validation; and a CODAL pending-Session guard before creating/flushing its run. Related regression and Stage5 fixture changes are included. ShareHistory savepoint/flush-boundary and CODAL metadata/replay corrections are part of the current delivered source history.
- Latest owner-reported focused results: ShareHistory 28 passed / 3.60s; CODAL 18 passed / 4.19s; Market/FX 20 passed / 10.17s; Stage5 314 passed / 4.99s. Tested SHA/raw transcripts were not supplied, so none is attributed to HEAD. The historical 644-pass aggregate predates this delivery. No tests were run by the assistant.
- Formal statuses remain 002 PARTIAL, 004 PARTIAL, 008 PARTIAL, 010 PARTIAL. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; the report's administrative reconciliation checklist is 6/6, but formal acceptance is 0/4 Tasks DONE and no valid percentage exists.
- Residual technical gaps: CODAL does not independently durably commit STARTED and transition the same run to FAILED after rollback; legacy ShareCountHistory lacks publication/availability metadata for historical PIT; direct-SQL Jalali month/day/leap-year validity is not fully enforced by current physical constraints. No schema/migration change is authorized by this record.
- Residual owner/evidence gates: authoritative Task AC baseline; approved redacted multi-period source/revision for 002/008; sanitized real ReportVersion identity/publication/correction/replay evidence for 004; and a current full-W3 partition run with exact command, counts, durations and tested SHA.
- DB-WL-246 keeps fiscal-calendar policy outside W3; ShareHistory option A is settled; no CorporateAction writer/caller was found in the reviewed repository, so do not request hypothetical in-repository work. No database or migration operation was performed in this reconciliation.


## DB-WL-262 — CODAL durable STARTED / same-run FAILED lifecycle (2026-12-23)

- Closed the previously identified CODAL audit-lifecycle source gap without schema or migration changes.
- `ingest_codal_report()` now commits the `STARTED` IngestionRun before beginning business-row work. On a subsequent business/replay/commit failure, it rolls back the business transaction and transitions that same durable run row to `FAILED`, recording the stable sanitized failure code and failed-record count.
- If the initial STARTED commit itself fails, the service retains a best-effort fallback FAILED audit row because no durable STARTED row exists to update. If either audit persistence path fails, the service raises `CODAL_INGESTION_AUDIT_PERSISTENCE_FAILED` rather than silently claiming an audited failure.
- Extended `test_tracking_id_is_required_for_idempotent_codal_ingestion` to assert that a business validation failure leaves exactly one IngestionRun, in FAILED state, with the original failure code and failed count. Existing simulated first-commit failure test continues to cover fallback audit persistence.
- Tests were not run by the assistant. Owner verification required: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`. Do not attribute previous 18-pass result to this change.
- No schema, migration, production database or data changes. Task 010 remains PARTIAL pending test evidence and formal acceptance; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.


## DB-WL-247 — Owner verification of CODAL durable audit lifecycle (2026-12-23)

- **Task:** W3 / Task 010; regression evidence for the durable CODAL `STARTED` → `FAILED` lifecycle correction.
- **Owner-reported result:** `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py` — **18 passed in 2.92s**.
- **Evidence boundary:** the result was supplied by the owner in chat. The exact local tested commit SHA and full test transcript were not supplied; this result is not attributed to a specific commit. The assistant did not run or reproduce the test.
- **Disposition:** the focused CODAL regression is owner-verified. Task 010 remains PARTIAL; this single module run does not establish full W3 acceptance or resolve the ShareCountHistory PIT metadata and formal acceptance dependencies. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.


## DB-WL-263 — گزارش اجرای سه partition کامل W3 توسط مالک (2026-12-23)

- مالک سه اجرای partition را گزارش کرد: P1 برابر 144 passed در 398.58s روی 8 ماژول؛ P2 برابر 113 passed در 486.81s روی 6 ماژول؛ P3 برابر 398 passed در 7.16s روی 6 ماژول.
- مجموع گزارش‌شده: 655 passed، صفر failure گزارش‌شده، 20 ماژول، 892.55s. فرمان‌های دقیق در addendum هم‌تاریخ W3 report ثبت شده‌اند.
- پس از اجرا، git rev-parse HEAD برابر 60845726ff7fbc0ca3bf9e54b7a19117cb90de56 بود. SHA قبل از اجرا ارائه نشده؛ بنابراین نتایج به‌طور قطعی به یک revision ثابت منتسب نمی‌شوند و صرفاً به‌عنوان اجرای محلی گزارش‌شده توسط مالک با HEAD مشاهده‌شده پس از اجرا ثبت می‌شوند. دستیار تستی اجرا نکرد.
- git status --short نشان داد new_prompt.md و stage7/STAGE7_WAVE_REPORT.md تغییرکرده‌اند و چندین پوشهٔ pytest untracked وجود دارد. هیچ‌یک در این reconciliation تغییر یا حذف نشد.
- شواهد تستی partitionها اکنون owner-reported green است، اما Taskهای 002/004/008/010 همچنان PARTIAL هستند؛ W3 طبق exit rule همچنان OPEN / OWNER BLOCKED / NOT BASELINED است. هیچ AC، Task status، schema، migration یا داده‌ای تغییر نکرد.

## DB-WL-264 — W3 ShareHistory PIT boundary refinement (2026-12-23)

- **Tasks:** W3 / 004 and 010.
- **Source review:** `CanonicalShareObservation` has server-generated UTC `recorded_at`; append-only corrections are selected by `load_canonical_share_history()` at cutoff. `_load_manual_share_base()` prefers canonical manual history and does not fall back when a visible canonical series has insufficient coverage.
- **Residual:** if no canonical observation is visible at cutoff, Stage5 retains the legacy `ShareCountHistory` path. That model has only `effective_date`, not publication/recording/availability time; effective date cannot prove historical availability.
- **Technical disposition:** retain canonical option A as the preferred PIT-capable path; do not duplicate timestamp fields or infer availability. Keep legacy fallback classified as compatibility-only and do not claim its PIT correctness. A separate owner-authorized disposition is required: authoritative legacy availability rule/evidence, or deprecation/backfill/schema work as a separately scoped task.
- **Boundaries:** no source behavior change, migration, schema change, production-data access, or backfill. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; Tasks 004/010 remain PARTIAL. The assistant did not run tests.
- **Baseline promotion:** none.

## DB-WL-265 — Stage5 legacy ShareCountHistory caller-path audit (2026-12-23)

- **Call chain confirmed:** `generate_forecast()` → `_load_manual_share_base()` → if no visible canonical manual observation, `load_share_history()` → `build_weighted_average_shares()`.
- **Legacy PIT boundary:** `load_share_history()` filters `ShareCountHistory` by `effective_date <= cutoff.date()`; the model has no availability timestamp and the loader supplies no legacy share input refs. CorporateAction rows are separately filtered by known announcement date, but that does not establish availability of the base ShareCountHistory rows.
- **Decision:** do not call the legacy fallback PIT-valid. Do not silently fail-close the default active compatibility path as part of this audit; that would be a behavior/API acceptance change with potential EPS availability impact. A metadata-only flag is not a PIT fix.
- **Next gate:** separately versioned Stage5 contract decision on rejecting legacy-only share history for PIT-sensitive forecasts versus permitting an explicitly non-PIT compatibility policy. No runtime source change, schema/migration, or test run was made.
- W3 remains OPEN / OWNER BLOCKED / NOT BASELINED; Task 010 remains PARTIAL.


## DB-WL-266 — Corrected Stage5 strict share-history policy test result (2026-12-23)

The owner supplied the final result for the focused Stage5 command covering `test_canonical_stage5_adapter.py` and `test_stage5_forecast.py`: **331 passed in 3.00s** using `.pytest_stage5_share_policy` as its temporary base. This supersedes the earlier interim 329-pass conversational count. No tested SHA was supplied; the result is recorded as owner-reported without exact revision attribution. The assistant did not run or repeat the tests. The result does not prove a production caller opts into `REQUIRE_CANONICAL`; the service default remains `LEGACY_COMPAT`. No schema, migration, production data or Task/Wave status changed.


## DB-WL-267 — W3 CODAL lifecycle crosswalk correction (2026-12-23)

Current-source review supersedes the older W3 matrix wording for DB-DES-005 criterion 2: CODAL now commits STARTED before business processing and transitions that same durable Run to FAILED after rolling back failed business writes. A fallback FAILED row is attempted only when the initial STARTED commit itself failed. The regression asserts one Run row with FAILED status, failure count and sanitized failure code. Owner-reported focused CODAL verification: 18 passed in 2.92s; no tested SHA supplied. Criterion 8 also gains sanitized failure-code audit evidence, but cross-feed audit/count consistency remains open. The prior matrix statement that CODAL's STARTED row is rolled back and replaced by a separate FAILED row is stale and superseded.

The corrected Stage5 strict share-history policy test result is 331 passed in 3.00s across the two focused Stage5 modules, with no tested SHA supplied. The public service default remains LEGACY_COMPAT; no production caller opting into REQUIRE_CANONICAL was established in the reviewed API/UI paths. No Task/Wave status, schema, migration or production data changed.


## Task 004 read-path audit — UNKNOWN audit/restatement flags (2026-12-23)

Read-only source audit of the current `master` implementation:

- Canonical Stage5 reader: `src/forecast/canonical_queries.py::load_canonical_financial_facts` checks every version visible for the requested company/cutoff and optional report-type scope before ranking. A non-boolean `is_audited` or `is_restated` raises `CANONICAL_VERSION_FLAGS_UNKNOWN`. The report-type predicate is applied in the version query, so UNKNOWN rows in unrelated report types do not block a scoped read; regression coverage exists in `src/tests/test_canonical_queries.py`.
- Legacy Stage5 reader: `src/forecast/queries.py::_period_rows` routes visible versions through `choose_legacy_report_version`; metric-level selection in `_latest_per_metric` uses the same helper. The public `select_report_version` selector in `src/core/point_in_time.py` delegates to that helper as well. Unknown restatement state fails closed; unknown audit state fails closed when it can affect multi-version ranking. A singleton with no audit value can be selected because no audit-based comparison is needed.
- `derive_standalone_quarters` consumes already-selected DTOs and performs no report-version selection; it is not an independent DB reader/selector.
- Model declarations currently mark canonical `is_audited`/`is_restated` and legacy `is_restated` as non-nullable. Thus the defensive UNKNOWN reader guards and their unit tests do not establish that UNKNOWN values are persistable or present in an installed database. No installed-schema inspection or production DB access was performed.

Conclusion: the reviewed Stage5 canonical and legacy selection paths fail closed for UNKNOWN states that reach the reader. No source change is justified by this audit. Remaining Task 004 evidence gap is installed-schema/read-only evidence and owner-approved real ReportVersion identity evidence, plus formal Task AC authority. This source audit is scoped to the named selectors/readers and is not a claim that every repository/deployed consumer was exhaustively enumerated. W3 remains OPEN — OWNER BLOCKED / NOT BASELINED.


### Task 004 schema-artifact cross-check

The checked-in historical baseline DDL in `src/migrations/historical_v1_v8_schema.py` declares legacy `report_versions.is_restated` as `NOT NULL` and contains no legacy `is_audited` column. The canonical ORM declaration in `src/models/canonical.py` declares both `canonical_report_versions.is_audited` and `is_restated` as non-nullable. This supports the code-level expectation that UNKNOWN is not a normal persisted state in the declared baseline; it does not prove the actual installed database has matching DDL or migration lineage. The existing read-only inventory entry point is `src/scripts/inspect_database_migration_state.py`; it reads the configured SQLite database in read-only/query-only mode and prints the installed DDL, table structure, migration ledger, and integrity checks. No database was opened or inspected as part of this audit.


## Task 004 — installed database inventory received from owner (2026-12-23)

The owner supplied the complete output of `src/scripts/inspect_database_migration_state.py` from the configured local SQLite target. This is owner-provided evidence; the assistant did not open the database or run the inventory.

### Target and integrity

- Configured target: `sqlite:///./tehran_stock.db`, resolved locally to `D:\\winprojects\\analyzer\\tehran_stock.db`.
- File size: 749,568 bytes; last modified `2026-12-22T10:14:04.673492+00:00`.
- SQLite 3.45.3; `query_only=1`; `journal_mode=delete`.
- `PRAGMA integrity_check` returned `ok`; `PRAGMA foreign_key_check` returned no violations.

### Migration lineage

- Migration ledger contains every version 1 through 28, with no gaps, duplicate versions, duplicate names, invalid versions, or missing names.
- Version 9 is `codal_excel_source_metadata`; the inventory classifies this as `HISTORICAL_V9` lineage.
- The inventory's `unexpected_version_names` list contains versions 21–28 because its hard-coded historical-lineage name map ends at version 20. This is a limitation of the inventory classifier, not evidence by itself that the installed ledger is corrupt or that migrations 21–28 were not applied. Their observed names are present in the ledger and the sequence is contiguous.

### Installed ReportVersion schema and rows

- Legacy `report_versions`: 2 rows. Installed columns include `publication_datetime NOT NULL`, `is_current_version NOT NULL`, `is_restated NOT NULL`, and `supersedes_version_id`; there is no `is_audited` column.
- Legacy `reports`: 2 rows; both are counted under the synthetic/test report type `CODAL_XLSX_TEMP_TEST`. The inventory does not provide row-level identities or evidence that these are real accepted CODAL reports.
- Canonical `canonical_reports`: 0 rows; `canonical_report_versions`: 0 rows. The installed canonical DDL has both `is_audited NOT NULL` and `is_restated NOT NULL`.
- The inventory does not expose the two legacy ReportVersion rows' publication values, correction/replay links, or relationship to one another; no such facts are inferred.

### Task 004 disposition

This inventory closes the previously open **installed-schema/read-only inventory** evidence item for this one local database target. It confirms the legacy schema cannot persist an audit flag because the column is absent, and the canonical schema cannot persist SQL NULL for either boolean flag. The defensive reader guards for non-boolean UNKNOWN remain useful for malformed/in-memory inputs but do not imply that these UNKNOWN states can be stored in this database.

It does **not** close the real-data acceptance gap: the two legacy reports are explicitly classified as `CODAL_XLSX_TEMP_TEST`, canonical report/version tables are empty, and no sanitized, owner-approved real Report/ReportVersion identity set with publication, correction, replay, and supersession evidence was supplied. Task 004 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.

### reply.md intake and disposition

The owner-provided `reply.md` was reviewed. Its durable W3 scope/status, implementation notes, and test evidence are already represented in the current W3 report and work log. Older ShareHistory/CODAL counts in that file are superseded by later owner-reported results already recorded in the repository; they are not promoted as current evidence. No additional unambiguous acceptance evidence was found in `reply.md` beyond what is recorded here and in the existing W3 artifacts.


## 2026-12-23 — Reconcile authoritative W3 Task summaries with current source evidence

- Replaced stale Master Packet summaries for Task 002 / DB-AUD-002, Task 004 / DB-AUD-004, and Task 010 / DB-DES-005 with bounded descriptions aligned to the current W3 source crosswalk and owner-provided installed-schema inventory.
- Task 002 now distinguishes canonical per-Fact Jalali assignment from the remaining legacy Report-level period coupling; it records that the configured local inventory in Master Packet §9.235 has already been supplied and must not be requested again for the same target.
- Task 004 now records the reviewed legacy/canonical PIT selector behavior, the installed legacy absence of `is_audited`, NOT NULL restatement/audit flags, and the fact that the only installed rows are temporary test reports with no canonical rows. Real owner-approved ReportVersion identity/revision evidence remains outstanding.
- Task 010 now reflects the durable CODAL STARTED → same-row FAILED lifecycle, the current Market/FX and canonical Excel transaction boundaries, settled manual ShareHistory option A, and the remaining cross-feed audit/caller/owner-acceptance gaps.
- No formal AC was created or promoted; Tasks 002/004/008/010 remain PARTIAL and W3 remains OPEN / OWNER BLOCKED / NOT BASELINED.
- Documentation-only change. No source, tests, ORM, schema, migration, operational database, or data changed. No tests were run by the assistant.

## DB-WL-263 — W3 CODAL lifecycle historical finding superseded (2026-12-23)

The older CODAL transaction descriptions in DB-WL-024 / DB-WL-025 and the earlier W3 source-audit entries are historical snapshots and no longer describe current master.

Current `src/ingestion/service.py::ingest_codal_report()` commits the `STARTED` IngestionRun before business processing. If processing fails, it rolls back business writes and transitions the same durable Run to `FAILED` in a separate transaction, recording counters and an allowlisted sanitized failure code. A separate fallback FAILED row is attempted only if the initial STARTED commit fails; audit-persistence failure is surfaced explicitly. The focused regression asserts one Run row, FAILED status, failure count and sanitized code. The owner reported 18 passed in 2.92s for `test_codal_extraction.py`; no tested SHA was supplied, so no exact-revision attribution is made.

This supersedes earlier statements in this Work Log that CODAL always starts and processes business writes in the same transaction, rolls back STARTED, and inserts a second FAILED row on business failure. Those statements remain in place as historical evidence and must not be used as current-source conclusions.

The implementation-level CODAL durable lifecycle gap is closed. Task 010 remains PARTIAL / NOT BASELINED because formal Task AC authority, complete active/external caller and session-boundary evidence, cross-feed audit/count/retry consistency, and broader owner acceptance remain unresolved. W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No formal AC, Task status, schema, migration, production database or data changed in this documentation update; no tests were run by the assistant.

## DB-WL-268 — CODAL caller-path and Session ownership audit (2026-12-23)

Read-only audit of current master inspected the legacy CODAL persistence service, public facade/package exports, API CODAL routes and session dependency, desktop API client path, and focused persistence tests.

- Current CODAL draft API commit path uses canonical Excel admission/writer and does not invoke `src/ingestion/service.py::ingest_codal_report()`. No active in-repository production caller of the legacy service was identified in the inspected API/UI call paths. The legacy facade remains publicly exported; external, dynamic, deployed, or downstream callers cannot be ruled out by repository inspection.
- The legacy service owns the supplied Session transaction: it commits durable STARTED before business work, rolls back failed business writes, and commits FAILED on the same run row. This is valid for a dedicated Session with no caller-owned writes.
- The current `session.new/dirty/deleted` guard detects pending ORM state only. It does not prove absence of caller-issued SQL Core/direct-connection DML in an active transaction. The subsequent STARTED commit could commit such caller-owned writes. Existing tests cover ORM pending state and same-run FAILED lifecycle, not Core-write isolation. The assistant did not run tests.
- No source change was made. A blanket `session.in_transaction()` rejection is not safe without a caller contract because normal read/authentication queries may already have opened a transaction. The next design decision is whether to give the legacy service an independently owned Session via a session-factory API or deprecate the legacy facade in favor of the canonical CODAL route.
- Implementation-level durable audit lifecycle remains fixed for the dedicated-session contract. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No formal AC, schema, migration, production database, or data changed.


## DB-WL-271 — Isolated CODAL Session-factory API implemented (2026-12-23)

Added backward-compatible `ingest_codal_report_with_session_factory(session_factory, ...)` in `src/ingestion/service.py`. It obtains a fresh Session from the supplied factory, delegates to the existing durable STARTED / same-run FAILED implementation, and closes the owned Session in `finally`. Exported through the CODAL facade, `src.ingestion.codal`, and top-level `src.ingestion`. The legacy `ingest_codal_report(session, ...)` signature remains unchanged and is documented as requiring a dedicated clean Session.

Added `test_codal_factory_entrypoint_keeps_caller_orm_state_out_of_ingestion_transaction` to `src/tests/test_codal_extraction.py`: unrelated pending caller ORM state is retained while the factory-owned CODAL transaction completes and is independently visible. The test has not been run by the assistant. Owner command: `python -m pytest -q --basetemp .pytest_codal_session_factory src/tests/test_codal_extraction.py`.

No in-repository production caller was identified for the legacy service, so no existing caller was switched. The new API's isolation guarantee relies on the supplied factory returning a fresh Session. Existing external/deployed consumers remain unverified. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No schema/migration/production DB/data changes.


## DB-WL-272 — CODAL legacy API contract and production caller guard (2026-12-23)

Documented directly on ingest_codal_report(session, ...) that it owns the supplied Session transaction (commit/rollback) and is a legacy compatibility API requiring a dedicated clean Session. New operational integrations should use ingest_codal_report_with_session_factory with a factory that returns a fresh Session.

Added test_production_code_does_not_call_or_import_legacy_codal_entrypoint to src/tests/test_codal_extraction.py. The test AST-parses production Python modules under src/, excluding tests and the four explicit service/facade/package compatibility-export modules, and fails on direct imports or calls to the legacy API. Reinspection of src/api/routes/codal.py confirms its CODAL draft commit uses the canonical Excel writer with SessionLocal, not the legacy service.

This is a static guard, not proof against dynamic/reflection-based imports, external/downstream callers, or deployed code. The repository-wide scan in this package was not a complete fetch-and-parse of all tracked Python files. No runtime caller was changed and the public legacy facade remains for compatibility. No tests were run by the assistant. Owner's reported 19-pass result predates the newly added AST test; rerun python -m pytest -q --basetemp .pytest_codal_session_factory src/tests/test_codal_extraction.py to validate it.

Commits: service docstring 201e0045ca6a89423111d2493b305de9f3137282; test guard 23864aa0650c0c8d38f2060549891c016b84b9fa. Task 010 remains PARTIAL; W3 remains OPEN / OWNER BLOCKED / NOT BASELINED. No schema, migration, production DB, or data changes.


## DB-WL-273 — Task 041 C14 correction and latest-head CI reconciliation (2026-12-23)

Reconciled Task 041 against current master source and the authoritative DB-DES-068 / DB-DES-060 contracts. The C14 public boundary now returns the exact empty `BLOCKED` result envelope for caller-supplied SQL/path/connection attempts; rejected inputs are not opened, executed, forwarded or used to create a connection. The focused regression also preserves the private synthetic-memory connection boundary, runtime SQLite authorizer denials, `query_only`, C01–C14 expected-result coverage, deterministic row ordering and fail-closed error envelopes.

GitHub Actions run [51404420505](https://github.com/lovelyroz/analyzer/actions/runs/51404420505) passed on exact head `328c31b09e8ecc0a1b8d78119a94b191f48851fc`: Task 041 focused module **26 passed in 0.07s**; full `src/tests` suite **2950 passed in 49.13s**. Task 039 and Task 040 focused steps also passed (14 and 181 tests). No pytest failures were reported; Actions emitted a Node.js 20 deprecation warning. The assistant inspected the CI run/logs but did not run pytest. No owner-local result on this exact head was supplied.

This supersedes the earlier Task 041 note that C14 correction verification was pending. AC1–AC7 remain evidenced (7/8). AC8 remains OPEN because the current implementation-side review is not a separate independent reviewer sign-off; the remaining action is a separate reviewer’s documented review of the exact head and DB-DES-060 admission package. No Registry admission, G2 closure, Phase B readiness, operational DB access, migration/schema/data change, or change to historical-v9 v28 HOLD is authorized or claimed. No formal Task status or acceptance count changed.


## DB-WL-274 — Task 041 owner-authorized AC8 governance correction and acceptance (2026-12-23)

- Owner decision: remove the requirement for an independent third-party reviewer. The owner explicitly stated that this is a personal project and that such a requirement should not have been part of its acceptance criteria.
- Replaced AC8's independent-review/sign-off language in Master Packet §9.342 with an owner-governed review and gate-reconciliation criterion. No external reviewer was engaged; no independent sign-off is claimed.
- Reviewed the current implementation and DB-DES-068 C01–C14 contract, including the corrected C14 public boundary. Reviewed the 14 DB-DES-060 admission requirements and reconciled the findings. Historical cutoff/lineage and legacy-policy gaps remain reasons not to promote the synthetic harness into an operational Registry entry; they do not invalidate the bounded synthetic-only Task outcome.
- CI evidence: GitHub Actions run 51404420505 on tested code head `328c31b09e8ecc0a1b8d78119a94b191f48851fc`; Task 041 focused suite **26 passed in 0.07s**; full `src/tests` suite **2950 passed in 49.13s**. Task 039 and Task 040 CI steps also passed (14 and 181 tests). The assistant inspected CI logs and did not execute pytest. No owner-local run on this exact head is claimed.
- Acceptance disposition: Task 041 **DONE · 8/8 AC** under the revised owner-governed AC8. The task remains synthetic-only. Registry admission NOT APPROVED; G2 OPEN; Phase B NOT READY; historical-v9 v28 forward-upgrade HOLD.
- No production/operational database, backup, snapshot, WAL/SHM, migration, schema or data was accessed or changed. No unrelated Task/Wave status was changed.


## DB-WL-275 — W3 Task 004 installed-inventory reconciliation (2026-12-24)

- Reconciled the owner-provided read-only SQLite inventory already recorded in Master Packet §9.368 into the live W3 report.
- Closed only the installed-schema/read-only inventory evidence item for the configured local target. Do not request the same inventory again unless the target or environment changes.
- Retained the real-data acceptance gap: the two legacy Report rows are classified as synthetic/test `CODAL_XLSX_TEMP_TEST`; canonical report/version tables are empty; no owner-approved real Report/ReportVersion identity set with publication, correction/replay and supersession evidence is available.
- Task 004 remains PARTIAL / NOT BASELINED; W3 remains OPEN — OWNER BLOCKED / NOT BASELINED. No formal Task AC/status or Wave status changed.
- No local database was accessed, no tests were run by the assistant, and no schema, migration or data was changed.
- W3 report update commit: `a5a1bc459bd6093538293c4872431a2e950de4b9`.


## DB-WL-276 — W3 temporal and audit-field boundary review (2026-12-24)

Read-only review of current master source across Tasks 002/004/008/010, recorded in `database/reports/waves/WAVE_W3_REPORT.md`:

- Period assignment requires explicit evidence-backed groups covering the exact owned coordinate set; no header inference or fallback is performed. Company fiscal-calendar updates require an active identity binding and approval, and changing the start month after canonical periods exist is rejected because the current model has no effective-dated calendar history.
- Report/ReportVersion currently expose CODAL tracking identity, publication datetime, version/current/restatement and supersession fields, but the inspected Report model has no dedicated source fingerprint column. Model fields do not replace sanitized real-source publication/replay evidence.
- Canonical manual ShareHistory does have an effective Jalali date and `recorded_at`, along with operator/reason and supersession lineage. Existing canonical Stage5 tests cover recorded-time cutoff and correction visibility. This narrows, rather than removes, the W3 temporal gap: legacy ShareCountHistory and feed-wide audit/count/retry parity remain unproven.

No source/test changes, tests, schema/migration operations, operational DB access or data changes were performed. No formal Task AC denominator or status was inferred; W3 remains OPEN — OWNER BLOCKED / NOT BASELINED. W3 report commit: 6cd0c5aa3bc028c0c215ea43167c8be313410842.


## DB-WL-277 — Canonical ReportVersion fork prevention (2026-12-24)

Identified and fixed an application-level gap in `src/ingestion/canonical_writer.py`: a new canonical report version could name a prior version as its supersession target even when that target already had a successor, allowing a fork in version lineage. The writer now queries for an existing successor within the same canonical report and rejects the new edge with `SUPERSESSION_TARGET_ALREADY_SUPERSEDED`.

Added `test_writer_rejects_forked_report_version_supersession` to `src/tests/test_canonical_writer.py`; it verifies the second branch is rejected and only the original plus first correction remain. Commits: writer `02ead2c02f0c7158961edfb52ada7a8e789c2f91`; test `41d1185bbcd85938b477064aa1249d3ccf2b5047`.

This is not a database-level concurrency guarantee: no unique index or migration was added, so concurrent competing writers may still require serialized transaction behavior or a future authorized DB constraint. The assistant did not run tests. No operational DB, schema, migration or data was accessed or changed. No Task AC/status or W3 status changed.


## DB-WL-278 — Canonical ReportVersion lifecycle gap closure (2026-12-24)

Reconciled the final `reply.md` handoff and current source for the canonical version-lifecycle package (Task 036 / DB-IMPL-001; W8).

- Writer now enforces exactly one supersession root per non-empty report and rejects disconnected/multiple-root lineage. PIT applies the same fail-closed rule across all persisted versions in scope, including future versions outside the cutoff.
- Correction snapshot validation now uses outer joins for predecessor period and dimension-set identity; unresolved/missing identities and cross-company periods are rejected instead of being silently omitted. PIT snapshot validation also outer-joins period/provenance and rejects incomplete scope/provenance.
- Regression coverage is in `src/tests/test_canonical_writer.py` and `src/tests/test_canonical_queries.py`. No schema, migration, operational database or real data changed.
- Agent-reported final focused result: **70 passed in 19.60s** for `python -m pytest -q src/tests/test_canonical_writer.py src/tests/test_canonical_queries.py`. The earlier 66-pass result in the same reply is superseded by the later 70-pass report. Assistant did not run pytest.
- Master Packet §9.369 and W8 report updated. Task 036 remains PARTIAL and W8 remains OPEN / NOT BASELINED because this engineering closure does not satisfy the separate historical Migration 9, installed-target, production approval/workbook and remaining W8 exit gates. No formal Task status, AC denominator or Wave status changed.
- `reply.md` cleared after its durable implementation and test evidence were reconciled into the Master Packet, W8 report and this work log.


## DB-WL-279 — W0–W8 execution allocation superseded by three consolidated Waves (2026-12-24)

- Replaced the active W0–W8 execution allocation with three consolidated Waves in the Wave Execution Plan: N1 (Tasks 002/004/005/008/010/011/012), N2 (007/009/021/022/023/025/035/037), and N3 (016/019/020/026/033/036).
- All 21 Tasks with active residual work are assigned exactly once. The 17 DONE Tasks are excluded. Tasks 001/003/027 remain formally PARTIAL but have no open action in the agreed W2 scope; they are explicit carryovers, not reopened work.
- N1 → N2 → N3 is the default delivery order. Task 037 is upstream of Task 019; Task 035 depends on 009/021/025; N3 depends on N1 period/PIT/migration evidence and N2 semantic/Feed/Share decisions.
- Created one compact active report per new Wave. Old W0–W8 reports are retained as historical evidence only; they are no longer active execution units. No historical report or source evidence was deleted.
- Master Packet dashboard and Wave Plan were reconciled. No formal Task status, AC, code, ORM, schema, migration, operational DB or data changed. No tests were run by the assistant.


## DB-WL-280 — N1 owner-run test results after inspector fixture correction (2026-12-24)

The owner confirmed that the terminal pytest output appended to root `reply.md` is the authoritative run and was executed after the inspector regression fixture correction. The agent's prose claim of zero tests run is disregarded; terminal output controls.

- Period/Stage 5/canonical queries: 331 passed (4.90s).
- Canonical writer/adapter/Stage 6: 87 passed (17.43s).
- Excel/CODAL/Market-FX: 49 passed (17.45s).
- OHLC/FX/ShareHistory: 52 passed (4.75s).
- Migration 12/integrity/template catalog: 79 passed (14.89s).
- Historical-v9/rehearsal/SQLite safety: 20 passed (2.86s).
- Migration inspector/transactions/Migration 2 FK retrofit: 18 passed (1.21s).
- **Total: 636 passed; zero failures reported.** The final group includes the corrected inspector regression fixture using `sqlite3.Row`, superseding the earlier 17-pass/1-fail result.

The local working-tree SHA was not included in the terminal output; do not attribute these results to a specific commit. Do not repeat the same test bundle solely for confirmation. If subsequent changes touch tested files, run only the affected focused tests. These results do not resolve real-source, live-connection, target-preservation or migration-authorization owner gates. No operational DB or real migration was accessed/executed. N1 Tasks remain PARTIAL and Wave remains NOT BASELINED pending formal AC and owner-evidence reconciliation.


## DB-WL-281 - N1 complete delivery with formal acceptance kept separate (2026-12-24)

- Reconciled current source revision `f16773ce27ef191fcc58370a3497184cd82b084c` across the seven N1 Tasks and updated the current N1 report and Master Packet summaries. No source or test code changed; no new source defect or missing regression test was found.
- Updated Wave Execution Plan ?10-11 and ?296 to define delivery closure separately from formal Wave acceptance. Delivery can close after all agent-actionable work is complete and exact owner-only gates are recorded. Formal acceptance remains NOT BASELINED/open when an authoritative AC denominator is missing or an established gate is unmet. Task statuses remain unchanged.
- Git-history search found the requested DB-MIG-001 plan had been deleted on 2026-12-21 because it was absorbed into W4. Restored the canonical path and reconciled it with current runner clean v1-v28 and historical-v9 v1-v8 plus v9/v10-v29, migration callbacks, preservation boundaries and disposable test source.
- Accepted the owner-supplied **636 passed / zero failures reported** post-inspector-fixture result. The tested local SHA remains unknown. Did not rerun the unchanged bundle. No tests were added or modified; no owner command is required for this documentation-only change.
- Final N1 disposition: **DELIVERY CLOSED - OWNER GATES REMAIN**; formal Wave acceptance remains **NOT BASELINED / OPEN**; all seven Tasks remain PARTIAL. Exact owner gates are recorded in the N1 report and Master Packet §9.375.
- No operational/application database, backup, recovery artifact, WAL or SHM was opened; no real migration ran; no schema or data changed. All changes remain uncommitted.


## DB-WL-282 — Consolidation to three authoritative Database documents (2026-12-24)

- Retired separate W0–W8 and N1–N3 report files, W6 source-artifact report bundles, standalone DB-MIG-001 report, company research prompt, static header-dictionary artifact and review screenshots after absorbing current decisions needed for future work into the Master Packet and Wave Plan.
- The only files retained under `database/` are `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`, `WAVE_EXECUTION_PLAN_V1.md` and `DB_WORK_LOG.md`. The normative architecture document remains outside `database/` and is not a report.
- Current technical evidence is based on repository source/tests and owner-supplied terminal output. Owner's 636-pass/zero-failure reported run is retained as valid evidence with tested SHA unknown; it is not rerun merely to obtain a SHA. Narrative report claims do not override source or terminal output.
- No application code, tests, schema, migration implementation or database content changed. This operation changes documentation only; no operational database was accessed and no migration was run.


## DB-WL-283 — N2 source reconciliation and owner-gated delivery (2026-12-24)

- Reviewed current source revision `9636bf5a147d2413ead61f7f132618a389cc0280` across Tasks 007, 009, 021, 022, 023, 025, 035 and 037, including semantic approval/admission, Market/FX profile and atomic paths, share history/PIT/weighted Stage 5 path, API/UI host, migration source and focused tests.
- Corrected the stale ShareHistory module docstring: `src/ui/application.py` is the real authenticated Tk application host and registers the admin screen. No runtime behavior changed.
- Reconciled current evidence and exact owner gates in Master Packet §9.380; recorded N2 as DELIVERY CLOSED — OWNER GATES REMAIN while formal acceptance stays NOT BASELINED / OPEN and all eight formal Task statuses remain unchanged.
- No test was added or modified and no test was run. The owner-run command pack is in `reply.md`; results for this N2 pass remain UNKNOWN.
- No operational database, backup, recovery artifact, WAL or SHM was opened; no migration, schema change, feed, mapping, approval or real-data operation occurred. No commit was made.
